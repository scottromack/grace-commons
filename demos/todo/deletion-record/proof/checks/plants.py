#!/usr/bin/env python3
"""Deletion Record's buggy twins, each planted in the code Hydra printed (unit `proof: generated checks for Deletion
Record`). library/atoms/models holds 29 twins of the old models: deletion-record-buggy-*.als (16, Alloy) and
deletion-record-buggy-*.tla (13, TLA+, each with its TLC .cfg), each one planted fault the models were shown to catch,
named in its header (INJECTED DEFECT and BREAKS); no fault is a twin of both models, so 29 names. Favorite's plants.py
(demos/todo/favorite/proof/checks/plants.py) for Deletion Record: each fault is planted in a copy of
printed/grace/deletion_record_service.v, the one module the statements are about, as the smallest edit that does what
the twin does; one twin at a time, never in the proof folder.

A twin whose fault the printed code cannot carry is listed with no edits and why: a caller-supplied destruction instant
(the printed [Record Destruction] takes none: Clock dependence 2 is kept by its signature), an input beside the six the
signature names and a field beside the seven the record holds (Invariant 3.1, 3.2, State 4: kept by the printed types),
a purge (no printed action takes a record out: Operation 23), and a write the database refuses (the commit is the
host's, Execution Contract Read 4; the printed function decides nothing of it). Each of those is planted in the
generated time model instead (tools/grace/alloy_time.py --plant; run-alloy-time.sh). A fold of a value is planted as
the runtime's normalize of it, as Favorite's are; a record left without a field as one carrying an empty string, the
printed field being required; three twins of the models, record-twice, duplicate-unguarded and duplicate-overwrites,
are one fault in the printed code (the duplicate guard dropped: the printed write is a put, which the store makes over
the record of the key, so a second call for a pair writes the call's values over the first, Operation 4), and are
planted alike; the time model tells them apart.

    python3 plants.py list
    python3 plants.py plant <twin> <deletion_record_service.v in> <deletion_record_service.v out>

An edit names the action's Definition it lands in, the text, and how often it occurs there; a plant whose text is
not found that often stops. An edit whose text is `IF:<then>` drops a test: the condition of each printed `ifElse` whose
then-branch begins with <then> (a balanced group) is replaced by `(false)`, so the call goes on as though it held not.
An edit whose text is `WRAP:<start>` applies a function to the balanced group that opens at <start>: the group becomes
`(<new> <group>)`.
"""
from __future__ import annotations

import re
import sys

RD, RE, LD = "recordDestruction", "readDeletionRecord", "listDestroyed"
T = "grace.deletion_record.DeletionRecord"
NOW = "((fun r_ => (read_now) (r_)) (reads))"
NORM = "((fun r_ => (runtime_normalize) (r_)) (rt))"
BLANK = "(((fun r_ => (runtime_isBlank) (r_)) (rt)) ({}))"
CAP = "(((hydra.core.lib.ordering.gt) ((hydra.core.lib.strings.length) ({}))) ((fun r_ => (runtime_{}) (r_)) (rt)))"
BUILD = "(grace.deletion_record.Build_DeletionRecord) (destroyedId) (destroyedPattern) " + NOW + \
        " (authorityKind) (authorityRef) (actorRef) (keyValues)"
LOOKUP = ("((hydra.core.lib.logic.and) (((hydra.core.lib.equality.equal) ((fun r_ => (deletionRecord_destroyedPattern) "
          "(r_)) (r))) (destroyedPattern))) (((hydra.core.lib.equality.equal) ((fun r_ => (deletionRecord_destroyedId) "
          "(r_)) (r))) (destroyedId))")
BY_ID = "(((hydra.core.lib.equality.equal) ((fun r_ => (deletionRecord_destroyedId) (r_)) (r))) (destroyedId))"
DUPLICATE = "((inl) ((grace.deletion_record_seam.RecordDestructionRejection_Duplicate) (tt)))"
FIND = "((hydra.core.lib.optionals.isGiven) (((hydra.core.lib.lists.find) (fun (r : " + T + ")"
KIND = "(((fun r_ => (runtime_inRecognizedKinds) (r_)) (rt)) (authorityKind))"
KEY = "((fun r_ => (runtime_instantKey) (r_)) (rt))"
BY_INSTANT = f"(fun (o : {T}) => {KEY} ((fun r_ => (deletionRecord_destructionInstant) (r_)) (o)))"
BY_IDENT = f"(fun (o : {T}) => (fun r_ => (deletionRecord_destroyedId) (r_)) (o))"
TAKE = "((hydra.core.lib.lists.take) ((fun r_ => (runtime_pageSize) (r_)) (rt)))"
LAST_PAGE = (f"(fun (l : list {T}) => List.rev (List.firstn (Z.to_nat ((fun r_ => (runtime_pageSize) (r_)) (rt))) "
             "(List.rev l)))")
