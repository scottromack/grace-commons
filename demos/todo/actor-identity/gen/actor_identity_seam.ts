// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/actor-identity.idd by tools/grace/lower_actions.py
 */

import type * as $type_actor_identity from "./actor_identity.js";

/**
 * Term credential check: held | failed | unavailable, read at the seam
 */
export type CredentialCheck = { readonly tag: "held" } | { readonly tag: "failed" } | { readonly tag: "unavailable" };


/**
 * Term proof check: held | failed | unavailable, read at the seam
 */
export type ProofCheck = { readonly tag: "held" } | { readonly tag: "failed" } | { readonly tag: "unavailable" };


/**
 * Term registry answer: material | unknown-actor | unreachable, read at the seam
 */
export type RegistryAnswer = { readonly tag: "material" } | { readonly tag: "unknownActor" } | { readonly tag: "unreachable" };


/**
 * The shared runtime pieces, written once per target (lowering-task.md)
 */
export interface Runtime {
  /**
   * GRACE-lang Term blank: absent, empty, or White_Space only
   */
  readonly isBlank: ((...args: any[]) => any);
  /**
   * Execution Contract Input 1: not well-formed text for its kind
   */
  readonly isMalformed: ((...args: any[]) => any);
  /**
   * the description policy (Term description): trim, then normal form C
   */
  readonly normalize: ((...args: any[]) => any);
  /**
   * Term string cap
   */
  readonly stringCap: number;
  /**
   * an instant as a key whose text order is time order (Execution Contract Logic confinement 10; PRECEDES)
   */
  readonly instantKey: ((...args: any[]) => any);
  /**
   * an instant less a duration, the declared arithmetic (now - d)
   */
  readonly instantMinus: ((...args: any[]) => any);
}


/**
 * What the transaction read and the host injected for one call
 */
export interface Read {
  /**
   * Term now: the deployment's clock reading at the call, injected (Logic confinement 11)
   */
  readonly now: string;
  /**
   * Identity 2: the attestation id the host allocates at the seam
   */
  readonly allocatedAttestationId: string;
  /**
   * the actor id the host allocates at the seam
   */
  readonly allocatedActorId: string;
  /**
   * the records the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly attestations: ReadonlyArray<$type_actor_identity.Attestation>;
  /**
   * Term proof: the proof the app supplies at the seam
   */
  readonly proof: string;
  /**
   * Term credential check: what the host reads at the seam for the call
   */
  readonly credentialCheck: CredentialCheck;
  /**
   * Term proof check: what the host reads at the seam for the call
   */
  readonly proofCheck: ProofCheck;
  /**
   * Term registry answer: what the host reads at the seam for the call
   */
  readonly registryAnswer: RegistryAnswer;
  /**
   * Term revocation status: the instant from which it names the thing revoked (the effective instant the mechanism supplies), none where it names nothing so or supplies no such instant
   */
  readonly revocationStatusRevokedFrom: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  /**
   * the actors the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly actors: ReadonlyArray<$type_actor_identity.Actor>;
}


/**
 * What the journal need is handed for one admitted call; the attestation events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly attestation: $type_actor_identity.Attestation;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out
 */
export type Write = { readonly tag: "record"; readonly value: $type_actor_identity.Attestation } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: string } | { readonly tag: "actor"; readonly value: $type_actor_identity.Actor };


/**
 * The refusals Attest's guards answer, in its refuses line's order
 */
export type AttestRejection = { readonly tag: "invalidRequest" } | { readonly tag: "registryUnavailable" } | { readonly tag: "mechanismUnavailable" } | { readonly tag: "invalidCredential" };


/**
 * What Attest answers when admitted (attestation id), and the writes it asks of the transaction
 */
export interface AttestOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * Term verification failure
 */
export type VerificationFailure = { readonly tag: "proofInvalid" } | { readonly tag: "actorUnknownInRegistry" } | { readonly tag: "registryUnavailable" } | { readonly tag: "mechanismUnavailable" };


/**
 * What Verify answers: verified | failed-verification(verification failure) | not-known
 */
export type VerifyAnswer = { readonly tag: "verified" } | { readonly tag: "failedVerification"; readonly value: VerificationFailure } | { readonly tag: "notKnown" };


/**
 * What Verify answers when admitted (verified), and the writes it asks of the transaction
 */
export interface VerifyOutcome {
  readonly answer: VerifyAnswer;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Read answers when admitted (every attestation), and the writes it asks of the transaction
 */
export interface ReadOutcome {
  readonly answer: ReadonlyArray<$type_actor_identity.Attestation>;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Mint Actor Id's guards answer, in its refuses line's order
 */
export type MintActorIdRejection = { readonly tag: "invalidRequest" } | { readonly tag: "storageFailure" };


/**
 * What Mint Actor Id answers when admitted (actor id), and the writes it asks of the transaction
 */
export interface MintActorIdOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Read Actor's guards answer, in its refuses line's order
 */
export type ReadActorRejection = { readonly tag: "notKnown" };


/**
 * What Read Actor answers when admitted (actor), and the writes it asks of the transaction
 */
export interface ReadActorOutcome {
  readonly answer: $type_actor_identity.Actor;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Read Attestation answers: attestation or none
 */
export type ReadAttestationAnswer = { readonly tag: "attestation"; readonly value: $type_actor_identity.Attestation } | { readonly tag: "none" };


/**
 * What Read Attestation answers when admitted (attestation), and the writes it asks of the transaction
 */
export interface ReadAttestationOutcome {
  readonly answer: ReadAttestationAnswer;
  readonly writes: ReadonlyArray<Write>;
}

