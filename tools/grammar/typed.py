#!/usr/bin/env python3
"""The typed grammar over one page (the council's assets/design/spec-first/step-1.md, items 1 to 6).

    python3 tools/grammar/typed.py library/atoms/list.idd [--keep <dir>] [--json]
    python3 tools/grammar/typed.py library/atoms/list.idd --say "<one rule's sentence>"   # its typed trees

Two passes, one grammar (tools/grammar/GraceTyped.gf and GraceTypedEng.gf, which name no spec):

  1. Every line of a fixed form the page holds that stands alone (the need and the offer line, the Vocabulary's lists)
     is parsed as a `Line`, and every term entry as one `Entry`: its heading and the lines of its form under it (Kind,
     Field of, Member of, Role, Projection), or an action's heading, `Kind: Operation` and its signature, the first
     fence under the heading (three lines; two for a read that refuses nothing). A line break inside an entry is the
     token ¶. Each is printed back and must give one tree that prints back to its own lines. The lines and the
     entries of no action are parsed first; the records, fields and members they declare are constants, and an
     action's answer arm is one of them or its entry has no tree. So an action's marker, its signature and its
     arms are tied by the place of the tree, and no word is lowercased, joined or compared.
  2. The page's lexicon, GraceTypedLex, is written from those trees: its actions, inputs, refusals, answers,
     records, fields, bounds and actors, each a constant of the type the grammar gives it. Then each rule is
     parsed as a `Rule` against that lexicon. A name no declaration gives has no constant, so a phrase that
     says it fails where it stands.

No word comes from DictEng and no table of names stands in this file: what a phrase names is what a tree
says. What this file does beside carrying trees is listed in `DECIDED`, which the report prints: that list
is empty when the design is met.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from collections import OrderedDict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import grammar  # noqa: E402
from grammar import fun_name, gf_str  # noqa: E402

ir = grammar.ir

# the four places of step-1.md item 5, and the fifth kind (a rule no run gives a meaning yet), by the constructor that roots a rule's tree
PLACES = OrderedDict([
    ("PRun", "run by the interpreter"),
    ("PChk", "checked against the declarations"),
    ("PHst", "a host rule, a hypothesis by name"),
    ("PHist", "a statement over every history"),
    ("PLat", "a rule of one call no run gives a meaning yet"),
])
# the fifth list (step-1.md, *The fifth list*): the families of rules that stand outside the 31
LEFT_TO_OTHERS = ("Non-goal", "Capability requirement", "Composition note", "External check")

PUNCT = set("(),:;|_—¶.=")
NONE = "none"
OK = "ok"          # the one word the tool holds: the Execution Contract says it for every specification
MARKER = re.compile(r"\[[^\]\n]+\]")
SIG_CALL = re.compile(r"^[a-z][a-z0-9_]*\(.*\)$")
LINE_FORMS = re.compile(r"^(Kind|Field of|Member of|Parameter of|Role|Projection|Wire):\s+\S")
JOINED_FORMS = ("Member of", "Parameter of")      # the lines that name several things joined by a comma and `and`
AND = "AND"                                         # `and` on those lines, a connective and no word of a name
CARRYING = "CARRYING"                               # `, carrying` on a Term records line: the older form's clause, no word of a gloss
TERM_FORMS = re.compile(r"^Term (need|offer) \S+:|^Term (actors|records|record verbs|value sets|bounds|cited):")


# ------------------------------------------------------------------------------------------------ the page's lines
def decl_tokens(line: str) -> list[str]:
    """The tokens of a declaration line: a word, a hyphenated word, a code span, a number, a possessive, a dash
    or punctuation. An identifier of a signature breaks at its underscore (`list_id` is `list`, `_`, `id`)."""
    line = line.strip()
    if line.endswith("."):
        line = line[:-1]
    joined = line.startswith(JOINED_FORMS)
    records = line.startswith("Term records:")
    out = []
    path = line.startswith("Projection:")        # a path into a structured field, `authority.type`, is one word (a sub-field is no input of a signature)
    for m in re.finditer(r"#{3,4}|`[^`\n]+`|\d[\d,]*\d|\d+|" + (r"[A-Za-z][A-Za-z-]*(?:\.[A-Za-z][A-Za-z-]*)+|" if path else "") + r"[A-Za-z][A-Za-z-]*|'s\b|—|[(),:;|_]|\S", line):
        t = m.group(0).replace(" ", "_") if m.group(0).startswith("`") else m.group(0)
        if records and t == "carrying" and out and out[-1] == ",":
            out[-1] = CARRYING
            continue
        out.append(AND if joined and t == "and" and out and out[-1] != ":" else t)
    return out


def kind_follows(lines: list[str], i: int) -> int | None:
    """A heading's entry is its `Kind:` line, which is the next line or follows a paragraph: the lines between are
    passed over and counted (the number is returned), never read. A heading, a fence or the end of the page before
    a `Kind:` line leaves no entry (None). `i` is the index of the line after the heading."""
    n = 0
    for x in lines[i:]:
        if re.match(r"^#{1,6} ", x) or x.startswith("```"):
            return None
        if re.match(r"^Kind:\s+\S", x):
            return n
        if x.strip():
            n += 1
    return None


def decl_lines(text: str) -> list[dict]:
    """Each line of a fixed form, with its line number, its text, the fence it stands in and the entry it belongs to.
    An entry is a heading whose `Kind:` line is the next line or follows a paragraph (the term entry's form,
    how/spec-format.md *The term entry*; the paragraph is passed over and counted) and every line of its form down to the next heading; an action's signature is the first fence under its
    heading (*The tree order*, 5). A line of an entry's form with no entry above it has `entry` None."""
    lines = text.split("\n")
    out, fence, in_fence, entry, n_entry, entry_fences = [], 0, False, None, 0, 0
    for i, raw in enumerate(lines, 1):
        s = raw.strip()
        if raw.startswith("```"):
            in_fence = not in_fence
            if in_fence:
                fence += 1
                entry_fences += 1
            continue
        if in_fence:
            if entry is None or entry_fences != 1:
                continue
            if SIG_CALL.match(s):
                out.append({"no": i, "text": s, "fence": fence, "form": "sig call", "entry": entry})
            elif s.startswith("answers "):
                out.append({"no": i, "text": s, "fence": fence, "form": "sig answers", "entry": entry})
            elif s.startswith("refuses "):
                out.append({"no": i, "text": s, "fence": fence, "form": "sig refuses", "entry": entry})
            continue
        m = re.match(r"^(#{1,6}) (.+)$", raw)
        if m:
            passed = kind_follows(lines, i) if len(m.group(1)) in (3, 4) else None
            if passed is not None:
                entry, entry_fences = n_entry, 0
                n_entry += 1
                out.append({"no": i, "text": raw.strip(), "fence": 0, "form": "heading", "entry": entry,
                            "paragraph": passed})
            else:
                entry = None
            continue
        if LINE_FORMS.match(raw):
            out.append({"no": i, "text": raw.strip(), "fence": 0, "form": raw.split(":")[0].strip(), "entry": entry})
        elif TERM_FORMS.match(raw):
            out.append({"no": i, "text": raw.strip(), "fence": 0, "form": raw.split(":")[0].strip(), "entry": None})
    return out


# ------------------------------------------------------------------------------------------------ gf trees
class Tree:
    """A tree as gf prints it: a name, its arguments, and whether it stands as an implicit argument."""

    def __init__(self, name: str, args: list["Tree"], implicit: bool = False):
        self.name, self.args, self.implicit = name, args, implicit

    def __repr__(self) -> str:
        return self.name + "".join(" " + (f"({a!r})" if a.args else repr(a)) for a in self.args)


def read_tree(s: str) -> Tree:
    toks = re.findall(r"[(){}]|[^\s(){}]+", s)
    pos = 0

    def one() -> Tree:
        nonlocal pos
        t = toks[pos]
        if t == "(":
            pos += 1
            node = app()
            pos += 1                                            # the closing parenthesis
            return node
        if t == "{":
            pos += 1
            node = one()
            node.implicit = True
            pos += 1
            return node
        pos += 1
        return Tree(t, [])

    def app() -> Tree:
        nonlocal pos
        head = toks[pos]
        pos += 1
        args = []
        while pos < len(toks) and toks[pos] not in (")", "}"):
            args.append(one())
        return Tree(head, args)

    pos = 0
    top = app() if toks[0] not in "({" else one()
    return top


def elems(t: Tree, base: int = 1) -> list[Tree]:
    """The members of a gf list tree (BaseX x, ConsX x rest; a list of a category with indices takes them first, and a
    list of at least two has two members in its Base). Taken from the end, so an index in front is not a member."""
    out = []
    while t.name.startswith("Cons"):
        out.append(t.args[-2])
        t = t.args[-1]
    return out + t.args[len(t.args) - base:]


