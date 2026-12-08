#!/usr/bin/env python3
"""Invitation's buggy twins, each planted in the code Hydra printed (unit `proof: generated checks for Invitation`).
library/atoms/models holds 17 twins of the old models: invitation-buggy-*.als (13, Alloy) and invitation-buggy*.tla
(4, TLA+, each with its TLC .cfg), each one planted fault the models were shown to catch, named in its header
(INJECTED DEFECT and BREAKS in an .als, the header of the .tla). Assignment's plants.py (demos/todo/assignment/proof/
checks/plants.py) for Invitation: each fault is planted in a copy of printed/grace/invitation_service.v, the one module
the statements are about, as the smallest edit that does what the twin does; one twin at a time, never in the proof
folder.

A twin whose fault the printed code cannot carry is listed with no edits and why: an expired status written to the
store by a sweep the clock drives (the printed status is one of InvitationState's four constructors, none of them
expired, and no printed call runs when a window closes). An already-resolved answer that names nothing is planted as
one naming pending, no stored terminal, since the printed refusal carries a status; one naming expired, as one naming
the status the invitation stands in, pending, where it reads lapsed. A twin not planted here is planted in the
generated time model instead, where it can be (tools/grace/alloy_time.py --plant; run-alloy-time.sh).

    python3 plants.py list
    python3 plants.py plant <twin> <invitation_service.v in> <invitation_service.v out>

An edit names the action's Definition it lands in, the text, and how often it occurs there; a plant whose text is
not found that often stops. An edit whose text is `IF:<then>` drops a test: the condition of each printed `ifElse` whose
then-branch begins with <then> (a balanced group) is replaced by `(false)`, so the call goes on as though it held not.
"""
from __future__ import annotations

import re
import sys

NOW = "((fun r_ => (read_now) (r_)) (reads))"
OF = "((fun r_ => (invitation_{}) (r_)) ({}))"
STATE = "((grace.invitation.InvitationState_{}) (tt))"
INV = "invitation"
RESOLVING = ("accept", "decline", "revoke")
REJ = {"accept": "AcceptRejection", "decline": "DeclineRejection", "revoke": "RevokeRejection"}
EXPIRED = "((inl) ((grace.invitation_seam.{}_Expired) (tt)))"
NAMED = "_AlreadyResolved) " + OF.format("status", INV)
LOOKUP = ("((hydra.core.lib.equality.equal) ((fun r_ => (invitation_tokenDigest) (r_)) (r))) "
          "((fun r_ => (read_tokenDigest) (r_)) (reads))")
NORM = "((fun r_ => (runtime_normalize) (r_)) (rt))"
PLUS = f"(((fun r_ => (runtime_instantPlusSeconds) (r_)) (rt)) {NOW}) (lifespanTaken)"
BLANK_INT = "(((fun r_ => (runtime_isBlankInt) (r_)) (rt)) (lifespan))"

