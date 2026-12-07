#!/usr/bin/env python3
"""What a run of List's QuickChick tests found (run-quickchick.sh calls it): every test's result, its time and the
cases that met its hypotheses, and each counterexample. Task's reading of a run (demos/todo/task/proof/quickchick/
summary.py) is reused; List has no twin to plant, so there is no twin table.

    python3 summary.py <results dir>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "task/proof/quickchick"))
from summary import read  # noqa: E402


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
    (res / "summary.json").write_text(json.dumps(
        {n: {k: r[k] for k in ("result", "tests", "discards", "time")} for n, r in printed.items()}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
