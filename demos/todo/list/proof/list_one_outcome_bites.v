(* Generated from library/atoms/list.idd by tools/grace/rocq_statements.py: the method bites. Of each
   action, each statement taken away in turn, `one_outcome` leaves a branch open (`Fail`), so no statement of the page
   is idle in list_one_outcome.v. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.list grace.list_seam grace.list_service.
Require Import list_statements list_effect_statements list_answer_statements list_frame_statements list_invariant_statements list_one_outcome.
Require Import hydra.lib.base hydra.core.lib.ordering equality refusal_form outcome_form.
Import ListNotations.

(* What equal and gt mean on the two types the rules compare, from equality.v's statements. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

(* [Make List] without execution_contract_input_3_make_list: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome)), operation_2_make_list f -> operation_3 f -> list_1 f -> execution_contract_input_4_make_list f -> execution_contract_read_8_make_list f -> operation_4 f -> identity_3 f -> invariant_1_1_kept_by_make_list f -> forall rt reads name author, agree grace.list_seam.makeListOutcome_answer grace.list_seam.makeListOutcome_writes (f rt reads name author) (makeList rt reads name author).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7; hnf in H0, H1, H2, H3, H4, H5, H6, H7.
Fail (one_outcome makeList; fail). Abort.

(* [Make List] without operation_2_make_list: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome)), execution_contract_input_3_make_list f -> operation_3 f -> list_1 f -> execution_contract_input_4_make_list f -> execution_contract_read_8_make_list f -> operation_4 f -> identity_3 f -> invariant_1_1_kept_by_make_list f -> forall rt reads name author, agree grace.list_seam.makeListOutcome_answer grace.list_seam.makeListOutcome_writes (f rt reads name author) (makeList rt reads name author).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7; hnf in H0, H1, H2, H3, H4, H5, H6, H7.
Fail (one_outcome makeList; fail). Abort.

(* [Make List] without operation_3: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome)), execution_contract_input_3_make_list f -> operation_2_make_list f -> list_1 f -> execution_contract_input_4_make_list f -> execution_contract_read_8_make_list f -> operation_4 f -> identity_3 f -> invariant_1_1_kept_by_make_list f -> forall rt reads name author, agree grace.list_seam.makeListOutcome_answer grace.list_seam.makeListOutcome_writes (f rt reads name author) (makeList rt reads name author).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7; hnf in H0, H1, H2, H3, H4, H5, H6, H7.
Fail (one_outcome makeList; fail). Abort.

(* [Make List] without list_1: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome)), execution_contract_input_3_make_list f -> operation_2_make_list f -> operation_3 f -> execution_contract_input_4_make_list f -> execution_contract_read_8_make_list f -> operation_4 f -> identity_3 f -> invariant_1_1_kept_by_make_list f -> forall rt reads name author, agree grace.list_seam.makeListOutcome_answer grace.list_seam.makeListOutcome_writes (f rt reads name author) (makeList rt reads name author).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7; hnf in H0, H1, H2, H3, H4, H5, H6, H7.
Fail (one_outcome makeList; fail). Abort.

(* [Make List] without execution_contract_input_4_make_list: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome)), execution_contract_input_3_make_list f -> operation_2_make_list f -> operation_3 f -> list_1 f -> execution_contract_read_8_make_list f -> operation_4 f -> identity_3 f -> invariant_1_1_kept_by_make_list f -> forall rt reads name author, agree grace.list_seam.makeListOutcome_answer grace.list_seam.makeListOutcome_writes (f rt reads name author) (makeList rt reads name author).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7; hnf in H0, H1, H2, H3, H4, H5, H6, H7.
Fail (one_outcome makeList; fail). Abort.

(* [Make List] without execution_contract_read_8_make_list: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome)), execution_contract_input_3_make_list f -> operation_2_make_list f -> operation_3 f -> list_1 f -> execution_contract_input_4_make_list f -> operation_4 f -> identity_3 f -> invariant_1_1_kept_by_make_list f -> forall rt reads name author, agree grace.list_seam.makeListOutcome_answer grace.list_seam.makeListOutcome_writes (f rt reads name author) (makeList rt reads name author).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7; hnf in H0, H1, H2, H3, H4, H5, H6, H7.
Fail (one_outcome makeList; fail). Abort.

