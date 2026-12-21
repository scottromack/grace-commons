#!/usr/bin/env python3
"""Ordering's planted faults, each planted in the code Hydra printed (unit `proof: generated checks for Ordering`).
Ordering has no buggy twin (library/atoms/models holds no ordering-buggy file, and the Ledger's formal line says no
model), so parity is 0 of 0 before anything runs; these plants stand in for twins, to show what the generated checks
catch. Each is one fault a hand-drawn model of the page would be built to catch, named for the rule it breaks, and the
time printer plants the same fault in the generated time model where it can (tools/grace/alloy_time.py, RUN_PLANTS;
run-alloy-time.sh). Event Log's plants.py (demos/todo/event-log/proof/checks/plants.py) for Ordering: each fault is
planted in a copy of printed/grace/ordering_service.v, the one module the statements are about, as the smallest edit
that does what the fault says; one at a time, never in the proof folder.

A fault the printed code cannot carry is listed with no edits and why.

    python3 plants.py list
    python3 plants.py plant <fault> <ordering_service.v in> <ordering_service.v out>

An edit names the action's Definition it lands in, the text, and how often it occurs there; a plant whose text is
not found that often stops.
"""
from __future__ import annotations

import re
import sys

E = "grace.ordering.Entry"
W = "grace.ordering_seam.Write"
LEN = "((hydra.core.lib.lists.length) ("
BOTTOM = re.compile(r"\(\(\(hydra\.core\.lib\.math\.add\) \(\(hydra\.core\.lib\.lists\.length\) .*?\(reads\)\)\)\)\)\) \(\(1\)%Z\)\)")
ZIP = "(hydra.core.lib.lists.zipWith)"
NO_ZIP = f"(fun (_ : {E} -> Z -> list {W}) (_ : list {E}) (_ : list Z) => @nil (list {W}))"
KEY_FIND = "((hydra.core.lib.logic.and) (((hydra.core.lib.equality.equal) ((fun r_ => (entry_sequenceKey) (r_)) (r))) (sequenceKey)))"
CLOSE_RANGE = ("(((hydra.core.lib.math.range) ((1)%Z)) (((hydra.core.lib.math.add) ((1)%Z)) ((hydra.core.lib.lists.length) "
               "(closed))))")
TAKEN_ITEM = ("((hydra.core.lib.lists.filter) (fun (r : grace.ordering.Entry) => ((hydra.core.lib.equality.equal) "
              "((fun r_ => (entry_itemId) (r_)) (r))) (itemId))) ((fun r_ => (read_entries) (r_)) (reads))")
TAKEN_LIST = ("((hydra.core.lib.lists.filter) (fun (r : grace.ordering.Entry) => ((hydra.core.lib.equality.equal) "
              "((fun r_ => (entry_sequenceKey) (r_)) (r))) (sequenceKey))) ((fun r_ => (read_entries) (r_)) (reads))")
FOUND = ("(fun (entry : grace.ordering.Entry) => (inr) ((grace.ordering_seam.Build_PlaceItemOutcome) "
         "((fun r_ => (entry_place) (r_)) (entry)) (nil)))")

# fault: (what it does, how it is planted or why it is not, [(action, old, new, times)] | "BOTTOM")
PLANTS: dict[str, tuple[str, str, list | str]] = {
    "place-at-top": (
        "[Place Item] records the new entry at the first place, the others not moved down (Ordering 2, Ordering 1)",
        "Place Item's new entry carries place 1 for the bottom",
        "BOTTOM"),
    "place-twice": (
        "[Place Item] records the entry again where the item already holds one (Operation 9, Invariant 1.1)",
        "Place Item, finding the entry, writes it again",
        [("placeItem", FOUND, f"(fun (entry : {E}) => (inr) ((grace.ordering_seam.Build_PlaceItemOutcome) "
                              f"((fun r_ => (entry_place) (r_)) (entry)) ((cons) ((grace.ordering_seam.Write_Record) "
                              f"(entry)) (nil))))", 1)]),
    "place-unplaced": (
        "[Place Item] records an entry carrying no place (State 1)",
        "not planted: the printed entry's place is a whole number, never absent (lower_types.py: a required field), so "
        "no call of the printed code can write an entry without one",
        []),
    "no-close": (
        "no write renumbers the rest of a sequence (Ordering 1)",
        "Move Item, Remove Item, Remove Item Everywhere and Remove List Sequence write no renumbered entry",
        [(a, ZIP, NO_ZIP, 1) for a in ("moveItem", "removeItem", "removeItemEverywhere", "removeListSequence")]),
    "move-past-last": (
        "[Move Item] takes a destination one past the last place (Operation 4, Ordering 1)",
        "Move Item's range test reaches one past the number of entries",
        [("moveItem", "((hydra.core.lib.ordering.lte) (destination))",
          "((fun (a b : Z) => hydra.core.lib.ordering.lte a (b + 1)%Z) (destination))", 1)]),
    "move-wrong-place": (
        "[Move Item] carries the entry one place short of the destination (Ordering 3, Operation 10)",
        "Move Item's changed entry carries the destination less one",
        [("moveItem", "(fun r_ => (entry_itemId) (r_)) (entry)) (destination)",
          "(fun r_ => (entry_itemId) (r_)) (entry)) ((destination - 1)%Z)", 1)]),
    "move-swaps": (
        "[Move Item] swaps the entry with the one at the destination, so the entries between change order "
        "(Invariant 2.1)",
        "not planted: the printed renumbering is one expression over the ordered entries, and a swap is a second "
        "renumbering, no small edit of it; planted in the time model instead",
        []),
    "reverse-close": (
        "[Remove Item] renumbers the rest of the sequence in reverse (Invariant 2.2)",
        "Remove Item's closing places run from the last down",
        [("removeItem", CLOSE_RANGE, f"(List.rev {CLOSE_RANGE})", 1)]),
    "take-other-groups": (
        "[Remove Item] takes out the item's entry of another list (Operation 13, Ordering 4)",
        "Remove Item looks the entry up by its item id alone",
        [("removeItem", KEY_FIND, "((hydra.core.lib.logic.and) (true))", 1)]),
    "everywhere-first-only": (
        "[Remove Item Everywhere] takes out the item's first entry only (Operation 14)",
        "Remove Item Everywhere takes the first entry carrying the item id",
        [("removeItemEverywhere", TAKEN_ITEM, f"(List.firstn 1 ({TAKEN_ITEM}))", 1)]),
    "list-sequence-keeps": (
        "[Remove List Sequence] takes out no entry (Operation 17)",
        "Remove List Sequence takes none of the list's entries",
        [("removeListSequence", TAKEN_LIST, f"(@nil {E})", 1)]),
    "read-reversed": (
        "[Read Order] answers the items last place first (Operation 6)",
        "Read Order sorts by the place negated",
        [("readOrder", "(fun r_ => (entry_place) (r_)) (o)))", "(Z.opp ((fun r_ => (entry_place) (r_)) (o)))))", 1)]),
}


def definitions(text: str) -> dict[str, str]:
    return {m.group(1): m.group(0) for m in re.finditer(r"^Definition (\w+) :.*$", text, re.M)}


def plant(fault: str, text: str) -> str:
    _, _, edits = PLANTS[fault]
    if edits == "BOTTOM":
        body = definitions(text)["placeItem"]
        found = BOTTOM.findall(body)
        if len(found) != 1:
            raise SystemExit(f"plants: {fault}: the bottom occurs {len(found)} times in placeItem, not once")
        return text.replace(body, body.replace(found[0], "((1)%Z)"))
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
