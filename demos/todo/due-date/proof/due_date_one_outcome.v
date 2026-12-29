(* Generated from library/atoms/due-date.idd by tools/grace/rocq_statements.py: any two builds that
   pass every statement of the folder about an action give the same answer and the same set of writes on every call of it,
   each through the printed function (outcome_form.v, one line an action). The statements are the printed ones, each a
   function of the build, the frame rule (Execution Contract Read 8) among them. "The same writes" is the same set: no
   statement says the order, or that a write is not repeated. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.due_date grace.due_date_seam grace.due_date_service.
Require Import due_date_statements due_date_effect_statements due_date_answer_statements due_date_frame_statements due_date_invariant_statements.
Require Import hydra.lib.base hydra.core.lib.ordering equality refusal_form outcome_form.
Import ListNotations.

(* What equal and gt mean on the two types the rules compare, from equality.v's statements. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

(* What it is for a build to pass [Set]: every statement the page makes about it alone. *)
Definition passes_set (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)) : Prop :=
  operation_1 f /\
  operation_2 f /\
  operation_3 f /\
  operation_4 f /\
  operation_5 f /\
  operation_6 f /\
  execution_contract_input_4_set f /\
  execution_contract_read_8_set f /\
  operation_8 f /\
  operation_7 f /\
  invariant_1_1_kept_by_set f /\
  invariant_3_1_kept_by_set f.

(* [Set]: a build that passes answers as the printed one does, on every call. *)
Theorem set_one_outcome (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)) : passes_set f ->
  forall rt reads itemReference dueDay, agree grace.due_date_seam.setOutcome_answer grace.due_date_seam.setOutcome_writes (f rt reads itemReference dueDay) (set rt reads itemReference dueDay).
Proof. intros (H0 & H1 & H2 & H3 & H4 & H5 & H6 & H7 & H8 & H9 & H10 & H11). hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10, H11. one_outcome set. Unshelve. Qed.
Print Assumptions set_one_outcome.

(* [Set]: two builds that pass give one outcome. *)
Theorem set_two_builds (f g : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome)) : passes_set f -> passes_set g ->
  forall rt reads itemReference dueDay, agree grace.due_date_seam.setOutcome_answer grace.due_date_seam.setOutcome_writes (f rt reads itemReference dueDay) (g rt reads itemReference dueDay).
Proof. intros Pf Pg rt reads itemReference dueDay. exact (agree_trans _ _ _ _ _ (set_one_outcome f Pf rt reads itemReference dueDay) (set_one_outcome g Pg rt reads itemReference dueDay)). Qed.

(* What it is for a build to pass [Clear]: every statement the page makes about it alone. *)
Definition passes_clear (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome)) : Prop :=
  operation_9 f /\
  execution_contract_read_8_clear f /\
  operation_11 f /\
  operation_12 f /\
  operation_10 f /\
  invariant_1_1_kept_by_clear f /\
  invariant_3_1_kept_by_clear f.

(* [Clear]: a build that passes answers as the printed one does, on every call. *)
Theorem clear_one_outcome (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome)) : passes_clear f ->
  forall rt reads itemReference, agree grace.due_date_seam.clearOutcome_answer grace.due_date_seam.clearOutcome_writes (f rt reads itemReference) (clear rt reads itemReference).
Proof. intros (H0 & H1 & H2 & H3 & H4 & H5 & H6). hnf in H0, H1, H2, H3, H4, H5, H6. one_outcome clear. Unshelve. Qed.
Print Assumptions clear_one_outcome.

(* [Clear]: two builds that pass give one outcome. *)
Theorem clear_two_builds (f g : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome)) : passes_clear f -> passes_clear g ->
  forall rt reads itemReference, agree grace.due_date_seam.clearOutcome_answer grace.due_date_seam.clearOutcome_writes (f rt reads itemReference) (g rt reads itemReference).
Proof. intros Pf Pg rt reads itemReference. exact (agree_trans _ _ _ _ _ (clear_one_outcome f Pf rt reads itemReference) (clear_one_outcome g Pg rt reads itemReference)). Qed.

(* What it is for a build to pass [Read]: every statement the page makes about it alone. *)
Definition passes_read (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ReadOutcome)) : Prop :=
  operation_13 f /\
  operation_14 f /\
  operation_15 f /\
  operation_16 f.

(* [Read]: a build that passes answers as the printed one does, on every call. *)
Theorem read_one_outcome (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ReadOutcome)) : passes_read f ->
  forall rt reads itemReference, agree grace.due_date_seam.readOutcome_answer grace.due_date_seam.readOutcome_writes (f rt reads itemReference) (read rt reads itemReference).
Proof. intros (H0 & H1 & H2 & H3). hnf in H0, H1, H2, H3. one_outcome read. Unshelve. Qed.
Print Assumptions read_one_outcome.

(* [Read]: two builds that pass give one outcome. *)
Theorem read_two_builds (f g : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ReadOutcome)) : passes_read f -> passes_read g ->
  forall rt reads itemReference, agree grace.due_date_seam.readOutcome_answer grace.due_date_seam.readOutcome_writes (f rt reads itemReference) (g rt reads itemReference).
Proof. intros Pf Pg rt reads itemReference. exact (agree_trans _ _ _ _ _ (read_one_outcome f Pf rt reads itemReference) (read_one_outcome g Pg rt reads itemReference)). Qed.
