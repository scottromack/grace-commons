(* Generated from library/atoms/permissions.idd by tools/grace/rocq_statements.py: the method bites. Of each
   action, each statement taken away in turn, `one_outcome` leaves a branch open (`Fail`), so no statement of the page
   is idle in permissions_one_outcome.v. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.permissions grace.permissions_seam grace.permissions_service.
Require Import permissions_statements permissions_effect_statements permissions_answer_statements permissions_frame_statements permissions_invariant_statements permissions_one_outcome.
Require Import hydra.lib.base hydra.core.lib.ordering equality refusal_form outcome_form.
Import ListNotations.

(* What equal and gt mean on the two types the rules compare, from equality.v's statements. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.
