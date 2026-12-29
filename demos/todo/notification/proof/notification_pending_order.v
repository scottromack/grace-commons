(* [Pending For]'s order, proved of the printed function: the ids it answers are those of one list of the records the
   statement names, strictly in Execution Contract Read 5's order (Operation 19's third conjunct), given that the read
   lists each notification once (notification_ids_listed_once, the store's). The method is list_form.v's. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Sorting.Sorted Stdlib.micromega.Lia.
Require Import grace.notification grace.notification_seam grace.notification_service.
Require Import hydra.lib.base hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.ordering hydra.core.lib.strings.
Require Import equality refusal_form list_form notification_value_sets notification_answer_statements.
Import ListNotations.

#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.

Lemma nodup_map_filter {A B : Type} (f : A -> B) (p : A -> bool) (l : list A) : NoDup (List.map f l) -> NoDup (List.map f (List.filter p l)).
Proof.
  induction l as [|a l IH]; cbn; intros N; [exact N|]. inversion N as [|? ? Nin Nl]; subst.
  destruct (p a); [|exact (IH Nl)]. cbn. constructor; [|exact (IH Nl)].
  intros I. apply Nin. apply in_map_iff in I as (x & E & Ix). apply filter_In in Ix as [Ix _]. apply in_map_iff. exists x. split; assumption.
Qed.

Theorem operation_19_holds : notification_answer_statements.operation_19 grace.notification_service.pendingFor.
Proof.
  intros rt reads ref Hone Hmal Hcap Hblank.
  unfold grace.notification_service.pendingFor. cbv beta. unfold hydra.core.lib.logic.ifElse.
  rewrite Hmal.
  assert (Hg : hydra.core.lib.ordering.gt (hydra.core.lib.strings.length ref) (runtime_stringCap rt) = false).
  { unfold hydra.core.lib.ordering.gt, hydra.core.lib.strings.length. rewrite compare_z.
    destruct (Z.compare (Z.of_nat (String.length ref)) (runtime_stringCap rt)) eqn:E; try reflexivity.
    apply Z.compare_gt_iff in E. lia. }
  rewrite Hg, Hblank.
  set (P := fun t : Notification => hydra.core.lib.logic.and (hydra.core.lib.equality.equal (notification_status t) (NotificationState_Pending tt))
                                                          (hydra.core.lib.equality.equal (notification_recipientRef t) ref)).
  assert (HP : forall t, P t = true <-> notification_status t = NotificationState_Pending tt /\ notification_recipientRef t = ref).
  { intros t. subst P. unfold hydra.core.lib.logic.and, hydra.core.lib.equality.equal. cbv beta.
    destruct (hydra_eq (notification_status t) (NotificationState_Pending tt)) eqn:E1.
    - apply (equal_means) in E1. destruct (hydra_eq (notification_recipientRef t) ref) eqn:E2.
      + apply (equal_means) in E2. split; intros _; [split; assumption|reflexivity].
      + split; [discriminate|]. intros [_ H]. apply equal_false_means in E2. contradiction.
    - split; [discriminate|]. intros [H _]. apply equal_false_means in E1. contradiction. }
  set (F := hydra.core.lib.lists.filter P (read_notifications reads)).
  assert (HF : forall t, In t F <-> In t (read_notifications reads) /\ notification_status t = NotificationState_Pending tt /\ notification_recipientRef t = ref).
  { intros t. subst F. unfold hydra.core.lib.lists.filter. rewrite filter_In, HP. tauto. }
  assert (HN : NoDup (List.map notification_notificationId F)) by (subst F; unfold hydra.core.lib.lists.filter; apply nodup_map_filter; exact Hone).
  destruct (sort_by_key_then_id (fun o : Notification => runtime_instantKey rt (notification_createdAt o)) notification_notificationId F HN) as [Hs Hm].
  eexists. split; [reflexivity|]. cbn [pendingForOutcome_answer].
  refine (conj _ (conj _ _)).
  - intros t It S R. apply in_map_iff. exists t. split; [reflexivity|]. apply Hm, HF. auto.
  - intros k Ik. apply in_map_iff in Ik as (t & <- & It). apply Hm, HF in It as (I & S & R). exists t. auto.
  - exists (hydra.core.lib.lists.sortBy (fun o : Notification => runtime_instantKey rt (notification_createdAt o)) (hydra.core.lib.lists.sortBy notification_notificationId F)).
    refine (conj _ (conj _ _)).
    + reflexivity.
    + exact Hs.
    + intros t. rewrite Hm, HF. tauto.
Qed.
Print Assumptions operation_19_holds.