def explicit(t: Tree) -> list[Tree]:
    return [a for a in t.args if not a.implicit]


def constants(t: Tree) -> list[str]:
    out = [t.name] if not t.args else []
    for a in t.args:
        out += constants(a)
    return out


def constructors(t: Tree) -> list[str]:
    out = [t.name]
    for a in t.args:
        out += constructors(a)
    return out


# ------------------------------------------------------------------------------------------------ running gf
def one_of_each(trees: list[str]) -> list[str]:
    """Trees that differ only in an index the tree does not carry are one tree: a rule that names no input (`[A] MUST answer ok.`) has the mode
    `Bare` and `Carried` alike, and the implicit `{m}` (and the mode a list category takes first) is all that tells the two apart."""
    seen, out = set(), []
    for t in trees:
        key = re.sub(r"\b(Bare|Carried)\b", "M", re.sub(r"\{[^{}]*\}", "", t))
        if key not in seen:
            seen.add(key)
            out.append(t)
    return out


def parse_many(pgf: Path, items: list[tuple[str, list[str]]], cat: str, lang: str) -> dict[str, dict]:
    cmds = []
    for label, toks in items:
        cmds += [f"ps {gf_str('@@ ' + label)}", f"p -cat={cat} -lang={lang} {gf_str(' '.join(toks))}"]
    res = {}
    for label, lines in grammar.collect(grammar.run_gf(pgf, cmds), "p").items():
        bad = [i for i, ln in enumerate(lines) if ln.startswith(("The parser failed", "The sentence is not complete",
                                                                  "The parsing is successful but the type checking"))]
        err = None
        if bad:
            err = " ".join(lines[bad[0]:bad[0] + 4])
        trees = [ln for i, ln in enumerate(lines) if not bad or i < bad[0]]
        res[label] = {"trees": one_of_each(trees), "error": err}
    return res


def linearize_many(pgf: Path, lang: str, trees: dict[str, str]) -> dict[str, str]:
    return grammar.linearize_many(pgf, lang, trees)


def linearize_all(pgf: Path, lang: str, trees: dict[str, str]) -> dict[str, list[str]]:
    """Every way a tree is said, the first spelling first (a form with an older spelling beside it says both)."""
    cmds = []
    for label, t in trees.items():
        cmds += [f"ps {gf_str('@@ ' + label)}", f"l -all -lang={lang} {t}"]
    return grammar.collect(grammar.run_gf(pgf, cmds), "l")


def compile_pgf(out: Path, top: str, names: list[str]) -> Path:
    gf, env = grammar.gf_bin()
    r = subprocess.run([gf, "-make", "--output-dir", str(out), str(out / top)], capture_output=True, text=True,
                       cwd=out, env=env)
    pgf = out / (top.replace("Eng.gf", "") + ".pgf")
    if r.returncode != 0 or not pgf.exists():
        raise SystemExit("gf -make failed:\n" + r.stdout + r.stderr)
    return pgf


def copy_core(out: Path) -> None:
    for f in ("GraceTyped.gf", "GraceTypedEng.gf"):
        (out / f).write_text((HERE / f).read_text(encoding="utf-8"), encoding="utf-8")


# ------------------------------------------------------------------------------------------------ pass 1: the lines
def entry_tokens(rows: list[dict]) -> list[str]:
    """One entry's tokens: its lines' own, a line break told by the token ¶."""
    out: list[str] = []
    for d in rows:
        out += (["¶"] if out else []) + decl_tokens(d["text"])
    return out


def result_row(d: dict, r: dict, toks: list[str], back: str | None) -> dict:
    row = {"line": d["no"], "form": d["form"], "text": d["text"], "fence": d["fence"], "entry": d.get("entry"),
           "paragraph": d.get("paragraph", 0), "trees": len(r["trees"]), "error": r.get("error")}
    if len(r["trees"]) == 1:
        row["tree"] = r["trees"][0]
        said = back or []
        row["prints back"] = any(b.split() == toks for b in said)
        # an older spelling: the tree prints back to the line, though not in the form's first spelling
        row["older spelling"] = row["prints back"] and said[0].split() != toks
    return row


def compile_pre(lx: Lexicon, out: Path) -> Path:
    """GraceTypedPre: the words and what the lines and entries of no action made constants."""
    fun = "  fun\n" + "\n".join(lx.abs) + "\n" if lx.abs else ""
    lin = "  lin\n" + "\n".join(lx.lin) + "\n" if lx.lin else ""
    (out / "GraceTypedPre.gf").write_text("abstract GraceTypedPre = GraceTypedWords ** {\n" + fun + "}\n", encoding="utf-8")
    (out / "GraceTypedPreEng.gf").write_text(
        "concrete GraceTypedPreEng of GraceTypedPre = GraceTypedWordsEng ** {\n" + lin + "}\n", encoding="utf-8")
    return compile_pgf(out, "GraceTypedPreEng.gf", [])


def shared_fields(lx: Lexicon) -> dict[tuple, list[str]]:
    """The fields two records or more carry under the same words, by the words: the constants of each."""
    by_words: dict[tuple, list[str]] = {}
    for fc, (rc, rw, fw) in lx.fld_info.items():
        by_words.setdefault(tuple(fw), []).append(fc)
    return {fw: fcs for fw, fcs in by_words.items() if len({lx.fld_info[f][0] for f in fcs}) > 1}


def read_identities(lx: Lexicon, out: Path, texts: list[tuple[int, str]]) -> None:
    """One rule of reading (the council's assets/design/spec-first/declarations.md, *What the first three pages showed*, 1):
    where two records carry a field of the same words, a name alone is the field of the record that an Identity line
    identifies by it alone (`The atom MUST identify a quorum by the quorum's quorum id.`), and the other record holds it as
    a reference, said with its owner and nowhere else. An Identity line is read as a tree like any rule; a record identified
    by several fields (`quorum id AND member`) has no tree there, so it identifies by none of them. Where no Identity line
    decides, both stand, and the phrase has two trees. An id that identifies two records alone is a problem, named, and
    decides for neither. `texts` are the page's Identity rules, each with its line number."""
    shared = shared_fields(lx)
    if not shared:
        return
    rec_words = {rc: rw for rc, rw, _ in lx.fld_info.values()}
    alone: dict[tuple, dict[str, int]] = {}                  # field words -> record constant -> the Identity line's number
    if texts:
        items = []
        for i, (no, text) in enumerate(texts):
            items.append((f"I{i}", grammar.tokenize(prepare(text)[0][0][1])))
        for lab, p in parse_many(compile_pre(lx, out), items, "Rule", "GraceTypedPreEng").items():
            if len(p["trees"]) != 1:
                continue
            stack = [read_tree(p["trees"][0])]
            while stack:
                n = stack.pop()
                stack += n.args
                if n.name == "BIdentify":
                    rc, fc = n.args[1].name, n.args[2].name
                    alone.setdefault(tuple(lx.fld_info[fc][2]), {}).setdefault(rc, texts[int(lab[1:])][0])
    for fw, fcs in shared.items():
        words, holders = " ".join(fw), alone.get(fw, {})
        if len(holders) == 1:
            owner = next(iter(holders))
            for fc in fcs:
                rc = lx.fld_info[fc][0]
                if rc != owner:
                    lx.lin = [l.replace(" = mkFld ", " = mkRefFld ", 1) if l.startswith(f"    {fc} = mkFld ") else l for l in lx.lin]
                    lx.references.append({"field": words, "record": " ".join(rec_words[rc]),
                                          "identified by it alone": " ".join(rec_words[owner]), "line": holders[owner]})
            continue
        if holders:
            lx.problems.append(f"`{words}` identifies {len(holders)} records alone ("
                               + ", ".join(f"{' '.join(rec_words[r])}, line {n}" for r, n in holders.items())
                               + "), so it is read as the field of neither")
        lx.shared.append({"field": words, "records": [" ".join(rec_words[lx.fld_info[f][0]]) for f in fcs],
                          "why": "it identifies more than one record alone" if holders else "no Identity line identifies a record by it alone"})


