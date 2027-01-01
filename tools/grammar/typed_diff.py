#!/usr/bin/env python3
"""Two versions of a page, compared by their trees (unit `spec-first: two versions of a page are compared by their trees`).

    python3 tools/grammar/typed_diff.py <commit> [<commit>] [--page library/atoms/<name>.idd] [--json]

With no second commit the second text is the working tree. With no page it is every atom page that differs between the two. Both texts
are read with `git show` into a folder of the run's own (nothing is written in the tree) and both by the typed.py and the grammar that
stand beside this tool: one reader, two texts.

A constant of a tree is a place (`act_2`, `fld_1_3`), so a declaration put in the middle moves every constant behind it. Each is read back
to the declaration it names before two trees are compared: its kind and its own words (the lines of GraceTypedLex.gf and
GraceTypedLexEng.gf, which typed.py keeps), with its owner's where it is a field (the record), an input, an answer or a refusal (the
action). Where that cannot tell two constants of one page apart the tool stops and says which: it never guesses.

Of each rule, by its label, and of each declaration (a line of a fixed form, an entry, a signature):

    same            the words are the same (and so, read, the tree)
    worded again    the words differ and the two trees are one
    says another    the trees differ: both sentences, and the first place the trees part
    moved           the tree stands under another label (rules)
    added, gone     one text has it and the other has not
    not read        the words differ and either has no tree, or two: named, never guessed

Where an entry stands on the page is no difference, and neither is the order of an action's inputs and of its refuses line
(Execution Contract Refusal 1). What no tree holds (prose, tables, NOTE lines) is one line for each page: how many of its lines differ,
judged not at all.

The first line is the count of each word, for rules and for declarations. Exit 0 where everything is the same, moved or worded again; 1 where
something says another thing, or was added or is gone; 2 where something is not read (the larger where both). The tool does not say that a
page owes no round: that is assets/settle.md's to say.
"""
from __future__ import annotations

import difflib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import typed  # noqa: E402

WORDS = ("same", "worded again", "says another thing", "moved", "added", "gone", "not read")
SORTED_LISTS = {"SigRefuses": 0, "SigCall": 1}       # the node and the argument whose members stand in no order: the refuses line, the inputs


class Stop(Exception):
    """The tool cannot say: two constants of a page it cannot tell apart, or a page the reader stops on."""


# ------------------------------------------------------------------------------------------------ reading one text
def words(s: str) -> str:
    return " ".join(s.split())


def constant_keys(keep: Path, label: str) -> dict[str, str]:
    """Each constant of the page read back to its declaration: the kind, its own words and its owner's. `GraceTypedLex.gf` gives its type (and the
    constant it belongs to, `Fld rec_1`), `GraceTypedLexEng.gf` its words."""
    kind: dict[str, tuple[str, str | None]] = {}
    for m in re.finditer(r"^\s+(\w+) : (\w+)(?: (\w+))? ;$", (keep / "GraceTypedLex.gf").read_text(encoding="utf-8"), re.M):
        kind[m.group(1)] = (m.group(2), m.group(3))
    said: dict[str, str] = {}
    for m in re.finditer(r"^\s+(\w+) = (.*) ;$", (keep / "GraceTypedLexEng.gf").read_text(encoding="utf-8"), re.M):
        rhs = re.sub(r"^mk(Ref)?FldN ", r"mk\1Fld ", m.group(2))        # a field said with no owner (mkFldN) is the lexicon's own reading of the page's inputs, not a thing the field's declaration says
        head = re.match(r"([a-z]\w*)\s*\(", rhs)
        fld = re.match(r"mkFld (\(.*?\) \"[^\"]*\") \(.*\)$", rhs)      # a field's own words are its heading's; how a signature spells it (the last part) is the field entry's to say
        if fld:
            rhs = fld.group(1)
        said[m.group(1)] = (head.group(1) + " " if head else "") + "|".join(re.findall(r'"([^"]*)"', rhs))
    keys: dict[str, str] = {}

    def key(c: str) -> str:
        if c not in keys:
            k, owner = kind[c]
            keys[c] = f"{k}[{said.get(c, '')}" + (f" of {key(owner)}" if owner else "") + "]"
        return keys[c]

    for c in kind:
        key(c)
    seen: dict[str, str] = {}
    for c, k in keys.items():
        if k in seen:
            raise Stop(f"{label}: cannot tell `{seen[k]}` and `{c}` apart ({k}); they are two declarations of one kind, one set of words and one owner")
        seen[k] = c
    return keys


