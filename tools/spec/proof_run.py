#!/usr/bin/env python3
"""The proofs about the interpreter (unit `spec-first: what each rule form means, the two theorems, and List checked, in Rocq`, step 7):
print the tree's type, the interpreter and the check with stock Hydra to Rocq, with List's spec as data, put the hand-written files of
tools/spec/proof/ beside them (meaning.v, meaning_forms.v, store.v, theorems.v, list_history.v) and compile the whole tree, every file in
dependency order. It finds no `Admitted` and no `Axiom` in the hand-written files, and reads what each `Print Assumptions` answered.

    python3 tools/spec/proof_run.py <hydra clone> <hydra run folder> [work dir]     prints one JSON object

The printed files are Hydra's, unedited. The files of tools/spec/proof/ are written by hand, once.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import harness  # noqa: E402
import rocq_run  # noqa: E402
import spec_term  # noqa: E402

PROOF = HERE / "proof"


def main(argv: list[str]) -> int:
    hydra, run = Path(argv[0]).resolve(), Path(argv[1]).resolve()
    work = Path(argv[2]).resolve() if len(argv) > 2 else Path(tempfile.mkdtemp(prefix="spec-proof-"))
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    term, _left = spec_term.spec_term(ROOT / "library" / "atoms" / "list.idd")
    json_dir = work / "json"
    harness.modules_json(json_dir)
    (json_dir / "grace" / "spec_data.json").write_text(json.dumps(rocq_run.data_module({"List": term})), encoding="utf-8")
    kjson = work / "kjson" / "hydra" / "core"
    kjson.mkdir(parents=True)
    for m in ("model", "packaging", "paths", "typing", "util"):
        shutil.copy(hydra / "dist" / "json" / "hydra-kernel" / "src" / "main" / "json" / "hydra" / "core" / f"{m}.json", kjson / f"{m}.json")
    t0 = time.time()
    harness.print_to(run, "rocq", work / "kjson", work / "printed-kernel")
    harness.print_to(run, "rocq", json_dir, work / "printed")
    printed_s = time.time() - t0
    files = sorted(PROOF.glob("*.v"))
    bad = [f.name for f in files if re.search(r"\bAdmitted\b|\bAxiom\b|\bParameter\b|\bHypothesis\b", re.sub(r"\(\*.*?\*\)", "", f.read_text(), flags=re.S))]
    if bad:
        print(json.dumps({"ok": False, "refused": f"an Admitted, Axiom, Parameter or Hypothesis in {bad}"}))
        return 1
    tree = work / "tree"
    subprocess.run(["bash", str(ROOT / "tools" / "grace" / "rocq-assemble.sh"), str(hydra), str(tree), str(work / "printed-kernel" / "src" / "main" / "rocq"),
                    str(work / "printed" / "src" / "main" / "rocq"), "--", *map(str, files)], check=True, capture_output=True)
    t1 = time.time()
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "grace" / "rocq_run.py"), str(tree), str(work / "assumptions.txt")], capture_output=True, text=True)
    res = {"printed s": round(printed_s, 1), "compiled s": round(time.time() - t1, 1), "files": [f.name for f in files], "ok": r.returncode == 0,
           "rocq_run": (r.stdout + r.stderr).strip()[-1500:]}
    a = work / "assumptions.txt"
    if a.exists():
        text = a.read_text()
        res["closed under the global context"] = len(re.findall(r"^Closed under the global context$", text, re.M))
        res["axioms named"] = sorted(set(re.findall(r"\b(hydra_fix|hydra_unreachable|hydra_eq|hydra_compare)\b", text)))
    print(json.dumps(res, indent=1))
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
