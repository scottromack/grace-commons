#!/usr/bin/env python3
"""Assignment's buggy twins, each planted in the code Hydra printed (unit `proof: generated checks for Assignment`).
library/atoms/models holds 12 twins of the old models: assignment-buggy-*.als (11, Alloy) and assignment-buggy.tla (1,
TLA+, with its TLC .cfg), each one planted fault the models were shown to catch, named in its header (INJECTED DEFECT
and BREAKS in an .als, the header of the .tla). Notification's plants.py (demos/todo/notification/proof/checks/
plants.py) for Assignment: each fault is planted in a copy of printed/grace/assignment_service.v, the one module the
statements are about, as the smallest edit that does what the twin does; one twin at a time, never in the proof
folder.

A twin whose fault the printed code cannot carry is listed with no edits and why: a status that stands in two members
(the printed status is one constructor of AssignmentState), or a reassign split into two steps (the printed [Reassign]
is one call whose writes commit together, Execution Contract Database 1). A stamp taken from an instant the caller
supplies rather than the injected now is planted as the earliest instant of the harness's pool, "0", since no printed
call takes an instant; an id the transition mints for itself, as the task reference with the injected now. Each twin
not planted here is planted in the generated time model instead, where it can be (tools/grace/alloy_time.py --plant;
run-alloy-time.sh).

    python3 plants.py list
    python3 plants.py plant <twin> <assignment_service.v in> <assignment_service.v out>

An edit names the action's Definition it lands in, the text, and how often it occurs there; a plant whose text is
not found that often stops.
"""
from __future__ import annotations

import re
import sys

NOW = "((fun r_ => (read_now) (r_)) (reads))"
EARLY = '("0"%string)'
ALLOC = "((fun r_ => (read_allocatedAssignmentId) (r_)) (reads))"
OF = "((fun r_ => (assignment_{}) (r_)) ({}))"
STATE = "((grace.assignment.AssignmentState_{}) (tt))"
OLD = "assignment"
# the record [Reassign] writes for the new holder, as printed: the old's task reference, the new assignee reference, now
NEW_HEAD = f"{OF.format('taskRef', OLD)} (newAssigneeRef) {NOW} (None) (None) {STATE.format('Active')} {ALLOC}"
# the old record [Reassign] stands transferred, from its recall instant on
OLD_TAIL = f"{OF.format('recalledAt', OLD)} ((Some) {NOW}) {STATE.format('Transferred')}"
# the record [Recall] stands recalled, from its assignment instant on
RECALLED = (f"{OF.format('assignedAt', OLD)} ((Some) {NOW}) {OF.format('transferredAt', OLD)} "
            f"{STATE.format('Recalled')}")