def lines_pass(page_text: str, out: Path, identities: list[tuple[int, str]] = ()) -> dict:
    """The page's lines as trees. A line of a fixed form that stands alone (a need, an offer, a Vocabulary list) is a
    `Line`; an entry is one `Entry` (its heading and the lines of its form, or an action's heading and signature).
    Two parses: the lines and the entries that are no action's, from which the page's records, fields and members
    are made constants; then the actions' entries, whose answer arms must be among them. Every tree is printed back."""
    dl = decl_lines(page_text)
    by_entry: dict[int, list[dict]] = {}
    for d in dl:
        if d["entry"] is not None:
            by_entry.setdefault(d["entry"], []).append(d)
    toks = {d["no"]: decl_tokens(d["text"]) for d in dl}
    etoks = {e: entry_tokens(ds) for e, ds in by_entry.items()}
    words = sorted({t for ts in list(toks.values()) + list(etoks.values()) for t in ts
                    if t not in PUNCT and t not in (AND, CARRYING) and not re.fullmatch(r"#{3,4}", t)})
    copy_core(out)
    (out / "GraceTypedWords.gf").write_text(
        "abstract GraceTypedWords = GraceTyped ** {\n  fun\n" +
        "".join(f"    {fun_name('w_', w)} : Wd ;\n" for w in words) + "}\n", encoding="utf-8")
    (out / "GraceTypedWordsEng.gf").write_text(
        "concrete GraceTypedWordsEng of GraceTypedWords = GraceTypedEng ** {\n  lin\n" +
        "".join(f"    {fun_name('w_', w)} = {gf_str(w)} ;\n" for w in words) + "}\n", encoding="utf-8")
    word_of = {fun_name("w_", w): w for w in words}
    pgf = compile_pgf(out, "GraceTypedWordsEng.gf", [])
    standalone = [d for d in dl if d["entry"] is None and (d["form"].startswith("Term"))]
    is_op = {e: any(d["form"] == "sig call" for d in ds) or any(d["form"] == "Kind" and d["text"].split(":")[1].strip()
                                                                  == "Operation" for d in ds)
             for e, ds in by_entry.items()}
    # the first parse: the standalone lines and the entries of no action
    res = parse_many(pgf, [(f"L{d['no']}", toks[d["no"]]) for d in standalone], "Line", "GraceTypedWordsEng")
    res.update(parse_many(pgf, [(f"E{e}", etoks[e]) for e in by_entry if not is_op[e]], "Entry", "GraceTypedWordsEng"))
    tree1 = {k: v["trees"][0] for k, v in res.items() if len(v["trees"]) == 1}
    back = linearize_all(pgf, "GraceTypedWordsEng", tree1)
    lx = Lexicon()
    pre_trees = {"lines": [(d, read_tree(tree1[f"L{d['no']}"])) for d in standalone if f"L{d['no']}" in tree1],
                 "entries": [(e, read_tree(tree1[f"E{e}"])) for e in by_entry if f"E{e}" in tree1]}
    lx.roles = term_roles(page_text)
    pre_lexicon(lx, pre_trees, by_entry, word_of, term_lines(page_text))
    # the second parse: the actions' entries, against the words and what the first made constants
    read_identities(lx, out, list(identities))
    if any(is_op.values()):
        pgf2 = compile_pre(lx, out)
        res2 = parse_many(pgf2, [(f"E{e}", etoks[e]) for e in by_entry if is_op[e]], "Entry", "GraceTypedPreEng")
        res.update(res2)
        tree2 = {k: v["trees"][0] for k, v in res2.items() if len(v["trees"]) == 1}
        back.update(linearize_all(pgf2, "GraceTypedPreEng", tree2))
        tree1.update(tree2)
    rows = []
    for d in dl:
        if d["entry"] is None and not d["form"].startswith("Term"):
            rows.append(result_row(d, {"trees": [], "error": "a line of an entry's form with no entry above it"}, [], None))
        elif d["entry"] is None:
            k = f"L{d['no']}"
            rows.append(result_row(d, res.get(k, {"trees": [], "error": "no output"}), toks[d["no"]], back.get(k)))
        else:
            k = f"E{d['entry']}"
            rows.append(result_row(d, res.get(k, {"trees": [], "error": "no output"}), etoks[d["entry"]], back.get(k)))
    if any(is_op.values()):
        ops = [(e, read_tree(tree1[f"E{e}"])) for e in by_entry if is_op[e] and f"E{e}" in tree1]
        ops_lexicon(lx, ops, by_entry, word_of)
    return {"rows": rows, "word_of": word_of, "pgf": pgf, "lx": lx, "entries": len(by_entry)}


# ------------------------------------------------------------------------------------------------ pass 2: the lexicon
def words_of(t: Tree, word_of: dict[str, str]) -> list[str]:
    """The words of a [Wd] tree, or of an Nm over one."""
    if t.name == "MkNm":
        t = t.args[0]
    return [word_of[w.name] for w in elems(t)]


def ident(*parts) -> str:
    out = []
    for p in parts:
        out.append("_".join(fun_name("", w) for w in p) if isinstance(p, (list, tuple)) else fun_name("", p))
    return "_".join(out)


def lin_snake_or_words(ws: list[str], snake_first: bool = True) -> str:
    """A name said as the page says it in an answer: `day_span`, or in its words, `day span` (a value set's name is first
    said in its words, as the Term value sets line says it)."""
    if len(ws) < 2:
        return lin_words(ws)
    both = [" ++ \"_\" ++ ".join(gf_str(w) for w in ws), lin_words(ws)]
    return "variants { " + " ; ".join(both if snake_first else both[::-1]) + " }"


def lin_words(ws: list[str]) -> str:
    return " ++ ".join(gf_str(w) for w in ws) if ws else '""'


class Lexicon:
    """The constants of GraceTypedLex and what each was made from: a line of the page."""

    def __init__(self) -> None:
        self.abs: list[str] = []
        self.lin: list[str] = []
        self.made_from: dict[str, int] = {}
        self.said: dict[tuple[str, str], str] = {}
        self.act_of: dict[str, str] = {}                     # an action's signature identifier -> its constant
        self.problems: list[str] = []
        self.refusal_order: dict[str, list[str]] = {}
        self.answer_arms: dict[str, list[str]] = {}
        self.refusal_of: dict[str, tuple[str, str]] = {}     # rfs constant -> (action id, refusal word)
        self.cited: dict[str, int] = {}                      # a cited name -> its Term line in Shared vocabulary
        self.fields: dict[tuple, tuple] = {}                 # a field's words -> (record constant, record words, field constant)
        self.proj_of: dict[tuple, set] = {}                  # a Projection's words -> the words of the fields it is the Projection of
        self.groups: dict[str, list[str]] = {}               # `writing action` -> [`[Add]`, `[Reply]`]: a Term line's one name for several actions
        self.admitted: dict[str, str] = {}                   # `admitted register` -> `[Register]`: an older spelling of the action
        self.input_words: set[tuple] = set()                 # the words of every input of every action (a field said with no owner may not be one)
        self.fld_info: dict[str, tuple] = {}                 # a field constant -> (record constant, record words, field words)
        self.spelled: set[tuple] = set()                      # the names of the records and the fields, as a heading and as a Projection say them
        self.set_members: dict[str, list[str]] = {}          # a value set's constant -> its members as the page spells them
        self.set_names: list[tuple] = []                     # every value set's words and line
        self.vs_words: list[list[str]] = []                  # the words of each value set of the page
        self.mem_word: dict[str, str] = {}                   # a member constant -> the member's word
        self.references: list[dict] = []                     # a field a record holds as a reference to the record an Identity line identifies by it
        self.rec_by_words: dict[tuple, str] = {}             # a record's words -> its constant
        self.roles: list[tuple] = []                         # the Term lines that say which record they are: (line, words, the record's words, Nmd or Rcd)
        self.named: list[tuple] = []                         # each Term line no other name takes: its Trm constant, its words, its line (a named value of the page, UNamed, when no input says those words)
        self.shared: list[dict] = []                         # fields of the same words in two records that no Identity line decides: both trees stand

    def once(self, name: str, typ: str, lin: str, line: int) -> None:
        """A constant two arms of one action may both give (`found(...)` said of two records): made for the first and not again."""
        if (typ, lin) not in self.said:
            self.add(name, typ, lin, line)

    def add(self, name: str, typ: str, lin: str, line: int) -> str:
        """A constant is named by its place on the page (`act_2`: the page's second action; see PLACE), never by its
        words, so the interpreter finds the declaration by counting and holds no table of names. A declaration said
        twice (the same type and words) is a problem and makes no second constant."""
        if (typ, lin) in self.said:
            first = self.said[(typ, lin)]
            self.problems.append(f"line {line}: `{lin}` is declared again (first on line {self.made_from[first]})")
            return first
        self.abs.append(f"    {name} : {typ} ;")
        self.lin.append(f"    {name} = {lin} ;")
        self.made_from[name] = line
        self.said[(typ, lin)] = name
        return name


def bound_names(t: Tree) -> list[Tree]:
    """The names of the bounds a Term bounds line declares: one bound, or each of several (a bound with a bracket or none)."""
    if t.name in ("LBounds", "LBounds1"):
        return [t.args[0]]
    if t.name == "LBoundsN":
        return [t.args[0].args[0]] + [bq.args[0].args[0] for bq in elems(t.args[1])]
    return []


def cited_names(t: Tree, word_of: dict[str, str]) -> list[Tree]:
    """The names a Term cited line cites from Shared vocabulary: the names before the owner `Shared vocabulary`, where a
    line has several owners the other owners' names are those their own pages declare."""
    if t.name == "LCited":
        return list(elems(t.args[0]))
    out = []
    if t.name == "LCitedMany":
        for c in elems(t.args[0]):
            if c.name == "CiNames" and words_of(c.args[1], word_of) == ["Shared", "vocabulary"]:
                out += [n.args[0] for n in elems(c.args[0]) if n.name == "NcOf"]
    return out


