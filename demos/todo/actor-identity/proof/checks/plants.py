#!/usr/bin/env python3
"""Actor Identity's buggy twins, each planted in the code Hydra printed (unit `proof: generated checks for Actor
Identity`). library/atoms/models holds 36 twins of the old models: actor-identity-buggy-*.als (16, Alloy) and
actor-identity-buggy-*.tla (20, TLA+, each with its TLC .cfg), each one planted fault the models were shown to catch,
named in its header (INJECTED DEFECT and BREAKS). Session's plants.py (demos/todo/session/proof/checks/plants.py) for
Actor Identity: each fault is planted in a copy of printed/grace/actor_identity_service.v, the one module the
statements are about, as the smallest edit that does what the header says; one twin at a time, never in the proof
folder.

A twin whose fault the printed code cannot carry is listed with no edits and why: a field the printed record has no
place for (the credential, the registry's material), an input the printed call does not take (an instant from the
business caller), a fault of the host's (an attestation id reallocated), or a fault inside the proof check, which the
credential mechanism computes at the seam and the printed code reads as one value (Term proof check, Term
cryptographic material). Where a fault stores something the printed record has no field for (a verdict, revoked), the
plant writes the record, which is the write the page forbids. Each twin not planted here is planted in the generated
time model instead, where it can be (tools/grace/alloy_time.py --plant; run-alloy-time.sh).

    python3 plants.py list
    python3 plants.py plant <twin> <actor_identity_service.v in> <actor_identity_service.v out>

An edit names the action's Definition it lands in, the text, and how often it occurs there; a plant whose text is
not found that often stops.
"""
from __future__ import annotations

import re
import sys

NS = "grace.actor_identity_seam"
BLANK = "(((fun r_ => (runtime_isBlank) (r_)) (rt)) ({}))"
CAP = ("(((hydra.core.lib.ordering.gt) ((hydra.core.lib.strings.length) ({}))) "
       "((fun r_ => (runtime_stringCap) (r_)) (rt)))")
RA = ("(((hydra.core.lib.equality.equal) ((fun r_ => (read_registryAnswer) (r_)) (reads))) "
      f"(({NS}.RegistryAnswer_{{}}) (tt)))")
CC = ("(((hydra.core.lib.equality.equal) ((fun r_ => (read_credentialCheck) (r_)) (reads))) "
      f"(({NS}.CredentialCheck_{{}}) (tt)))")
PC = ("(((hydra.core.lib.equality.equal) ((fun r_ => (read_proofCheck) (r_)) (reads))) "
      f"(({NS}.ProofCheck_{{}}) (tt)))")
PROOF = "((fun r_ => (read_proof) (r_)) (reads))"
NOW = "((fun r_ => (read_now) (r_)) (reads))"
ALLOC = "((fun r_ => (read_allocatedAttestationId) (r_)) (reads))"
ATTS = "((fun r_ => (read_attestations) (r_)) (reads))"
BUILD = f"(grace.actor_identity.Build_Attestation) (actionRef) (actorRef) {PROOF} {NOW} {ALLOC}"
REVOKED_FROM = "((fun r_ => (read_revocationStatusRevokedFrom) (r_)) (reads))"
FAIL = f"(({NS}.VerifyAnswer_FailedVerification) (({NS}.VerificationFailure_{{}}) (tt)))"


def found_by(field: str, value: str, then: str, otherwise: str) -> str:
    """The first attestation the read holds whose field is the value: `then` of it (a), else `otherwise`."""
    return (f"((((match_) (((hydra.core.lib.lists.find) (fun (r : grace.actor_identity.Attestation) => "
            f"((hydra.core.lib.equality.equal) ((fun r_ => (attestation_{field}) (r_)) (r))) ({value}))) {ATTS})) "
            f"{otherwise}) (fun (a : grace.actor_identity.Attestation) => {then}))")


def upsert(field: str, value: str) -> tuple[str, str, str, int]:
    """[Attest] writes under the id of the attestation carrying the call's value: a second attest writes over the first."""
    return ("attest", f"{NOW} {ALLOC}",
            f"{NOW} " + found_by(field, value, "(fun r_ => (attestation_attestationId) (r_)) (a)", ALLOC), 1)