(* [Make List] without operation_4: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome)), execution_contract_input_3_make_list f -> operation_2_make_list f -> operation_3 f -> list_1 f -> execution_contract_input_4_make_list f -> execution_contract_read_8_make_list f -> identity_3 f -> invariant_1_1_kept_by_make_list f -> forall rt reads name author, agree grace.list_seam.makeListOutcome_answer grace.list_seam.makeListOutcome_writes (f rt reads name author) (makeList rt reads name author).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7; hnf in H0, H1, H2, H3, H4, H5, H6, H7.
Fail (one_outcome makeList; fail). Abort.

(* [Make List] without identity_3: idle, the one outcome of one call needs none of it (it is of two calls, of the read kept, of a record the action never writes, of a field another statement keeps, or of an answer the ordered list says again). *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome)), execution_contract_input_3_make_list f -> operation_2_make_list f -> operation_3 f -> list_1 f -> execution_contract_input_4_make_list f -> execution_contract_read_8_make_list f -> operation_4 f -> invariant_1_1_kept_by_make_list f -> forall rt reads name author, agree grace.list_seam.makeListOutcome_answer grace.list_seam.makeListOutcome_writes (f rt reads name author) (makeList rt reads name author).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7; hnf in H0, H1, H2, H3, H4, H5, H6, H7. one_outcome makeList. Unshelve. Qed.

(* [Make List] without invariant_1_1_kept_by_make_list: idle, the one outcome of one call needs none of it (it is of two calls, of the read kept, of a record the action never writes, of a field another statement keeps, or of an answer the ordered list says again). *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome)), execution_contract_input_3_make_list f -> operation_2_make_list f -> operation_3 f -> list_1 f -> execution_contract_input_4_make_list f -> execution_contract_read_8_make_list f -> operation_4 f -> identity_3 f -> forall rt reads name author, agree grace.list_seam.makeListOutcome_answer grace.list_seam.makeListOutcome_writes (f rt reads name author) (makeList rt reads name author).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7; hnf in H0, H1, H2, H3, H4, H5, H6, H7. one_outcome makeList. Unshelve. Qed.

(* [Rename List] without execution_contract_input_3_rename_list: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)), operation_1_rename_list f -> operation_2_rename_list f -> operation_5 f -> list_4 f -> execution_contract_input_4_rename_list f -> execution_contract_read_8_rename_list f -> execution_contract_read_8_fields_rename_list f -> operation_6 f -> operation_7 f -> invariant_1_1_kept_by_rename_list f -> invariant_2_1_unchanging_rename_list f -> forall rt reads listId name, agree grace.list_seam.renameListOutcome_answer grace.list_seam.renameListOutcome_writes (f rt reads listId name) (renameList rt reads listId name).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome renameList; fail). Abort.

(* [Rename List] without operation_1_rename_list: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)), execution_contract_input_3_rename_list f -> operation_2_rename_list f -> operation_5 f -> list_4 f -> execution_contract_input_4_rename_list f -> execution_contract_read_8_rename_list f -> execution_contract_read_8_fields_rename_list f -> operation_6 f -> operation_7 f -> invariant_1_1_kept_by_rename_list f -> invariant_2_1_unchanging_rename_list f -> forall rt reads listId name, agree grace.list_seam.renameListOutcome_answer grace.list_seam.renameListOutcome_writes (f rt reads listId name) (renameList rt reads listId name).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome renameList; fail). Abort.

(* [Rename List] without operation_2_rename_list: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)), execution_contract_input_3_rename_list f -> operation_1_rename_list f -> operation_5 f -> list_4 f -> execution_contract_input_4_rename_list f -> execution_contract_read_8_rename_list f -> execution_contract_read_8_fields_rename_list f -> operation_6 f -> operation_7 f -> invariant_1_1_kept_by_rename_list f -> invariant_2_1_unchanging_rename_list f -> forall rt reads listId name, agree grace.list_seam.renameListOutcome_answer grace.list_seam.renameListOutcome_writes (f rt reads listId name) (renameList rt reads listId name).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome renameList; fail). Abort.

(* [Rename List] without operation_5: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)), execution_contract_input_3_rename_list f -> operation_1_rename_list f -> operation_2_rename_list f -> list_4 f -> execution_contract_input_4_rename_list f -> execution_contract_read_8_rename_list f -> execution_contract_read_8_fields_rename_list f -> operation_6 f -> operation_7 f -> invariant_1_1_kept_by_rename_list f -> invariant_2_1_unchanging_rename_list f -> forall rt reads listId name, agree grace.list_seam.renameListOutcome_answer grace.list_seam.renameListOutcome_writes (f rt reads listId name) (renameList rt reads listId name).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome renameList; fail). Abort.