INVERTED = f"({KEY} (windowStart))))"
END_LT = f"((hydra.core.lib.ordering.lt) ({KEY} ((fun r_ => (deletionRecord_destructionInstant) (r_)) (t)))) ({KEY} (windowEnd))"
REFUSED = "((inl) ((grace.deletion_record_seam.ListDestroyedRejection_InvalidRequest) (tt)))"
EMPTY = "((inr) ((grace.deletion_record_seam.Build_ListDestroyedOutcome) (nil) (nil)))"
FOUND = "((grace.deletion_record_seam.ReadDeletionRecordAnswer_DeletionRecord) (deletionRecord)) (nil)"
DUP_DROPPED = [(RD, "IF:" + DUPLICATE, "", 1)]

# twin: (its fault, how it is planted or why it is not, [(action, old, new, times)])
PLANTS: dict[str, tuple[str, str, list]] = {
    # deletion-record-buggy-*.als
    "actor-ref-case-folded": (
        "[Record Destruction] records a case-folded actor reference (Identity 4, String 4)",
        "Record Destruction records the actor reference normalized",
        [(RD, "(authorityRef) (actorRef) (keyValues)", f"(authorityRef) (({NORM} (actorRef))) (keyValues)", 1)]),
    "actor-unguarded": (
        "[Record Destruction] never checks the actor reference for blank (Operation 6's actor half)",
        "Record Destruction's blank test of the actor reference dropped",
        [(RD, BLANK.format("actorRef"), "(false)", 1)]),
    "actor-unwritten": (
        "[Record Destruction] leaves the actor reference unwritten (State 1)",
        "Record Destruction records an empty actor reference",
        [(RD, "(authorityRef) (actorRef) (keyValues)", '(authorityRef) (""%string) (keyValues)', 1)]),
    "authority-ref-trimmed": (
        "[Record Destruction] records a trimmed authority reference (Identity 3, String 2)",
        "Record Destruction records the authority reference normalized (trimmed)",
        [(RD, "(authorityKind) (authorityRef) (actorRef)", f"(authorityKind) (({NORM} (authorityRef))) (actorRef)", 1)]),
    "authority-whitespace": (
        "[Record Destruction] refuses only the empty authority reference, so a whitespace-only one lands (Operation 6)",
        "Record Destruction's blank test of the authority reference is a test for the empty string",
        [(RD, BLANK.format("authorityRef"), '(String.eqb (authorityRef) (""%string))', 1)]),
    "caller-instant": (
        "[Record Destruction] stamps the destruction instant a caller supplies (Operation 2, Clock dependence 2)",
        "not planted: the printed recordDestruction takes no destruction instant (Clock dependence 2 is kept by its "
        "signature); the time model plants it", []),
    "duplicate-unguarded": (
        "[Record Destruction] records a second deletion record for one pair: no duplicate guard, no unique key "
        "(Operation 4, Invariant 2.2)",
        "Record Destruction's duplicate guard dropped", DUP_DROPPED),
    "id-blank-unguarded": (
        "[Record Destruction] never checks the destroyed id for blank (Operation 5's id half)",
        "Record Destruction's blank test of the destroyed id dropped",
        [(RD, BLANK.format("destroyedId"), "(false)", 1)]),
    "id-normalized": (
        "[Record Destruction] records a normalized destroyed id (Identity 2, String 3)",
        "Record Destruction records the destroyed id normalized",
        [(RD, f"(destroyedId) (destroyedPattern) {NOW}", f"(({NORM} (destroyedId))) (destroyedPattern) {NOW}", 1)]),
    "kind-unchecked": (
        "[Record Destruction] records any authority kind, cleanup included (Operation 7)",
        "Record Destruction's recognized-kind test dropped",
        [(RD, f"((hydra.core.lib.logic.not) {KIND})", "(false)", 1)]),
    "pattern-cap-unchecked": (
        "[Record Destruction] never checks the destroyed pattern against the pattern name cap (Operation 8)",
        "Record Destruction's pattern name cap test dropped",
        [(RD, CAP.format("destroyedPattern", "patternNameCap"), "(false)", 1)]),
    "pattern-case-folded": (
        "[Record Destruction] case-folds the destroyed pattern before it records it (String 4, Operation 1)",
        "Record Destruction records the destroyed pattern normalized",
        [(RD, f"(destroyedId) (destroyedPattern) {NOW}", f"(destroyedId) (({NORM} (destroyedPattern))) {NOW}", 1)]),
    "payload-accepted": (
        "[Record Destruction] accepts a call naming fields of the destroyed record beside the pattern and the id, and "
        "drops them (Invariant 3.2)",
        "not planted: the printed recordDestruction takes the six inputs its signature names and no other (Invariant "
        "3.2 is kept by its type); the time model plants it", []),
    "payload-kept": (
        "[Record Destruction] keeps the fields of the destroyed record a caller passes on the deletion record (Invariant "
        "3.1, 3.2, State 4)",
        "not planted: the printed record holds its seven fields and no other (State 4 is kept by its type); the time "
        "model plants it", []),
    "recorded-unwritten": (
        "[Record Destruction] admits the call and answers recorded, but writes nothing (Operation 1)",
        "Record Destruction answers recorded with no write",
        [(RD, "((cons) ((grace.deletion_record_seam.Write_Record) (newDeletionRecord)) (nil))", "(nil)", 1)]),
    "ref-cap-unchecked": (
        "[Record Destruction] checks the destroyed id and the authority reference against the reference cap, not the "
        "actor reference (Operation 9 in part)",
        "Record Destruction's reference cap test of the actor reference dropped",
        [(RD, CAP.format("actorRef", "referenceCap"), "(false)", 1)]),
    # deletion-record-buggy-*.tla
    "duplicate-keyed-by-id": (
        "[Record Destruction] looks for an earlier deletion record by the destroyed id alone (Identity 1)",
        "Record Destruction's duplicate lookup reads the destroyed id alone",
        [(RD, LOOKUP, BY_ID, 1)]),
    "duplicate-overwrites": (
        "[Record Destruction] for a pair a deletion record already carries writes the call's values over it and answers "
        "recorded (Invariant 1.1, State 2, Operation 22)",
        "Record Destruction's duplicate guard dropped: its write, a put, stands over the record of the pair", DUP_DROPPED),
    "invalid-before-duplicate": (
        "[Record Destruction] checks the authority kind before the pair, so a retry with a kind not recognized answers "
        "invalid-request, not duplicate (Operation 4, Execution Contract Refusal 1)",
        "Record Destruction answers duplicate only where the kind is recognized; the kind's own test then refuses",
        [(RD, "WRAP:" + FIND, f"(hydra.core.lib.logic.and) {KIND}", 1)]),
    "list-by-id-first": (
        "[List Destroyed] sorts by destroyed id, then by destruction instant (Operation 16)",
        "List Destroyed's two sort keys exchanged",
        [(LD, f"((sortBy) {BY_INSTANT})", "((sortBy) BY_IDENT_)", 1), (LD, f"((sortBy) {BY_IDENT})", f"((sortBy) {BY_INSTANT})", 1),
         (LD, "((sortBy) BY_IDENT_)", f"((sortBy) {BY_IDENT})", 1)]),
    "list-inverted-empty": (
        "[List Destroyed] answers an empty page for a window that ends before it starts (Operation 18)",
        "List Destroyed answers empty where the window ends before it starts",
        [(LD, f"{INVERTED} {REFUSED}", f"{INVERTED} {EMPTY}", 1)]),
    "list-latest-page": (
        "[List Destroyed] answers the latest page of the matching deletion records, not the earliest (Operation 15)",
        "List Destroyed takes the last page size of the sorted records",
        [(LD, TAKE, LAST_PAGE, 1)]),
    "list-ties-unordered": (
        "[List Destroyed] sorts by destruction instant only, leaving ties in storage order (Invariant 5.1, Operation 16)",
        "List Destroyed's sort by destroyed id dropped",
        [(LD, f"((sortBy) {BY_IDENT})", f"(fun (l : list {T}) => l)", 1)]),
    "list-window-closed": (
        "[List Destroyed] holds the window's end, as a closed range would (Term window; Operation 24)",
        "List Destroyed compares the window end with lte",
        [(LD, END_LT, END_LT.replace("ordering.lt", "ordering.lte", 1), 1)]),
    "purge-tombstone": (
        "the atom offers a purge of a deletion record (Invariant 1.2, State 3, Operation 23, Non-goal 13)",
        "not planted: no printed action takes a record out (Operation 23 is kept by the signatures); the time model "
        "plants it", []),
    "read-by-id": (
        "[Read Deletion Record] looks the deletion record up by the destroyed id alone (Operation 12, 13; Identity 1)",
        "Read Deletion Record's lookup reads the destroyed id alone",
        [(RE, LOOKUP, BY_ID, 1)]),
    "read-writes": (
        "[Read Deletion Record] writes the deletion record it found back, as an access stamp would (Operation 20)",
        "Read Deletion Record writes the record it answers",
        [(RE, FOUND, FOUND[:-len("(nil)")] + "((cons) ((grace.deletion_record_seam.Write_Record) (deletionRecord)) (nil))", 1)]),
    "record-twice": (
        "[Record Destruction] never looks for a deletion record of the pair: no duplicate guard, no unique key "
        "(Operation 4, Invariant 2.2)",
        "Record Destruction's duplicate guard dropped", DUP_DROPPED),
    "storage-failure-writes": (
        "[Record Destruction] answers storage-failure where the database refuses the write, but the deletion record lands "
        "(Operation 10, Execution Contract Read 4)",
        "not planted: the database's refusal is the host's commit (Execution Contract Read 4), which the printed function "
        "decides nothing of; the time model plants it", []),
}

