(* Generated from library/atoms/profile.idd by tools/grace/rocq_statements.py --proofs: beside each
   statement of the five statement modules that no other file of the proof folder proves or shows false, the proof
   that is the same one line for every statement, by_form, which tries every form in the order Task's forms.v writes
   once and stops at the first that closes the goal (Task's proof folder). A statement Rocq refuses by_form is named
   in a comment, with Rocq's first line, as tools/grace/rocq_forms.py recorded it (profile_form_refused.tsv). Never
   edited (unit `proof: the form's name printed for every open statement`). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.optionals hydra.core.lib.equality.
Require Import grace.profile grace.profile_seam grace.profile_service.
Require Import equality host_laws refusal_form call_form invariant_form forms profile_statements profile_effect_statements profile_answer_statements profile_frame_statements profile_invariant_statements.
Import ListNotations.

(* What equal and gt mean on strings and on whole numbers, from equality.v's statements, as the forms take them. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

Theorem operation_1_create_by_form : profile_statements.operation_1_create. Proof. by_form. Qed.
Theorem operation_1_set_user_name_by_form : profile_statements.operation_1_set_user_name. Proof. by_form. Qed.
Theorem operation_1_destroy_by_form : profile_statements.operation_1_destroy. Proof. by_form. Qed.
Theorem operation_2_by_form : profile_statements.operation_2. Proof. by_form. Qed.
Theorem operation_3_create_by_form : profile_statements.operation_3_create. Proof. by_form. Qed.
Theorem operation_3_set_user_name_by_form : profile_statements.operation_3_set_user_name. Proof. by_form. Qed.
(* operation_4: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 6 goals left, the first: inl (CreateRejection_EmailTaken tt) = inl (CreateRejection_ProfileExists tt) *)
(* operation_5: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 6 goals left, the first: inl (CreateRejection_ProfileExists tt) = inl (CreateRejection_EmailTaken tt) *)
(* operation_10: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 4 goals left, the first: inr {| setUserNameOutcome_answer := "ok"; setUserNameOutcome_writes := cons_ (Write_Record {| profile_actorId := profile_actorId p; profile_email := profile_email p; profile_userName := None; profile_creationInstant := profile_creationInstant p |}) [] |} = inl (SetUserNameRejection_UnknownProfile tt *)
Theorem profile_1_by_form : profile_effect_statements.profile_1. Proof. by_form. Qed.
Theorem profile_2_by_form : profile_effect_statements.profile_2. Proof. by_form. Qed.
Theorem profile_6_by_form : profile_effect_statements.profile_6. Proof. by_form. Qed.
Theorem operation_6_by_form : profile_effect_statements.operation_6. Proof. by_form. Qed.
Theorem operation_7_by_form : profile_effect_statements.operation_7. Proof. by_form. Qed.
Theorem operation_8_by_form : profile_effect_statements.operation_8. Proof. by_form. Qed.
(* operation_11: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : SetUserNameOutcome, inr {| setUserNameOutcome_answer := "ok"; setUserNameOutcome_writes := [] |} = inr out /\ (exists w : Profile, In (Write_Record w) (setUserNameOutcome_writes out)) /\ (forall w : Profile, In (Write_Record w) (setUserNameOutcome_writes out) -> profile_userName w = Som *)
Theorem operation_12_by_form : profile_effect_statements.operation_12. Proof. by_form. Qed.
Theorem operation_9_by_form : profile_answer_statements.operation_9. Proof. by_form. Qed.
(* operation_14: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : SetUserNameOutcome, inl (SetUserNameRejection_UnknownProfile tt) = inr out /\ setUserNameOutcome_answer out = "ok"%string *)
Theorem operation_15_by_form : profile_answer_statements.operation_15. Proof. by_form. Qed.
Theorem operation_16_by_form : profile_answer_statements.operation_16. Proof. by_form. Qed.
Theorem operation_18_by_form : profile_answer_statements.operation_18. Proof. by_form. Qed.
(* operation_19: Rocq refuses by_form. — No applicable tactic.; call_form alone: 2 goals left, the first: exists out : FindByEmailOutcome, inr {| findByEmailOutcome_answer := FindByEmailAnswer_Found {| findByEmailFound_actorId := profile_actorId p; findByEmailFound_userName := Some s; findByEmailFound_displayName := s; findByEmailFound_creationInstant := profile_creationInstant p |}; findByEmailOutcome_ *)
(* operation_21: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : DestroyOutcome, inr {| destroyOutcome_answer := DestroyAnswer_Destroyed {| destroyDestroyed_actorId := actorId |}; destroyOutcome_writes := cons_ (Write_Erase profile) [] |} = inr out /\ destroyOutcome_answer out = DestroyAnswer_Destroyed {| destroyDestroyed_actorId := profile_actorId p *)
Theorem operation_24_by_form : profile_answer_statements.operation_24. Proof. by_form. Qed.
(* operation_13: Rocq refuses by_form. — No applicable tactic.; frame_form alone: 2 goals left, the first: setUserNameOutcome_writes {| setUserNameOutcome_answer := "ok"; setUserNameOutcome_writes := cons_ (Write_Record {| profile_actorId := profile_actorId profile; profile_email := profile_email profile; profile_userName := None; profile_creationInstant := profile_creationInstant profile |}) [] |} = [] *)
Theorem operation_23_by_form : profile_frame_statements.operation_23. Proof. by_form. Qed.
Theorem operation_17_by_form : profile_frame_statements.operation_17. Proof. by_form. Qed.
Theorem operation_20_by_form : profile_frame_statements.operation_20. Proof. by_form. Qed.
Theorem operation_22_by_form : profile_frame_statements.operation_22. Proof. by_form. Qed.
Theorem invariant_1_1_kept_by_create_by_form : profile_invariant_statements.invariant_1_1_kept_by_create. Proof. by_form. Qed.
Theorem invariant_1_1_kept_by_set_user_name_by_form : profile_invariant_statements.invariant_1_1_kept_by_set_user_name. Proof. by_form. Qed.
Theorem invariant_1_1_kept_by_destroy_by_form : profile_invariant_statements.invariant_1_1_kept_by_destroy. Proof. by_form. Qed.
Theorem invariant_1_2_kept_by_create_by_form : profile_invariant_statements.invariant_1_2_kept_by_create. Proof. by_form. Qed.
(* invariant_1_2_kept_by_set_user_name: Rocq refuses by_form. — stopped at 4.3 GB, over the 4 GB a Rocq job may take; kept_form alone: stopped at 4.2 GB, over the 4 GB a Rocq job may take *)
Theorem invariant_1_2_kept_by_destroy_by_form : profile_invariant_statements.invariant_1_2_kept_by_destroy. Proof. by_form. Qed.
(* invariant_2_1_kept_by_create: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
Theorem invariant_2_1_kept_by_set_user_name_by_form : profile_invariant_statements.invariant_2_1_kept_by_set_user_name. Proof. by_form. Qed.
Theorem invariant_2_1_kept_by_destroy_by_form : profile_invariant_statements.invariant_2_1_kept_by_destroy. Proof. by_form. Qed.
(* invariant_3_1_kept_by_create: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
Theorem invariant_3_1_kept_by_set_user_name_by_form : profile_invariant_statements.invariant_3_1_kept_by_set_user_name. Proof. by_form. Qed.
Theorem invariant_3_1_kept_by_destroy_by_form : profile_invariant_statements.invariant_3_1_kept_by_destroy. Proof. by_form. Qed.
(* invariant_3_2_kept_by_create: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
Theorem invariant_3_2_kept_by_set_user_name_by_form : profile_invariant_statements.invariant_3_2_kept_by_set_user_name. Proof. by_form. Qed.
Theorem invariant_3_2_kept_by_destroy_by_form : profile_invariant_statements.invariant_3_2_kept_by_destroy. Proof. by_form. Qed.
(* invariant_3_3_kept_by_create: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
(* invariant_3_3_kept_by_set_user_name: Rocq refuses by_form. — stopped at 4.2 GB, over the 4 GB a Rocq job may take; kept_form alone: stopped at 4.0 GB, over the 4 GB a Rocq job may take *)
Theorem invariant_3_3_kept_by_destroy_by_form : profile_invariant_statements.invariant_3_3_kept_by_destroy. Proof. by_form. Qed.