def chain(t: typed.Tree) -> list[typed.Tree]:
    """The members of a gf list tree that has no index in front (ConsX x rest, BaseX x [y])."""
    out = []
    while t.name.startswith("Cons"):
        out.append(t.args[-2])
        t = t.args[-1]
    return out + [a for a in t.args if not a.implicit] if t.name.startswith("Base") else out + [t]


def canon(t: typed.Tree, keys: dict[str, str], word_of: dict[str, str]):
    """A tree as nested tuples, a constant read back to its declaration and a word to its text; the implicit arguments are dropped (they are what
    the explicit ones say), and the two lists that stand in no order are sorted."""
    if not t.args:
        if t.name in keys:
            return keys[t.name]
        if t.name in word_of:
            return f"'{word_of[t.name]}'"
        return t.name
    args = [a for a in t.args if not a.implicit]
    if t.name in SORTED_LISTS and len(args) > SORTED_LISTS[t.name]:
        i = SORTED_LISTS[t.name]
        members = sorted((canon(x, keys, word_of) for x in chain(args[i])), key=repr)
        return (t.name,) + tuple(canon(a, keys, word_of) for a in args[:i]) + (("set",) + tuple(members),) + tuple(canon(a, keys, word_of) for a in args[i + 1:])
    return (t.name,) + tuple(canon(a, keys, word_of) for a in args)


def without_signature(c):
    """An entry's tree with its signature put aside, and the signature: the entry and the signature are compared apart."""
    if isinstance(c, tuple):
        if c and c[0] == "SigOf":
            return "SIG", c
        out, sig = [], None
        for x in c:
            y, s = without_signature(x)
            out.append(y)
            sig = sig or s
        return tuple(out), sig
    return c, None


class Item:
    def __init__(self, kind: str, key: tuple, text: str, tree=None, read: bool = True, line: int | None = None):
        self.kind, self.key, self.text, self.tree, self.read, self.line = kind, key, text, tree, read, line


