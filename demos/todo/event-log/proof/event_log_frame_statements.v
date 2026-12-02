(* Generated from library/atoms/event-log.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.event_log_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.event_log grace.event_log_seam grace.event_log_service.

(* Operation 6: IF data is empty THEN [Append] MUST NOT answer invalid-payload. *)
Definition operation_6 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (data : string),
    (* every call *)
    (* Operation 6: data is empty *)
    (grace.event_log_seam.runtime_byteLength rt data = 0)%Z ->
    match grace.event_log_service.append rt reads data with
    | inl r => (* Operation 6: the call is not refused invalid-payload *)
        r <> (grace.event_log_seam.AppendRejection_InvalidPayload tt)
    | inr _ => True
    end.

(* Operation 17: [Read] MUST NOT write. *)
Definition operation_17 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (query : grace.event_log_seam.Query),
    (* every call *)
    match grace.event_log_service.read rt reads query with
    | inr out => (* Operation 17: the call writes nothing *)
        grace.event_log_seam.readOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 30: [Read Event] MUST NOT write. *)
Definition operation_30 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (eventId : string),
    (* every call *)
    match grace.event_log_service.readEvent rt reads eventId with
    | inr out => (* Operation 30: the call writes nothing *)
        grace.event_log_seam.readEventOutcome_writes out = nil
    | inl _ => True
    end.
