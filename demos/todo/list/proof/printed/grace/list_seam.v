(* Generated from library/atoms/list.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.list.
Record Event : Type := Build_Event {
event_action : string ;
event_list_ : grace.list.List ;
}.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.list.List) , Write
| Write_Append : forall (_ : grace.list_seam.Event) , Write
| Write_TakeOut : forall (_ : string) , Write.

Record DeleteListOutcome : Type := Build_DeleteListOutcome {
deleteListOutcome_answer : string ;
deleteListOutcome_writes : (list) (grace.list_seam.Write) ;
}.

Inductive DeleteListRejection : Type :=
| DeleteListRejection_InvalidRequest : forall (_ : unit) , DeleteListRejection
| DeleteListRejection_InvalidId : forall (_ : unit) , DeleteListRejection.

Record MakeListOutcome : Type := Build_MakeListOutcome {
makeListOutcome_answer : string ;
makeListOutcome_writes : (list) (grace.list_seam.Write) ;
}.

Inductive MakeListRejection : Type :=
| MakeListRejection_InvalidRequest : forall (_ : unit) , MakeListRejection
| MakeListRejection_InvalidName : forall (_ : unit) , MakeListRejection
| MakeListRejection_InvalidAuthor : forall (_ : unit) , MakeListRejection.

Record Read : Type := Build_Read {
read_now : string ;
read_allocatedListId : string ;
read_lists : (list) (grace.list.List) ;
}.

Record ReadListFound : Type := Build_ReadListFound {
readListFound_name : string ;
readListFound_author : string ;
}.

Inductive ReadListAnswer : Type :=
| ReadListAnswer_Found : forall (_ : grace.list_seam.ReadListFound) , ReadListAnswer
| ReadListAnswer_None : forall (_ : unit) , ReadListAnswer.

Record ReadListOutcome : Type := Build_ReadListOutcome {
readListOutcome_answer : grace.list_seam.ReadListAnswer ;
readListOutcome_writes : (list) (grace.list_seam.Write) ;
}.

Record RenameListOutcome : Type := Build_RenameListOutcome {
renameListOutcome_answer : string ;
renameListOutcome_writes : (list) (grace.list_seam.Write) ;
}.

Inductive RenameListRejection : Type :=
| RenameListRejection_InvalidRequest : forall (_ : unit) , RenameListRejection
| RenameListRejection_InvalidId : forall (_ : unit) , RenameListRejection
| RenameListRejection_InvalidName : forall (_ : unit) , RenameListRejection
| RenameListRejection_UnknownList : forall (_ : unit) , RenameListRejection.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_stringCap : Z ;
}.

