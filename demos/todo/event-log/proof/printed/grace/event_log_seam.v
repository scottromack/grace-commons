(* Generated from library/atoms/event-log.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.event_log.
Record AppendAppended : Type := Build_AppendAppended {
appendAppended_eventId : string ;
appendAppended_sequenceNumber : Z ;
}.

Inductive AppendAnswer : Type :=
| AppendAnswer_Appended : forall (_ : grace.event_log_seam.AppendAppended) , AppendAnswer.

Inductive Event : Type :=
| Build_Event : forall (_ : string) , forall (_ : grace.event_log.Event) , Event.

Definition event_action (r_ : Event) := match r_ with
| Build_Event f0 f1 => f0
end.

Definition event_event (r_ : Event) := match r_ with
| Build_Event f0 f1 => f1
end.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.event_log.Event) , Write
| Write_Append : forall (_ : grace.event_log_seam.Event) , Write
| Write_TakeOut : forall (_ : string) , Write
| Write_EventLogStream : forall (_ : grace.event_log.EventLogStream) , Write.

Record AppendOutcome : Type := Build_AppendOutcome {
appendOutcome_answer : grace.event_log_seam.AppendAnswer ;
appendOutcome_writes : (list) (grace.event_log_seam.Write) ;
}.

Inductive AppendRejection : Type :=
| AppendRejection_InvalidStream : forall (_ : unit) , AppendRejection
| AppendRejection_InvalidPayload : forall (_ : unit) , AppendRejection.

Definition Query : Type := string.

Record Read : Type := Build_Read {
read_now : string ;
read_allocatedEventId : string ;
read_events : (list) (grace.event_log.Event) ;
read_suppliedStream : string ;
read_eventLogStreams : (list) (grace.event_log.EventLogStream) ;
}.

Inductive ReadEventAnswer : Type :=
| ReadEventAnswer_Event : forall (_ : grace.event_log.Event) , ReadEventAnswer
| ReadEventAnswer_None : forall (_ : unit) , ReadEventAnswer.

Record ReadEventOutcome : Type := Build_ReadEventOutcome {
readEventOutcome_answer : grace.event_log_seam.ReadEventAnswer ;
readEventOutcome_writes : (list) (grace.event_log_seam.Write) ;
}.

Record ReadOutcome : Type := Build_ReadOutcome {
readOutcome_answer : (list) (grace.event_log.Event) ;
readOutcome_writes : (list) (grace.event_log_seam.Write) ;
}.

Inductive ReadRejection : Type :=
| ReadRejection_InvalidStream : forall (_ : unit) , ReadRejection
| ReadRejection_InvalidQuery : forall (_ : unit) , ReadRejection.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_maxPayloadSize : Z ;
runtime_isMalformedQuery : forall (_ : grace.event_log_seam.Query) , bool ;
runtime_queryMatches : forall (_ : grace.event_log_seam.Query) , forall (_ : grace.event_log.Event) , bool ;
runtime_isMalformedSuppliedStream : forall (_ : string) , bool ;
runtime_isOmittedBytes : forall (_ : string) , bool ;
runtime_isMalformedBytes : forall (_ : string) , bool ;
runtime_byteLength : forall (_ : string) , Z ;
}.

