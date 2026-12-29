// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/event-log.idd by tools/grace/lower_actions.py
 */

import type * as $type_event_log from "./event_log.js";
import type * as $type_event_log_seam from "./event_log_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_math from "./core/overlay/typescript/lib/math.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";

/**
 * Append (append): Operation 25 (guard, invalid-stream); Operation 5 (guard, invalid-payload); Operation 22 (guard, invalid-payload); Operation 6 (frame: no invalid-payload guard holds where it does: Operation 5, a length of 0 exceeds no max payload size (Term max payload size: no less than 0); Operation 22, empty is not omitted and empty bytes are bytes (Term data)); Operation 4 (answer: the event id of the record the call leaves); Operation 23 (answer: the sequence number of the record the call leaves); State 6 (effect, replace); Operation 1 (effect, record); Operation 2 (effect, stamp); Operation 24 (effect, give); Execution Contract Input 4 (data: the input of its name); State 10 (frame: the one Event Log row written is the supplied stream's (State 6)); answer: appended(event_id, sequence_number) (Append's signature block)
 */
export function append (rt: $type_event_log_seam.Runtime, reads: $type_event_log_seam.Read, data: ReadonlyArray<number>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isMalformedSuppliedStream (reads.suppliedStream),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidStream"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.or (rt.isOmittedBytes (data), rt.isMalformedBytes (data)),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidPayload"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_ordering.gt (rt.byteLength (data), rt.maxPayloadSize),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidPayload"} as any)} as any),
        () => (() => {
          const streamRow = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.stream, reads.suppliedStream), reads.eventLogStreams);
          return (() => {
            const newEvent = {
              stream : reads.suppliedStream,
              sequenceNumber : $mod_core_lib_optionals.match (streamRow, () => 1, (row: any) => row.nextSequenceNumber),
              recordedAt : reads.now,
              data : data,
              eventId : reads.allocatedEventId};
            return ({
              tag : "right",
              value : {
                answer : ({
                  tag : "appended",
                  value : {
                    eventId : newEvent.eventId,
                    sequenceNumber : newEvent.sequenceNumber}} as any),
                writes : [({
                  tag : "record",
                  value : newEvent} as any), ({
                  tag : "eventLogStream",
                  value : {
                    stream : reads.suppliedStream,
                    nextSequenceNumber : $mod_core_lib_math.add ($mod_core_lib_optionals.match (streamRow, () => 1, (row: any) => row.nextSequenceNumber), 1)}} as any)]}} as any);
          }) ();
        }) ())));
}

/**
 * Read (read): Operation 27 (guard, invalid-stream); Operation 15 (guard, invalid-query); Operation 17 (frame: the query writes nothing); Invariant 5.1 (an Invariant addressed to the read, read as its admitting rule; every event the read holds is landed (Term landed)); Invariant 5.4 (frame: no record it names is admitted; disjoint from Invariant 5.1 by form); Operation 16 (answer: no events where none matches, by form: the answer is the records the admitting rules hold of, so none where they hold of none); Invariant 5.1 (answer: admits the records it names); Invariant 5.2 (the order: sequence number, rising); answer: events (Read's signature block)
 */
export function read (rt: $type_event_log_seam.Runtime, reads: $type_event_log_seam.Read, query: $type_event_log_seam.Query) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isMalformedSuppliedStream (reads.suppliedStream),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidStream"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isMalformedQuery (query),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidQuery"} as any)} as any),
      () => ({
        tag : "right",
        value : {
          answer : $mod_core_lib_lists.sortBy (
            (o: any) => o.sequenceNumber,
            $mod_core_lib_lists.filter (
              (t: any) => $mod_core_lib_logic.and ($mod_core_lib_equality.equal (t.stream, reads.suppliedStream), rt.queryMatches (query, t)),
              reads.events)),
          writes : ([] as any)}} as any)));
}

/**
 * Read Event (read_event): Operation 28 (answer: event, the event, where its stream matches); Operation 29 (answer: none, where the lookup by key finds none or a record whose stream does not match; a blank or malformed event id, a malformed supplied stream included, which the lookup admits to no record); Operation 30 (frame: the action writes nothing); answer: event | none (Read Event's signature block)
 */
export function readEvent (rt: $type_event_log_seam.Runtime, reads: $type_event_log_seam.Read, eventId: string) : any {
  const lookupEvent = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.eventId, eventId), reads.events);
  return $mod_core_lib_optionals.match (
    lookupEvent,
    () => ({
      tag : "right",
      value : {
        answer : ({
          tag : "none"} as any),
        writes : ([] as any)}} as any),
    (event: any) => $mod_core_lib_logic.ifElse (
      $mod_core_lib_equality.equal (event.stream, reads.suppliedStream),
      () => ({
        tag : "right",
        value : {
          answer : ({
            tag : "event",
            value : event} as any),
          writes : ([] as any)}} as any),
      () => ({
        tag : "right",
        value : {
          answer : ({
            tag : "none"} as any),
          writes : ([] as any)}} as any)));
}
