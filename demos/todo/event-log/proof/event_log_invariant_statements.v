(* Generated from library/atoms/event-log.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.event_log_service). Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.event_log grace.event_log_seam grace.event_log_service.
Require Import event_log_answer_statements.   (* the invariants the answers take as owed *)

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. *)
Definition put_events (rs : list (grace.event_log.Event)) (w : grace.event_log_seam.Write) : list (grace.event_log.Event) :=
  match w with
  | grace.event_log_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.event_log.event_eventId o) (grace.event_log.event_eventId r))) rs
  | grace.event_log_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.event_log.event_eventId o) k)) rs
  | _ => rs
  end.
Definition put_eventLogStreams (rs : list (grace.event_log.EventLogStream)) (w : grace.event_log_seam.Write) : list (grace.event_log.EventLogStream) :=
  match w with
  | grace.event_log_seam.Write_EventLogStream r => r :: List.filter (fun o => negb (String.eqb (grace.event_log.eventLogStream_stream o) (grace.event_log.eventLogStream_stream r))) rs
  | _ => rs
  end.
Definition after (r : grace.event_log_seam.Read) (ws : list grace.event_log_seam.Write) : grace.event_log_seam.Read :=
  grace.event_log_seam.Build_Read (grace.event_log_seam.read_now r) (grace.event_log_seam.read_allocatedEventId r) (List.fold_left put_events ws (grace.event_log_seam.read_events r)) (grace.event_log_seam.read_suppliedStream r) (List.fold_left put_eventLogStreams ws (grace.event_log_seam.read_eventLogStreams r)).

(* Invariant 3.1: Two distinct landed events of one stream MUST NOT share a sequence number. *)
Definition invariant_3_1 (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) : Prop :=
  forall a b : grace.event_log.Event, In a (grace.event_log_seam.read_events reads) -> In b (grace.event_log_seam.read_events reads) -> grace.event_log.event_stream a = grace.event_log.event_stream b -> grace.event_log.event_sequenceNumber a = grace.event_log.event_sequenceNumber b -> a = b.

(* Invariant 6.1: Two events one event log carries MUST NOT share an event id. *)
Definition invariant_6_1 (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) : Prop :=
  forall a b : grace.event_log.Event, In a (grace.event_log_seam.read_events reads) -> In b (grace.event_log_seam.read_events reads) -> grace.event_log.event_eventId a = grace.event_log.event_eventId b -> a = b.

(* Identity 5, kept by [Append]: The atom MUST NOT reuse an event id. *)
Definition identity_5_kept_by_append : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (data : string) (out : grace.event_log_seam.AppendOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    grace.event_log_service.append rt reads data = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.event_log_seam.appendOutcome_writes out)).

(* Invariant 3.1, kept by [Append]: Two distinct landed events of one stream MUST NOT share a sequence number. *)
Definition invariant_3_1_kept_by_append : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (data : string) (out : grace.event_log_seam.AppendOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    grace.event_log_service.append rt reads data = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.event_log_seam.appendOutcome_writes out)).

(* Invariant 6.1, kept by [Append]: Two events one event log carries MUST NOT share an event id. *)
Definition invariant_6_1_kept_by_append : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (data : string) (out : grace.event_log_seam.AppendOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    grace.event_log_service.append rt reads data = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.event_log_seam.appendOutcome_writes out)).
