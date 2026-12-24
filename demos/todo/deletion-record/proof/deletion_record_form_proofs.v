(* Generated from library/atoms/deletion-record.idd by tools/grace/rocq_statements.py --proofs: beside each
   statement of the five statement modules that no other file of the proof folder proves or shows false, the proof
   that is the same one line for every statement, by_form, which tries every form in the order Task's forms.v writes
   once and stops at the first that closes the goal (Task's proof folder). A statement Rocq refuses by_form is named
   in a comment, with Rocq's first line, as tools/grace/rocq_forms.py recorded it (deletion_record_form_refused.tsv). Never
   edited (unit `proof: the form's name printed for every open statement`). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.optionals hydra.core.lib.equality.
Require Import grace.deletion_record grace.deletion_record_seam grace.deletion_record_service.
Require Import equality host_laws refusal_form call_form invariant_form forms deletion_record_statements deletion_record_effect_statements deletion_record_answer_statements deletion_record_frame_statements deletion_record_invariant_statements.
Import ListNotations.

(* What equal and gt mean on strings and on whole numbers, from equality.v's statements, as the forms take them. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

(* operation_4: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 24 goals left, the first: inl (RecordDestructionRejection_InvalidRequest tt) = inl (RecordDestructionRejection_Duplicate tt) *)
(* operation_5: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 1 goal left, the first: inl (RecordDestructionRejection_Duplicate tt) = inl (RecordDestructionRejection_InvalidRequest tt) *)
(* operation_6: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 1 goal left, the first: inl (RecordDestructionRejection_Duplicate tt) = inl (RecordDestructionRejection_InvalidRequest tt) *)
(* operation_7: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 1 goal left, the first: inl (RecordDestructionRejection_Duplicate tt) = inl (RecordDestructionRejection_InvalidRequest tt) *)
(* operation_8: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 1 goal left, the first: inl (RecordDestructionRejection_Duplicate tt) = inl (RecordDestructionRejection_InvalidRequest tt) *)
(* operation_9: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 1 goal left, the first: inl (RecordDestructionRejection_Duplicate tt) = inl (RecordDestructionRejection_InvalidRequest tt) *)
(* operation_28: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 2 goals left, the first: inl (RecordDestructionRejection_Duplicate tt) = inl (RecordDestructionRejection_InvalidRequest tt) *)
(* operation_29: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 2 goals left, the first: inl (RecordDestructionRejection_Duplicate tt) = inl (RecordDestructionRejection_InvalidRequest tt) *)
(* operation_30: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 2 goals left, the first: inl (RecordDestructionRejection_Duplicate tt) = inl (RecordDestructionRejection_InvalidRequest tt) *)
(* operation_31: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 2 goals left, the first: inl (RecordDestructionRejection_Duplicate tt) = inl (RecordDestructionRejection_InvalidRequest tt) *)
(* operation_32: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 2 goals left, the first: inl (RecordDestructionRejection_Duplicate tt) = inl (RecordDestructionRejection_InvalidRequest tt) *)
(* operation_33: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 1 goal left, the first: inl (RecordDestructionRejection_Duplicate tt) = inl (RecordDestructionRejection_InvalidRequest tt) *)
Theorem operation_14_by_form : deletion_record_statements.operation_14. Proof. by_form. Qed.
Theorem operation_18_by_form : deletion_record_statements.operation_18. Proof. by_form. Qed.
Theorem operation_19_by_form : deletion_record_statements.operation_19. Proof. by_form. Qed.
Theorem operation_25_by_form : deletion_record_statements.operation_25. Proof. by_form. Qed.
Theorem operation_26_by_form : deletion_record_statements.operation_26. Proof. by_form. Qed.
Theorem operation_27_by_form : deletion_record_statements.operation_27. Proof. by_form. Qed.
(* operation_1: Rocq refuses by_form. — no answer in 300 s (the run was stopped); call_form alone: no answer in 60 s *)
(* operation_2: Rocq refuses by_form. — no answer in 300 s (the run was stopped); call_form alone: no answer in 60 s *)
(* operation_3: Rocq refuses by_form. — no answer in 300 s (the run was stopped); call_form alone: no answer in 60 s *)
(* operation_12: Rocq refuses by_form. — No applicable tactic.; call_form alone: 2 goals left, the first: exists out : ReadDeletionRecordOutcome, inr {| readDeletionRecordOutcome_answer := ReadDeletionRecordAnswer_DeletionRecord d; readDeletionRecordOutcome_writes := [] |} = inr out /\ readDeletionRecordOutcome_answer out = ReadDeletionRecordAnswer_DeletionRecord deletionRecord *)
(* operation_13: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : ReadDeletionRecordOutcome, inr {| readDeletionRecordOutcome_answer := ReadDeletionRecordAnswer_DeletionRecord d; readDeletionRecordOutcome_writes := [] |} = inr out /\ readDeletionRecordOutcome_answer out = ReadDeletionRecordAnswer_None tt *)
(* operation_15: Rocq refuses by_form. — No applicable tactic.; call_form alone: 2 goals left, the first: exists out : ListDestroyedOutcome, inr {| listDestroyedOutcome_answer := take (runtime_pageSize rt) (sortBy (fun o : DeletionRecord => runtime_instantKey rt (deletionRecord_destructionInstant o)) (sortBy (fun o : DeletionRecord => deletionRecord_destroyedId o) (List.filter (fun t : DeletionRecord => *)
(* operation_16: Rocq refuses by_form. — No applicable tactic.; call_form alone: 2 goals left, the first: exists out : ListDestroyedOutcome, inr {| listDestroyedOutcome_answer := take (runtime_pageSize rt) (sortBy (fun o : DeletionRecord => runtime_instantKey rt (deletionRecord_destructionInstant o)) (sortBy (fun o : DeletionRecord => deletionRecord_destroyedId o) (List.filter (fun t : DeletionRecord => *)
Theorem operation_20_by_form : deletion_record_frame_statements.operation_20. Proof. by_form. Qed.
Theorem operation_21_by_form : deletion_record_frame_statements.operation_21. Proof. by_form. Qed.
(* operation_24: Rocq refuses by_form. — No applicable tactic.; frame_form alone: 2 goals left, the first: forall t : DeletionRecord, In t (listDestroyedOutcome_answer {| listDestroyedOutcome_answer := take (runtime_pageSize rt) (sortBy (fun o : DeletionRecord => runtime_instantKey rt (deletionRecord_destructionInstant o)) (sortBy (fun o : DeletionRecord => deletionRecord_destroyedId o) (List.filter (fun *)
Theorem invariant_2_1_kept_by_record_destruction_by_form : deletion_record_invariant_statements.invariant_2_1_kept_by_record_destruction. Proof. by_form. Qed.
Theorem invariant_4_1_kept_by_record_destruction_by_form : deletion_record_invariant_statements.invariant_4_1_kept_by_record_destruction. Proof. by_form. Qed.
(* invariant_4_2_kept_by_record_destruction: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
(* invariant_4_3_kept_by_record_destruction: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
