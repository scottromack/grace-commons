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

(* [Set] without operation_1: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)), operation_2 f -> operation_3 f -> operation_4 f -> operation_5 f -> operation_6 f -> execution_contract_input_4_set f -> execution_contract_read_8_set f -> operation_8 f -> operation_7 f -> invariant_1_1_kept_by_set f -> invariant_3_1_kept_by_set f -> forall rt reads itemReference dueDay, agree grace.due_date_seam.setOutcome_answer grace.due_date_seam.setOutcome_writes (f rt reads itemReference dueDay) (set rt reads itemReference dueDay).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome set; fail). Abort.

(* [Set] without operation_2: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)), operation_1 f -> operation_3 f -> operation_4 f -> operation_5 f -> operation_6 f -> execution_contract_input_4_set f -> execution_contract_read_8_set f -> operation_8 f -> operation_7 f -> invariant_1_1_kept_by_set f -> invariant_3_1_kept_by_set f -> forall rt reads itemReference dueDay, agree grace.due_date_seam.setOutcome_answer grace.due_date_seam.setOutcome_writes (f rt reads itemReference dueDay) (set rt reads itemReference dueDay).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome set; fail). Abort.

(* [Set] without operation_3: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)), operation_1 f -> operation_2 f -> operation_4 f -> operation_5 f -> operation_6 f -> execution_contract_input_4_set f -> execution_contract_read_8_set f -> operation_8 f -> operation_7 f -> invariant_1_1_kept_by_set f -> invariant_3_1_kept_by_set f -> forall rt reads itemReference dueDay, agree grace.due_date_seam.setOutcome_answer grace.due_date_seam.setOutcome_writes (f rt reads itemReference dueDay) (set rt reads itemReference dueDay).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome set; fail). Abort.

(* [Set] without operation_4: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)), operation_1 f -> operation_2 f -> operation_3 f -> operation_5 f -> operation_6 f -> execution_contract_input_4_set f -> execution_contract_read_8_set f -> operation_8 f -> operation_7 f -> invariant_1_1_kept_by_set f -> invariant_3_1_kept_by_set f -> forall rt reads itemReference dueDay, agree grace.due_date_seam.setOutcome_answer grace.due_date_seam.setOutcome_writes (f rt reads itemReference dueDay) (set rt reads itemReference dueDay).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome set; fail). Abort.

(* [Set] without operation_5: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)), operation_1 f -> operation_2 f -> operation_3 f -> operation_4 f -> operation_6 f -> execution_contract_input_4_set f -> execution_contract_read_8_set f -> operation_8 f -> operation_7 f -> invariant_1_1_kept_by_set f -> invariant_3_1_kept_by_set f -> forall rt reads itemReference dueDay, agree grace.due_date_seam.setOutcome_answer grace.due_date_seam.setOutcome_writes (f rt reads itemReference dueDay) (set rt reads itemReference dueDay).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome set; fail). Abort.

(* [Set] without operation_6: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)), operation_1 f -> operation_2 f -> operation_3 f -> operation_4 f -> operation_5 f -> execution_contract_input_4_set f -> execution_contract_read_8_set f -> operation_8 f -> operation_7 f -> invariant_1_1_kept_by_set f -> invariant_3_1_kept_by_set f -> forall rt reads itemReference dueDay, agree grace.due_date_seam.setOutcome_answer grace.due_date_seam.setOutcome_writes (f rt reads itemReference dueDay) (set rt reads itemReference dueDay).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome set; fail). Abort.

(* [Set] without execution_contract_input_4_set: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)), operation_1 f -> operation_2 f -> operation_3 f -> operation_4 f -> operation_5 f -> operation_6 f -> execution_contract_read_8_set f -> operation_8 f -> operation_7 f -> invariant_1_1_kept_by_set f -> invariant_3_1_kept_by_set f -> forall rt reads itemReference dueDay, agree grace.due_date_seam.setOutcome_answer grace.due_date_seam.setOutcome_writes (f rt reads itemReference dueDay) (set rt reads itemReference dueDay).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome set; fail). Abort.

