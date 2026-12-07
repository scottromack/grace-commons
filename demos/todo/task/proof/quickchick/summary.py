#!/usr/bin/env python3
"""What a run found (run.sh calls it): for the printed code, every test's result and time, and each counterexample;
for each twin, the tests that fail on it and pass on the printed code. A twin is matched when one at least does.

    python3 summary.py <results dir>
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plants  # noqa: E402


def read(path: Path) -> dict[str, dict]:
    out: dict[str, dict] = {}
    name, lines = None, []
    for line in path.read_text().splitlines():
        if line.startswith("== "):
            name, lines = line[3:].strip(), []
            continue
        m = re.match(r"-- (\S+) ([0-9.]+)s$", line)
        if m and name:
            text = "\n".join(lines)
            r = {"time": float(m.group(2)), "lines": lines}
            if (f := re.search(r"\*\*\* Failed after (\d+) tests and (\d+) shrinks\. \((\d+) discards\)", text)):
                r.update(result="failed", tests=int(f.group(1)), discards=int(f.group(3)),
                         counterexample=[x for x in lines if not x.startswith("***")])
            elif (g := re.search(r"Gave up! Passed only (\d+) tests", text)):
                d = re.search(r"Discarded: (\d+)", text)
                r.update(result="gave up", tests=int(g.group(1)), discards=int(d.group(1)) if d else 0)
            elif (p := re.search(r"\+\+\+ Passed (\d+) tests \((\d+) discards\)", text)):
                r.update(result="passed", tests=int(p.group(1)), discards=int(p.group(2)))
            else:
                r.update(result="unknown", tests=0, discards=0)
            out[name] = r
            name = None
            continue
        if name:
            lines.append(line)
    return out


def main(argv: list[str]) -> int:
    res = Path(argv[0])
    printed = read(res / "printed.txt")
    rules = {s["name"]: s for s in json.loads((res / "statements.json").read_text())}
    summary: dict = {"printed": {}, "twins": {}}
    print(f"summary: the printed code, {len(printed)} tests")
    times = sorted(r["time"] for r in printed.values())
    if times:
        print(f"  time per test: median {times[len(times) // 2]:.3f} s, longest {times[-1]:.3f} s, all {sum(times):.1f} s")
    for kind in ("passed", "gave up", "failed"):
        names = [n for n, r in printed.items() if r["result"] == kind]
        print(f"  {kind}: {len(names)}")
    for n, r in printed.items():
        summary["printed"][n] = {k: r[k] for k in ("result", "tests", "discards", "time")}
        if r["result"] == "failed":
            print(f"  FAILED {n}: {rules.get(n, {}).get('rule', '')[:140]}")
            for x in r["counterexample"]:
                print(f"      {x[:300]}")
    false_on_printed = {n for n, r in printed.items() if r["result"] == "failed"}
    matched = 0
    total = len(plants.PLANTS)
    for twin, (fault, how, edits) in plants.PLANTS.items():
        path = res / f"{twin}.txt"
        kind = "tla" if twin in plants.TLA else "als"
        if not edits:
            summary["twins"][twin] = {"matched": False, "why": how, "kind": kind}
            print(f"  twin {twin} ({kind}): unmatched, {how}")
            continue
        if not path.exists():
            print(f"  twin {twin} ({kind}): not run")
            continue
        got = read(path)
        catches = [n for n, r in got.items() if r["result"] == "failed" and n not in false_on_printed]
        summary["twins"][twin] = {"matched": bool(catches), "caught_by": catches, "kind": kind,
                                  "tests": {n: got[n]["tests"] for n in catches}}
        matched += bool(catches)
        print(f"  twin {twin} ({kind}): {'MATCHED by ' + ', '.join(catches) if catches else 'unmatched'}")
    print(f"summary: twins matched {matched} of {total}")
    (res / "summary.json").write_text(json.dumps(summary, indent=1))
    # the twins as a table, for the report
    rows = ["| Twin | Model | Fault as planted | Caught by (tests to the counterexample) |", "|---|---|---|---|"]
    for twin, (fault, how, edits) in plants.PLANTS.items():
        t = summary["twins"].get(twin, {})
        caught = ", ".join(f"{n} ({t['tests'][n]})" for n in t.get("caught_by", [])) or "unmatched"
        rows.append(f"| {twin} | {t.get('kind', '')} | {how} | {caught} |")
    (res / "twins.md").write_text("\n".join(rows) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
