(* Generated from library/atoms/list.idd by tools/grace/rocq_statements.py: any two builds that
   pass every statement of the folder about an action give the same answer and the same set of writes on every call of it,
   each through the printed function (outcome_form.v, one line an action). The statements are the printed ones, each a
   function of the build, the frame rule (Execution Contract Read 8) among them. "The same writes" is the same set: no
   statement says the order, or that a write is not repeated. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.list grace.list_seam grace.list_service.
Require Import list_statements list_effect_statements list_answer_statements list_frame_statements list_invariant_statements.
Require Import hydra.lib.base hydra.core.lib.ordering equality refusal_form outcome_form.
Import ListNotations.

(* What equal and gt mean on the two types the rules compare, from equality.v's statements. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

(* What it is for a build to pass [Make List]: every statement the page makes about it alone. *)
Definition passes_make_list (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome)) : Prop :=
  execution_contract_input_3_make_list f /\
  operation_2_make_list f /\
  operation_3 f /\
  list_1 f /\
  execution_contract_input_4_make_list f /\
  execution_contract_read_8_make_list f /\
  operation_4 f /\
  identity_3 f /\
  invariant_1_1_kept_by_make_list f.

(* [Make List]: a build that passes answers as the printed one does, on every call. *)
Theorem make_list_one_outcome (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome)) : passes_make_list f ->
  forall rt reads name author, agree grace.list_seam.makeListOutcome_answer grace.list_seam.makeListOutcome_writes (f rt reads name author) (makeList rt reads name author).
Proof. intros (H0 & H1 & H2 & H3 & H4 & H5 & H6 & H7 & H8). hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8. one_outcome makeList. Unshelve. Qed.
Print Assumptions make_list_one_outcome.

(* [Make List]: two builds that pass give one outcome. *)
Theorem make_list_two_builds (f g : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome)) : passes_make_list f -> passes_make_list g ->
  forall rt reads name author, agree grace.list_seam.makeListOutcome_answer grace.list_seam.makeListOutcome_writes (f rt reads name author) (g rt reads name author).
Proof. intros Pf Pg rt reads name author. exact (agree_trans _ _ _ _ _ (make_list_one_outcome f Pf rt reads name author) (make_list_one_outcome g Pg rt reads name author)). Qed.

(* What it is for a build to pass [Rename List]: every statement the page makes about it alone. *)
Definition passes_rename_list (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)) : Prop :=
  execution_contract_input_3_rename_list f /\
  operation_1_rename_list f /\
  operation_2_rename_list f /\
  operation_5 f /\
  list_4 f /\
  execution_contract_input_4_rename_list f /\
  execution_contract_read_8_rename_list f /\
  execution_contract_read_8_fields_rename_list f /\
  operation_6 f /\
  operation_7 f /\
  invariant_1_1_kept_by_rename_list f /\
  invariant_2_1_unchanging_rename_list f.

(* [Rename List]: a build that passes answers as the printed one does, on every call. *)
Theorem rename_list_one_outcome (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)) : passes_rename_list f ->
  forall rt reads listId name, agree grace.list_seam.renameListOutcome_answer grace.list_seam.renameListOutcome_writes (f rt reads listId name) (renameList rt reads listId name).
Proof. intros (H0 & H1 & H2 & H3 & H4 & H5 & H6 & H7 & H8 & H9 & H10 & H11). hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10, H11. one_outcome renameList. Unshelve. Qed.
Print Assumptions rename_list_one_outcome.

(* [Rename List]: two builds that pass give one outcome. *)
Theorem rename_list_two_builds (f g : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)) : passes_rename_list f -> passes_rename_list g ->
  forall rt reads listId name, agree grace.list_seam.renameListOutcome_answer grace.list_seam.renameListOutcome_writes (f rt reads listId name) (g rt reads listId name).
Proof. intros Pf Pg rt reads listId name. exact (agree_trans _ _ _ _ _ (rename_list_one_outcome f Pf rt reads listId name) (rename_list_one_outcome g Pg rt reads listId name)). Qed.

(* What it is for a build to pass [Delete List]: every statement the page makes about it alone. *)
Definition passes_delete_list (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome)) : Prop :=
  execution_contract_input_3_delete_list f /\
  operation_1_delete_list f /\
  list_6 f /\
  execution_contract_read_8_delete_list f /\
  operation_8 f /\
  operation_9 f /\
  invariant_1_1_kept_by_delete_list f /\
  invariant_2_1_unchanging_delete_list f.

(* [Delete List]: a build that passes answers as the printed one does, on every call. *)
Theorem delete_list_one_outcome (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome)) : passes_delete_list f ->
  forall rt reads listId, agree grace.list_seam.deleteListOutcome_answer grace.list_seam.deleteListOutcome_writes (f rt reads listId) (deleteList rt reads listId).
Proof. intros (H0 & H1 & H2 & H3 & H4 & H5 & H6 & H7). hnf in H0, H1, H2, H3, H4, H5, H6, H7. one_outcome deleteList. Unshelve. Qed.
Print Assumptions delete_list_one_outcome.

(* [Delete List]: two builds that pass give one outcome. *)
Theorem delete_list_two_builds (f g : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome)) : passes_delete_list f -> passes_delete_list g ->
  forall rt reads listId, agree grace.list_seam.deleteListOutcome_answer grace.list_seam.deleteListOutcome_writes (f rt reads listId) (g rt reads listId).
Proof. intros Pf Pg rt reads listId. exact (agree_trans _ _ _ _ _ (delete_list_one_outcome f Pf rt reads listId) (delete_list_one_outcome g Pg rt reads listId)). Qed.

(* What it is for a build to pass [Read List]: every statement the page makes about it alone. *)
Definition passes_read_list (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (unit) (grace.list_seam.ReadListOutcome)) : Prop :=
  operation_10 f /\
  operation_11 f /\
  operation_12 f.

(* [Read List]: a build that passes answers as the printed one does, on every call. *)
Theorem read_list_one_outcome (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (unit) (grace.list_seam.ReadListOutcome)) : passes_read_list f ->
  forall rt reads listId, agree grace.list_seam.readListOutcome_answer grace.list_seam.readListOutcome_writes (f rt reads listId) (readList rt reads listId).
Proof. intros (H0 & H1 & H2). hnf in H0, H1, H2. one_outcome readList. Unshelve. Qed.
Print Assumptions read_list_one_outcome.

(* [Read List]: two builds that pass give one outcome. *)
Theorem read_list_two_builds (f g : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (unit) (grace.list_seam.ReadListOutcome)) : passes_read_list f -> passes_read_list g ->
  forall rt reads listId, agree grace.list_seam.readListOutcome_answer grace.list_seam.readListOutcome_writes (f rt reads listId) (g rt reads listId).
Proof. intros Pf Pg rt reads listId. exact (agree_trans _ _ _ _ _ (read_list_one_outcome f Pf rt reads listId) (read_list_one_outcome g Pg rt reads listId)). Qed.