def member_word(m: Tree, word_of: dict[str, str]) -> str:
    """One member of a value set as the page spells it: a word, words joined by a space, or words joined by an underscore."""
    if m.name == "MbSn":
        return "_".join(word_of[x.args[0].name] for x in elems(m.args[0]))
    if m.name == "MbMany":
        return " ".join([word_of[m.args[0].name]] + [word_of[w.name] for w in elems(m.args[1])])
    return word_of[m.args[0].name]                     # MbOne, and RfOf of a line that lists its members as references


def set_names(t: Tree) -> list[tuple[Tree, list[Tree]]]:
    """The value sets a Term value sets line declares, each `name = member | member` part, as its name and its members' trees (a part
    that only lists words, or the empty line, declares none)."""
    out = []
    stack = [t]
    while stack:
        n = stack.pop(0)
        if n.name in ("PsOf", "PsNoted"):
            out.append((n.args[0], elems(n.args[1])))
        elif n.name in ("LValueSets", "LValueSetsNote"):
            out.append((n.args[0], elems(n.args[1])))
        stack += [a for a in n.args if not a.implicit]
    return out


TERM_LINE = re.compile(r"^Term ([a-z][a-z0-9]*(?:-[a-z0-9]+)*(?: [a-z][a-z0-9]*(?:-[a-z0-9]+)*| -[a-z0-9]+)*):", re.M)
# a Term line that says which record it is, in two forms (Credential's `Term prior credential` and `Term successor`, unit `atom: Credential names the two credentials of a rotate`):
# the record a call names (`the credential a [Rotate] call names by its credential id`) and the record an admitted call records (`the credential an admitted rotate records ...`)
ROLE_NAMED = re.compile(r"^Term ([a-z][a-z0-9 -]*?): the ([a-z][a-z0-9 ]*?) an? \[[^\]\n]+\] call names\b", re.M)
ROLE_RECORDED = re.compile(r"^Term ([a-z][a-z0-9 -]*?): the ([a-z][a-z0-9 ]*?) an admitted [a-z][a-z ]*? records\b", re.M)


def term_roles(text: str) -> list[tuple[int, list[str], list[str], str]]:
    """(line, the role's words, the record's words, `Nmd` or `Rcd`) for each Term line that says which record it is."""
    out = []
    for kind, rx in (("Nmd", ROLE_NAMED), ("Rcd", ROLE_RECORDED)):
        for m in rx.finditer(text):
            out.append((text.count("\n", 0, m.start()) + 1, m.group(1).split(), m.group(2).split(), kind))
    return sorted(out)


# a Term line that names several actions as one (`Term writing action: [Add] | [Reply] | [Edit]`): a rule addressed to the name is a rule of each of them
GROUP = re.compile(r"^Term ([a-z][a-z0-9 -]*?): (\[[^\]\n]+\](?: \| \[[^\]\n]+\])+)", re.M)


def plural(ws: list[str]) -> list[str]:
    """A name said of several: its last word with the English plural a page writes (`stored terminals`, `signed currencies`, `boxes`)."""
    w = ws[-1]
    p = w[:-1] + "ies" if re.search(r"[^aeiou]y$", w) else w + "es" if re.search(r"(s|x|z|ch|sh)$", w) else w + "s"
    return ws[:-1] + [p]


def term_lines(text: str) -> list[tuple[int, list[str]]]:
    """The names of the `Term name:` lines of the page that no fixed form takes (the fixed forms are TERM_FORMS, and the list
    of terms the page names): a term the page defines in one line, which an answer may be."""
    out = []
    fenced = False
    for i, ln in enumerate(text.split("\n"), 1):
        if ln.startswith("```"):
            fenced = not fenced
        m = None if fenced else TERM_LINE.match(ln)
        if m and not TERM_FORMS.match(ln) and m.group(1) not in ("terms", "signature form", "signature block"):
            out.append((i, m.group(1).split()))
    return out


def record_items(by_form: dict) -> list[tuple[int, Tree, list | None]]:
    """The records the Term records lines declare, in the order of the page: the line's number, the record's name and its
    carrying clause's fields (the older form), or None where the line says the record and its gloss only."""
    out = []
    for r, t in by_form.get("Term records", []):
        if t.name == "LRecords":
            out.append((r["no"], t.args[0], elems(t.args[2], base=2)))
        elif t.name == "LRecordsGloss":
            out.append((r["no"], t.args[0], None))
        elif t.name == "LRecordsMany":
            for rc in elems(t.args[0], base=2):
                out.append((r["no"], rc.args[0], elems(rc.args[2], base=2) if rc.name == "RcCarry" else None))
    return out


def projection_words(lines: list[Tree], word_of: dict[str, str]) -> list[str] | None:
    """The words of an entry's Projection line: a word, or a name of several said as a signature's input is."""
    for ln in lines:
        if ln.name == "EProj":
            return [word_of[ln.args[0].name]]
        if ln.name == "EProjSn":
            return [word_of[x.args[0].name] for x in elems(ln.args[0], base=2)]
    return None


def field_owners(lines: list[Tree], word_of: dict[str, str]) -> list[list[str]]:
    """The Types a Field entry's `Field of:` line names, in the order the line says them: one, or two or more joined by the word `and` (a field
    two records carry belongs to both, the first the one it identifies where it identifies one). The line is one name to the grammar, as it
    was before this form, and the names are its words divided at `and`: no Type has the word in its heading. No such line: none."""
    for ln in lines:
        if ln.name == "EFieldOf":
            names, cur = [], []
            for w in words_of(ln.args[0], word_of):
                if w == "and":
                    names.append(cur)
                    cur = []
                else:
                    cur.append(w)
            return names + [cur]
    return []


def field_owner_problems(trees: dict, by_form: dict, word_of: dict[str, str], lx: "Lexicon") -> None:
    """A `Field of:` line that joins names (a field two records carry) names each a Type entry (or, on a page whose `Term records` line says the fields itself, a record that line names), no name twice, and two names and no more
    (one `and`: three Types for one field is a record that needs a Type of its own, and no page has it). Each fault is a problem, named; the
    line with it still has its tree and the field is read where its names are the Types."""
    types = {tuple(w.lower() for w in words_of(t.args[0].args[0], word_of)) for e, t in trees["entries"] if t.name == "EntryOf" and t.args[1].name == "KType"}
    types |= {tuple(w.lower() for w in words_of(nm, word_of)) for _lno, nm, _clause in record_items(by_form)}
    unknown = bool(types)       # a page with no Type entry and no record the tool read (its records line has no tree) declares nothing to name a Type by: the names are not checked there
    for e, t in trees["entries"]:
        if t.name != "EntryOf" or t.args[1].name != "KField":
            continue
        names = field_owners(elems(t.args[2]), word_of)
        if len(names) < 2:
            continue
        head = " ".join(words_of(t.args[0].args[0], word_of))
        keys = [tuple(w.lower() for w in n) for n in names]
        if len(keys) > 2:
            lx.problems.append(f"the Field entry {head} names {len(keys)} Types in its `Field of:` line, and a field belongs to two")
        for i, k in enumerate(keys):
            if unknown and k not in types:
                lx.problems.append(f"the Field entry {head} names `{' '.join(names[i])}` in its `Field of:` line, and no Type entry has that heading and no `Term records` line that record")
            if k in keys[:i]:
                lx.problems.append(f"the Field entry {head} names `{' '.join(names[i])}` twice in its `Field of:` line")


def field_entries(trees: dict, rec_words: list[str], word_of: dict[str, str], lx: "Lexicon", line: int) -> list[tuple[list[str], list[str] | None]]:
    """The fields of a record whose line says its gloss only: the Field entries whose `Field of:` is the heading of the Type
    entry that has the record's name as its Projection, in the order they stand on the page. The Type entry is tied to the
    record by its Projection and by no likeness of names; a field is said by its heading's words, as the rules say it, and
    as a signature's input by its Projection."""
    type_head = None
    for e, t in trees["entries"]:
        if t.name == "EntryOf" and t.args[1].name == "KType" and projection_words(elems(t.args[2]), word_of) == rec_words:
            type_head = words_of(t.args[0].args[0], word_of)
            break
    if type_head is None:
        lx.problems.append(f"line {line}: no Type entry has `{' '.join(rec_words)}` as its Projection, so the record has no fields")
        return []
    out = []
    for e, t in trees["entries"]:
        if t.name != "EntryOf" or t.args[1].name != "KField":
            continue
        lines = elems(t.args[2])
        if any(o == type_head for o in field_owners(lines, word_of)):
            proj = projection_words(lines, word_of)
            if proj is None:
                lx.problems.append(f"line {line}: the Field entry {' '.join(words_of(t.args[0].args[0], word_of))} has no Projection, so no signature spells it")
                continue
            out.append(([w.lower() for w in words_of(t.args[0].args[0], word_of)], proj))
    return out


