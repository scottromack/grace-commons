#!/usr/bin/env python3
"""The statement printer, one form: from a rule's resolved tree, the Rocq statement about the function Hydra's
coder printed for the rule's action (unit `proof: the statement is generated, tried on Task's refusals`;
assets/design/grammar-tree.md, *The Rocq route after its first proof*). A statement is generated and never
written: one statement form is designed once for each form of rule, and every rule of that form reuses it.

    python3 tools/grace/rocq_statements.py library/atoms/task.idd <printed coq root> [--out <file.v>]
                                           [--pretest <json>] [--json]

<printed coq root> is the folder Hydra's coder printed the atom's modules into (`grace/<atom>.v`,
`grace/<atom>_seam.v`, `grace/<atom>_service.v`). Every name a statement uses is read there: a name the printed
modules do not define stops that rule, and the rule is reported `unstated` with why. Nothing is guessed.

The one form printed: `IF <condition> THEN [Action] MUST answer <refusal>`, where the refusal is one the action's
refuses line lists. Its statement: for every call, where no refusal the refuses line lists before this one holds
(Execution Contract, the refusal order), the condition holds, and the record the condition reads is the one the
call's key addresses, the printed function answers that refusal, the left side of its answer, which carries no
write. A refusal listed before it is assumed not to hold; another rule answering the same refusal is not, since
the answer is the same whichever of them holds, so the statement says more.

How each piece of a condition reads in Rocq, the Execution Contract's layer and nothing of one atom:
- an input is the function's parameter of the same name; a field of the addressed record is the record's field;
- `X EQUALS blank` is the runtime's blank test of X, `X is malformed` its malformed test (the seam's Runtime);
- `X EQUALS Y`, `X DOES NOT EQUAL Y` are Rocq's own equality, so a proof needs what `equal` means for the type
  (a trusted equality statement, read by a person);
- `X EXCEEDS <bound>` is the length of X, as Rocq counts a string, above the bound the runtime carries;
- the normalized X is the runtime's normalize of X (Term description: the description policy);
- `no <record> EXISTS for the <key>` is: no record the read holds carries the key the call carries;
- `X matches a <record> in the <set> of Y` reads the page's own Term matches and Term <set>, in the forms
  lower_actions.py reads them, as a record of the read that is in the set and matches;
- the addressed record is the first record the read holds that carries the call's key (the lookup by key).
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import resolve as R  # noqa: E402
from lower_types import camel, lower_camel  # noqa: E402

FORM = "IF <condition> THEN [Action] MUST answer <refusal>"


class Unstated(Exception):
    def __init__(self, why: str):
        super().__init__(why)
        self.why = why


# ---------------------------------------------------------------- the printed modules

def _balanced(s: str, i: int) -> int:
    """The index just past the parenthesis group that opens at s[i]."""
    depth = 0
    for j in range(i, len(s)):
        if s[j] == "(":
            depth += 1
        elif s[j] == ")":
            depth -= 1
            if depth == 0:
                return j + 1
    raise ValueError("unbalanced")


class Printed:
    """The names the coder printed for one atom, read from its three modules."""

    def __init__(self, root: Path, atom: str):
        self.atom = atom
        self.mods = {m: f"grace.{m}" for m in (atom, f"{atom}_seam", f"{atom}_service")}
        self.text: dict[str, str] = {}
        self.names: set[str] = set()
        self.field_type: dict[str, str] = {}         # qualified field accessor -> its printed type
        self.ctors: dict[str, list[str]] = {}        # qualified inductive type -> its qualified constructors
        for m, q in self.mods.items():
            p = root / "grace" / f"{m}.v"
            if not p.exists():
                raise SystemExit(f"rocq_statements: no printed module {p}")
            t = p.read_text(encoding="utf-8")
            self.text[m] = t
            for n in re.findall(r"^Definition (\w+)", t, re.M):
                self.names.add(f"{q}.{n}")
            for rec, ctor, body in re.findall(r"^Record (\w+) : Type := (\w+) \{\n(.*?)^\}\.", t, re.M | re.S):
                self.names |= {f"{q}.{rec}", f"{q}.{ctor}"}
                for fn, ft in re.findall(r"^(\w+) : (.+?) ;$", body, re.M):
                    self.names.add(f"{q}.{fn}")
                    self.field_type[f"{q}.{fn}"] = ft.strip()
            for ind, body in re.findall(r"^Inductive (\w+) : Type :=\n(.*?)\.\n", t, re.M | re.S):
                cs = [f"{q}.{c}" for c in re.findall(r"^\| (\w+) :", body, re.M)]
                self.names.add(f"{q}.{ind}")
                self.names |= set(cs)
                self.ctors[f"{q}.{ind}"] = cs

    def need(self, name: str) -> str:
        if name not in self.names:
            raise Unstated(f"the printed modules define no {name}")
        return name

    def params(self, fn: str) -> list[tuple[str, str]]:
        """The printed function's parameters, (name, type), in order: the leading `fun (x : T) =>` chain."""
        t = self.text[f"{self.atom}_service"]
        m = re.search(rf"^Definition {re.escape(fn)} :.*?:= ", t, re.M)
        if not m:
            raise Unstated(f"the printed service defines no function {fn}")
        i, out = m.end(), []
        while t.startswith("fun (", i):
            j = _balanced(t, i + 4)
            name, typ = t[i + 5:j - 1].split(" : ", 1)
            out.append((name, typ))
            if not t.startswith(" => ", j):
                break
            i = j + 4
        return out


