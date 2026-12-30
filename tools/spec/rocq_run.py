#!/usr/bin/env python3
"""The Rocq side of the unit (`spec-first: the tree's type, the check and the interpreter are Hydra modules`, steps 5, 7 and 8):
print the tree's type, the interpreter and the check with stock Hydra to Rocq, with List's spec and the planted specs as data, compile
them with the hand-written part of Hydra's Rocq library (nothing else, no axiom of ours), and compute in Rocq:

  - the check on List and on each plant: the same problems, for the same reasons, the TypeScript print gave (harness.py checks);
  - `Print Assumptions` of `interpret` and of `check`: closed under the global context;
  - the interpreter's read_list over 10,000 records, timed, and its answers on four calls.

    python3 tools/spec/rocq_run.py <hydra clone> <hydra run folder> [work dir]     prints one JSON object

The files this writes of its own (the data module's JSON, the test .v) are made here and are no part of what Hydra printed.
"""
from __future__ import annotations

import json
import os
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
import interpreter as I  # noqa: E402
import planted  # noqa: E402
import spec_term  # noqa: E402

DATA = "grace.spec_data"
RECORDS = 10000


def data_module(specs: dict[str, dict]) -> dict:
    defs = []
    for name, term in specs.items():
        defs.append(I.LA.term_def(f"{DATA}.{name}", [], {"variable": f"{I.NS}.Spec"}, term, f"a spec: {name}"))
    return {"name": DATA, "metadata": {"description": "List's spec term and the planted specs, from tools/spec/spec_term.py and planted.py", "comments": [],
                                       "seeAlso": [], "provisions": []},
            "dependencies": [{"module": I.NS}, {"module": I.TR}], "definitions": defs}


def coq_string(s: str) -> str:
    return '"' + s.replace('"', '""') + '"'


def coq_problem(p: dict) -> str:
    return f'Build_Problem {coq_string(p["point"])} {coq_string(p["action"])} [{"; ".join(str(i) + "%Z" for i in p["at"])}]'


def test_file(expect: dict[str, list[dict]], names: dict[str, str]) -> str:
    """The hand-written test: the check's problems computed in Rocq are the TypeScript print's, one list each; the read over 10,000 records."""
    out = ["Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith hydra.lib.base.",
           "Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data.",
           "Import ListNotations. Open Scope string_scope. Open Scope Z_scope.", ""]
    for n, ps in expect.items():
        out.append(f"Example check_{names[n]} : grace.spec_check.check grace.spec_data.{names[n]} = [{'; '.join(coq_problem(p) for p in ps)}].")
        out.append("Proof. vm_compute. reflexivity. Qed.")
    out += ["", "(* the host: blank is the empty string here, nothing is malformed, a length is the string's own, the one bound is 1024 *)",
            "Definition host : Host := Build_Host (fun s => String.eqb s \"\") (fun s => false) (fun s => hydra.core.lib.strings.length s) [1024].",
            "Definition rec1 (id name author : string) : Stored :=",
            "  Build_Stored \"rec_1\" [Build_Cell \"fld_1_1\" id; Build_Cell \"fld_1_2\" name; Build_Cell \"fld_1_3\" author].",
            f"Definition ids : list string := List.map (fun n => \"L\" ++ hydra.core.lib.literals.printInt32 n) (hydra.core.lib.math.range 1 {RECORDS}).",
            "Definition store : list Stored := List.map (fun id => rec1 id \"name\" \"author\") ids.",
            "Definition read (id : string) : Outcome :=",
            f"  interpret grace.spec_data.List host (Build_Call \"act_4\" [Input_Text id] \"L0\") store.",
            "(* the last record, the first, one that is not there, and a blank *)",
            f"Example read_last : read \"L{RECORDS}\" = Outcome_Answered (Build_Answered (Answer_Found (Build_Found \"found\" [\"name\"; \"author\"])) []).",
            "Proof. vm_compute. reflexivity. Qed.",
            f"Example read_none : read \"L{RECORDS + 1}\" = Outcome_Answered (Build_Answered (Answer_Member \"none\") []).",
            "Proof. vm_compute. reflexivity. Qed.",
            "Time Definition t1 := ltac:(let v := eval vm_compute in (read \"L1\") in exact v).",
            f"Time Definition t2 := ltac:(let v := eval vm_compute in (read \"L{RECORDS}\") in exact v).",
            f"Time Definition t3 := ltac:(let v := eval vm_compute in (read \"L{RECORDS + 1}\") in exact v).",
            "Print Assumptions interpret.", "Print Assumptions grace.spec_check.check."]
    return "\n".join(out) + "\n"


