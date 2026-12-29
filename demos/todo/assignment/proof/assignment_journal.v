(* The journal rules of [Assign], [Recall], [Recall For Task], [Reassign] and [Reassign For Task] (Operation 72, 73), proved of the printed functions: every record an
   admitted call appends carries the action's name and an assignment the call writes, and [Reassign]'s and [Reassign For Task]'s carries the one the call
   addresses, not the one it makes beside it. By the shared proofs for a call and for the journal (call_form.v), and for [Recall For
   Task], whose writes are one pair for each assignment it recalls, by taking that list apart. Unit `proof: a take out names the record it takes, and Due Date closes
   whole`. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.assignment grace.assignment_seam grace.assignment_service.
Require Import equality refusal_form call_form assignment_effect_statements assignment_value_sets.
Import ListNotations.
Open Scope string_scope.

(* What equal means on strings, from equality.v's statement: the lookup by key finds the first record carrying the key. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.

Theorem operation_72_assign_holds : assignment_effect_statements.operation_72_assign grace.assignment_service.assign. Proof. call_form. all: journal_form. Qed.
Theorem operation_72_recall_holds : assignment_effect_statements.operation_72_recall grace.assignment_service.recall. Proof. call_form. all: journal_form. Qed.
Theorem operation_73_reassign_holds : assignment_effect_statements.operation_73_reassign grace.assignment_service.reassign. Proof. call_form. all: journal_form. Qed.
(* [Reassign For Task] finds the assignment by two fields, the first active one that carries the task reference, which no shared form reads
   (it reads a lookup by one key): the lookup finds the one the statement binds, by the shared lemma for a lookup that passes over what
   does not take the test. *)
Lemma reassign_for_task_finds (reads : Read) (taskRef : string) (before after : list Assignment) (assignment : Assignment) :
  read_assignments reads = (before ++ assignment :: after)%list ->
  Forall (fun r : Assignment => ~ (assignment_status r = AssignmentState_Active tt /\ assignment_taskRef r = taskRef)) before ->
  assignment_status assignment = AssignmentState_Active tt -> assignment_taskRef assignment = taskRef ->
  hydra.core.lib.lists.find (fun r : Assignment => hydra_eq (assignment_status r) (AssignmentState_Active tt) && hydra_eq (assignment_taskRef r) taskRef)
    (read_assignments reads) = Some assignment.
Proof. intros Hl Hn Hs Ht. rewrite Hl. apply find_first.
  - eapply Forall_impl; [|exact Hn]. intros r Hr. cbv beta.
    destruct (hydra_eq (assignment_status r) (AssignmentState_Active tt)) eqn:Q1; [|reflexivity].
    apply equal_assignment_state in Q1.
    destruct (hydra_eq (assignment_taskRef r) taskRef) eqn:Q2; [|reflexivity].
    rewrite equal_string in Q2. apply String.eqb_eq in Q2. exfalso. apply Hr. split; assumption.
  - cbv beta. rewrite Hs, Ht. apply andb_true_intro. split;
      [ destruct (hydra_eq (AssignmentState_Active tt) (AssignmentState_Active tt)) eqn:Q; [reflexivity|]; exfalso;
        assert (Q' : AssignmentState_Active tt = AssignmentState_Active tt) by reflexivity; apply (proj2 (equal_assignment_state _ _)) in Q'; congruence
      | rewrite equal_string; apply String.eqb_refl ].
Qed.
Theorem operation_73_reassign_for_task_holds : assignment_effect_statements.operation_73_reassign_for_task grace.assignment_service.reassignForTask.
Proof. hnf; intros rt reads taskRef newAssigneeRef before after assignment Hl Hn Hs Ht.
  pose proof (reassign_for_task_finds reads taskRef before after assignment Hl Hn Hs Ht) as Hf.
  call_form. all: try (match goal with E : hydra.core.lib.lists.find _ _ = None |- _ => rewrite Hf in E; discriminate E end).
  all: journal_form. all: match goal with H : Some _ = Some _ |- _ => injection H as <-; reflexivity end. Qed.
(* [Recall For Task] writes one pair for each assignment it recalls: the event in the list is one of those pairs', and its record is the pair's. *)
Theorem operation_72_recall_for_task_holds : assignment_effect_statements.operation_72_recall_for_task grace.assignment_service.recallForTask.
Proof. call_form. eexists; split; [reflexivity|]; intros e I; cbn in I.
  apply in_concat in I as (l & Hl & I). apply in_map_iff in Hl as (r & <- & Hr). cbn in I. destruct I as [I|[I|[]]]; [discriminate I|].
  injection I as <-. cbn. split; [reflexivity|].
  apply in_concat. eexists. split; [apply in_map_iff; exists r; split; [reflexivity|exact Hr]|]. cbn. left. reflexivity. Qed.
Print Assumptions operation_72_assign_holds.
Print Assumptions operation_72_recall_holds.
Print Assumptions operation_72_recall_for_task_holds.
Print Assumptions operation_73_reassign_holds.
Print Assumptions operation_73_reassign_for_task_holds.

(* The bite for [Reassign]: a build that journals the new assignment (the successor the call makes beside the old one) in place
   of the old one. Everything else the printed [Reassign] answers and writes it keeps; Operation 73 as the folder prints it
   refuses it, on a call that reassigns an active assignment. *)
Definition reassign_new (rt : Runtime) (reads : Read) (id newRef : string) : (sum) (ReassignRejection) (ReassignOutcome) :=
  match reassign rt reads id newRef with
  | inl e => inl e
  | inr o => inr (Build_ReassignOutcome (reassignOutcome_answer o)
      (map (fun w => match w with
                     | Write_Append ev => Write_Append (Build_Event (event_action ev)
                         (Build_Assignment (assignment_taskRef (event_assignment ev)) newRef (read_now reads) None None
                            (AssignmentState_Active tt) (read_allocatedAssignmentId reads)))
                     | w => w end) (reassignOutcome_writes o)))
  end.

Definition rt0 := Build_Runtime (fun _ => false) (fun _ => false) (fun s => s) (fun s => s) (fun a _ => a).
Definition held := Build_Assignment "t" "x" "t0" None None (AssignmentState_Active tt) "a1".
Definition rd0 := Build_Read "t1" "a2" [held].

Theorem reassign_new_refused : ~ assignment_effect_statements.operation_73_reassign reassign_new.
Proof. intros H.
  destruct (H rt0 rd0 "a1" "y" [] [] held eq_refl (Forall_nil _) eq_refl (fun E => ltac:(discriminate E)) (fun E => ltac:(discriminate E)) eq_refl eq_refl eq_refl) as (out & E & K).
  assert (N1 : hydra_eq (AssignmentState_Active tt) (AssignmentState_Recalled tt) = false).
  { destruct (hydra_eq (AssignmentState_Active tt) (AssignmentState_Recalled tt)) eqn:Q; [|reflexivity]. apply equal_assignment_state in Q. discriminate Q. }
  assert (N2 : hydra_eq (AssignmentState_Active tt) (AssignmentState_Transferred tt) = false).
  { destruct (hydra_eq (AssignmentState_Active tt) (AssignmentState_Transferred tt)) eqn:Q; [|reflexivity]. apply equal_assignment_state in Q. discriminate Q. }
  unfold reassign_new, reassign in E. cbv in E. rewrite equal_string in E. cbv in E. rewrite N1, N2 in E. cbv in E.
  injection E as <-.
  specialize (K (Build_Event "Reassign" (Build_Assignment "t" "y" "t1" None None (AssignmentState_Active tt) "a2"))).
  destruct (K ltac:(cbn; repeat first [ left; reflexivity | right ])) as (_ & _ & Hk). cbn in Hk. discriminate Hk. Qed.
Print Assumptions reassign_new_refused.

(* The same bite for [Reassign For Task], which carries a task reference and finds the assignment it addresses by it: a build that
   journals the new assignment in place of the old one. Operation 73 as the folder prints it, the old assignment bound by the guard that
   looks it up, refuses it. *)
Definition reassign_for_task_new (rt : Runtime) (reads : Read) (taskRef newRef : string) : (sum) (ReassignForTaskRejection) (ReassignForTaskOutcome) :=
  match reassignForTask rt reads taskRef newRef with
  | inl e => inl e
  | inr o => inr (Build_ReassignForTaskOutcome (reassignForTaskOutcome_answer o)
      (map (fun w => match w with
                     | Write_Append ev => Write_Append (Build_Event (event_action ev)
                         (Build_Assignment (assignment_taskRef (event_assignment ev)) newRef (read_now reads) None None
                            (AssignmentState_Active tt) (read_allocatedAssignmentId reads)))
                     | w => w end) (reassignForTaskOutcome_writes o)))
  end.

Theorem reassign_for_task_new_refused : ~ assignment_effect_statements.operation_73_reassign_for_task reassign_for_task_new.
Proof. intros H.
  destruct (H rt0 rd0 "t" "y" [] [] held eq_refl (Forall_nil _) eq_refl eq_refl eq_refl eq_refl eq_refl) as (out & E & K).
  unfold reassign_for_task_new, reassignForTask in E. cbv in E. rewrite equal_string in E. cbv in E.
  assert (N0 : hydra_eq (AssignmentState_Active tt) (AssignmentState_Active tt) = true) by (apply equal_assignment_state; reflexivity).
  rewrite N0 in E. cbv in E.
  injection E as <-.
  specialize (K (Build_Event "Reassign For Task" (Build_Assignment "t" "y" "t1" None None (AssignmentState_Active tt) "a2"))).
  destruct (K ltac:(cbn; repeat first [ left; reflexivity | right ])) as (_ & _ & Hk). cbn in Hk. discriminate Hk. Qed.
Print Assumptions reassign_for_task_new_refused.