# twin: (its fault, how it is planted or why it is not, [(action, old, new, times)])
PLANTS: dict[str, tuple[str, str, list]] = {
    "accept-unstamped": (
        "[Accept] records no acceptance instant (Operation 29; breaks State 3)",
        "Accept writes the invitation with no acceptance instant",
        [("accept", f"((Some) (acceptingIdentityRef)) ((Some) {NOW})", "((Some) (acceptingIdentityRef)) (None)", 1)]),
    "accept-unstood": (
        "[Accept] records the accepting identity and the acceptance instant but leaves the status pending (Operation 28; "
        "breaks State 6, Invariant 2.2)",
        "Accept writes the invitation in the status it found",
        [("accept", f"{STATE.format('Accepted')} ((Some) (acceptingIdentityRef))",
          f"{OF.format('status', INV)} ((Some) (acceptingIdentityRef))", 1)]),
    "bare-resolved": (
        "an already-resolved answer names no stored terminal (Operation 17; breaks Invariant 6.1, deleted to Operation "
        "16 to 18)",
        "the three resolving writes answer already-resolved naming pending, no stored terminal",
        [(a, NAMED, f"_AlreadyResolved) {STATE.format('Pending')}", 1) for a in RESOLVING]),
    "blank-identity": (
        "[Accept] admits a blank accepting identity reference (Operation 23; breaks Invariant 3.1)",
        "Accept's blank test of the accepting identity reference is false",
        [("accept", "(((fun r_ => (runtime_isBlank) (r_)) (rt)) (acceptingIdentityRef))", "(false)", 1)]),
    "blank-reason": (
        "[Revoke] admits a blank reason (Operation 25; breaks Invariant 8.2)",
        "Revoke's blank test of the reason is false",
        [("revoke", "(((fun r_ => (runtime_isBlank) (r_)) (rt)) (reason))", "(false)", 1)]),
    "blank-revoker": (
        "[Revoke] admits a blank revoked by reference (Operation 24; breaks Invariant 8.1)",
        "Revoke's blank test of the revoked by reference is false",
        [("revoke", "(((fun r_ => (runtime_isBlank) (r_)) (rt)) (revokedByRef))", "(false)", 1)]),
    "decline-unstamped": (
        "[Decline] records no declination instant (Operation 31; breaks State 4)",
        "Decline writes the invitation with no declination instant",
        [("decline", f"((Some) {NOW}) {OF.format('revokedAt', INV)}", f"(None) {OF.format('revokedAt', INV)}", 1)]),
    "lapse-as-resolved": (
        "a resolving write on a lapsed invitation answers already-resolved naming expired (Operation 18, 20; breaks "
        "Invariant 6.1, 6.2, deleted to Operation 16 to 20)",
        "the three resolving writes answer a lapsed invitation already-resolved, naming the status it stands in",
        [(a, EXPIRED.format(REJ[a]), f"((inl) ((grace.invitation_seam.{REJ[a]}{NAMED}))", 1) for a in RESOLVING]),
    "lapsed-admitted": (
        "a resolving write does not read the window, so a lapsed invitation is resolved like a live one (Operation 20; "
        "breaks Invariant 6.2, deleted to Operation 20)",
        "the three resolving writes' window test is false",
        [(a, f"IF:{EXPIRED.format(REJ[a])}", "(false)", 1) for a in RESOLVING]),
    "no-default-admitted": (
        "[Initiate] admits a call carrying no lifespan on a deployment that declares no default, so the invitation "
        "records no expiry instant (Operation 4, 12, the deleted Operation 5; breaks Invariant 9.1)",
        "Initiate records a blank expiry instant where the call carries no lifespan",
        [("initiate", f"({PLUS})", f"((((hydra.core.lib.logic.ifElse) {BLANK_INT}) (\"\"%string)) ({PLUS}))", 1)]),
    "re-resolved": (
        "a resolving write is not refused on an invitation in a stored terminal, so a second resolution is written "
        "beside the first (Operation 16; breaks Invariant 2.2, 5.1)",
        "the three resolving writes' stored-terminal test is false",
        [(a, f"IF:((inl) ((grace.invitation_seam.{REJ[a]}_AlreadyResolved)", "(false)", 1) for a in RESOLVING]),
    "revoke-unstamped": (
        "[Revoke] records no revocation instant (Operation 33; breaks Invariant 8.3)",
        "Revoke writes the invitation with no revocation instant",
        [("revoke", f"((Some) {NOW}) ((Some) (revokedByRef))", "(None) ((Some) (revokedByRef))", 1)]),
    "token-folded": (
        "a resolving write looks the token up normalized, so two tokens that differ only as a normalizer would erase "
        "name one invitation (Identity 9; breaks Invariant 11.1)",
        "the three resolving writes look the invitation up by the normalized digest",
        [(a, LOOKUP, f"((hydra.core.lib.equality.equal) ({NORM} ((fun r_ => (invitation_tokenDigest) (r_)) (r)))) "
                     f"({NORM} ((fun r_ => (read_tokenDigest) (r_)) (reads)))", 1) for a in RESOLVING]),
    "derivation": (
        "the effective status never derives expired: a lapsed pending invitation reads pending (Term effective status, "
        "Operation 42)",
        "Read answers pending where the effective status is expired",
        [("read", '("expired"%string)', '("pending"%string)', 1)]),
    "stored-expiry": (
        "a sweep writes expired into the stored status of a pending invitation once its window closes (State 7; "
        "Invariant 12.1)",
        "not planted: the printed status is one of InvitationState's four constructors, none of them expired, and no "
        "printed call runs when a window closes (the time model plants it)",
        []),
    "terminal-lapse": (
        "the window reading drops the status, so an accepted, declined or revoked invitation reads expired once its "
        "window closes (Term lapsed, Term effective status, Operation 42)",
        "Read's window reading leaves out that the invitation stands in pending",
        [("read", "((hydra.core.lib.logic.and) (((hydra.core.lib.equality.equal) ((fun r_ => (invitation_status) (r_)) "
                  "(t))) ((grace.invitation.InvitationState_Pending) (tt)))) ((hydra.core.lib.logic.not)",
          "((hydra.core.lib.logic.and) (true)) ((hydra.core.lib.logic.not)", 1)]),
    "buggy": (
        "[Accept] drops the pending guard, so an already-resolved invitation is accepted again (Operation 16; breaks "
        "Invariant 2.1)",
        "Accept's stored-terminal test is false",
        [("accept", "IF:((inl) ((grace.invitation_seam.AcceptRejection_AlreadyResolved)", "(false)", 1)]),
}

TLA = {"derivation", "stored-expiry", "terminal-lapse", "buggy"}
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


def plant(twin: str, text: str) -> str:
    _, _, edits = PLANTS[twin]
    for action, old, new, times in edits:
        body = definitions(text)[action]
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
