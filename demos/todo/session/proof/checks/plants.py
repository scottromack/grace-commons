#!/usr/bin/env python3
"""Session's buggy twins, each planted in the code Hydra printed (unit `proof: generated checks for Session`).
library/atoms/models holds 31 twins of the old models: session-buggy-*.als (17, Alloy) and session-buggy-*.tla (14,
TLA+, each with its TLC .cfg), each one planted fault the models were shown to catch, named in its header (INJECTED
DEFECT and BREAKS, and the line marked BUG). Permissions' plants.py (demos/todo/permissions/proof/checks/plants.py)
for Session: each fault is planted in a copy of printed/grace/session_service.v, the one module the statements are
about, as the smallest edit that does what the header says; one twin at a time, never in the proof folder.

A twin whose fault the printed code cannot carry is listed with no edits and why: a status the printed record cannot
hold (expired, or two at once), a field it has no place for (a lapse stamp), a fault of the host's or the instance's
(a token reallocated, a zero default admitted at start), or a step no action takes (a clock tick). Each of those is
planted in the generated time model instead, where it can be (tools/grace/alloy_time.py --plant; run-alloy-time.sh).

    python3 plants.py list
    python3 plants.py plant <twin> <session_service.v in> <session_service.v out>

An edit names the action's Definition it lands in, the text, and how often it occurs there; a plant whose text is
not found that often stops.
"""
from __future__ import annotations

import re
import sys

S = "grace.session.Session"
NOW = "((fun r_ => (read_now) (r_)) (reads))"
EXP = "((fun r_ => (session_expiresAt) (r_)) (session))"
KEY = "((fun r_ => (runtime_instantKey) (r_)) (rt))"
NOW_LT_EXP = f"(((hydra.core.lib.ordering.lt) ({KEY} {NOW})) ({KEY} {EXP}))"
EXP_LT_NOW = f"(((hydra.core.lib.ordering.lt) ({KEY} {EXP})) ({KEY} {NOW}))"
IS_ACTIVE = ("(((hydra.core.lib.equality.equal) ((fun r_ => (session_status) (r_)) (session))) "
             "((grace.session.SessionState_Active) (tt)))")
IS_REVOKED = ("(((hydra.core.lib.equality.equal) ((fun r_ => (session_status) (r_)) (session))) "
              "((grace.session.SessionState_Revoked) (tt)))")
LAPSED = f"(((hydra.core.lib.logic.and) {IS_ACTIVE}) ((hydra.core.lib.logic.not) {NOW_LT_EXP}))"
BLANK = "(((fun r_ => (runtime_isBlank) (r_)) (rt)) ({}))"
DIGEST_EQ = ("((hydra.core.lib.equality.equal) ((fun r_ => (session_sessionTokenDigest) (r_)) (r))) "
             "(sessionTokenDigest)")
ALLOC_DIGEST = "((fun r_ => (read_allocatedSessionTokenDigest) (r_)) (reads))"
ALLOC_ID = "((fun r_ => (read_allocatedSessionId) (r_)) (reads))"
TAKEN = ("let sessionDurationTaken := (((hydra.core.lib.logic.ifElse) (((fun r_ => (runtime_isBlankInt) (r_)) (rt)) "
         "(sessionDuration))) ((fun r_ => (runtime_defaultSessionDuration) (r_)) (rt))) (sessionDuration) in")
ISSUE_EXP = (f"((((fun r_ => (runtime_instantPlusSeconds) (r_)) (rt)) {NOW}) (sessionDurationTaken))")
ISSUE_TAIL = "((grace.session.SessionState_Active) (tt)) (None) (None) (None) (None)"
REVOKED_STAMP = f"((grace.session.SessionState_Revoked) (tt)) ((Some) {NOW}) ((Some) (revokedByRef))"
REVOKE_WRITE = "((cons) ((grace.session_seam.Write_Record) (changedSession)) (nil))"
VALID_NIL = "(fun r_ => (session_expiresAt) (r_)) (session)))) (nil))"

