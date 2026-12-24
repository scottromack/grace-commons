(* Generated from library/atoms/actor-identity.idd by tools/grace/rocq_statements.py --proofs: beside each
   statement of the five statement modules that no other file of the proof folder proves or shows false, the proof
   that is the same one line for every statement, by_form, which tries every form in the order Task's forms.v writes
   once and stops at the first that closes the goal (Task's proof folder). A statement Rocq refuses by_form is named
   in a comment, with Rocq's first line, as tools/grace/rocq_forms.py recorded it (actor_identity_form_refused.tsv). Never
   edited (unit `proof: the form's name printed for every open statement`). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.optionals hydra.core.lib.equality.
Require Import grace.actor_identity grace.actor_identity_seam grace.actor_identity_service.
Require Import equality host_laws refusal_form call_form invariant_form forms actor_identity_statements actor_identity_effect_statements actor_identity_answer_statements actor_identity_frame_statements actor_identity_invariant_statements.
Import ListNotations.

(* What equal and gt mean on strings and on whole numbers, from equality.v's statements, as the forms take them. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

Theorem operation_6_by_form : actor_identity_statements.operation_6. Proof. by_form. Qed.
Theorem operation_7_by_form : actor_identity_statements.operation_7. Proof. by_form. Qed.
Theorem operation_8_by_form : actor_identity_statements.operation_8. Proof. by_form. Qed.
(* operation_9: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 4 goals left, the first: inl (AttestRejection_RegistryUnavailable tt) = inl (AttestRejection_InvalidCredential tt) *)
(* operation_31: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 4 goals left, the first: inl (AttestRejection_RegistryUnavailable tt) = inl (AttestRejection_InvalidCredential tt) *)
(* operation_33: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 8 goals left, the first: inl (AttestRejection_MechanismUnavailable tt) = inl (AttestRejection_RegistryUnavailable tt) *)
(* operation_36: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 4 goals left, the first: inl (AttestRejection_RegistryUnavailable tt) = inl (AttestRejection_InvalidCredential tt) *)
Theorem operation_37_by_form : actor_identity_statements.operation_37. Proof. by_form. Qed.
(* operation_40: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 8 goals left, the first: inl (AttestRejection_RegistryUnavailable tt) = inl (AttestRejection_MechanismUnavailable tt) *)
(* operation_1: Rocq refuses by_form. — No applicable tactic.; call_form alone: 7 goals left, the first: exists out : AttestOutcome, inl (AttestRejection_RegistryUnavailable tt) = inr out /\ Datatypes.length (List.filter (fun w : Write => match w with | Write_Record _ => true | _ => false end) (attestOutcome_writes out)) = 1 /\ (forall w : Attestation, In (Write_Record w) (attestOutcome_writes out) ->  *)
(* operation_2: Rocq refuses by_form. — No applicable tactic.; call_form alone: 7 goals left, the first: exists out : AttestOutcome, inl (AttestRejection_RegistryUnavailable tt) = inr out /\ Datatypes.length (List.filter (fun w : Write => match w with | Write_Record _ => true | _ => false end) (attestOutcome_writes out)) = 1 *)
(* operation_3: Rocq refuses by_form. — No applicable tactic.; call_form alone: 7 goals left, the first: exists out : AttestOutcome, inl (AttestRejection_RegistryUnavailable tt) = inr out /\ (exists w : Attestation, In (Write_Record w) (attestOutcome_writes out)) /\ (forall w : Attestation, In (Write_Record w) (attestOutcome_writes out) -> attestation_attestedAt w = read_now reads) *)
(* operation_38: Rocq refuses by_form. — No applicable tactic.; call_form alone: 7 goals left, the first: exists out : AttestOutcome, inl (AttestRejection_RegistryUnavailable tt) = inr out /\ Datatypes.length (List.filter (fun w : Write => match w with | Write_Record _ => true | _ => false end) (attestOutcome_writes out)) = 1 /\ (forall w : Attestation, In (Write_Record w) (attestOutcome_writes out) ->  *)
(* operation_39: Rocq refuses by_form. — No applicable tactic.; call_form alone: 7 goals left, the first: exists out : AttestOutcome, inl (AttestRejection_RegistryUnavailable tt) = inr out /\ Datatypes.length (List.filter (fun w : Write => match w with | Write_Record _ => true | _ => false end) (attestOutcome_writes out)) = 1 /\ (forall w : Attestation, In (Write_Record w) (attestOutcome_writes out) ->  *)
Theorem operation_43_by_form : actor_identity_effect_statements.operation_43. Proof. by_form. Qed.
(* operation_4: Rocq refuses by_form. — No applicable tactic.; call_form alone: 7 goals left, the first: exists out : AttestOutcome, inl (AttestRejection_RegistryUnavailable tt) = inr out /\ (exists w : Attestation, In (Write_Record w) (attestOutcome_writes out)) /\ (forall w : Attestation, In (Write_Record w) (attestOutcome_writes out) -> attestOutcome_answer out = attestation_attestationId w) *)
Theorem operation_15_by_form : actor_identity_answer_statements.operation_15. Proof. by_form. Qed.
(* operation_16: Rocq refuses by_form. — No applicable tactic.; call_form alone: 5 goals left, the first: exists out : VerifyOutcome, inr {| verifyOutcome_answer := VerifyAnswer_FailedVerification (VerificationFailure_RegistryUnavailable tt); verifyOutcome_writes := [] |} = inr out /\ verifyOutcome_answer out = VerifyAnswer_FailedVerification (VerificationFailure_ActorUnknownInRegistry tt) *)
(* operation_17: Rocq refuses by_form. — No applicable tactic.; call_form alone: 5 goals left, the first: exists out : VerifyOutcome, inr {| verifyOutcome_answer := VerifyAnswer_FailedVerification (VerificationFailure_ActorUnknownInRegistry tt); verifyOutcome_writes := [] |} = inr out /\ verifyOutcome_answer out = VerifyAnswer_FailedVerification (VerificationFailure_RegistryUnavailable tt) *)
(* operation_18: Rocq refuses by_form. — No applicable tactic.; call_form alone: 5 goals left, the first: exists out : VerifyOutcome, inr {| verifyOutcome_answer := VerifyAnswer_FailedVerification (VerificationFailure_ActorUnknownInRegistry tt); verifyOutcome_writes := [] |} = inr out /\ verifyOutcome_answer out = VerifyAnswer_FailedVerification (VerificationFailure_ProofInvalid tt) *)
(* operation_19: Rocq refuses by_form. — No applicable tactic.; call_form alone: 5 goals left, the first: exists out : VerifyOutcome, inr {| verifyOutcome_answer := VerifyAnswer_FailedVerification (VerificationFailure_ActorUnknownInRegistry tt); verifyOutcome_writes := [] |} = inr out /\ verifyOutcome_answer out = VerifyAnswer_Verified tt *)
(* operation_32: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : VerifyOutcome, inr {| verifyOutcome_answer := VerifyAnswer_Verified tt; verifyOutcome_writes := [] |} = inr out /\ (verifyOutcome_answer out = VerifyAnswer_Verified tt -> read_proofCheck reads = ProofCheck_Held tt) *)
(* operation_41: Rocq refuses by_form. — No applicable tactic.; call_form alone: 4 goals left, the first: exists out : VerifyOutcome, inr {| verifyOutcome_answer := VerifyAnswer_FailedVerification (VerificationFailure_ActorUnknownInRegistry tt); verifyOutcome_writes := [] |} = inr out /\ verifyOutcome_answer out = VerifyAnswer_FailedVerification (VerificationFailure_MechanismUnavailable tt) *)
Theorem operation_27_by_form : actor_identity_answer_statements.operation_27. Proof. by_form. Qed.
Theorem operation_28_by_form : actor_identity_answer_statements.operation_28. Proof. by_form. Qed.
Theorem operation_44_by_form : actor_identity_answer_statements.operation_44. Proof. by_form. Qed.
Theorem operation_49_by_form : actor_identity_answer_statements.operation_49. Proof. by_form. Qed.
Theorem operation_50_by_form : actor_identity_answer_statements.operation_50. Proof. by_form. Qed.
Theorem operation_20_by_form : actor_identity_frame_statements.operation_20. Proof. by_form. Qed.
Theorem operation_29_by_form : actor_identity_frame_statements.operation_29. Proof. by_form. Qed.
Theorem operation_51_by_form : actor_identity_frame_statements.operation_51. Proof. by_form. Qed.
Theorem invariant_5_1_kept_by_attest_by_form : actor_identity_invariant_statements.invariant_5_1_kept_by_attest. Proof. by_form. Qed.
Theorem invariant_5_1_kept_by_mint_actor_id_by_form : actor_identity_invariant_statements.invariant_5_1_kept_by_mint_actor_id. Proof. by_form. Qed.
