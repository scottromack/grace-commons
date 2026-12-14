// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/invitation.idd by tools/grace/lower_types.py
 */

/**
 * The status (Term status): pending | accepted | declined | revoked
 */
export type InvitationState = { readonly tag: "pending" } | { readonly tag: "accepted" } | { readonly tag: "declined" } | { readonly tag: "revoked" };


/**
 * One invitation (Term records: invitation — one invitation issued by one inviter to join one list, carrying invitation id, token digest, inviter reference (an actor id), context (a list id), offered scope (an action scope), initiation instant, expiry instant, a status and, where supplied or set, invitee reference, accepting identity reference (an actor id), acceptance instant, declination instant, revoked by reference, revocation reason and revocation instant)
 */
export interface Invitation {
  readonly tokenDigest: string;
  readonly invitationId: string;
  readonly inviterRef: string;
  readonly inviteeRef: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly context: string;
  readonly offeredScope: string;
  /**
   * instant
   */
  readonly initiatedAt: string;
  /**
   * instant
   */
  readonly expiresAt: string;
  readonly status: InvitationState;
  readonly acceptingIdentityRef: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly acceptedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly declinedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revokedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revokedByRef: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revocationReason: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly effectiveStatus: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
}

