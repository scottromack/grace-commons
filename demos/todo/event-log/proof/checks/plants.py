#!/usr/bin/env python3
"""Event Log's buggy twins, each planted in the code Hydra printed (unit `proof: generated checks for Event Log`).
library/atoms/models holds 14 twins of the old models: event-log-buggy-*.als (11, Alloy) and event-log-buggy*.tla
(3, TLA+, each with its TLC .cfg), each one planted fault the models were shown to catch, named in its header
(INJECTED DEFECT and BREAKS for the Alloy ones, the opening comment for the TLA+ ones). Task's plants.py
(demos/todo/task/proof/quickchick/plants.py) for Event Log: each fault is planted in a copy of
printed/grace/event_log_service.v, the one module the statements are about, as the smallest edit that does what the
header says; one twin at a time, never in the proof folder.

A twin whose fault the printed code cannot carry is listed with no edits and why: its fault lies in what the code
takes as given (the host's query match, the store across a restart, the allocator) or in a record the lowering does
not print (the log name), or it adds a surface the page has no action for. Each of those is planted in the generated
time model instead, where it can be (tools/grace/alloy_time.py --plant; run-alloy-time.sh).

    python3 plants.py list
    python3 plants.py plant <twin> <event_log_service.v in> <event_log_service.v out>

An edit names the action's Definition it lands in, the text, and how often it occurs there; a plant whose text is
not found that often stops.
"""
from __future__ import annotations

import re
import sys

NEXT_OR_ONE = "((match_) (streamRow)) ((1)%Z))"
NOW = "((fun r_ => (read_now) (r_)) (reads))"
ALLOC = "((fun r_ => (read_allocatedEventId) (r_)) (reads))"
CAP_TEST = ("(((hydra.core.lib.ordering.gt) (((fun r_ => (runtime_byteLength) (r_)) (rt)) (data))) "
            "((fun r_ => (runtime_maxPayloadSize) (r_)) (rt)))")
ADD = "(hydra.core.lib.math.add)"
ROW_WRITE = re.compile(r"\(\(cons\) \(\(grace\.event_log_seam\.Write_EventLogStream\) .*?\(\(1\)%Z\)\)\)\) \(nil\)\)")

# twin: (what the header says, how it is planted or why it is not, [(action, old, new, times)])
PLANTS: dict[str, tuple[str, str, list | str]] = {
    "begins-at-zero": (
        "a fresh log instance begins next sequence number at zero, not one (State 5)",
        "Append reads a stream the read holds no row for as beginning at zero",
        [("append", NEXT_OR_ONE, "((match_) (streamRow)) ((0)%Z))", 2)]),
    "cap-unguarded": (
        "[Append] lands data over the max payload size (Operation 5's guard dropped)",
        "Append's max payload size test reads false",
        [("append", CAP_TEST, "(false)", 1)]),
    "filters-any-of": (
        "[Read] matches an event that matches any one of the query's ranges, not every one (Execution Contract Query 4)",
        "not planted: the printed code carries no query ranges (the seam lowers Query to a string, which the code never reads) and takes the match "
        "from the runtime (runtime_queryMatches), the host's; how ranges combine is Execution Contract Query 4's, "
        "which no statement reads",
        []),
    "id-minted": (
        "the transition picks the event id instead of carrying the one the host allocated (Identity 2, Identity 3)",
        "Append's new event takes the clock reading as its event id, an id the transition picks, not the seam's",
        [("append", ALLOC, f"{NOW}", 1)]),
    "instant-unstamped": (
        "[Append] stamps no recording instant (Operation 2 dropped)",
        "Append's new event carries a blank recording instant",
        [("append", f"(grace.event_log.Build_Event) ((fun r_ => (read_suppliedStream) (r_)) (reads)) "
                    f"((((match_) (streamRow)) ((1)%Z)) (fun (row : grace.event_log.EventLogStream) => "
                    f"(fun r_ => (eventLogStream_nextSequenceNumber) (r_)) (row))) {NOW}",
          "(grace.event_log.Build_Event) ((fun r_ => (read_suppliedStream) (r_)) (reads)) "
          "((((match_) (streamRow)) ((1)%Z)) (fun (row : grace.event_log.EventLogStream) => "
          "(fun r_ => (eventLogStream_nextSequenceNumber) (r_)) (row))) (\"\"%string)", 1)]),
    "name-dropped": (
        "[Append] leaves a version without the log name it found (State 3)",
        "not planted: the printed code carries no log name (the lowering gives the log only its streams' next "
        "sequence numbers, EventLogStream; State 3 is a contract the one-call printer does not lower)",
        []),
    "next-dropped": (
        "[Append] leaves a version without a next sequence number (State 4, State 6)",
        "Append writes no row for the supplied stream",
        "ROW_WRITE"),
    "next-falls": (
        "[Append] lowers next sequence number by one instead of raising it (State 6)",
        "Append's row for the supplied stream carries the next sequence number less one",
        [("append", ADD, "(hydra.core.lib.math.sub)", 1)]),
    "next-not-raised": (
        "[Append] leaves next sequence number where it found it (State 6 dropped)",
        "Append's row for the supplied stream carries the next sequence number it found",
        [("append", ADD, "(fun (x _ : Z) => x)", 1)]),
    "open-range-as-point": (
        "[Read] takes a range carrying no upper end to hold its lower end alone, as Execution Contract Query 1 alone "
        "would read it, not as Term query says",
        "not planted: what a range holds is the runtime's match (runtime_queryMatches), the host's; the printed "
        "code carries no range, and no statement reads Term query's open range",
        []),
    "read-by-instant": (
        "[Read] orders its answer by recording instant instead of by sequence number (Invariant 7.2)",
        "Read sorts its answer by recording instant",
        [("read", "(fun r_ => (event_sequenceNumber) (r_)) (o)))", "(fun r_ => (event_recordedAt) (r_)) (o)))", 1)]),
    "buggy": (
        "a restart loses the committed next sequence number and starts it again at 1 while the log survives "
        "(Execution Contract Database 3; breaks Invariant 4)",
        "not planted: a restart is no call; the printed code takes the next sequence number from the read, and a "
        "read that lost the stream's row while its events stayed is a read the generator already draws (the store's "
        "fault, across calls, not the call's)",
        []),
    "eid": (
        "the event id allocator restarts at 1 while the committed log survives, so a later event is given an id an "
        "earlier one carries (Invariant 6)",
        "not planted: the allocation is the host's (read_allocatedEventId); the printed code carries the id it is "
        "given, and an allocated id an event already carries is a read the generator already draws (the host's "
        "fault, across calls)",
        []),
    "remove": (
        "a delete-by-id surface blanks a landed event in place (Invariant 1.2)",
        "not planted: the page has no action that removes, so the printed code has no function to plant it in, and "
        "a new function would be no statement's (State 8, no delete surface, is a contract the one-call printer "
        "does not lower)",
        []),
}

TLA = {"buggy", "eid", "remove"}


def definitions(text: str) -> dict[str, str]:
    return {m.group(1): m.group(0) for m in re.finditer(r"^Definition (\w+) :.*$", text, re.M)}


def plant(twin: str, text: str) -> str:
    _, _, edits = PLANTS[twin]
    if edits == "ROW_WRITE":
        body = definitions(text)["append"]
        found = ROW_WRITE.findall(body)
        if len(found) != 1:
            raise SystemExit(f"plants: {twin}: the row write occurs {len(found)} times in append, not once")
        return text.replace(body, body.replace(found[0], "(nil)"))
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