SUPERSEDED = ("(List.existsb (fun (r : grace.actor_identity.Attestation) => andb (String.eqb "
              "(grace.actor_identity.attestation_actionRef r) (grace.actor_identity.attestation_actionRef attestation)) "
              "(andb (String.eqb (grace.actor_identity.attestation_actorRef r) "
              "(grace.actor_identity.attestation_actorRef attestation)) (hydra.core.lib.ordering.lt "
              "(runtime_instantKey rt (grace.actor_identity.attestation_attestedAt attestation)) "
              "(runtime_instantKey rt (grace.actor_identity.attestation_attestedAt r))))) (read_attestations reads))")

SEAM = ("the proof check is the credential mechanism's, computed at the seam (Term proof check, Term cryptographic "
        "material): the printed Verify reads it as one value and holds no material, era or revocation status to get wrong")

# twin: (what the header says, how it is planted or why it is not, [(action, old, new, times)])
PLANTS: dict[str, tuple[str, str, list]] = {
    # [Attest], the Alloy twins
    "attest-action-unguarded": (
        "[Attest] admits a blank action reference (Operation 6 dropped)",
        "Attest's blank test of the action reference reads false",
        [("attest", BLANK.format("actionRef"), "(false)", 1)]),
    "attest-actor-unguarded": (
        "[Attest] admits a blank actor reference (Operation 7 dropped)",
        "Attest's blank test of the actor reference reads false",
        [("attest", BLANK.format("actorRef"), "(false)", 1)]),
    "attest-caches-material": (
        "[Attest] caches the current material the registry answer carried on the attestation (State 7)",
        "not plantable: the printed attestation has no field for the registry's material, and the printed call reads "
        "none (the registry answer is one of three members)",
        []),
    "attest-cap-unchecked": (
        "[Attest] admits a string input over the string cap (Operation 37 dropped)",
        "Attest's three cap tests read false",
        [("attest", CAP.format(x), "(false)", 1) for x in ("actionRef", "actorRef", "credential")]),
    "attest-check-ignored": (
        "[Attest] records although the credential check failed against the current material (Operation 9 dropped)",
        "Attest's test of a failed credential check reads false",
        [("attest", CC.format("Failed"), "(false)", 1)]),
    "attest-credential-unguarded": (
        "[Attest] admits a blank credential (Operation 8 dropped)",
        "Attest's blank test of the credential reads false",
        [("attest", BLANK.format("credential"), "(false)", 1)]),
    "attest-drops-instant": (
        "[Attest] records no attestation instant (Operation 3 dropped)",
        "Attest records a blank attestation instant",
        [("attest", f"{PROOF} {NOW} {ALLOC}", f'{PROOF} (""%string) {ALLOC}', 1)]),
    "attest-mints-id": (
        "the transition mints an attestation id of its own instead of recording the one the host allocated "
        "(Identity 2, Identity 4)",
        "Attest records the action reference as the attestation id",
        [("attest", f"{NOW} {ALLOC}", f"{NOW} (actionRef)", 1)]),
    "attest-parks-unavailable": (
        "[Attest], when the mechanism supplies no credential check, records the attestation in a pending state "
        "instead of refusing (Operation 40 dropped, State 1)",
        "Attest's test of an unavailable credential check reads false, so it records (the printed record has one "
        "state, so no pending one)",
        [("attest", CC.format("Unavailable"), "(false)", 1)]),
    "attest-registry-down-admitted": (
        "[Attest] records while the registry is unreachable (Operation 33 dropped)",
        "Attest's test of an unreachable registry reads false",
        [("attest", RA.format("Unreachable"), "(false)", 1)]),
    "attest-reuses-proof": (
        "[Attest] records a proof the actor made before, any proof by the actor, instead of the one the mechanism "
        "supplied for this call (Operation 1)",
        "Attest records the proof of the first attestation the read holds by the actor, where there is one",
        [("attest", BUILD, BUILD.replace(PROOF, found_by("actorRef", "actorRef",
                                                         "(fun r_ => (attestation_proof) (r_)) (a)", PROOF)), 1)]),
    "attest-revocation-ignored": (
        "[Attest] records although a revocation status names the credential revoked (Operation 36 dropped)",
        "Attest reads no revocation status",
        [("attest", REVOKED_FROM, "(None)", 1)]),
    "attest-stamps-caller-instant": (
        "[Attest] stamps the instant the business caller passed, where it passed one, instead of the injected now "
        "(Operation 3, Operation 26)",
        "not plantable: the printed attest takes no instant from the business caller (Operation 26 is kept by its "
        "signature: action reference, actor reference, credential)",
        []),
    "attest-stores-credential": (
        "[Attest] stores the credential beside the proof (State 4, Operation 5)",
        "not plantable: the printed attestation has no field for the credential, and no write carries one",
        []),
    "attest-swaps-refs": (
        "[Attest] records the actor reference as the action reference and the action reference as the actor "
        "reference (Operation 38, 39)",
        "Attest records the two references swapped",
        [("attest", "(grace.actor_identity.Build_Attestation) (actionRef) (actorRef)",
          "(grace.actor_identity.Build_Attestation) (actorRef) (actionRef)", 1)]),
    "attest-unknown-actor-admitted": (
        "[Attest] records where the registry holds no material for the actor (Operation 31 dropped)",
        "Attest's test of an unknown actor reads false",
        [("attest", RA.format("UnknownActor"), "(false)", 1)]),
    # [Attest], the TLA+ twins
    "attest-upserts-by-action": (
        "[Attest] identifies an attestation by its action reference: a second attest of an action writes over the "
        "first (Identity 6)",
        "Attest writes under the id of the attestation the read holds with the call's action reference",
        [upsert("actionRef", "actionRef")]),
    "attest-upserts-by-actor": (
        "[Attest] identifies an attestation by its actor reference: an actor's second attest writes over the first "
        "(Identity 7)",
        "Attest writes under the id of the attestation the read holds with the call's actor reference",
        [upsert("actorRef", "actorRef")]),
    "attest-upserts-by-instant": (
        "[Attest] identifies an attestation by its attestation instant: a second attest at one instant writes over "
        "the first (Identity 8)",
        "Attest writes under the id of the attestation the read holds stamped at now",
        [upsert("attestedAt", NOW)]),
    "host-recycles-id": (
        "the host allocates an attestation id an attestation already carries (Capability requirement 6)",
        "not plantable: the host allocates at the seam, outside the printed code",
        []),
    # [Read]
    "read-materializes-verdict": (
        "[Read] stores a verdict on every attestation it answers (Operation 29)",
        "Read writes every attestation it answers (the printed record has no field for a verdict)",
        [("read", f"{ATTS}))) (nil))",
          f"{ATTS}))) (((hydra.core.lib.lists.map) (fun (a : grace.actor_identity.Attestation) => "
          f"({NS}.Write_Record) (a))) {ATTS}))", 1)]),
    "read-skips-unknown-actor": (
        "[Read] leaves out the attestations whose actor the registry no longer knows (Operation 27)",
        "Read answers none where the registry answer at the call is unknown-actor (the printed Read is given one "
        "registry answer, not one per actor)",
        [("read", "(fun (t : grace.actor_identity.Attestation) => true)",
          f"(fun (t : grace.actor_identity.Attestation) => (hydra.core.lib.logic.not) {RA.format('UnknownActor')})", 1)]),
    # [Verify]
    "verify-current-only": (
        "[Verify] runs the proof check under the current material only, leaving out the historical material the "
        "registry keeps (Operation 19, 21, Registry view 3)",
        "not plantable: " + SEAM, []),
    "verify-drops-unknown-actor": (
        "[Verify] deletes an attestation whose actor the registry no longer knows (Invariant 9.1, State 6, "
        "Operation 20)",
        "Verify takes the attestation out where it answers actor-unknown-in-registry",
        [("verify", f"VerificationFailure_ActorUnknownInRegistry) (tt))) (nil))",
          f"VerificationFailure_ActorUnknownInRegistry) (tt))) ((cons) (({NS}.Write_TakeOut) (attestationId)) (nil)))",
          1)]),
    "verify-ignores-proof-check": (
        "[Verify] answers verified whenever the registry answers material, without the proof check (Operation 32)",
        "Verify's tests of the proof check read failed as false and held as true",
        [("verify", PC.format("Failed"), "(false)", 1), ("verify", PC.format("Held"), "(true)", 1)]),
    "verify-marks-revoked": (
        "[Verify] stores revoked on an attestation whose credential a revocation status names revoked (State 5, "
        "Operation 20)",
        "Verify writes the attestation where it answers proof-invalid (a revocation reaches the printed Verify only "
        "as a failed proof check; the printed record has no field for revoked)",
        [("verify", f"VerificationFailure_ProofInvalid) (tt))) (nil))",
          f"VerificationFailure_ProofInvalid) (tt))) ((cons) (({NS}.Write_Record) (attestation)) (nil)))", 1)]),
    "verify-no-instant-failed": (
        "[Verify]'s proof check reads a revocation status with no effective instant as failed, where Term proof "
        "check reads it as unavailable (Revocation status 5, Operation 41)",
        "not plantable: " + SEAM, []),
    "verify-outage-and-verified": (
        "[Verify] reads the proof as held whether or not the mechanism supplied a proof check, so an outage answers "
        "verified (Operation 14, 32)",
        "Verify answers verified where the proof check is unavailable",
        [("verify", f"(({NS}.VerifyAnswer_FailedVerification) (({NS}.VerificationFailure_MechanismUnavailable) (tt)))",
          f"(({NS}.VerifyAnswer_Verified) (tt))", 1)]),
    "verify-outage-invalid": (
        "[Verify] answers proof-invalid where the mechanism supplied no proof check (Operation 41)",
        "Verify answers proof-invalid where the proof check is unavailable",
        [("verify", FAIL.format("MechanismUnavailable"), FAIL.format("ProofInvalid"), 1)]),
    "verify-registry-down-unknown": (
        "[Verify] answers actor-unknown-in-registry while the registry is unreachable (Operation 17, Check 4.2)",
        "Verify answers actor-unknown-in-registry where the registry is unreachable",
        [("verify", FAIL.format("RegistryUnavailable"), FAIL.format("ActorUnknownInRegistry"), 1)]),
    "verify-revocation-as-of-now": (
        "[Verify]'s proof check reads a revocation status as of now, not as of attestation instant (Operation 42, "
        "Invariant 8.2)",
        "not plantable: " + SEAM, []),
    "verify-revocation-ignored": (
        "[Verify]'s proof check ignores a revocation status naming the credential revoked (Operation 18, Term proof "
        "check)",
        "not plantable: " + SEAM, []),
    "verify-revocation-ignores-instant": (
        "[Verify]'s proof check fails on any revocation status naming the credential revoked, whatever its effective "
        "instant (Operation 42, Invariant 8.2)",
        "not plantable: " + SEAM, []),
    "verify-superseded": (
        "[Verify] fails an attestation's proof check once a later attestation of the same action by the same actor "
        "is recorded, reading another attestation outside the verification set (Invariant 6.3)",
        "Verify answers proof-invalid where the read holds a later attestation of the same action and actor",
        [("verify", PC.format("Failed"), f"(((hydra.core.lib.logic.or) {PC.format('Failed')}) {SUPERSEDED})", 1)]),
    "verify-unknown-actor-invalid": (
        "[Verify] answers proof-invalid where the registry holds no material for the actor (Operation 16, Check 4.2)",
        "Verify answers proof-invalid where the registry answers unknown-actor",
        [("verify", FAIL.format("ActorUnknownInRegistry"), FAIL.format("ProofInvalid"), 1)]),
    "verify-unknown-id-failed": (
        "[Verify] of an id naming no attestation answers failed-verification(proof-invalid) instead of not-known "
        "(Operation 15)",
        "Verify's miss answers proof-invalid",
        [("verify", f"(({NS}.VerifyAnswer_NotKnown) (tt))", FAIL.format("ProofInvalid"), 1)]),
}

TLA = {"attest-upserts-by-action", "attest-upserts-by-actor", "attest-upserts-by-instant", "host-recycles-id",
       "read-materializes-verdict", "read-skips-unknown-actor", "verify-current-only", "verify-drops-unknown-actor",
       "verify-ignores-proof-check", "verify-marks-revoked", "verify-no-instant-failed", "verify-outage-and-verified",
       "verify-outage-invalid", "verify-registry-down-unknown", "verify-revocation-as-of-now",
       "verify-revocation-ignored", "verify-revocation-ignores-instant", "verify-superseded",
       "verify-unknown-actor-invalid", "verify-unknown-id-failed"}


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
