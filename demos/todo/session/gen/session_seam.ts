// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/session.idd by tools/grace/lower_actions.py
 */

import type * as $type_session from "./session.js";

/**
 * Term filter: a [Filter], opaque to the atom; its shape and its tests are the runtime's
 */
export interface Filter {}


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
   * Term token entropy
   */
  readonly tokenEntropy: number;
  /**
   * Term default session duration
   */
  readonly defaultSessionDuration: number;
  /**
   * Term zero duration
   */
  readonly zeroDuration: number;
  /**
   * Term maximum length
   */
  readonly maximumLength: number;
  /**
   * Term filter: whether a session matches the filter (each range holds both its ends, Execution Contract Query 2)
   */
  readonly filterMatches: ((...args: any[]) => any);
  /**
   * Execution Contract Input 1, by the input's declared type: not a whole number
   */
  readonly isMalformedInt: ((...args: any[]) => any);
  /**
   * GRACE-lang Term blank, of a whole number: the call carries none
   */
  readonly isBlankInt: ((...args: any[]) => any);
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
   * Identity 2: the session token digest the host allocates at the seam
   */
  readonly allocatedSessionTokenDigest: string;
  /**
   * the session id the host allocates at the seam
   */
  readonly allocatedSessionId: string;
  /**
   * the records the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly sessions: ReadonlyArray<$type_session.Session>;
}


/**
 * What the journal need is handed for one admitted call; the session events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly session: $type_session.Session;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out
 */
export type Write = { readonly tag: "record"; readonly value: $type_session.Session } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: string };


/**
 * The refusals Issue's guards answer, in its refuses line's order
 */
export type IssueRejection = { readonly tag: "invalidRequest" };


/**
 * Term issued
 */
export interface IssueIssued {
  readonly sessionTokenDigest: string;
  readonly sessionId: string;
}


/**
 * What Issue answers: issued(session_token_digest, session_id)
 */
export type IssueAnswer = { readonly tag: "issued"; readonly value: IssueIssued };


/**
 * What Issue answers when admitted (issued(session_token_digest, session_id)), and the writes it asks of the transaction
 */
export interface IssueOutcome {
  readonly answer: IssueAnswer;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * Member valid
 */
export interface ValidateValid {
  readonly principalRef: string;
  /**
   * instant
   */
  readonly expiresAt: string;
}


/**
 * Term validation failure
 */
export type ValidationFailure = { readonly tag: "expired" } | { readonly tag: "revoked" } | { readonly tag: "notKnown" };


/**
 * What Validate answers: valid(principal_ref, expires_at) | invalid(validation failure)
 */
export type ValidateAnswer = { readonly tag: "valid"; readonly value: ValidateValid } | { readonly tag: "invalid"; readonly value: ValidationFailure };


/**
 * What Validate answers when admitted (valid(principal_ref, expires_at)), and the writes it asks of the transaction
 */
export interface ValidateOutcome {
  readonly answer: ValidateAnswer;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Revoke's guards answer, in its refuses line's order
 */
export type RevokeRejection = { readonly tag: "invalidRequest" } | { readonly tag: "alreadyTerminal" } | { readonly tag: "notKnown" };


/**
 * What Revoke answers when admitted (revoked), and the writes it asks of the transaction
 */
export interface RevokeOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Revoke Sessions For Credential answers when admitted (ok), and the writes it asks of the transaction
 */
export interface RevokeSessionsForCredentialOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * One session as Read answers it: effective status, principal reference, credential id, issued by reference, issuance instant, expiry instant, status, revocation instant, revoked by reference, revocation reason, session id
 */
export interface ReadSession {
  readonly effectiveStatus: string;
  readonly principalRef: string;
  readonly credentialId: string;
  readonly issuedByRef: string;
  /**
   * instant
   */
  readonly issuedAt: string;
  /**
   * instant
   */
  readonly expiresAt: string;
  readonly status: $type_session.SessionState;
  readonly revokedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revokedByRef: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revocationReason: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly sessionId: string;
}


/**
 * What Read answers when admitted (the matching sessions), and the writes it asks of the transaction
 */
export interface ReadOutcome {
  readonly answer: ReadonlyArray<ReadSession>;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Read Session answers: the session's session id, principal reference, credential id, issued by reference, issuance instant, expiry instant, effective status, revocation instant, revoked by reference, revocation reason
 */
export interface ReadSessionAnswer {
  readonly sessionId: string;
  readonly principalRef: string;
  readonly credentialId: string;
  readonly issuedByRef: string;
  /**
   * instant
   */
  readonly issuedAt: string;
  /**
   * instant
   */
  readonly expiresAt: string;
  readonly effectiveStatus: string;
  readonly revokedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revokedByRef: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revocationReason: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
}


/**
 * The refusals Read Session's guards answer, in its refuses line's order
 */
export type ReadSessionRejection = { readonly tag: "notKnown" };


/**
 * What Read Session answers when admitted (session), and the writes it asks of the transaction
 */
export interface ReadSessionOutcome {
  readonly answer: ReadSessionAnswer;
  readonly writes: ReadonlyArray<Write>;
}

