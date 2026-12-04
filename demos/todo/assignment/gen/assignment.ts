// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/assignment.idd by tools/grace/lower_types.py
 */

/**
 * The status (Term status): active | recalled | transferred
 */
export type AssignmentState = { readonly tag: "active" } | { readonly tag: "recalled" } | { readonly tag: "transferred" };


/**
 * One assignment (Term records: assignment — one binding, carrying assignment id, task reference (a task id), assignee reference (an actor id), assignment instant, status and, once it ends, recall instant or transfer instant.)
 */
export interface Assignment {
  readonly taskRef: string;
  readonly assigneeRef: string;
  /**
   * instant
   */
  readonly assignedAt: string;
  readonly recalledAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly transferredAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly status: AssignmentState;
  readonly assignmentId: string;
}

