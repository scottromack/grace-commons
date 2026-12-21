(* Generated from library/atoms/ordering.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.ordering.
Record Event : Type := Build_Event {
event_action : string ;
event_entry : grace.ordering.Entry ;
}.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.ordering.Entry) , Write
| Write_Append : forall (_ : grace.ordering_seam.Event) , Write
| Write_TakeOut : forall (_ : grace.ordering.Entry) , Write.

Record MoveItemOutcome : Type := Build_MoveItemOutcome {
moveItemOutcome_answer : Z ;
moveItemOutcome_writes : (list) (grace.ordering_seam.Write) ;
}.

Inductive MoveItemRejection : Type :=
| MoveItemRejection_InvalidRequest : forall (_ : unit) , MoveItemRejection
| MoveItemRejection_InvalidId : forall (_ : unit) , MoveItemRejection
| MoveItemRejection_UnknownItem : forall (_ : unit) , MoveItemRejection
| MoveItemRejection_InvalidPlace : forall (_ : unit) , MoveItemRejection.

Record PlaceItemOutcome : Type := Build_PlaceItemOutcome {
placeItemOutcome_answer : Z ;
placeItemOutcome_writes : (list) (grace.ordering_seam.Write) ;
}.

Inductive PlaceItemRejection : Type :=
| PlaceItemRejection_InvalidRequest : forall (_ : unit) , PlaceItemRejection
| PlaceItemRejection_InvalidId : forall (_ : unit) , PlaceItemRejection.

Record Read : Type := Build_Read {
read_now : string ;
read_entries : (list) (grace.ordering.Entry) ;
}.

Record ReadOrderOutcome : Type := Build_ReadOrderOutcome {
readOrderOutcome_answer : (list) (string) ;
readOrderOutcome_writes : (list) (grace.ordering_seam.Write) ;
}.

Record RemoveItemEverywhereOutcome : Type := Build_RemoveItemEverywhereOutcome {
removeItemEverywhereOutcome_answer : string ;
removeItemEverywhereOutcome_writes : (list) (grace.ordering_seam.Write) ;
}.

Inductive RemoveItemEverywhereRejection : Type :=
| RemoveItemEverywhereRejection_InvalidRequest : forall (_ : unit) , RemoveItemEverywhereRejection
| RemoveItemEverywhereRejection_InvalidId : forall (_ : unit) , RemoveItemEverywhereRejection.

Record RemoveItemOutcome : Type := Build_RemoveItemOutcome {
removeItemOutcome_answer : string ;
removeItemOutcome_writes : (list) (grace.ordering_seam.Write) ;
}.

Inductive RemoveItemRejection : Type :=
| RemoveItemRejection_InvalidRequest : forall (_ : unit) , RemoveItemRejection
| RemoveItemRejection_InvalidId : forall (_ : unit) , RemoveItemRejection.

Record RemoveListSequenceOutcome : Type := Build_RemoveListSequenceOutcome {
removeListSequenceOutcome_answer : string ;
removeListSequenceOutcome_writes : (list) (grace.ordering_seam.Write) ;
}.

Inductive RemoveListSequenceRejection : Type :=
| RemoveListSequenceRejection_InvalidRequest : forall (_ : unit) , RemoveListSequenceRejection
| RemoveListSequenceRejection_InvalidId : forall (_ : unit) , RemoveListSequenceRejection.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_isMalformedInt : forall (_ : Z) , bool ;
runtime_isBlankInt : forall (_ : Z) , bool ;
}.

