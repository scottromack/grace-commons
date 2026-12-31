// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/credential.idd by tools/grace/lower_types.py
 */

/**
 * The status (Term status): active | rotated | revoked
 */
export type CredentialState = { readonly tag: "active" } | { readonly tag: "rotated" } | { readonly tag: "revoked" };


/**
 * One credential (Term records: credential — one principal's binding to one verifier for one credential type, carrying credential id, principal reference, credential type, presented id, verifier, registration instant, a status and, where supplied or set, credential name, expiry instant, rotation instant, successor credential id, revocation instant, revoked by reference and revocation reason)
 */
export interface Credential {
  readonly credentialId: string;
  readonly principalRef: string;
  readonly credentialType: string;
  readonly presentedId: string;
  readonly credentialName: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly verifier: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly status: CredentialState;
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
  readonly effectiveStatus: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
}

