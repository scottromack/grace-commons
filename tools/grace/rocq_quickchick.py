#!/usr/bin/env python3
"""The hunt before the proof: every statement rocq_statements.py printed for an atom, made a test QuickChick runs
(unit `proof: QuickChick hunts broken cases in Task's generated statements`). Scott, 2026-12-06: "we need the good
part of alloy without the hand writing part." The good part is the search for a broken case; the statements are
already generated, so nothing about a rule is written twice here: each statement is read, as Rocq text, and turned
into a boolean test of the same meaning, one construct at a time.

    python3 tools/grace/rocq_quickchick.py <atom> <proof dir> <printed coq root> --out <file.v> [--json]

<proof dir> holds the five generated statement modules (<atom>_statements.v and _effect_, _answer_, _frame_,
_invariant_statements.v); <printed coq root> the modules Hydra's coder printed (grace/<atom>.v, grace/<atom>_seam.v),
read for the types an equality test and a generator are derived for. The module written takes, from a module the
atom's harness holds (<atom>_gen.v), only what derivation cannot give: a generator of strings and of the runtime.

How a statement becomes a test. A statement is `forall <binders>, <hypotheses> -> <conclusion>`. A binder the
statement pins (the addressed record, `read_tasks reads = before ++ task :: after`; a value read out of an answer,
`... = inr out`, `... = Some x`; a member, `In x l`; or one named by an equation, `x = e`) ranges over exactly the
values that can satisfy its hypothesis: every split of the list, the one value, the members. A record binder no
hypothesis pins ranges over the read's records of its type (a counterexample among them is one for every record).
Every other binder is generated. A generated case where no pinned binding meets the hypotheses is a discard; otherwise the test passes
when every binding that meets them meets the conclusion. Inside a proposition, `forall` and `exists` take their
range the same way, and a binder with no range stops the statement: it is reported unstated, with why. A host law
the statement takes as a hypothesis is not decided: the generator honours it by construction, and the harness
checks it on every string the generator draws.

The module also derives (QuickChick's derivation, nothing hand-written) the generators and printers of every type
the atom's printed modules declare but the runtime, and their decidable equality, and lists the tests in
`qc_suite`, each with its name and the rule it comes from. One kind of type defeats the derivation (unit
`proof: generated checks for Event Log`): a constructor carrying another module's type of the type's own name (Event
Log's journal event carries the record Event), which it reads as recursion; such a type's generator, shrinker and
printer are built from its constructors instead, still from nothing written per atom.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

FORMS = ["statements", "effect_statements", "answer_statements", "frame_statements", "invariant_statements"]


class Unstated(Exception):
    """A construct this reading does not decide; the statement is reported with why."""


# ----- scanning Rocq text -------------------------------------------------------------------------------------

def strip_comments(s: str) -> str:
    out, i, depth = [], 0, 0
    while i < len(s):
        if s.startswith("(*", i):
            depth += 1; i += 2; continue
        if depth and s.startswith("*)", i):
            depth -= 1; i += 2; continue
        if not depth:
            out.append(s[i])
        i += 1
    return re.sub(r"\s+", " ", "".join(out)).strip()


WORD = re.compile(r"[A-Za-z_][A-Za-z0-9_'.]*")


def scan(s: str):
    """Yield (index, depth, word-or-char) over s, parentheses and match ... end counted as depth."""
    depth, i = 0, 0
    while i < len(s):
        c = s[i]
        m = WORD.match(s, i) if (c.isalpha() or c == "_") and (i == 0 or not (s[i - 1].isalnum() or s[i - 1] in "_.'")) else None
        if m:
            w = m.group(0)
            if w == "match":
                yield i, depth, w; depth += 1
            elif w == "end":
                depth -= 1; yield i, depth, w
            else:
                yield i, depth, w
            i = m.end(); continue
        if c == "(":
            yield i, depth, c; depth += 1
        elif c == ")":
            depth -= 1; yield i, depth, c
        else:
            yield i, depth, c
        i += 1


def strip_parens(s: str) -> str:
    s = s.strip()
    while s.startswith("(") and s.endswith(")"):
        closes = [i for i, d, t in scan(s) if t == ")" and d == 0]
        if closes and closes[0] == len(s) - 1:
            s = s[1:-1].strip()
        else:
            break
    return s


BINDER_WORDS = {"forall", "exists", "fun"}


def top_split(s: str, op: str) -> tuple[str, str] | None:
    """The first top-level occurrence of op in s, before any top-level binder (whose body runs to the end)."""
    n = len(op)
    for i, d, t in scan(s):
        if d != 0:
            continue
        if t in BINDER_WORDS:
            return None
        if s.startswith(op, i):
            prev = s[i - 1] if i else " "
            nxt = s[i + n] if i + n < len(s) else " "
            if op == "=" and (prev in "<>:=" or nxt in ">="):
                continue
            if op in ("<", ">") and (nxt in "=>-" or prev in "<-="):
                continue
            if op == "->" and prev in "<":
                continue
            return s[:i].strip(), s[i + n:].strip()
    return None


def split_binders(s: str) -> tuple[list[tuple[str, str]], str]:
    """`forall (a : A) (b c : B), body` or `exists x : T, body`: the binders (name, type) and the body."""
    comma = next((i for i, d, t in scan(s) if d == 0 and t == ","), None)
    if comma is None:
        raise Unstated("a binder without a body")
    head, body = s[:comma].strip(), s[comma + 1:].strip()
    binders: list[tuple[str, str]] = []
    if head.startswith("("):
        for grp in re.findall(r"\(([^()]*(?:\([^()]*\)[^()]*)*)\)", head):
            names, ty = grp.split(":", 1)
            binders += [(n, ty.strip()) for n in names.split()]
    elif ":" in head:
        names, ty = head.split(":", 1)
        binders += [(n, ty.strip()) for n in names.split()]
    else:
        binders += [(n, "") for n in head.split()]   # `exists e, ...`: the type Rocq infers
    return binders, body


def args_of(s: str) -> list[str]:
    """The arguments of an application `f a (b c) d`, top-level words and parenthesized groups."""
    out, cur, depth = [], [], 0
    for ch in s:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == " " and depth == 0:
            if cur:
                out.append("".join(cur)); cur = []
            continue
        cur.append(ch)
    if cur:
        out.append("".join(cur))
    return out


def mentions(s: str, name: str) -> bool:
    return re.search(r"(?<![A-Za-z0-9_.'])" + re.escape(name) + r"(?![A-Za-z0-9_'])", s) is not None


# ----- propositions as trees -----------------------------------------------------------------------------------

@dataclass
class P:
    kind: str                     # imp and or not forall exists match leaf
    parts: list = field(default_factory=list)
    text: str = ""
    binders: list = field(default_factory=list)
    arms: list = field(default_factory=list)   # match: [(pattern, P)]


def parse(s: str) -> P:
    s = strip_parens(s)
    if s.startswith("forall ") or s.startswith("exists "):
        binders, body = split_binders(s[7:])
        return P(s[:6], [parse(body)], binders=binders)
    if s.startswith("match ") and s.endswith(" end"):
        ends = [i for i, d, t in scan(s) if t == "end" and d == 0]
        if ends and ends[-1] == len(s) - 3:
            return parse_match(s)
    for op, kind in (("->", "imp"), ("<->", "iff"), ("\\/", "or"), ("/\\", "and")):
        sp = top_split(s, op)
        if sp:
            return P(kind, [parse(sp[0]), parse(sp[1])])
    if s.startswith("~"):
        return P("not", [parse(s[1:])])
    return P("leaf", text=s)


def parse_match(s: str) -> P:
    w = next(i for i, d, t in scan(s) if d == 1 and t == "with")
    scrutinee = s[6:w].strip()
    body = s[w + 4:-3].strip()
    arms = []
    pieces: list[str] = []
    last = 0
    for i, d, t in scan(body):
        if d == 0 and t == "|":
            pieces.append(body[last:i]); last = i + 1
    pieces.append(body[last:])
    for piece in pieces:
        piece = piece.strip()
        if not piece:
            continue
        sp = piece.split("=>", 1)
        arms.append((sp[0].strip(), parse(sp[1])))
    return P("match", text=scrutinee, arms=arms)


def flatten(p: P, kind: str) -> list[P]:
    if p.kind == kind:
        return flatten(p.parts[0], kind) + flatten(p.parts[1], kind)
    return [p]


def chain(p: P) -> tuple[list[P], P]:
    """H1 -> H2 -> ... -> C: the hypotheses and the conclusion."""
    hyps = []
    while p.kind == "imp":
        hyps.append(p.parts[0]); p = p.parts[1]
    return hyps, p


# ----- ranges: the values a binder can take, read from the proposition that pins it ----------------------------

@dataclass
class Range:
    names: list[str]
    expr: str          # a Rocq term of type list A (or list of triples for a split)
    split: bool = False


def range_of(names: list[str], facts: list[P], bound: set[str]) -> Range | None:
    """A range for the first of names that a fact pins, using only names already bound."""
    def ok(e: str, own: list[str]) -> bool:
        return not any(mentions(e, n) for n in own) and all(not mentions(e, n) or n in bound for n in names)
    for f in facts:
        if f.kind == "or":
            # `(exists row..., L = before ++ row :: after /\ ... /\ x = e) \/ (... /\ x = 1)` (Event Log's Invariant 4.2): x takes
            # the values each disjunct gives it, whichever holds; the test checks the disjunction itself again
            for x in names:
                e = or_values(x, f, bound | set(names) - {x})
                if e and ok(e, [x]):
                    return Range([x], e)
            continue
        if f.kind != "leaf":
            continue
        t = f.text
        sp = top_split(t, "=")
        if sp:
            lhs, rhs = strip_parens(sp[0]), strip_parens(sp[1])
            m = re.fullmatch(r"(\w+) \+\+ (\w+) :: (\w+)", rhs)
            if m and all(x in names for x in m.groups()) and ok(lhs, list(m.groups())):
                return Range(list(m.groups()), f"(qc_splits ({lhs}))", split=True)
            for x in names:
                for a, b in ((lhs, rhs), (rhs, lhs)):
                    m = re.fullmatch(r"(Some|inr|inl) " + re.escape(x), b)
                    if m and ok(a, [x]):
                        ctor = m.group(1)
                        other = {"Some": "None", "inr": "inl _", "inl": "inr _"}[ctor]
                        return Range([x], f"(match {a} with {ctor} {x} => cons {x} nil | {other} => nil end)")
            for x in names:
                for a, b in ((lhs, rhs), (rhs, lhs)):
                    if b == x and ok(a, [x]):
                        return Range([x], f"(cons ({a}) nil)")
        if t.startswith("In "):
            a = args_of(t[3:])
            if len(a) == 2:
                el, lst = strip_parens(a[0]), a[1]
                if el in names and ok(lst, [el]):
                    return Range([el], lst)
                m = re.fullmatch(r"([\w.]+) (\w+)", el)
                if m and m.group(2) in names and ok(lst, [m.group(2)]):
                    x, ctor = m.group(2), m.group(1)
                    return Range([x], f"(List.flat_map (fun y_ => match y_ with {ctor} {x} => cons {x} nil | _ => nil end) {lst})")
    return None


def equation_value(x: str, facts: list[P], known: set[str]) -> str | None:
    """`x = e` among the facts, e mentioning only names in known (and not x): e."""
    for f in facts:
        if f.kind != "leaf":
            continue
        sp = top_split(f.text, "=")
        if not sp:
            continue
        lhs, rhs = strip_parens(sp[0]), strip_parens(sp[1])
        for a, b in ((lhs, rhs), (rhs, lhs)):
            if a == x and not mentions(b, x) and all(w in known or not mentions(b, w) for w in set(WORD.findall(b))
                                                   if re.fullmatch(r"[a-z_][A-Za-z0-9_']*", w) and w not in KNOWN_WORDS):
                return b
    return None


KNOWN_WORDS = {"fun", "let", "match", "with", "end", "if", "then", "else", "in", "some", "none"}


def or_values(x: str, f: P, known: set[str]) -> str | None:
    """The values x takes under a disjunction: for each disjunct, the one its fact `x = e` gives (over the splits of a list its
    `exists` binds), joined; None where a disjunct pins x by none."""
    out = []
    for d in flatten(f, "or"):
        if d.kind == "exists":
            facts = flatten(d.parts[0], "and")
            names = [n for n, _ in d.binders]
            ranges, left, got = [], list(names), set(known)
            while left:
                r = range_of(left, facts, got)
                if not r:
                    return None
                ranges.append(r); got |= set(r.names); left = [n for n in left if n not in r.names]
            e = equation_value(x, facts, got)
            if e is None:
                return None
            expr = f"(cons ({e}) nil)"
            for r in reversed(ranges):
                if r.split:
                    b, t, a = r.names
                    expr = f"(List.flat_map (fun p_ => let '({b}, {t}, {a}) := p_ in {expr}) {r.expr})"
                else:
                    expr = f"(List.flat_map (fun {r.names[0]} => {expr}) {r.expr})"
            out.append(expr)
        else:
            e = equation_value(x, flatten(d, "and"), known)
            if e is None:
                return None
            out.append(f"(cons ({e}) nil)")
    return "(" + " ++ ".join(out) + ")" if out else None


# ----- propositions as booleans --------------------------------------------------------------------------------

@dataclass
class Ctx:
    preds: set[str]                       # Prop-valued definitions translated alongside, called as <name>_b
    laws: list[str] = field(default_factory=list)   # host laws taken, not decided


def cmp_leaf(t: str) -> str | None:
    m = re.fullmatch(r"\((.*)\)%Z", t)
    if not m:
        return None
    inner = m.group(1)
    for op, f in (("<=", "Z.leb {a} {b}"), (">=", "Z.leb {b} {a}"), ("<>", "negb (Z.eqb {a} {b})"), ("<", "Z.ltb {a} {b}"),
                  (">", "Z.ltb {b} {a}"), ("=", "Z.eqb {a} {b}")):
        sp = top_split(inner, op)
        if sp:
            return "(" + f.format(a=f"({sp[0]})", b=f"({sp[1]})") + ")"
    return None


def leaf_b(t: str, ctx: Ctx) -> str:
    t = strip_parens(t)
    if t == "True":
        return "true"
    if t == "False":
        return "false"
    c = cmp_leaf(t)
    if c:
        return c
    if t.startswith("Forall (fun "):
        a = args_of(t[7:])
        if len(a) != 2:
            raise Unstated(f"a Forall read as more than a predicate and a list: {t[:80]}")
        lam = strip_parens(a[0])
        m = re.fullmatch(r"fun (\w+) : ([^=]+?) => (.*)", lam)
        if not m:
            raise Unstated(f"a Forall predicate not of the form fun x : T => P: {lam[:80]}")
        return f"(List.forallb (fun {m.group(1)} : {m.group(2).strip()} => {to_b(parse(m.group(3)), ctx)}) {a[1]})"
    if t.startswith("In "):
        a = args_of(t[3:])
        if len(a) == 2:
            return f"(qc_mem ({a[0]}) {a[1]})"
    if t.startswith("NoDup "):
        # no two entries of the list are equal (Execution Contract Database 8: a read lists each event once)
        a = args_of(t[6:])
        if len(a) != 1:
            raise Unstated(f"a NoDup of more than a list: {t[:80]}")
        return f"(qc_nodup {a[0]})"
    m = re.match(r"(?:Stdlib\.Sorting\.Sorted\.)?StronglySorted ", t)
    if m:
        # every entry stands in the relation to every one after it (Invariant 5.2: the answer's sequence numbers rise)
        a = args_of(t[m.end():])
        rel = re.fullmatch(r"fun (\w+) (\w+) : ([^=]+?) => (.*)", strip_parens(a[0])) if len(a) == 2 else None
        if not rel:
            raise Unstated(f"a StronglySorted not of the form StronglySorted (fun a b : T => P) l: {t[:100]}")
        return (f"(qc_strongly_sorted (fun {rel.group(1)} {rel.group(2)} : {rel.group(3).strip()} => "
                f"{to_b(parse(rel.group(4)), ctx)}) {a[1]})")
    sp = top_split(t, "<>")
    if sp:
        return f"(negb (qc_eqb ({sp[0]}) ({sp[1]})))"
    sp = top_split(t, "=")
    if sp:
        return f"(qc_eqb ({sp[0]}) ({sp[1]}))"
    head = t.split(" ", 1)[0]
    if head.startswith("host_laws."):
        ctx.laws.append(head.split(".", 1)[1])
        return "true"
    if head in ctx.preds:
        return f"({head}_b {t.split(' ', 1)[1]})"
    raise Unstated(f"a proposition this reading does not decide: {t[:100]}")


def quant_b(p: P, ctx: Ctx, every: bool) -> str:
    """forall/exists in a proposition: each binder takes the range its body pins."""
    names = [n for n, _ in p.binders]
    types = dict(p.binders)
    body = p.parts[0]
    if every and body.kind == "iff" and len(names) == 1:
        return iff_b(p, names[0], types, ctx)
    facts = chain(body)[0] if every else flatten(body, "and")
    if not every and len(facts) == 1 and facts[0].kind == "and":
        facts = flatten(facts[0], "and")
    bound: set[str] = set()
    ranges: list[Range] = []
    left = list(names)
    while left:
        r = range_of(left, facts, bound)
        if not r:
            raise Unstated(f"no range for {', '.join(left)} in {'forall' if every else 'exists'}")
        ranges.append(r); bound |= set(r.names); left = [n for n in left if n not in r.names]
    out = to_b(body, ctx)
    fold = "List.forallb" if every else "List.existsb"
    for r in reversed(ranges):
        if r.split:
            b, t, a = r.names
            out = f"({fold} (fun p_ : (list {strip_parens(types[t])} * {strip_parens(types[t])} * list {strip_parens(types[t])}) => let '({b}, {t}, {a}) := p_ in {out}) {r.expr})"
        else:
            x = r.names[0]
            ann = f"{x} : {types[x]}" if types[x] else x
            out = f"({fold} (fun {ann} => {out}) {r.expr})"
    return out


def iff_b(p: P, x: str, types: dict, ctx: Ctx) -> str:
    """`forall x : T, <side> <-> <side>` where each side holds `In x <list>` as one of its conjuncts: x outside both lists makes
    both sides false, so x ranges over the two lists (the same tested again on every member)."""
    body = p.parts[0]
    lists = []
    for side in body.parts:
        got = None
        for c in flatten(side, "and"):
            if c.kind == "leaf" and c.text.startswith("In "):
                a = args_of(c.text[3:])
                if len(a) == 2 and strip_parens(a[0]) == x and not mentions(a[1], x):
                    got = a[1]
                    break
        if got is None:
            raise Unstated(f"no range for {x} in forall: a side of the iff holds no `In {x} <list>`")
        lists.append(got)
    ann = f"{x} : {types[x]}" if types[x] else x
    return f"(List.forallb (fun {ann} => {to_b(body, ctx)}) ({lists[0]} ++ {lists[1]}))"


def to_b(p: P, ctx: Ctx) -> str:
    if p.kind == "imp":
        return f"(implb {to_b(p.parts[0], ctx)} {to_b(p.parts[1], ctx)})"
    if p.kind == "and":
        return f"(andb {to_b(p.parts[0], ctx)} {to_b(p.parts[1], ctx)})"
    if p.kind == "or":
        return f"(orb {to_b(p.parts[0], ctx)} {to_b(p.parts[1], ctx)})"
    if p.kind == "not":
        return f"(negb {to_b(p.parts[0], ctx)})"
    if p.kind == "iff":
        return f"(Bool.eqb {to_b(p.parts[0], ctx)} {to_b(p.parts[1], ctx)})"
    if p.kind == "forall":
        return quant_b(p, ctx, True)
    if p.kind == "exists":
        return quant_b(p, ctx, False)
    if p.kind == "match":
        arms = " | ".join(f"{pat} => {to_b(q, ctx)}" for pat, q in p.arms)
        return f"(match {p.text} with {arms} end)"
    return leaf_b(p.text, ctx)


# ----- statements, read from the generated modules -------------------------------------------------------------

@dataclass
class Statement:
    name: str
    module: str
    rule: str
    body: str
    test: str = ""
    generated: list = field(default_factory=list)
    pinned: list = field(default_factory=list)
    laws: list = field(default_factory=list)
    why: str = ""


DEF = re.compile(r"^Definition (\w+)((?: \([^)]*\))*) : Prop :=\n(.*?)\.\n(?=\n|\Z)", re.S | re.M)


def read_module(path: Path):
    text = path.read_text()
    out = []
    for m in DEF.finditer(text):
        before = text[:m.start()].rstrip()
        rule = ""
        cm = re.search(r"\(\* ((?:(?!\(\*).)*?) \*\)$", before, re.S)
        if cm:
            rule = re.sub(r"\s+", " ", cm.group(1)).strip()
        out.append((m.group(1), m.group(2).strip(), strip_comments(m.group(3)), rule))
    return out


def gen_binder(name: str, ty: str, runtime: str) -> str:
    if strip_parens(ty) == runtime:
        return (f"forAllShrink qc_gen_runtime shrink (fun {name}_spec : qc_runtime_spec => "
                f"let {name} := qc_runtime {name}_spec in ")
    return f"forAllShrink arbitrary shrink (fun {name} : {ty} => "


def statement_test(st: Statement, binders, body: P, ctx: Ctx, runtime: str, element_lists: dict[str, str]) -> str:
    hyps, concl = chain(body)
    names = [n for n, _ in binders]
    types = dict(binders)
    generated: list[str] = []
    ranges: list[Range] = []
    bound: set[str] = set()
    left = list(names)
    # a binder no hypothesis pins is generated, unless a later one pins it from generated ones: take ranges to a
    # fixpoint, generating the earliest binder no fact can pin yet.
    while left:
        r = range_of(left, hyps, bound | set(generated))
        if r and not any(mentions(r.expr, n) for n in left if n not in r.names):
            ranges.append(r); bound |= set(r.names); left = [n for n in left if n not in r.names]
            continue
        g = left.pop(0)
        generated.append(g)
    # a record binder no hypothesis pins ranges over the read's records of its type: a counterexample among them is
    # one for every record (the statement says forall), and a record the read does not hold is rarely the case
    # the rule is about.
    read = next((n for n in generated if strip_parens(types[n]).endswith("_seam.Read")), None)
    for g in list(generated):
        el = element_lists.get(strip_parens(types[g]))
        if el and read and g != read:
            generated.remove(g)
            ranges.insert(0, Range([g], f"({el.format(r=read)})"))
    st.generated, st.pinned = generated, [n for r in ranges for n in r.names]
    reached = "true" if not hyps else " && ".join(to_b(h, ctx) for h in hyps)
    ok = to_b(body, ctx)

    def fold(expr: str, f: str) -> str:
        for r in reversed(ranges):
            if r.split:
                b, t, a = r.names
                T = strip_parens(types[t])
                expr = f"({f} (fun p_ : (list {T} * {T} * list {T}) => let '({b}, {t}, {a}) := p_ in {expr}) {r.expr})"
            else:
                x = r.names[0]
                expr = f"({f} (fun {x} : {types[x]} => {expr}) {r.expr})"
        return expr
    inner = f"(if {fold(f'({reached})', 'List.existsb')} then Some {fold(ok, 'List.forallb')} else None)"
    head = "".join(gen_binder(g, types[g], runtime) for g in generated)
    return head + inner + ")" * len(generated)


def build(atom: str, proof: Path, printed: Path):
    mod = atom.replace("-", "_")
    seam = (printed / "grace" / f"{mod}_seam.v").read_text()
    types_text = (printed / "grace" / f"{mod}.v").read_text()
    runtime = f"grace.{mod}_seam.Runtime"
    # the read's lists, by element type: a record binder no hypothesis pins ranges over the read's records
    element_lists = {}
    rd = re.search(r"Record Read : Type := Build_Read \{(.*?)\}\.", seam, re.S)
    if rd:
        for fname, fty in re.findall(r"(\w+) : \(list\) \(([\w.]+)\)", rd.group(1)):
            element_lists[fty] = f"grace.{mod}_seam.{fname} {{r}}"
    decls = []
    built = {}
    for src, text in ((f"grace.{mod}", types_text), (f"grace.{mod}_seam", seam)):
        for kind, name in re.findall(r"^(Inductive|Record) (\w+) :", text, re.M):
            if name != "Runtime":
                decls.append(f"{src}.{name}")
        # an inductive one of whose constructors carries another module's type of the same short name (Event Log's
        # journal event, Build_Event carrying grace.event_log.Event): QuickChick's derivation reads the argument as
        # the type itself and finds no constructor that does not recur ("oneof used with empty list"), so its
        # generator, shrinker and printer are built here from its constructors instead
        for m in re.finditer(r"^Inductive (\w+) : Type :=\n((?:\|.*\n?)+)", text, re.M):
            name, ctors = m.group(1), []
            for c in re.finditer(r"^\| (\w+) : ((?:forall \(_ : [^)]+\) , )*)\w+\.?$", m.group(2), re.M):
                ctors.append((c.group(1), re.findall(r"forall \(_ : ([^)]+)\) ,", c.group(2))))
            if any(a != name and a.split(".")[-1] == name for _, args in ctors for a in args):
                built[f"{src}.{name}"] = ctors
        # a record one of whose fields is a function (Credential's Read carries the check function the host runs at the
        # seam, string -> its answer; unit `proof: generated checks for Credential`): derivation draws no function and
        # decides no equality of one, so its generator, shrinker and printer are built here from its fields, the
        # function drawn as a table of answers with an answer for every other argument
        for m in re.finditer(r"^Record (\w+) : Type := (\w+) \{\n(.*?)^\}\.", text, re.M | re.S):
            fields = re.findall(r"^(\w+) : (.+?) ;$", m.group(3), re.M)
            if m.group(1) != "Runtime" and any(t.startswith("forall (_ :") for _, t in fields):
                built[f"{src}.{m.group(1)}"] = ("record", m.group(2), fields)
    statements: list[Statement] = []
    preds: dict[str, tuple[str, str, str]] = {}
    for form in FORMS:
        path = proof / f"{mod}_{form}.v"
        # a statement over any build of an action (`Section AnyBuild. Variable read : ...`) is tested of the printed function
        # of that name: the Variable becomes grace.<atom>_service.<name>, so no name of the section is left free
        section_vars = re.findall(r"^Variable (\w+) :", path.read_text(), re.M)
        for name, params, body, rule in read_module(path):
            if params:
                preds[name] = (params, body, f"{mod}_{form}")
            else:
                for v in section_vars:
                    body = re.sub(r"(?<![A-Za-z0-9_.'])" + re.escape(v) + r"(?![A-Za-z0-9_'])", f"grace.{mod}_service.{v}", body)
                statements.append(Statement(name, f"{mod}_{form}", rule, body))
    ctx = Ctx(set(preds))
    pred_defs = []
    for name, (params, body, module) in preds.items():
        try:
            pred_defs.append(f"Definition {name}_b {params} : bool :=\n  {to_b(parse(body), ctx)}.")
        except Unstated as e:
            ctx.preds.discard(name)
            pred_defs.append(f"(* {name}: unstated, {e} *)")
    for st in statements:
        try:
            p = parse(st.body)
            if p.kind != "forall":
                raise Unstated("a statement not of the form forall ..., ...")
            c = Ctx(ctx.preds)
            st.test = statement_test(st, p.binders, p.parts[0], c, runtime, element_lists)
            st.laws = sorted(set(c.laws))
        except Unstated as e:
            st.why = str(e)
    return statements, pred_defs, decls, built


def instance_name(d: str, decls: list[str]) -> str:
    """A type's own name, or, where two printed modules declare one name (Event Log's Event, the record and the
    journal's event), the module's last word before it: seam_Event."""
    short = d.split(".")[-1]
    if sum(x.split(".")[-1] == short for x in decls) > 1:
        return f"{d.split('.')[-2].split('_')[-1]}_{short}"
    return short


def built_record(d: str, ctor: str, fields: list[tuple[str, str]], name: str) -> list[str]:
    """A generator, a shrinker and a printer for a record with a function field (built in build()): each field drawn
    by its own type's generator, a function `forall (_ : A) , B` as a list of (A, B) answers and an answer for every
    other argument; no shrinking; the function printed by its answers on the strings the harness draws (qc_pool)."""
    owner = d.rsplit(".", 1)[0]
    xs = [f"a{i}" for i in range(len(fields))]
    args, g = [], None
    for x, (_, t) in zip(xs, fields):
        fm = re.fullmatch(r"forall \(_ : ([^)]+)\) , (.+)", t)
        args.append(f"(fun k_ => match List.find (fun p_ => qc_eqb (fst p_) k_) {x}_t with Some p_ => snd p_ | None => {x}_d end)"
                    if fm else x)
    g = f"returnGen ({owner}.{ctor} {' '.join(args)})"
    for x, (_, t) in reversed(list(zip(xs, fields))):
        fm = re.fullmatch(r"forall \(_ : ([^)]+)\) , (.+)", t)
        if fm:
            g = (f"bindGen (@arbitrary (list ({fm.group(1)} * {fm.group(2)})) _) (fun {x}_t => "
                 f"bindGen (@arbitrary ({fm.group(2)}) _) (fun {x}_d => {g}))")
        else:
            g = f"bindGen (@arbitrary ({t}) _) (fun {x} => {g})"
    shows = []
    for f, t in fields:
        fm = re.fullmatch(r"forall \(_ : ([^)]+)\) , (.+)", t)
        v = f"(List.map (fun s_ => (s_, {owner}.{f} x s_)) qc_pool)" if fm and fm.group(1) == "string" else \
            '"<fun>"%string' if fm else f"({owner}.{f} x)"
        shows.append(f'"{f} " ++ show {v}' if not (fm and fm.group(1) != "string") else f'"{f} <fun>"')
    return [
        f"(* {d}: built from its fields, since derivation draws no function and decides no equality of one. *)",
        f"#[global] Instance qc_gen_{name} : Gen {d} := {{| arbitrary := {g} |}}.",
        f"#[global] Instance qc_shrink_{name} : Shrink {d} := {{| shrink := fun _ => [] |}}.",
        f"#[global] Instance qc_show_{name} : Show {d} := {{| show := fun x => (\"{{\" ++ "
        + ' ++ "; " ++ '.join(shows) + ' ++ "}")%string |}.',
    ]


def built_instances(d: str, ctors: list[tuple[str, list[str]]], name: str) -> list[str]:
    """A generator, a shrinker and a printer for a type derivation cannot take, built from its constructors: each
    argument drawn by its own type's generator, one constructor chosen at random; no shrinking."""
    owner = d.rsplit(".", 1)[0]
    gens, shows = [], []
    for c, args in ctors:
        xs = [f"a{i}" for i in range(len(args))]
        g = f"returnGen ({owner}.{c} {' '.join(xs)})"
        for x, t in reversed(list(zip(xs, args))):
            g = f"bindGen (@arbitrary {t} _) (fun {x} => {g})"
        gens.append(g)
        shows.append(f"{owner}.{c} {' '.join(xs)} => (\"{c}\"" + "".join(f" ++ \" \" ++ show {x}" for x in xs) + ")%string")
    gen = gens[0] if len(gens) == 1 else f"oneOf_ ({gens[0]}) [" + "; ".join(f"({g})" for g in gens) + "]"
    return [
        f"(* {d}: built from its constructors, since derivation reads its argument of another module's type of the",
        "   same name as the type itself, and finds no constructor that does not recur. *)",
        f"#[global] Instance qc_gen_{name} : Gen {d} := {{| arbitrary := {gen} |}}.",
        f"#[global] Instance qc_shrink_{name} : Shrink {d} := {{| shrink := fun _ => [] |}}.",
        f"#[global] Instance qc_show_{name} : Show {d} := {{| show := fun x => match x with "
        + " | ".join(shows) + " end |}.",
    ]


