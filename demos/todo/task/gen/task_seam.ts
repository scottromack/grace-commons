// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/task.idd by tools/grace/lower_actions.py
 */

import type * as $type_task from "./task.js";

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
   * Term description cap
   */
  readonly descriptionCap: number;
  /**
   * Term note cap
   */
  readonly noteCap: number;
  /**
   * Term default window
   */
  readonly defaultWindow: string;
  /**
   * Term window: what makes a window malformed
   */
  readonly isMalformedWindow: ((...args: any[]) => any);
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
   * Identity 2: the task id the host allocates at the seam
   */
  readonly allocatedTaskId: string;
  /**
   * the records the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly tasks: ReadonlyArray<$type_task.Task>;
}


/**
 * What the journal need is handed for one admitted call; the task events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly task: $type_task.Task;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out
 */
export type Write = { readonly tag: "record"; readonly value: $type_task.Task } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: string };


/**
 * The refusals Add's guards answer, in its refuses line's order
 */
export type AddRejection = { readonly tag: "invalidListId" } | { readonly tag: "invalidDescription" } | { readonly tag: "invalidNote" };


/**
 * What Add answers when admitted (task id), and the writes it asks of the transaction
 */
export interface AddOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Edit's guards answer, in its refuses line's order
 */
export type EditRejection = { readonly tag: "notKnown" } | { readonly tag: "notEditable" } | { readonly tag: "invalidDescription" } | { readonly tag: "invalidNote" } | { readonly tag: "duplicateActive" };


/**
 * What Edit answers when admitted (ok), and the writes it asks of the transaction
 */
export interface EditOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Complete's guards answer, in its refuses line's order
 */
export type CompleteRejection = { readonly tag: "invalidCompleter" } | { readonly tag: "notKnown" } | { readonly tag: "notPending" };


/**
 * What Complete answers when admitted (ok), and the writes it asks of the transaction
 */
export interface CompleteOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Reopen's guards answer, in its refuses line's order
 */
export type ReopenRejection = { readonly tag: "notKnown" } | { readonly tag: "notDone" } | { readonly tag: "duplicateActive" };


/**
 * What Reopen answers when admitted (ok), and the writes it asks of the transaction
 */
export interface ReopenOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Delete's guards answer, in its refuses line's order
 */
export type DeleteRejection = { readonly tag: "notKnown" };


/**
 * What Delete answers when admitted (ok), and the writes it asks of the transaction
 */
export interface DeleteOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Restore's guards answer, in its refuses line's order
 */
export type RestoreRejection = { readonly tag: "notKnown" } | { readonly tag: "notRemoved" } | { readonly tag: "duplicateActive" };


/**
 * What Restore answers when admitted (ok), and the writes it asks of the transaction
 */
export interface RestoreOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Move's guards answer, in its refuses line's order
 */
export type MoveRejection = { readonly tag: "notKnown" } | { readonly tag: "invalidListId" } | { readonly tag: "duplicateActive" };


/**
 * What Move answers when admitted (ok), and the writes it asks of the transaction
 */
export interface MoveOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Delete List Tasks answers when admitted (task ids), and the writes it asks of the transaction
 */
export interface DeleteListTasksOutcome {
  readonly answer: ReadonlyArray<string>;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Read answers when admitted (tasks), and the writes it asks of the transaction
 */
export interface ReadOutcome {
  readonly answer: ReadonlyArray<$type_task.Task>;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Read Active answers when admitted (tasks), and the writes it asks of the transaction
 */
export interface ReadActiveOutcome {
  readonly answer: ReadonlyArray<$type_task.Task>;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Read Task's guards answer, in its refuses line's order
 */
export type ReadTaskRejection = { readonly tag: "notKnown" };


/**
 * What Read Task answers when admitted (task), and the writes it asks of the transaction
 */
export interface ReadTaskOutcome {
  readonly answer: $type_task.Task;
  readonly writes: ReadonlyArray<Write>;
}

