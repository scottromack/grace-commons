// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/invitation.idd by tools/grace/lower_actions.py
 */

import type * as $type_invitation from "./invitation.js";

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
   * Term default lifespan
   */
  readonly defaultLifespan: number;
  /**
   * Term string cap
   */
  readonly stringCap: number;
  /**
   * Term lifespan bounds: whether the value lies in the range
   */
  readonly inLifespanBounds: ((...args: any[]) => any);
  /**
   * Term filter: what makes a filter malformed
   */
  readonly isMalformedFilter: ((...args: any[]) => any);
  /**
   * Term filter: whether an invitation matches the filter (each range holds both its ends, Execution Contract Query 2)
   */
  readonly invitationFilterMatches: ((...args: any[]) => any);
  /**
   * Term token digest: what makes a token digest malformed
   */
  readonly isMalformedTokenDigest: ((...args: any[]) => any);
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
   * Identity 2: the token digest the host allocates at the seam
   */
  readonly allocatedTokenDigest: string;
  /**
   * the invitation id the host allocates at the seam
   */
  readonly allocatedInvitationId: string;
  /**
   * the invitation token the host allocates at the seam
   */
  readonly allocatedInvitationToken: string;
  /**
   * the records the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly invitations: ReadonlyArray<$type_invitation.Invitation>;
  /**
   * Term token digest: the token digest the app supplies at the seam
   */
  readonly tokenDigest: string;
}


/**
 * What the journal need is handed for one admitted call; the invitation events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly invitation: $type_invitation.Invitation;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out
 */
export type Write = { readonly tag: "record"; readonly value: $type_invitation.Invitation } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: string };


/**
 * The refusals Initiate's guards answer, in its refuses line's order
 */
export type InitiateRejection = { readonly tag: "invalidRequest" };


/**
 * What Initiate answers when admitted (invitation token), and the writes it asks of the transaction
 */
export interface InitiateOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Accept's guards answer, in its refuses line's order
 */
export type AcceptRejection = { readonly tag: "notKnown" } | { readonly tag: "alreadyResolved"; readonly value: $type_invitation.InvitationState } | { readonly tag: "expired" } | { readonly tag: "invalidRequest" };


/**
 * Term accepted
 */
export interface AcceptAccepted {
  readonly acceptingIdentityRef: string;
  readonly offeredScope: string;
}


/**
 * What Accept answers: accepted(accepting_identity_ref, offered_scope)
 */
export type AcceptAnswer = { readonly tag: "accepted"; readonly value: AcceptAccepted };


/**
 * What Accept answers when admitted (accepted(accepting_identity_ref, offered_scope)), and the writes it asks of the transaction
 */
export interface AcceptOutcome {
  readonly answer: AcceptAnswer;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Decline's guards answer, in its refuses line's order
 */
export type DeclineRejection = { readonly tag: "notKnown" } | { readonly tag: "alreadyResolved"; readonly value: $type_invitation.InvitationState } | { readonly tag: "expired" };


/**
 * What Decline answers when admitted (declined), and the writes it asks of the transaction
 */
export interface DeclineOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Revoke's guards answer, in its refuses line's order
 */
export type RevokeRejection = { readonly tag: "notKnown" } | { readonly tag: "alreadyResolved"; readonly value: $type_invitation.InvitationState } | { readonly tag: "expired" } | { readonly tag: "invalidRequest" };


/**
 * What Revoke answers when admitted (revoked), and the writes it asks of the transaction
 */
export interface RevokeOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Revoke List Invitations answers when admitted (ok), and the writes it asks of the transaction
 */
export interface RevokeListInvitationsOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * One invitation as Read answers it: token digest, invitation id, inviter reference, invitee reference, context, offered scope, initiation instant, expiry instant, status, accepting identity reference, acceptance instant, declination instant, revocation instant, revoked by reference, revocation reason, effective status
 */
export interface ReadInvitation {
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
  readonly status: $type_invitation.InvitationState;
  readonly acceptingIdentityRef: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly acceptedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly declinedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revokedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revokedByRef: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly revocationReason: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly effectiveStatus: string;
}


/**
 * What Read answers when admitted (the matching invitations), and the writes it asks of the transaction
 */
export interface ReadOutcome {
  readonly answer: ReadonlyArray<ReadInvitation>;
  readonly writes: ReadonlyArray<Write>;
}

