#!/usr/bin/env python3
"""Tests for tools/grace/emit_demo.py, on Task: every rule of the page kinded, no spec restating a rule of the page
(unit `tooling: SpecDD is used minimally`), each spec owning its own files and modifying nothing else, no file owned
twice, each spec's one Must line naming the page at its pin, the generated files copied unedited, and the specs
passing `specdd lint`.

    python3 tools/grace/test_emit_demo.py
"""
from __future__ import annotations

import filecmp
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PAGE = ROOT / "library" / "atoms" / "task.idd"
N = 7
# the built dir: GRACE_TASK_BUILT where it names one (lower_build.py's output, with gen_tests.py's tests beside it), or
# the demo's own gen/, which is that output as emit_demo.py copied it, unedited (the scratch build-out of 2026-11-30 is
# gone from the machine)
import os  # noqa: E402
BUILT = Path(os.environ.get("GRACE_TASK_BUILT") or ROOT / "demos/todo/task/gen")


def by_runs_fails() -> list[str]:
    """A page whose `## Example` is a table of runs (Idempotency Result Memo's): emit_demo.py needs no test in the built
    folder and writes no test runtime of its own, and gen_tests.py prints the page's test beside the service."""
    fails = []
    page = ROOT / "library" / "atoms" / "idempotency-result-memo.idd"
    with tempfile.TemporaryDirectory() as td:
        render = Path(td) / "todo"
        render.mkdir()
        shutil.copy(ROOT / "demos/todo/todo.sdd", render / "todo.sdd")
        built = Path(td) / "built"
        shutil.copytree(ROOT / "demos/todo/idempotency-result-memo/gen", built, ignore=shutil.ignore_patterns("*test*"))
        p = subprocess.run([sys.executable, str(HERE / "emit_demo.py"), str(page), str(built), str(render)],
                           capture_output=True, text=True)
        if p.returncode != 0:
            return [f"the memo's emit: {(p.stdout + p.stderr).strip()[-300:]}"]
        d = render / "idempotency-result-memo"
        held = ROOT / "demos/todo/idempotency-result-memo"
        if not (d / "idempotency-result-memo.test.ts").is_file() or \
                (d / "idempotency-result-memo.test.ts").read_text() != (held / "idempotency-result-memo.test.ts").read_text():
            fails.append("the memo's test beside its service is not the one the demo holds")
        for g in ("idempotency-result-memo.test.ts", "idempotency-result-memo-test-runtime.ts"):
            if (d / "gen" / g).exists():
                fails.append(f"gen/{g}: a page tested by its runs has no test in gen/")
    return fails


def main() -> int:
    # emit_demo builds from the page as committed, so this test holds the demo against a build of the live page; a
    # page ahead of its build has its build owed, which this says and does not count as a fault of the tools
    # (built_page.py)
    sys.path.insert(0, str(HERE))
    import built_page
    owed = built_page.ahead("task")
    if owed:
        print(f"test_emit_demo: waits: Task's page has moved since its demo was built ({owed[0]} to {owed[1]}); "
              "the build that follows moves the pin")
        fails = by_runs_fails()
        for f in fails:
            print("FAIL", f)
        print(f"test_emit_demo: {N - min(N, len(fails))} of {N}")
        return 1 if fails else 0
    fails = by_runs_fails()
    with tempfile.TemporaryDirectory() as td:
        render = Path(td) / "todo"
        render.mkdir()
        shutil.copy(ROOT / "demos/todo/todo.sdd", render / "todo.sdd")
        shutil.copytree(ROOT / "demos/todo/store", render / "store", ignore=shutil.ignore_patterns("*.ts", "*.mjs", "*.sh"))
        # the built dir as lower_build.py leaves it: Hydra's output with the store's table and read plans beside it
        built = Path(td) / "built"
        shutil.copytree(BUILT, built)
        subprocess.run([sys.executable, str(HERE / "lower_store.py"), str(PAGE), str(built / "task_store.ts")],
                       check=True, capture_output=True)
        p = subprocess.run([sys.executable, str(HERE / "emit_demo.py"), str(PAGE), str(built), str(render)],
                           capture_output=True, text=True)
        if p.returncode != 0:
            print(p.stdout, p.stderr)
            print(f"test_emit_demo: 0 of {N}")
            return 1
        m = re.search(r"(\d+) rules kinded, built from library/atoms/task.idd at (\w+)", p.stdout)
        # Operation 84 and 85 since be9b1936; Move's Operation 86 to 92 since a2dec5d5; Read Active's Operation 93 to 98
        # since bb99f9c8, and Composition note 1 and Capability requirement 1 gone since e3d2f485 and a24372e6
        if not m or int(m[1]) != 169:
            fails.append(f"not Task's 169 rules kinded: {p.stdout.splitlines()[:1]}")
        pin = subprocess.run(["git", "-C", str(ROOT), "log", "-1", "--format=%h", "--", "library/atoms/task.idd"],
                             capture_output=True, text=True).stdout.strip()
        labels = set(re.findall(r"^\s*([A-Z][a-z-]+(?: [a-z]+)*? \d+[a-z]?(?:\.\d+)?): ", PAGE.read_text(), re.M))
        owned = []
        for f in ("task.sdd", "task.model.sdd", "task.service.sdd", "task.store.sdd"):
            t = (render / "task" / f).read_text()
            if any(re.search(rf"\b{re.escape(lab)}:", t) for lab in labels):
                fails.append(f"{f} restates a rule of the page")
            owns = (re.search(r"^Owns:\n((?:  .+\n)+)", t, re.M) or [None, ""])[1].split()
            mod = (re.search(r"^Can modify:\n((?:  .+\n)+)", t, re.M) or [None, ""])[1].split()
            if (f == "task.sdd") != (not owns):
                fails.append(f"{f}: Owns {owns}")
            if set(mod) != set(owns):
                fails.append(f"{f}: Owns {owns}, Can modify {mod}")
            owned += owns
            must = re.search(r"^Must:\n((?:  .+\n)+)", t, re.M)[1].splitlines()
            if must != [f"  Be built from library/atoms/task.idd at {pin} and never edited: change the pattern and "
                        "build again."]:
                fails.append(f"{f}: Must {must}")
        if len(owned) != len(set(owned)):
            fails.append(f"a file owned twice: {sorted(owned)}")
        for g in ("task.ts", "task_service.ts", "task_seam.ts", "task.test.ts", "task_store.ts"):
            if not filecmp.cmp(built / g, render / "task" / "gen" / g, shallow=False):
                fails.append(f"gen/{g} differs from the built file")
        lint = subprocess.run(["specdd", "lint", str(render)], capture_output=True, text=True)
        if "0 errors" not in lint.stdout + lint.stderr:
            fails.append(f"specdd lint: {(lint.stdout + lint.stderr).strip()[-200:]}")
    for f in fails:
        print("FAIL", f)
    print(f"test_emit_demo: {N - min(N, len(fails))} of {N}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
