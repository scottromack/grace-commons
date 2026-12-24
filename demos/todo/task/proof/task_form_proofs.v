(* Generated from library/atoms/task.idd by tools/grace/rocq_statements.py --proofs: beside each
   statement of the five statement modules that no other file of the proof folder proves or shows false, the proof
   that is the same one line for every statement, by_form, which tries every form in the order Task's forms.v writes
   once and stops at the first that closes the goal (Task's proof folder). A statement Rocq refuses by_form is named
   in a comment, with Rocq's first line, as tools/grace/rocq_forms.py recorded it (task_form_refused.tsv). Never
   edited (unit `proof: the form's name printed for every open statement`). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.optionals hydra.core.lib.equality.
Require Import grace.task grace.task_seam grace.task_service.
Require Import equality host_laws refusal_form call_form invariant_form forms task_statements task_effect_statements task_invariant_statements.
Import ListNotations.

(* What equal and gt mean on strings and on whole numbers, from equality.v's statements, as the forms take them. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

Theorem operation_86_by_form : task_statements.operation_86. Proof. by_form. Qed.
Theorem operation_87_by_form : task_statements.operation_87. Proof. by_form. Qed.
Theorem operation_87_found_by_form : task_statements.operation_87_found. Proof. by_form. Qed.
Theorem operation_88_by_form : task_statements.operation_88. Proof. by_form. Qed.
Theorem operation_89_by_form : task_statements.operation_89. Proof. by_form. Qed.
(* operation_90: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 2 goals left, the first: inr {| moveOutcome_answer := "ok"; moveOutcome_writes := cons_ (Write_Record {| task_description := task_description task; task_note := task_note task; task_addedAt := task_addedAt task; task_lastEditedAt := task_lastEditedAt task; task_completedAt := task_completedAt task; task_completedBy := task_ *)
(* operation_48_move: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : MoveOutcome, inl (MoveRejection_DuplicateActive tt) = inr out /\ Datatypes.length (List.filter (fun w : Write => match w with | Write_Append _ => true | _ => false end) (moveOutcome_writes out)) = 1 *)
(* operation_91: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : MoveOutcome, inl (MoveRejection_DuplicateActive tt) = inr out /\ (exists w : Task, In (Write_Record w) (moveOutcome_writes out)) /\ (forall w : Task, In (Write_Record w) (moveOutcome_writes out) -> task_listId w = listId) *)
(* operation_92: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : MoveOutcome, inl (MoveRejection_DuplicateActive tt) = inr out /\ (forall w : Task, In (Write_Record w) (moveOutcome_writes out) -> task_description w = task_description task /\ task_note w = task_note task /\ task_addedAt w = task_addedAt task /\ task_lastEditedAt w = task_lastEditedAt  *)
Theorem identity_5_kept_by_move_by_form : task_invariant_statements.identity_5_kept_by_move. Proof. by_form. Qed.
(* invariant_6_1_kept_by_move: Rocq refuses by_form. — stopped at 4.0 GB, over the 4 GB a Rocq job may take; kept_form alone: stopped at 4.0 GB, over the 4 GB a Rocq job may take *)
Theorem invariant_7_1_kept_by_move_by_form : task_invariant_statements.invariant_7_1_kept_by_move. Proof. by_form. Qed.
Theorem invariant_7_2_kept_by_move_by_form : task_invariant_statements.invariant_7_2_kept_by_move. Proof. by_form. Qed.
Theorem invariant_7_3_kept_by_move_by_form : task_invariant_statements.invariant_7_3_kept_by_move. Proof. by_form. Qed.
