(* Generated from library/atoms/due-date.idd by tools/grace/rocq_statements.py: the method bites. Of each
   action, each statement taken away in turn, `one_outcome` leaves a branch open (`Fail`), so no statement of the page
   is idle in due_date_one_outcome.v. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.due_date grace.due_date_seam grace.due_date_service.
Require Import due_date_statements due_date_effect_statements due_date_answer_statements due_date_frame_statements due_date_invariant_statements due_date_one_outcome.
Require Import hydra.lib.base hydra.core.lib.ordering equality refusal_form outcome_form.
Import ListNotations.

(* What equal and gt mean on the two types the rules compare, from equality.v's statements. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

(* [Read] without operation_13: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ReadOutcome)), operation_14 f -> operation_15 f -> operation_16 f -> forall rt reads itemReference, agree grace.due_date_seam.readOutcome_answer grace.due_date_seam.readOutcome_writes (f rt reads itemReference) (read rt reads itemReference).
Proof. intros f H0 H1 H2; hnf in H0, H1, H2.
Fail (one_outcome read; fail). Abort.

(* [Read] without operation_14: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ReadOutcome)), operation_13 f -> operation_15 f -> operation_16 f -> forall rt reads itemReference, agree grace.due_date_seam.readOutcome_answer grace.due_date_seam.readOutcome_writes (f rt reads itemReference) (read rt reads itemReference).
Proof. intros f H0 H1 H2; hnf in H0, H1, H2.
Fail (one_outcome read; fail). Abort.

(* [Read] without operation_15: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ReadOutcome)), operation_13 f -> operation_14 f -> operation_16 f -> forall rt reads itemReference, agree grace.due_date_seam.readOutcome_answer grace.due_date_seam.readOutcome_writes (f rt reads itemReference) (read rt reads itemReference).
Proof. intros f H0 H1 H2; hnf in H0, H1, H2.
Fail (one_outcome read; fail). Abort.

(* [Read] without operation_16: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ReadOutcome)), operation_13 f -> operation_14 f -> operation_15 f -> forall rt reads itemReference, agree grace.due_date_seam.readOutcome_answer grace.due_date_seam.readOutcome_writes (f rt reads itemReference) (read rt reads itemReference).
Proof. intros f H0 H1 H2; hnf in H0, H1, H2.
Fail (one_outcome read; fail). Abort.
