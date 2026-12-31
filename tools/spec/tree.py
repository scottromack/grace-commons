#!/usr/bin/env python3
"""The typed grammar's tree as one Hydra module (unit `spec-first: the tree's type, the check and the interpreter are
Hydra modules, printed to Rocq and to TypeScript`, step 2): one union type for each category of tools/grammar/GraceTyped.gf
that has constructors, one variant for each constructor of it, no more and no fewer, and the module is written from the
grammar's own abstract syntax, so no table of names stands here.

    python3 tools/spec/tree.py <out dir>        writes <out dir>/grace/spec_tree.json

What the module holds, from the abstract:
  - a category with constructors is a union, one variant for each constructor; a variant holds its explicit arguments
    (an implicit one, `{m}` or `{a}`, is an index the tree does not carry): none is a unit, one is the argument's own
    type, two or more are a record named `<Constructor>Args` with one field for each;
  - a category with none (a word, a name the page declares: an action, a record, a field, an input, a refusal, a
    payload, a bound, an actor, a member) is a string: the word, or the name of the page's own constant;
  - a list category `[X]` is a list of X; the index of a category (`Cond m a`, `Fld r`) is its type in the grammar and
    is dropped here (Hydra has no dependent type; the grammar's parse is what keeps a name in its place).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
GF = ROOT / "tools" / "grammar" / "GraceTyped.gf"
MODULE = "grace.spec_tree"


class Abstract:
    """cats: name -> its index types; funs: constructor -> (explicit args [(field name, type text)], all args, result category)."""

    def __init__(self, path: Path = GF):
        text = "\n".join(ln.split("--")[0] for ln in path.read_text(encoding="utf-8").splitlines())
        text = text[text.index("abstract GraceTyped"):]
        i_cat, i_fun = re.search(r"^\s*cat\s*$", text, re.M).end(), re.search(r"^\s*fun\s*$", text, re.M).end()
        cat_part, fun_part = text[i_cat:text.index("fun", i_cat)], text[i_fun:text.rindex("}")]
        self.cats: dict[str, list[str]] = {}
        self.lists: dict[str, int] = {}           # a list category (GF's own: BaseX, ConsX) -> its least length
        for st in (s.strip() for s in cat_part.split(";") if s.strip()):
            for m in re.finditer(r"\[(\w+)((?: \w+)*)\]\{(\d)\}|\[(\w+)\]|(\w+)((?: \w+)*)", st):
                if m.group(1):
                    self.lists[m.group(1)] = int(m.group(3))
                elif m.group(4):
                    self.lists[m.group(4)] = 1
                else:
                    self.cats.setdefault(m.group(5), (m.group(6) or "").split())
        self.funs: dict[str, tuple[list[tuple[str, str]], list[tuple[str, str, bool]], str]] = {}
        for st in (s.strip() for s in fun_part.split(";") if s.strip()):
            names, _, typ = st.partition(":")
            parts = split_top(typ.strip(), "->")
            args, explicit = [], []
            for p in parts[:-1]:
                p = p.strip()
                implicit = False
                name = ""
                m = re.fullmatch(r"\((\{?)(\w+)\}?\s*:\s*(.+)\)", p)
                if m:
                    implicit, name, p = bool(m.group(1)), m.group(2), m.group(3).strip()
                args.append((name, p, implicit))
            res = parts[-1].strip().split()[0]
            for n in (x.strip() for x in names.split(",") if x.strip()):
                self.funs[n] = (self.explicit(args), args, res)

    @staticmethod
    def explicit(args: list[tuple[str, str, bool]]) -> list[tuple[str, str]]:
        out, seen = [], {}
        for name, typ, implicit in args:
            if implicit:
                continue
            base = name or re.sub(r"\W", "", typ.split()[0]).lower()
            seen[base] = seen.get(base, 0) + 1
            out.append((base if seen[base] == 1 else f"{base}{seen[base]}", typ))
        return out

    def has_constructors(self, cat: str) -> bool:
        return any(res == cat for _, _, res in self.funs.values())

    def constructors(self, cat: str) -> list[str]:
        return [n for n, (_, _, res) in self.funs.items() if res == cat]


def split_top(s: str, sep: str) -> list[str]:
    """Split at a separator outside any parenthesis or brace."""
    out, depth, cur, i = [], 0, "", 0
    while i < len(s):
        if s[i] in "({[":
            depth += 1
        elif s[i] in ")}]":
            depth -= 1
        if depth == 0 and s.startswith(sep, i):
            out.append(cur)
            cur, i = "", i + len(sep)
            continue
        cur += s[i]
        i += 1
    out.append(cur)
    return out


def hydra_type(ab: Abstract, typ: str) -> dict:
    """The Hydra type of a grammar type's text: a list, a union or record of the module, or a string."""
    typ = typ.strip()
    if typ.startswith("["):
        return {"list": hydra_type(ab, typ[1:typ.index("]")])}
    cat = typ.split()[0]
    return {"variable": f"{MODULE}.{cat}"} if ab.has_constructors(cat) else {"literal": "string"}


def annotated(body: dict, description: str) -> dict:
    return {"annotated": {"body": body, "annotation": {"map": [
        {"key": {"variable": "description"}, "value": {"literal": {"string": description}}}]}}}


def type_def(name: str, body: dict, description: str) -> dict:
    return {"type": {"name": f"{MODULE}.{name}", "body": {"variables": [], "body": annotated(body, description),
                                                             "constraints": []}}}


def module(ab: Abstract | None = None) -> dict:
    ab = ab or Abstract()
    defs = []
    for cat in ab.cats:
        if not ab.has_constructors(cat):
            continue
        variants = []
        for c in ab.constructors(cat):
            args = ab.funs[c][0]
            if not args:
                t: dict | str = "unit"
            elif len(args) == 1:
                t = hydra_type(ab, args[0][1])
            else:
                t = {"variable": f"{MODULE}.{c}Args"}
                defs.append(type_def(f"{c}Args", {"record": [{"name": n, "type": hydra_type(ab, ty)} for n, ty in args]},
                                     f"The arguments of {c}, in the order the grammar gives them"))
            variants.append({"name": c, "type": t})
        defs.append(type_def(cat, {"union": variants}, f"A {cat} of tools/grammar/GraceTyped.gf: one variant for each constructor"))
    return {"name": MODULE,
            "metadata": {"description": "Generated by tools/spec/tree.py from tools/grammar/GraceTyped.gf; never edited",
                         "comments": [], "seeAlso": [], "provisions": []},
            "dependencies": [], "definitions": defs}


def main(argv: list[str]) -> int:
    out = Path(argv[0]) / "grace"
    out.mkdir(parents=True, exist_ok=True)
    m = module()
    (out / "spec_tree.json").write_text(json.dumps(m, indent=1) + "\n", encoding="utf-8")
    kinds = sum(1 for d in m["definitions"] if "union" in json.dumps(d["type"]["body"])[:120])
    print(f"{MODULE}: {len(m['definitions'])} types -> {out / 'spec_tree.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