class Page:
    """One text of a page, read: its rules and its declarations as items, and the lines no tree holds."""

    def __init__(self, source: str, name: str, label: str, run: Path):
        d = run / label
        d.mkdir(parents=True, exist_ok=True)
        page = d / name
        page.write_text(source, encoding="utf-8")
        try:
            rep = typed.typed(page, d / "keep")
        except Exception as e:                                  # the reader stops on the page: it is named, no tree is guessed
            raise Stop(f"{label}: the typed reader stops on the page: {str(e).splitlines()[0] if str(e) else type(e).__name__}") from e
        self.keys = constant_keys(d / "keep", label)
        self.rules: dict[tuple, Item] = {}
        self.decls: dict[tuple, Item] = {}
        word_of = {k: v for k, v in rep["words"].items()}
        held: list[str] = []
        seen: dict[str, int] = {}
        for r in rep["rows"]:
            n = seen[r["label"]] = seen.get(r["label"], 0) + 1
            parts = r["parts"]
            ok = bool(parts) and all(p["verdict"] == "one tree" for p in parts)
            tree = ("sentences",) + tuple(sorted((canon(typed.read_tree(p["tree"]), self.keys, word_of) for p in parts), key=repr)) if ok else None
            self.rules[(r["label"], n)] = Item("rule", (r["label"], n), words(r["text"]), tree, ok, r.get("line"))
            held += [words(r["text"]), words(r["label"] + ": " + r["text"])]       # a rule's line is its label and its text
        rows = rep["lines"]["rows"]
        entries: dict[int, list[dict]] = {}
        for r in rows:
            if r["entry"] is None:
                continue
            entries.setdefault(r["entry"], []).append(r)
        for e, rs in entries.items():
            head = next((x for x in rs if x["form"] == "heading"), rs[0])
            title = words(head["text"].lstrip("#").strip())
            n = seen[("e", title)] = seen.get(("e", title), 0) + 1
            ok = all(x["trees"] == 1 for x in rs)
            etext = " ¶ ".join(words(x["text"]) for x in rs if not x["form"].startswith("sig "))
            sigtext = " ¶ ".join(words(x["text"]) for x in rs if x["form"].startswith("sig "))
            held += [words(x["text"]) for x in rs]
            if not ok:
                self.decls[("entry", title, n)] = Item("entry", (title, n), etext, None, False, head["line"])
                if sigtext:
                    self.decls[("signature", title, n)] = Item("signature", (title, n), sigtext, None, False, head["line"])
                continue
            tree, sig = without_signature(canon(typed.read_tree(head["tree"]), self.keys, word_of))
            self.decls[("entry", title, n)] = Item("entry", (title, n), etext, tree, True, head["line"])
            if sigtext or sig:
                self.decls[("signature", title, n)] = Item("signature", (title, n), sigtext, sig, True, head["line"])
        by_form: dict[str, list[dict]] = {}
        for r in rows:
            if r["entry"] is None:
                by_form.setdefault(r["form"], []).append(r)
                held.append(words(r["text"]))
        for form, rs in by_form.items():
            for i, x in enumerate(rs, 1):
                ok = x["trees"] == 1
                tree = canon(typed.read_tree(x["tree"]), self.keys, word_of) if ok else None
                self.decls[("line", form, i)] = Item("line", (form, i), words(x["text"]), tree, ok, x["line"])
        blob = "\n".join(held)
        self.prose = [words(ln) for ln in source.split("\n") if ln.strip() and words(ln) not in blob]


# ------------------------------------------------------------------------------------------------ comparing
def leaves(x) -> str:
    """The words a canonical tree says, in order: what a reader sees of a member of a list."""
    if isinstance(x, tuple):
        return " ".join(y for y in (leaves(z) for z in x[1:]) if y)
    return x.strip("'") if x.startswith("'") else x if "[" in x else ""


def first_part(a, b, path: tuple = ()) -> str:
    """The first place two trees part: the path of constructors down to it, and what each says there."""
    if isinstance(a, tuple) and isinstance(b, tuple) and a and b and a[0] == "set" and b[0] == "set":       # a list in no order: what only one of them has
        only_a, only_b = [x for x in a[1:] if x not in b[1:]], [y for y in b[1:] if y not in a[1:]]
        show = lambda x: leaves(x) or str(x[0])       # noqa: E731
        return " > ".join(path) + (" : " if path else "") + "only the first has " + (", ".join(map(show, only_a)) or "none") + "; only the second has " + (", ".join(map(show, only_b)) or "none")
    if isinstance(a, tuple) and isinstance(b, tuple) and a and b and a[0] == b[0] and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a[1:], b[1:]), 1):
            if x != y:
                return first_part(x, y, path + (a[0],))
        return " > ".join(path + (a[0],))
    show = lambda x: x[0] if isinstance(x, tuple) and x else str(x)       # noqa: E731
    return " > ".join(path) + (" : " if path else "") + f"{show(a)} against {show(b)}"


def verdict(a: Item, b: Item) -> tuple[str, dict]:
    if a.text == b.text:
        if a.read and b.read and a.tree != b.tree:
            return "says another thing", {"parts": first_part(a.tree, b.tree), "words": "the words are the same; a declaration they name is not"}
        return "same", {}
    if not (a.read and b.read):
        had = lambda x: "one tree" if x.read else "no one tree"      # noqa: E731
        return "not read", {"why": f"the words differ; the first has {had(a)} and the second has {had(b)}"}
    if a.tree == b.tree:
        return "worded again", {}
    return "says another thing", {"parts": first_part(a.tree, b.tree)}


