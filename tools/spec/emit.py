#!/usr/bin/env python3
"""Print List's spec and the three modules as the tools print them, into demos/todo/list/spec/ (unit `spec-first: the tree's type, the check
and the interpreter are Hydra modules`, the unit's file list).

    python3 tools/spec/emit.py <hydra run folder> [--check]

Writes, under demos/todo/list/spec/ (nothing else under demos/):
    list.spec.json         List's spec term (spec_term.py): the lines, entries and rules of library/atoms/list.idd, as data of grace.spec_interp.Spec
    json/grace/*.json      the three Hydra modules (tree.py, interpreter.py, spec_check.py)
    typescript/            what stock Hydra prints them to for TypeScript
    rocq/                  what stock Hydra prints them to for Rocq (the printed files only: assembled and compiled by rocq_run.py)
With --check it writes nothing and exits 1 where a file on disk is not what the tools print now (the test of the print).
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import harness  # noqa: E402
import spec_term  # noqa: E402

DEST = ROOT / "demos" / "todo" / "list" / "spec"


def files(run: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    term, _left = spec_term.spec_term(ROOT / "library" / "atoms" / "list.idd")
    out["list.spec.json"] = json.dumps(term, indent=1) + "\n"
    with tempfile.TemporaryDirectory(prefix="spec-emit-") as tmp:
        tmp = Path(tmp)
        harness.modules_json(tmp / "json")
        for p in sorted((tmp / "json").rglob("*.json")):
            out[f"json/{p.relative_to(tmp / 'json')}"] = p.read_text(encoding="utf-8")
        for target, sub, ext, dest in (("typescript", "typescript", ".ts", "typescript"), ("rocq", "rocq", ".v", "rocq")):
            harness.print_to(run, target, tmp / "json", tmp / target)
            base = tmp / target / "src" / "main" / sub
            for p in sorted(base.rglob(f"*{ext}")):
                rel = p.relative_to(base)
                if rel.parts[0] == "grace":
                    out[f"{dest}/{rel}"] = p.read_text(encoding="utf-8")
    return out


def main(argv: list[str]) -> int:
    run = Path(argv[0])
    want = files(run)
    if "--check" in argv[1:]:
        have = {str(p.relative_to(DEST)) for p in DEST.rglob("*") if p.is_file()}
        bad = sorted((have ^ set(want)) | {n for n, t in want.items() if (DEST / n).exists() and (DEST / n).read_text(encoding="utf-8") != t})
        for n in bad:
            print(f"differs from what the tools print: {n}")
        return 1 if bad else 0
    shutil.rmtree(DEST, ignore_errors=True)
    for n, t in want.items():
        (DEST / n).parent.mkdir(parents=True, exist_ok=True)
        (DEST / n).write_text(t, encoding="utf-8")
    print(f"{len(want)} files under {DEST.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