(* [Rename List] without list_4: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)), execution_contract_input_3_rename_list f -> operation_1_rename_list f -> operation_2_rename_list f -> operation_5 f -> execution_contract_input_4_rename_list f -> execution_contract_read_8_rename_list f -> execution_contract_read_8_fields_rename_list f -> operation_6 f -> operation_7 f -> invariant_1_1_kept_by_rename_list f -> invariant_2_1_unchanging_rename_list f -> forall rt reads listId name, agree grace.list_seam.renameListOutcome_answer grace.list_seam.renameListOutcome_writes (f rt reads listId name) (renameList rt reads listId name).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome renameList; fail). Abort.

(* [Rename List] without execution_contract_input_4_rename_list: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)), execution_contract_input_3_rename_list f -> operation_1_rename_list f -> operation_2_rename_list f -> operation_5 f -> list_4 f -> execution_contract_read_8_rename_list f -> execution_contract_read_8_fields_rename_list f -> operation_6 f -> operation_7 f -> invariant_1_1_kept_by_rename_list f -> invariant_2_1_unchanging_rename_list f -> forall rt reads listId name, agree grace.list_seam.renameListOutcome_answer grace.list_seam.renameListOutcome_writes (f rt reads listId name) (renameList rt reads listId name).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome renameList; fail). Abort.

(* [Rename List] without execution_contract_read_8_rename_list: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)), execution_contract_input_3_rename_list f -> operation_1_rename_list f -> operation_2_rename_list f -> operation_5 f -> list_4 f -> execution_contract_input_4_rename_list f -> execution_contract_read_8_fields_rename_list f -> operation_6 f -> operation_7 f -> invariant_1_1_kept_by_rename_list f -> invariant_2_1_unchanging_rename_list f -> forall rt reads listId name, agree grace.list_seam.renameListOutcome_answer grace.list_seam.renameListOutcome_writes (f rt reads listId name) (renameList rt reads listId name).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome renameList; fail). Abort.

(* [Rename List] without execution_contract_read_8_fields_rename_list: idle, the one outcome of one call needs none of it (it is of two calls, of the read kept, of a record the action never writes, of a field another statement keeps, or of an answer the ordered list says again). *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)), execution_contract_input_3_rename_list f -> operation_1_rename_list f -> operation_2_rename_list f -> operation_5 f -> list_4 f -> execution_contract_input_4_rename_list f -> execution_contract_read_8_rename_list f -> operation_6 f -> operation_7 f -> invariant_1_1_kept_by_rename_list f -> invariant_2_1_unchanging_rename_list f -> forall rt reads listId name, agree grace.list_seam.renameListOutcome_answer grace.list_seam.renameListOutcome_writes (f rt reads listId name) (renameList rt reads listId name).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10. one_outcome renameList. Unshelve. Qed.

(* [Rename List] without operation_6: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)), execution_contract_input_3_rename_list f -> operation_1_rename_list f -> operation_2_rename_list f -> operation_5 f -> list_4 f -> execution_contract_input_4_rename_list f -> execution_contract_read_8_rename_list f -> execution_contract_read_8_fields_rename_list f -> operation_7 f -> invariant_1_1_kept_by_rename_list f -> invariant_2_1_unchanging_rename_list f -> forall rt reads listId name, agree grace.list_seam.renameListOutcome_answer grace.list_seam.renameListOutcome_writes (f rt reads listId name) (renameList rt reads listId name).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome renameList; fail). Abort.

(* [Rename List] without operation_7: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)), execution_contract_input_3_rename_list f -> operation_1_rename_list f -> operation_2_rename_list f -> operation_5 f -> list_4 f -> execution_contract_input_4_rename_list f -> execution_contract_read_8_rename_list f -> execution_contract_read_8_fields_rename_list f -> operation_6 f -> invariant_1_1_kept_by_rename_list f -> invariant_2_1_unchanging_rename_list f -> forall rt reads listId name, agree grace.list_seam.renameListOutcome_answer grace.list_seam.renameListOutcome_writes (f rt reads listId name) (renameList rt reads listId name).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10.
Fail (one_outcome renameList; fail). Abort.

