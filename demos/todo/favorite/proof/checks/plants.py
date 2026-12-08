#!/usr/bin/env python3
"""Favorite's buggy twins, each planted in the code Hydra printed (unit `proof: generated checks for Favorite`).
library/atoms/models holds 31 twins of the old models: favorite-buggy-*.als (7, Alloy) and favorite-buggy-*.tla (24,
TLA+, each with its TLC .cfg), each one planted fault the models were shown to catch, named in its header (INJECTED
DEFECT and BREAKS). remark-restamps is a twin of each model, one fault: the .als's is `remark-restamps`, the .tla's
`remark-restamps-tla`. Invitation's plants.py (demos/todo/invitation/proof/checks/plants.py) for Favorite: each fault
is planted in a copy of printed/grace/favorite_service.v, the one module the statements are about, as the smallest edit
that does what the twin does; one twin at a time, never in the proof folder.

A twin whose fault the printed code cannot carry is listed with no edits and why: a favorite standing in marked and
unmarked at once (the printed status is one of FavoriteState's two constructors). A reference that is not a string is
planted as one the malformed test lets through; a refusal of [Look Up] or [List] as the call answering its left side
(each answers unit there, the printed refuses line being empty); a list keyed by instant as one keeping the last of each
first marked instant. A twin not planted here is planted in the generated time model instead, where it can be
(tools/grace/alloy_time.py --plant; run-alloy-time.sh).

    python3 plants.py list
    python3 plants.py plant <twin> <favorite_service.v in> <favorite_service.v out>

An edit names the action's Definition it lands in, the text, and how often it occurs there; a plant whose text is
not found that often stops. An edit whose text is `IF:<then>` drops a test: the condition of each printed `ifElse` whose
then-branch begins with <then> (a balanced group) is replaced by `(false)`, so the call goes on as though it held not.
An edit whose text is `WRAP:<start>` applies a function to the balanced group that opens at <start>: the group becomes
`(<new> <group>)`.
"""
from __future__ import annotations

import re
import sys

NOW = "((fun r_ => (read_now) (r_)) (reads))"
OF = "((fun r_ => (favorite_{}) (r_)) ({}))"
STATE = "((grace.favorite.FavoriteState_{}) (tt))"
NORM = "((fun r_ => (runtime_normalize) (r_)) (rt))"
MALFORMED = "(((fun r_ => (runtime_isMalformed) (r_)) (rt)) ({}))"
IS_MARKED = f"(((hydra.core.lib.equality.equal) {OF.format('status', 'favorite')}) {STATE.format('Marked')})"
LOOKUP = ("((hydra.core.lib.logic.and) (((hydra.core.lib.equality.equal) ((fun r_ => (favorite_personReference) (r_)) (r))) "
          "(personReference))) (((hydra.core.lib.equality.equal) ((fun r_ => (favorite_itemReference) (r_)) (r))) "
          "(itemReference))")
FOLDED = (f"((hydra.core.lib.logic.and) (((hydra.core.lib.equality.equal) ({NORM} ((fun r_ => (favorite_personReference) "
          f"(r_)) (r)))) ({NORM} (personReference)))) (((hydra.core.lib.equality.equal) ({NORM} ((fun r_ => "
          f"(favorite_itemReference) (r_)) (r)))) ({NORM} (itemReference)))")
CHANGED_KEYS = (f"(grace.favorite.Build_Favorite) {OF.format('personReference', 'favorite')} "
                f"{OF.format('itemReference', 'favorite')}")
WRITE = "((cons) ((grace.favorite_seam.Write_Record) ({})) (nil))"
UNMARK_ABSENT = '(((match_) (lookupFavorite)) ((inr) ((grace.favorite_seam.Build_UnmarkOutcome) ("ok"%string) (nil))))'
UPSERT = (UNMARK_ABSENT[:-len("(nil))))")] + "(" + WRITE.format(
    f"(grace.favorite.Build_Favorite) (personReference) (itemReference) {NOW} {STATE.format('Unmarked')}") + "))))")
CAP_ITEM = ("(((hydra.core.lib.ordering.gt) ((hydra.core.lib.strings.length) (itemReference))) "
            "((fun r_ => (runtime_stringCap) (r_)) (rt)))")
