#!/usr/bin/env python3
"""Tests for tools/grace/emit_demo.py, on Task: every rule of the page placed once (a spec's Must or Must not, or the
tests), each spec owning its own files and modifying nothing else, the generated files copied unedited, and the
specs passing `specdd lint`.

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
BUILT = Path("/Users/sromack/Develop/grace-scratch/hydra-ts/build-out/gen/src/main/typescript/grace")


def main() -> int:
    fails = []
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
            print("test_emit_demo: 0 of 5")
            return 1
        m = re.search(r"model (\d+), service (\d+), module must (\d+), must not (\d+), tests (\d+)", p.stdout)
        total = sum(int(x) for x in m.groups())
        if total != 127:
            fails.append(f"{total} rules placed, not Task's 127")
        quoted = []
        for f in ("task.sdd", "task.model.sdd", "task.service.sdd"):
            quoted += re.findall(r"^  ([A-Z][a-z-]+(?: [a-z]+)*? \d+[a-z]?(?:\.\d+)?): ", (render / "task" / f).read_text(), re.M)
        if len(quoted) != len(set(quoted)):
            fails.append("a rule quoted in two specs")
        for f, own in (("task.model.sdd", "./task.model.ts"), ("task.service.sdd", "./task.service.ts")):
            t = (render / "task" / f).read_text()
            owns = re.search(r"^Owns:\n((?:  .+\n)+)", t, re.M)[1].split()
            mod = re.search(r"^Can modify:\n((?:  .+\n)+)", t, re.M)[1].split()
            if own not in owns or set(mod) != set(owns):
                fails.append(f"{f}: Owns {owns}, Can modify {mod}")
        for g in ("task.ts", "task_service.ts", "task_seam.ts", "task.test.ts", "task_store.ts"):
            if not filecmp.cmp(built / g, render / "task" / "gen" / g, shallow=False):
                fails.append(f"gen/{g} differs from the built file")
        lint = subprocess.run(["specdd", "lint", str(render)], capture_output=True, text=True)
        if "0 errors" not in lint.stdout + lint.stderr:
            fails.append(f"specdd lint: {(lint.stdout + lint.stderr).strip()[-200:]}")
    for f in fails:
        print("FAIL", f)
    print(f"test_emit_demo: {5 - min(5, len(fails))} of 5")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
