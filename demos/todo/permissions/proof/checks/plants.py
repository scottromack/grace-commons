#!/usr/bin/env python3
"""Permissions' buggy twins, each planted in the code Hydra printed (unit `proof: generated checks for Permissions`).
library/atoms/models holds 38 twins of the old models: permissions-buggy*.als (11, Alloy) and permissions-buggy-*.tla
(27, TLA+, each with its TLC .cfg), each one planted fault the models were shown to catch, named in its header
(INJECTED DEFECT and BREAKS, and the line marked BUG). revoke-restamps-grant has an Alloy and a TLA+ twin, counted
apart. Event Log's plants.py (demos/todo/event-log/proof/checks/plants.py) for Permissions: each fault is planted in a
copy of printed/grace/permissions_service.v, the one module the statements are about, as the smallest edit that does
what the header says; one twin at a time, never in the proof folder.

A twin whose fault the printed code cannot carry is listed with no edits and why: a record field the printed record
always carries (a status of two members, a status or an id left unwritten), a storage failure (the runtime's, after
the printed call answers), or a guard read outside the transaction (the printed call is given the transaction's read,
Execution Contract Database 2). Each of those is planted in the generated time model instead, where it can be
(tools/grace/alloy_time.py --plant; run-alloy-time.sh).

    python3 plants.py list
    python3 plants.py plant <twin> <permissions_service.v in> <permissions_service.v out>

An edit names the action's Definition it lands in, the text, and how often it occurs there; a plant whose text is
not found that often stops.
"""
from __future__ import annotations

import re
import sys

G = "grace.permissions.Grant"
NOW = "((fun r_ => (read_now) (r_)) (reads))"
ALLOC = "((fun r_ => (read_allocatedGrantId) (r_)) (reads))"
STATUS_ACTIVE = ("(((hydra.core.lib.equality.equal) ((fun r_ => (grant_status) (r_)) (t))) "
                 "((grace.permissions.GrantState_Active) (tt)))")
SUBJ_EQ = "(((hydra.core.lib.equality.equal) ((fun r_ => (grant_subjectRef) (r_)) (t))) (subjectRef))"
SCOPE_EQ = "(((hydra.core.lib.equality.equal) ((fun r_ => (grant_actionScope) (r_)) (t))) (actionScope))"
CAP = ("(((hydra.core.lib.logic.or) (((hydra.core.lib.ordering.gt) ((hydra.core.lib.strings.length) (subjectRef))) "
       "((fun r_ => (runtime_stringCap) (r_)) (rt)))) (((hydra.core.lib.ordering.gt) ((hydra.core.lib.strings.length) "
       "(actionScope))) ((fun r_ => (runtime_stringCap) (r_)) (rt))))")
HELD = (f"(fun (thatGrant : {G}) => (inr) ((grace.permissions_seam.Build_GrantOutcome) "
        "((fun r_ => (grant_grantId) (r_)) (thatGrant)) (nil)))")
REVOKE_WRITE = "((cons) ((grace.permissions_seam.Write_Record) (changedGrant)) (nil))"
REVOKED_AT = f"((Some) {NOW})"
PERMITTED = '("permitted"%string) (nil)'


def revoked(r: str) -> str:
    return (f"((grace.permissions.Build_Grant) (grant_subjectRef {r}) (grant_actionScope {r}) (grant_grantedAt {r}) "
            f"(Some (read_now reads)) (grace.permissions.GrantState_Revoked tt) (grant_grantId {r}))")


