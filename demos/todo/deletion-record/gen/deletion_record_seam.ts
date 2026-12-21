// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/deletion-record.idd by tools/grace/lower_actions.py
 */

import type * as $type_deletion_record from "./deletion_record.js";

/**
 * Term continuation key: a [Continuation Key], opaque to the atom; its shape and its tests are the runtime's
 */
export interface ContinuationKey {}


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
   * Term reference cap
   */
  readonly referenceCap: number;
  /**
   * Term pattern name cap
   */
  readonly patternNameCap: number;
  /**
   * Term page size
   */
  readonly pageSize: number;
  /**
   * Term key value cap
   */
  readonly keyValueCap: number;
  /**
   * Term zero
   */
  readonly zero: number;
  /**
   * Term recognized kinds: whether the value is one of them
   */
  readonly inRecognizedKinds: ((...args: any[]) => any);
  /**
   * Term continuation key: what makes a continuation key malformed
   */
  readonly isMalformedContinuationKey: ((...args: any[]) => any);
  /**
   * GRACE-lang Term blank, of a continuation key: absent from the call
   */
  readonly isBlankContinuationKey: ((...args: any[]) => any);
  /**
   * Term listing key: whether a record's listing key (its instant, then its id) comes after the continuation key
   */
  readonly listingKeyAfter: ((...args: any[]) => any);
  /**
   * Term key values: what makes the key values malformed
   */
  readonly isMalformedKeyValues: ((...args: any[]) => any);
  /**
   * an input whose Term says it is malformed where it is not an instant: whether it is none (Execution Contract Input 1)
   */
  readonly isMalformedInstant: ((...args: any[]) => any);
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
  readonly deletionRecords: ReadonlyArray<$type_deletion_record.DeletionRecord>;
}


/**
 * What the journal need is handed for one admitted call; the deletion record events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly deletionRecord: $type_deletion_record.DeletionRecord;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out (a key of several parts, destroyed pattern and destroyed id: the record taken out, whose key the store reads from it)
 */
export type Write = { readonly tag: "record"; readonly value: $type_deletion_record.DeletionRecord } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: $type_deletion_record.DeletionRecord };


/**
 * The refusals Record Destruction's guards answer, in its refuses line's order
 */
export type RecordDestructionRejection = { readonly tag: "duplicate" } | { readonly tag: "invalidRequest" };


/**
 * What Record Destruction answers when admitted (recorded), and the writes it asks of the transaction
 */
export interface RecordDestructionOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Read Deletion Record's guards answer, in its refuses line's order
 */
export type ReadDeletionRecordRejection = { readonly tag: "invalidRequest" };


/**
 * What Read Deletion Record answers: the deletion record or none
 */
export type ReadDeletionRecordAnswer = { readonly tag: "deletionRecord"; readonly value: $type_deletion_record.DeletionRecord } | { readonly tag: "none" };


/**
 * What Read Deletion Record answers when admitted (the deletion record), and the writes it asks of the transaction
 */
export interface ReadDeletionRecordOutcome {
  readonly answer: ReadDeletionRecordAnswer;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals List Destroyed's guards answer, in its refuses line's order
 */
export type ListDestroyedRejection = { readonly tag: "invalidRequest" };


/**
 * What List Destroyed answers when admitted (the matching deletion records), and the writes it asks of the transaction
 */
export interface ListDestroyedOutcome {
  readonly answer: ReadonlyArray<$type_deletion_record.DeletionRecord>;
  readonly writes: ReadonlyArray<Write>;
}

