#!/usr/bin/env python3
"""An atom's page as its demo was built from it (unit `tooling: Task's toolchain tests read the page their demo was
built from`, 2026-12-02).

The toolchain's tests take Task as their fixture and hold what the tools make of its page against the files built
from it. A page may move ahead of its build: a unit writes rules whose build is a later unit (Task's Reopen,
685f2c15, before `build: Task takes Reopen`). Read against the live page, the tests then fail on the build owed and
not on the tools. So they read the page at the pin the demo's spec names (`Built from library/atoms/task.idd at
<sha>`), and the build that follows moves the pin and the tests with it.

    page(atom)   the live page where it reads as at the pin, else a copy of the page at the pin
    ahead(atom)  (pin, the page's last commit) where the live page differs from the pin, else None
    page(atom, proof=True)  the page as the atom's proof folder was printed from it: the pin its `proof/pin.txt` names
                 (`Built from <page> at <sha>`), where the demo has moved past its proofs, else the demo's pin
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def pin(atom: str = "task", root: Path = ROOT, proof: bool = False) -> tuple[str, str]:
    """The page path and the commit the demo's spec says it was built from; with `proof`, the commit the proof folder
    was printed from, where its pin.txt names one (a build moved the demo ahead of its proofs, whose redraw a proof unit
    owes: Task's Move, unit `build: the live app takes due dates and the completed view`)."""
    pf = root / "demos" / "todo" / atom / "proof" / "pin.txt"
    spec = (pf if proof and pf.is_file() else root / "demos" / "todo" / atom / f"{atom}.sdd").read_text(encoding="utf-8")
    m = re.search(r"Built from (library/atoms/\S+) at (\w+)", spec)
    if not m:
        raise SystemExit(f"stop: demos/todo/{atom}/{atom}.sdd names no page it was built from")
    return m.group(1), m.group(2)


def ahead(atom: str = "task", root: Path = ROOT, proof: bool = False) -> tuple[str, str] | None:
    rel, sha = pin(atom, root, proof)
    if subprocess.run(["git", "-C", str(root), "diff", "--quiet", sha, "--", rel]).returncode == 0:
        return None
    last = subprocess.run(["git", "-C", str(root), "log", "-1", "--format=%h", "--", rel],
                          capture_output=True, text=True).stdout.strip()
    return sha, last


def page(atom: str = "task", root: Path = ROOT, proof: bool = False) -> Path:
    rel, sha = pin(atom, root, proof)
    if ahead(atom, root, proof) is None:
        return root / rel
    # the copy stands inside the repository, which the grammar reads a page's path against, under build/ (derived,
    # never committed), in a folder named as the page's own, since a printer names the page by its folder and name
    d = root / "build" / "built-page" / sha / Path(rel).parent.name
    d.mkdir(parents=True, exist_ok=True)
    out = d / Path(rel).name
    out.write_text(subprocess.run(["git", "-C", str(root), "show", f"{sha}:{rel}"], capture_output=True, text=True,
                                  check=True).stdout, encoding="utf-8")
    return out
