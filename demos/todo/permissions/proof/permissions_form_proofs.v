(* Generated from library/atoms/permissions.idd by tools/grace/rocq_statements.py --proofs: beside each
   statement of the five statement modules that no other file of the proof folder proves or shows false, the proof
   that is the same one line for every statement, by_form, which tries every form in the order Task's forms.v writes
   once and stops at the first that closes the goal (Task's proof folder). A statement Rocq refuses by_form is named
   in a comment, with Rocq's first line, as tools/grace/rocq_forms.py recorded it (permissions_form_refused.tsv). Never
   edited (unit `proof: the form's name printed for every open statement`). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.optionals hydra.core.lib.equality.
Require Import grace.permissions grace.permissions_seam grace.permissions_service.
Require Import equality host_laws refusal_form call_form invariant_form forms permissions_statements permissions_effect_statements permissions_answer_statements permissions_frame_statements permissions_invariant_statements.
Import ListNotations.

(* What equal and gt mean on strings and on whole numbers, from equality.v's statements, as the forms take them. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

Theorem operation_4_by_form : permissions_statements.operation_4. Proof. by_form. Qed.
Theorem operation_5_by_form : permissions_statements.operation_5. Proof. by_form. Qed.
Theorem operation_9_by_form : permissions_statements.operation_9. Proof. by_form. Qed.
(* operation_10: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 1 goal left, the first: inr {| revokeOutcome_answer := "ok"; revokeOutcome_writes := cons_ (Write_Record {| grant_subjectRef := grant_subjectRef grant; grant_actionScope := grant_actionScope grant; grant_grantedAt := grant_grantedAt grant; grant_revokedAt := Some (read_now reads); grant_status := GrantState_Revoked tt; gra *)
Theorem string_6_by_form : permissions_statements.string_6. Proof. by_form. Qed.
Theorem string_8_by_form : permissions_statements.string_8. Proof. by_form. Qed.
(* identity_8: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : RevokeOutcome, inl (RevokeRejection_NotActive tt) = inr out /\ (forall w : Grant, In (Write_Record w) (revokeOutcome_writes out) -> grant_grantId w = grantId) /\ (forall k : string, In (Write_TakeOut k) (revokeOutcome_writes out) -> k = grantId) *)
(* state_4: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : GrantOutcome, inr {| grantOutcome_answer := grant_grantId g; grantOutcome_writes := [] |} = inr out /\ (exists w : Grant, In (Write_Record w) (grantOutcome_writes out)) /\ (forall w : Grant, In (Write_Record w) (grantOutcome_writes out) -> grant_grantedAt w = read_now reads) *)
(* state_5: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : RevokeOutcome, inl (RevokeRejection_NotActive tt) = inr out /\ (exists w : Grant, In (Write_Record w) (revokeOutcome_writes out)) /\ (forall w : Grant, In (Write_Record w) (revokeOutcome_writes out) -> grant_revokedAt w = Some (read_now reads)) *)
(* operation_1: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : GrantOutcome, inr {| grantOutcome_answer := grant_grantId g; grantOutcome_writes := [] |} = inr out /\ Datatypes.length (List.filter (fun w : Write => match w with | Write_Record _ => true | _ => false end) (grantOutcome_writes out)) = 1 /\ (forall w : Grant, In (Write_Record w) (grantO *)
(* operation_2: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : GrantOutcome, inr {| grantOutcome_answer := grant_grantId g; grantOutcome_writes := [] |} = inr out /\ (exists w : Grant, In (Write_Record w) (grantOutcome_writes out)) /\ (forall w : Grant, In (Write_Record w) (grantOutcome_writes out) -> grant_status w = GrantState_Active tt) *)
(* operation_11: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : RevokeOutcome, inl (RevokeRejection_NotActive tt) = inr out /\ (exists w : Grant, In (Write_Record w) (revokeOutcome_writes out)) /\ (forall w : Grant, In (Write_Record w) (revokeOutcome_writes out) -> grant_status w = GrantState_Revoked tt) *)
(* operation_3: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : GrantOutcome, inr {| grantOutcome_answer := grant_grantId g; grantOutcome_writes := [] |} = inr out /\ (exists w : Grant, In (Write_Record w) (grantOutcome_writes out)) /\ (forall w : Grant, In (Write_Record w) (grantOutcome_writes out) -> grantOutcome_answer out = grant_grantId w) *)
(* operation_33: Rocq refuses by_form. — No applicable tactic.; call_form alone: 2 goals left, the first: exists out : GrantOutcome, inr {| grantOutcome_answer := grant_grantId g; grantOutcome_writes := [] |} = inr out /\ grantOutcome_answer out = grant_grantId that *)
(* operation_17: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : PermittedOutcome, inr {| permittedOutcome_answer := "permitted"; permittedOutcome_writes := [] |} = inr out /\ (permittedOutcome_answer out = "permitted"%string -> exists o : Grant, In o (read_grants reads) /\ grant_status o = GrantState_Active tt /\ grant_subjectRef o = subjectRef /\ g *)
(* operation_18: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : PermittedOutcome, inr {| permittedOutcome_answer := "permitted"; permittedOutcome_writes := [] |} = inr out /\ permittedOutcome_answer out = "denied"%string *)
(* operation_26: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : ReadOutcome, inr {| readOutcome_answer := sortBy (fun o : Grant => runtime_instantKey rt (grant_grantedAt o)) (sortBy (fun o : Grant => grant_grantId o) (List.filter (fun t : Grant => hydra_eq (grant_status t) (GrantState_Active tt) || hydra_eq (grant_status t) (GrantState_Revoked tt))  *)
Theorem operation_37_by_form : permissions_answer_statements.operation_37. Proof. by_form. Qed.
Theorem string_7_by_form : permissions_answer_statements.string_7. Proof. by_form. Qed.
(* operation_34: Rocq refuses by_form. — No applicable tactic.; frame_form alone: 1 goal left, the first: grantOutcome_writes {| grantOutcome_answer := grant_grantId {| grant_subjectRef := subjectRef; grant_actionScope := actionScope; grant_grantedAt := read_now reads; grant_revokedAt := None; grant_status := GrantState_Active tt; grant_grantId := read_allocatedGrantId reads |}; grantOutcome_writes := c *)
Theorem operation_20_by_form : permissions_frame_statements.operation_20. Proof. by_form. Qed.
Theorem operation_28_by_form : permissions_frame_statements.operation_28. Proof. by_form. Qed.
Theorem operation_38_by_form : permissions_frame_statements.operation_38. Proof. by_form. Qed.
Theorem invariant_5_1_kept_by_grant_by_form : permissions_invariant_statements.invariant_5_1_kept_by_grant. Proof. by_form. Qed.
Theorem invariant_5_1_kept_by_revoke_by_form : permissions_invariant_statements.invariant_5_1_kept_by_revoke. Proof. by_form. Qed.
(* invariant_11_1_kept_by_grant: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
Theorem invariant_11_1_kept_by_revoke_by_form : permissions_invariant_statements.invariant_11_1_kept_by_revoke. Proof. by_form. Qed.
