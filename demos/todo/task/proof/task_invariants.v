(* Task's invariants kept by every action that writes: each statement generated from its invariant's rule
   (task_invariant_statements.v, by tools/grace/rocq_statements.py) and proved here against the function Hydra's coder
   printed. Twenty-six close by the shared proof for the form (invariant_form.v). Four are false, each shown by a read
   and a runtime of its own: Invariant 7.1 by [Edit], 7.2 and 7.3 by [Complete] wherever Hydra's order puts one instant
   before another, since the call stamps the clock's reading and no rule says the clock never goes back (Execution
   Contract Logic confinement 7); and Invariant 7.3 by [Edit] on a read whose pending task carries a completion
   instant, which Invariant 7.3 alone does not rule out. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.task grace.task_seam grace.task_service.
Require Import task_equality refusal_form task_refusals call_form invariant_form task_answer_statements task_invariant_statements.
Import ListNotations.

(* By the shared proof for the form. *)
Theorem identity_5_kept_by_add_holds : identity_5_kept_by_add. Proof. kept_form. Qed.
Theorem identity_5_kept_by_edit_holds : identity_5_kept_by_edit. Proof. kept_form. Qed.
Theorem identity_5_kept_by_complete_holds : identity_5_kept_by_complete. Proof. kept_form. Qed.
Theorem identity_5_kept_by_reopen_holds : identity_5_kept_by_reopen. Proof. kept_form. Qed.
Theorem identity_5_kept_by_delete_holds : identity_5_kept_by_delete. Proof. kept_form. Qed.
Theorem identity_5_kept_by_delete_list_tasks_holds : identity_5_kept_by_delete_list_tasks. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_add_holds : invariant_6_1_kept_by_add. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_edit_holds : invariant_6_1_kept_by_edit. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_complete_holds : invariant_6_1_kept_by_complete. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_reopen_holds : invariant_6_1_kept_by_reopen. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_delete_holds : invariant_6_1_kept_by_delete. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_delete_list_tasks_holds : invariant_6_1_kept_by_delete_list_tasks. Proof. kept_form. Qed.
Theorem invariant_7_1_kept_by_add_holds : invariant_7_1_kept_by_add. Proof. kept_form. Qed.
Theorem invariant_7_1_kept_by_complete_holds : invariant_7_1_kept_by_complete. Proof. kept_form. Qed.
Theorem invariant_7_1_kept_by_reopen_holds : invariant_7_1_kept_by_reopen. Proof. kept_form. Qed.
Theorem invariant_7_1_kept_by_delete_holds : invariant_7_1_kept_by_delete. Proof. kept_form. Qed.
Theorem invariant_7_1_kept_by_delete_list_tasks_holds : invariant_7_1_kept_by_delete_list_tasks. Proof. kept_form. Qed.
Theorem invariant_7_2_kept_by_add_holds : invariant_7_2_kept_by_add. Proof. kept_form. Qed.
Theorem invariant_7_2_kept_by_edit_holds : invariant_7_2_kept_by_edit. Proof. kept_form. Qed.
Theorem invariant_7_2_kept_by_reopen_holds : invariant_7_2_kept_by_reopen. Proof. kept_form. Qed.
Theorem invariant_7_2_kept_by_delete_holds : invariant_7_2_kept_by_delete. Proof. kept_form. Qed.
Theorem invariant_7_2_kept_by_delete_list_tasks_holds : invariant_7_2_kept_by_delete_list_tasks. Proof. kept_form. Qed.
Theorem invariant_7_3_kept_by_add_holds : invariant_7_3_kept_by_add. Proof. kept_form. Qed.
Theorem invariant_7_3_kept_by_reopen_holds : invariant_7_3_kept_by_reopen. Proof. kept_form. Qed.
Theorem invariant_7_3_kept_by_delete_holds : invariant_7_3_kept_by_delete. Proof. kept_form. Qed.
Theorem invariant_7_3_kept_by_delete_list_tasks_holds : invariant_7_3_kept_by_delete_list_tasks. Proof. kept_form. Qed.
Theorem identity_5_kept_by_restore_holds : identity_5_kept_by_restore. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_restore_holds : invariant_6_1_kept_by_restore. Proof. kept_form. Qed.
Theorem invariant_7_1_kept_by_restore_holds : invariant_7_1_kept_by_restore. Proof. kept_form. Qed.
Theorem invariant_7_2_kept_by_restore_holds : invariant_7_2_kept_by_restore. Proof. kept_form. Qed.
Theorem invariant_7_3_kept_by_restore_holds : invariant_7_3_kept_by_restore. Proof. kept_form. Qed.

(* The four that are false. *)
Open Scope string_scope.

(* A runtime whose instant key is the instant itself, and a read of one task. *)
Definition rt0 : grace.task_seam.Runtime :=
  grace.task_seam.Build_Runtime (fun _ => false) (fun _ => false) (fun s => s) 10%Z 10%Z "w" (fun _ => false)
    (fun s => s) (fun s _ => s).
Definition one (t : grace.task.Task) (now : string) : grace.task_seam.Read := grace.task_seam.Build_Read now "n" [t].

