(* List's invariants kept by every action that writes: each statement generated from its invariant's rule
   (list_invariant_statements.v, by tools/grace/rocq_statements.py) and proved here, all three by the shared proof
   for the form (invariant_form.v). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.list grace.list_seam grace.list_service.
Require Import equality refusal_form list_refusals call_form invariant_form list_effect_statements list_invariant_statements.
Import ListNotations.

Theorem invariant_1_1_kept_by_make_list_holds : invariant_1_1_kept_by_make_list grace.list_service.makeList. Proof. kept_form. Qed.
Theorem invariant_1_1_kept_by_rename_list_holds : invariant_1_1_kept_by_rename_list grace.list_service.renameList. Proof. kept_form. Qed.
Theorem invariant_1_1_kept_by_delete_list_holds : invariant_1_1_kept_by_delete_list grace.list_service.deleteList. Proof. kept_form. Qed.
Theorem invariant_2_1_unchanging_rename_list_holds : invariant_2_1_unchanging_rename_list grace.list_service.renameList. Proof. unchanging_form. Qed.
Theorem invariant_2_1_unchanging_delete_list_holds : invariant_2_1_unchanging_delete_list grace.list_service.deleteList. Proof. unchanging_form. Qed.
(* Execution Contract Read 8, the fields: the author, the one field no rule of [Rename List] names. Invariant 2.1 says it of every record the call writes. *)
Theorem execution_contract_read_8_fields_rename_list_holds : list_effect_statements.execution_contract_read_8_fields_rename_list grace.list_service.renameList.
Proof. intros rt reads i n b a l out R F K E w I _. exact (invariant_2_1_unchanging_rename_list_holds rt reads i n b a l out R F K E w I). Qed.
Print Assumptions execution_contract_read_8_fields_rename_list_holds.
