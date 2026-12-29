(* Generated from library/atoms/task.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.task.
Record Event : Type := Build_Event {
event_action : string ;
event_task : grace.task.Task ;
}.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.task.Task) , Write
| Write_Append : forall (_ : grace.task_seam.Event) , Write
| Write_TakeOut : forall (_ : string) , Write.

Record AddOutcome : Type := Build_AddOutcome {
addOutcome_answer : string ;
addOutcome_writes : (list) (grace.task_seam.Write) ;
}.

Inductive AddRejection : Type :=
| AddRejection_InvalidListId : forall (_ : unit) , AddRejection
| AddRejection_InvalidDescription : forall (_ : unit) , AddRejection
| AddRejection_InvalidNote : forall (_ : unit) , AddRejection.

Record CompleteOutcome : Type := Build_CompleteOutcome {
completeOutcome_answer : string ;
completeOutcome_writes : (list) (grace.task_seam.Write) ;
}.

Inductive CompleteRejection : Type :=
| CompleteRejection_InvalidCompleter : forall (_ : unit) , CompleteRejection
| CompleteRejection_NotKnown : forall (_ : unit) , CompleteRejection
| CompleteRejection_NotPending : forall (_ : unit) , CompleteRejection.

Record DeleteListTasksOutcome : Type := Build_DeleteListTasksOutcome {
deleteListTasksOutcome_answer : (list) (string) ;
deleteListTasksOutcome_writes : (list) (grace.task_seam.Write) ;
}.

Record DeleteOutcome : Type := Build_DeleteOutcome {
deleteOutcome_answer : string ;
deleteOutcome_writes : (list) (grace.task_seam.Write) ;
}.

Inductive DeleteRejection : Type :=
| DeleteRejection_NotKnown : forall (_ : unit) , DeleteRejection.

Record EditOutcome : Type := Build_EditOutcome {
editOutcome_answer : string ;
editOutcome_writes : (list) (grace.task_seam.Write) ;
}.

Inductive EditRejection : Type :=
| EditRejection_NotKnown : forall (_ : unit) , EditRejection
| EditRejection_NotEditable : forall (_ : unit) , EditRejection
| EditRejection_InvalidDescription : forall (_ : unit) , EditRejection
| EditRejection_InvalidNote : forall (_ : unit) , EditRejection
| EditRejection_DuplicateActive : forall (_ : unit) , EditRejection.

Record MoveOutcome : Type := Build_MoveOutcome {
moveOutcome_answer : string ;
moveOutcome_writes : (list) (grace.task_seam.Write) ;
}.

Inductive MoveRejection : Type :=
| MoveRejection_NotKnown : forall (_ : unit) , MoveRejection
| MoveRejection_InvalidListId : forall (_ : unit) , MoveRejection
| MoveRejection_DuplicateActive : forall (_ : unit) , MoveRejection.

Record Read : Type := Build_Read {
read_now : string ;
read_allocatedTaskId : string ;
read_tasks : (list) (grace.task.Task) ;
}.

Record ReadActiveOutcome : Type := Build_ReadActiveOutcome {
readActiveOutcome_answer : (list) (grace.task.Task) ;
readActiveOutcome_writes : (list) (grace.task_seam.Write) ;
}.

Record ReadOutcome : Type := Build_ReadOutcome {
readOutcome_answer : (list) (grace.task.Task) ;
readOutcome_writes : (list) (grace.task_seam.Write) ;
}.

Record ReadTaskOutcome : Type := Build_ReadTaskOutcome {
readTaskOutcome_answer : grace.task.Task ;
readTaskOutcome_writes : (list) (grace.task_seam.Write) ;
}.

Inductive ReadTaskRejection : Type :=
| ReadTaskRejection_NotKnown : forall (_ : unit) , ReadTaskRejection.

Record ReopenOutcome : Type := Build_ReopenOutcome {
reopenOutcome_answer : string ;
reopenOutcome_writes : (list) (grace.task_seam.Write) ;
}.

Inductive ReopenRejection : Type :=
| ReopenRejection_NotKnown : forall (_ : unit) , ReopenRejection
| ReopenRejection_NotDone : forall (_ : unit) , ReopenRejection
| ReopenRejection_DuplicateActive : forall (_ : unit) , ReopenRejection.

Record RestoreOutcome : Type := Build_RestoreOutcome {
restoreOutcome_answer : string ;
restoreOutcome_writes : (list) (grace.task_seam.Write) ;
}.

Inductive RestoreRejection : Type :=
| RestoreRejection_NotKnown : forall (_ : unit) , RestoreRejection
| RestoreRejection_NotRemoved : forall (_ : unit) , RestoreRejection
| RestoreRejection_DuplicateActive : forall (_ : unit) , RestoreRejection.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_descriptionCap : Z ;
runtime_noteCap : Z ;
runtime_defaultWindow : string ;
runtime_isMalformedWindow : forall (_ : string) , bool ;
runtime_instantKey : forall (_ : string) , string ;
runtime_instantMinus : forall (_ : string) , forall (_ : string) , string ;
}.

