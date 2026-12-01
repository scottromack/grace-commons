// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/event-log.idd by tools/grace/lower_types.py
 */

/**
 * One event (Term records: event — one recorded fact, carrying event id, stream, sequence number, recording instant and data; the log carries log name and the next sequence number of each stream.)
 */
export interface Event {
  readonly stream: ReadonlyArray<number>;
  readonly sequenceNumber: number;
  /**
   * instant
   */
  readonly recordedAt: string;
  readonly data: ReadonlyArray<number>;
  readonly eventId: string;
}


/**
 * One row of Event Log for each stream: next sequence number (Term next sequence number)
 */
export interface EventLogStream {
  readonly stream: ReadonlyArray<number>;
  readonly nextSequenceNumber: number;
}

