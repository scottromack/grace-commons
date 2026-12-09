#!/usr/bin/env python3
"""Due Date's planted faults, each planted in the code Hydra printed (unit `proof: generated checks for Due Date`).
Due Date has no buggy twin (library/atoms/models holds no due-date-buggy file, and the Ledger's formal line says no
model), so parity is 0 of 0 before anything runs; these plants stand in for twins, to show what the generated checks
catch, as Profile's and Ordering's did. Each is one fault a hand-drawn model of the page would be built to catch, named
for the rule it breaks, and the time printer plants the same fault in the generated time model where it can
(tools/grace/alloy_time.py, DUE_DATE_PLANTS; run-alloy-time.sh). Profile's plants.py (demos/todo/profile/proof/checks/
plants.py) for Due Date: each fault is planted in a copy of printed/grace/due_date_service.v, the one module the
statements are about, as the smallest edit that does what the fault says; one at a time, never in the proof folder.

Five faults are in the generated date validator (grace.due_date_service.inDateRange), which the statements and the
tests read as the code does, so no statement can tell them; date-table.sh tests the validator, planted or not, against
a reference table of every month's length (DATE_FAULTS).

A fault the printed code cannot carry is listed with no edits and why.

    python3 plants.py list
    python3 plants.py plant <fault> <due_date_service.v in> <due_date_service.v out>

An edit names the action's Definition it lands in, the text, and how often it occurs there; a plant whose text is
not found that often stops.
"""
from __future__ import annotations

import re
import sys

S = "grace.due_date_seam"
BLANK = "((fun r_ => (runtime_isBlank) (r_)) (rt))"
MALFORMED = "((fun r_ => (runtime_isMalformed) (r_)) (rt))"
NORM = "((fun r_ => (runtime_normalize) (r_)) (rt))"
CAP = ("(((hydra.core.lib.ordering.gt) ((hydra.core.lib.strings.length) (itemReference))) "
       "((fun r_ => (runtime_stringCap) (r_)) (rt)))")
IN_RANGE = ("((hydra.core.lib.logic.not) ((grace.due_date_service.inDateRange) "
            "(((fun r_ => (runtime_readDate) (r_)) (rt)) (dueDay))))")
KEY_EQ = ("((hydra.core.lib.equality.equal) ((fun r_ => (dueDate_itemReference) (r_)) (r))) (itemReference))")
SAME_DAY = "(((hydra.core.lib.equality.equal) ((fun r_ => (dueDate_dueDay) (r_)) (dueDate))) (dueDay))"
OK_NO_WRITE = f'((inr) (({S}.Build_SetOutcome) ("ok"%string) (nil)))'
CHANGED = f"({S}.Write_Record) (changedDueDate)"
NEW = f"({S}.Write_Record) (newDueDate)"
FOUND = f"(({S}.ReadAnswer_Found) (({S}.Build_ReadFound) ((fun r_ => (dueDate_dueDay) (r_)) (dueDate))))"
NONE_ANSWER = f"(({S}.ReadAnswer_None) (tt))"
YEAR = "((fun r_ => (calendarDate_year) (r_)) (date))"
MONTH = "((fun r_ => (calendarDate_month) (r_)) (date))"
DAY = "((fun r_ => (calendarDate_day) (r_)) (date))"


def mod(n: int) -> str:
    return (f"((hydra.core.lib.equality.equal) (((hydra.core.lib.math.mod_) {YEAR}) (({n})%Z))) "
            "((Some) ((0)%Z)))")


# the leap test's first arm, divisible by 4 and not by 100, as Hydra's coder prints it (the text runs on to close the
# application it stands in: the plants replace it with text that closes it the same way)
LEAP_AND = f"((hydra.core.lib.logic.and) ({mod(4)}) ((hydra.core.lib.logic.not) ({mod(100)})))"