(* [Set] without execution_contract_read_8_set: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)), operation_1 f -> operation_2 f -> operation_3 f -> operation_4 f -> operation_5 f -> operation_6 f -> execution_contract_input_4_set f -> operation_8 f -> operation_7 f -> invariant_1_1_kept_by_set f -> invariant_3_1_kept_by_set f -> forall rt reads itemReference dueDay, agree grace.due_date_seam.setOutcome_answer grace.due_date_seam.setOutcome_writes (f rt reads itemReference dueDay) (set rt reads itemReference dueDay).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome set; fail). Abort.

(* [Set] without operation_8: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)), operation_1 f -> operation_2 f -> operation_3 f -> operation_4 f -> operation_5 f -> operation_6 f -> execution_contract_input_4_set f -> execution_contract_read_8_set f -> operation_7 f -> invariant_1_1_kept_by_set f -> invariant_3_1_kept_by_set f -> forall rt reads itemReference dueDay, agree grace.due_date_seam.setOutcome_answer grace.due_date_seam.setOutcome_writes (f rt reads itemReference dueDay) (set rt reads itemReference dueDay).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome set; fail). Abort.

(* [Set] without operation_7: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)), operation_1 f -> operation_2 f -> operation_3 f -> operation_4 f -> operation_5 f -> operation_6 f -> execution_contract_input_4_set f -> execution_contract_read_8_set f -> operation_8 f -> invariant_1_1_kept_by_set f -> invariant_3_1_kept_by_set f -> forall rt reads itemReference dueDay, agree grace.due_date_seam.setOutcome_answer grace.due_date_seam.setOutcome_writes (f rt reads itemReference dueDay) (set rt reads itemReference dueDay).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome set; fail). Abort.

(* [Set] without invariant_1_1_kept_by_set: idle, the one outcome of one call needs none of it (it is of two calls, of the read kept, of a record the action never writes, of a field another statement keeps, or of an answer the ordered list says again). *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)), operation_1 f -> operation_2 f -> operation_3 f -> operation_4 f -> operation_5 f -> operation_6 f -> execution_contract_input_4_set f -> execution_contract_read_8_set f -> operation_8 f -> operation_7 f -> invariant_3_1_kept_by_set f -> forall rt reads itemReference dueDay, agree grace.due_date_seam.setOutcome_answer grace.due_date_seam.setOutcome_writes (f rt reads itemReference dueDay) (set rt reads itemReference dueDay).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10. one_outcome set. Unshelve. Qed.

(* [Set] without invariant_3_1_kept_by_set: idle, the one outcome of one call needs none of it (it is of two calls, of the read kept, of a record the action never writes, of a field another statement keeps, or of an answer the ordered list says again). *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)), operation_1 f -> operation_2 f -> operation_3 f -> operation_4 f -> operation_5 f -> operation_6 f -> execution_contract_input_4_set f -> execution_contract_read_8_set f -> operation_8 f -> operation_7 f -> invariant_1_1_kept_by_set f -> forall rt reads itemReference dueDay, agree grace.due_date_seam.setOutcome_answer grace.due_date_seam.setOutcome_writes (f rt reads itemReference dueDay) (set rt reads itemReference dueDay).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10. one_outcome set. Unshelve. Qed.

(* [Clear] without operation_9: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome)), execution_contract_read_8_clear f -> operation_11 f -> operation_12 f -> operation_10 f -> invariant_1_1_kept_by_clear f -> invariant_3_1_kept_by_clear f -> forall rt reads itemReference, agree grace.due_date_seam.clearOutcome_answer grace.due_date_seam.clearOutcome_writes (f rt reads itemReference) (clear rt reads itemReference).
Proof. intros f H0 H1 H2 H3 H4 H5; hnf in H0, H1, H2, H3, H4, H5.
Fail (one_outcome clear; fail). Abort.