SORTED = "(((sortBy) (fun (o : grace.favorite.Favorite) => ((fun r_ => (runtime_instantKey) (r_)) (rt))"
KEEP_ONE_PER_INSTANT = ("(fun (l : list grace.favorite.Favorite) => List.fold_right (fun (t : grace.favorite.Favorite) "
                        "(acc : list grace.favorite.Favorite) => if List.existsb (fun (o : grace.favorite.Favorite) => "
                        "String.eqb (favorite_firstMarkedInstant o) (favorite_firstMarkedInstant t)) acc then acc else "
                        "t :: acc) nil l)")
SWEEP = ("(fun (o : grace.favorite_seam.ListOutcome) => grace.favorite_seam.Build_ListOutcome "
         "(grace.favorite_seam.listOutcome_answer o) (List.map (fun (t : grace.favorite.Favorite) => "
         "grace.favorite_seam.Write_TakeOut t) (List.filter (fun (t : grace.favorite.Favorite) => andb (match "
         "favorite_status t with grace.favorite.FavoriteState_Unmarked _ => true | _ => false end) (String.eqb "
         "(favorite_personReference t) personReference)) (read_favorites reads))))")
LOOKUP_GUARD_OUT = ('((fun r_ => (runtime_stringCap) (r_)) (rt))))) ((inr) ((grace.favorite_seam.Build_LookUpOutcome) '
                    '("unmarked"%string) (nil))))')
MARKED_OUT = f'{IS_MARKED}) ((inr) ((grace.favorite_seam.Build_MarkOutcome) ("ok"%string) (nil))))'