(* [Rename List] without invariant_1_1_kept_by_rename_list: idle, the one outcome of one call needs none of it (it is of two calls, of the read kept, of a record the action never writes, of a field another statement keeps, or of an answer the ordered list says again). *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)), execution_contract_input_3_rename_list f -> operation_1_rename_list f -> operation_2_rename_list f -> operation_5 f -> list_4 f -> execution_contract_input_4_rename_list f -> execution_contract_read_8_rename_list f -> execution_contract_read_8_fields_rename_list f -> operation_6 f -> operation_7 f -> invariant_2_1_unchanging_rename_list f -> forall rt reads listId name, agree grace.list_seam.renameListOutcome_answer grace.list_seam.renameListOutcome_writes (f rt reads listId name) (renameList rt reads listId name).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10. one_outcome renameList. Unshelve. Qed.

(* [Rename List] without invariant_2_1_unchanging_rename_list: idle, the one outcome of one call needs none of it (it is of two calls, of the read kept, of a record the action never writes, of a field another statement keeps, or of an answer the ordered list says again). *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome)), execution_contract_input_3_rename_list f -> operation_1_rename_list f -> operation_2_rename_list f -> operation_5 f -> list_4 f -> execution_contract_input_4_rename_list f -> execution_contract_read_8_rename_list f -> execution_contract_read_8_fields_rename_list f -> operation_6 f -> operation_7 f -> invariant_1_1_kept_by_rename_list f -> forall rt reads listId name, agree grace.list_seam.renameListOutcome_answer grace.list_seam.renameListOutcome_writes (f rt reads listId name) (renameList rt reads listId name).
Proof. intros f H0 H1 H2 H3 H4 H5 H6 H7 H8 H9 H10; hnf in H0, H1, H2, H3, H4, H5, H6, H7, H8, H9, H10. one_outcome renameList. Unshelve. Qed.

(* [Delete List] without execution_contract_input_3_delete_list: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome)), operation_1_delete_list f -> list_6 f -> execution_contract_read_8_delete_list f -> operation_8 f -> operation_9 f -> invariant_1_1_kept_by_delete_list f -> invariant_2_1_unchanging_delete_list f -> forall rt reads listId, agree grace.list_seam.deleteListOutcome_answer grace.list_seam.deleteListOutcome_writes (f rt reads listId) (deleteList rt reads listId).
Proof. intros f H0 H1 H2 H3 H4 H5 H6; hnf in H0, H1, H2, H3, H4, H5, H6.
Fail (one_outcome deleteList; fail). Abort.

(* [Delete List] without operation_1_delete_list: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome)), execution_contract_input_3_delete_list f -> list_6 f -> execution_contract_read_8_delete_list f -> operation_8 f -> operation_9 f -> invariant_1_1_kept_by_delete_list f -> invariant_2_1_unchanging_delete_list f -> forall rt reads listId, agree grace.list_seam.deleteListOutcome_answer grace.list_seam.deleteListOutcome_writes (f rt reads listId) (deleteList rt reads listId).
Proof. intros f H0 H1 H2 H3 H4 H5 H6; hnf in H0, H1, H2, H3, H4, H5, H6.
Fail (one_outcome deleteList; fail). Abort.

(* [Delete List] without list_6: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome)), execution_contract_input_3_delete_list f -> operation_1_delete_list f -> execution_contract_read_8_delete_list f -> operation_8 f -> operation_9 f -> invariant_1_1_kept_by_delete_list f -> invariant_2_1_unchanging_delete_list f -> forall rt reads listId, agree grace.list_seam.deleteListOutcome_answer grace.list_seam.deleteListOutcome_writes (f rt reads listId) (deleteList rt reads listId).
Proof. intros f H0 H1 H2 H3 H4 H5 H6; hnf in H0, H1, H2, H3, H4, H5, H6.
Fail (one_outcome deleteList; fail). Abort.

(* [Delete List] without execution_contract_read_8_delete_list: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome)), execution_contract_input_3_delete_list f -> operation_1_delete_list f -> list_6 f -> operation_8 f -> operation_9 f -> invariant_1_1_kept_by_delete_list f -> invariant_2_1_unchanging_delete_list f -> forall rt reads listId, agree grace.list_seam.deleteListOutcome_answer grace.list_seam.deleteListOutcome_writes (f rt reads listId) (deleteList rt reads listId).
Proof. intros f H0 H1 H2 H3 H4 H5 H6; hnf in H0, H1, H2, H3, H4, H5, H6.
Fail (one_outcome deleteList; fail). Abort.

