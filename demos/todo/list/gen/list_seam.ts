// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/list.idd by tools/grace/lower_actions.py
 */

import type * as $type_list from "./list.js";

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
   * Identity 2: the list id the host allocates at the seam
   */
  readonly allocatedListId: string;
  /**
   * the records the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly lists: ReadonlyArray<$type_list.List>;
}


/**
 * What the journal need is handed for one admitted call; the list events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly list: $type_list.List;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out
 */
export type Write = { readonly tag: "record"; readonly value: $type_list.List } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: string };


/**
 * The refusals Make List's guards answer, in its refuses line's order
 */
export type MakeListRejection = { readonly tag: "invalidRequest" } | { readonly tag: "invalidName" } | { readonly tag: "invalidAuthor" };


/**
 * What Make List answers when admitted (list id), and the writes it asks of the transaction
 */
export interface MakeListOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Rename List's guards answer, in its refuses line's order
 */
export type RenameListRejection = { readonly tag: "invalidRequest" } | { readonly tag: "invalidId" } | { readonly tag: "invalidName" } | { readonly tag: "unknownList" };


/**
 * What Rename List answers when admitted (ok), and the writes it asks of the transaction
 */
export interface RenameListOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Delete List's guards answer, in its refuses line's order
 */
export type DeleteListRejection = { readonly tag: "invalidRequest" } | { readonly tag: "invalidId" };


/**
 * What Delete List answers when admitted (ok), and the writes it asks of the transaction
 */
export interface DeleteListOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * Term found
 */
export interface ReadListFound {
  readonly name: string;
  readonly author: string;
}


/**
 * What Read List answers: found(name, author) or none
 */
export type ReadListAnswer = { readonly tag: "found"; readonly value: ReadListFound } | { readonly tag: "none" };


/**
 * What Read List answers when admitted (found(name, author)), and the writes it asks of the transaction
 */
export interface ReadListOutcome {
  readonly answer: ReadListAnswer;
  readonly writes: ReadonlyArray<Write>;
}

