#!/usr/bin/env python3
"""typed_count.py counts the typed grammar's trees, by the tool: List, whose rules have one tree, and a page the tool
stops on (unit `spec-first: the typed grammar counted over every atom`). Run as a script."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import typed_count as T  # noqa: E402

fails = 0


def check(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        print("     " + str(detail))
        fails += 1


check("a sentence's shape keeps its capitals and the verb after MUST",
      T.shape("IF the n EXISTS THEN [Add] MUST NOT write a record.") == "IF … EXISTS THEN [A] MUST NOT write …", T.shape("IF the n EXISTS THEN [Add] MUST NOT write a record."))
check("a rule of one sentence with a failed part has none; one with two trees has two",
      T.verdict_of({"parts": [{"verdict": "failed"}]}) == "none"
      and T.verdict_of({"parts": [{"verdict": "one tree", "prints back": True}, {"verdict": "ambiguous"}]}) == "two"
      and T.verdict_of({"parts": [{"verdict": "one tree", "prints back": True}]}) == "one", "")
r = T.count(T.ROOT / "library" / "atoms" / "list.idd")
check("List: every declaration line has its tree, and none of its rules is the declaration's",
      r["l_none"] == 0 and r["decl"] == 0 and r["one"] + r["none"] + r["two"] + r["unprinted"] == r["rules"], r)
print(f"test_typed_count: {'all pass' if not fails else str(fails) + ' red'}")
sys.exit(1 if fails else 0)
