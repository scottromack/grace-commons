// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/permissions.idd by tools/grace/lower_actions.py
 */

import type * as $type_permissions from "./permissions.js";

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
   * Term string cap
   */
  readonly stringCap: number;
  /**
   * Term filter: what makes a filter malformed
   */
  readonly isMalformedFilter: ((...args: any[]) => any);
  /**
   * Term filter: whether a grant matches the filter (each range holds both its ends, Execution Contract Query 2)
   */
  readonly grantFilterMatches: ((...args: any[]) => any);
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
   * Identity 2: the grant id the host allocates at the seam
   */
  readonly allocatedGrantId: string;
  /**
   * the records the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly grants: ReadonlyArray<$type_permissions.Grant>;
}


/**
 * What the journal need is handed for one admitted call; the grant events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly grant: $type_permissions.Grant;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out
 */
export type Write = { readonly tag: "record"; readonly value: $type_permissions.Grant } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: string };


/**
 * The refusals Grant's guards answer, in its refuses line's order
 */
export type GrantRejection = { readonly tag: "invalidRequest" };


/**
 * What Grant answers when admitted (grant id), and the writes it asks of the transaction
 */
export interface GrantOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Revoke's guards answer, in its refuses line's order
 */
export type RevokeRejection = { readonly tag: "notKnown" } | { readonly tag: "notActive" };


/**
 * What Revoke answers when admitted (ok), and the writes it asks of the transaction
 */
export interface RevokeOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Permitted answers when admitted (permitted), and the writes it asks of the transaction
 */
export interface PermittedOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * One grant as Read answers it: subject reference, action scope, grant instant, revocation instant, status, grant id
 */
export interface ReadGrant {
  readonly subjectRef: string;
  readonly actionScope: string;
  /**
   * instant
   */
  readonly grantedAt: string;
  readonly revokedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly status: $type_permissions.GrantState;
  readonly grantId: string;
}


/**
 * What Read answers when admitted (the matching grants), and the writes it asks of the transaction
 */
export interface ReadOutcome {
  readonly answer: ReadonlyArray<ReadGrant>;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Read Grant answers: grant or none
 */
export type ReadGrantAnswer = { readonly tag: "grant"; readonly value: $type_permissions.Grant } | { readonly tag: "none" };


/**
 * What Read Grant answers when admitted (grant), and the writes it asks of the transaction
 */
export interface ReadGrantOutcome {
  readonly answer: ReadGrantAnswer;
  readonly writes: ReadonlyArray<Write>;
}

