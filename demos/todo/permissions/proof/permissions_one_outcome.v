(* Generated from library/atoms/permissions.idd by tools/grace/rocq_statements.py: any two builds that
   pass every statement of the folder about an action give the same answer and the same set of writes on every call of it,
   each through the printed function (outcome_form.v, one line an action). The statements are the printed ones, each a
   function of the build, the frame rule (Execution Contract Read 8) among them. "The same writes" is the same set: no
   statement says the order, or that a write is not repeated. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.permissions grace.permissions_seam grace.permissions_service.
Require Import permissions_statements permissions_effect_statements permissions_answer_statements permissions_frame_statements permissions_invariant_statements.
Require Import hydra.lib.base hydra.core.lib.ordering equality refusal_form outcome_form.
Require Export permissions_value_sets.
Import ListNotations.

(* What equal and gt mean on the two types the rules compare, from equality.v's statements. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

(* What it is for a build to pass [Grant]: every statement the page makes about it alone. *)
Definition passes_grant (f : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.permissions_seam.GrantRejection) (grace.permissions_seam.GrantOutcome)) : Prop :=
  execution_contract_input_3_grant f /\
  operation_4 f /\
  operation_5 f /\
  string_6 f /\
  state_4 f /\
  operation_1 f /\
  operation_2 f /\
  execution_contract_input_4_grant f /\
  execution_contract_read_8_grant f /\
  operation_3 f /\
  operation_33 f /\
  identity_4 f /\
  operation_34 f /\
  invariant_5_1_kept_by_grant f /\
  invariant_11_1_kept_by_grant f.

(* [Grant]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 2 branches open (tools/grace/outcome_try.py, permissions_one_outcome_open.txt):
   - (inr {| grantOutcome_answer := grant_grantId g; grantOutcome_writes := [] |}
   - (inr {| grantOutcome_answer := grant_grantId {| grant_subjectRef := subjectRef; grant_actionScope := actionScope; grant_grantedAt := read_now reads; grant_revokedAt := None; grant_status := GrantState_Active tt; grant_grantId := read_allocatedGrantId reads |}; grantOutcome_writes := lists.cons_ (Write_Record {| grant_subjectRef := subjectRef; grant_actionScope := actionScope; grant_grantedAt := read_now reads; grant_revokedAt := None; grant_status := GrantState_Active tt; grant_grantId := read_allocatedGrantId reads |}) [] |}
   *)
Definition grant_one_outcome (f : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.permissions_seam.GrantRejection) (grace.permissions_seam.GrantOutcome)) : Prop := passes_grant f ->
  forall rt reads subjectRef actionScope, invariant_11_1 rt reads -> agree grace.permissions_seam.grantOutcome_answer grace.permissions_seam.grantOutcome_writes (f rt reads subjectRef actionScope) (grant rt reads subjectRef actionScope).

(* What it is for a build to pass [Revoke]: every statement the page makes about it alone. *)
Definition passes_revoke (f : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , (sum) (grace.permissions_seam.RevokeRejection) (grace.permissions_seam.RevokeOutcome)) : Prop :=
  operation_9 f /\
  operation_10 f /\
  string_8 f /\
  identity_8 f /\
  state_5 f /\
  operation_11 f /\
  execution_contract_input_4_revoke f /\
  execution_contract_read_8_revoke f /\
  execution_contract_read_8_fields_revoke f /\
  revoke_signature_1 f /\
  invariant_4_2_unchanging_revoke f /\
  invariant_5_1_kept_by_revoke f /\
  invariant_11_1_kept_by_revoke f /\
  invariant_1_1_unchanging_revoke f.

(* [Revoke]: a build that passes answers as the printed one does, on every call. *)
Theorem revoke_one_outcome (f : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , (sum) (grace.permissions_seam.RevokeRejection) (grace.permissions_seam.RevokeOutcome)) : passes_revoke f ->
  forall rt reads grantId, agree grace.permissions_seam.revokeOutcome_answer grace.permissions_seam.revokeOutcome_writes (f rt reads grantId) (revoke rt reads grantId).
Proof. intros (H0 & H1 & H2 & H3 & H4 & H5 & H6 & H7 & H8 & H9 & H10 & H11 & H12 & H13). hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10, H11, H12, H13. one_outcome revoke. Unshelve. Qed.
Print Assumptions revoke_one_outcome.

(* [Revoke]: two builds that pass give one outcome. *)
Theorem revoke_two_builds (f g : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , (sum) (grace.permissions_seam.RevokeRejection) (grace.permissions_seam.RevokeOutcome)) : passes_revoke f -> passes_revoke g ->
  forall rt reads grantId, agree grace.permissions_seam.revokeOutcome_answer grace.permissions_seam.revokeOutcome_writes (f rt reads grantId) (g rt reads grantId).
Proof. intros Pf Pg rt reads grantId. exact (agree_trans _ _ _ _ _ (revoke_one_outcome f Pf rt reads grantId) (revoke_one_outcome g Pg rt reads grantId)). Qed.

(* What it is for a build to pass [Permitted]: every statement the page makes about it alone. *)
Definition passes_permitted (f : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (unit) (grace.permissions_seam.PermittedOutcome)) : Prop :=
  operation_17 f /\
  operation_18 f /\
  string_7 f /\
  operation_20 f.

(* [Permitted]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 2 branches open (tools/grace/outcome_try.py, permissions_one_outcome_open.txt):
   - (inr {| permittedOutcome_answer := "permitted"; permittedOutcome_writes := [] |}
   - (inr {| permittedOutcome_answer := "denied"; permittedOutcome_writes := [] |}
   *)
Definition permitted_one_outcome (f : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (unit) (grace.permissions_seam.PermittedOutcome)) : Prop := passes_permitted f ->
  forall rt reads subjectRef actionScope, agree grace.permissions_seam.permittedOutcome_answer grace.permissions_seam.permittedOutcome_writes (f rt reads subjectRef actionScope) (permitted rt reads subjectRef actionScope).

(* What it is for a build to pass [Read]: every statement the page makes about it alone. *)
Definition passes_read (f : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : grace.permissions_seam.Filter) , (sum) (unit) (grace.permissions_seam.ReadOutcome)) : Prop :=
  operation_41 f /\
  operation_28 f.

(* [Read]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 1 branch open (tools/grace/outcome_try.py, permissions_one_outcome_open.txt):
   - (inr {| readOutcome_answer := lists.map (fun t : Grant => {| readGrant_subjectRef := grant_subjectRef t; readGrant_actionScope := grant_actionScope t; readGrant_grantedAt := grant_grantedAt t; readGrant_revokedAt := grant_revokedAt t; readGrant_status := grant_status t; readGrant_grantId := grant_grantId t |}) (lists.sortBy (fun o : Grant => runtime_instantKey rt (grant_grantedAt o)) (lists.sortBy (fun o : Grant => grant_subjectRef o) (lists.sortBy (fun o : Grant => grant_actionScope o) (lists.sortBy (fun o : Grant => grant_grantId o) (lists.filter (fun t : Grant => (hydra_eq (grant_status t)
   *)
Definition read_one_outcome (f : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : grace.permissions_seam.Filter) , (sum) (unit) (grace.permissions_seam.ReadOutcome)) : Prop := passes_read f ->
  forall rt reads filter, agree grace.permissions_seam.readOutcome_answer grace.permissions_seam.readOutcome_writes (f rt reads filter) (read rt reads filter).

(* What it is for a build to pass [Read Grant]: every statement the page makes about it alone. *)
Definition passes_read_grant (f : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , (sum) (unit) (grace.permissions_seam.ReadGrantOutcome)) : Prop :=
  operation_37 f /\
  operation_38 f.

(* [Read Grant]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 1 branch open (tools/grace/outcome_try.py, permissions_one_outcome_open.txt):
   - (inr {| readGrantOutcome_answer := ReadGrantAnswer_Grant found; readGrantOutcome_writes := [] |}
   *)
Definition read_grant_one_outcome (f : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , (sum) (unit) (grace.permissions_seam.ReadGrantOutcome)) : Prop := passes_read_grant f ->
  forall rt reads grantId, agree grace.permissions_seam.readGrantOutcome_answer grace.permissions_seam.readGrantOutcome_writes (f rt reads grantId) (readGrant rt reads grantId).