def pre_lexicon(lx: Lexicon, trees: dict, by_entry: dict, word_of: dict[str, str], terms: list[tuple[int, list[str]]] = ()) -> None:
    """The constants the lines and the entries of no action make: the records and their fields, the actors, the bounds,
    the names cited from Shared vocabulary, and the members a Member entry's Projection lines declare."""
    by_form: dict[str, list[tuple[dict, Tree]]] = {}
    for d, t in trees["lines"]:
        by_form.setdefault(d["form"], []).append((d, t))
    field_owner_problems(trees, by_form, word_of, lx)
    for ri, (lno, nm, clause) in enumerate(record_items(by_form), 1):
        rec_words = words_of(nm, word_of)
        rc = lx.add(f"rec_{ri}", "Rec", lin_words(rec_words), lno)
        lx.rec_by_words[tuple(rec_words)] = rc
        if clause is not None:                      # the older form: the fields are the carrying clause's
            flds = [(words_of(fe.args[0], word_of), None) for fe in clause]
        else:                                       # a record and its gloss: the fields are the Field entries of its Type entry
            flds = field_entries(trees, rec_words, word_of, lx, lno)
        for fi, (fw, proj) in enumerate(flds, 1):
            snake = " ++ \"_\" ++ ".join(gf_str(w) for w in (proj or fw))      # the field said as a signature's input is
            fc = lx.add(f"fld_{ri}_{fi}", f"Fld {rc}", f"mkFld ({lin_words(fw[:-1])}) {gf_str(fw[-1])} ({snake})", lno)
            lx.fields[tuple(fw)] = (rc, rec_words, fc)
            lx.spelled.add(tuple(fw))
            lx.spelled.add(tuple(proj or fw))                  # a field said in a signature, as its Projection
            if proj and tuple(proj) != tuple(fw):
                lx.proj_of.setdefault(tuple(proj), set()).add(tuple(fw))       # an input spelled as the Projection is said by the field's words too
            lx.fld_info[fc] = (rc, rec_words, fw)
        lx.spelled.add(tuple(rec_words))
        snake_r = " ++ \"_\" ++ ".join(gf_str(w) for w in rec_words)           # the record said as an identifier: gift_card
        lx.add(f"rsn_{ri}", f"Rsn {rc}", snake_r, lno)
        lx.add(f"rpl_{ri}", f"Rpl {rc}", lin_words(rec_words[:-1] + [rec_words[-1] + "s"]), lno)          # the record said in the plural: `answer no tasks`
    ai = 0
    for r, t in by_form.get("Term actors", []):
        for a in elems(t.args[0]):
            names = ([a.args[0]] if a.name == "ActrOf" else [a.args[0], a.args[1]] + (elems(a.args[2]) if a.name == "ActrAlsoMany" else []))
            for n in names:
                w = words_of(n, word_of)
                ai += 1
                lx.add(f"actor_{ai}", "Actor", lin_words(w), r["no"])
    bi = 0
    for r, t in by_form.get("Term bounds", []):
        for n in bound_names(t):
            bi += 1
            lx.add(f"bnd_{bi}", "Bnd", lin_words(words_of(n, word_of)), r["no"])
    sv = ROOT / "library" / "shared-vocabulary.md"
    sv_lines = sv.read_text(encoding="utf-8").split("\n") if sv.exists() else []
    for r, t in by_form.get("Term cited", []):
        for n in cited_names(t, word_of):
            w = " ".join(words_of(n, word_of))
            at = next((i for i, ln in enumerate(sv_lines, 1) if ln.startswith(f"Term {w}:")), 0)
            if at:
                lx.cited[w] = at
            else:
                lx.problems.append(f"line {r['no']}: `{w}` is cited from Shared vocabulary and no `Term {w}:` line is there")
    # the members: the Projection lines of an entry whose Kind is Member
    mi = 0
    for e, t in trees["entries"]:
        if t.name == "EntryOf" and t.args[1].name == "KMember":
            for ln in elems(t.args[2]):
                if ln.name == "EProj":
                    w = word_of[ln.args[0].name]
                    mi += 1
                    mc = lx.add(f"mem_{mi}", "Mem", gf_str(w), by_entry[e][0]["no"])
                    lx.mem_word[mc] = w
    # `ok` is an arm every signature may have and a rule may answer, and no atom declares it: the Execution Contract
    # (library/execution-contract.md, the paragraph on return values) states it once for every specification. A page
    # whose own entry declares it (an `Ok` entry that still stands) has its constant already, so it has no second.
    if OK not in lx.mem_word.values():
        lx.mem_word[lx.add("mem_ok", "Mem", gf_str(OK), 0)] = OK
    # `none`, the answer of a call that finds nothing of what it asks for, is the same for every specification (the paragraph on return values)
    if NONE not in lx.mem_word.values():
        lx.mem_word[lx.add("mem_none", "Mem", gf_str(NONE), 0)] = NONE
    # the names an arm may be made of beside the members and the fields: a value set of the page, a name it cites that no
    # field or set of its own takes, and a term a Term line of its own defines that none of those takes
    taken = set(lx.spelled)                       # the records and the fields, each as its words and as a signature says it
    for ri2, (lno2, rw, recw, kind) in enumerate(lx.roles, 1):
        if tuple(recw) in lx.rec_by_words:
            lx.add(f"{kind.lower()}_{ri2}", f"{kind} {lx.rec_by_words[tuple(recw)]}", lin_words(rw), lno2)
            taken.add(tuple(rw))
    vi = 0
    for r, t in by_form.get("Term value sets", []):
        for n, members in set_names(t):
            w = words_of(n, word_of)
            vi += 1
            lx.vs_words.append(w)
            lx.add(f"vs_{vi}", "Vs", lin_snake_or_words(w, False), r["no"])
            lx.set_members[f"vs_{vi}"] = [member_word(m, word_of) for m in members]
            lx.set_names.append((w, r["no"]))
            taken.add(tuple(w))
    ci = 0
    for w in lx.cited:
        if tuple(w.split()) not in taken:
            ci += 1
            lx.add(f"cit_{ci}", "Cit", lin_snake_or_words(w.split()), lx.cited[w])
            lx.named.append((f"cit_{ci}", w.split(), lx.cited[w]))                   # a cited name is a named value too (`the atom's journal need` appends a `task events` record)
            taken.add(tuple(w.split()))
    taken |= {tuple(w.split()) for w in lx.mem_word.values()}
    taken.add(("now",))                           # `now` is the grammar's own value (UNow), whatever a page's Term line says of it
    taken |= {tuple(words_of(n, word_of)) for r, t in by_form.get("Term bounds", []) for n in bound_names(t)}
    ti = 0
    for no, w in terms:
        if tuple(w) not in taken:
            ti += 1
            lx.add(f"trm_{ti}", "Trm", lin_snake_or_words(w), no)
            taken.add(tuple(w))
            lx.named.append((f"trm_{ti}", w, no))


