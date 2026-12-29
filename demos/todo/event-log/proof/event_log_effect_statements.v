(* Generated from library/atoms/event-log.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.event_log_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.event_log grace.event_log_seam grace.event_log_service.

(* State 6: [Append] MUST replace the next sequence number of the supplied stream with the following sequence number. *)
Definition state_6 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (data : string) (nextSequenceNumber : Z),
    (* an admitted call *)
    (* not Operation 25: the supplied stream is malformed *)
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = false ->
    (* not Operation 5: data EXCEEDS the max payload size *)
    (grace.event_log_seam.runtime_byteLength rt data <= (grace.event_log_seam.runtime_maxPayloadSize rt))%Z ->
    (* not Operation 22: data is omitted OR data is malformed *)
    grace.event_log_seam.runtime_isOmittedBytes rt data = false ->
    grace.event_log_seam.runtime_isMalformedBytes rt data = false ->
    (* the next sequence number of the supplied stream: the first row of the read's eventLogStreams that carries it, or, where none does, one (State 5) *)
    (exists (row_before row_after : list grace.event_log.EventLogStream) (row : grace.event_log.EventLogStream), grace.event_log_seam.read_eventLogStreams reads = row_before ++ row :: row_after /\ Forall (fun r : grace.event_log.EventLogStream => grace.event_log.eventLogStream_stream r <> (grace.event_log_seam.read_suppliedStream reads)) row_before /\ grace.event_log.eventLogStream_stream row = (grace.event_log_seam.read_suppliedStream reads) /\ nextSequenceNumber = grace.event_log.eventLogStream_nextSequenceNumber row) \/ (Forall (fun r : grace.event_log.EventLogStream => grace.event_log.eventLogStream_stream r <> (grace.event_log_seam.read_suppliedStream reads)) (grace.event_log_seam.read_eventLogStreams reads) /\ nextSequenceNumber = 1%Z) ->
    exists out : grace.event_log_seam.AppendOutcome,
      grace.event_log_service.append rt reads data = inr out /\
      (* State 6: the call writes a row for the supplied stream, and every row for it the call writes carries the next sequence number it is given *)
      (exists w : grace.event_log.EventLogStream, In (grace.event_log_seam.Write_EventLogStream w) (grace.event_log_seam.appendOutcome_writes out) /\ grace.event_log.eventLogStream_stream w = (grace.event_log_seam.read_suppliedStream reads)) /\
      (forall w : grace.event_log.EventLogStream, In (grace.event_log_seam.Write_EventLogStream w) (grace.event_log_seam.appendOutcome_writes out) -> grace.event_log.eventLogStream_stream w = (grace.event_log_seam.read_suppliedStream reads) -> grace.event_log.eventLogStream_nextSequenceNumber w = (nextSequenceNumber + 1)%Z).

(* State 10: [Append] MUST leave the next sequence number of EVERY stream other than the supplied stream. *)
Definition state_10 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (data : string),
    (* an admitted call *)
    (* not Operation 25: the supplied stream is malformed *)
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = false ->
    (* not Operation 5: data EXCEEDS the max payload size *)
    (grace.event_log_seam.runtime_byteLength rt data <= (grace.event_log_seam.runtime_maxPayloadSize rt))%Z ->
    (* not Operation 22: data is omitted OR data is malformed *)
    grace.event_log_seam.runtime_isOmittedBytes rt data = false ->
    grace.event_log_seam.runtime_isMalformedBytes rt data = false ->
    exists out : grace.event_log_seam.AppendOutcome,
      grace.event_log_service.append rt reads data = inr out /\
      (* State 10: every row the call writes for a stream other than the supplied stream is one the read holds, unchanged *)
      (forall w : grace.event_log.EventLogStream, In (grace.event_log_seam.Write_EventLogStream w) (grace.event_log_seam.appendOutcome_writes out) -> grace.event_log.eventLogStream_stream w <> (grace.event_log_seam.read_suppliedStream reads) -> In w (grace.event_log_seam.read_eventLogStreams reads)).

(* Operation 1: [Append] MUST record EXACTLY ONE event per successful call, the event carrying the next sequence number of the supplied stream. *)
Definition operation_1 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (data : string) (nextSequenceNumber : Z),
    (* an admitted call *)
    (* not Operation 25: the supplied stream is malformed *)
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = false ->
    (* not Operation 5: data EXCEEDS the max payload size *)
    (grace.event_log_seam.runtime_byteLength rt data <= (grace.event_log_seam.runtime_maxPayloadSize rt))%Z ->
    (* not Operation 22: data is omitted OR data is malformed *)
    grace.event_log_seam.runtime_isOmittedBytes rt data = false ->
    grace.event_log_seam.runtime_isMalformedBytes rt data = false ->
    (* the next sequence number of the supplied stream: the first row of the read's eventLogStreams that carries it, or, where none does, one (State 5) *)
    (exists (row_before row_after : list grace.event_log.EventLogStream) (row : grace.event_log.EventLogStream), grace.event_log_seam.read_eventLogStreams reads = row_before ++ row :: row_after /\ Forall (fun r : grace.event_log.EventLogStream => grace.event_log.eventLogStream_stream r <> (grace.event_log_seam.read_suppliedStream reads)) row_before /\ grace.event_log.eventLogStream_stream row = (grace.event_log_seam.read_suppliedStream reads) /\ nextSequenceNumber = grace.event_log.eventLogStream_nextSequenceNumber row) \/ (Forall (fun r : grace.event_log.EventLogStream => grace.event_log.eventLogStream_stream r <> (grace.event_log_seam.read_suppliedStream reads)) (grace.event_log_seam.read_eventLogStreams reads) /\ nextSequenceNumber = 1%Z) ->
    exists out : grace.event_log_seam.AppendOutcome,
      grace.event_log_service.append rt reads data = inr out /\
      (* Operation 1: the call writes exactly one event, carrying the sequence number it is given *)
      List.length (List.filter (fun w => match w with grace.event_log_seam.Write_Record _ => true | _ => false end) (grace.event_log_seam.appendOutcome_writes out)) = 1 /\
      (forall w : grace.event_log.Event, In (grace.event_log_seam.Write_Record w) (grace.event_log_seam.appendOutcome_writes out) -> grace.event_log.event_sequenceNumber w = nextSequenceNumber).

(* Operation 2: [Append] MUST stamp recording instant from the injected now. *)
Definition operation_2 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (data : string),
    (* an admitted call *)
    (* not Operation 25: the supplied stream is malformed *)
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = false ->
    (* not Operation 5: data EXCEEDS the max payload size *)
    (grace.event_log_seam.runtime_byteLength rt data <= (grace.event_log_seam.runtime_maxPayloadSize rt))%Z ->
    (* not Operation 22: data is omitted OR data is malformed *)
    grace.event_log_seam.runtime_isOmittedBytes rt data = false ->
    grace.event_log_seam.runtime_isMalformedBytes rt data = false ->
    exists out : grace.event_log_seam.AppendOutcome,
      grace.event_log_service.append rt reads data = inr out /\
      (* Operation 2: every event the call writes carries the recording instant it is given, and it writes one at least *)
      (exists w : grace.event_log.Event, In (grace.event_log_seam.Write_Record w) (grace.event_log_seam.appendOutcome_writes out)) /\
      (forall w : grace.event_log.Event, In (grace.event_log_seam.Write_Record w) (grace.event_log_seam.appendOutcome_writes out) -> grace.event_log.event_recordedAt w = grace.event_log_seam.read_now reads).

(* Operation 24: [Append] MUST give the event the supplied stream. *)
Definition operation_24 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (data : string),
    (* an admitted call *)
    (* not Operation 25: the supplied stream is malformed *)
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = false ->
    (* not Operation 5: data EXCEEDS the max payload size *)
    (grace.event_log_seam.runtime_byteLength rt data <= (grace.event_log_seam.runtime_maxPayloadSize rt))%Z ->
    (* not Operation 22: data is omitted OR data is malformed *)
    grace.event_log_seam.runtime_isOmittedBytes rt data = false ->
    grace.event_log_seam.runtime_isMalformedBytes rt data = false ->
    exists out : grace.event_log_seam.AppendOutcome,
      grace.event_log_service.append rt reads data = inr out /\
      (* Operation 24: every event the call writes carries the stream it is given, and it writes one at least *)
      (exists w : grace.event_log.Event, In (grace.event_log_seam.Write_Record w) (grace.event_log_seam.appendOutcome_writes out)) /\
      (forall w : grace.event_log.Event, In (grace.event_log_seam.Write_Record w) (grace.event_log_seam.appendOutcome_writes out) -> grace.event_log.event_stream w = (grace.event_log_seam.read_suppliedStream reads)).
