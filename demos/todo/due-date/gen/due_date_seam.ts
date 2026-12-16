// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/due-date.idd by tools/grace/lower_actions.py
 */

import type * as $type_due_date from "./due_date.js";

/**
 * Term calendar date: a year, a month from 1 through 12 and a day from 1 through the month's length, naming a day the calendar holds, such as 2028-02-29 but not 2026-02-29
 */
export interface CalendarDate {
  /**
   * the year
   */
  readonly year: number;
  /**
   * the month, a calendar date's from 1 through 12
   */
  readonly month: number;
  /**
   * the day, a calendar date's from 1 through the month's length
   */
  readonly day: number;
}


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
   * Term calendar date: the year, the month and the day a value names, read from it as written (Execution Contract Input 1 reads its form)
   */
  readonly readDate: ((...args: any[]) => any);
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
  readonly dueDates: ReadonlyArray<$type_due_date.DueDate>;
}


/**
 * What the journal need is handed for one admitted call; the due date events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly dueDate: $type_due_date.DueDate;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out (a key of several parts, item reference: the record taken out, whose key the store reads from it)
 */
export type Write = { readonly tag: "record"; readonly value: $type_due_date.DueDate } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: $type_due_date.DueDate };


/**
 * The refusals Set's guards answer, in its refuses line's order
 */
export type SetRejection = { readonly tag: "invalidItemReference" } | { readonly tag: "invalidDate" };


/**
 * What Set answers when admitted (ok), and the writes it asks of the transaction
 */
export interface SetOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Clear answers when admitted (ok), and the writes it asks of the transaction
 */
export interface ClearOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * Term found
 */
export interface ReadFound {
  readonly dueDay: string;
}


/**
 * What Read answers: found(due_day) or none
 */
export type ReadAnswer = { readonly tag: "found"; readonly value: ReadFound } | { readonly tag: "none" };


/**
 * What Read answers when admitted (found(due_day)), and the writes it asks of the transaction
 */
export interface ReadOutcome {
  readonly answer: ReadAnswer;
  readonly writes: ReadonlyArray<Write>;
}