# twin: (what the header says, how it is planted or why it is not, [(action, old, new, times)])
PLANTS: dict[str, tuple[str, str, list]] = {
    # [Grant]
    "grant-cap-unchecked": (
        "[Grant] records a grant whose ref is over the string cap (String 6's guard dropped)",
        "Grant's cap test reads false",
        [("grant", CAP, "(false)", 1)]),
    "grant-subject-unguarded": (
        "[Grant] records a grant with a blank subject reference (Operation 4's guard dropped)",
        "Grant's blank test of the subject reference reads false",
        [("grant", "(((fun r_ => (runtime_isBlank) (r_)) (rt)) (subjectRef))", "(false)", 1)]),
    "grant-scope-unguarded": (
        "[Grant] records a grant with a blank action scope (Operation 5's guard dropped)",
        "Grant's blank test of the action scope reads false",
        [("grant", "(((fun r_ => (runtime_isBlank) (r_)) (rt)) (actionScope))", "(false)", 1)]),
    "grant-status-unwritten": (
        "[Grant] records the grant with no status, left for a later activation (Operation 2)",
        "not planted: a status is a field every printed grant carries (GrantState, one of two members), so a grant "
        "with none cannot be written",
        []),
    "grant-held-recorded": (
        "[Grant] does not read whether an active grant already holds the pair, and records a second (Operation 34, "
        "Identity 7)",
        "Grant's lookup of an active grant matching the pair finds none",
        [("grant", "(((match_) (matchedGrant))", f"(((match_) (@None {G}))", 1)]),
    "grant-held-records": (
        "[Grant] of a held pair records a grant (no read of whether the pair is held; Operation 34)",
        "as grant-held-recorded, the TLA+ twin of the same fault: Grant's lookup of the held grant finds none",
        [("grant", "(((match_) (matchedGrant))", f"(((match_) (@None {G}))", 1)]),
    "grant-held-fresh-id": (
        "[Grant] of a held pair answers the id the host allocated for the call, a handle no grant carries, instead "
        "of the grant in force's (Operation 33)",
        "Grant's held branch answers the allocated id",
        [("grant", "((fun r_ => (grant_grantId) (r_)) (thatGrant))", ALLOC, 1)]),
    "grant-held-restamps": (
        "[Grant] of a held pair writes the held grant again with its grant instant stamped now (Operation 34, "
        "Invariant 1.1)",
        "Grant's held branch writes the held grant, its grant instant the injected now",
        [("grant", "(thatGrant)) (nil))",
          f"(thatGrant)) ((cons) ((grace.permissions_seam.Write_Record) ((grace.permissions.Build_Grant) "
          f"(grant_subjectRef thatGrant) (grant_actionScope thatGrant) {NOW} (grant_revokedAt thatGrant) "
          f"(grant_status thatGrant) (grant_grantId thatGrant))) (nil)))", 1)]),
    "grant-refuses-covered": (
        "[Grant] of a held pair answers invalid-request instead of the grant id of the grant in force (Operation 33)",
        "Grant's held branch answers invalid-request",
        [("grant", HELD, f"(fun (thatGrant : {G}) => (inl) ((grace.permissions_seam.GrantRejection_InvalidRequest) (tt)))", 1)]),
    "grant-id-from-pair": (
        "[Grant] gives the grant an id computed from the pair instead of the one the host allocated, so a pair "
        "granted again after a revoke reuses an id (Identity 2, Invariant 5.1)",
        "Grant's new grant takes its subject reference as its grant id",
        [("grant", ALLOC, "(subjectRef)", 1)]),
    "grant-id-unwritten": (
        "[Grant] records the grant with no grant id (State 2)",
        "Grant's new grant carries a blank grant id (the printed id is a string every grant carries, so none stands "
        "as the empty one)",
        [("grant", ALLOC, '(""%string)', 1)]),
    "grant-reactivates": (
        "[Grant] of a pair whose grant is revoked stands that grant in active again, under its id, instead of "
        "recording a new grant (Invariant 2.2, Operation 1)",
        "Grant's new grant takes the grant id of a grant the read holds over the pair (a revoked one, where none is "
        "active), so the put stands that grant in active again",
        [("grant", ALLOC,
          f"((((match_) (((hydra.core.lib.lists.find) (fun (t : {G}) => ((hydra.core.lib.logic.and) {SUBJ_EQ}) "
          f"{SCOPE_EQ})) ((fun r_ => (read_grants) (r_)) (reads)))) {ALLOC}) (fun (r : {G}) => "
          "(fun r_ => (grant_grantId) (r_)) (r)))", 1)]),
    "grant-rounds-up": (
        "[Grant] stamps the grant instant a tick after now (State 4)",
        "Grant's new grant carries the injected now with a digit appended, an instant after it",
        [("grant", NOW, f'(String.append {NOW} "1"%string)', 1)]),
    "grant-fails-after-write": (
        "[Grant]'s write lands and the call answers storage-failure (Execution Contract Read 4)",
        "not planted: storage-failure is the runtime's answer where the commit fails, after the printed call "
        "answers; the printed code holds no failure to plant in",
        []),
    "grant-guard-outside-transaction": (
        "[Grant] reads whether the pair is held on the call's arrival, not inside its transaction, so two calls "
        "record two grants (Grant concurrency 1, Execution Contract Database 2)",
        "not planted: the printed call is given the read its transaction makes (Execution Contract Database 2, Grant "
        "concurrency 3 and 4); two calls interleaved are no one call",
        []),
    # [Revoke]
    "revoke-id-unmatched": (
        "[Revoke]'s lookup drops its grant id filter, so it withdraws whichever active grant it finds (Identity 1)",
        "Revoke's lookup finds the first active grant, whatever its id",
        [("revoke", "((hydra.core.lib.equality.equal) ((fun r_ => (grant_grantId) (r_)) (r))) (grantId)",
          "((hydra.core.lib.equality.equal) ((fun r_ => (grant_status) (r_)) (r))) ((grace.permissions.GrantState_Active) (tt))", 1)]),
    "revoke-fields-dropped": (
        "[Revoke] writes its patch, the status and the revocation instant, as the whole record, so the subject and "
        "the scope are gone (State 2)",
        "Revoke's changed grant carries a blank subject reference and action scope",
        [("revoke", "((fun r_ => (grant_subjectRef) (r_)) (grant))", '(""%string)', 1),
         ("revoke", "((fun r_ => (grant_actionScope) (r_)) (grant))", '(""%string)', 1)]),
    "revoke-restamps-grant": (
        "[Revoke] stamps the grant instant from now too (Invariant 1.1)",
        "Revoke's changed grant carries the injected now as its grant instant",
        [("revoke", "((fun r_ => (grant_grantedAt) (r_)) (grant))", NOW, 1)]),
    "revoke-restamps-grant-tla": (
        "the TLA+ twin of revoke-restamps-grant: [Revoke] restamps the grant instant (Invariant 1.1)",
        "as revoke-restamps-grant",
        [("revoke", "((fun r_ => (grant_grantedAt) (r_)) (grant))", NOW, 1)]),
    "revoke-stamps-grant-instant": (
        "[Revoke] copies the grant instant into the revocation instant instead of stamping now (State 5)",
        "Revoke's changed grant carries its grant instant as its revocation instant",
        [("revoke", REVOKED_AT, "((Some) ((fun r_ => (grant_grantedAt) (r_)) (grant)))", 1)]),
    "revoke-unstamped": (
        "[Revoke] stamps no revocation instant (State 5, State 3)",
        "Revoke's changed grant carries no revocation instant",
        [("revoke", REVOKED_AT, "(None)", 1)]),
    "revoke-backdated": (
        "[Revoke] stamps an instant before now, so a revocation can predate its grant (State 5, Invariant 9.1)",
        'Revoke\'s changed grant carries the revocation instant "0", the earliest the pool holds',
        [("revoke", REVOKED_AT, '((Some) ("0"%string))', 1)]),
    "revoke-rounds-up": (
        "[Revoke] stamps the revocation instant a tick after now (State 5)",
        "Revoke's changed grant carries the injected now with a digit appended",
        [("revoke", REVOKED_AT, f'((Some) (String.append {NOW} "1"%string))', 1)]),
    "revoke-reissues-id": (
        "[Revoke] writes the revoked grant under a fresh id (Invariant 4.2)",
        "Revoke's changed grant carries the id the host allocated for the call",
        [("revoke", "((fun r_ => (grant_grantId) (r_)) (grant)) in", f"{ALLOC} in", 1)]),
    "revoke-acknowledges-only": (
        "[Revoke] answers ok and writes nothing (Operation 11, State 5)",
        "Revoke writes nothing",
        [("revoke", REVOKE_WRITE, "(nil)", 1)]),
    "revoke-deletes": (
        "[Revoke] deletes the grant record instead of standing it in revoked (Invariant 10.1)",
        "Revoke takes the grant out",
        [("revoke", REVOKE_WRITE,
          "((cons) ((grace.permissions_seam.Write_TakeOut) ((fun r_ => (grant_grantId) (r_)) (grant))) (nil))", 1)]),
    "revoke-by-subject": (
        "[Revoke] withdraws every grant of the addressed grant's subject (Identity 8)",
        "Revoke writes every grant the read holds of the addressed grant's subject reference, each revoked",
        [("revoke", REVOKE_WRITE,
          f"(List.map (fun (r : {G}) => (grace.permissions_seam.Write_Record) {revoked('r')}) (List.filter (fun (r : {G}) "
          "=> String.eqb (grant_subjectRef r) (grant_subjectRef grant)) (read_grants reads)))", 1)]),
    "revoke-idempotent": (
        "[Revoke] of a revoked grant answers ok, as an idempotent revoke would, instead of not-active (Operation 10)",
        "Revoke's not-active answers ok, writing nothing",
        [("revoke", "((inl) ((grace.permissions_seam.RevokeRejection_NotActive) (tt)))",
          '((inr) ((grace.permissions_seam.Build_RevokeOutcome) ("ok"%string) (nil)))', 1)]),
    "revoke-unknown-ok": (
        "[Revoke] of an id no grant carries answers ok, as an idempotent delete would, instead of not-known "
        "(Operation 9)",
        "Revoke's not-known where the lookup finds no grant answers ok, writing nothing",
        [("revoke", "(((match_) (lookupGrant)) ((inl) ((grace.permissions_seam.RevokeRejection_NotKnown) (tt))))",
          '(((match_) (lookupGrant)) ((inr) ((grace.permissions_seam.Build_RevokeOutcome) ("ok"%string) (nil))))', 1)]),
    "revoke-fails-after-write": (
        "[Revoke]'s write lands and the call answers storage-failure, so a caller reading it as an active grant reads "
        "it wrong (Operation 15)",
        "not planted: storage-failure is the runtime's answer where the commit fails, after the printed call answers",
        []),
    "permissions-buggy": (
        "[Revoke] adds revoked to the grant's status and leaves active beside it (State 1, Invariant 8.1)",
        "not planted: a printed grant's status is one member of GrantState, never two",
        []),
    # [Permitted] (the TLA+ twins' [Check])
    "check-expires": (
        "[Permitted] withdraws a grant it reads as expired: the read writes (Operation 20, Non-goal 8)",
        "Permitted's permitted branch writes the matched grant, revoked",
        [("permitted", PERMITTED,
          f'("permitted"%string) ((cons) ((grace.permissions_seam.Write_Record) {revoked("thatGrant")}) (nil))', 1)]),
    "check-first-grant-only": (
        "[Permitted] reads only the first grant ever recorded over the pair, as a cache keyed by the pair would "
        "(Invariant 7.1)",
        "Permitted finds the first grant over the pair, of any status, and answers permitted only where it is active",
        [("permitted", f"((hydra.core.lib.logic.and) {STATUS_ACTIVE})", "((hydra.core.lib.logic.and) (true))", 1),
         ("permitted", PERMITTED,
          "(if hydra.core.lib.equality.equal (grant_status thatGrant) (grace.permissions.GrantState_Active tt) then "
          '"permitted"%string else "denied"%string) (nil)', 1)]),
    "check-ignores-scope": (
        "[Permitted] answers permitted for an active grant of the subject over any scope (Operation 17)",
        "Permitted's match reads no action scope",
        [("permitted", SCOPE_EQ, "(true)", 1)]),
    "check-ignores-subject": (
        "[Permitted] answers permitted for an active grant of the scope held by any subject (Operation 17)",
        "Permitted's match reads no subject reference",
        [("permitted", SUBJ_EQ, "(true)", 1)]),
    "check-ignores-status": (
        "[Permitted] answers permitted on a revoked grant (Operation 17, Invariant 3.2)",
        "Permitted's match reads no status",
        [("permitted", STATUS_ACTIVE, "(true)", 1)]),
    # [Read]
    "read-active-only": (
        "[Read] leaves revoked grants out (Operation 26)",
        "Read's filter takes the active grants alone",
        [("read", "(((hydra.core.lib.equality.equal) ((fun r_ => (grant_status) (r_)) (t))) "
                  "((grace.permissions.GrantState_Revoked) (tt)))", "(false)", 1)]),
    "read-purges-revoked": (
        "[Read] deletes the revoked grants it reads (Operation 28, Invariant 10.1)",
        "Read takes every revoked grant it reads out",
        [("read", "(reads))))) (nil))",
          f"(reads))))) (List.map (fun (r : {G}) => (grace.permissions_seam.Write_TakeOut) (grant_grantId r)) "
          f"(List.filter (fun (r : {G}) => hydra.core.lib.equality.equal (grant_status r) "
          "(grace.permissions.GrantState_Revoked tt)) (read_grants reads))))", 1)]),
}

TLA = {"check-expires", "check-first-grant-only", "check-ignores-scope", "check-ignores-status",
       "check-ignores-subject", "grant-fails-after-write", "grant-guard-outside-transaction", "grant-held-fresh-id",
       "grant-held-records", "grant-held-restamps", "grant-id-from-pair", "grant-id-unwritten", "grant-reactivates",
       "grant-refuses-covered", "grant-rounds-up", "read-active-only", "read-purges-revoked",
       "revoke-acknowledges-only", "revoke-backdated", "revoke-by-subject", "revoke-deletes",
       "revoke-fails-after-write", "revoke-idempotent", "revoke-reissues-id", "revoke-restamps-grant-tla",
       "revoke-rounds-up", "revoke-unknown-ok"}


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
