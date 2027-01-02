#!/usr/bin/env python3
"""A page's spec term (unit `spec-first: the tree's type, the check and the interpreter are Hydra modules`, steps 3 to 6):
the trees tools/grammar/typed.py reads from the page, carried by carry.py into the Hydra type of tree.py, in the order of the page.

    python3 tools/spec/spec_term.py library/atoms/list.idd [out.json]

The term is the record `grace.spec_interp.Spec`: `lines` (the trees of the lines no entry holds, a Term line that defines a name by a condition among them), `entries` (one tree for each
entry, an action's among them) and `rules` (one tree for each rule that has one, each place of a rule that is said of more than
one action as its own). A rule that has no typed tree is no part of the term: the report counts it and names it (`left`).
This module decides nothing: it takes the trees as the grammar gave them, and orders them as the page does.
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "tools" / "grammar"))
import carry  # noqa: E402
import typed  # noqa: E402

SPEC_T = "grace.spec_interp.Spec"


def trees_of(rep: dict) -> tuple[list[str], list[str], list[str], list[dict]]:
    """The tree texts of a typed.py report: lines, entries, rules in page order, and the rules left out."""
    rows = rep["lines"]["rows"]
    # a Term line that defines its name by a condition (`LDef`) is a line like the others, in the page's order among them
    defs = [(d["line"], d["tree"]) for d in rep["definitions"]["rows"] + rep["lists"]["rows"] if d["trees"] == 1]
    lines = [t for _, t in sorted([(r["line"], r["tree"]) for r in rows if "tree" in r and r["entry"] is None] + defs, key=lambda x: x[0])]
    entries: dict[int, str] = {}
    for r in rows:
        if "tree" in r and r["entry"] is not None:
            entries.setdefault(r["entry"], r["tree"])
    rules, left = [], []
    for r in rep["rows"]:
        for p in r["parts"]:
            if "tree" in p:
                rules.append(p["tree"])
            else:
                left.append({"label": r["label"], "phrase": p.get("sentence") or p.get("text") or ""})
    return lines, list(entries.values()), rules, left


def definition_names(page: Path) -> list[str]:
    """The constants the rules say by the names a Term line of the page defines by a condition (`nmv_5`: the fifth name of the page's lexicon), in the order of the page."""
    with tempfile.TemporaryDirectory(prefix="spec-defs-") as d:
        rep = typed.typed(page, Path(d))
    return [typed.read_tree(r["tree"]).args[0].args[0].name for r in rep["definitions"]["rows"] if r["trees"] == 1]


def spec_term(page: Path) -> tuple[dict, list[dict]]:
    with tempfile.TemporaryDirectory(prefix="spec-term-") as d:
        rep = typed.typed(page, Path(d))
    lines, entries, rules, left = trees_of(rep)
    words = rep["words"]
    lift = lambda xs: {"list": [carry.carry(typed.read_tree(t), words) for t in xs]}
    term = {"record": {"typeName": SPEC_T, "fields": [
        {"name": "lines", "term": lift(lines)}, {"name": "entries", "term": lift(entries)}, {"name": "rules", "term": lift(rules)}]}}
    return term, left


def main(argv: list[str]) -> int:
    term, left = spec_term(Path(argv[0]))
    text = json.dumps(term, indent=None, separators=(",", ":"))
    if len(argv) > 1:
        Path(argv[1]).write_text(text + "\n", encoding="utf-8")
    f = {x["name"]: len(x["term"]["list"]) for x in term["record"]["fields"]}
    print(f"{argv[0]}: {f['lines']} lines, {f['entries']} entries, {f['rules']} rules; {len(left)} left out", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
