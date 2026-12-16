// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/favorite.idd by tools/grace/lower_actions.py
 */

import type * as $type_favorite from "./favorite.js";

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
   * the records the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly favorites: ReadonlyArray<$type_favorite.Favorite>;
}


/**
 * What the journal need is handed for one admitted call; the favorite events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly favorite: $type_favorite.Favorite;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out (a key of several parts, person reference and item reference: the record taken out, whose key the store reads from it)
 */
export type Write = { readonly tag: "record"; readonly value: $type_favorite.Favorite } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: $type_favorite.Favorite };


/**
 * The refusals Mark's guards answer, in its refuses line's order
 */
export type MarkRejection = { readonly tag: "invalidPersonReference" } | { readonly tag: "invalidItemReference" };


/**
 * What Mark answers when admitted (ok), and the writes it asks of the transaction
 */
export interface MarkOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Unmark's guards answer, in its refuses line's order
 */
export type UnmarkRejection = { readonly tag: "invalidPersonReference" } | { readonly tag: "invalidItemReference" };


/**
 * What Unmark answers when admitted (ok), and the writes it asks of the transaction
 */
export interface UnmarkOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Look Up answers when admitted (marked), and the writes it asks of the transaction
 */
export interface LookUpOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * Term value sets: favorites, the List answer, each carrying item_reference, first_marked_instant
 */
export interface ListFavorites {
  readonly itemReference: string;
  /**
   * instant
   */
  readonly firstMarkedInstant: string;
}


/**
 * What List answers when admitted (favorites(item_reference, first_marked_instant)), and the writes it asks of the transaction
 */
export interface ListOutcome {
  readonly answer: ReadonlyArray<ListFavorites>;
  readonly writes: ReadonlyArray<Write>;
}

