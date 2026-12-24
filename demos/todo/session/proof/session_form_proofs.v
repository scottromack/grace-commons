(* Generated from library/atoms/session.idd by tools/grace/rocq_statements.py --proofs: beside each
   statement of the five statement modules that no other file of the proof folder proves or shows false, the proof
   that is the same one line for every statement, by_form, which tries every form in the order Task's forms.v writes
   once and stops at the first that closes the goal (Task's proof folder). A statement Rocq refuses by_form is named
   in a comment, with Rocq's first line, as tools/grace/rocq_forms.py recorded it (session_form_refused.tsv). Never
   edited (unit `proof: the form's name printed for every open statement`). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.optionals hydra.core.lib.equality.
Require Import grace.session grace.session_seam grace.session_service.
Require Import equality host_laws refusal_form call_form invariant_form forms session_statements session_effect_statements session_answer_statements session_frame_statements session_invariant_statements.
Import ListNotations.

(* What equal and gt mean on strings and on whole numbers, from equality.v's statements, as the forms take them. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

Theorem operation_4_by_form : session_statements.operation_4. Proof. by_form. Qed.
Theorem operation_5_by_form : session_statements.operation_5. Proof. by_form. Qed.
Theorem operation_8_by_form : session_statements.operation_8. Proof. by_form. Qed.
(* operation_55: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 1 goal left, the first: inr {| issueOutcome_answer := IssueAnswer_Issued {| issueIssued_sessionTokenDigest := session_sessionTokenDigest {| session_sessionTokenDigest := read_allocatedSessionTokenDigest reads; session_sessionId := read_allocatedSessionId reads; session_principalRef := principalRef; session_credentialId :=  *)
Theorem operation_66_by_form : session_statements.operation_66. Proof. by_form. Qed.
Theorem operation_22_by_form : session_statements.operation_22. Proof. by_form. Qed.
(* operation_23: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 7 goals left, the first: inl (RevokeRejection_InvalidRequest tt) = inl (RevokeRejection_AlreadyTerminal tt) *)
(* operation_25: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 2 goals left, the first: inl (RevokeRejection_AlreadyTerminal tt) = inl (RevokeRejection_InvalidRequest tt) *)
(* operation_26: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 2 goals left, the first: inl (RevokeRejection_AlreadyTerminal tt) = inl (RevokeRejection_InvalidRequest tt) *)
(* operation_57: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 2 goals left, the first: inl (RevokeRejection_AlreadyTerminal tt) = inl (RevokeRejection_InvalidRequest tt) *)
Theorem string_7_by_form : session_statements.string_7. Proof. by_form. Qed.
(* string_9: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 2 goals left, the first: inl (RevokeRejection_AlreadyTerminal tt) = inl (RevokeRejection_InvalidRequest tt) *)
(* string_10: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 2 goals left, the first: inl (RevokeRejection_AlreadyTerminal tt) = inl (RevokeRejection_InvalidRequest tt) *)
Theorem operation_2_by_form : session_effect_statements.operation_2. Proof. by_form. Qed.
Theorem operation_9_by_form : session_effect_statements.operation_9. Proof. by_form. Qed.
Theorem operation_10_by_form : session_effect_statements.operation_10. Proof. by_form. Qed.
Theorem operation_50_by_form : session_effect_statements.operation_50. Proof. by_form. Qed.
Theorem operation_51_by_form : session_effect_statements.operation_51. Proof. by_form. Qed.
Theorem operation_58_by_form : session_effect_statements.operation_58. Proof. by_form. Qed.
Theorem operation_62_by_form : session_effect_statements.operation_62. Proof. by_form. Qed.
Theorem operation_67_by_form : session_effect_statements.operation_67. Proof. by_form. Qed.
(* operation_28: Rocq refuses by_form. — No applicable tactic.; call_form alone: 7 goals left, the first: exists out : RevokeOutcome, inl (RevokeRejection_InvalidRequest tt) = inr out /\ (exists w : Session, In (Write_Record w) (revokeOutcome_writes out)) /\ (forall w : Session, In (Write_Record w) (revokeOutcome_writes out) -> session_status w = SessionState_Revoked tt) *)
(* operation_29: Rocq refuses by_form. — No applicable tactic.; call_form alone: 7 goals left, the first: exists out : RevokeOutcome, inl (RevokeRejection_InvalidRequest tt) = inr out /\ (exists w : Session, In (Write_Record w) (revokeOutcome_writes out)) /\ (forall w : Session, In (Write_Record w) (revokeOutcome_writes out) -> session_revokedAt w = Some (read_now reads)) *)
(* operation_30: Rocq refuses by_form. — No applicable tactic.; call_form alone: 7 goals left, the first: exists out : RevokeOutcome, inl (RevokeRejection_InvalidRequest tt) = inr out /\ (exists w : Session, In (Write_Record w) (revokeOutcome_writes out)) /\ (forall w : Session, In (Write_Record w) (revokeOutcome_writes out) -> session_revokedByRef w = Some revokedByRef) *)
(* operation_31: Rocq refuses by_form. — No applicable tactic.; call_form alone: 7 goals left, the first: exists out : RevokeOutcome, inl (RevokeRejection_InvalidRequest tt) = inr out /\ (exists w : Session, In (Write_Record w) (revokeOutcome_writes out)) /\ (forall w : Session, In (Write_Record w) (revokeOutcome_writes out) -> session_revocationReason w = Some reason) *)
(* operation_68: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : RevokeSessionsForCredentialOutcome, inr {| revokeSessionsForCredentialOutcome_answer := "ok"; revokeSessionsForCredentialOutcome_writes := lists.map (fun r : Session => Write_Record {| session_sessionTokenDigest := session_sessionTokenDigest r; session_sessionId := session_sessionId r;  *)
Theorem operation_14_by_form : session_answer_statements.operation_14. Proof. by_form. Qed.
(* operation_15: Rocq refuses by_form. — No applicable tactic.; call_form alone: 3 goals left, the first: exists out : ValidateOutcome, inr {| validateOutcome_answer := ValidateAnswer_Valid {| validateValid_principalRef := session_principalRef session; validateValid_expiresAt := session_expiresAt session |}; validateOutcome_writes := [] |} = inr out /\ validateOutcome_answer out = ValidateAnswer_Invalid *)
(* operation_16: Rocq refuses by_form. — No applicable tactic.; call_form alone: 2 goals left, the first: exists out : ValidateOutcome, inr {| validateOutcome_answer := ValidateAnswer_Invalid (ValidationFailure_Revoked tt); validateOutcome_writes := [] |} = inr out /\ validateOutcome_answer out = ValidateAnswer_Invalid (ValidationFailure_Expired tt) *)
(* operation_17: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : ValidateOutcome, inr {| validateOutcome_answer := ValidateAnswer_Invalid (ValidationFailure_Expired tt); validateOutcome_writes := [] |} = inr out /\ (validateOutcome_answer out = ValidateAnswer_Invalid (ValidationFailure_Expired tt) -> session_status session = SessionState_Active tt) *)
(* operation_18: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : ValidateOutcome, inr {| validateOutcome_answer := ValidateAnswer_Invalid (ValidationFailure_Revoked tt); validateOutcome_writes := [] |} = inr out /\ validateOutcome_answer out = ValidateAnswer_Valid {| validateValid_principalRef := session_principalRef session; validateValid_expiresAt  *)
(* operation_33: Rocq refuses by_form. — No applicable tactic.; call_form alone: 7 goals left, the first: exists out : RevokeOutcome, inl (RevokeRejection_InvalidRequest tt) = inr out /\ revokeOutcome_answer out = "revoked"%string *)
Theorem operation_73_by_form : session_answer_statements.operation_73. Proof. by_form. Qed.
Theorem operation_20_by_form : session_frame_statements.operation_20. Proof. by_form. Qed.
(* operation_74: Rocq refuses by_form. — No applicable tactic.; frame_form alone: 1 goal left, the first: revokeSessionsForCredentialOutcome_writes {| revokeSessionsForCredentialOutcome_answer := "ok"; revokeSessionsForCredentialOutcome_writes := lists.map (fun r : Session => Write_Record {| session_sessionTokenDigest := session_sessionTokenDigest r; session_sessionId := session_sessionId r; session_pri *)
Theorem operation_39_by_form : session_frame_statements.operation_39. Proof. by_form. Qed.
Theorem identity_5_kept_by_issue_by_form : session_invariant_statements.identity_5_kept_by_issue. Proof. by_form. Qed.
Theorem identity_5_kept_by_revoke_by_form : session_invariant_statements.identity_5_kept_by_revoke. Proof. by_form. Qed.
(* identity_5_kept_by_revoke_sessions_for_credential: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
Theorem invariant_7_1_kept_by_issue_by_form : session_invariant_statements.invariant_7_1_kept_by_issue. Proof. by_form. Qed.
Theorem invariant_7_1_kept_by_revoke_by_form : session_invariant_statements.invariant_7_1_kept_by_revoke. Proof. by_form. Qed.
(* invariant_7_1_kept_by_revoke_sessions_for_credential: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
(* invariant_7_3_kept_by_issue: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
(* invariant_7_3_kept_by_revoke: Rocq refuses by_form. — stopped at 4.5 GB, over the 4 GB a Rocq job may take; kept_form alone: stopped at 4.2 GB, over the 4 GB a Rocq job may take *)
(* invariant_7_3_kept_by_revoke_sessions_for_credential: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