# ---------------------------------------------------------------- the printer

@dataclass
class Rule:
    label: str
    text: str
    action: R.Action
    member: str
    cond: dict
    line: int


@dataclass
class Statement:
    label: str
    name: str
    text: str
    action: str
    member: str
    hyps: list[str] = field(default_factory=list)


class Printer:
    def __init__(self, page: Path, pretest: dict, printed: Path):
        self.page = page
        self.lx = R.build_lexicon(page)
        self.atom = page.stem.replace("-", "_")
        self.pr = Printed(printed, self.atom)
        self.ns = f"grace.{self.atom}"
        self.seam = f"{self.ns}_seam"
        self.svc = f"{self.ns}_service"
        self.rec_t = self.pr.need(f"{self.ns}.{camel(self.lx.record)}")
        self.addressed = lower_camel(self.lx.record)
        self.key = self.lx.key
        text = R.above_status(page.read_text(encoding="utf-8"))
        lines = {m.group(1): i for i, l in enumerate(text.splitlines(), 1)
                 if (m := re.match(r"^([A-Z][\w ]*? \d+): ", l))}
        rule_text = {m.group(1): m.group(2) for m in re.finditer(r"^([A-Z][\w ]*? \d+): (.+)$", text, re.M)}
        resolved = {r["label"]: r for r in R.run(page, pretest)}
        self.rules: list[Rule] = []        # every rule of the form, in page order
        self.others: list[dict] = []       # every other code-bearing rule, with its form
        for row in pretest["rows"]:
            lab = row["label"]
            r = resolved.get(lab)
            if not r or r.get("kind") != "code":
                continue
            if r.get("verdict") != "resolved":
                self.others.append({"label": lab, "form": "not resolved", "why": r.get("why", r.get("verdict"))})
                continue
            tree = R.parse_tree(row["tree"])
            subj = tree[2] if tree[0] == "RIf" else tree[1]
            acts = R.subject_actions(R.words_of(subj[1]), self.lx)
            form = self.form_of(r, acts)
            if form == FORM:
                sh = r["shapes"]
                i = [s["shape"] for s in sh].index("effect")
                self.rules.append(Rule(lab, rule_text.get(lab, ""), acts[0], sh[i + 1]["detail"]["member"],
                                       r["cond"], lines.get(lab, 0)))
            else:
                self.others.append({"label": lab, "form": form})

    # ---- which form a rule stands in ------------------------------------------------------------------
    def form_of(self, r: dict, acts: list[R.Action]) -> str:
        sh = r["shapes"]
        kinds = [s["shape"] for s in sh]
        effects = [s for s in sh if s["shape"] == "effect"]
        if len(effects) != 1:
            return "several obligations"
        e = effects[0]["detail"]
        verb, modal = e["verb"], e["modal"]
        objs = sh[kinds.index("effect") + 1:]
        cond = "IF <condition> THEN " if r.get("cond") else ""
        if verb == "answer" and modal == "Must":
            if len(acts) == 1 and r.get("cond") and len(objs) == 1 and objs[0]["shape"] == "member" \
                    and objs[0]["detail"].get("member") in acts[0].refuses:
                return FORM
            if len(objs) == 1 and objs[0]["shape"] == "member" and acts and \
                    objs[0]["detail"].get("member") in acts[0].answers:
                return f"{cond}[Action] MUST answer <its answer>"
            return f"{cond}[Action] MUST answer <records or fields>"
        if modal == "MustNot":
            return f"{cond}[Action] MUST NOT {verb}"
        return f"{cond}[Action] MUST {verb} <effect>"

    # ---- values ---------------------------------------------------------------------------------------
    def rt(self, piece: str) -> str:
        return self.pr.need(f"{self.seam}.runtime_{piece}")

    def fld(self, phrase: str, of: str) -> str:
        if phrase not in self.lx.fields:
            raise Unstated(f"no field {phrase!r}")
        acc = self.pr.need(f"{self.ns}.{self.addressed}_{lower_camel(self.lx.fields[phrase])}")
        return f"{acc} {of}"

    def records(self) -> str:
        return f"{self.pr.need(f'{self.seam}.read_{lower_camel(self.lx.records)}')} read"

    def member(self, d: dict) -> str:
        of = d.get("of")
        if of not in self.lx.fields:
            raise Unstated(f"a member of {of!r}, which is no field")
        acc = f"{self.ns}.{self.addressed}_{lower_camel(self.lx.fields[of])}"
        typ = self.pr.field_type.get(self.pr.need(acc))
        ctor = f"{typ}_{camel(d['member'])}"
        if ctor not in self.pr.ctors.get(typ, []):
            raise Unstated(f"the printed type {typ} has no constructor {ctor}")
        return f"{ctor} tt"

    def value(self, sh: dict, env: dict) -> str:
        d = sh.get("detail") or {}
        s = sh["shape"]
        if s == "input":
            name = lower_camel(d["input"])
            if name not in env["params"]:
                raise Unstated(f"the printed function takes no parameter {name}")
            return name
        if s == "field" and d.get("which") == "addressed" and d.get("record") == self.lx.record:
            env["reads_addressed"] = True
            return self.fld(d["field"], self.addressed)
        if s == "derived" and d.get("by") == "normalize":
            return f"({self.rt('normalize')} rt {self.value(d['of'], env)})"
        if s == "member" and d.get("of") in self.lx.fields:
            return f"({self.member(d)})"
        if s == "constant" and d.get("bound"):
            return f"({self.rt(lower_camel(d['bound']))} rt)"
        raise Unstated(f"no statement form for the {s} shape {sh.get('text')!r}")

    # ---- conditions, as Rocq propositions: (positive, negated) ---------------------------------------------
    def clause(self, c: dict, env: dict) -> tuple[str, str]:
        if "cmp" in c:
            op, left, right = c["cmp"], c["left"], c["right"]
            rd = right.get("detail") or {}
            if op in ("Equals", "NotEquals") and right["shape"] == "constant" and rd.get("constant") == "blank":
                t = f"{self.rt('isBlank')} rt {self.value(left, env)}"
                pos, neg = f"{t} = true", f"{t} = false"
                return (pos, neg) if op == "Equals" else (neg, pos)
            if op in ("Equals", "NotEquals"):
                a, b = self.value(left, env), self.value(right, env)
                pos, neg = f"{a} = {b}", f"{a} <> {b}"
                return (pos, neg) if op == "Equals" else (neg, pos)
            if op in ("Exceeds", "NotExceeds") and right["shape"] == "constant" and rd.get("bound") \
                    and re.search(r"\blength\b", rd.get("term", "")):
                a = f"Z.of_nat (String.length {self.value(left, env)})"
                b = self.value(right, env)
                pos, neg = f"({a} > {b})%Z", f"({a} <= {b})%Z"
                return (pos, neg) if op == "Exceeds" else (neg, pos)
            raise Unstated(f"no statement form for the comparison {op} of {right.get('text')!r}")
        if "pred" in c:
            p = c["pred"]
            d = p.get("detail") or {}
            if d.get("predicate") == "malformed" and d["of"]["shape"] == "input":
                t = f"{self.rt('isMalformed')} rt {self.value(d['of'], env)}"
                pos, neg = f"{t} = true", f"{t} = false"
                return (neg, pos) if d.get("negated") else (pos, neg)
            if d.get("predicate") == "matches":
                pos = self.matches(d, env)
                return (f"~ ({pos})", pos) if d.get("negated") else (pos, f"~ ({pos})")
            raise Unstated(f"no statement form for the predicate {p.get('text')!r}")
        raise Unstated(f"no statement form for the clause {json.dumps(c)[:80]}")

    def matches(self, d: dict, env: dict) -> str:
        """`X matches a <record> in the <set> of Y`: a record the read holds, in the set Term <set> defines, whose
        field matches X by Term matches (`the normalized form of the one EQUALS the normalized form of the other`)."""
        r = d.get("right") or {}
        rd = r.get("detail") or {}
        filt = rd.get("filter") or {}
        if r.get("shape") != "lookup" or "in" not in filt or rd.get("record") != self.lx.record:
            raise Unstated(f"a match against {r.get('text')!r}")
        st = self.lx.terms.get(filt["in"], "")
        m = re.match(r"of one (\w[\w ]*?), the \w+ that carry the \1's ([\w ]+?) and whose ([\w ]+?) EQUALS (\w+)", st)
        if not m:
            raise Unstated(f"Term {filt['in']} is in no set form the printer reads")
        _, carry, whose, mem = m.groups()
        mt = self.lx.terms.get("matches", "")
        if "the normalized form of the one EQUALS the normalized form of the other" not in mt:
            raise Unstated("Term matches is in no form the printer reads")
        mf = re.match(r"of two ([\w ]+?)s\b", mt)
        if not (mf and mf.group(1) in self.lx.fields):
            raise Unstated("Term matches names no field it compares")
        o = "o"
        norm = self.rt("normalize")
        parts = [f"In {o} ({self.records()})",
                 f"{self.fld(carry, o)} = {self.value(filt['of'], env)}",
                 f"{self.fld(whose, o)} = ({self.member({'member': mem, 'of': whose})})"]
        if rd.get("quant") == "another":
            env["reads_addressed"] = True
            parts.append(f"{self.fld(self.key, o)} <> {self.fld(self.key, self.addressed)}")
        elif rd.get("quant"):
            raise Unstated(f"a lookup quantified {rd['quant']!r}")
        parts.append(f"{norm} rt {self.value(d['left'], env)} = {norm} rt ({self.fld(mf.group(1), o)})")
        return f"(exists {o} : {self.rec_t}, " + " /\\ ".join(parts) + ")"

    def absence(self, c: dict, env: dict) -> bool:
        """`no <record> EXISTS for the <key>`, the key the call carries."""
        if "exists" not in c:
            return False
        rec, key = (c["exists"] + [None, None])[:2]
        if not (rec and key and rec["text"] == f"no {self.lx.record}"
                and (key.get("detail") or {}).get("input") == self.key):
            raise Unstated(f"an EXISTS clause in no absence form: {json.dumps(c)[:80]}")
        if lower_camel(self.key) not in env["params"]:
            raise Unstated(f"the printed function takes no parameter {lower_camel(self.key)}")
        return True

    def conjuncts(self, c: dict) -> list[dict]:
        if "and" in c:
            return c["and"]
        if "or" in c:
            raise Unstated("a condition joined by OR")
        return [c]

    def bind(self) -> list[tuple[str, str]]:
        k = self.fld(self.key, "r")
        return [(f"the {self.lx.record} the call addresses: the first of the read's {self.lx.records} that carries "
                 f"the {self.key} the call carries", f"{self.records()} = before ++ {self.addressed} :: after"),
                ("", f"Forall (fun r : {self.rec_t} => {k} <> {lower_camel(self.key)}) before"),
                ("", f"{self.fld(self.key, self.addressed)} = {lower_camel(self.key)}")]

    # ---- one statement --------------------------------------------------------------------------------
    def statement(self, rule: Rule) -> Statement:
        act = rule.action
        fn = lower_camel(act.name)
        self.pr.need(f"{self.svc}.{fn}")
        params = self.pr.params(fn)
        names = [n for n, _ in params]
        want = ["rt", "read"] + [lower_camel(i) for i in act.inputs]
        if names != want:
            raise Unstated(f"the printed {fn} takes ({', '.join(names)}), where the signature gives "
                           f"({', '.join(want)})")
        env: dict = {"params": set(names)}
        rej = self.pr.need(f"{self.seam}.{camel(act.name)}Rejection_{camel(rule.member)}")
        idx = act.refuses.index(rule.member)
        earlier = [g for g in self.rules if g.action.name == act.name and act.refuses.index(g.member) < idx]
        earlier.sort(key=lambda g: (act.refuses.index(g.member), g.line))
        hyps: list[tuple[str, str]] = []
        bound = False
        for g in earlier:
            if self.absence(g.cond, env):
                hyps += self.bind()
                bound = True
                continue
            cs = [self.clause(c, env) for c in self.conjuncts(g.cond)]
            neg = cs[0][1] if len(cs) == 1 else "~ (" + " /\\ ".join(p for p, _ in cs) + ")"
            hyps.append((f"not {g.label}: {self.cond_text(g)}", neg))
        own: list[tuple[str, str]] = []
        if self.absence(rule.cond, env):
            k = self.fld(self.key, "r")
            own.append((f"{rule.label}: {self.cond_text(rule)}",
                        f"Forall (fun r : {self.rec_t} => {k} <> {lower_camel(self.key)}) ({self.records()})"))
        else:
            for i, c in enumerate(self.conjuncts(rule.cond)):
                own.append((f"{rule.label}: {self.cond_text(rule)}" if i == 0 else "", self.clause(c, env)[0]))
        if env.get("reads_addressed") and not bound:
            hyps += self.bind()
            bound = True
        hyps += own
        binders = " ".join(f"({n} : {t})" for n, t in params)
        if bound:
            binders += f" (before after : list {self.rec_t}) ({self.addressed} : {self.rec_t})"
        name = re.sub(r"\W+", "_", rule.label.lower())
        lines = [f"(* {rule.label}: {rule.text} *)", f"Definition {name} : Prop :=", f"  forall {binders},"]
        for why, h in hyps:
            if why:
                lines.append(f"    (* {why} *)")
            lines.append(f"    {h} ->")
        call = " ".join(["rt", "read"] + [lower_camel(i) for i in act.inputs])
        lines.append(f"    {self.svc}.{fn} {call} = inl ({rej} tt).")
        return Statement(rule.label, name, "\n".join(lines), act.name, rule.member, [h for _, h in hyps])

    def cond_text(self, rule: Rule) -> str:
        m = re.match(r"IF (.+?) THEN ", rule.text)
        return m.group(1) if m else ""

    def run(self) -> tuple[list[Statement], list[dict]]:
        out, unstated = [], []
        for r in self.rules:
            try:
                out.append(self.statement(r))
            except Unstated as e:
                unstated.append({"label": r.label, "why": e.why})
        return out, unstated

    def module(self, stmts: list[Statement]) -> str:
        head = [f"(* Generated from library/{self.page.parent.name}/{self.page.name} by tools/grace/rocq_statements.py: one "
                f"statement for each rule",
                f"   of the form `{FORM}`, about the function Hydra's coder",
                f"   printed ({self.svc}). Never edited: a statement changes only when its rule or the printer does. *)",
                "",
                "Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.",
                f"Require Import {self.ns} {self.seam} {self.svc}.",
                ""]
        return "\n".join(head + [s.text + "\n" for s in stmts])


def pretest_of(page: Path) -> dict:
    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)],
                       capture_output=True, text=True, check=True)
    return json.loads(p.stdout)


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 2
    page, printed = Path(argv[1]), Path(argv[2])
    pre = json.loads(Path(argv[argv.index("--pretest") + 1]).read_text()) if "--pretest" in argv else pretest_of(page)
    pr = Printer(page, pre, printed)
    stmts, unstated = pr.run()
    if "--out" in argv:
        Path(argv[argv.index("--out") + 1]).write_text(pr.module(stmts), encoding="utf-8")
    if "--json" in argv:
        print(json.dumps({"form": FORM, "stated": [s.label for s in stmts], "unstated": unstated,
                          "others": pr.others}, indent=1))
        return 0
    for u in unstated:
        print(f"{u['label']}: unstated — {u['why']}")
    forms: dict[str, int] = {}
    for o in pr.others:
        forms[o["form"]] = forms.get(o["form"], 0) + 1
    print(f"rocq_statements: {len(stmts)} of {len(pr.rules)} rules of the form `{FORM}` stated; "
          f"{len(pr.others)} code-bearing rules in other forms")
    for f, n in sorted(forms.items(), key=lambda x: -x[1]):
        print(f"  {n:3d}  {f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
