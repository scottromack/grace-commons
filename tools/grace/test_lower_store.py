#!/usr/bin/env python3
"""Tests for tools/grace/lower_store.py, on Task: the table is one column per field of the record and no other, the
key field the table's key; and the read plan of each action is the one its lowered terms make, read off them. On
Event Log's Append, an owner's rows one per stream are a table of their own, read by the key the seam supplies.

    python3 tools/grace/test_lower_store.py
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
import built_page  # noqa: E402
PAGE = built_page.page("task")  # Task as its demo was built from it, the pin task.sdd names

# What each of Task's actions reads, as its guards and answers name it (task.idd, Operations).
WANT = {
    "add": "r1 set listId=listId, state=pending",               # the active set of the list id the call carries
    "edit": "r1 key taskId=taskId; r2 set listId=r1.listId, state=pending",  # the task, then its list's active set
    "complete": "r1 key taskId=taskId",
    "delete": "r1 key taskId=taskId",
    "deleteListTasks": "r1 set listId=listId",                   # EVERY task carrying the list id, every state
    "read": "r1 set listId=listId, state=pending; r2 set listId=listId, state=done",
    "readTask": "r1 key taskId=taskId",
}


def main() -> int:
    fails = []
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "task_store.ts"
        p = subprocess.run([sys.executable, str(HERE / "lower_store.py"), str(PAGE), str(out)], capture_output=True, text=True)
        if p.returncode != 0:
            print(p.stdout, p.stderr)
            print("test_lower_store: 0 of 4")
            return 1
        got = dict(re.findall(r"^(\w+): (.+)$", p.stdout, re.M))
        for a, w in WANT.items():
            if got.get(a) != w:
                fails.append(f"{a}: read plan {got.get(a)!r}, not {w!r}")
        src = out.read_text()
        table = json.loads(re.search(r"^export const table: .*? = (\{.*\});$", src, re.M)[1])
        fields = [c["field"] for c in table["columns"]]
        want_fields = ["description", "note", "addedAt", "lastEditedAt", "completedAt", "completedBy", "removedAt", "taskId", "listId", "state"]
        if sorted(fields) != sorted(want_fields) or table["key"] != "taskId" or \
                next(c for c in table["columns"] if c["field"] == "taskId")["column"] != "_id":
            fails.append(f"table: {table}")
        kinds = {c["field"]: c["kind"] for c in table["columns"]}
        if kinds != {"description": "text", "note": "optional", "addedAt": "text", "lastEditedAt": "optional", "completedAt": "optional",
                     "completedBy": "optional", "removedAt": "optional", "taskId": "text", "listId": "text", "state": "member"}:
            fails.append(f"column kinds: {kinds}")
    # Event Log's Append (build: Event Log): the stream's row read by its key from the seam, in a table of its own
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "event_log_store.ts"
        p = subprocess.run([sys.executable, str(HERE / "lower_store.py"), str(ROOT / "library/atoms/event-log.idd"),
                            str(out), "Append"], capture_output=True, text=True)
        got = dict(re.findall(r"^(\w+): (.+)$", p.stdout, re.M))
        if p.returncode != 0 or got.get("append") != "r1 key stream=suppliedStream":
            fails.append(f"event log append: {p.stdout.strip()!r} {p.stderr.strip()!r}")
        else:
            src = out.read_text()
            plan = json.loads(re.search(r"^  append: (\{.*\}),$", src, re.M)[1])
            tables = json.loads(re.search(r"^export const tables: .*? = (\{.*\});$", src, re.M)[1])
            row = tables.get("eventLogStream", {})
            if plan["reads"][0].get("table") != "eventLogStream" or row.get("key") != "stream" or \
                    {c["field"]: c["kind"] for c in row.get("columns", [])} != {"stream": "bytes", "nextSequenceNumber": "int"}:
                fails.append(f"event log tables: {plan} {tables}")
    for f in fails:
        print("FAIL", f)
    print(f"test_lower_store: {4 - min(4, len(fails))} of 4")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
