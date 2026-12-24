(* Generated from library/atoms/due-date.idd by tools/grace/rocq_statements.py --proofs: beside each
   statement of the five statement modules that no other file of the proof folder proves or shows false, the proof
   that is the same one line for every statement, by_form, which tries every form in the order Task's forms.v writes
   once and stops at the first that closes the goal (Task's proof folder). A statement Rocq refuses by_form is named
   in a comment, with Rocq's first line, as tools/grace/rocq_forms.py recorded it (due_date_form_refused.tsv). Never
   edited (unit `proof: the form's name printed for every open statement`). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.optionals hydra.core.lib.equality.
Require Import grace.due_date grace.due_date_seam grace.due_date_service.
Require Import equality host_laws refusal_form call_form invariant_form forms due_date_statements due_date_effect_statements due_date_answer_statements due_date_frame_statements due_date_invariant_statements.
Import ListNotations.

(* What equal and gt mean on strings and on whole numbers, from equality.v's statements, as the forms take them. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

Theorem operation_1_by_form : due_date_statements.operation_1. Proof. by_form. Qed.
Theorem operation_2_by_form : due_date_statements.operation_2. Proof. by_form. Qed.
Theorem operation_3_by_form : due_date_statements.operation_3. Proof. by_form. Qed.
Theorem operation_4_by_form : due_date_statements.operation_4. Proof. by_form. Qed.
Theorem operation_5_by_form : due_date_effect_statements.operation_5. Proof. by_form. Qed.
Theorem operation_6_by_form : due_date_effect_statements.operation_6. Proof. by_form. Qed.
Theorem operation_9_by_form : due_date_effect_statements.operation_9. Proof. by_form. Qed.
Theorem operation_8_by_form : due_date_answer_statements.operation_8. Proof. by_form. Qed.
Theorem operation_11_by_form : due_date_answer_statements.operation_11. Proof. by_form. Qed.
Theorem operation_12_by_form : due_date_answer_statements.operation_12. Proof. by_form. Qed.
Theorem operation_13_by_form : due_date_answer_statements.operation_13. Proof. by_form. Qed.
Theorem operation_14_by_form : due_date_answer_statements.operation_14. Proof. by_form. Qed.
Theorem operation_15_by_form : due_date_answer_statements.operation_15. Proof. by_form. Qed.
Theorem operation_7_by_form : due_date_frame_statements.operation_7. Proof. by_form. Qed.
Theorem operation_10_by_form : due_date_frame_statements.operation_10. Proof. by_form. Qed.
Theorem operation_16_by_form : due_date_frame_statements.operation_16. Proof. by_form. Qed.
Theorem invariant_1_1_kept_by_set_by_form : due_date_invariant_statements.invariant_1_1_kept_by_set. Proof. by_form. Qed.
Theorem invariant_1_1_kept_by_clear_by_form : due_date_invariant_statements.invariant_1_1_kept_by_clear. Proof. by_form. Qed.
(* invariant_3_1_kept_by_set: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
Theorem invariant_3_1_kept_by_clear_by_form : due_date_invariant_statements.invariant_3_1_kept_by_clear. Proof. by_form. Qed.
