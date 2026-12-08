(* Generated from library/atoms/notification.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.notification.
Record Event : Type := Build_Event {
event_action : string ;
event_notification : grace.notification.Notification ;
}.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.notification.Notification) , Write
| Write_Append : forall (_ : grace.notification_seam.Event) , Write
| Write_TakeOut : forall (_ : string) , Write.

Record CreateOutcome : Type := Build_CreateOutcome {
createOutcome_answer : string ;
createOutcome_writes : (list) (grace.notification_seam.Write) ;
}.

Inductive CreateRejection : Type :=
| CreateRejection_InvalidRequest : forall (_ : unit) , CreateRejection.

Record DeliverOutcome : Type := Build_DeliverOutcome {
deliverOutcome_answer : string ;
deliverOutcome_writes : (list) (grace.notification_seam.Write) ;
}.

Inductive DeliverRejection : Type :=
| DeliverRejection_NotKnown : forall (_ : unit) , DeliverRejection
| DeliverRejection_NotPending : forall (_ : unit) , DeliverRejection.

Record ExpireOutcome : Type := Build_ExpireOutcome {
expireOutcome_answer : string ;
expireOutcome_writes : (list) (grace.notification_seam.Write) ;
}.

Inductive ExpireRejection : Type :=
| ExpireRejection_NotKnown : forall (_ : unit) , ExpireRejection
| ExpireRejection_NotPending : forall (_ : unit) , ExpireRejection.

Record FailOutcome : Type := Build_FailOutcome {
failOutcome_answer : string ;
failOutcome_writes : (list) (grace.notification_seam.Write) ;
}.

Inductive FailRejection : Type :=
| FailRejection_NotKnown : forall (_ : unit) , FailRejection
| FailRejection_NotPending : forall (_ : unit) , FailRejection.

Record PendingForOutcome : Type := Build_PendingForOutcome {
pendingForOutcome_answer : (list) (string) ;
pendingForOutcome_writes : (list) (grace.notification_seam.Write) ;
}.

Record Read : Type := Build_Read {
read_now : string ;
read_allocatedNotificationId : string ;
read_notifications : (list) (grace.notification.Notification) ;
}.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_stringCap : Z ;
runtime_instantKey : forall (_ : string) , string ;
runtime_instantMinus : forall (_ : string) , forall (_ : string) , string ;
}.

Record StatusOfOutcome : Type := Build_StatusOfOutcome {
statusOfOutcome_answer : grace.notification.Notification ;
statusOfOutcome_writes : (list) (grace.notification_seam.Write) ;
}.

Inductive StatusOfRejection : Type :=
| StatusOfRejection_NotKnown : forall (_ : unit) , StatusOfRejection.

