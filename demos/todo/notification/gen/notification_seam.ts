// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/notification.idd by tools/grace/lower_actions.py
 */

import type * as $type_notification from "./notification.js";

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
   * Identity 2: the notification id the host allocates at the seam
   */
  readonly allocatedNotificationId: string;
  /**
   * the records the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly notifications: ReadonlyArray<$type_notification.Notification>;
}


/**
 * What the journal need is handed for one admitted call; the notification events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly notification: $type_notification.Notification;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out
 */
export type Write = { readonly tag: "record"; readonly value: $type_notification.Notification } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: string };


/**
 * The refusals Create's guards answer, in its refuses line's order
 */
export type CreateRejection = { readonly tag: "invalidRequest" };


/**
 * What Create answers when admitted (notification id), and the writes it asks of the transaction
 */
export interface CreateOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Deliver's guards answer, in its refuses line's order
 */
export type DeliverRejection = { readonly tag: "notKnown" } | { readonly tag: "notPending" };


/**
 * What Deliver answers when admitted (ok), and the writes it asks of the transaction
 */
export interface DeliverOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Fail's guards answer, in its refuses line's order
 */
export type FailRejection = { readonly tag: "notKnown" } | { readonly tag: "notPending" };


/**
 * What Fail answers when admitted (ok), and the writes it asks of the transaction
 */
export interface FailOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Expire's guards answer, in its refuses line's order
 */
export type ExpireRejection = { readonly tag: "notKnown" } | { readonly tag: "notPending" };


/**
 * What Expire answers when admitted (ok), and the writes it asks of the transaction
 */
export interface ExpireOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Status Of's guards answer, in its refuses line's order
 */
export type StatusOfRejection = { readonly tag: "notKnown" };


/**
 * What Status Of answers when admitted (notification), and the writes it asks of the transaction
 */
export interface StatusOfOutcome {
  readonly answer: $type_notification.Notification;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Pending For answers when admitted (notification ids), and the writes it asks of the transaction
 */
export interface PendingForOutcome {
  readonly answer: ReadonlyArray<string>;
  readonly writes: ReadonlyArray<Write>;
}

