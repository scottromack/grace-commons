(* [History For]'s order, proved of the printed function: the assignments it answers are strictly in Operation 28's order,
   an earlier assignment instant or the same and an earlier place in the read (Operation 28a: the place stands for the
   recording commit, which the store keeps), given that the read lists each assignment once (assignment_ids_listed_once,
   the store's). The method is list_form.v's: the printed function is one sort by the instant, of the read's assignments
   that carry the task reference, in the read's own order. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Sorting.Sorted.
Require Import grace.assignment grace.assignment_seam grace.assignment_service.
Require Import hydra.lib.base hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.ordering hydra.core.lib.strings.
Require Import equality refusal_form list_form assignment_value_sets assignment_answer_statements.
Import ListNotations.

Theorem operation_28_holds : assignment_answer_statements.operation_28 grace.assignment_service.historyFor.
Proof.
  intros rt reads taskRef Hone _.
  unfold grace.assignment_service.historyFor. cbv beta.
  assert (N : NoDup (read_assignments reads)) by (apply (NoDup_map_inv assignment_assignmentId); exact Hone).
  eexists. split; [reflexivity|]. cbn [historyForOutcome_answer].
  destruct (sort_by_key_place (fun o : Assignment => runtime_instantKey rt (assignment_assignedAt o))
              (fun t : Assignment => hydra.core.lib.equality.equal (assignment_taskRef t) taskRef) (read_assignments reads) N) as [Hs _].
  exact Hs.
Qed.
Print Assumptions operation_28_holds.

#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.

(* Operation 27: the assignments answered are those the read holds that carry the task reference, every one. *)
Theorem operation_27_holds : assignment_answer_statements.operation_27 grace.assignment_service.historyFor.
Proof.
  intros rt reads taskRef.
  unfold grace.assignment_service.historyFor. cbv beta.
  eexists. split; [reflexivity|]. cbn [historyForOutcome_answer].
  assert (M : forall t, In t (hydra.core.lib.lists.sortBy (fun o : Assignment => runtime_instantKey rt (assignment_assignedAt o))
                (hydra.core.lib.lists.filter (fun t : Assignment => hydra.core.lib.equality.equal (assignment_taskRef t) taskRef) (read_assignments reads)))
            <-> In t (read_assignments reads) /\ assignment_taskRef t = taskRef).
  { intros t. rewrite in_sortBy. unfold hydra.core.lib.lists.filter. rewrite filter_In.
    unfold hydra.core.lib.equality.equal. rewrite equal_means. tauto. }
  split.
  - intros t I E. apply M. split; assumption.
  - intros t I. apply M. exact I.
Qed.
Print Assumptions operation_27_holds.
