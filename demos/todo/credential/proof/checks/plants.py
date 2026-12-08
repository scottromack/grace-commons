#!/usr/bin/env python3
"""Credential's buggy twins, each planted in the code Hydra printed (unit `proof: generated checks for Credential`).
library/atoms/models holds 19 twins of the old models: credential-buggy-*.als (13, Alloy) and credential-buggy*.tla (6,
TLA+, each with its TLC .cfg), each one planted fault the models were shown to catch, named in its header (INJECTED
DEFECT and BREAKS in an .als, the line after BUGGY TWIN in a .tla). Actor Identity's plants.py
(demos/todo/actor-identity/proof/checks/plants.py) for Credential: each fault is planted in a copy of
printed/grace/credential_service.v, the one module the statements are about, as the smallest edit that does what the
header says; one twin at a time, never in the proof folder.

A twin whose fault the printed code cannot carry is listed with no edits and why: a field the printed record has no
place for (the material), two calls' commits against one read (the store's serialization, Execution Contract Database
2, which the runner holds and no printed function does), an action the page has none of (a sweep writing expired), or
an answer the printed Read does not give (the effective status). Each twin not planted here is planted in the generated
time model instead, where it can be (tools/grace/alloy_time.py --plant; run-alloy-time.sh).

    python3 plants.py list
    python3 plants.py plant <twin> <credential_service.v in> <credential_service.v out>

An edit names the action's Definition it lands in, the text, and how often it occurs there; a plant whose text is
not found that often stops.
"""
from __future__ import annotations

import re
import sys

C = "grace.credential.Credential"
BLANK = "(((fun r_ => (runtime_isBlank) (r_)) (rt)) ({}))"
NOW = "((fun r_ => (read_now) (r_)) (reads))"
ALLOC = "((fun r_ => (read_allocatedCredentialId) (r_)) (reads))"
OF = "((fun r_ => (credential_{}) (r_)) ({}))"
ACTIVE = ("((hydra.core.lib.equality.equal) ((fun r_ => (credential_status) (r_)) ({}))) "
          "((grace.credential.CredentialState_Active) (tt))")
LIVE = "(((match_) ((fun r_ => (credential_expiresAt) (r_)) ({}))) (true))"
SUCCESSOR = f"(grace.credential.Build_Credential) {ALLOC} {OF.format('principalRef', 'credential')} " \
            f"{OF.format('credentialType', 'credential')}"
WRITE_SUCCESSOR = "((cons) ((grace.credential_seam.Write_Record) (successorCredential)) (nil))"
STORE = ("not plantable: the commit of two calls against one read is the store's serialization (Execution Contract "
         "Database 2), which the runner holds; the printed function runs one call against one read")

