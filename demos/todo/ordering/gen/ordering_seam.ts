// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/ordering.idd by tools/grace/lower_actions.py
 */

import type * as $type_ordering from "./ordering.js";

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
   * Execution Contract Input 1, by the input's declared type: not a whole number
   */
  readonly isMalformedInt: ((...args: any[]) => any);
  /**
   * GRACE-lang Term blank, of a whole number: the call carries none
   */
  readonly isBlankInt: ((...args: any[]) => any);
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
   * the records the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly entries: ReadonlyArray<$type_ordering.Entry>;
}


/**
 * What the journal need is handed for one admitted call; the entry events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly entry: $type_ordering.Entry;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out (a key of several parts, sequence key and item id: the record taken out, whose key the store reads from it)
 */
export type Write = { readonly tag: "record"; readonly value: $type_ordering.Entry } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: $type_ordering.Entry };


/**
 * The refusals Place Item's guards answer, in its refuses line's order
 */
export type PlaceItemRejection = { readonly tag: "invalidRequest" } | { readonly tag: "invalidId" };


/**
 * What Place Item answers when admitted (place), and the writes it asks of the transaction
 */
export interface PlaceItemOutcome {
  readonly answer: number;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Move Item's guards answer, in its refuses line's order
 */
export type MoveItemRejection = { readonly tag: "invalidRequest" } | { readonly tag: "invalidId" } | { readonly tag: "unknownItem" } | { readonly tag: "invalidPlace" };


/**
 * What Move Item answers when admitted (place), and the writes it asks of the transaction
 */
export interface MoveItemOutcome {
  readonly answer: number;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Remove Item's guards answer, in its refuses line's order
 */
export type RemoveItemRejection = { readonly tag: "invalidRequest" } | { readonly tag: "invalidId" };


/**
 * What Remove Item answers when admitted (ok), and the writes it asks of the transaction
 */
export interface RemoveItemOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Remove Item Everywhere's guards answer, in its refuses line's order
 */
export type RemoveItemEverywhereRejection = { readonly tag: "invalidRequest" } | { readonly tag: "invalidId" };


/**
 * What Remove Item Everywhere answers when admitted (ok), and the writes it asks of the transaction
 */
export interface RemoveItemEverywhereOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Remove List Sequence's guards answer, in its refuses line's order
 */
export type RemoveListSequenceRejection = { readonly tag: "invalidRequest" } | { readonly tag: "invalidId" };


/**
 * What Remove List Sequence answers when admitted (ok), and the writes it asks of the transaction
 */
export interface RemoveListSequenceOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Read Order answers when admitted (items(item_id)), and the writes it asks of the transaction
 */
export interface ReadOrderOutcome {
  readonly answer: ReadonlyArray<string>;
  readonly writes: ReadonlyArray<Write>;
}