def ops_lexicon(lx: Lexicon, ops: list[tuple[int, Tree]], by_entry: dict, word_of: dict[str, str]) -> None:
    """The constants an action's entry makes: the action (its heading's words, its signature's identifier), its
    inputs, its refusals in the order of its refuses line, and its answers."""
    def sn(s: Tree) -> list[str]:
        return [word_of[w.args[0].name] for w in elems(s.args[0])]

    def fl_fields(t: Tree) -> list[str]:
        return [f.args[1].name for f in elems(t)]
    for ai, (e, t) in enumerate(ops, 1):
        hl = by_entry[e][0]["no"]
        hw = words_of(t.args[0].args[0], word_of)
        c, a, *r = t.args[1].args
        aid = sn(c.args[0])
        key = "_".join(aid)
        ins = [sn(x) for x in (elems(c.args[1]) if c.name == "SigCall" else [])]
        lx.input_words.update(tuple(i) for i in ins)
        # an older spelling of the action: `An admitted register MUST ...` (a rule of what an action does) is `[Register] MUST ...`; it is put back to the bracketed name
        # before the sentence is read (a spelling said by the grammar beside the name would multiply every rule that names an action), and counted as an older spelling
        lx.admitted[" ".join(["admitted"] + [w.lower() for w in hw])] = "[" + " ".join(hw) + "]"
        ac = lx.add(f"act_{ai}", "Act", gf_str("[" + "_".join(hw) + "]"), hl)
        lx.act_of[key] = ac
        for ii, i in enumerate(ins, 1):
            spell = [lin_words(i)]
            fws = lx.proj_of.get(tuple(i), set())
            if len(fws) == 1:                       # an input is said as the field it is the Projection of says it: `principal reference` for `principal_ref` (step 3: both stay)
                fw = next(iter(fws))
                spell.append(lin_words(list(fw)))
                lx.input_words.add(fw)
            lx.add(f"inp_{ai}_{ii}", f"Inp {ac}", spell[0] if len(spell) == 1 else "variants { " + " ; ".join(spell) + " }", hl)
            if tuple(i) not in lx.spelled and not fws:       # an input no field is spelled as is one only a Parameter entry spells: a list of names may say it (ItPrm)
                lx.add(f"prm_{ai}_{ii}", f"Prm {ac}", lin_words(i), hl)
        rs = [word_of[x.args[0].name] for x in elems(r[0].args[0])] if r else []
        lx.refusal_order[key] = rs
        for ri, w in enumerate(rs, 1):
            lx.refusal_of[lx.add(f"rfs_{ai}_{ri}", f"Rfs {ac}", gf_str(w), hl)] = (key, w)
        arms = []
        for pi, arm in enumerate(elems(a.args[0]), 1):
            if arm.name in ("ArmCall", "ArmSet", "ArmCiteCall"):       # an arm that carries something may be answered by its member's name alone (`answer verified`)
                lx.once(f"pys_{ai}_{pi}", f"Pys {ac}", gf_str(lx.mem_word[arm.args[0].name]), hl)
            if arm.name == "ArmSet":                 # and an outcome with its reason by the reason (`answer no-active-credential`): a member of the one value set the arm carries
                for k, w in enumerate(lx.set_members.get(arm.args[1].name, []), 1):
                    lx.once(f"pys_{ai}_{pi}_{k}", f"Pys {ac}", gf_str(w), hl)
            if arm.name == "ArmMem":
                w = lx.mem_word[arm.args[0].name]
                lx.add(f"pay_{ai}_{pi}", f"Pay {ac}", gf_str(w), hl)
                arms.append(w)
            elif arm.name == "ArmFld":
                _, rw, fw = lx.fld_info[arm.args[1].name]
                lx.add(f"pay_{ai}_{pi}", f"Pay {ac}", f"variants {{ owned ({lin_words(rw)}) ({lin_words(fw)}) ; \"the\" ++ {lin_words(fw)} }}", hl)   # the record's field, or the field with no owner said (an older spelling)
                arms.append(" ".join(fw))
            elif arm.name == "ArmCall":
                nm = lx.mem_word[arm.args[0].name]
                fs = fl_fields(arm.args[2])
                if 2 <= len(fs) <= 4:
                    _, rw, _ = lx.fld_info[fs[0]]
                    call = {2: "and2", 3: "and3", 4: "and4"}[len(fs)]
                    lx.add(f"pay_{ai}_{pi}", f"Pay {ac}",
                           f"owned ({lin_words(rw)}) ({call} " + " ".join(f"({lin_words(lx.fld_info[f][2])})" for f in fs) + ")", hl)
                arms.append(nm)
            else:                                   # the forms of the unit `what an action answers has one form for each thing`: no rule says them yet
                arms.append(arm.name)
        lx.answer_arms[key] = arms


def write_lexicon(lx: Lexicon, out: Path) -> Path:
    """GraceTypedLex: the page's constants; a page that declares none (the contract's) gets an empty one, and every
    rule of it then fails where it first names an action, a record or a field."""
    # a field said with no owner (`the task state`) only where that phrase is no input's and no second record's field (the older spelling has one tree or none)
    by_words: dict[tuple, list[str]] = {}
    for fc, (_, _, fw) in lx.fld_info.items():
        by_words.setdefault(tuple(fw), []).append(fc)
    for fw, fcs in by_words.items():
        if len(fcs) > 1 or fw in lx.input_words:
            for fc in fcs:
                lx.lin = [l.replace(" = mkFld ", " = mkFldN ", 1).replace(" = mkRefFld ", " = mkRefFldN ", 1) if l.startswith(f"    {fc} = mk") else l for l in lx.lin]
    # a named value of the page (UNamed, UWord): a Term line no field, record, member or input is named by, so that `the reason` that is an input is one tree
    for i, (c, w, no) in enumerate([x for x in lx.named if tuple(x[1]) not in lx.input_words and not (x[1][0] in ("normalized", "the") and tuple(x[1][1:]) in lx.input_words)], 1):      # a name that is an input's words, or `normalized` or `the` and an input's, is said as the input is (UNorm)
        lx.add(f"nmv_{i}", "Nmv", lin_words(w), no)
    # the sets a rule asks membership of: a value set or a Term line's name, said as it is or in its plural
    names = {tuple(w) for w, _ in lx.set_names} | {tuple(x[1]) for x in lx.named}
    for i, (w, no) in enumerate(lx.set_names + [(x[1], x[2]) for x in lx.named], 1):
        pl = plural(list(w))
        lx.add(f"set_{i}", "Setn", lin_words(w) if tuple(pl) in names else "variants { " + lin_words(w) + " ; " + lin_words(pl) + " }", no)
    fun = "  fun\n" + "\n".join(lx.abs) + "\n" if lx.abs else ""
    lin = "  lin\n" + "\n".join(lx.lin) + "\n" if lx.lin else ""
    (out / "GraceTypedLex.gf").write_text("abstract GraceTypedLex = GraceTyped ** {\n" + fun + "}\n", encoding="utf-8")
    (out / "GraceTypedLexEng.gf").write_text(
        "concrete GraceTypedLexEng of GraceTypedLex = GraceTypedEng ** {\n" + lin + "}\n", encoding="utf-8")
    return compile_pgf(out, "GraceTypedLexEng.gf", [])


# ------------------------------------------------------------------------------------------------ the rules
CITE = re.compile(r"^(?P<body>.*?)\s*\((?P<cite>[^()]*\d[^()]*)\)\s*\.$")
SUBJECT_MANY = re.compile(r"(\[[^\]\n]+\])((?:\s*,\s*\[[^\]\n]+\])*(?:\s+and\s+\[[^\]\n]+\])+)(?=\s+MUST)")


def prepare(text: str) -> tuple[list[tuple[str, str]], str]:
    """The sentences to parse for one rule and the citation cut from its end. A rule addressed to two actions
    gives one sentence for each (step 5: `[A] and [B] MUST ...` is two rules, each typed against its own action; so is `[A], [B] and [C] MUST ...`, three).
    A citation is cut at the end, in parentheses with a number in it (step 11 allows the cut)."""
    cite = ""
    m = CITE.match(text.strip())
    if m:
        text, cite = m.group("body") + ".", m.group("cite")
    m = SUBJECT_MANY.search(text)
    if not m:
        return [("", text)], cite
    names = [m.group(1)] + re.findall(r"\[[^\]\n]+\]", m.group(2))
    return [(n, text[:m.start()] + n + text[m.end():]) for n in names], cite


# `A writing action MUST`, opening a rule or after THEN: no `An admitted ...` (that is the older spelling of one action, ADMITTED, and a group has none)
GROUPED = re.compile(r"(?:^|(?<=THEN ))[Aa]n? ([a-z][a-z -]*?)(?= MUST\b)")
ADMITTED = re.compile(r"\b[Aa]n (admitted [a-z][a-z ]*?)(?= MUST\b| MAY\b| DOES\b| IS\b)")


def put_back_admitted(sent: str, admitted: dict) -> tuple[str, bool]:
    """`An admitted register MUST ...` said as `[Register] MUST ...`, and whether it was: an older spelling of the action's name."""
    hit = False

    def one(m):
        nonlocal hit
        name = admitted.get(m.group(1))
        if name is None:
            return m.group(0)
        hit = True
        return name
    return ADMITTED.sub(one, sent), hit


def each_action(parts: list[tuple[str, str]], groups: dict[str, list[str]]) -> list[tuple[str, str]]:
    """`A writing action MUST ...` is one rule of each action its Term line names, as `[A] and [B] MUST ...` is two."""
    out = []
    for who, sent in parts:
        m = GROUPED.search(sent)
        acts = groups.get(m.group(1)) if m else None
        out += [(a, sent[:m.start()] + a + sent[m.end():]) for a in acts] if acts else [(who, sent)]
    return out


def first_failure(toks: list[str], err: str | None) -> str:
    m = re.search(r'token (\d+): "?([^"\s]+)"?', err or "")
    if m:
        return m.group(2)
    return ""


# a Term line that defines its name by a condition opens with a record, one of it or several: the rest of the line says which (`whose`, `now PRECEDES its`, `that is`)
DEFINES = re.compile(r"^Term [^:]+: (?:an?|the) .*?\b(?:whose|now|that is)\b")


