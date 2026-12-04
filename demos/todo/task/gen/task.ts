// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/task.idd by tools/grace/lower_types.py
 */

/**
 * The task state (Term task state): pending | done
 */
export type TaskState = { readonly tag: "pending" } | { readonly tag: "done" };


/**
 * One task (Term records: task — one thing to do in one list, carrying task id, list id, description, addition instant, a task state and, once they land, note, last edit instant, completion instant, completer and removal instant; completer — the actor id a done task carries for the party who finished it.)
 */
export interface Task {
  readonly description: string;
  readonly note: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  /**
   * instant
   */
  readonly addedAt: string;
  readonly lastEditedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly completedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly completedBy: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly removedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly taskId: string;
  readonly listId: string;
  readonly state: TaskState;
}

