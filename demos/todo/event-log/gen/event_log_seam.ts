// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/event-log.idd by tools/grace/lower_actions.py
 */

import type * as $type_event_log from "./event_log.js";

/**
 * Term query: a [Query], opaque to the atom; its shape and its tests are the runtime's
 */
export interface Query {}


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
   * Term max payload size
   */
  readonly maxPayloadSize: number;
  /**
   * Term query: what makes a query malformed
   */
  readonly isMalformedQuery: ((...args: any[]) => any);
  /**
   * Term query: whether an event matches the query (each range holds both its ends, Execution Contract Query 2)
   */
  readonly queryMatches: ((...args: any[]) => any);
  /**
   * Term supplied stream: what makes a supplied stream malformed
   */
  readonly isMalformedSuppliedStream: ((...args: any[]) => any);
  /**
   * Shared vocabulary omitted: the call carries no value for the input
   */
  readonly isOmittedBytes: ((...args: any[]) => any);
  /**
   * Execution Contract Input 1, by the input's declared type: not a sequence of bytes
   */
  readonly isMalformedBytes: ((...args: any[]) => any);
  /**
   * the number of bytes a sequence holds (a bound on bytes counts them)
   */
  readonly byteLength: ((...args: any[]) => any);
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
   * Identity 2: the event id the host allocates at the seam
   */
  readonly allocatedEventId: string;
  /**
   * the records the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly events: ReadonlyArray<$type_event_log.Event>;
  /**
   * Term supplied stream: the stream the app supplies at the seam
   */
  readonly suppliedStream: ReadonlyArray<number>;
  /**
   * the Event Log rows the call addresses, one per stream, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly eventLogStreams: ReadonlyArray<$type_event_log.EventLogStream>;
}


/**
 * What the journal need is handed for one admitted call; the event events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly event: $type_event_log.Event;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out
 */
export type Write = { readonly tag: "record"; readonly value: $type_event_log.Event } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: string } | { readonly tag: "eventLogStream"; readonly value: $type_event_log.EventLogStream };


/**
 * The refusals Append's guards answer, in its refuses line's order
 */
export type AppendRejection = { readonly tag: "invalidStream" } | { readonly tag: "invalidPayload" };


/**
 * Term appended
 */
export interface AppendAppended {
  readonly eventId: string;
  readonly sequenceNumber: number;
}


/**
 * What Append answers: appended(event_id, sequence_number)
 */
export type AppendAnswer = { readonly tag: "appended"; readonly value: AppendAppended };


/**
 * What Append answers when admitted (appended(event_id, sequence_number)), and the writes it asks of the transaction
 */
export interface AppendOutcome {
  readonly answer: AppendAnswer;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Read's guards answer, in its refuses line's order
 */
export type ReadRejection = { readonly tag: "invalidStream" } | { readonly tag: "invalidQuery" };


/**
 * What Read answers when admitted (events), and the writes it asks of the transaction
 */
export interface ReadOutcome {
  readonly answer: ReadonlyArray<$type_event_log.Event>;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * What Read Event answers: event or none
 */
export type ReadEventAnswer = { readonly tag: "event"; readonly value: $type_event_log.Event } | { readonly tag: "none" };


/**
 * What Read Event answers when admitted (event), and the writes it asks of the transaction
 */
export interface ReadEventOutcome {
  readonly answer: ReadEventAnswer;
  readonly writes: ReadonlyArray<Write>;
}

