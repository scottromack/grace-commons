(* Generated from library/atoms/event-log.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.event_log_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.event_log grace.event_log_seam grace.event_log_service.

(* Operation 5: IF data EXCEEDS the max payload size THEN [Append] MUST answer invalid-payload. *)
Definition operation_5 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (data : string),
    (* not Operation 25: the supplied stream is malformed *)
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = false ->
    (* Operation 5: data EXCEEDS the max payload size *)
    (grace.event_log_seam.runtime_byteLength rt data > (grace.event_log_seam.runtime_maxPayloadSize rt))%Z ->
    grace.event_log_service.append rt reads data = inl (grace.event_log_seam.AppendRejection_InvalidPayload tt).

(* Operation 22: IF data is omitted OR data is malformed THEN [Append] MUST answer invalid-payload. *)
Definition operation_22 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (data : string),
    (* not Operation 25: the supplied stream is malformed *)
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = false ->
    (* Operation 22: data is omitted OR data is malformed *)
    (grace.event_log_seam.runtime_isOmittedBytes rt data = true \/ grace.event_log_seam.runtime_isMalformedBytes rt data = true) ->
    grace.event_log_service.append rt reads data = inl (grace.event_log_seam.AppendRejection_InvalidPayload tt).

(* Operation 25: IF the supplied stream is malformed THEN [Append] MUST answer invalid-stream. *)
Definition operation_25 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (data : string),
    (* Operation 25: the supplied stream is malformed *)
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = true ->
    grace.event_log_service.append rt reads data = inl (grace.event_log_seam.AppendRejection_InvalidStream tt).

(* Operation 15: IF the query is malformed THEN [Read] MUST answer invalid-query. *)
Definition operation_15 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (query : grace.event_log_seam.Query),
    (* not Operation 27: the supplied stream is malformed *)
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = false ->
    (* Operation 15: the query is malformed *)
    grace.event_log_seam.runtime_isMalformedQuery rt query = true ->
    grace.event_log_service.read rt reads query = inl (grace.event_log_seam.ReadRejection_InvalidQuery tt).

(* Operation 27: IF the supplied stream is malformed THEN [Read] MUST answer invalid-stream. *)
Definition operation_27 : Prop :=
  forall (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (query : grace.event_log_seam.Query),
    (* Operation 27: the supplied stream is malformed *)
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = true ->
    grace.event_log_service.read rt reads query = inl (grace.event_log_seam.ReadRejection_InvalidStream tt).
