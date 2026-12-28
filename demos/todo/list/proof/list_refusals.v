(* List's rules of the form `IF <condition> THEN [Action] MUST answer <refusal>`: each statement generated from its
   rule's tree (list_statements.v, by tools/grace/rocq_statements.py) and proved here against the function Hydra's
   coder printed, by the form's one proof (refusal_form.v, Task's, unchanged). It rests on equality.v and on
   Hydra's library. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.optionals.
Require Import grace.list grace.list_seam grace.list_service.
Require Import equality list_statements refusal_form.

(* What equal and gt mean on the two types List's rules compare, from equality.v's statements. *)
#[export] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[export] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

Theorem operation_1_rename_list_holds : list_statements.operation_1_rename_list grace.list_service.renameList. Proof. refusal_form. Qed.
Theorem operation_1_delete_list_holds : list_statements.operation_1_delete_list grace.list_service.deleteList. Proof. refusal_form. Qed.
Theorem operation_2_make_list_holds : list_statements.operation_2_make_list grace.list_service.makeList. Proof. refusal_form. Qed.
Theorem operation_2_rename_list_holds : list_statements.operation_2_rename_list grace.list_service.renameList. Proof. refusal_form. Qed.
Theorem operation_3_holds : list_statements.operation_3 grace.list_service.makeList. Proof. refusal_form. Qed.
Theorem operation_5_holds : list_statements.operation_5 grace.list_service.renameList. Proof. refusal_form. Qed.
Theorem execution_contract_input_3_make_list_holds : list_statements.execution_contract_input_3_make_list grace.list_service.makeList. Proof. refusal_form. Qed.
Theorem execution_contract_input_3_rename_list_holds : list_statements.execution_contract_input_3_rename_list grace.list_service.renameList. Proof. refusal_form. Qed.
Theorem execution_contract_input_3_delete_list_holds : list_statements.execution_contract_input_3_delete_list grace.list_service.deleteList. Proof. refusal_form. Qed.

Print Assumptions operation_1_rename_list_holds.
Print Assumptions operation_1_delete_list_holds.
Print Assumptions operation_2_make_list_holds.
Print Assumptions operation_2_rename_list_holds.
Print Assumptions operation_3_holds.
Print Assumptions operation_5_holds.
Print Assumptions execution_contract_input_3_make_list_holds.
Print Assumptions execution_contract_input_3_rename_list_holds.
Print Assumptions execution_contract_input_3_delete_list_holds.
