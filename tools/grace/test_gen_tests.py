#!/usr/bin/env python3
"""Tests for tools/grace/gen_tests.py and gen_cases.py, read on Task's own rules: two tests for each guard, every
guard in a form the generator reads, the boundary witness for a bound, the stop for a condition in no form; one
test for each world of each case-table row, the database's rows listed as the runtime's, and the stops for a Case
clause in no form and for a row the guards answer otherwise; one property test for each Check, and the stop for
a Check in no form. Then List's (build: List lowers by form): an OR guard's two firing worlds and its boundary,
an answer member that is no refusal, a union member with its fields, a value that is no string, the key minted
twice, and the read the service takes named from the record.

    python3 tools/grace/test_gen_tests.py
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import gen_tests as GT  # noqa: E402
import gen_cases as GC  # noqa: E402
import gen_checks as GK  # noqa: E402
import group as G  # noqa: E402
import resolve as R  # noqa: E402

PAGE = ROOT / "library" / "atoms" / "task.idd"
LIST = ROOT / "library" / "atoms" / "list.idd"


def pretest(page: Path = PAGE) -> dict:
    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)],
                       capture_output=True, text=True, check=True)
    return json.loads(p.stdout)


def list_checks() -> list[str]:
    """List's forms: six checks, each one a form Task's page does not use."""
    src, stops = GT.gen(LIST, pretest(LIST))
    fails = []
    n = src.count("\ntest(\"Operation ")
    c, k = src.count("\ntest(\"case row "), src.count("\ntest(\"Check ")
    if stops or (n, c, k) != (15, 12, 6):
        fails.append(f"List: stops {stops}, {n} guard, {c} case-row, {k} property tests, not 15, 12, 6")
    for want, why in (
            ('"Operation 2 fires (2 of 2): [Make List] answers invalidName"', "an OR guard's second firing world"),
            (f'makeList(rt, inj, "{"x" * 1024}", "a author")', "an OR guard's boundary, both disjuncts false"),
            ('assert.equal(r.value.answer, "ok");', "[Ok], an answer member that is no refusal"),
            ('assert.deepEqual(r.value.answer, { tag: "found", value: { name: me.name, author: me.author } });',
             "[Found], its name and author"),
            ('assert.deepEqual(r.value.answer, { tag: "none" });', "[None], a union member"),
            ("readList(rt, inj, (7 as any))", "a list id that is no string"),
            ("h.creates", "Check 1.2, the key minted twice"),
            ('allocatedListId: "l4", lists: [', "the read named from the record"),
            ('"Execution Contract Input 3 fires (3 of 3): [Rename List] answers invalidRequest"',
             "the seam's guard (Input 1 to 3): a malformed list id, a malformed name, a list id over the cap")):
        if want not in src:
            fails.append(f"List: missing {why}: {want}")
    if src.count('\ntest("Execution Contract Input 3 ') != 10:
        fails.append("List: the seam's guard has not 10 tests (Make 2+1, Rename 3+1, Delete 2+1)")
    if any(g.get("seam") for a in G.group(PAGE, pretest()).values() for g in a["guard"]):
        fails.append("Task took a seam guard, though no refuses line of it names invalid-request")
    return fails


def main() -> int:
    pt = pretest()
    src, stops = GT.gen(PAGE, pt)
    fails = []
    n = src.count("\ntest(\"Operation ") + src.count("\ntest(\"Description ") + src.count("\ntest(\"Identity ")
    c = src.count("\ntest(\"case row ")
    if stops:
        fails.append(f"stops: {stops}")
    if n != 42:
        fails.append(f"{n} guard tests, not 42 (two for each of Task's 21 guards)")
    if c != 44:
        fails.append(f"{c} case-row tests, not 44 (24 rows of the service, one test per world)")
    if src.count("// not the service's: ") != 2:
        fails.append("the two database rows (lines 158, 159) are not listed as the runtime's")
    for want in ('"case row 224.3: [Add] description blank, over the cap or malformed answers [Invalid Description]"',
                 '"case row 292.4: [Edit] task is done, whatever the new description answers [Not Editable]"',
                 'read(rt, inj, "l1", undefined)'):
        if want not in src:
            fails.append(f"missing {want}")
    lx = R.build_lexicon(PAGE)
    text = R.above_status(PAGE.read_text(encoding="utf-8"))
    res = {r["label"]: r for r in R.run(PAGE, pt)}
    grp = G.group(PAGE, pt)
    act = lx.actions["Edit"]
    guards = sorted(((g, res[g["label"]]) for g in grp["Edit"]["guard"]), key=lambda x: x[0]["order"])
    try:
        GC.read_case(GC.Case(lx, text, act, guards), "task is pending, new description rhymes")
        fails.append("a Case clause in no form did not stop")
    except GT.Stop:
        pass
    bad = text.replace("| [Edit] | task is done, whatever the new description | [Not Editable] |",
                       "| [Edit] | task is done, whatever the new description | [Duplicate Active] |")
    _, bstops, _, _ = GC.gen_cases(PAGE, lx, bad, res, grp)
    if not any("the row answers left:duplicateActive, the guards left:notEditable" in s for s in bstops):
        fails.append(f"a row the guards answer otherwise did not stop: {bstops}")
    k = src.count("\ntest(\"Check ")
    if k != 16:
        fails.append(f"{k} property tests, not 16 (one for each of Task's Checks)")
    if "seeded sequences" not in src or "mulberry32" not in src:
        fails.append("the property harness is missing")
    try:
        GK.predicate(lx, "An auditor MUST find EVERY task humming a tune (State 1).", "Edit")
        fails.append("a Check in no form did not stop")
    except GT.Stop:
        pass
    for want in ('"Operation 8 fires: [Edit] answers notEditable"',
                 '"Operation 9 fires: [Edit] answers duplicateActive"',
                 '"Operation 16 does not fire: [Complete] answers right"'):
        if want not in src:
            fails.append(f"missing {want}")
    if f'"{"x" * 1024}"' not in src or f'"{"x" * 1025}"' not in src:
        fails.append("the cap's witnesses are not 1024 (at the bound) and 1025 (over it)")
    try:
        GT.form({"pred": {"detail": {"predicate": "omits", "of": {"shape": "input"}}}})
        fails.append("a condition in no form did not stop")
    except GT.Stop:
        pass
    fails += list_checks()
    for f in fails:
        print("FAIL", f)
    print(f"test_gen_tests: {25 - len(fails)} of 25")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
