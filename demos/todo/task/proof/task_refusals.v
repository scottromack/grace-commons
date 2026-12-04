(* Task's rules of the form `IF <condition> THEN [Action] MUST answer <refusal>`: each statement generated
   from its rule's tree (task_statements.v, by tools/grace/rocq_statements.py) and proved here against the
   function Hydra's coder printed. Twenty close by the form's one proof (refusal_form.v); Operation 9 takes a
   proof of its own. It rests on task_equality.v and on Hydra's library. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.optionals.
Require Import grace.task grace.task_seam grace.task_service.
Require Import task_equality task_statements refusal_form.

(* What equal and gt mean on the three types Task's refusals compare, from task_equality.v's statements. *)
#[export] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[export] Instance equal_means_task_state : Equal_means grace.task.TaskState := equal_task_state.
#[export] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

(* By the form's one proof. *)
Theorem operation_35_holds : task_statements.operation_35. Proof. refusal_form. Qed.
Theorem operation_36_holds : task_statements.operation_36. Proof. refusal_form. Qed.
Theorem operation_37_holds : task_statements.operation_37. Proof. refusal_form. Qed.
Theorem operation_39_holds : task_statements.operation_39. Proof. refusal_form. Qed.
Theorem operation_40_holds : task_statements.operation_40. Proof. refusal_form. Qed.
Theorem operation_7_holds : task_statements.operation_7. Proof. refusal_form. Qed.
Theorem operation_8_holds : task_statements.operation_8. Proof. refusal_form. Qed.
Theorem operation_32_holds : task_statements.operation_32. Proof. refusal_form. Qed.
Theorem operation_33_holds : task_statements.operation_33. Proof. refusal_form. Qed.
Theorem operation_34_holds : task_statements.operation_34. Proof. refusal_form. Qed.
Theorem operation_78_holds : task_statements.operation_78. Proof. refusal_form. Qed.
Theorem operation_79_holds : task_statements.operation_79. Proof. refusal_form. Qed.
Theorem operation_81_holds : task_statements.operation_81. Proof. refusal_form. Qed.
Theorem operation_82_holds : task_statements.operation_82. Proof. refusal_form. Qed.
Theorem operation_15_holds : task_statements.operation_15. Proof. refusal_form. Qed.
Theorem operation_16_holds : task_statements.operation_16. Proof. refusal_form. Qed.
Theorem operation_42_holds : task_statements.operation_42. Proof. refusal_form. Qed.
Theorem operation_43_holds : task_statements.operation_43. Proof. refusal_form. Qed.
Theorem operation_18_holds : task_statements.operation_18. Proof. refusal_form. Qed.
Theorem operation_54_holds : task_statements.operation_54. Proof. refusal_form. Qed.
Theorem operation_58_holds : task_statements.operation_58. Proof. refusal_form. Qed.
Theorem description_4_holds : task_statements.description_4. Proof. refusal_form. Qed.
Theorem description_5_holds : task_statements.description_5. Proof. refusal_form. Qed.
Theorem description_9_holds : task_statements.description_9. Proof. refusal_form. Qed.
Theorem operation_7_found_holds : task_statements.operation_7_found. Proof. refusal_form. Qed.
Theorem operation_15_found_holds : task_statements.operation_15_found. Proof. refusal_form. Qed.
Theorem operation_18_found_holds : task_statements.operation_18_found. Proof. refusal_form. Qed.
Theorem operation_61_found_holds : task_statements.operation_61_found. Proof. refusal_form. Qed.
Theorem operation_69_holds : task_statements.operation_69. Proof. refusal_form. Qed.
Theorem operation_70_holds : task_statements.operation_70. Proof. refusal_form. Qed.
Theorem operation_71_holds : task_statements.operation_71. Proof. refusal_form. Qed.

(* Operation 9, by a proof of its own. The form's proof carries it to the last test, the lookup of a task the
   new description matches; there the statement's task, which the read holds, is in the set the lookup searches
   and matches, so the lookup finds one (find_given). *)
Theorem operation_9_holds : task_statements.operation_9.
Proof.
  refusal_form.
  all: exfalso;
    match goal with
    | Hx : exists o, _, Hl : read_tasks _ = _, E : hydra.core.lib.lists.find ?p ?l = None |- _ =>
        destruct Hx as [o [Hin [Hlist [Hst [Hrem [Hother Hm]]]]]]; rewrite Hl in Hin;
        enough (G : hydra.core.lib.optionals.isGiven (hydra.core.lib.lists.find p l) = true)
          by (rewrite E in G; discriminate G);
        apply (find_given p l o)
    end.
  all: cbv beta; unfold hydra.core.lib.lists.filter.
  all: try (apply equal_means; assumption).
  all: apply filter_In; split; [apply filter_In; split; [assumption |] |].
  all: try (apply andb_true_iff; split; [apply andb_true_iff; split; apply equal_means; assumption |];
            unfold hydra.core.lib.logic.not, hydra.core.lib.optionals.isGiven; rewrite Hrem; reflexivity).
  all: apply negb_true_iff, equal_false_means; assumption.
Qed.

Theorem operation_61_holds : task_statements.operation_61. Proof. refusal_form. Qed.
Theorem operation_62_holds : task_statements.operation_62. Proof. refusal_form. Qed.
Theorem operation_63_holds : task_statements.operation_63. Proof. refusal_form. Qed.
(* Operation 64 (Reopen): Operation 9's proof, for the addressed task's own description, with one filter where
   Edit's has two, and no "another" (the task is done, so it is in no active set). Each takes the active set's three
   tests since Restore: the list, pending, and no removal instant. *)
Theorem operation_64_holds : task_statements.operation_64.
Proof.
  refusal_form.
  all: exfalso;
    match goal with
    | Hx : exists o, _, Hl : read_tasks _ = _, E : hydra.core.lib.lists.find ?p ?l = None |- _ =>
        destruct Hx as [o [Hin [Hlist [Hst [Hrem Hm]]]]]; rewrite Hl in Hin;
        enough (G : hydra.core.lib.optionals.isGiven (hydra.core.lib.lists.find p l) = true)
          by (rewrite E in G; discriminate G);
        apply (find_given p l o)
    end.
  all: cbv beta; unfold hydra.core.lib.lists.filter.
  all: try (apply equal_means; assumption).
  all: apply filter_In; split; [assumption |].
  all: apply andb_true_iff; split; [apply andb_true_iff; split; apply equal_means; assumption |].
  all: unfold hydra.core.lib.logic.not, hydra.core.lib.optionals.isGiven; rewrite Hrem; reflexivity.
Qed.

(* Operation 72 (Restore): Operation 64's proof, the active set's third test (no removal instant) beside its
   two, the statement's task carrying none. *)
Theorem operation_72_holds : task_statements.operation_72.
Proof.
  refusal_form.
  all: exfalso;
    match goal with
    | Hx : exists o, _, Hl : read_tasks _ = _, E : hydra.core.lib.lists.find ?p ?l = None |- _ =>
        destruct Hx as [o [Hin [Hlist [Hst [Hrem Hm]]]]]; rewrite Hl in Hin;
        enough (G : hydra.core.lib.optionals.isGiven (hydra.core.lib.lists.find p l) = true)
          by (rewrite E in G; discriminate G);
        apply (find_given p l o)
    end.
  all: cbv beta; unfold hydra.core.lib.lists.filter.
  all: try (apply equal_means; assumption).
  all: apply filter_In; split; [assumption |].
  all: apply andb_true_iff; split; [apply andb_true_iff; split; apply equal_means; assumption |].
  all: unfold hydra.core.lib.logic.not, hydra.core.lib.optionals.isGiven; rewrite Hrem; reflexivity.
Qed.

Print Assumptions operation_35_holds.
Print Assumptions operation_36_holds.
Print Assumptions operation_37_holds.
Print Assumptions operation_39_holds.
Print Assumptions operation_40_holds.
Print Assumptions operation_7_holds.
Print Assumptions operation_8_holds.
Print Assumptions operation_9_holds.
Print Assumptions operation_32_holds.
Print Assumptions operation_33_holds.
Print Assumptions operation_34_holds.
Print Assumptions operation_15_holds.
Print Assumptions operation_16_holds.
Print Assumptions operation_42_holds.
Print Assumptions operation_43_holds.
Print Assumptions operation_18_holds.
Print Assumptions operation_54_holds.
Print Assumptions operation_58_holds.
Print Assumptions description_4_holds.
Print Assumptions description_5_holds.
Print Assumptions description_9_holds.
Print Assumptions operation_61_holds.
Print Assumptions operation_62_holds.
Print Assumptions operation_63_holds.
Print Assumptions operation_64_holds.
Print Assumptions operation_7_found_holds.
Print Assumptions operation_15_found_holds.
Print Assumptions operation_18_found_holds.
Print Assumptions operation_61_found_holds.
Print Assumptions operation_69_holds.
Print Assumptions operation_70_holds.
Print Assumptions operation_71_holds.
Print Assumptions operation_72_holds.
Print Assumptions operation_78_holds.
Print Assumptions operation_79_holds.
Print Assumptions operation_81_holds.
Print Assumptions operation_82_holds.
