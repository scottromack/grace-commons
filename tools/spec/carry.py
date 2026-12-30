#!/usr/bin/env python3
"""Carry the typed grammar's tree into a term of grace.spec_tree (tools/spec/tree.py), constructor for constructor
(unit `spec-first: the tree's type, the check and the interpreter are Hydra modules, printed to Rocq and to TypeScript`,
step 2). It decides nothing: a node is the variant of its own constructor, its explicit arguments are the variant's, a
list is a list, and a leaf is a string, the word or the name of the page's own constant. It holds no table of names and
no table of frames: what each constructor is, is read from the grammar's abstract syntax (tools/spec/tree.py). Where
it would need one, the unit stops.

    carry(tree, word_of)        a typed.Tree (typed.read_tree of the grammar's text) -> a Hydra term, as Hydra's JSON
    shape(tree), term_shape(term)   the tree and the term as one nested value each: equal where nothing was lost or added
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "tools" / "grammar"))
import tree as T  # noqa: E402
import typed  # noqa: E402

AB = T.Abstract()


def string(s: str) -> dict:
    return {"literal": {"string": s}}


def inject(cat: str, name: str, term) -> dict:
    return {"inject": {"typeName": f"{T.MODULE}.{cat}", "field": {"name": name, "term": term}}}


def record(name: str, fields: list[tuple[str, dict]]) -> dict:
    return {"record": {"typeName": f"{T.MODULE}.{name}", "fields": [{"name": n, "term": t} for n, t in fields]}}


def carry_as(t: "typed.Tree", typ: str, word_of: dict[str, str]) -> dict:
    """The tree at a place of the grammar's type `typ`: a list, a leaf name or a constructor's node."""
    typ = typ.strip()
    if typ.startswith("["):
        elem = typ[1:typ.index("]")]
        return {"list": [carry_as(e, elem, word_of) for e in typed.elems(t, base=AB.lists[elem.split()[0]])]}
    cat = typ.split()[0]
    if not AB.has_constructors(cat):
        if t.args:
            raise ValueError(f"{t.name}: a {cat} is a name the page declares, and it has arguments")
        return string(word_of.get(t.name, t.name))
    return carry(t, word_of)


def carry(t: "typed.Tree", word_of: dict[str, str]) -> dict:
    if t.name not in AB.funs:
        raise ValueError(f"{t.name}: no constructor of tools/grammar/GraceTyped.gf")
    args, _, cat = AB.funs[t.name]
    given = [a for a in t.args if not a.implicit]
    if len(given) != len(args):
        raise ValueError(f"{t.name}: {len(given)} arguments, the grammar gives {len(args)}")
    parts = [(n, carry_as(a, ty, word_of)) for a, (n, ty) in zip(given, args)]
    if not parts:
        return inject(cat, t.name, "unit")
    if len(parts) == 1:
        return inject(cat, t.name, parts[0][1])
    return inject(cat, t.name, record(f"{t.name}Args", parts))


def shape(t: "typed.Tree") -> tuple:
    """A grammar tree as the term carries it: its constructor and its explicit arguments, a list flattened into a
    Python list (GF's index arguments in front of a list's members, and an implicit argument, are not carried)."""
    if t.name in AB.funs:
        args = AB.funs[t.name][0]
        given = [a for a in t.args if not a.implicit]
        return (t.name,) + tuple(shape_as(a, ty) for a, (_, ty) in zip(given, args))
    return ("leaf", t.name)


def shape_as(t: "typed.Tree", typ: str):
    typ = typ.strip()
    if typ.startswith("["):
        elem = typ[1:typ.index("]")]
        return [shape_as(e, elem) for e in typed.elems(t, base=AB.lists[elem.split()[0]])]
    if not AB.has_constructors(typ.split()[0]):
        return ("leaf", t.name)
    return shape(t)


def term_shape(term, word_text: dict[str, str] | None = None) -> tuple:
    """The same shape read back from a carried term: what the carry made, and nothing added or lost."""
    word_text = word_text or {}
    f = term["inject"]["field"]
    name, body = f["name"], f["term"]
    args = AB.funs[name][0]
    if body == "unit":
        return (name,)
    parts = [body] if len(args) == 1 else [x["term"] for x in body["record"]["fields"]]
    return (name,) + tuple(term_part(x, ty, word_text) for x, (_, ty) in zip(parts, args))


def term_part(term, typ: str, word_text: dict[str, str]):
    typ = typ.strip()
    if typ.startswith("["):
        return [term_part(x, typ[1:typ.index("]")], word_text) for x in term["list"]]
    if "literal" in term:
        s = term["literal"]["string"]
        return ("leaf", word_text.get(s, s))
    return term_shape(term, word_text)


def main(argv: list[str]) -> int:
    import json
    page = Path(argv[0])
    rep = typed.typed(page if page.is_absolute() else Path.cwd() / page, Path(argv[1]))
    word_of = {}
    n = 0
    for r in rep["rows"]:
        for p in r["parts"]:
            if "tree" in p:
                carry(typed.read_tree(p["tree"]), word_of)
                n += 1
    print(f"{n} rule trees carried")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
