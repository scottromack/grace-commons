// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/assignment.idd by tools/grace/lower_actions.py
 */

import type * as $type_assignment from "./assignment.js";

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
   * Identity 2: the assignment id the host allocates at the seam
   */
  readonly allocatedAssignmentId: string;
  /**
   * the records the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly assignments: ReadonlyArray<$type_assignment.Assignment>;
}


/**
 * What the journal need is handed for one admitted call; the assignment events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly assignment: $type_assignment.Assignment;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out
 */
export type Write = { readonly tag: "record"; readonly value: $type_assignment.Assignment } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: string };


/**
 * The refusals Assign's guards answer, in its refuses line's order
 */
export type AssignRejection = { readonly tag: "invalidRequest" } | { readonly tag: "alreadyAssigned" };


/**
 * What Assign answers when admitted (assignment id), and the writes it asks of the transaction
 */
export interface AssignOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Recall's guards answer, in its refuses line's order
 */
export type RecallRejection = { readonly tag: "notKnown" } | { readonly tag: "notActive" };


/**
 * What Recall answers when admitted (ok), and the writes it asks of the transaction
 */
export interface RecallOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Recall For Task answers when admitted (ok), and the writes it asks of the transaction
 */
export interface RecallForTaskOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Release's guards answer, in its refuses line's order
 */
export type ReleaseRejection = { readonly tag: "invalidRequest" } | { readonly tag: "notHeld" };


/**
 * What Release answers when admitted (ok), and the writes it asks of the transaction
 */
export interface ReleaseOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Reassign's guards answer, in its refuses line's order
 */
export type ReassignRejection = { readonly tag: "notKnown" } | { readonly tag: "notActive" } | { readonly tag: "invalidRequest" };


/**
 * What Reassign answers when admitted (new assignment id), and the writes it asks of the transaction
 */
export interface ReassignOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Reassign For Task's guards answer, in its refuses line's order
 */
export type ReassignForTaskRejection = { readonly tag: "notKnown" } | { readonly tag: "invalidRequest" };


/**
 * What Reassign For Task answers when admitted (new assignment id), and the writes it asks of the transaction
 */
export interface ReassignForTaskOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Active For answers: assignment or none
 */
export type ActiveForAnswer = { readonly tag: "assignment"; readonly value: $type_assignment.Assignment } | { readonly tag: "none" };


/**
 * What Active For answers when admitted (assignment), and the writes it asks of the transaction
 */
export interface ActiveForOutcome {
  readonly answer: ActiveForAnswer;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What History For answers when admitted (assignments), and the writes it asks of the transaction
 */
export interface HistoryForOutcome {
  readonly answer: ReadonlyArray<$type_assignment.Assignment>;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Read Assignment answers: assignment or none
 */
export type ReadAssignmentAnswer = { readonly tag: "assignment"; readonly value: $type_assignment.Assignment } | { readonly tag: "none" };


/**
 * What Read Assignment answers when admitted (assignment), and the writes it asks of the transaction
 */
export interface ReadAssignmentOutcome {
  readonly answer: ReadAssignmentAnswer;
  readonly writes: ReadonlyArray<Write>;
}