def compare(a: Page, b: Page) -> dict:
    out: dict[str, list] = {"rules": [], "declarations": []}

    def row(kind, label, v, detail, x: Item | None, y: Item | None):
        r = {"kind": kind, "label": label, "verdict": v, **detail}
        if x is not None:
            r["before"] = x.text
        if y is not None:
            r["after"] = y.text
        return r

    # rules: by label, then what is left by its tree (moved)
    gone = [k for k in a.rules if k not in b.rules]
    added = [k for k in b.rules if k not in a.rules]
    for k, x in a.rules.items():
        if k in b.rules:
            v, d = verdict(x, b.rules[k])
            out["rules"].append(row("rule", k[0], v, d, x, b.rules[k]))
    for k in list(gone):
        x = a.rules[k]
        if not x.read:
            continue
        hit = next((j for j in added if b.rules[j].read and b.rules[j].tree == x.tree), None)
        if hit is not None:
            y = b.rules[hit]
            out["rules"].append(row("rule", k[0], "moved", {"to": hit[0], "worded again": x.text != y.text}, x, y))
            gone.remove(k)
            added.remove(hit)
    out["rules"] += [row("rule", k[0], "gone", {}, a.rules[k], None) for k in gone]
    out["rules"] += [row("rule", k[0], "added", {}, None, b.rules[k]) for k in added]
    # declarations: an entry and a signature by heading, a line of a fixed form within its form, an exact tree first
    for k, x in a.decls.items():
        if k[0] in ("entry", "signature") and k in b.decls:
            v, d = verdict(x, b.decls[k])
            out["declarations"].append(row(k[0], k[1], v, d, x, b.decls[k]))
    for k, x in a.decls.items():
        if k[0] in ("entry", "signature") and k not in b.decls:
            out["declarations"].append(row(k[0], k[1], "gone", {}, x, None))
    for k, y in b.decls.items():
        if k[0] in ("entry", "signature") and k not in a.decls:
            out["declarations"].append(row(k[0], k[1], "added", {}, None, y))
    forms = {k[1] for k in list(a.decls) + list(b.decls) if k[0] == "line"}
    for form in sorted(forms):
        xs = [x for k, x in a.decls.items() if k[0] == "line" and k[1] == form]
        ys = [y for k, y in b.decls.items() if k[0] == "line" and k[1] == form]
        for x in list(xs):
            hit = next((y for y in ys if x.text == y.text and x.read == y.read and x.tree == y.tree), None)
            if hit is not None:
                xs.remove(x)
                ys.remove(hit)
                out["declarations"].append(row("line", form, "same", {}, x, hit))
        for x in list(xs):
            hit = next((y for y in ys if x.read and y.read and x.tree == y.tree), None)
            if hit is not None:
                xs.remove(x)
                ys.remove(hit)
                out["declarations"].append(row("line", form, "worded again", {}, x, hit))
        while xs and ys:
            x, y = xs.pop(0), ys.pop(0)
            v, d = verdict(x, y)
            out["declarations"].append(row("line", form, v, d, x, y))
        out["declarations"] += [row("line", form, "gone", {}, x, None) for x in xs]
        out["declarations"] += [row("line", form, "added", {}, None, y) for y in ys]
    sm = difflib.SequenceMatcher(None, a.prose, b.prose, autojunk=False)
    out["prose lines differ"] = sum(max(i2 - i1, j2 - j1) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal")
    return out


def count(rows: list[dict]) -> dict[str, int]:
    return {w: sum(1 for r in rows if r["verdict"] == w) for w in WORDS}


# ------------------------------------------------------------------------------------------------ the call
def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=True).stdout