(* [Clear] without execution_contract_read_8_clear: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome)), operation_9 f -> operation_11 f -> operation_12 f -> operation_10 f -> invariant_1_1_kept_by_clear f -> invariant_3_1_kept_by_clear f -> forall rt reads itemReference, agree grace.due_date_seam.clearOutcome_answer grace.due_date_seam.clearOutcome_writes (f rt reads itemReference) (clear rt reads itemReference).
Proof. intros f H0 H1 H2 H3 H4 H5; hnf in H0, H1, H2, H3, H4, H5.
Fail (one_outcome clear; fail). Abort.

(* [Clear] without operation_11: idle, the folder's idle list names it (Operation 12 says [Clear] answers ok on every call, malformed item reference or not; the bites file proves the outcome without Operation 11): the proof closes every branch without it. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome)), operation_9 f -> execution_contract_read_8_clear f -> operation_12 f -> operation_10 f -> invariant_1_1_kept_by_clear f -> invariant_3_1_kept_by_clear f -> forall rt reads itemReference, agree grace.due_date_seam.clearOutcome_answer grace.due_date_seam.clearOutcome_writes (f rt reads itemReference) (clear rt reads itemReference).
Proof. intros f H0 H1 H2 H3 H4 H5; hnf in H0, H1, H2, H3, H4, H5. one_outcome clear. Unshelve. Qed.

(* [Clear] without operation_12: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome)), operation_9 f -> execution_contract_read_8_clear f -> operation_11 f -> operation_10 f -> invariant_1_1_kept_by_clear f -> invariant_3_1_kept_by_clear f -> forall rt reads itemReference, agree grace.due_date_seam.clearOutcome_answer grace.due_date_seam.clearOutcome_writes (f rt reads itemReference) (clear rt reads itemReference).
Proof. intros f H0 H1 H2 H3 H4 H5; hnf in H0, H1, H2, H3, H4, H5.
Fail (one_outcome clear; fail). Abort.

(* [Clear] without operation_10: a branch stays open. *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome)), operation_9 f -> execution_contract_read_8_clear f -> operation_11 f -> operation_12 f -> invariant_1_1_kept_by_clear f -> invariant_3_1_kept_by_clear f -> forall rt reads itemReference, agree grace.due_date_seam.clearOutcome_answer grace.due_date_seam.clearOutcome_writes (f rt reads itemReference) (clear rt reads itemReference).
Proof. intros f H0 H1 H2 H3 H4 H5; hnf in H0, H1, H2, H3, H4, H5.
Fail (one_outcome clear; fail). Abort.

(* [Clear] without invariant_1_1_kept_by_clear: idle, the one outcome of one call needs none of it (it is of two calls, of the read kept, of a record the action never writes, of a field another statement keeps, or of an answer the ordered list says again). *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome)), operation_9 f -> execution_contract_read_8_clear f -> operation_11 f -> operation_12 f -> operation_10 f -> invariant_3_1_kept_by_clear f -> forall rt reads itemReference, agree grace.due_date_seam.clearOutcome_answer grace.due_date_seam.clearOutcome_writes (f rt reads itemReference) (clear rt reads itemReference).
Proof. intros f H0 H1 H2 H3 H4 H5; hnf in H0, H1, H2, H3, H4, H5. one_outcome clear. Unshelve. Qed.

(* [Clear] without invariant_3_1_kept_by_clear: idle, the one outcome of one call needs none of it (it is of two calls, of the read kept, of a record the action never writes, of a field another statement keeps, or of an answer the ordered list says again). *)
Goal forall (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome)), operation_9 f -> execution_contract_read_8_clear f -> operation_11 f -> operation_12 f -> operation_10 f -> invariant_1_1_kept_by_clear f -> forall rt reads itemReference, agree grace.due_date_seam.clearOutcome_answer grace.due_date_seam.clearOutcome_writes (f rt reads itemReference) (clear rt reads itemReference).
Proof. intros f H0 H1 H2 H3 H4 H5; hnf in H0, H1, H2, H3, H4, H5. one_outcome clear. Unshelve. Qed.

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
