#!/usr/bin/env python3
"""Group the resolved rules: one action, one function, in the order the Execution Contract gives
(assets/design/lowering-task.md, *One action, one function*; unit `build: Task lowers by form`, step 3).

    python3 tools/grace/group.py library/atoms/task.idd [--json]

Each code-bearing rule that resolve.py resolved goes to every action its subject names, in one role:
  read     the addressed record, read inside the transaction (Execution Contract Database 1, 2; Read 1)
  guard    IF ... THEN the action MUST answer a refusal of its refuses line; guards stand in the
           order of that line (Execution Contract Refusal 1)
  effect   a step: record, stand, stamp, give, replace, take out, append (GRACE-lang Term effect verbs)
  answer   the action MUST answer something that is no refusal
  frame    MUST NOT write, MUST NOT stamp, or leave: checked on the way out
  bind     a default the call takes where it omits an optional input (`MUST take the X as the Y`)
A rule that resolved nothing is listed under its action as `stopped`, never placed.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import resolve as R  # noqa: E402


def role(shapes: list[dict], act: R.Action) -> tuple[str, int]:
    if any(s["shape"] == "binding" for s in shapes):
        return "bind", 0
    eff = next(s for s in shapes if s["shape"] == "effect")
    verb, modal = eff["detail"]["verb"], eff["detail"]["modal"]
    after = shapes[shapes.index(eff) + 1:]
    if modal == "MustNot" or verb == "leave":
        return "frame", 0
    if verb == "answer":
        m = after[0] if after else None
        if m and m["shape"] == "member" and m["detail"]["member"] in act.refuses:
            return "guard", act.refuses.index(m["detail"]["member"])
        return "answer", 0
    return "effect", 0


def group(page: Path, pretest: dict) -> dict:
    lx = R.build_lexicon(page)
    res = R.run(page, pretest)
    trees = {r["label"]: R.parse_tree(r["tree"]) for r in pretest["rows"] if r.get("tree")}
    out: dict[str, dict] = {a: {"signature": f"{v.sig}({', '.join(v.inputs)})", "refuses": v.refuses,
                                "read": [], "bind": [], "guard": [], "effect": [], "answer": [], "frame": [], "stopped": []}
                            for a, v in lx.actions.items()}
    for r in res:
        if r["kind"] != "code":
            continue
        t = trees[r["label"]]
        subj = t[2] if t[0] == "RIf" else t[1]
        acts = R.subject_actions(R.words_of(subj[1]), lx)
        for a in acts:
            g = out[a.name]
            if r["verdict"] != "resolved":
                g["stopped"].append({"label": r["label"], "phrase": r["phrase"], "why": r["why"]})
                continue
            k, order = role(r["shapes"], a)
            g[k].append({"label": r["label"], "order": order})
    for g in out.values():
        g["guard"].sort(key=lambda x: x["order"])
        # every action that names a record by its key reads it first (the pipeline's Step 1)
        g["read"] = ["the addressed record, by the key the call carries"] if any(
            i.endswith(" id") for i in g["signature"].split("(")[1].rstrip(")").split(", ")) else []
    return out


def main(argv: list[str]) -> int:
    page = Path(argv[1])
    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)],
                       capture_output=True, text=True, check=True)
    g = group(page, json.loads(p.stdout))
    if "--json" in argv:
        print(json.dumps(g, indent=1))
        return 0
    for a, x in g.items():
        print(f"{a}: {x['signature']}")
        for k in ("bind", "guard", "effect", "answer", "frame"):
            if x[k]:
                print(f"  {k:7} " + ", ".join(i["label"] for i in x[k]))
        for s in x["stopped"]:
            print(f"  stopped {s['label']}: {s['phrase']!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
