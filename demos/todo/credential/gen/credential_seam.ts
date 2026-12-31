// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/credential.idd by tools/grace/lower_actions.py
 */

import type * as $type_credential from "./credential.js";

/**
 * Term filter: a [Filter], opaque to the atom; its shape and its tests are the runtime's
 */
export interface Filter {}


/**
 * Term derivation function: no function | refused | derived, read at the seam
 */
export type DerivationFunction = { readonly tag: "noFunction" } | { readonly tag: "refused" } | { readonly tag: "derived" };


/**
 * Term check function: match | no match | refused, what the host's run answers
 */
export type CheckFunction = { readonly tag: "match" } | { readonly tag: "noMatch" } | { readonly tag: "refused" };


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
   * Term length bound
   */
  readonly lengthBound: number;
  /**
   * Term material bound
   */
  readonly materialBound: number;
  /**
   * Term default validity: the value the deployment declares for a credential type; none for a credential type it declares none for
   */
  readonly defaultValidityFor: ((...args: any[]) => any);
  /**
   * Term empty material: whether the value is one of them
   */
  readonly inEmptyMaterial: ((...args: any[]) => any);
  /**
   * Term filter: whether a credential matches the filter (each range holds both its ends, Execution Contract Query 2)
   */
  readonly credentialFilterMatches: ((...args: any[]) => any);
  /**
   * Term no expiry: the value a call carries as its expiry instant to ask for it
   */
  readonly noExpiry: string;
  /**
   * an instant as a key whose text order is time order (Execution Contract Logic confinement 10; PRECEDES)
   */
  readonly instantKey: ((...args: any[]) => any);
  /**
   * an instant less a duration, the declared arithmetic (now - d)
   */
  readonly instantMinus: ((...args: any[]) => any);
  /**
   * an instant and a whole number of seconds after it, the declared arithmetic (`(issued_at + session_duration)`)
   */
  readonly instantPlusSeconds: ((...args: any[]) => any);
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
   * Identity 2: the credential id the host allocates at the seam
   */
  readonly allocatedCredentialId: string;
  /**
   * the records the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly credentials: ReadonlyArray<$type_credential.Credential>;
  /**
   * Term derivation function: what the host reads at the seam for the call
   */
  readonly derivationFunction: DerivationFunction;
  /**
   * Term derivation function: the verifier it derived, where it answers derived
   */
  readonly derivedVerifier: string;
  /**
   * Term check function: the call's credential type's function on the call's input, which the host runs at the seam for the verifier the action names, given or absent, in one application (Credential Operation 21 where the record carries it, 95 where it does not)
   */
  readonly checkFunction: ((...args: any[]) => any);
  /**
   * Term renewal test: the call's credential type's test of the verifier the record carries, answering true where it is outdated; an absent verifier is never outdated (Credential Operation 89, 92)
   */
  readonly renewalTest: ((...args: any[]) => any);
  /**
   * Term derivation function: the verifier the call's credential type's derivation function derives from the presented material, the host running it only where asked, or none where it refuses it or names none (Credential Operation 89)
   */
  readonly derivedVerifierFromPresentedMaterial: ((...args: any[]) => any);
  /**
   * Term check function: whether the deployment declares one for the call's credential type, which the host reads at the seam (Credential Operation 4)
   */
  readonly checkFunctionNamed: boolean;
}


/**
 * What the journal need is handed for one admitted call; the credential events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly credential: $type_credential.Credential;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out
 */
export type Write = { readonly tag: "record"; readonly value: $type_credential.Credential } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: string };


/**
 * The refusals Register's guards answer, in its refuses line's order
 */
export type RegisterRejection = { readonly tag: "invalidRequest" } | { readonly tag: "duplicateActiveCredential" };


/**
 * What Register answers when admitted (credential id), and the writes it asks of the transaction
 */
export interface RegisterOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * Member verified
 */
export interface VerifyVerified {
  readonly principalRef: string;
  readonly credentialId: string;
}


/**
 * Term credential failure
 */
export type CredentialFailure = { readonly tag: "materialMismatch" } | { readonly tag: "noActiveCredential" };


/**
 * What Verify answers: verified(principal_ref, credential_id) | failed-verification(credential failure)
 */
export type VerifyAnswer = { readonly tag: "verified"; readonly value: VerifyVerified } | { readonly tag: "failedVerification"; readonly value: CredentialFailure };


/**
 * What Verify answers when admitted (verified(principal_ref, credential_id)), and the writes it asks of the transaction
 */
export interface VerifyOutcome {
  readonly answer: VerifyAnswer;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Rotate's guards answer, in its refuses line's order
 */
export type RotateRejection = { readonly tag: "notKnown" } | { readonly tag: "notActive" } | { readonly tag: "invalidRequest" };


/**
 * What Rotate answers when admitted (new credential id), and the writes it asks of the transaction
 */
export interface RotateOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Revoke's guards answer, in its refuses line's order
 */
export type RevokeRejection = { readonly tag: "notKnown" } | { readonly tag: "alreadyTerminal" } | { readonly tag: "invalidRequest" };


/**
 * What Revoke answers when admitted (revoked), and the writes it asks of the transaction
 */
export interface RevokeOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * One credential as Read answers it: credential id, principal reference, credential type, presented id, credential name, status, registration instant, expiry instant, rotation instant, successor credential id, revocation instant, revoked by reference, revocation reason, effective status
 */
export interface ReadCredential {
  readonly credentialId: string;
  readonly principalRef: string;
  readonly credentialType: string;
  readonly presentedId: string;
  readonly credentialName: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly status: $type_credential.CredentialState;
  /**
   * instant
   */
  readonly registeredAt: string;
  readonly expiresAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly rotatedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly successorCredentialId: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revokedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revokedByRef: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revocationReason: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly effectiveStatus: string;
}


/**
 * What Read answers when admitted (the matching credentials), and the writes it asks of the transaction
 */
export interface ReadOutcome {
  readonly answer: ReadonlyArray<ReadCredential>;
  readonly writes: ReadonlyArray<Write>;
}