def module_text(atom: str, statements: list[Statement], pred_defs: list[str], decls: list[str],
                built: dict | None = None) -> str:
    built = built or {}
    mod = atom.replace("-", "_")
    lines = [
        f"(* Generated by tools/grace/rocq_quickchick.py from the statements rocq_statements.py printed for {atom}:",
        "   each statement made a QuickChick test of the same meaning. Never edited. *)",
        "",
        "From QuickChick Require Import QuickChick.",
        "Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.",
        f"Require Import grace.{mod} grace.{mod}_seam grace.{mod}_service.",
        "Require Import " + " ".join(f"{mod}_{f}" for f in FORMS) + ".",
        f"Require Import {mod}_gen.",
        "Import ListNotations.",
        "",
        "(* Decidable equality, a printer and a generator for every type the printed modules declare (the runtime's",
        "   generator is the harness's own, in the gen module): QuickChick's derivation. *)",
    ]
    for d in decls:
        if isinstance(built.get(d), tuple):
            continue     # a record with a function field: no equality is decided
        lines.append(f"#[global] Instance qc_dec_{instance_name(d, decls)} : Dec_Eq {d}. Proof. dec_eq. Defined.")
    lines += [
        "(* unit, the argument of a constructor that carries none: QuickChick ships no generator for it, and its one",
        "   value is the generator; nor a printer. *)",
        "#[global] Instance qc_gen_unit : Gen unit := {| arbitrary := returnGen tt |}.",
        "#[global] Instance qc_shrink_unit : Shrink unit := {| shrink := fun _ => [] |}.",
        "#[global] Instance qc_show_unit : Show unit := {| show := fun _ => \"tt\"%string |}.",
    ]
    # QuickChick's derivation names a type's constructors unqualified: where two printed modules declare one name
    # (Event Log's Event), each module's types are derived with that module imported last, so its own names win.
    clash = any(instance_name(d, decls) != d.split(".")[-1] for d in decls)
    current = None
    for d in decls:
        owner = d.rsplit(".", 1)[0]
        if clash and owner != current:
            lines.append(f"Import {owner}.   (* its constructors' names, unqualified, are this module's *)")
            current = owner
        if isinstance(built.get(d), tuple):
            continue     # built after the derived ones, whose instances its fields draw on
        if d in built:
            lines += built_instances(d, built[d], instance_name(d, decls))
            continue
        lines.append(f"QCDerive (Arbitrary, Show) for {d}.")
    fun_recs = [d for d in decls if isinstance(built.get(d), tuple)]
    if fun_recs:
        lines.append("Definition qc_eqb {A} `{Dec_Eq A} (x y : A) : bool := (x = y)?.")
    for d in fun_recs:
        _, ctor, fields = built[d]
        lines += built_record(d, ctor, fields, instance_name(d, decls))
    lines += [
        "",
    ] + ([] if fun_recs else ["Definition qc_eqb {A} `{Dec_Eq A} (x y : A) : bool := (x = y)?."]) + [
        "Definition qc_mem {A} `{Dec_Eq A} (x : A) (l : list A) : bool := List.existsb (qc_eqb x) l.",
        "Fixpoint qc_nodup {A} `{Dec_Eq A} (l : list A) : bool :=",
        "  match l with [] => true | x :: r => andb (negb (qc_mem x r)) (qc_nodup r) end.",
        "Fixpoint qc_strongly_sorted {A} (r : A -> A -> bool) (l : list A) : bool :=",
        "  match l with [] => true | x :: t => andb (List.forallb (r x) t) (qc_strongly_sorted r t) end.",
        "Fixpoint qc_splits {A} (l : list A) : list (list A * A * list A) :=",
        "  match l with",
        "  | [] => []",
        "  | x :: r => ([], x, r) :: List.map (fun '(b, y, a) => (x :: b, y, a)) (qc_splits r)",
        "  end.",
        "",
        "(* The propositions the statements call, as booleans. *)",
    ]
    lines += pred_defs
    lines.append("")
    stated = [s for s in statements if s.test]
    for s in stated:
        lines.append(f"(* {s.rule} *)")
        lines.append(f"Definition qc_{s.name} : Checker := checker ({s.test}).")
    lines.append("")
    lines.append("Definition qc_suite : list (string * Checker) := [")
    lines.append(";\n".join(f'  ("{s.name}"%string, qc_{s.name})' for s in stated))
    lines.append("].")
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("atom")
    ap.add_argument("proof", type=Path)
    ap.add_argument("printed", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    statements, pred_defs, decls, built = build(a.atom, a.proof, a.printed)
    if a.out:
        a.out.write_text(module_text(a.atom, statements, pred_defs, decls, built))
    rows = [{"name": s.name, "module": s.module, "rule": s.rule, "stated": bool(s.test), "why": s.why,
             "generated": s.generated, "pinned": s.pinned, "laws": s.laws} for s in statements]
    if a.json:
        print(json.dumps(rows, indent=1))
    else:
        n = sum(r["stated"] for r in rows)
        print(f"rocq_quickchick: {a.atom}: {n} of {len(rows)} statements made tests")
        for r in rows:
            if not r["stated"]:
                print(f"  unstated {r['name']}: {r['why']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
