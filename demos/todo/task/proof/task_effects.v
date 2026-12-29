(* Task's rules of the form `[Action] MUST <effect>`: each statement generated from its rule's tree
   (task_effect_statements.v, by tools/grace/rocq_statements.py) and proved here against the function Hydra's
   coder printed. Sixteen close by the shared proof for a call (call_form.v), and Operation 75's seven by it and the journal's own (journal_form); Delete List Tasks' two take
   proofs of their own. The instances of what equal and gt mean come from task_refusals.v. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.task grace.task_seam grace.task_service.
Require Import task_equality refusal_form task_refusals call_form task_effect_statements.
Import ListNotations.

(* By the shared proof for a call. *)
Theorem state_5_holds : task_effect_statements.state_5. Proof. call_form. Qed.
Theorem state_6_holds : task_effect_statements.state_6. Proof. call_form. Qed.
Theorem state_7_holds : task_effect_statements.state_7. Proof. call_form. Qed.
Theorem operation_48_add_holds : task_effect_statements.operation_48_add. Proof. call_form. Qed.
Theorem operation_48_edit_holds : task_effect_statements.operation_48_edit. Proof. call_form. Qed.
Theorem operation_48_complete_holds : task_effect_statements.operation_48_complete. Proof. call_form. Qed.
Theorem operation_48_delete_holds : task_effect_statements.operation_48_delete. Proof. call_form. Qed.
Theorem operation_1_holds : task_effect_statements.operation_1. Proof. call_form. Qed.
Theorem operation_2_holds : task_effect_statements.operation_2. Proof. call_form. Qed.
Theorem operation_38_holds : task_effect_statements.operation_38. Proof. call_form. Qed.
Theorem operation_13_holds : task_effect_statements.operation_13. Proof. call_form. Qed.
Theorem operation_77_holds : task_effect_statements.operation_77. Proof. call_form. Qed.
Theorem operation_80_holds : task_effect_statements.operation_80. Proof. call_form. Qed.
Theorem operation_14_holds : task_effect_statements.operation_14. Proof. call_form. Qed.
Theorem operation_17_holds : task_effect_statements.operation_17. Proof. call_form. Qed.
Theorem operation_41_holds : task_effect_statements.operation_41. Proof. call_form. Qed.
Theorem operation_19_holds : task_effect_statements.operation_19. Proof. call_form. Qed.
Theorem operation_20_holds : task_effect_statements.operation_20. Proof. call_form. Qed.
Theorem operation_48_restore_holds : task_effect_statements.operation_48_restore. Proof. call_form. Qed.
Theorem operation_73_holds : task_effect_statements.operation_73. Proof. call_form. Qed.
Theorem operation_74_holds : task_effect_statements.operation_74. Proof. call_form. Qed.

(* Delete List Tasks, by proofs of their own: its writes are a take out and an append for each task the
   filter keeps, block by block, so its rules range over that list; a well-formed list id, since a malformed one is
   Operation 59's branch, which answers no task ids and takes nothing out. *)
(* Delete List Tasks writes, for each task it takes, a take out and an append, block by block. *)
Definition dlt_block (t : grace.task.Task) : list grace.task_seam.Write :=
  [grace.task_seam.Write_TakeOut (grace.task.task_taskId t);
   grace.task_seam.Write_Append (grace.task_seam.Build_Event "Delete List Tasks" t)].

Lemma dlt_counts (l : list grace.task.Task) :
  List.length (List.filter (fun w => match w with grace.task_seam.Write_Append _ => true | _ => false end)
                           (List.concat (List.map dlt_block l))) = List.length l /\
  List.length (List.filter (fun w => match w with grace.task_seam.Write_TakeOut _ => true | _ => false end)
                           (List.concat (List.map dlt_block l))) = List.length l.
Proof. induction l as [| t l [IH1 IH2]]; cbn; [auto | split; f_equal; assumption]. Qed.

Theorem operation_50_holds : task_effect_statements.operation_50.
Proof.
  hnf; intros rt read listId Hm _.
  unfold grace.task_service.deleteListTasks, hydra.core.lib.logic.ifElse; cbv beta zeta. rewrite Hm.
  eexists; split; [reflexivity |]. cbn.
  intros t Hin Hl.
  unfold hydra.core.lib.lists.concat, hydra.core.lib.lists.map, hydra.core.lib.lists.filter, hydra.core.lib.lists.cons_.
  apply in_concat. eexists; split.
  - apply in_map_iff. exists t. split; [reflexivity |].
    (* the taken tasks in Operation 53's order (Final Critique 30): a sort keeps every member (in_sortBy) *)
    rewrite !in_sortBy.
    apply filter_In. split; [assumption |]. unfold hydra.core.lib.equality.equal. apply equal_means. assumption.
  - left; reflexivity.
Qed.

Theorem operation_53_holds : task_effect_statements.operation_53.
Proof.
  hnf; intros rt read listId Hm _.
  unfold grace.task_service.deleteListTasks, hydra.core.lib.logic.ifElse; cbv beta zeta. rewrite Hm.
  eexists; split; [reflexivity |]. cbn.
  unfold hydra.core.lib.lists.concat, hydra.core.lib.lists.map, hydra.core.lib.lists.cons_.
  change (fun taken : grace.task.Task =>
            [grace.task_seam.Write_TakeOut (grace.task.task_taskId taken);
             grace.task_seam.Write_Append (grace.task_seam.Build_Event "Delete List Tasks" taken)]) with dlt_block.
  split.
  - (* the counts hold of any list, the sorted taken tasks of Operation 53's order (Final Critique 30) included *)
    rewrite (proj1 (dlt_counts _)), (proj2 (dlt_counts _)). reflexivity.
  - intros k Hk. apply in_concat in Hk. destruct Hk as [blk [Hb Hk]].
    apply in_map_iff in Hb. destruct Hb as [t [<- Ht]].
    destruct Hk as [Hk | [Hk | []]]; [| discriminate].
    injection Hk as <-. exists (grace.task_seam.Build_Event "Delete List Tasks" t). split; [| reflexivity].
    apply in_concat. exists (dlt_block t). split; [apply in_map_iff; exists t; auto | right; left; reflexivity].
Qed.

Theorem operation_48_reopen_holds : task_effect_statements.operation_48_reopen. Proof. call_form. Qed.
Theorem operation_65_holds : task_effect_statements.operation_65. Proof. call_form. Qed.
Theorem operation_66_holds : task_effect_statements.operation_66. Proof. call_form. Qed.
Theorem operation_67_holds : task_effect_statements.operation_67. Proof. call_form. Qed.
Theorem operation_83_holds : task_effect_statements.operation_83. Proof. call_form. Qed.
Theorem operation_75_add_holds : task_effect_statements.operation_75_add. Proof. call_form. all: journal_form. Qed.
Theorem operation_75_edit_holds : task_effect_statements.operation_75_edit. Proof. call_form. all: journal_form. Qed.
Theorem operation_75_complete_holds : task_effect_statements.operation_75_complete. Proof. call_form. all: journal_form. Qed.
Theorem operation_75_reopen_holds : task_effect_statements.operation_75_reopen. Proof. call_form. all: journal_form. Qed.
Theorem operation_75_delete_holds : task_effect_statements.operation_75_delete. Proof. call_form. all: journal_form. Qed.
Theorem operation_75_restore_holds : task_effect_statements.operation_75_restore. Proof. call_form. all: journal_form. Qed.
Theorem operation_75_move_holds : task_effect_statements.operation_75_move. Proof. call_form. all: journal_form. Qed.

Print Assumptions state_5_holds.
Print Assumptions state_6_holds.
Print Assumptions state_7_holds.
Print Assumptions operation_48_add_holds.
Print Assumptions operation_48_edit_holds.
Print Assumptions operation_48_complete_holds.
Print Assumptions operation_48_delete_holds.
Print Assumptions operation_1_holds.
Print Assumptions operation_2_holds.
Print Assumptions operation_38_holds.
Print Assumptions operation_13_holds.
Print Assumptions operation_14_holds.
Print Assumptions operation_17_holds.
Print Assumptions operation_41_holds.
Print Assumptions operation_19_holds.
Print Assumptions operation_20_holds.
Print Assumptions operation_50_holds.
Print Assumptions operation_53_holds.
Print Assumptions operation_48_reopen_holds.
Print Assumptions operation_65_holds.
Print Assumptions operation_66_holds.
Print Assumptions operation_67_holds.
Print Assumptions operation_48_restore_holds.
Print Assumptions operation_73_holds.
Print Assumptions operation_74_holds.
Print Assumptions operation_77_holds.
Print Assumptions operation_80_holds.
Print Assumptions operation_83_holds.
Print Assumptions operation_75_add_holds.
Print Assumptions operation_75_edit_holds.
Print Assumptions operation_75_complete_holds.
Print Assumptions operation_75_reopen_holds.
Print Assumptions operation_75_delete_holds.
Print Assumptions operation_75_restore_holds.
Print Assumptions operation_75_move_holds.