# twin: (its fault, how it is planted or why it is not, [(action, old, new, times)])
PLANTS: dict[str, tuple[str, str, list]] = {
    "mark-normalizes-item": (
        "[Mark] records the item reference folded, not as the call carried it (Operation 3, Identity 4)",
        "Mark records the item reference normalized",
        [("mark", f"(personReference) (itemReference) {NOW}", f"(personReference) (({NORM} (itemReference))) {NOW}", 1)]),
    "mark-records-unmarked": (
        "[Mark] records a new favorite standing in unmarked (Operation 5)",
        "Mark records the new favorite in unmarked",
        [("mark", f"{NOW} {STATE.format('Marked')}", f"{NOW} {STATE.format('Unmarked')}", 1)]),
    "remark-fields-dropped": (
        "[Mark] on an unmarked favorite writes the status alone, so the version carries no first marked instant "
        "(State 1)",
        "Mark writes the favorite it stands back in marked with a blank first marked instant",
        [("mark", f"{OF.format('firstMarkedInstant', 'favorite')} {STATE.format('Marked')}",
          f"(\"\"%string) {STATE.format('Marked')}", 1)]),
    "remark-records-anew": (
        "[Mark] looks only for a marked favorite, so on an unmarked one it records a second beside the first "
        "(Invariant 1.1)",
        "Mark's lookup by the pair also asks the favorite to stand in marked",
        [("mark", LOOKUP, f"((hydra.core.lib.logic.and) ({LOOKUP})) (((hydra.core.lib.equality.equal) "
                          f"{OF.format('status', 'r')}) {STATE.format('Marked')})", 1)]),
    "remark-restamps": (
        "[Mark] on an unmarked favorite stamps its first marked instant again from now (Operation 4)",
        "Mark writes the favorite it stands back in marked with now as its first marked instant",
        [("mark", f"{OF.format('firstMarkedInstant', 'favorite')} {STATE.format('Marked')}",
          f"{NOW} {STATE.format('Marked')}", 1)]),
    "unmark-adds-status": (
        "[Unmark] adds unmarked beside the status the favorite carries, so it stands in marked and unmarked at once "
        "(State 2)",
        "not planted: the printed status is one of FavoriteState's two constructors, so no printed favorite stands in "
        "two (the time model plants it)",
        []),
    "unmark-case-folded": (
        "[Unmark] finds the favorite with each reference folded, so unmark(\"ana\", \"Kettle-Blue\") lets go of ana's "
        "kettle-blue (Identity 3, 5)",
        "Unmark looks the favorite up by both references normalized",
        [("unmark", LOOKUP, FOLDED, 1)]),
    "coerces-references": (
        "a reference that is not a string is coerced to one, so mark(42, \"kettle-blue\") is admitted (Operation 20, 21)",
        "Mark's and Unmark's malformed tests are false",
        [(a, MALFORMED.format(x), "(false)", 1) for a in ("mark", "unmark") for x in ("personReference", "itemReference")]),
    "list-drops-same-instant": (
        "[List] keys its answer by first marked instant, so of two favorites marked at one instant it answers one "
        "(Operation 16)",
        "List keeps one favorite of each first marked instant, the last",
        [("list_", f"WRAP:{SORTED}", KEEP_ONE_PER_INSTANT, 1)]),
    "list-includes-unmarked": (
        "[List] answers every favorite of the person, the unmarked ones included (Operation 18, Term List)",
        "List's filter drops its status test",
        [("list_", f"((hydra.core.lib.logic.and) (((hydra.core.lib.equality.equal) {OF.format('status', 't')}) "
                   f"{STATE.format('Marked')}))", "((hydra.core.lib.logic.and) (true))", 1)]),
    "list-newest-first": (
        "[List] answers newest first (Operation 25, Non-goal 6)",
        "List answers its order reversed",
        [("list_", f"WRAP:{SORTED}", "List.rev", 1)]),
    "list-omits-instant": (
        "[List] answers each favorite's item reference without its first marked instant (Operation 17)",
        "List answers a blank first marked instant",
        [("list_", f"{OF.format('itemReference', 't')} {OF.format('firstMarkedInstant', 't')}",
          f"{OF.format('itemReference', 't')} (\"\"%string)", 1)]),
    "list-refuses-bad-person": (
        "[List] refuses a bad person reference, answering invalid-person-reference in place of an empty list "
        "(Operation 24)",
        "List answers its left side where the person reference is blank, over the cap or malformed",
        [("list_", "((inr) ((grace.favorite_seam.Build_ListOutcome) (nil) (nil)))", "((inl) (tt))", 1)]),
    "list-sweeps-unmarked": (
        "[List] takes the person's unmarked favorites out as it reads (Operation 19; State 3)",
        "List writes a take out of each unmarked favorite of the person",
        [("list_", "WRAP:((grace.favorite_seam.Build_ListOutcome) (((hydra.core.lib.lists.map)", SWEEP, 1)]),
    "look-up-always-unmarked": (
        "[Look Up] answers unmarked for every pair, a stub left in place (Term Look Up, the case table's row `a marked "
        "favorite for the pair`)",
        "Look Up answers unmarked where it found a marked favorite",
        [("lookUp", '("marked"%string)', '("unmarked"%string)', 1)]),
    "look-up-ignores-status": (
        "[Look Up] answers marked for any favorite of the pair, an unmarked one included (Operation 14)",
        "Look Up's status test is true",
        [("lookUp", IS_MARKED, "(true)", 1)]),
    "look-up-validates": (
        "[Look Up] refuses a bad reference as a writing action does (Operation 13, 22, 23)",
        "Look Up answers its left side where a reference is blank, over the cap or malformed",
        [("lookUp", LOOKUP_GUARD_OUT, '((fun r_ => (runtime_stringCap) (r_)) (rt))))) ((inl) (tt)))', 2)]),
    "look-up-writes": (
        "[Look Up] saves the favorite it read back to the database (Operation 15)",
        "Look Up writes the marked favorite it found",
        [("lookUp", '("marked"%string) (nil)', f'("marked"%string) ({WRITE.format("favorite")})', 1)]),
    "mark-always-writes": (
        "[Mark] on a marked favorite writes it again unchanged (Operation 7)",
        "Mark writes the marked favorite it found",
        [("mark", MARKED_OUT, MARKED_OUT.replace("(nil))))", f"({WRITE.format('favorite')}))))"), 1)]),
    "mark-answers-already-marked": (
        "[Mark] on a marked favorite answers already-marked (Operation 8)",
        "Mark answers already-marked where it found a marked favorite",
        [("mark", MARKED_OUT, MARKED_OUT.replace('("ok"%string)', '("already-marked"%string)'), 1)]),
    "mark-blank-untrimmed": (
        "[Mark] takes only the empty string for a blank person reference, so one of white space is recorded "
        "(Operation 1)",
        "Mark's blank test of the person reference is the empty string's",
        [("mark", "(((fun r_ => (runtime_isBlank) (r_)) (rt)) (personReference))",
          "((String.eqb) (personReference) (\"\"%string))", 1)]),
    "mark-skips-unmarked": (
        "[Mark] treats any favorite for the pair as already there, so on an unmarked one it writes nothing "
        "(Operation 6)",
        "Mark's status test is true",
        [("mark", IS_MARKED, "(true)", 1)]),
    "mark-update-only": (
        "[Mark] inserts nothing, so on a pair with no favorite it answers ok and records none (Operation 3)",
        "Mark writes nothing where it finds no favorite",
        [("mark", WRITE.format("newFavorite"), "(nil)", 1)]),
    "remark-restamps-tla": (
        "[Mark] on an unmarked favorite stamps its first marked instant again from now (Invariant 2.1)",
        "Mark writes the favorite it stands back in marked with now as its first marked instant",
        [("mark", f"{OF.format('firstMarkedInstant', 'favorite')} {STATE.format('Marked')}",
          f"{NOW} {STATE.format('Marked')}", 1)]),
    "unmark-always-writes": (
        "[Unmark] on an unmarked favorite writes it again unchanged (Operation 10)",
        "Unmark writes the unmarked favorite it found",
        [("unmark", f'{WRITE.format("changedFavorite")}))) ((inr) ((grace.favorite_seam.Build_UnmarkOutcome) ("ok"%string) (nil)))',
          f'{WRITE.format("changedFavorite")}))) ((inr) ((grace.favorite_seam.Build_UnmarkOutcome) ("ok"%string) '
          f'({WRITE.format("favorite")})))', 1)]),
    "unmark-answers-not-known": (
        "[Unmark] on a pair with no favorite answers not-known (Operation 12)",
        "Unmark answers not-known where it finds no favorite",
        [("unmark", UNMARK_ABSENT, UNMARK_ABSENT.replace('("ok"%string)', '("not-known"%string)'), 1)]),
    "unmark-answers-ok-only": (
        "[Unmark] answers ok and writes nothing on a marked favorite (Operation 9)",
        "Unmark writes nothing where it found a marked favorite",
        [("unmark", WRITE.format("changedFavorite"), "(nil)", 1)]),
    "unmark-cap-unchecked": (
        "[Unmark] does not hold an item reference to the string cap (Operation 2)",
        "Unmark's cap test of the item reference is false",
        [("unmark", CAP_ITEM, "(false)", 1)]),
    "unmark-records-unmarked": (
        "[Unmark] is an upsert: on a pair with no favorite it records one in unmarked (Operation 11)",
        "Unmark records an unmarked favorite where it finds none",
        [("unmark", UNMARK_ABSENT, UPSERT, 1)]),
    "unmark-removes": (
        "[Unmark] removes the favorite (State 3)",
        "Unmark takes the marked favorite it found out",
        [("unmark", "((grace.favorite_seam.Write_Record) (changedFavorite))", "((grace.favorite_seam.Write_TakeOut) (favorite))", 1)]),
    "unmark-upsert-case-folded": (
        "[Unmark] is an upsert that finds the favorite with each reference folded and writes the call's spelling over "
        "it (Invariant 2.2, 2.3)",
        "Unmark looks the favorite up folded, writes it with the call's references, and records one where it finds none",
        [("unmark", LOOKUP, FOLDED, 1), ("unmark", CHANGED_KEYS, "(grace.favorite.Build_Favorite) (personReference) (itemReference)", 1),
         ("unmark", UNMARK_ABSENT, UPSERT, 1)]),
}

ALS = {"mark-normalizes-item", "mark-records-unmarked", "remark-fields-dropped", "remark-records-anew", "remark-restamps",
       "unmark-adds-status", "unmark-case-folded"}
TLA = set(PLANTS) - ALS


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
