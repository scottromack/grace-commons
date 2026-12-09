(* Generated from library/atoms/due-date.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.due_date.
Record CalendarDate : Type := Build_CalendarDate {
calendarDate_year : Z ;
calendarDate_month : Z ;
calendarDate_day : Z ;
}.

Record Event : Type := Build_Event {
event_action : string ;
event_dueDate : grace.due_date.DueDate ;
}.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.due_date.DueDate) , Write
| Write_Append : forall (_ : grace.due_date_seam.Event) , Write
| Write_TakeOut : forall (_ : grace.due_date.DueDate) , Write.

Record ClearOutcome : Type := Build_ClearOutcome {
clearOutcome_answer : string ;
clearOutcome_writes : (list) (grace.due_date_seam.Write) ;
}.

Record Read : Type := Build_Read {
read_now : string ;
read_dueDates : (list) (grace.due_date.DueDate) ;
}.

Record ReadFound : Type := Build_ReadFound {
readFound_dueDay : string ;
}.

Inductive ReadAnswer : Type :=
| ReadAnswer_Found : forall (_ : grace.due_date_seam.ReadFound) , ReadAnswer
| ReadAnswer_None : forall (_ : unit) , ReadAnswer.

Record ReadOutcome : Type := Build_ReadOutcome {
readOutcome_answer : grace.due_date_seam.ReadAnswer ;
readOutcome_writes : (list) (grace.due_date_seam.Write) ;
}.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_stringCap : Z ;
runtime_readDate : forall (_ : string) , grace.due_date_seam.CalendarDate ;
}.

Record SetOutcome : Type := Build_SetOutcome {
setOutcome_answer : string ;
setOutcome_writes : (list) (grace.due_date_seam.Write) ;
}.

Inductive SetRejection : Type :=
| SetRejection_InvalidItemReference : forall (_ : unit) , SetRejection
| SetRejection_InvalidDate : forall (_ : unit) , SetRejection.

