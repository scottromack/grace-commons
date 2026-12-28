(* Generated from library/atoms/notification.idd by tools/grace/rocq_statements.py: the method bites. Of each
   action, each statement taken away in turn, `one_outcome` leaves a branch open (`Fail`), so no statement of the page
   is idle in notification_one_outcome.v. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.notification grace.notification_seam grace.notification_service.
Require Import notification_statements notification_effect_statements notification_answer_statements notification_frame_statements notification_invariant_statements notification_one_outcome.
Require Import hydra.lib.base hydra.core.lib.ordering equality refusal_form outcome_form.
Import ListNotations.

(* What equal and gt mean on the two types the rules compare, from equality.v's statements. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

(* [Status Of] without operation_18: a branch stays open. *)
Goal forall (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.StatusOfRejection) (grace.notification_seam.StatusOfOutcome)), operation_18b f -> operation_17 f -> operation_22 f -> forall rt reads notificationId, agree grace.notification_seam.statusOfOutcome_answer grace.notification_seam.statusOfOutcome_writes (f rt reads notificationId) (statusOf rt reads notificationId).
Proof. intros f H0 H1 H2; hnf in H0, H1, H2.
Fail (one_outcome statusOf; fail). Abort.

(* [Status Of] without operation_18b: a branch stays open. *)
Goal forall (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.StatusOfRejection) (grace.notification_seam.StatusOfOutcome)), operation_18 f -> operation_17 f -> operation_22 f -> forall rt reads notificationId, agree grace.notification_seam.statusOfOutcome_answer grace.notification_seam.statusOfOutcome_writes (f rt reads notificationId) (statusOf rt reads notificationId).
Proof. intros f H0 H1 H2; hnf in H0, H1, H2.
Fail (one_outcome statusOf; fail). Abort.

(* [Status Of] without operation_17: a branch stays open. *)
Goal forall (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.StatusOfRejection) (grace.notification_seam.StatusOfOutcome)), operation_18 f -> operation_18b f -> operation_22 f -> forall rt reads notificationId, agree grace.notification_seam.statusOfOutcome_answer grace.notification_seam.statusOfOutcome_writes (f rt reads notificationId) (statusOf rt reads notificationId).
Proof. intros f H0 H1 H2; hnf in H0, H1, H2.
Fail (one_outcome statusOf; fail). Abort.

(* [Status Of] without operation_22: a branch stays open. *)
Goal forall (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.StatusOfRejection) (grace.notification_seam.StatusOfOutcome)), operation_18 f -> operation_18b f -> operation_17 f -> forall rt reads notificationId, agree grace.notification_seam.statusOfOutcome_answer grace.notification_seam.statusOfOutcome_writes (f rt reads notificationId) (statusOf rt reads notificationId).
Proof. intros f H0 H1 H2; hnf in H0, H1, H2.
Fail (one_outcome statusOf; fail). Abort.