def text_at(commit: str | None, path: str) -> str | None:
    """The page at a commit (`git show`), or in the working tree where there is no commit; None where the page is not there."""
    if commit is None:
        p = ROOT / path
        return p.read_text(encoding="utf-8") if p.exists() else None
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{commit}:{path}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def pages_between(a: str, b: str | None) -> list[str]:
    names = git("diff", "--name-only", a, *([b] if b else []), "--", "library/atoms/*.idd").split()
    return sorted(names)


def diff_page(path: str, a: str, b: str | None, run: Path) -> dict:
    t0 = time.time()
    ta, tb = text_at(a, path), text_at(b, path)
    res: dict = {"page": path}
    if ta is None or tb is None:
        res["verdict"] = "added" if ta is None else "gone"
        res["rules"], res["declarations"], res["prose lines differ"] = [], [], 0
        res["seconds"] = round(time.time() - t0, 1)
        return res
    name = Path(path).name
    try:
        pa, pb = Page(ta, name, "a", run), Page(tb, name, "b", run)
    except Stop as e:
        res.update(verdict="not read", stop=str(e), rules=[], declarations=[], **{"prose lines differ": 0})
        res["seconds"] = round(time.time() - t0, 1)
        return res
    res.update(compare(pa, pb))
    res["seconds"] = round(time.time() - t0, 1)
    res["verdict"] = "page"
    return res


def exit_code(pages: list[dict]) -> int:
    rows = [r for p in pages for r in p["rules"] + p["declarations"]]
    code = 0
    for p in pages:
        if p["verdict"] in ("added", "gone"):
            code = max(code, 1)
        if p["verdict"] == "not read":
            code = 2
    for r in rows:
        if r["verdict"] in ("says another thing", "added", "gone"):
            code = max(code, 1)
        if r["verdict"] == "not read":
            code = 2
    return code


def render(pages: list[dict]) -> str:
    rules = [r for p in pages for r in p["rules"]]
    decls = [r for p in pages for r in p["declarations"]]
    cr, cd = count(rules), count(decls)
    say = lambda c: ", ".join(f"{n} {w}" for w, n in c.items())      # noqa: E731
    out = [f"rules: {say(cr)}; declarations: {say(cd)}"]
    for p in pages:
        out.append(f"\n{p['page']} ({p['seconds']} s): " + (p["verdict"] + (" page" if p["verdict"] in ("added", "gone") else "") if p["verdict"] != "page" else
                                                            f"{p['prose lines differ']} lines no tree holds differ"))
        if p.get("stop"):
            out.append("  " + p["stop"])
        for r in p["rules"] + p["declarations"]:
            if r["verdict"] == "same":
                continue
            out.append(f"  {r['kind']} {r['label']}: {r['verdict']}" + (f" (to {r['to']})" if r.get("to") else ""))
            if r["verdict"] in ("says another thing", "not read", "worded again", "moved"):
                if "before" in r:
                    out.append(f"    before: {r['before']}")
                if "after" in r:
                    out.append(f"    after:  {r['after']}")
                if r.get("parts"):
                    out.append(f"    the trees part at: {r['parts']}")
                if r.get("why"):
                    out.append(f"    {r['why']}")
    return "\n".join(out)


def main(argv: list[str]) -> int:
    args, page, as_json = [], None, False
    it = iter(argv)
    for a in it:
        if a == "--page":
            page = next(it)
        elif a == "--json":
            as_json = True
        else:
            args.append(a)
    if not 1 <= len(args) <= 2:
        print(__doc__)
        return 64
    a, b = args[0], (args[1] if len(args) == 2 else None)
    paths = [page] if page else pages_between(a, b)
    run = Path(tempfile.mkdtemp(prefix="typed-diff-"))
    try:
        pages = [diff_page(p, a, b, run) for p in paths]
    finally:
        shutil.rmtree(run, ignore_errors=True)
    if as_json:
        rules = [r for p in pages for r in p["rules"]]
        decls = [r for p in pages for r in p["declarations"]]
        print(json.dumps({"rules": count(rules), "declarations": count(decls), "pages": pages}, indent=1))
    else:
        print(render(pages))
    return exit_code(pages)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
