#!/usr/bin/env python3
"""Run the interpreter's TypeScript print (unit `spec-first: the tree's type, the check and the interpreter are Hydra modules`,
steps 5 and 6): print tree.py's and interpreter.py's modules with stock Hydra, put them beside today's printed List and compare.ts
in a folder of the Hydra run folder, run it there, take it away.

    python3 tools/spec/harness.py <hydra run folder>           the comparison of List's runs, as JSON

A Hydra run folder is the one tools/grace/hydra-run.sh makes (the tests take it from GRACE_HYDRA_RUN).
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import interpreter  # noqa: E402
import spec_term  # noqa: E402
import tree  # noqa: E402

LIBS = ("lists", "literals", "logic", "math", "optionals", "strings", "equality", "ordering")


def print_to(run: Path, target: str, json_dir: Path, out: Path) -> None:
    """Hydra's driver, copied into the run folder under a name of its own and taken away after (tools/grace/rocq-check.sh does the same)."""
    where = run / "gen" if target == "typescript" else run
    drv = where / f".spec-driver-{os.getpid()}.ts"
    shutil.copy(ROOT / "tools" / "grace" / "hydra-gen-head.ts.txt", drv)
    try:
        r = subprocess.run(["npx", "tsx", drv.name, "--target", target, "--json-dir", str(json_dir), "--output", str(out)],
                           cwd=where, capture_output=True, text=True, env={**os.environ, "NODE_OPTIONS": "--max-old-space-size=12000"})
        if r.returncode != 0:
            raise RuntimeError(f"Hydra's {target} print failed:\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")
    finally:
        drv.unlink(missing_ok=True)


def modules_json(dest: Path) -> None:
    (dest / "grace").mkdir(parents=True, exist_ok=True)
    (dest / "grace" / "spec_tree.json").write_text(json.dumps(tree.module(), indent=1) + "\n", encoding="utf-8")
    (dest / "grace" / "spec_interp.json").write_text(json.dumps(interpreter.module(), indent=1) + "\n", encoding="utf-8")


def compare(run: Path, depth: int = 3) -> dict:
    run = run.resolve()
    work = run / f".spec-work-{os.getpid()}"
    with tempfile.TemporaryDirectory(prefix="spec-harness-") as tmp:
        tmp = Path(tmp)
        modules_json(tmp / "json")
        print_to(run, "typescript", tmp / "json", tmp / "ts")
        try:
            shutil.copytree(tmp / "ts" / "src" / "main" / "typescript", work)
            lib = work / "grace" / "core" / "overlay" / "typescript" / "lib"
            lib.mkdir(parents=True)
            for n in LIBS:
                (lib / f"{n}.ts").write_text(f'export * from "hydra-kernel/dist/hydra/core/overlay/typescript/lib/{n}.js";\n')
            shutil.copytree(ROOT / "demos" / "todo" / "list" / "gen", work / "list", ignore=shutil.ignore_patterns("*.test.ts", "list-test-runtime.ts"))
            shutil.copy(ROOT / "demos" / "todo" / "runtime" / "runtime.ts", work / "runtime.ts")
            shutil.copy(HERE / "compare.ts", work / "compare.ts")
            term, _ = spec_term.spec_term(ROOT / "library" / "atoms" / "list.idd")
            (work / "spec.json").write_text(json.dumps(term), encoding="utf-8")
            r = subprocess.run(["npx", "tsx", f"{work.name}/compare.ts"], cwd=run, capture_output=True, text=True,
                               env={**os.environ, "SPEC_DEPTH": str(depth)})
            if r.returncode != 0:
                raise RuntimeError(f"the comparison failed:\n{r.stdout[-1500:]}\n{r.stderr[-3000:]}")
            return json.loads(r.stdout.strip().splitlines()[-1])
        finally:
            shutil.rmtree(work, ignore_errors=True)


def main(argv: list[str]) -> int:
    out = compare(Path(argv[0]), int(argv[1]) if len(argv) > 1 else 3)
    print(json.dumps(out, indent=1))
    return 0 if not out["differences"] and all(t["ok"] for t in out["table"]) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
