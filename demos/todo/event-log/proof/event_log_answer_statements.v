(* Generated from library/atoms/event-log.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.event_log_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.event_log grace.event_log_seam grace.event_log_service.

(* Operation 4: [Append] MUST answer event id. *)
Definition operation_4 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (data : string),
    (* an admitted call *)
    (* not Operation 25: the supplied stream is malformed *)
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = false ->
    (* not Operation 5: data EXCEEDS the payload cap *)
    (grace.event_log_seam.runtime_byteLength rt data <= (grace.event_log_seam.runtime_payloadCap rt))%Z ->
    (* not Operation 22: data is omitted OR data is malformed *)
    grace.event_log_seam.runtime_isOmittedBytes rt data = false ->
    grace.event_log_seam.runtime_isMalformedBytes rt data = false ->
    exists out : grace.event_log_seam.AppendOutcome,
      grace.event_log_service.append rt reads data = inr out /\
      (* Operation 4: the call answers Appended, carrying the event id of the event it writes, and it writes one at least *)
      (exists w : grace.event_log.Event, In (grace.event_log_seam.Write_Record w) (grace.event_log_seam.appendOutcome_writes out)) /\
      (forall w : grace.event_log.Event, In (grace.event_log_seam.Write_Record w) (grace.event_log_seam.appendOutcome_writes out) -> match grace.event_log_seam.appendOutcome_answer out with grace.event_log_seam.AppendAnswer_Appended a => grace.event_log_seam.appendAppended_eventId a = grace.event_log.event_eventId w end).

(* Operation 23: [Append] MUST answer the event's sequence number. *)
Definition operation_23 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (data : string),
    (* an admitted call *)
    (* not Operation 25: the supplied stream is malformed *)
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = false ->
    (* not Operation 5: data EXCEEDS the payload cap *)
    (grace.event_log_seam.runtime_byteLength rt data <= (grace.event_log_seam.runtime_payloadCap rt))%Z ->
    (* not Operation 22: data is omitted OR data is malformed *)
    grace.event_log_seam.runtime_isOmittedBytes rt data = false ->
    grace.event_log_seam.runtime_isMalformedBytes rt data = false ->
    exists out : grace.event_log_seam.AppendOutcome,
      grace.event_log_service.append rt reads data = inr out /\
      (* Operation 23: the call answers Appended, carrying the sequence number of the event it writes, and it writes one at least *)
      (exists w : grace.event_log.Event, In (grace.event_log_seam.Write_Record w) (grace.event_log_seam.appendOutcome_writes out)) /\
      (forall w : grace.event_log.Event, In (grace.event_log_seam.Write_Record w) (grace.event_log_seam.appendOutcome_writes out) -> match grace.event_log_seam.appendOutcome_answer out with grace.event_log_seam.AppendAnswer_Appended a => grace.event_log_seam.appendAppended_sequenceNumber a = grace.event_log.event_sequenceNumber w end).

(* Operation 28: IF a landed event of the supplied stream carries the event id the call carries THEN [Read Event] MUST answer the event. *)
Definition operation_28 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (eventId : string) (before after : list grace.event_log.Event) (event : grace.event_log.Event),
    (* an admitted call *)
    (* Operation 28: a landed event of the supplied stream carries the event id the call carries; the event the call addresses: the first of the read's events that carries the event id the call carries *)
    grace.event_log_seam.read_events reads = before ++ event :: after ->
    Forall (fun r : grace.event_log.Event => grace.event_log.event_eventId r <> eventId) before ->
    grace.event_log.event_eventId event = eventId ->
    grace.event_log.event_stream event = (grace.event_log_seam.read_suppliedStream reads) ->
    exists out : grace.event_log_seam.ReadEventOutcome,
      grace.event_log_service.readEvent rt reads eventId = inr out /\
      (* Operation 28: the call answers event, carrying the event the call addresses *)
      grace.event_log_seam.readEventOutcome_answer out = (grace.event_log_seam.ReadEventAnswer_Event event).

(* Operation 29: IF no landed event of the supplied stream carries the event id the call carries THEN [Read Event] MUST answer none, a blank or malformed event id and a malformed supplied stream included. *)
Definition operation_29 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (eventId : string),
    (* an admitted call *)
    (* Operation 29: no landed event of the supplied stream carries the event id the call carries *)
    ~ (exists o : grace.event_log.Event, In o (grace.event_log_seam.read_events reads) /\ grace.event_log.event_stream o = (grace.event_log_seam.read_suppliedStream reads) /\ grace.event_log.event_eventId o = eventId) ->
    exists out : grace.event_log_seam.ReadEventOutcome,
      grace.event_log_service.readEvent rt reads eventId = inr out /\
      (* Operation 29: the call answers none *)
      grace.event_log_seam.readEventOutcome_answer out = (grace.event_log_seam.ReadEventAnswer_None tt).
