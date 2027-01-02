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
import spec_check as check_mod  # noqa: E402
import interpreter  # noqa: E402
import planted  # noqa: E402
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
    (dest / "grace" / "spec_check.json").write_text(json.dumps(check_mod.module(), indent=1) + "\n", encoding="utf-8")


def in_run_folder(run: Path, script: str, files: dict[str, str], env: dict[str, str] | None = None) -> dict:
    """Print the three modules to TypeScript, put them beside today's printed List and the harness, run `script` there, take it away."""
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
            shutil.copytree(ROOT / "demos" / "todo" / "credential" / "gen", work / "credential", ignore=shutil.ignore_patterns("*.test.ts", "credential-test-runtime.ts"))
            shutil.copy(ROOT / "demos" / "todo" / "runtime" / "runtime.ts", work / "runtime.ts")
            for f in ("compare.ts", "compare_revoke.ts", "check.ts", "calls.ts", "decode.ts", "rows.json"):
                shutil.copy(HERE / f, work / f)
            for name, text in files.items():
                (work / name).write_text(text, encoding="utf-8")
            r = subprocess.run(["npx", "tsx", f"{work.name}/{script}"], cwd=run, capture_output=True, text=True, env={**os.environ, **(env or {})})
            if r.returncode != 0:
                raise RuntimeError(f"{script} failed:\n{r.stdout[-1500:]}\n{r.stderr[-3000:]}")
            return json.loads(r.stdout.strip().splitlines()[-1])
        finally:
            shutil.rmtree(work, ignore_errors=True)


def compare(run: Path, depth: int = 3, bench: bool = False) -> dict:
    term, _ = spec_term.spec_term(ROOT / "library" / "atoms" / "list.idd")
    return in_run_folder(run, "compare.ts", {"spec.json": json.dumps(term)}, {"SPEC_DEPTH": str(depth), **({"SPEC_BENCH": "1"} if bench else {})})


def compare_revoke(run: Path) -> dict:
    """compare_revoke.ts: every call of [Revoke] over the fixed set, today's printed Credential beside the interpreter's print (step 9 of `spec-first: [Revoke] of Credential has its meaning, and both theorems are said of it`)."""
    term, _ = spec_term.spec_term(ROOT / "library" / "atoms" / "credential.idd")
    return in_run_folder(run, "compare_revoke.ts", {"spec.json": json.dumps(term)})


def checks(run: Path) -> dict:
    """The check's TypeScript print on List, on each plant and on each spec planted.answers gives: {name: [problem]}, what each plant must be
    refused for (what the answer specs must be refused for is nothing), and the interpreter's answers to the calls on the answer specs, with what
    each must be."""
    term, _ = spec_term.spec_term(ROOT / "library" / "atoms" / "list.idd")
    ps = planted.plants(term)
    cases = planted.answers(term)
    specs = {"List": term, **{name: t for name, t, _ in ps}, **{f"answers: {c['name']}": c["term"] for c in cases}}
    defs = []
    for page in ("credential", "task"):      # the names a Term line defines by a condition: the constants the rules say them by, and a name no line defines
        t, _ = spec_term.spec_term(ROOT / "library" / "atoms" / f"{page}.idd")
        defs.append({"page": page, "term": t, "names": spec_term.definition_names(ROOT / "library" / "atoms" / f"{page}.idd") + ["nmv_0"]})
    got = in_run_folder(run, "check.ts", {"plants.json": json.dumps(specs), "answers.json": json.dumps(cases), "defs.json": json.dumps(defs)})
    expect = {**{name: sorted(e) for name, _, e in ps}, **{f"answers: {c['name']}": [] for c in cases}}
    return {"problems": got["problems"], "expect": expect, "ms": got["ms"], "answers": got["answers"],
            "answers expect": {c["name"]: [k["expect"] for k in c["calls"]] for c in cases}, "defs": got["defs"]}


def calls(run: Path) -> dict:
    """What calls.ts writes: every run up to two deep over List's four actions, the eleven runs of the table, each outcome in words, the host's
    judgments of each string."""
    term, _ = spec_term.spec_term(ROOT / "library" / "atoms" / "list.idd")
    return in_run_folder(run, "calls.ts", {"spec.json": json.dumps(term)})


def main(argv: list[str]) -> int:
    if len(argv) > 1 and argv[1] == "check":
        out = checks(Path(argv[0]))
        bad = [n for n, e in out["expect"].items() if sorted(set((p["point"], p["action"]) for p in out["problems"][n])) != sorted(set(map(tuple, e)))]
        bad += [n for n, e in out["answers expect"].items() if out["answers"][n] != e]
        print(json.dumps({**out, "wrong": bad, "List": out["problems"]["List"]}, indent=1))
        return 0 if not bad and not out["problems"]["List"] else 1
    out = compare(Path(argv[0]), int(argv[1]) if len(argv) > 1 else 3, bench=len(argv) > 2 and argv[2] == "bench")
    print(json.dumps(out, indent=1))
    return 0 if not out["differences"] and all(t["ok"] for t in out["table"]) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
