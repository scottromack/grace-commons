(* Generated from library/atoms/event-log.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.event_log_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.event_log grace.event_log_seam grace.event_log_service.
Require Import Stdlib.Sorting.Sorted.   (* a list in one strict order *)

(* Identity 5: The atom MUST NOT reuse an event id. Owed by the atom's invariants: a later form proves that every action keeps it. *)
Definition identity_5 (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) : Prop :=
  forall a b : grace.event_log.Event, In a (grace.event_log_seam.read_events reads) -> In b (grace.event_log_seam.read_events reads) -> grace.event_log.event_eventId a = grace.event_log.event_eventId b -> a = b.

(* Execution Contract Database 8: a read lists each event once, no two entries of it carry one event id. Owed by the store: a write keeps it, which no statement of this folder says. *)
Definition event_ids_listed_once (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) : Prop :=
  NoDup (List.map (fun o : grace.event_log.Event => grace.event_log.event_eventId o) (grace.event_log_seam.read_events reads)).

(* Invariant 3.1: Two distinct landed events of one stream MUST NOT share a sequence number. Owed by the atom's invariants: a later form proves that every action keeps it. *)
Definition invariant_3_1 (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) : Prop :=
  forall a b : grace.event_log.Event, In a (grace.event_log_seam.read_events reads) -> In b (grace.event_log_seam.read_events reads) -> grace.event_log.event_stream a = grace.event_log.event_stream b -> grace.event_log.event_sequenceNumber a = grace.event_log.event_sequenceNumber b -> a = b.

(* Operation 4: [Append] MUST answer event id. *)
Definition operation_4 : Prop :=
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
      (* Operation 4: the call answers Appended, carrying the event id of the event it writes, and it writes one at least *)
      (exists w : grace.event_log.Event, In (grace.event_log_seam.Write_Record w) (grace.event_log_seam.appendOutcome_writes out)) /\
      (forall w : grace.event_log.Event, In (grace.event_log_seam.Write_Record w) (grace.event_log_seam.appendOutcome_writes out) -> match grace.event_log_seam.appendOutcome_answer out with grace.event_log_seam.AppendAnswer_Appended a => grace.event_log_seam.appendAppended_eventId a = grace.event_log.event_eventId w end).

(* Operation 23: [Append] MUST answer the event's sequence number. *)
Definition operation_23 : Prop :=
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
      (* Operation 23: the call answers Appended, carrying the sequence number of the event it writes, and it writes one at least *)
      (exists w : grace.event_log.Event, In (grace.event_log_seam.Write_Record w) (grace.event_log_seam.appendOutcome_writes out)) /\
      (forall w : grace.event_log.Event, In (grace.event_log_seam.Write_Record w) (grace.event_log_seam.appendOutcome_writes out) -> match grace.event_log_seam.appendOutcome_answer out with grace.event_log_seam.AppendAnswer_Appended a => grace.event_log_seam.appendAppended_sequenceNumber a = grace.event_log.event_sequenceNumber w end).

(* Operation 16: [Read] MUST answer an empty sequence for a well-formed query matching nothing. *)
Definition operation_16 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (query : grace.event_log_seam.Query),
    (* an admitted call *)
    (* not Operation 27: the supplied stream is malformed *)
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = false ->
    (* not Operation 15: the query is malformed *)
    grace.event_log_seam.runtime_isMalformedQuery rt query = false ->
    (* Operation 16: the query matches no event the read holds *)
    (forall e : grace.event_log.Event, In e (grace.event_log_seam.read_events reads) -> grace.event_log_seam.runtime_queryMatches rt query e = false) ->
    exists out : grace.event_log_seam.ReadOutcome,
      grace.event_log_service.read rt reads query = inr out /\
      (* Operation 16: the call answers an empty sequence *)
      (grace.event_log_seam.readOutcome_answer out) = nil.

(* Operation 28: IF a landed event of the supplied stream carries the event id the call carries THEN [Read Event] MUST answer the event. *)
Definition operation_28 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (eventId : string) (event : grace.event_log.Event),
    (* an admitted call *)
    (* owed by the atom's invariants: Identity 5 *)
    identity_5 rt reads ->
    (* Operation 28: a landed event of the supplied stream carries the event id the call carries; any event the read holds that does *)
    In event (grace.event_log_seam.read_events reads) ->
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

Section AnyBuild.
Variable read : forall (_ : grace.event_log_seam.Runtime) , forall (_ : grace.event_log_seam.Read) , forall (_ : grace.event_log_seam.Query) , (sum) (grace.event_log_seam.ReadRejection) (grace.event_log_seam.ReadOutcome).

(* Invariant 5.1, 5.2 and 5.4: A read that takes a query MUST answer EVERY landed event of the supplied stream the read's query matches. A read MUST answer the events by sequence number, rising. A read MUST NOT answer an event of a stream other than the supplied stream. *)
Definition invariant_5_1_5_2_and_5_4 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (query : grace.event_log_seam.Query),
    (* an admitted call *)
    (* owed by the store: Execution Contract Database 8: a read lists each event once, no two entries of it carry one event id *)
    event_ids_listed_once rt reads ->
    (* owed by the atom's invariants: Invariant 3.1 *)
    invariant_3_1 rt reads ->
    (* not Operation 27: the supplied stream is malformed *)
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = false ->
    (* not Operation 15: the query is malformed *)
    grace.event_log_seam.runtime_isMalformedQuery rt query = false ->
    exists out : grace.event_log_seam.ReadOutcome,
      read rt reads query = inr out /\
      (* Invariant 5.1, 5.2 and 5.4: the call answers the events of the supplied stream the query matches, the read's, by sequence number rising *)
      Stdlib.Sorting.Sorted.StronglySorted (fun a b : grace.event_log.Event => (grace.event_log.event_sequenceNumber a < grace.event_log.event_sequenceNumber b)%Z) (grace.event_log_seam.readOutcome_answer out) /\
      forall e : grace.event_log.Event, In e (grace.event_log_seam.readOutcome_answer out) <-> In e (grace.event_log_seam.read_events reads) /\ grace.event_log.event_stream e = (grace.event_log_seam.read_suppliedStream reads) /\ grace.event_log_seam.runtime_queryMatches rt query e = true.

End AnyBuild.
