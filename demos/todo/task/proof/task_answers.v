(* Task's rules of the form `[Action] MUST answer <its answer or fields>`: each statement generated from its
   rule's tree (task_answer_statements.v) and proved here, ten: by the shared proofs (call_form.v), the proof
   for a call, the one the effect form takes, eight, and the proof for every call, Read's Operation 29; Delete List
   Tasks' Operation 51 by a proof of its own. Read's
   answer is a list of tasks, read as membership. Operation 4 is stated under the hypothesis Invariant 6.1 owes,
   and Read's Operation 45 under the host's law that a blank window is not malformed (host_laws.v). Read's Operation
   28 has no statement since its page names the answer by the active set (unit `proof: the form's name printed for
   every open statement` took its theorem out when Task was printed again from today's page). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.task grace.task_seam grace.task_service.
Require Import task_equality refusal_form task_refusals call_form task_answer_statements.
Import ListNotations.

Theorem operation_10_holds : task_answer_statements.operation_10. Proof. call_form. Qed.
(* Operation 51 (Delete List Tasks' answered ids), by a proof of its own: the ids are the map of the taken tasks,
   sorted twice, and a sort keeps every member (in_sortBy); the order itself is the generated tests'. *)
Theorem operation_51_holds : task_answer_statements.operation_51.
Proof.
  hnf; intros rt reads listId Hm.
  unfold grace.task_service.deleteListTasks, hydra.core.lib.logic.ifElse. cbv beta zeta. rewrite Hm.
  eexists; split; [reflexivity |]. cbn [grace.task_seam.deleteListTasksOutcome_answer].
  unfold hydra.core.lib.lists.map, hydra.core.lib.lists.filter, hydra.core.lib.equality.equal.
  split.
  - intros t Hin Hl. apply in_map_iff. exists t. split; [reflexivity |].
    rewrite !in_sortBy. apply filter_In. split; [exact Hin | apply equal_means; exact Hl].
  - intros k Hk. apply in_map_iff in Hk. destruct Hk as [t [Hk Ht]].
    rewrite !in_sortBy in Ht. apply filter_In in Ht. destruct Ht as [Hin Hp].
    exists t. split; [exact Hin |]. split; [apply equal_means; exact Hp | exact Hk].
Qed.
Theorem operation_59_holds : task_answer_statements.operation_59. Proof. call_form. Qed.
Theorem operation_55_holds : task_answer_statements.operation_55. Proof. call_form. Qed.
Theorem operation_57_holds : task_answer_statements.operation_57. Proof. call_form. Qed.
Theorem operation_4_holds : task_answer_statements.operation_4. Proof. call_form. Qed.
Theorem operation_29_holds : task_answer_statements.operation_29. Proof. frame_form. Qed.
Theorem operation_45_holds : task_answer_statements.operation_45. Proof. call_form. Qed.
Theorem operation_47_holds : task_answer_statements.operation_47. Proof. call_form. Qed.
Theorem operation_49_holds : task_answer_statements.operation_49. Proof. call_form. Qed.

Print Assumptions operation_10_holds.
Print Assumptions operation_51_holds.
Print Assumptions operation_59_holds.
Print Assumptions operation_55_holds.
Print Assumptions operation_57_holds.
Print Assumptions operation_4_holds.
Print Assumptions operation_29_holds.
Print Assumptions operation_45_holds.
Print Assumptions operation_47_holds.
Print Assumptions operation_49_holds.