def definitions(text: str, pgf: Path, lang: str = "GraceTypedLexEng") -> list[dict]:
    """The Term lines that define a name by a condition of one record, each as one tree (`LDef`, a line like the others) against the page's lexicon, so the name is the constant the
    rules say it by. What follows a dash is a gloss, and is passed over. A line in plain words has no tree and is no fault: the report names it beside the rules that lean on it."""
    lines = text.split("\n")
    items, meta = [], {}
    for no, name in term_lines(text):
        if not DEFINES.match(lines[no - 1]):
            continue
        body, _, gloss = lines[no - 1].strip().partition(" \u2014 ")
        lab = f"D{no}"
        items.append((lab, grammar.tokenize(body)))
        meta[lab] = {"line": no, "name": " ".join(name), "text": body, "gloss": gloss}
    if not items:
        return []
    res = parse_many(pgf, items, "Line", lang)
    back = linearize_all(pgf, lang, {k: v["trees"][0] for k, v in res.items() if len(v["trees"]) == 1})
    out = []
    for lab, toks in items:
        p = res.get(lab, {"trees": [], "error": "no output"})
        row = dict(meta[lab], trees=len(p["trees"]), **{"failed at": first_failure(toks, p.get("error"))})
        if len(p["trees"]) == 1:
            row["tree"] = p["trees"][0]
            row["prints back"] = any(grammar.tokenize(b) == toks for b in back.get(lab, []))
        out.append(row)
    return out


# a Term line that says its name as a list of names, the last after OR (`Term string input: a reference, credential type OR reason — every caller-supplied string`)
LISTS = re.compile(r"^Term [^:]+: [^\u2014,]*,[^\u2014]*?\bOR\b")


def lists(text: str, pgf: Path, lang: str = "GraceTypedLexEng") -> list[dict]:
    """The Term lines that say their name as a list of names (`LList`), each as one tree against the page's lexicon: each item a field, an input only a Parameter entry spells, or a name whose
    own line lists more. What follows a dash is a gloss, and is passed over. A line whose items are not such names has no tree and is no fault (the report names it)."""
    lines = text.split("\n")
    items, meta = [], {}
    for no, name in term_lines(text):
        if DEFINES.match(lines[no - 1]) or not LISTS.match(lines[no - 1]):
            continue
        body, _, gloss = lines[no - 1].strip().partition(" \u2014 ")
        lab = f"T{no}"
        items.append((lab, grammar.tokenize(body)))
        meta[lab] = {"line": no, "name": " ".join(name), "text": body, "gloss": gloss}
    if not items:
        return []
    res = parse_many(pgf, items, "Line", lang)
    back = linearize_all(pgf, lang, {k: v["trees"][0] for k, v in res.items() if len(v["trees"]) == 1})
    out = []
    for lab, toks in items:
        p = res.get(lab, {"trees": [], "error": "no output"})
        row = dict(meta[lab], trees=len(p["trees"]), **{"failed at": first_failure(toks, p.get("error"))})
        if len(p["trees"]) == 1:
            row["tree"] = p["trees"][0]
            row["prints back"] = any(grammar.tokenize(b) == toks for b in back.get(lab, []))
        out.append(row)
    return out


CONDITION_NAMES = {"UIs": 1, "UIsNot": 1, "UFound": 1, "UFoundFor": 1}       # the places of a rule's condition that lean on a name's own condition, and which argument is the name


def leaned_on(rows: list[dict]) -> dict[str, list[str]]:
    """Each name a rule's condition leans on as a condition of one record (`an effective-active credential EXISTS`, `the task is removed`), with the rules."""
    out: dict[str, list[str]] = {}
    for r in rows:
        for p in r["parts"]:
            stack = [read_tree(p["tree"])] if p.get("tree") else []
            while stack:
                n = stack.pop()
                stack += n.args
                if n.name in CONDITION_NAMES:
                    ex = explicit(n)
                    c = ex[CONDITION_NAMES[n.name]].name
                    if r["label"] not in out.setdefault(c, []):
                        out[c].append(r["label"])
    return out


def rules_pass(doc: dict, pgf: Path, lang: str = "GraceTypedLexEng", admitted: dict | None = None, groups: dict | None = None) -> list[dict]:
    rules = [r for r in doc["rules"] if not r["text"].lstrip().startswith(("Deleted:", "PROVISIONAL:"))]
    items, meta, older = [], {}, set()
    for r in rules:
        parts, cite = prepare(r["text"])
        parts = each_action(parts, groups or {})
        for n, (who, sent) in enumerate(parts):
            lab = f"{r['label']}#{n}"
            sent, spelled = put_back_admitted(sent, admitted or {})
            if spelled:
                older.add(lab)
            items.append((lab, grammar.tokenize(sent)))
            meta[lab] = (r, who, sent, cite, len(parts))
    res = parse_many(pgf, items, "Rule", lang)
    one = {k: v["trees"][0] for k, v in res.items() if len(v["trees"]) == 1}
    back = linearize_all(pgf, lang, one)
    rows = []
    for r in rules:
        sub = []
        for lab, (rr, who, sent, cite, n) in meta.items():
            if rr is not r:
                continue
            p = res.get(lab, {"trees": [], "error": "no output"})
            toks = dict(items)[lab]
            row = {"label": r["label"], "sentence": sent, "two": who, "cite": cite, "trees": len(p["trees"]),
                   "verdict": "one tree" if len(p["trees"]) == 1 else ("ambiguous" if p["trees"] else "failed"),
                   "error": p.get("error"), "failed at": first_failure(toks, p.get("error"))}
            if len(p["trees"]) == 1:
                t = read_tree(p["trees"][0])
                row["tree"] = p["trees"][0]
                row["place"] = t.name
                said = back.get(lab, [])
                row["prints back"] = any(grammar.tokenize(b) == toks for b in said)
                # an older spelling: the tree prints back to the sentence, though not in the form's first spelling
                row["older spelling"] = (row["prints back"] and grammar.tokenize(said[0]) != toks) or lab in older
                row["uses"] = [c for c in constructors(t) if c in ("RBare", "RCarried")]
            sub.append(row)
        rows.append({"label": r["label"], "family": r.get("family"), "text": r["text"], "line": r.get("line"),
                     "parts": sub})
    return rows


# ------------------------------------------------------------------------------------------------ the report
def typed(page: Path, keep: Path | None = None) -> dict:
    if keep is None:
        with tempfile.TemporaryDirectory(prefix="typed-") as d:
            rep = typed(page, Path(d))
        rep["build"] = None
        return rep
    keep.mkdir(parents=True, exist_ok=True)
    text = page.read_text(encoding="utf-8")
    doc = ir.parse(page, ROOT)
    identities = [(r.get("line") or 0, r["text"]) for r in doc["rules"]
                  if r.get("family") == "Identity" and r["text"].lstrip().startswith("The atom MUST identify")]
    lp = lines_pass(text, keep, identities)
    decided: list[str] = []          # what typed.py decides beside carrying trees: empty, since an entry and a signature are trees
    lx = lp["lx"]
    pgf = write_lexicon(lx, keep)
    known = set(lx.admitted.values())
    lx.groups = {m.group(1): acts for m in GROUP.finditer(text) if set(acts := m.group(2).split(" | ")) <= known}
    rows = rules_pass(doc, pgf, admitted=lx.admitted, groups=lx.groups)
    defs = definitions(text, pgf)
    lsts = lists(text, pgf)
    left = [r for r in rows if r["family"] in LEFT_TO_OTHERS]
    thirty_one = [r for r in rows if r["family"] not in LEFT_TO_OTHERS or r["label"] == "Composition note 1"]
    placed = OrderedDict((p, []) for p in PLACES)
    count = {"bare": [], "carried": []}
    failed = []
    for r in rows:
        if r in left and r["label"] != "Composition note 1":
            continue
        ok = all(p["verdict"] == "one tree" and p.get("prints back") for p in r["parts"])
        if r["label"] == "Composition note 1":
            continue
        if not ok:
            failed.append(r)
            continue
        for p in r["parts"]:
            placed[p["place"]].append(r["label"])
            if "RBare" in p["uses"]:
                count["bare"].append(r["label"])
            if "RCarried" in p["uses"]:
                count["carried"].append(r["label"])
    order = refusal_order(rows, lx)
    typed_rules = [r for r in thirty_one if r["label"] != "Composition note 1"]
    one_tree = [r for r in typed_rules if all(p["verdict"] == "one tree" and p.get("prints back") for p in r["parts"])]
    return {
        "page": str(page.relative_to(ROOT)) if page.is_absolute() and ROOT in page.parents else str(page),
        "lines": {"rows": lp["rows"], "entries": lp["entries"],
                  "count": len(lp["rows"]), "one tree": sum(1 for r in lp["rows"] if r["trees"] == 1),
                  "print back": sum(1 for r in lp["rows"] if r.get("prints back")),
                  "older spelling": len({(r["entry"] if r["entry"] is not None else "L", r["line"] if r["entry"] is None else 0)
                                        for r in lp["rows"] if r.get("older spelling")}),
                  "paragraph ahead of Kind": sum(1 for r in lp["rows"] if r["form"] == "heading" and r.get("paragraph")),
                  "failed": [r for r in lp["rows"] if r["trees"] != 1 or not r.get("prints back")]},
        "lexicon": {"constants": len(lx.abs), "problems": lx.problems, "references": lx.references, "shared": lx.shared, "refusal order": lx.refusal_order,
                    "answer arms": lx.answer_arms, "cited": lx.cited},
        "words": lp["word_of"],                 # a word's constant (w_make) -> the page's own text (make), what a term carries
        "refusal rules out of order": order,
        "rules": {"typed": len(one_tree), "of": len(typed_rules), "of the design's 31": len(thirty_one),
                  "failed": [{"label": r["label"], "text": r["text"],
                              "failed at": [p["failed at"] for p in r["parts"] if p["verdict"] != "one tree"],
                              "verdicts": [p["verdict"] for p in r["parts"]],
                              "error": [p["error"] for p in r["parts"] if p["error"]]} for r in failed]},
        "places": {PLACES[p]: sorted(set(v), key=lambda s: rule_key(s)) for p, v in placed.items()},
        "left to others": [r["label"] for r in left],
        "no place": ["Composition note 1"],
        "input said": {"bare": sorted(set(count["bare"]), key=rule_key),
                       "the call carries": sorted(set(count["carried"]), key=rule_key)},
        "two rules": [{"label": r["label"], "parts": [p["two"] for p in r["parts"]]} for r in rows if len(r["parts"]) > 1],
        "cut citations": {r["label"]: r["parts"][0]["cite"] for r in rows if r["parts"] and r["parts"][0]["cite"]},
        "checks and the rules they cite": check_pairs(rows),
        "decided": sorted(set(decided)),
        "definitions": {"rows": defs, "one tree": sum(1 for d in defs if d["trees"] == 1), "leaned on": name_gaps(rows, defs, lx)},
        "lists": {"rows": lsts, "one tree": sum(1 for d in lsts if d["trees"] == 1)},
        "rows": rows,
        "build": str(keep),
    }


