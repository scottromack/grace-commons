(* List's rules of the form `[Action] MUST <effect>`: each statement generated from its rule's tree
   (list_effect_statements.v) and proved here by the shared proof for a call (call_form.v, Task's, unchanged).
   The instances of what equal and gt mean come from list_refusals.v. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.list grace.list_seam grace.list_service.
Require Import equality refusal_form list_refusals call_form list_effect_statements.
Import ListNotations.

Theorem list_1_holds : list_effect_statements.list_1 grace.list_service.makeList. Proof. call_form. Qed.
Theorem list_4_holds : list_effect_statements.list_4 grace.list_service.renameList. Proof. call_form. Qed.
Theorem list_6_holds : list_effect_statements.list_6 grace.list_service.deleteList. Proof. call_form. Qed.
Theorem execution_contract_input_4_make_list_holds : list_effect_statements.execution_contract_input_4_make_list grace.list_service.makeList. Proof. call_form. Qed.
Theorem execution_contract_input_4_rename_list_holds : list_effect_statements.execution_contract_input_4_rename_list grace.list_service.renameList. Proof. call_form. Qed.

Print Assumptions list_1_holds.
Print Assumptions list_4_holds.
Print Assumptions list_6_holds.
Print Assumptions execution_contract_input_4_make_list_holds.
Print Assumptions execution_contract_input_4_rename_list_holds.
