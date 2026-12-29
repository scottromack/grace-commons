(* The journal rules of [Assign], [Recall], [Recall For Task] and [Reassign] (Operation 72, 73), proved of the printed functions: every record an
   admitted call appends carries the action's name and an assignment the call writes, and [Reassign]'s carries the one the call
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