(* [Delete List] without operation_8: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome)), execution_contract_input_3_delete_list f -> operation_1_delete_list f -> list_6 f -> execution_contract_read_8_delete_list f -> operation_9 f -> invariant_1_1_kept_by_delete_list f -> invariant_2_1_unchanging_delete_list f -> forall rt reads listId, agree grace.list_seam.deleteListOutcome_answer grace.list_seam.deleteListOutcome_writes (f rt reads listId) (deleteList rt reads listId).
Proof. intros f H0 H1 H2 H3 H4 H5 H6; hnf in H0, H1, H2, H3, H4, H5, H6.
Fail (one_outcome deleteList; fail). Abort.

(* [Delete List] without operation_9: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome)), execution_contract_input_3_delete_list f -> operation_1_delete_list f -> list_6 f -> execution_contract_read_8_delete_list f -> operation_8 f -> invariant_1_1_kept_by_delete_list f -> invariant_2_1_unchanging_delete_list f -> forall rt reads listId, agree grace.list_seam.deleteListOutcome_answer grace.list_seam.deleteListOutcome_writes (f rt reads listId) (deleteList rt reads listId).
Proof. intros f H0 H1 H2 H3 H4 H5 H6; hnf in H0, H1, H2, H3, H4, H5, H6.
Fail (one_outcome deleteList; fail). Abort.

(* [Delete List] without invariant_1_1_kept_by_delete_list: idle, the one outcome of one call needs none of it (it is of two calls, of the read kept, of a record the action never writes, of a field another statement keeps, or of an answer the ordered list says again). *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome)), execution_contract_input_3_delete_list f -> operation_1_delete_list f -> list_6 f -> execution_contract_read_8_delete_list f -> operation_8 f -> operation_9 f -> invariant_2_1_unchanging_delete_list f -> forall rt reads listId, agree grace.list_seam.deleteListOutcome_answer grace.list_seam.deleteListOutcome_writes (f rt reads listId) (deleteList rt reads listId).
Proof. intros f H0 H1 H2 H3 H4 H5 H6; hnf in H0, H1, H2, H3, H4, H5, H6. one_outcome deleteList. Unshelve. Qed.

(* [Delete List] without invariant_2_1_unchanging_delete_list: idle, the one outcome of one call needs none of it (it is of two calls, of the read kept, of a record the action never writes, of a field another statement keeps, or of an answer the ordered list says again). *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome)), execution_contract_input_3_delete_list f -> operation_1_delete_list f -> list_6 f -> execution_contract_read_8_delete_list f -> operation_8 f -> operation_9 f -> invariant_1_1_kept_by_delete_list f -> forall rt reads listId, agree grace.list_seam.deleteListOutcome_answer grace.list_seam.deleteListOutcome_writes (f rt reads listId) (deleteList rt reads listId).
Proof. intros f H0 H1 H2 H3 H4 H5 H6; hnf in H0, H1, H2, H3, H4, H5, H6. one_outcome deleteList. Unshelve. Qed.

(* [Read List] without operation_10: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (unit) (grace.list_seam.ReadListOutcome)), operation_11 f -> operation_12 f -> forall rt reads listId, agree grace.list_seam.readListOutcome_answer grace.list_seam.readListOutcome_writes (f rt reads listId) (readList rt reads listId).
Proof. intros f H0 H1; hnf in H0, H1.
Fail (one_outcome readList; fail). Abort.

(* [Read List] without operation_11: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (unit) (grace.list_seam.ReadListOutcome)), operation_10 f -> operation_12 f -> forall rt reads listId, agree grace.list_seam.readListOutcome_answer grace.list_seam.readListOutcome_writes (f rt reads listId) (readList rt reads listId).
Proof. intros f H0 H1; hnf in H0, H1.
Fail (one_outcome readList; fail). Abort.

(* [Read List] without operation_12: a branch stays open. *)
Goal forall (f : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (unit) (grace.list_seam.ReadListOutcome)), operation_10 f -> operation_11 f -> forall rt reads listId, agree grace.list_seam.readListOutcome_answer grace.list_seam.readListOutcome_writes (f rt reads listId) (readList rt reads listId).
Proof. intros f H0 H1; hnf in H0, H1.
Fail (one_outcome readList; fail). Abort.
