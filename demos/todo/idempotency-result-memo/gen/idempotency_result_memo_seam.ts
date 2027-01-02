// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/idempotency-result-memo.idd by tools/grace/lower_actions.py
 */

import type * as $type_idempotency_result_memo from "./idempotency_result_memo.js";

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
   * Term zero duration
   */
  readonly zeroDuration: number;
  /**
   * Term memo window
   */
  readonly memoWindow: number;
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
   * Identity 2: the memo id the host allocates at the seam
   */
  readonly allocatedMemoId: string;
  /**
   * the records the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly memos: ReadonlyArray<$type_idempotency_result_memo.Memo>;
}


/**
 * What the journal need is handed for one admitted call; the memo events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly memo: $type_idempotency_result_memo.Memo;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out
 */
export type Write = { readonly tag: "record"; readonly value: $type_idempotency_result_memo.Memo } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: string };


/**
 * The refusals Keep Result's guards answer, in its refuses line's order
 */
export type KeepResultRejection = { readonly tag: "invalidRequest" } | { readonly tag: "alreadySettled" };


/**
 * What Keep Result answers when admitted (memo id), and the writes it asks of the transaction
 */
export interface KeepResultOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Read Result's guards answer, in its refuses line's order
 */
export type ReadResultRejection = { readonly tag: "invalidRequest" };


/**
 * Term kept
 */
export interface ReadResultKept {
  readonly result: string;
}


/**
 * What Read Result answers: kept(result) | mismatch | none
 */
export type ReadResultAnswer = { readonly tag: "kept"; readonly value: ReadResultKept } | { readonly tag: "mismatch" } | { readonly tag: "none" };


/**
 * What Read Result answers when admitted (kept(result)), and the writes it asks of the transaction
 */
export interface ReadResultOutcome {
  readonly answer: ReadResultAnswer;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Read Memo answers: found or none
 */
export type ReadMemoAnswer = { readonly tag: "found" } | { readonly tag: "none" };


/**
 * What Read Memo answers when admitted (found), and the writes it asks of the transaction
 */
export interface ReadMemoOutcome {
  readonly answer: ReadMemoAnswer;
  readonly writes: ReadonlyArray<Write>;
}

