#!/usr/bin/env python3
"""Tests for the forms Idempotency Result Memo's three actions taught resolve.py, lower_actions.py and lower_store.py
(unit `tooling: the lowering reads Idempotency Result Memo's three actions`): each form is read on the Memo's own rules.

    python3 tools/grace/test_lower_memo.py

resolve.py: the memo id the host supplied, a record carrying values with `as <field>`, a set of several fields, the
predicate `[Keep Result] records or re-keeps a memo`, and an answer `kept carrying the memo's result`.
lower_actions.py: Keep Result (the lookup by the key field, the window against now, the end bound), Read Result (three
answers by one lookup), Read Memo (a found that carries nothing) stop nowhere, and what each lowers to is read off the
terms. lower_store.py: the read plan of each action is one read by the key field.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import resolve as R  # noqa: E402

PAGE = ROOT / "library" / "atoms" / "idempotency-result-memo.idd"


def main() -> int:
    problems: list[str] = []
    ran: list[str] = []

    def check(name: str, ok: bool, got=None) -> None:
        ran.append(name)
        print(("ok   " if ok else "FAIL ") + name)
        if not ok:
            problems.append(f"{name}: {got}")

    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(PAGE)],
                       capture_output=True, text=True, check=True)
    res = {r["label"]: r for r in R.run(PAGE, json.loads(p.stdout))}
    shapes = lambda lab: [(s["shape"], s["text"], s.get("detail") or {}) for s in res[lab]["shapes"]]  # noqa: E731
    bad = [k for k, r in res.items() if r["verdict"] != "resolved" and k.startswith("Operation")]
    check("every Operation of the page resolves", not bad, bad)
    # Operation 3: the memo id the host supplied for the call, a new memo carrying each value, `as <field>` naming a field
    s3 = shapes("Operation 3")
    check("record EXACTLY ONE memo carrying values: the host's memo id is the allocated value of the key",
          ("constant", "memo id the host supplied for the call", {"constant": "allocated", "field": "memo id"}) in s3
          and any(x[0] == "lookup" and x[2].get("new") for x in s3), s3)
    check("`now as the kept instant` names the field before its value",
          [x[2].get("field") for x in s3 if x[0] == "field"] == ["kept instant", "memo end"], s3)
    # Operation 4: set the memo's <f> to <v>, the memo's <f> to <v>, ... AND the memo's <f> to <v>
    s4 = shapes("Operation 4")
    check("set the memo's fields to values: four fields, each with its value",
          [x[2].get("field") for x in s4 if x[0] == "field" and x[2].get("which") == "addressed"][1:]
          == ["request digest", "result", "kept instant", "memo end"], s4)
    # Operation 6: the predicate `writes` of the action
    r6 = res["Operation 6"]
    check("`[Keep Result] records or re-keeps a memo` is the predicate writes of Keep Result",
          ((r6["cond"].get("pred") or {}).get("detail") or {}) == {"predicate": "writes", "action": "Keep Result"}, r6["cond"])
    # Operation 10: the member and the one value it carries
    s10 = shapes("Operation 10")
    check("`answer kept carrying the memo's result` is the member kept carrying the memo's result field",
          s10[-1][0] == "member" and s10[-1][2].get("member") == "kept"
          and [(c["shape"], c["detail"].get("field")) for c in s10[-1][2].get("carries", [])] == [("field", "result")], s10[-1])
    # lower_actions.py and lower_store.py on the page
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "o"
        p = subprocess.run([sys.executable, str(HERE / "lower_actions.py"), str(PAGE), str(out)], capture_output=True, text=True)
        lowered = dict(re.findall(r"^lowered (.+?): (\d+) parts$", p.stdout, re.M))
        check("Keep Result, Read Result and Read Memo are lowered, none stopped",
              p.returncode == 0 and sorted(lowered) == ["Keep Result", "Read Memo", "Read Result"] and "stopped" not in p.stdout,
              p.stdout + p.stderr[-300:])
        svc = json.loads((out / "grace" / "idempotency_result_memo_service.json").read_text(encoding="utf-8"))
        text = {d["term"]["name"].split(".")[-1]: json.dumps(d) for d in svc["definitions"] if "term" in d}
        keep, rdr, rdm = text.get("keepResult", ""), text.get("readResult", ""), text.get("readMemo", "")
        check("Keep Result finds the memo by the key field, the one no two memos share",
              '"fieldName": "idempotencyKey"' in keep and keep.count("lists.find") == 1, None)
        check("Keep Result's end bound is now and the memo window, added as seconds",
              '"fieldName": "instantPlusSeconds"' in keep and '"fieldName": "memoWindow"' in keep, None)
        check("Keep Result refuses already-settled where now precedes the memo end, after the guards on the inputs",
              keep.find("invalidRequest") < keep.find("alreadySettled") and '"fieldName": "instantKey"' in keep
              and "ordering.lt" in keep, None)
        check("a key, a digest or a result malformed is also one over the string cap, the length asked only of a string "
              "(Term string cap bounds every string input; Shared vocabulary Term malformed)",
              keep.count("strings.length") == 3 and keep.count('"fieldName": "stringCap"') == 3
              and rdr.count("strings.length") == 2 and rdm.count("strings.length") == 0 and keep.count("logic.ifElse") >= 3, None)
        check("Keep Result answers the key the host allocated for a new memo and the memo's own for a re-kept one",
              '"fieldName": "allocatedMemoId"' in keep and keep.count('"fieldName": "memoId"') >= 2, None)
        check("Read Result answers kept carrying the result, mismatch and none by one lookup, writing nothing",
              all(m in rdr for m in ('"fieldName": "result"', '"name": "mismatch"', '"name": "none"', '"name": "kept"'))
              and rdr.count("lists.find") == 1 and '"name": "record"' not in rdr and '"name": "takeOut"' not in rdr, None)
        check("Read Memo answers found, carrying nothing, or none, by the memo id",
              '"name": "found"' in rdm and '"name": "none"' in rdm and '"fieldName": "memoId"' in rdm, None)
        seam = json.loads((out / "grace" / "idempotency_result_memo_seam.json").read_text(encoding="utf-8"))
        st = {d["type"]["name"].split(".")[-1]: json.dumps(d) for d in seam["definitions"] if "type" in d}
        check("Read Memo's found is a member carrying nothing (unit), Read Result's kept carries the result",
              '"unit"' in st.get("ReadMemoAnswer", "") and "ReadResultKept" in st.get("ReadResultAnswer", "")
              and "result" in st.get("ReadResultKept", ""), sorted(st))
        q = subprocess.run([sys.executable, str(HERE / "lower_store.py"), str(PAGE), str(Path(td) / "store.ts")],
                           capture_output=True, text=True)
        plans = dict(re.findall(r"^(\w+): (.+)$", q.stdout, re.M))
        check("each action reads one record: the memos by the key field, or by the memo id",
              plans == {"keepResult": "r1 set idempotencyKey=key", "readResult": "r1 set idempotencyKey=key",
                        "readMemo": "r1 key memoId=memoId"}, plans or q.stderr[-300:])
    n = len(ran)
    print(f"test_lower_memo: {n - len(problems)} of {n} pass")
    for x in problems:
        print("  " + x)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
