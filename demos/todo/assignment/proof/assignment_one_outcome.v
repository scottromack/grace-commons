(* Generated from library/atoms/assignment.idd by tools/grace/rocq_statements.py: any two builds that
   pass every statement of the folder about an action give the same answer and the same set of writes on every call of it,
   each through the printed function (outcome_form.v, one line an action). The statements are the printed ones, each a
   function of the build, the frame rule (Execution Contract Read 8) among them. "The same writes" is the same set: no
   statement says the order, or that a write is not repeated. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.assignment grace.assignment_seam grace.assignment_service.
Require Import assignment_statements assignment_effect_statements assignment_answer_statements assignment_frame_statements assignment_invariant_statements.
Require Import hydra.lib.base hydra.core.lib.ordering equality refusal_form outcome_form.
Require Export assignment_value_sets.
Import ListNotations.

(* What equal and gt mean on the two types the rules compare, from equality.v's statements. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

(* What it is for a build to pass [Assign]: every statement the page makes about it alone. *)
Definition passes_assign (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.AssignRejection) (grace.assignment_seam.AssignOutcome)) : Prop :=
  execution_contract_input_3_assign f /\
  operation_4 f /\
  operation_5 f /\
  operation_6 f /\
  state_5 f /\
  operation_40_assign f /\
  operation_72_assign f /\
  operation_1 f /\
  operation_2 f /\
  execution_contract_read_8_assign f /\
  invariant_1_1_kept_by_assign f /\
  invariant_6_1_kept_by_assign f /\
  invariant_8_1_kept_by_assign f /\
  invariant_8_2_kept_by_assign f.

(* [Assign]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 2 branches open (tools/grace/outcome_try.py, assignment_one_outcome_open.txt):
   - (inl (AssignRejection_AlreadyAssigned tt
   - (inr {| assignOutcome_answer := assignment_assignmentId {| assignment_taskRef := taskRef; assignment_assigneeRef := assigneeRef; assignment_assignedAt := read_now reads; assignment_recalledAt := None; assignment_transferredAt := None; assignment_status := AssignmentState_Active tt; assignment_assignmentId := read_allocatedAssignmentId reads |}; assignOutcome_writes := lists.cons_ (Write_Record {| assignment_taskRef := taskRef; assignment_assigneeRef := assigneeRef; assignment_assignedAt := read_now reads; assignment_recalledAt := None; assignment_transferredAt := None; assignment_status := Ass
   *)
Definition assign_one_outcome (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.AssignRejection) (grace.assignment_seam.AssignOutcome)) : Prop := passes_assign f ->
  forall rt reads taskRef assigneeRef, agree grace.assignment_seam.assignOutcome_answer grace.assignment_seam.assignOutcome_writes (f rt reads taskRef assigneeRef) (assign rt reads taskRef assigneeRef).

(* What it is for a build to pass [Recall]: every statement the page makes about it alone. *)
Definition passes_recall (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (grace.assignment_seam.RecallRejection) (grace.assignment_seam.RecallOutcome)) : Prop :=
  operation_8 f /\
  operation_9 f /\
  operation_10 f /\
  state_6 f /\
  operation_40_recall f /\
  operation_72_recall f /\
  operation_11 f /\
  operation_12 f /\
  execution_contract_input_4_recall f /\
  execution_contract_read_8_recall f /\
  execution_contract_read_8_fields_recall f /\
  operation_39 f /\
  invariant_1_1_kept_by_recall f /\
  invariant_6_1_kept_by_recall f /\
  invariant_8_2_kept_by_recall f /\
  invariant_2_1_unchanging_recall f.

(* [Recall]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 1 branch open (tools/grace/outcome_try.py, assignment_one_outcome_open.txt):
   - (inr {| recallOutcome_answer := "ok"; recallOutcome_writes := lists.cons_ (Write_Record {| assignment_taskRef := assignment_taskRef found; assignment_assigneeRef := assignment_assigneeRef found; assignment_assignedAt := assignment_assignedAt found; assignment_recalledAt := Some (read_now reads); assignment_transferredAt := assignment_transferredAt found; assignment_status := AssignmentState_Recalled tt; assignment_assignmentId := assignment_assignmentId found |}) (lists.cons_ (Write_Append {| event_action := "Recall"; event_assignment := {| assignment_taskRef := assignment_taskRef found; assig
   *)
Definition recall_one_outcome (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (grace.assignment_seam.RecallRejection) (grace.assignment_seam.RecallOutcome)) : Prop := passes_recall f ->
  forall rt reads assignmentId, invariant_1_1 rt reads -> agree grace.assignment_seam.recallOutcome_answer grace.assignment_seam.recallOutcome_writes (f rt reads assignmentId) (recall rt reads assignmentId).

(* What it is for a build to pass [Recall For Task]: every statement the page makes about it alone. *)
Definition passes_recall_for_task (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.RecallForTaskOutcome)) : Prop :=
  operation_72_recall_for_task f /\
  operation_49 f /\
  operation_50 f /\
  operation_53 f /\
  execution_contract_read_8_recall_for_task f /\
  operation_51 f /\
  operation_52 f /\
  invariant_1_1_kept_by_recall_for_task f /\
  invariant_6_1_kept_by_recall_for_task f /\
  invariant_8_2_kept_by_recall_for_task f.

(* [Recall For Task]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 1 branch open (tools/grace/outcome_try.py, assignment_one_outcome_open.txt):
   - (inr {| recallForTaskOutcome_answer := "ok"; recallForTaskOutcome_writes := lists.concat (lists.map (fun r : Assignment => lists.cons_ (Write_Record {| assignment_taskRef := assignment_taskRef r; assignment_assigneeRef := assignment_assigneeRef r; assignment_assignedAt := assignment_assignedAt r; assignment_recalledAt := Some (read_now reads); assignment_transferredAt := assignment_transferredAt r; assignment_status := AssignmentState_Recalled tt; assignment_assignmentId := assignment_assignmentId r |}) (lists.cons_ (Write_Append {| event_action := "Recall For Task"; event_assignment := {| ass
   *)
Definition recall_for_task_one_outcome (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.RecallForTaskOutcome)) : Prop := passes_recall_for_task f ->
  forall rt reads taskRef, agree grace.assignment_seam.recallForTaskOutcome_answer grace.assignment_seam.recallForTaskOutcome_writes (f rt reads taskRef) (recallForTask rt reads taskRef).

(* What it is for a build to pass [Release]: every statement the page makes about it alone. *)
Definition passes_release (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReleaseRejection) (grace.assignment_seam.ReleaseOutcome)) : Prop :=
  execution_contract_input_3_release f /\
  operation_64 f /\
  operation_65 f /\
  execution_contract_read_8_release f /\
  operation_70 f /\
  invariant_1_1_kept_by_release f /\
  invariant_6_1_kept_by_release f /\
  invariant_8_2_kept_by_release f.

(* [Release]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 2 branches open (tools/grace/outcome_try.py, assignment_one_outcome_open.txt):
   - (inl (ReleaseRejection_NotHeld tt
   - (inr {| releaseOutcome_answer := "ok"; releaseOutcome_writes := lists.concat (lists.map (fun r : Assignment => lists.cons_ (Write_Record {| assignment_taskRef := assignment_taskRef r; assignment_assigneeRef := assignment_assigneeRef r; assignment_assignedAt := assignment_assignedAt r; assignment_recalledAt := Some (read_now reads); assignment_transferredAt := assignment_transferredAt r; assignment_status := AssignmentState_Recalled tt; assignment_assignmentId := assignment_assignmentId r |}) (lists.cons_ (Write_Append {| event_action := "Release"; event_assignment := {| assignment_taskRef := a
   *)
Definition release_one_outcome (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReleaseRejection) (grace.assignment_seam.ReleaseOutcome)) : Prop := passes_release f ->
  forall rt reads taskRef assigneeRef, agree grace.assignment_seam.releaseOutcome_answer grace.assignment_seam.releaseOutcome_writes (f rt reads taskRef assigneeRef) (release rt reads taskRef assigneeRef).

(* What it is for a build to pass [Reassign]: every statement the page makes about it alone. *)
Definition passes_reassign (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReassignRejection) (grace.assignment_seam.ReassignOutcome)) : Prop :=
  operation_14 f /\
  operation_15 f /\
  operation_16 f /\
  operation_17 f /\
  state_7 f /\
  operation_40_reassign f /\
  operation_73_reassign f /\
  operation_18 f /\
  operation_19 f /\
  operation_30b f /\
  operation_38 f /\
  execution_contract_input_4_reassign f /\
  execution_contract_read_8_reassign f /\
  execution_contract_read_8_fields_reassign f /\
  invariant_1_1_kept_by_reassign f /\
  invariant_6_1_kept_by_reassign f /\
  invariant_8_1_kept_by_reassign f /\
  invariant_2_1_unchanging_reassign f.

(* [Reassign]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 3 branches open (tools/grace/outcome_try.py, assignment_one_outcome_open.txt):
   - (inl (ReassignRejection_InvalidRequest tt
   - (inl (ReassignRejection_InvalidRequest tt
   - (inr {| reassignOutcome_answer := assignment_assignmentId {| assignment_taskRef := assignment_taskRef found; assignment_assigneeRef := newAssigneeRef; assignment_assignedAt := read_now reads; assignment_recalledAt := None; assignment_transferredAt := None; assignment_status := AssignmentState_Active tt; assignment_assignmentId := read_allocatedAssignmentId reads |}; reassignOutcome_writes := lists.cons_ (Write_Record {| assignment_taskRef := assignment_taskRef found; assignment_assigneeRef := assignment_assigneeRef found; assignment_assignedAt := assignment_assignedAt found; assignment_recalle
   *)
Definition reassign_one_outcome (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReassignRejection) (grace.assignment_seam.ReassignOutcome)) : Prop := passes_reassign f ->
  forall rt reads assignmentId newAssigneeRef, agree grace.assignment_seam.reassignOutcome_answer grace.assignment_seam.reassignOutcome_writes (f rt reads assignmentId newAssigneeRef) (reassign rt reads assignmentId newAssigneeRef).

(* What it is for a build to pass [Reassign For Task]: every statement the page makes about it alone. *)
Definition passes_reassign_for_task (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReassignForTaskRejection) (grace.assignment_seam.ReassignForTaskOutcome)) : Prop :=
  operation_57 f /\
  operation_58 f /\
  operation_40_reassign_for_task f /\
  operation_73_reassign_for_task f /\
  operation_59 f /\
  operation_60 f /\
  operation_61 f /\
  operation_62 f /\
  execution_contract_read_8_reassign_for_task f /\
  execution_contract_read_8_fields_reassign_for_task f /\
  invariant_1_1_kept_by_reassign_for_task f /\
  invariant_6_1_kept_by_reassign_for_task f /\
  invariant_8_1_kept_by_reassign_for_task f.

(* [Reassign For Task]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 8 branches open (tools/grace/outcome_try.py, assignment_one_outcome_open.txt):
   - (inl (ReassignForTaskRejection_InvalidRequest tt
   - (inl (ReassignForTaskRejection_NotKnown tt
   - (inl (ReassignForTaskRejection_InvalidRequest tt
   - (inl (ReassignForTaskRejection_NotKnown tt
   - (inl (ReassignForTaskRejection_InvalidRequest tt
   - (inl (ReassignForTaskRejection_NotKnown tt
   - (inr {| reassignForTaskOutcome_answer := assignment_assignmentId {| assignment_taskRef := taskRef; assignment_assigneeRef := newAssigneeRef; assignment_assignedAt := read_now reads; assignment_recalledAt := None; assignment_transferredAt := None; assignment_status := AssignmentState_Active tt; assignment_assignmentId := read_allocatedAssignmentId reads |}; reassignForTaskOutcome_writes := lists.cons_ (Write_Record {| assignment_taskRef := assignment_taskRef a; assignment_assigneeRef := assignment_assigneeRef a; assignment_assignedAt := assignment_assignedAt a; assignment_recalledAt := assignme
   - (inl (ReassignForTaskRejection_NotKnown tt
   *)
Definition reassign_for_task_one_outcome (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReassignForTaskRejection) (grace.assignment_seam.ReassignForTaskOutcome)) : Prop := passes_reassign_for_task f ->
  forall rt reads taskRef newAssigneeRef, agree grace.assignment_seam.reassignForTaskOutcome_answer grace.assignment_seam.reassignForTaskOutcome_writes (f rt reads taskRef newAssigneeRef) (reassignForTask rt reads taskRef newAssigneeRef).

(* What it is for a build to pass [Active For]: every statement the page makes about it alone. *)
Definition passes_active_for (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.ActiveForOutcome)) : Prop :=
  operation_25 f /\
  operation_26 f /\
  operation_29 f.

(* [Active For]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 2 branches open (tools/grace/outcome_try.py, assignment_one_outcome_open.txt):
   - (inr {| activeForOutcome_answer := ActiveForAnswer_Assignment a; activeForOutcome_writes := [] |}
   - (inr {| activeForOutcome_answer := ActiveForAnswer_None tt; activeForOutcome_writes := [] |}
   *)
Definition active_for_one_outcome (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.ActiveForOutcome)) : Prop := passes_active_for f ->
  forall rt reads taskRef, invariant_1_1 rt reads -> agree grace.assignment_seam.activeForOutcome_answer grace.assignment_seam.activeForOutcome_writes (f rt reads taskRef) (activeFor rt reads taskRef).

(* What it is for a build to pass [History For]: every statement the page makes about it alone. *)
Definition passes_history_for (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.HistoryForOutcome)) : Prop :=
  operation_27 f /\
  operation_28 f /\
  operation_30 f.

(* [History For]: a build that passes answers as the printed one does, on every call. *)
Theorem history_for_one_outcome (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.HistoryForOutcome)) : passes_history_for f ->
  forall rt reads taskRef, assignment_ids_listed_once rt reads -> assignments_read_by_commit rt reads -> agree grace.assignment_seam.historyForOutcome_answer grace.assignment_seam.historyForOutcome_writes (f rt reads taskRef) (historyFor rt reads taskRef).
Proof. intros (H0 & H1 & H2). hnf in H0, H1, H2. one_outcome historyFor. Unshelve. Qed.
Print Assumptions history_for_one_outcome.

(* [History For]: two builds that pass give one outcome. *)
Theorem history_for_two_builds (f g : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.HistoryForOutcome)) : passes_history_for f -> passes_history_for g ->
  forall rt reads taskRef, assignment_ids_listed_once rt reads -> assignments_read_by_commit rt reads -> agree grace.assignment_seam.historyForOutcome_answer grace.assignment_seam.historyForOutcome_writes (f rt reads taskRef) (g rt reads taskRef).
Proof. intros Pf Pg rt reads taskRef Ho0 Ho1. exact (agree_trans _ _ _ _ _ (history_for_one_outcome f Pf rt reads taskRef Ho0 Ho1) (history_for_one_outcome g Pg rt reads taskRef Ho0 Ho1)). Qed.

(* What it is for a build to pass [Read Assignment]: every statement the page makes about it alone. *)
Definition passes_read_assignment (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.ReadAssignmentOutcome)) : Prop :=
  operation_54 f /\
  operation_55 f /\
  operation_56 f.

(* [Read Assignment]: a build that passes answers as the printed one does, on every call. *)
Theorem read_assignment_one_outcome (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.ReadAssignmentOutcome)) : passes_read_assignment f ->
  forall rt reads assignmentId, agree grace.assignment_seam.readAssignmentOutcome_answer grace.assignment_seam.readAssignmentOutcome_writes (f rt reads assignmentId) (readAssignment rt reads assignmentId).
Proof. intros (H0 & H1 & H2). hnf in H0, H1, H2. one_outcome readAssignment. Unshelve. Qed.
Print Assumptions read_assignment_one_outcome.

(* [Read Assignment]: two builds that pass give one outcome. *)
Theorem read_assignment_two_builds (f g : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.ReadAssignmentOutcome)) : passes_read_assignment f -> passes_read_assignment g ->
  forall rt reads assignmentId, agree grace.assignment_seam.readAssignmentOutcome_answer grace.assignment_seam.readAssignmentOutcome_writes (f rt reads assignmentId) (g rt reads assignmentId).
Proof. intros Pf Pg rt reads assignmentId. exact (agree_trans _ _ _ _ _ (read_assignment_one_outcome f Pf rt reads assignmentId) (read_assignment_one_outcome g Pg rt reads assignmentId)). Qed.