def main(argv: list[str]) -> int:
    hydra, run = Path(argv[0]).resolve(), Path(argv[1]).resolve()
    work = Path(argv[2]).resolve() if len(argv) > 2 else Path(tempfile.mkdtemp(prefix="spec-rocq-"))
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    term, left = spec_term.spec_term(ROOT / "library" / "atoms" / "list.idd")
    ps = planted.plants(term)
    specs = {"List": term, **{f"plant{i}": t for i, (_n, t, _e) in enumerate(ps, 1)}}
    ts = harness.checks(run)
    # the TypeScript print's problems, in the one order, are what Rocq must compute
    expect = {"List": ts["problems"]["List"], **{f"plant{i}": ts["problems"][n] for i, (n, _t, _e) in enumerate(ps, 1)}}
    names = {k: k for k in specs}
    json_dir = work / "json"
    harness.modules_json(json_dir)
    (json_dir / "grace" / "spec_data.json").write_text(json.dumps(data_module(specs)), encoding="utf-8")
    kjson = work / "kjson" / "hydra" / "core"
    kjson.mkdir(parents=True)
    for m in ("model", "packaging", "paths", "typing", "util"):
        shutil.copy(hydra / "dist" / "json" / "hydra-kernel" / "src" / "main" / "json" / "hydra" / "core" / f"{m}.json", kjson / f"{m}.json")
    t0 = time.time()
    harness.print_to(run, "rocq", work / "kjson", work / "printed-kernel")
    harness.print_to(run, "rocq", json_dir, work / "printed")
    printed_s = time.time() - t0
    subprocess.run(["bash", str(ROOT / "tools" / "grace" / "rocq-assemble.sh"), str(hydra), str(work / "tree"),
                    str(work / "printed-kernel" / "src" / "main" / "rocq"), str(work / "printed" / "src" / "main" / "rocq")], check=True, capture_output=True)
    tree = work / "tree"
    (tree / "spec_check_run.v").write_text(test_file(expect, names), encoding="utf-8")
    t1 = time.time()
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "grace" / "rocq_run.py"), str(tree), str(work / "assumptions.txt")], capture_output=True, text=True)
    compiled_s = time.time() - t1
    res: dict = {"printed s": round(printed_s, 1), "compiled s": round(compiled_s, 1), "rocq_run": (r.stdout + r.stderr).strip()[-1500:], "ok": r.returncode == 0}
    if r.returncode == 0:
        env = {**os.environ}
        p = subprocess.run(["coqc", "-Q", ".", "", "-time", "spec_check_run.v"], cwd=tree, capture_output=True, text=True, env=env)
        out = p.stdout + p.stderr
        res["assumptions"] = sorted(set(re.findall(r"^(Closed under the global context)$", out, re.M)))
        res["axioms"] = sorted(set(re.findall(r"^(\w+) :", "\n".join(l for l in out.splitlines() if re.match(r"^\w+ :", l)), re.M)) - set())
        res["times"] = [float(x) for x in re.findall(r"Finished transaction in ([0-9.]+) secs", out)]
        # each `vm_compute.` of the test file, in its order: the check on List and on each plant, then the two reads over 10,000 records
        vm = [float(x) for x in re.findall(r"\[vm_compute\.\] ([0-9.]+) secs", out)]
        res["check seconds"] = dict(zip(["List"] + [f"plant{i}" for i in range(1, len(vm))], vm[:-2]))
        res["read seconds"] = vm[-2:]
        res["out tail"] = out[-1200:]
    print(json.dumps(res, indent=1))
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
