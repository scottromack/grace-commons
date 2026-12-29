(* Generated from library/atoms/assignment.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.assignment.
Inductive ActiveForAnswer : Type :=
| ActiveForAnswer_Assignment : forall (_ : grace.assignment.Assignment) , ActiveForAnswer
| ActiveForAnswer_None : forall (_ : unit) , ActiveForAnswer.

Record Event : Type := Build_Event {
event_action : string ;
event_assignment : grace.assignment.Assignment ;
}.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.assignment.Assignment) , Write
| Write_Append : forall (_ : grace.assignment_seam.Event) , Write
| Write_TakeOut : forall (_ : string) , Write.

Record ActiveForOutcome : Type := Build_ActiveForOutcome {
activeForOutcome_answer : grace.assignment_seam.ActiveForAnswer ;
activeForOutcome_writes : (list) (grace.assignment_seam.Write) ;
}.

Record AssignOutcome : Type := Build_AssignOutcome {
assignOutcome_answer : string ;
assignOutcome_writes : (list) (grace.assignment_seam.Write) ;
}.

Inductive AssignRejection : Type :=
| AssignRejection_InvalidRequest : forall (_ : unit) , AssignRejection
| AssignRejection_AlreadyAssigned : forall (_ : unit) , AssignRejection.

Record HistoryForOutcome : Type := Build_HistoryForOutcome {
historyForOutcome_answer : (list) (grace.assignment.Assignment) ;
historyForOutcome_writes : (list) (grace.assignment_seam.Write) ;
}.

Record Read : Type := Build_Read {
read_now : string ;
read_allocatedAssignmentId : string ;
read_assignments : (list) (grace.assignment.Assignment) ;
}.

Inductive ReadAssignmentAnswer : Type :=
| ReadAssignmentAnswer_Assignment : forall (_ : grace.assignment.Assignment) , ReadAssignmentAnswer
| ReadAssignmentAnswer_None : forall (_ : unit) , ReadAssignmentAnswer.

Record ReadAssignmentOutcome : Type := Build_ReadAssignmentOutcome {
readAssignmentOutcome_answer : grace.assignment_seam.ReadAssignmentAnswer ;
readAssignmentOutcome_writes : (list) (grace.assignment_seam.Write) ;
}.

Record ReassignForTaskOutcome : Type := Build_ReassignForTaskOutcome {
reassignForTaskOutcome_answer : string ;
reassignForTaskOutcome_writes : (list) (grace.assignment_seam.Write) ;
}.

Inductive ReassignForTaskRejection : Type :=
| ReassignForTaskRejection_NotKnown : forall (_ : unit) , ReassignForTaskRejection
| ReassignForTaskRejection_InvalidRequest : forall (_ : unit) , ReassignForTaskRejection.

Record ReassignOutcome : Type := Build_ReassignOutcome {
reassignOutcome_answer : string ;
reassignOutcome_writes : (list) (grace.assignment_seam.Write) ;
}.

Inductive ReassignRejection : Type :=
| ReassignRejection_NotKnown : forall (_ : unit) , ReassignRejection
| ReassignRejection_NotActive : forall (_ : unit) , ReassignRejection
| ReassignRejection_InvalidRequest : forall (_ : unit) , ReassignRejection.

Record RecallForTaskOutcome : Type := Build_RecallForTaskOutcome {
recallForTaskOutcome_answer : string ;
recallForTaskOutcome_writes : (list) (grace.assignment_seam.Write) ;
}.

Record RecallOutcome : Type := Build_RecallOutcome {
recallOutcome_answer : string ;
recallOutcome_writes : (list) (grace.assignment_seam.Write) ;
}.

Inductive RecallRejection : Type :=
| RecallRejection_NotKnown : forall (_ : unit) , RecallRejection
| RecallRejection_NotActive : forall (_ : unit) , RecallRejection.

Record ReleaseOutcome : Type := Build_ReleaseOutcome {
releaseOutcome_answer : string ;
releaseOutcome_writes : (list) (grace.assignment_seam.Write) ;
}.

Inductive ReleaseRejection : Type :=
| ReleaseRejection_InvalidRequest : forall (_ : unit) , ReleaseRejection
| ReleaseRejection_NotHeld : forall (_ : unit) , ReleaseRejection.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_instantKey : forall (_ : string) , string ;
runtime_instantMinus : forall (_ : string) , forall (_ : string) , string ;
}.