# twin: (what the header says, how it is planted or why it is not, [(action, old, new, times)])
PLANTS: dict[str, tuple[str, str, list]] = {
    # [Issue]
    "issue-drops-issuer": (
        "[Issue] records the session with no issued by reference (State 2)",
        "Issue records a blank issued by reference",
        [("issue", "(principalRef) (credentialId) (issuedByRef) (", '(principalRef) (credentialId) (""%string) (', 1)]),
    "issue-ignores-duration": (
        "[Issue] always applies the default session duration, ignoring the one the call supplies (Operation 10)",
        "Issue takes the default whatever the call supplies",
        [("issue", TAKEN, "let sessionDurationTaken := (fun r_ => (runtime_defaultSessionDuration) (r_)) (rt) in", 1)]),
    "issue-issuer-unguarded": (
        "[Issue] records a session with a blank issued by reference (Operation 5's guard dropped)",
        "Issue's blank test of the issued by reference reads false",
        [("issue", BLANK.format("issuedByRef"), "(false)", 1)]),
    "issue-mints-token": (
        "[Issue] records a digest of its own choosing instead of the digest of the token the host allocated "
        "(Operation 58, Identity 3)",
        "Issue records the session id the host allocated as the digest",
        [("issue", f"(grace.session.Build_Session) {ALLOC_DIGEST}", f"(grace.session.Build_Session) {ALLOC_ID}", 1)]),
    "issue-no-default": (
        "[Issue] of a call supplying no session duration records a session that never expires, instead of applying "
        "the default (Operation 6)",
        "Issue's expiry instant, where the duration is blank, is the last instant (\"9\")",
        [("issue", ISSUE_EXP, "((((hydra.core.lib.logic.ifElse) (((fun r_ => (runtime_isBlankInt) (r_)) (rt)) "
                              f"(sessionDuration))) (\"9\"%string)) {ISSUE_EXP})", 1)]),
    "issue-principal-unguarded": (
        "[Issue] records a session with a blank principal reference (Operation 4's guard dropped)",
        "Issue's blank test of the principal reference reads false",
        [("issue", BLANK.format("principalRef"), "(false)", 1)]),
    "issue-schedules-revocation": (
        "[Issue] stamps the revocation instant at the expiry instant, a revocation scheduled at the deadline "
        "(Expiry 4, State 5)",
        "Issue records the expiry instant as the revocation instant",
        [("issue", ISSUE_TAIL, f"((grace.session.SessionState_Active) (tt)) ((Some) {ISSUE_EXP}) (None) (None) (None)", 1)]),
    "issue-zero-default": (
        "[Issue] admits a configured default session duration of zero (Operation 56)",
        "not planted: the default is the instance's, checked at its start (Operation 56, 65), not by the printed "
        "call, which reads it from the runtime",
        []),
    "issue-zero-window": (
        "[Issue] admits a supplied session duration of zero (Operation 8)",
        "Issue's test that the duration exceeds the zero duration admits zero",
        [("issue", "((hydra.core.lib.logic.not) (((hydra.core.lib.ordering.gt) (sessionDuration)) ((0)%Z)))",
          "(((hydra.core.lib.ordering.lt) (sessionDuration)) ((0)%Z))", 1)]),
    # [Revoke]
    "revoke-actor-unguarded": (
        "[Revoke] stands the session in revoked with a blank revoked by reference (Operation 25's guard dropped)",
        "Revoke's blank test of the revoked by reference reads false",
        [("revoke", BLANK.format("revokedByRef"), "(false)", 1)]),
    "revoke-adds-revoked": (
        "[Revoke] adds revoked beside the active status instead of replacing it (State 1)",
        "not planted: a printed session carries one status (SessionState, one of two members), so it cannot stand "
        "in both",
        []),
    "revoke-by-principal": (
        "[Revoke] finds the session by the principal the digest's session names, so a logout cancels another session "
        "of the same principal (Identity 1, Non-goal 14)",
        "Revoke's lookup finds the first session of the principal the digest's session carries",
        [("revoke", f"((hydra.core.lib.lists.find) (fun (r : {S}) => {DIGEST_EQ}))",
          f"((hydra.core.lib.lists.find) (fun (r : {S}) => match List.find (fun (q : {S}) => "
          f"hydra.core.lib.equality.equal (grace.session.session_sessionTokenDigest q) sessionTokenDigest) "
          f"(read_sessions reads) with Some q => hydra.core.lib.equality.equal (grace.session.session_principalRef r) "
          f"(grace.session.session_principalRef q) | None => false end))", 1)]),
    "revoke-keeps-active": (
        "[Revoke] stamps the revocation fields and leaves the session active (Operation 28; State 5 to 7)",
        "Revoke's written session stands in active",
        [("revoke", REVOKED_STAMP, f"((grace.session.SessionState_Active) (tt)) ((Some) {NOW}) ((Some) (revokedByRef))", 1)]),
    "revoke-reason-unguarded": (
        "[Revoke] stands the session in revoked with a blank reason (Operation 26's guard dropped)",
        "Revoke's blank test of the reason reads false",
        [("revoke", BLANK.format("reason"), "(false)", 1)]),
    "revoke-stamps-lapse": (
        "[Revoke] of a lapsed session also stamps the instant it lapsed, an expiry stamp beside the expiry instant "
        "(Invariant 12.2)",
        "not planted: a printed session has no field for a lapse instant (its one stored instant past issue is the "
        "revocation instant)",
        []),
    "revoke-stores-expired": (
        "[Revoke] of a lapsed session stores expired instead of revoked (Operation 28; Invariant 12.1)",
        "not planted: expired is no member of the printed stored status (SessionState: active, revoked)",
        []),
    "revoke-unstamped": (
        "[Revoke] stands the session in revoked with no revocation instant (State 4, Invariant 8.1)",
        "Revoke's written session carries no revocation instant",
        [("revoke", REVOKED_STAMP, "((grace.session.SessionState_Revoked) (tt)) (None) ((Some) (revokedByRef))", 1)]),
    "revoke-deletes": (
        "[Revoke] removes the session instead of standing it in revoked (Operation 28; State 11)",
        "Revoke takes the session out instead of writing it",
        [("revoke", REVOKE_WRITE, "((cons) ((grace.session_seam.Write_TakeOut) (sessionTokenDigest)) (nil))", 1)]),
    "revoke-refuses-lapsed": (
        "[Revoke] answers already-terminal for a lapsed session (Operation 27)",
        "Revoke's already-terminal test also holds of a lapsed session",
        [("revoke", f"(fun (session : {S}) => ((hydra.core.lib.equality.equal) ((fun r_ => (session_status) (r_)) "
                    "(session))) ((grace.session.SessionState_Revoked) (tt)))",
          f"(fun (session : {S}) => ((hydra.core.lib.logic.or) {IS_REVOKED}) ((hydra.core.lib.logic.not) "
          f"{NOW_LT_EXP}))", 1)]),
    "revoke-rotates-token": (
        "[Revoke] rotates the session's digest to a fresh one as it cancels it (Invariant 1.1, Identity 6)",
        "Revoke's written session carries the digest the host allocated, not its own",
        [("revoke", "let changedSession := (grace.session.Build_Session) ((fun r_ => (session_sessionTokenDigest) "
                    "(r_)) (session))",
          f"let changedSession := (grace.session.Build_Session) {ALLOC_DIGEST}", 1)]),
    "revoke-toggles": (
        "[Revoke] of a revoked session stands it in active again (Invariant 5.1, State 10)",
        "Revoke of a revoked session writes it back in active and answers revoked",
        [("revoke", "((inl) ((grace.session_seam.RevokeRejection_AlreadyTerminal) (tt)))",
          "((inr) ((grace.session_seam.Build_RevokeOutcome) (\"revoked\"%string) ((cons) "
          "((grace.session_seam.Write_Record) (match lookupSession with Some s => grace.session.Build_Session "
          "(grace.session.session_sessionTokenDigest s) (grace.session.session_sessionId s) "
          "(grace.session.session_principalRef s) (grace.session.session_credentialId s) "
          "(grace.session.session_issuedByRef s) (grace.session.session_issuedAt s) "
          "(grace.session.session_expiresAt s) (grace.session.SessionState_Active tt) None None None None "
          "| None => grace.session.Build_Session \"\" \"\" \"\" \"\" \"\" \"\" \"\" "
          "(grace.session.SessionState_Active tt) None None None None end)) (nil))))", 1)]),
    "host-recycles-token": (
        "the host reallocates a token whose digest a revoked or lapsed session carries (Invariant 7.2, Identity 5)",
        "not planted: the host allocates the token at the seam (Identity 3); the printed call records the digest it "
        "is given, so a recycled one is the read's, not the call's",
        []),
    "issue-upserts-principal": (
        "[Issue] of a principal already holding a session overwrites that session instead of recording a second "
        "(Concurrency 4, Operation 1, Non-goal 12)",
        "Issue records under the digest of the principal's first session, where one stands",
        [("issue", f"(grace.session.Build_Session) {ALLOC_DIGEST}",
          f"(grace.session.Build_Session) (match List.find (fun (q : {S}) => hydra.core.lib.equality.equal "
          "(grace.session.session_principalRef q) principalRef) (read_sessions reads) with Some q => "
          f"grace.session.session_sessionTokenDigest q | None => {ALLOC_DIGEST} end)", 1)]),
    # [Read]
    "read-materializes": (
        "[Read] writes each answered session's effective status into its record (Operation 39)",
        "Read writes every session it answers back, carrying its effective status",
        [("read", "(reads)))))) (nil))",
          f"(reads)))))) (List.map (fun (r : {S}) => grace.session_seam.Write_Record (grace.session.Build_Session "
          "(grace.session.session_sessionTokenDigest r) (grace.session.session_sessionId r) "
          "(grace.session.session_principalRef r) (grace.session.session_credentialId r) "
          "(grace.session.session_issuedByRef r) (grace.session.session_issuedAt r) "
          "(grace.session.session_expiresAt r) (grace.session.session_status r) (grace.session.session_revokedAt r) "
          "(grace.session.session_revokedByRef r) (grace.session.session_revocationReason r) "
          "(Some \"expired\"%string))) (read_sessions reads)))", 1)]),
    "read-stored-status": (
        "[Read] answers the stored status as the effective status, so a lapsed session reads active "
        "(Operation 38, Invariant 12.4)",
        "Read's effective status is the stored status alone",
        [("read", "(((hydra.core.lib.logic.and) (((hydra.core.lib.equality.equal) ((fun r_ => (session_status) "
                  "(r_)) (t))) ((grace.session.SessionState_Active) (tt)))) ((hydra.core.lib.logic.not) "
                  "(((hydra.core.lib.ordering.lt) (((fun r_ => (runtime_instantKey) (r_)) (rt)) ((fun r_ => "
                  "(read_now) (r_)) (reads)))) (((fun r_ => (runtime_instantKey) (r_)) (rt)) ((fun r_ => "
                  "(session_expiresAt) (r_)) (t)))))))", "(false))", 1)]),
    # a lapse
    "tick-expires": (
        "a clock tick writes expired into a lapsed session (Expiry 2, Invariant 12.3)",
        "not planted: no printed action is a tick; a lapse is derived at each read, and no call is made when the "
        "window closes",
        []),
    # [Validate]
    "validate-deadline-gap": (
        "[Validate] answers expired only once now is past the expiry instant, and valid only while short of it, "
        "so at the deadline no rule fires (Invariant 6.1)",
        "Validate at the deadline answers not-known (no rule's answer)",
        [("validate", f"((hydra.core.lib.logic.not) {NOW_LT_EXP})", EXP_LT_NOW, 1),
         ("validate", "((inr) ((grace.session_seam.Build_ValidateOutcome) ((grace.session_seam.ValidateAnswer_Valid)",
          f"((((hydra.core.lib.logic.ifElse) ((hydra.core.lib.equality.equal) ({KEY} {NOW}) ({KEY} {EXP}))) "
          "((inr) ((grace.session_seam.Build_ValidateOutcome) ((grace.session_seam.ValidateAnswer_Invalid) "
          "((grace.session_seam.ValidationFailure_NotKnown) (tt))) (nil)))) "
          "((inr) ((grace.session_seam.Build_ValidateOutcome) ((grace.session_seam.ValidateAnswer_Valid)", 1),
         ("validate", VALID_NIL + ")", VALID_NIL + "))", 1)]),
    "validate-ignores-status": (
        "[Validate] answers valid for a revoked session whose window is open (Invariant 4.1, 3.1)",
        "Validate's revoked test reads false",
        [("validate", f"(((hydra.core.lib.logic.ifElse) {IS_REVOKED})", "(((hydra.core.lib.logic.ifElse) (false))", 1),
         ("validate", LAPSED, f"((hydra.core.lib.logic.not) {NOW_LT_EXP})", 1)]),
    "validate-lapse-ignores-status": (
        "[Validate] tests the lapse before the stored status, so a revoked session past its deadline answers expired "
        "(Invariant 3.3)",
        "Validate's revoked test holds only where the window is still open, and its lapse test reads no status",
        [("validate", f"(((hydra.core.lib.logic.ifElse) {IS_REVOKED})",
          f"(((hydra.core.lib.logic.ifElse) (((hydra.core.lib.logic.and) {IS_REVOKED}) {NOW_LT_EXP}))", 1),
         ("validate", LAPSED, f"((hydra.core.lib.logic.not) {NOW_LT_EXP})", 1)]),
    "validate-slides": (
        "[Validate] of a valid session moves its expiry instant forward, a sliding window (Invariant 2.1, "
        "Operation 20)",
        "Validate's valid answer writes the session with its expiry instant moved by the default duration",
        [("validate", VALID_NIL,
          "(fun r_ => (session_expiresAt) (r_)) (session)))) ((cons) (grace.session_seam.Write_Record "
          "(grace.session.Build_Session (grace.session.session_sessionTokenDigest session) "
          "(grace.session.session_sessionId session) (grace.session.session_principalRef session) "
          "(grace.session.session_credentialId session) (grace.session.session_issuedByRef session) "
          "(grace.session.session_issuedAt session) (runtime_instantPlusSeconds rt "
          "(read_now reads) (runtime_defaultSessionDuration rt)) (grace.session.session_status session) "
          "(grace.session.session_revokedAt session) (grace.session.session_revokedByRef session) "
          "(grace.session.session_revocationReason session) (grace.session.session_effectiveStatus session))) (nil)))", 1)]),
    "validate-strict-deadline": (
        "[Validate] answers valid at the deadline instant, the window closing only past it (Invariant 11.1)",
        "Validate's lapse test holds only once now is past the expiry instant",
        [("validate", f"((hydra.core.lib.logic.not) {NOW_LT_EXP})", EXP_LT_NOW, 1)]),
}

TLA = {"host-recycles-token", "issue-upserts-principal", "read-materializes", "read-stored-status", "revoke-deletes",
       "revoke-refuses-lapsed", "revoke-rotates-token", "revoke-toggles", "tick-expires", "validate-deadline-gap",
       "validate-ignores-status", "validate-lapse-ignores-status", "validate-slides", "validate-strict-deadline"}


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
