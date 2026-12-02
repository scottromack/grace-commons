// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/session.idd by tools/grace/lower_types.py
 */

/**
 * The status (Term status): active | revoked
 */
export type SessionState = { readonly tag: "active" } | { readonly tag: "revoked" };


/**
 * One session (Term records: session — one bounded-lifetime attestation, carrying session token digest, session id, principal reference (an actor id), credential id, issued by reference, issuance instant, expiry instant, status and, once cancelled, revocation instant and, where [Revoke] cancelled it, revoked by reference and revocation reason.)
 */
export interface Session {
  readonly sessionTokenDigest: string;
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
  readonly status: SessionState;
  readonly revokedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revokedByRef: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revocationReason: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly effectiveStatus: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
}

