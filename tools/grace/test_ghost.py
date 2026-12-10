#!/usr/bin/env python3
"""Tests for tools/grace/ghost.py on the render demos/todo: every invariant names an enforcer; the enforcers are found
in the built code (a store key, a guard, no removal); and a build that loses an enforcer fails the check (a copy of an
atom's generated service that takes a record out leaves its no-removal invariant unenforced).

    python3 tools/grace/test_ghost.py
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RENDER = ROOT / "demos" / "todo"


def run(render: Path, out: Path) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(HERE / "ghost.py"), str(render), "--out", str(out)], capture_output=True, text=True)


def main() -> int:
    problems = []

    def check(name: str, ok: bool, got) -> None:
        print(("ok   " if ok else "FAIL ") + name)
        if not ok:
            problems.append(f"{name}: {str(got)[:300]}")

    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "ghost.md"
        p = run(RENDER, out)
        table = out.read_text() if out.exists() else ""
        check("every invariant of the app and its atoms names an enforcer", p.returncode == 0 and "0 unenforced" in p.stdout, p.stdout)
        check("a key two records never share is the store's key",
              "| task Invariant" not in table or "| list Invariant 1.1 | A list id MUST NOT name two list records. | store key |" in table,
              [l for l in table.splitlines() if "list Invariant 1.1" in l])
        check("a status that never leaves a state is a guard of every action that writes it",
              any(l.startswith("| assignment Invariant 4.1 ") and "| guard |" in l for l in table.splitlines()),
              [l for l in table.splitlines() if "assignment Invariant 4.1" in l])
        check("an app rule of another module waits for its build, and is not counted",
              any("App permission 49" in l and "AI members" in l for l in table.splitlines()), "")
        # sabotage: Assignment's service takes a record out; its Invariant 10.1 (never delete) loses its enforcer
        copy = Path(td) / "todo"
        shutil.copytree(RENDER, copy, ignore=shutil.ignore_patterns("node_modules", "proof", "*.tsx"), symlinks=True)
        svc = copy / "assignment" / "gen" / "assignment_service.ts"
        svc.write_text(re.sub(r'tag : "record",(\s*)value : changedAssignment\}', r'tag : "takeOut",\1value : changedAssignment}',
                              svc.read_text(), count=1))
        p2 = run(copy, Path(td) / "ghost2.md")
        check("a build that loses an enforcer fails, naming the invariant",
              p2.returncode == 1 and "assignment Invariant 10.1" in p2.stdout, p2.stdout[-400:])
    print(f"test_ghost: {5 - len(problems)} of 5 pass")
    for x in problems:
        print("  " + x)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