# twin: (its fault, how it is planted or why it is not, [(action, old, new, times)])
PLANTS: dict[str, tuple[str, str, list]] = {
    "blank-reason": (
        "[Revoke] admits a blank reason (Operation 33 dropped; breaks Invariant 9.2)",
        "Revoke's blank-reason test reads false",
        [("revoke", BLANK.format("reason"), "(false)", 1)]),
    "blank-revoker": (
        "[Revoke] admits a blank revoked by reference (Operation 32 dropped; breaks Invariant 9.1)",
        "Revoke's blank-revoker test reads false",
        [("revoke", BLANK.format("revokedByRef"), "(false)", 1)]),
    "id-reused": (
        "[Rotate] records the successor under the prior's credential id, the prior's link naming the assigned id "
        "(Identity 2, 3; breaks Identity 5, Invariant 7.1)",
        "Rotate's successor carries the prior's credential id",
        [("rotate", SUCCESSOR, SUCCESSOR.replace(ALLOC, OF.format('credentialId', 'credential')), 1)]),
    "material-retained": (
        "[Register] keeps the credential material on the record beside the verifier (Operation 17 dropped; breaks "
        "State 9)",
        "not plantable: the printed credential has no field for the material (State 9 keeps it so by construction)", []),
    "revoke-rotated": (
        "[Revoke] reads only the window, not the stored status, so it stands a rotated credential revoked (Operation 29 "
        "cut to live; breaks Invariant 5.1)",
        "Revoke's already-terminal test reads the window alone",
        [("revoke", f"((hydra.core.lib.logic.and) ({ACTIVE.format('credential')})) (", "((hydra.core.lib.logic.and) "
          "(true)) (", 1)]),
    "revoke-unstamped": (
        "[Revoke] stands the credential revoked without writing its revocation instant (Operation 43's instant "
        "dropped; breaks Invariant 9.3)",
        "Revoke's changed credential keeps the revocation instant it had",
        [("revoke", f"((Some) {NOW})", OF.format("revokedAt", "credential"), 1)]),
    "revoke-unstood": (
        "[Revoke] writes the revocation record but leaves the status as it found it (Operation 42 dropped; breaks State "
        "5, Invariant 5.1)",
        "Revoke's changed credential keeps the status it had",
        [("revoke", "((grace.credential.CredentialState_Revoked) (tt))", OF.format("status", "credential"), 1)]),
    "rotation-unstamped": (
        "[Rotate] stands the prior rotated without writing its rotation instant (Operation 38 dropped; breaks State 3)",
        "Rotate's prior keeps the rotation instant it had",
        [("rotate", f"((Some) {NOW})", OF.format("rotatedAt", "credential"), 1)]),
    "successor-pair-unset": (
        "[Rotate] records the successor without copying the prior's principal reference and credential type "
        "(Operation 35's pair dropped; breaks Invariant 7.2)",
        "Rotate's successor carries the new material as its principal reference and credential type",
        [("rotate", SUCCESSOR, f"(grace.credential.Build_Credential) {ALLOC} (newCredentialMaterial) "
                               "(newCredentialMaterial)", 1)]),
    "successor-unrecorded": (
        "[Rotate] stands the prior rotated with its successor link but records no successor (Operation 35 dropped; "
        "breaks Invariant 7.1)",
        "Rotate writes the prior alone",
        [("rotate", WRITE_SUCCESSOR, "(nil)", 1)]),
    "verify-earliest": (
        "[Verify] checks against the candidate with the earliest registration instant (Operation 70 inverted; breaks "
        "Invariant 3.1)",
        "Verify's last reverse is taken out, so the first candidate is the earliest",
        [("verify", "((hydra.core.lib.lists.reverse) (((sortBy) (fun (o : grace.credential.Credential) => "
                    "((fun r_ => (runtime_instantKey)",
          "((fun (l_ : list grace.credential.Credential) => l_) (((sortBy) (fun (o : grace.credential.Credential) => "
          "((fun r_ => (runtime_instantKey)", 1)]),
    "verify-lapsed": (
        "[Verify] picks its candidates by the stored status alone, not the window reading, so it checks against a "
        "lapsed credential (the deleted Invariant 11.1's case; breaks Invariant 3.1)",
        "Verify's window test reads true",
        [("verify", LIVE.format("r"), "(((fun (_ : option string) (_ : bool) (_ : string -> bool) => true) "
                                      "((fun r_ => (credential_expiresAt) (r_)) (r))) (true))", 1)]),
    "verify-revoked": (
        "[Verify] picks its candidates by the window reading alone, not the stored status, so it checks against a "
        "revoked or rotated credential (the deleted Invariant 4.1's case; breaks Invariant 3.1)",
        "Verify's status test reads true",
        [("verify", f"({ACTIVE.format('r')})", "(true)", 1)]),
    "overdue": (
        "a call that lost the pair's section still commits, beside the register that took it (Execution Contract "
        "Database 2; breaks Invariant 2.1)",
        STORE, []),
    "rotate-race": (
        "[Rotate] does not refuse when another credential of the pair is effective-active at its reading (Operation 65 "
        "dropped; breaks Invariant 2.1)",
        "Rotate's other-effective-active test reads false",
        [("rotate", "((hydra.core.lib.optionals.isGiven) (((hydra.core.lib.lists.find) (fun (r : "
                    "grace.credential.Credential) => ((hydra.core.lib.logic.and) ((hydra.core.lib.logic.not) ",
          "((fun (_ : option grace.credential.Credential) => false) (((hydra.core.lib.lists.find) (fun (r : "
          "grace.credential.Credential) => ((hydra.core.lib.logic.and) ((hydra.core.lib.logic.not) ", 1)]),
    "stored-expiry": (
        "an expiry sweep writes expired into a lapsed credential's stored status (State 6, Invariant 12.1)",
        "not plantable: the page has no action that writes a lapse (Operation 50: no expire action), and the printed "
        "status has no expired member", []),
    "terminal-lapse": (
        "the window reading ignores the stored status, so a rotated or revoked credential past its deadline reads "
        "expired (Invariant 12.2, Term effective status)",
        "not plantable: the printed Read answers no effective status (ReadCredential carries the stored status alone; "
        "Operation 52 is unstated for it), and the printed window reading is read only beside the stored status", []),
    "toctou": (
        "a register or rotate checks and commits with no section held, so two calls both pass the uniqueness check "
        "(Execution Contract Database 2; breaks Invariant 2.1)",
        STORE, []),
    "buggy": (
        "[Rotate] stands the prior rotated without writing its successor link (credential-buggy.tla; breaks Invariant "
        "7.1)",
        "Rotate's prior keeps the successor credential id it had",
        [("rotate", f"((Some) {ALLOC})", OF.format("successorCredentialId", "credential"), 1)]),
}

TLA = {"overdue", "rotate-race", "stored-expiry", "terminal-lapse", "toctou", "buggy"}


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