# fault: (what it does, how it is planted or why it is not, [(action, old, new, times)])
PLANTS: dict[str, tuple[str, str, list]] = {
    "set-blank-reference-admitted": (
        "[Set] admits a blank item reference (Operation 1)",
        "Set's blank test on the item reference reads false",
        [("set", f"((hydra.core.lib.logic.or) ({BLANK} (itemReference))) {CAP}", f"((hydra.core.lib.logic.or) (false)) {CAP}", 1)]),
    "set-cap-unchecked": (
        "[Set] admits an item reference over the string cap (Operation 1)",
        "Set's string-cap test reads false",
        [("set", CAP, "(false)", 1)]),
    "set-malformed-reference-admitted": (
        "[Set] admits an item reference that is not a string (Operation 2)",
        "Set's malformed test on the item reference reads false",
        [("set", f"({MALFORMED} (itemReference))", "(false)", 1)]),
    "set-blank-day-admitted": (
        "[Set] admits a blank due day (Operation 3)",
        "Set's blank test on the due day reads false",
        [("set", f"({BLANK} (dueDay))", "(false)", 1)]),
    "set-range-unchecked": (
        "[Set] admits a due day that is no date of the date range (Operation 3, Invariant 3.1)",
        "Set's date-range test reads false",
        [("set", IN_RANGE, "(false)", 1)]),
    "set-malformed-day-admitted": (
        "[Set] admits a due day that is not a date (Operation 4)",
        "Set's malformed test on the due day reads false",
        [("set", f"({MALFORMED} (dueDay))", "(false)", 1)]),
    "set-date-refused-first": (
        "[Set] answers invalid-date before invalid-item-reference where both apply (Execution Contract Refusal 1, "
        "Operation 1, 2)",
        "Set's two item-reference tests answer invalid-date",
        [("set", f"((inl) (({S}.SetRejection_InvalidItemReference) (tt)))",
          f"((inl) (({S}.SetRejection_InvalidDate) (tt)))", 2)]),
    "set-normalizes-reference": (
        "[Set] records the item reference normalized, not as the call carries it (Identity 2, Operation 5)",
        "Set's new due date carries the normalized item reference",
        [("set", "(grace.due_date.Build_DueDate) (itemReference) (dueDay)",
          f"(grace.due_date.Build_DueDate) (({NORM} (itemReference))) (dueDay)", 1)]),
    "set-compares-normalized": (
        "[Set] finds a due date by the item reference normalized on both sides, not code point for code point "
        "(Identity 3, Operation 5 to 7)",
        "Set's lookup compares the two references normalized",
        [("set", KEY_EQ, f"((hydra.core.lib.equality.equal) ({NORM} ((fun r_ => (dueDate_itemReference) (r_)) (r)))) "
                         f"({NORM} (itemReference)))", 1)]),
    "set-rekeys": (
        "[Set] moving a due day gives the due date the item reference normalized (Invariant 2.1, Identity 2)",
        "Set's changed due date carries the normalized item reference of the call",
        [("set", "(grace.due_date.Build_DueDate) ((fun r_ => (dueDate_itemReference) (r_)) (dueDate)) (dueDay)",
          f"(grace.due_date.Build_DueDate) (({NORM} (itemReference))) (dueDay)", 1)]),
    "set-always-writes": (
        "[Set] writes the due date again where it already stands on the call's day (Operation 7)",
        "Set's same-day test reads false",
        [("set", SAME_DAY, "(false)", 1)]),
    "set-never-moves": (
        "[Set] leaves a due date on its day where the call carries another (Operation 6)",
        "Set's same-day test reads true",
        [("set", SAME_DAY, "(true)", 1)]),
    "set-moves-nothing-new": (
        "[Set] records no due date for an item that has none (Operation 5)",
        "Set's new due date is not written",
        [("set", f"((cons) ({NEW}) (nil))", "(nil)", 1)]),
    "clear-keeps": (
        "[Clear] leaves the due date in place (Operation 9)",
        "Clear's take out is not written",
        [("clear", f"((cons) (({S}.Write_TakeOut) (dueDate)) (nil))", "(nil)", 1)]),
    "clear-writes-when-absent": (
        "[Clear] writes where no due date carries the item reference (Operation 10)",
        "Clear's absent branch takes out a due date carrying the item reference and a blank day",
        [("clear", f'((inr) (({S}.Build_ClearOutcome) ("ok"%string) (nil)))',
          f'((inr) (({S}.Build_ClearOutcome) ("ok"%string) ((cons) (({S}.Write_TakeOut) '
          '((grace.due_date.Build_DueDate) (itemReference) (""%string))) (nil))))', 1)]),
    "read-answers-none": (
        "[Read] answers none where a due date carries the item reference (Operation 13)",
        "Read's found answer is none",
        [("read", FOUND, NONE_ANSWER, 1)]),
    "read-unguarded": (
        "[Read] looks up a blank, over-long or malformed item reference and answers what it finds (Operation 15, "
        "Execution Contract Query 5)",
        "Read's test before the lookup reads false",
        [("read", "(((hydra.core.lib.logic.or) (((hydra.core.lib.logic.or) (" + MALFORMED + " (itemReference))) ("
          + BLANK + " (itemReference)))) " + CAP + ")", "(false)", 1)]),
    "read-writes": (
        "[Read] writes the due date it finds again (Operation 16)",
        "Read's found branch writes the due date",
        [("read", f"{FOUND} (nil))", f"{FOUND} ((cons) (({S}.Write_Record) (dueDate)) (nil)))", 1)]),
    # the generated date validator (date-table.sh's): Term calendar, Term month length, Term calendar date, Term date range
    "leap-every-fourth-year": (
        "the date range holds February 29 of every year divisible by 4, 1900's and 2100's among them (Term calendar: "
        "the Gregorian leap year is not one divisible by 100 unless by 400; Term month length; Operation 3)",
        "inDateRange's leap test drops `not by 100`",
        [("inDateRange", LEAP_AND, f"{mod(4)})", 1)]),
    "leap-no-four-hundred": (
        "the date range holds no February 29 of a year divisible by 400, 2000's among them (Term calendar; Term month "
        "length; Operation 3)",
        "inDateRange's leap test drops `unless by 400`",
        [("inDateRange", f"((hydra.core.lib.logic.or) ({LEAP_AND} ({mod(400)}))", LEAP_AND, 1)]),
    "thirty-one-in-short-months": (
        "the date range holds a 31st of April, June, September and November (Term month length; Operation 3)",
        "inDateRange's length of a 30-day month is 31",
        [("inDateRange", "((30)%Z)) ((31)%Z)", "((31)%Z)) ((31)%Z)", 1)]),
    "month-thirteen": (
        "the date range holds a thirteenth month (Term calendar date: a month from 1 through 12; Operation 3)",
        "inDateRange's month bound is 13",
        [("inDateRange", f"(((hydra.core.lib.ordering.lte) {MONTH}) ((12)%Z))", f"(((hydra.core.lib.ordering.lte) {MONTH}) ((13)%Z))", 1)]),
    "range-last-day-out": (
        "the date range leaves out its last date, 9999-12-31 (Term date range: through 9999-12-31; Operation 3)",
        "inDateRange's last end compares the day as less than 31",
        [("inDateRange", f"(((hydra.core.lib.ordering.lte) {DAY}) ((31)%Z))", f"(((hydra.core.lib.ordering.lt) {DAY}) ((31)%Z))", 1)]),
}