# twin: (its fault, how it is planted or why it is not, [(action, old, new, times)])
PLANTS: dict[str, tuple[str, str, list]] = {
    "assignee-copied": (
        "[Reassign] writes the new assignment with the assignee reference of the one it hands on instead of the new "
        "assignee reference (Operation 38; breaks Invariant 9.1)",
        "Reassign's new assignment carries the old assignment's assignee reference",
        [("reassign", NEW_HEAD, NEW_HEAD.replace("(newAssigneeRef)", f"{OF.format('assigneeRef', OLD)}"), 1)]),
    "id-minted": (
        "[Assign] writes an assignment id the transition picks for itself instead of the one the host allocated "
        "(Identity 2, Execution Contract Logic confinement 3; breaks Invariant 5.1, 6.1)",
        "Assign's new assignment carries the task reference with the injected now as its id, the allocated id unread",
        [("assign", f"{STATE.format('Active')} {ALLOC}",
          f"{STATE.format('Active')} ((String.append (taskRef) {NOW}))", 1)]),
    "id-reused": (
        "[Reassign] records the new assignment under the assignment id of the one it hands on instead of the id the "
        "host allocated for the call (Identity 2; breaks Invariant 6.1)",
        "Reassign's new assignment carries the old assignment's id",
        [("reassign", NEW_HEAD, NEW_HEAD.replace(f"{ALLOC}", f"{OF.format('assignmentId', OLD)}"), 1)]),
    "instant-copied": (
        "[Reassign] copies the assignment instant of the one it hands on onto the new assignment instead of stamping "
        "the injected now (Operation 30b; breaks Invariant 9.2)",
        "Reassign's new assignment carries the old assignment's assignment instant",
        [("reassign", NEW_HEAD, NEW_HEAD.replace(f"(newAssigneeRef) {NOW}",
                                                 f"(newAssigneeRef) {OF.format('assignedAt', OLD)}"), 1)]),
    "old-left-active": (
        "[Reassign] records the new assignment and leaves the one it hands on in the status it found (Operation 18; "
        "breaks Invariant 7.2)",
        "Reassign's old assignment keeps its status (its transfer instant still stamped)",
        [("reassign", OLD_TAIL, OLD_TAIL.replace(f"{STATE.format('Transferred')}", f"{OF.format('status', OLD)}"), 1)]),
    "recall-backdated": (
        "[Recall] stamps the recall instant from an instant the caller supplies instead of the injected now (State 6; "
        "breaks Invariant 8.1)",
        "Recall stamps the recall instant \"0\", the earliest instant of the pool, for the caller's",
        [("recall", RECALLED, RECALLED.replace(f"((Some) {NOW})", f"((Some) {EARLY})"), 1)]),
    "recall-misfiled": (
        "[Recall] stamps now into the transfer instant instead of the recall instant (State 6; breaks State 3)",
        "Recall keeps the recall instant it found and stamps now into the transfer instant",
        [("recall", RECALLED, f"{OF.format('assignedAt', OLD)} {OF.format('recalledAt', OLD)} ((Some) {NOW}) "
                              f"{STATE.format('Recalled')}", 1)]),
    "state-added": (
        "[Recall] adds recalled beside the status it found instead of replacing it (Operation 11; breaks State 1)",
        "not plantable: the printed status is one constructor of AssignmentState, so no record the printed code can "
        "write stands in two; the time model carries the status as a set and plants it there",
        []),
    "task-not-carried": (
        "[Reassign] records the new assignment without the task reference of the one it hands on (Operation 19; breaks "
        "State 2)",
        "Reassign's new assignment carries the empty task reference",
        [("reassign", NEW_HEAD, NEW_HEAD.replace(f"{OF.format('taskRef', OLD)} (newAssigneeRef)",
                                                 '(""%string) (newAssigneeRef)'), 1)]),
    "transfer-backdated": (
        "[Reassign] stamps the transfer instant from an instant the caller supplies instead of the injected now (State "
        "7; breaks Invariant 8.2)",
        "Reassign stamps the transfer instant \"0\", the earliest instant of the pool, for the caller's",
        [("reassign", OLD_TAIL, OLD_TAIL.replace(f"((Some) {NOW})", f"((Some) {EARLY})"), 1)]),
    "transfer-unstamped": (
        "[Reassign] stands the old assignment transferred and stamps no transfer instant (State 7; breaks State 4)",
        "Reassign's old assignment carries no transfer instant",
        [("reassign", OLD_TAIL, OLD_TAIL.replace(f"((Some) {NOW})", "(None)"), 1)]),
    "buggy": (
        "[Reassign] split into two steps, the new active assignment created before the old one is retired, which opens "
        "a window with two active assignments for one task (assignment-buggy.tla; breaks Invariant 1.1)",
        "not plantable: the printed [Reassign] is one call whose writes commit together (Execution Contract Database "
        "1); a window between two steps is no case of one call; the time model plants it as two steps",
        []),
}

TLA = {"buggy"}
ALS = set(PLANTS) - TLA


def definitions(text: str) -> dict[str, str]:
    return {m.group(1): m.group(0) for m in re.finditer(r"^Definition (\w+) :.*$", text, re.M)}


def plant(twin: str, text: str) -> str:
    _, _, edits = PLANTS[twin]
    for action, old, new, times in edits:
        body = definitions(text)[action]
        n = body.count(old)
        if n != times:
            raise SystemExit(f"plants: {twin}: the text to replace occurs {n} times in {action}, not {times}: {old[:80]}")
        text = text.replace(body, body.replace(old, new))
    return text


def main(argv: list[str]) -> int:
    if argv[:1] == ["list"]:
        for t, (fault, how, edits) in PLANTS.items():
            kind = "tla" if t in TLA else "als"
            print(f"{t}\t{kind}\t{'planted' if edits else 'not planted'}\t{how}")
        return 0
    if argv[:1] == ["plant"] and len(argv) == 4:
        twin, src, dst = argv[1:]
        text = open(src).read()
        out = plant(twin, text)
        if out == text:
            raise SystemExit(f"plants: {twin}: nothing changed")
        open(dst, "w").write(out)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