TLA = {"duplicate-keyed-by-id", "duplicate-overwrites", "invalid-before-duplicate", "list-by-id-first",
       "list-inverted-empty", "list-latest-page", "list-ties-unordered", "list-window-closed", "purge-tombstone",
       "read-by-id", "read-writes", "record-twice", "storage-failure-writes"}
ALS = set(PLANTS) - TLA


def definitions(text: str) -> dict[str, str]:
    return {m.group(1): m.group(0) for m in re.finditer(r"^Definition (\w+) :.*$", text, re.M)}


IFELSE = "((hydra.core.lib.logic.ifElse) "


def group_end(text: str, i: int) -> int:
    """The index just past the balanced parenthesized group that opens at text[i]."""
    depth = 0
    for j in range(i, len(text)):
        depth += {"(": 1, ")": -1}.get(text[j], 0)
        if depth == 0:
            return j + 1
    raise SystemExit("plants: an unbalanced group")


def drop_test(body: str, then: str) -> tuple[str, int]:
    """Replace the condition of each ifElse whose then-branch begins with `then` by (false); how many."""
    out, n, k = [], 0, 0
    while (i := body.find(IFELSE, k)) >= 0:
        c = i + len(IFELSE)
        e = group_end(body, c)
        if body[e:].startswith(") " + then):
            out.append(body[k:c] + "(false)")
            n += 1
        else:
            out.append(body[k:e])
        k = e
    out.append(body[k:])
    return "".join(out), n


def wrap(body: str, start: str, fn: str) -> tuple[str, int]:
    """Apply fn to each balanced group that opens at `start`; how many."""
    out, n, k = [], 0, 0
    while (i := body.find(start, k)) >= 0:
        e = group_end(body, i)
        out.append(body[k:i] + f"({fn} {body[i:e]})")
        n += 1
        k = e
    out.append(body[k:])
    return "".join(out), n


def plant(twin: str, text: str) -> str:
    _, _, edits = PLANTS[twin]
    for action, old, new, times in edits:
        body = definitions(text)[action]
        if old.startswith("WRAP:"):
            nb, n = wrap(body, old[5:], new)
            if n != times:
                raise SystemExit(f"plants: {twin}: the group to wrap is found {n} times in {action}, not {times}")
            text = text.replace(body, nb)
            continue
        if old.startswith("IF:"):
            nb, n = drop_test(body, old[3:])
            if n != times:
                raise SystemExit(f"plants: {twin}: the test to drop is found {n} times in {action}, not {times}")
            text = text.replace(body, nb)
            continue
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