def name_gaps(rows: list[dict], defs: list[dict], lx: Lexicon) -> list[dict]:
    """The names rules lean on as a condition, each with its Term line's words and whether that line is a definition (one tree) or plain words."""
    defined = {read_tree(d["tree"]).args[0].args[0].name for d in defs if d["trees"] == 1}
    words = {m.group(1): m.group(2) for ln in lx.lin if (m := re.match(r"\s+(nmv_\d+) = (.*) ;$", ln))}
    return [{"name": re.sub(r'" \+\+ "|"', lambda m: " " if "++" in m.group(0) else "", words.get(c, c)), "constant": c, "defined": c in defined, "rules": labels}
            for c, labels in leaned_on(rows).items()]


STATEMENT = re.compile(r"^PHist \((?:HRule|HFind \S+) (.*)\)$")


def check_pairs(rows: list[dict]) -> list[dict]:
    """A check is `An auditor MUST find` around the statement of the rule it cites (rule-forms.md, *The two compared, and settled*, 5): where the check's
    sentence and a cited rule say one statement they are one tree inside the wrapper, and where they do not, the two are named, each with its own tree."""
    by_label = {r["label"]: r for r in rows if r["parts"] and "tree" in r["parts"][0]}
    out = []
    for r in rows:
        if not r["parts"] or not r["parts"][0].get("tree", "").startswith("PHist (HFind "):
            continue
        part = r["parts"][0]
        chk = STATEMENT.match(part["tree"]).group(1)
        for label in (c.strip() for c in part["cite"].split(",") if c.strip()):
            cited = by_label.get(label)
            tree = cited["parts"][0]["tree"] if cited else None
            m = STATEMENT.match(tree) if tree else None
            out.append({"check": r["label"], "cites": label, "one tree": bool(m and m.group(1) == chk),
                        "check says": chk, "rule says": (m.group(1) if m else tree)})
    return out


def refusal_order(rows: list[dict], lx: Lexicon) -> list[dict]:
    """An action whose refusal rules stand on the page in another order than its refuses line (the refuses line
    is the order of refusals; the page's order says nothing, and the report names the difference for a reader)."""
    out = []
    for key, line_order in lx.refusal_order.items():
        stood = []
        for r in sorted((r for r in rows if r.get("line")), key=lambda r: r["line"]):
            for p in r["parts"]:
                if p.get("place") != "PRun" or "tree" not in p:
                    continue
                t = read_tree(p["tree"])
                inner = t.args[0]
                if inner.name != "RDo" or inner.args[0].name != lx.act_of.get(key):
                    continue
                eff = explicit(inner)[2]
                if eff.name != "ERefuse":
                    continue
                rf = lx.refusal_of.get(explicit(eff)[-1].name)
                if rf and rf[1] not in stood:
                    stood.append(rf[1])
        want = [w for w in line_order if w in stood]
        if stood != want:
            out.append({"action": key, "refuses line": line_order, "rules stand": stood})
    return out


def rule_key(label: str):
    m = re.match(r"(.*?) ([\d.]+)$", label)
    return (m.group(1), [int(x) for x in m.group(2).split(".")]) if m else (label, [])


def parse_sentences(pgf: Path, sentences: list[str]) -> dict[str, dict]:
    """Each sentence's trees, or the place it fails, against a lexicon already built."""
    items = [(f"S{i}", grammar.tokenize(s)) for i, s in enumerate(sentences)]
    res = parse_many(pgf, items, "Rule", "GraceTypedLexEng")
    return {sentences[i]: res[f"S{i}"] for i in range(len(sentences))}


def say(page: Path, sentences: list[str], keep: Path | None = None) -> dict[str, dict]:
    """Parse sentences against the page's lexicon: their trees, or the place they fail."""
    with tempfile.TemporaryDirectory(prefix="typed-say-") as d:
        out = Path(d) if keep is None else keep
        out.mkdir(parents=True, exist_ok=True)
        lp = lines_pass(page.read_text(encoding="utf-8"), out)
        return parse_sentences(write_lexicon(lp["lx"], out), sentences)


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    keep = Path(argv[argv.index("--keep") + 1]) if "--keep" in argv else None
    if keep is not None:
        args = [a for a in args if a != str(keep)]
    if "--say" in argv:
        s = argv[argv.index("--say") + 1]
        args = [a for a in args if a != s]
        for k, v in say(Path(args[0]), [s], keep).items():
            print(k, "\n ", v["trees"] or v["error"])
        return 0
    page = Path(args[0])
    page = page if page.is_absolute() else Path.cwd() / page
    rep = typed(page, keep)
    if "--json" in argv:
        print(json.dumps(rep, indent=1, default=str))
        return 0
    r = rep["rules"]
    print(f"{r['typed']} of {r['of']} rules have one typed tree ({r['of the design\'s 31']} in the design's 31, "
          f"Composition note 1 with no place)")
    ln = rep["lines"]
    print(f"{ln['one tree']} of {ln['count']} declaration lines have one tree, {ln['print back']} print back to their line "
          f"({ln['older spelling']} read as the older spelling; {ln['paragraph ahead of Kind']} entries have a paragraph "
          f"ahead of Kind, passed over)")
    for p, labels in rep["places"].items():
        print(f"\n{p} ({len(labels)}): " + ", ".join(labels))
    print("\nleft to others (" + str(len(rep["left to others"])) + "): " + ", ".join(rep["left to others"]))
    print("no place: " + ", ".join(rep["no place"]))
    print(f"\nan input said bare ({len(rep['input said']['bare'])}): " + ", ".join(rep["input said"]["bare"]))
    print(f"an input said with the call carries ({len(rep['input said']['the call carries'])}): " +
          ", ".join(rep["input said"]["the call carries"]))
    for f in r["failed"]:
        print(f"\nFAILED {f['label']}: {f['text']}\n  at {f['failed at']} {f['error']}")
    for f in ln["failed"]:
        print(f"\nLINE FAILED {f['line']}: {f['text']}\n  {f.get('error')}")
    for p in rep["lexicon"]["problems"]:
        print("LEXICON:", p)
    pairs = rep["checks and the rules they cite"]
    print(f"\nchecks and the rules they cite: {sum(1 for x in pairs if x['one tree'])} of {len(pairs)} pairs are one tree inside the wrapper")
    for x in pairs:
        if not x["one tree"]:
            print(f"  {x['check']} and {x['cites']} say two: {x['check says']}  |  {x['rule says']}")
    print("\nrefusal rules out of the refuses line's order: " + (
        ", ".join(o["action"] for o in rep["refusal rules out of order"]) or "none"))
    print("cited from Shared vocabulary: " + ", ".join(f"{k} (line {v})" for k, v in rep["lexicon"]["cited"].items()))
    print("\ndecided by typed.py, not said by a tree (" + str(len(rep["decided"])) + "):")
    for d in rep["decided"]:
        print("  -", d)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
