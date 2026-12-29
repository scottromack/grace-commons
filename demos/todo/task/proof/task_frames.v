(* Task's rules of the form `[Action] MUST NOT <verb>`: each statement generated from its rule's tree
   (task_frame_statements.v) and proved here over every call. Six close by the shared proof for a frame
   (frame_form, call_form.v), Read's Operation 30, 46 and 68 and Read Active's Operation 96 among them; Operation 60 and Operation 52 take proofs of
   their own. Identity 4 closes by the shared proof for the caller form (caller_form, call_form.v). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.task grace.task_seam grace.task_service.
Require Import task_equality refusal_form task_refusals call_form task_frame_statements.
Import ListNotations.

Theorem identity_4_holds : task_frame_statements.identity_4. Proof. caller_form. Qed.
Theorem operation_12_holds : task_frame_statements.operation_12. Proof. frame_form. Qed.
Theorem operation_56_holds : task_frame_statements.operation_56. Proof. frame_form. Qed.
Theorem operation_96_holds : task_frame_statements.operation_96. Proof. frame_form. Qed.

(* Operation 60, by a proof of its own: the lookup found no task the description matches, and the statement's
   task is one the lookup searches and matches (find_none_all), the active set's three tests (the list, pending,
   no removal instant) holding of it. *)
Theorem operation_60_holds : task_frame_statements.operation_60.
Proof.
  frame_form.
  all: exfalso; match goal with
    | H : exists o, _, E : hydra.core.lib.lists.find ?p ?l = None |- _ =>
        destruct H as [o [Hin [Hl [Hs [Hr Hm]]]]];
        assert (Ho : In o l) by (apply filter_In; split; [assumption |
                                  apply andb_true_iff; split;
                                  [apply andb_true_iff; split; apply equal_means; assumption |
                                   try unfold hydra.core.lib.optionals.isGiven; rewrite Hr; reflexivity]]);
        pose proof (find_none_all p l E o Ho) as Hp; cbv beta in Hp;
        apply equal_false_means in Hp; contradiction
  end.
Qed.

(* Operation 52, by a proof of its own: no task carries the list id, so the filter keeps none and nothing is
   written; a malformed list id writes nothing either. *)
Theorem operation_52_holds : task_frame_statements.operation_52.
Proof.
  hnf; intros rt read listId Hno.
  unfold grace.task_service.deleteListTasks, hydra.core.lib.logic.ifElse; cbv beta zeta.
  (* a malformed list id writes nothing (Operation 59's branch); otherwise the filter keeps none *)
  destruct (runtime_isMalformed rt listId); [reflexivity |].
  unfold hydra.core.lib.lists.concat, hydra.core.lib.lists.map, hydra.core.lib.lists.filter.
  destruct (List.filter _ _) as [| t l] eqn:Ef; [reflexivity |].
  exfalso; apply Hno. exists t.
  assert (Ht : In t (t :: l)) by (left; reflexivity). rewrite <- Ef in Ht.
  apply filter_In in Ht. destruct Ht as [Hin Heq]. split; [assumption | apply equal_means; exact Heq].
Qed.

Theorem operation_30_holds : task_frame_statements.operation_30. Proof. frame_form. Qed.
Theorem operation_46_holds : task_frame_statements.operation_46. Proof. frame_form. Qed.
Theorem operation_68_holds : task_frame_statements.operation_68. Proof. frame_form. Qed.

Print Assumptions identity_4_holds.
Print Assumptions operation_60_holds.
Print Assumptions operation_12_holds.
Print Assumptions operation_52_holds.
Print Assumptions operation_56_holds.
Print Assumptions operation_30_holds.
Print Assumptions operation_46_holds.
Print Assumptions operation_68_holds.