# the faults of the generated date validator, which date-table.sh tests
DATE_FAULTS = ["leap-every-fourth-year", "leap-no-four-hundred", "thirty-one-in-short-months", "month-thirteen",
               "range-last-day-out"]


def definitions(text: str) -> dict[str, str]:
    return {m.group(1): m.group(0) for m in re.finditer(r"^Definition (\w+) :.*$", text, re.M)}


def plant(fault: str, text: str) -> str:
    _, _, edits = PLANTS[fault]
    for action, old, new, times in edits:
        body = definitions(text)[action]
        n = body.count(old)
        if n != times:
            raise SystemExit(f"plants: {fault}: the text to replace occurs {n} times in {action}, not {times}: {old[:80]}")
        text = text.replace(body, body.replace(old, new))
    return text


def main(argv: list[str]) -> int:
    if argv[:1] == ["list"]:
        for t, (fault, how, edits) in PLANTS.items():
            print(f"{t}\tfault\t{'planted' if edits else 'not planted'}\t{how}")
        return 0
    if argv[:1] == ["plant"] and len(argv) == 4:
        fault, src, dst = argv[1:]
        text = open(src).read()
        out = plant(fault, text)
        if out == text:
            raise SystemExit(f"plants: {fault}: nothing changed")
        open(dst, "w").write(out)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