(* The call run on that read: each equality test decided (strings by equal_string, task states by
   equal_task_state), each length by gt's meaning. *)
Ltac run_call H :=
  assert (Epd : @hydra_eq grace.task.TaskState (grace.task.TaskState_Pending tt) (grace.task.TaskState_Done tt) = false)
    by (apply equal_false_means; discriminate);
  assert (Epp : @hydra_eq grace.task.TaskState (grace.task.TaskState_Pending tt) (grace.task.TaskState_Pending tt) = true)
    by (apply equal_means; reflexivity);
  unfold grace.task_service.edit, grace.task_service.complete, hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and,
    hydra.core.lib.logic.not, hydra.core.lib.optionals.match_, hydra.core.lib.strings.length,
    hydra.core.lib.equality.equal, hydra.core.lib.lists.filter in H;
  do 5 (cbn in H; rewrite ?gt_means, ?equal_string, ?Epd, ?Epp in H);
  unfold hydra.core.lib.lists.cons_ in H; cbn in H.

Theorem invariant_7_1_not_kept_by_edit :
  (exists a b : string, hydra.core.lib.ordering.lt a b = true) -> ~ invariant_7_1_kept_by_edit.
Proof.
  intros (a & b & Hab) H.
  pose (t0 := grace.task.Build_Task "x" None b None None None None "k" "l" (grace.task.TaskState_Pending tt)).
  destruct (grace.task_service.edit rt0 (one t0 a) "k" "y" "") as [r | out] eqn:Hc0; pose proof Hc0 as Hc; run_call Hc; [discriminate |].
  injection Hc as <-.
  assert (Hk := H rt0 (one t0 a) "k" "y" "" _ ltac:(intros t x [<- | []] Hx; discriminate Hx) Hc0).
  cbn in Hk. pose proof (Hk _ a (or_introl eq_refl) eq_refl) as Hf; cbn in Hf; congruence.
Qed.

Theorem invariant_7_2_not_kept_by_complete :
  (exists a b : string, hydra.core.lib.ordering.lt a b = true) -> ~ invariant_7_2_kept_by_complete.
Proof.
  intros (a & b & Hab) H.
  pose (t0 := grace.task.Build_Task "x" None b None None None None "k" "l" (grace.task.TaskState_Pending tt)).
  destruct (grace.task_service.complete rt0 (one t0 a) "k" "c") as [r | out] eqn:Hc0; pose proof Hc0 as Hc; run_call Hc; [discriminate |].
  injection Hc as <-.
  assert (Hk := H rt0 (one t0 a) "k" "c" _ ltac:(intros t x [<- | []] Hx; discriminate Hx) Hc0).
  cbn in Hk. pose proof (Hk _ a (or_introl eq_refl) eq_refl) as Hf; cbn in Hf; congruence.
Qed.

Theorem invariant_7_3_not_kept_by_complete :
  (exists a b : string, hydra.core.lib.ordering.lt a b = true) -> ~ invariant_7_3_kept_by_complete.
Proof.
  intros (a & b & Hab) H.
  pose (t0 := grace.task.Build_Task "x" None "z" (Some b) None None None "k" "l" (grace.task.TaskState_Pending tt)).
  destruct (grace.task_service.complete rt0 (one t0 a) "k" "c") as [r | out] eqn:Hc0; pose proof Hc0 as Hc; run_call Hc; [discriminate |].
  injection Hc as <-.
  assert (Hk := H rt0 (one t0 a) "k" "c" _ ltac:(intros t x y [<- | []] Hx Hy; discriminate Hy) Hc0).
  cbn in Hk. pose proof (Hk _ b a (or_introl eq_refl) eq_refl eq_refl) as Hf; cbn in Hf; congruence.
Qed.

Theorem invariant_7_3_not_kept_by_edit :
  (exists a b : string, hydra.core.lib.ordering.lt a b = true) -> ~ invariant_7_3_kept_by_edit.
Proof.
  intros (a & b & Hab) H.
  pose (t0 := grace.task.Build_Task "x" None "z" None (Some a) None None "k" "l" (grace.task.TaskState_Pending tt)).
  destruct (grace.task_service.edit rt0 (one t0 b) "k" "y" "") as [r | out] eqn:Hc0; pose proof Hc0 as Hc; run_call Hc; [discriminate |].
  injection Hc as <-.
  assert (Hk := H rt0 (one t0 b) "k" "y" "" _ ltac:(intros t x y [<- | []] Hx Hy; discriminate Hx) Hc0).
  cbn in Hk. pose proof (Hk _ b a (or_introl eq_refl) eq_refl eq_refl) as Hf; cbn in Hf; congruence.
Qed.
Theorem invariant_8_2_unchanging_edit_holds : invariant_8_2_unchanging_edit. Proof. unchanging_form. Qed.
Theorem invariant_8_2_unchanging_complete_holds : invariant_8_2_unchanging_complete. Proof. unchanging_form. Qed.
Theorem invariant_8_2_unchanging_reopen_holds : invariant_8_2_unchanging_reopen. Proof. unchanging_form. Qed.
Theorem invariant_8_2_unchanging_delete_holds : invariant_8_2_unchanging_delete. Proof. unchanging_form. Qed.
Theorem invariant_8_2_unchanging_restore_holds : invariant_8_2_unchanging_restore. Proof. unchanging_form. Qed.
Theorem invariant_8_2_unchanging_move_holds : invariant_8_2_unchanging_move. Proof. unchanging_form. Qed.

Print Assumptions identity_5_kept_by_restore_holds.
Print Assumptions invariant_6_1_kept_by_restore_holds.
Print Assumptions invariant_7_1_kept_by_restore_holds.
Print Assumptions invariant_7_2_kept_by_restore_holds.
Print Assumptions invariant_7_3_kept_by_restore_holds.
Print Assumptions invariant_8_2_unchanging_edit_holds.
Print Assumptions invariant_8_2_unchanging_complete_holds.
Print Assumptions invariant_8_2_unchanging_reopen_holds.
Print Assumptions invariant_8_2_unchanging_delete_holds.
Print Assumptions invariant_8_2_unchanging_restore_holds.
Print Assumptions invariant_8_2_unchanging_move_holds.
