#!/usr/bin/env python3
"""What a run of Profile's QuickChick tests found (run-quickchick.sh calls it): for the printed code, every test's
result, its time and the cases that met its hypotheses, and each counterexample; for each planted fault (Profile has no
buggy twin; plants.py's faults stand in for twins), the tests that fail on it and pass on the printed code (a fault is
caught when one at least does), and why a fault not planted is not; a plant Rocq refused is reported so (unit `proof:
generated checks for Profile`; Ordering's summary.py, demos/todo/ordering/proof/checks, with Actor Identity's refused
plants). Task's reading of a run (demos/todo/task/proof/quickchick/summary.py) is reused.

    python3 summary.py <results dir>
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("task_summary", HERE.parents[2] / "task/proof/quickchick/summary.py")
_task = importlib.util.module_from_spec(_spec)
sys.path.insert(0, str(HERE.parents[2] / "task/proof/quickchick"))   # Task's summary imports Task's plants
_spec.loader.exec_module(_task)
_spec = importlib.util.spec_from_file_location("profile_plants", HERE / "plants.py")
plants = importlib.util.module_from_spec(_spec)   # Profile's (Task's summary has already imported Task's as plants)
_spec.loader.exec_module(plants)

read = _task.read


def main(argv: list[str]) -> int:
    res = Path(argv[0])
    printed = read(res / "printed.txt")
    rules = {s["name"]: s for s in json.loads((res / "statements.json").read_text())}
    unstated = [s["name"] for s in rules.values() if not s["stated"]]
    print(f"summary: {len(rules)} statements, {len(rules) - len(unstated)} made tests"
          + (f"; unstated: {', '.join(unstated)}" if unstated else ""))
    times = sorted(r["time"] for r in printed.values())
    if times:
        print(f"  time per test: median {times[len(times) // 2]:.3f} s, longest {times[-1]:.3f} s, all {sum(times):.1f} s")
    for kind in ("passed", "gave up", "failed", "unknown"):
        names = [n for n, r in printed.items() if r["result"] == kind]
        if names:
            print(f"  {kind}: {len(names)}")
    for n, r in printed.items():
        print(f"  {n}: {r['result']}, {r['tests']} cases met, {r['discards']} discards, {r['time']:.2f} s")
        if r["result"] == "failed":
            print(f"    FAILED: {rules.get(n, {}).get('rule', '')[:160]}")
            for x in r["counterexample"]:
                print(f"      {x[:300]}")
    false_on_printed = {n for n, r in printed.items() if r["result"] == "failed"}
    summary: dict = {"printed": {n: {k: r[k] for k in ("result", "tests", "discards", "time")} for n, r in printed.items()},
                     "twins": {}}
    matched = 0
    for twin, (fault, how, edits) in plants.PLANTS.items():
        kind = "fault"
        path = res / f"{twin}.txt"
        if not edits:
            summary["twins"][twin] = {"matched": False, "why": how, "kind": kind}
            print(f"  twin {twin} ({kind}): {how}")
            continue
        if (res / f"{twin}.refused").exists():
            summary["twins"][twin] = {"matched": False, "why": "Rocq refused the plant", "kind": kind}
            print(f"  twin {twin} ({kind}): Rocq refused the plant")
            continue
        if not path.exists():
            print(f"  twin {twin} ({kind}): not run")
            continue
        got = read(path)
        catches = [n for n, r in got.items() if r["result"] == "failed" and n not in false_on_printed]
        summary["twins"][twin] = {"matched": bool(catches), "caught_by": catches, "kind": kind,
                                  "tests": {n: got[n]["tests"] for n in catches}}
        matched += bool(catches)
        caught = ", ".join(f"{n} ({got[n]['tests']})" for n in catches)
        print(f"  twin {twin} ({kind}): " + (f"MATCHED by {caught}" if catches else f"unmatched: {how}"))
        for n in catches[:1]:
            for x in got[n]["counterexample"]:
                print(f"      {x[:300]}")
    print(f"summary: planted faults caught by QuickChick {matched} of {len(plants.PLANTS)}")
    (res / "summary.json").write_text(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
