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

(* Execution Contract Read 8 (an admitted call writes only what a rule of its action names), proved of the printed functions
   by the tests the printed function makes: each branch's writes are the one record, or the one take out of the id. *)
Ltac frame_unfold E := cbv beta in E;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not, hydra.core.lib.optionals.match_,
    hydra.core.lib.strings.length, hydra.core.lib.equality.equal in E; cbv beta zeta iota in E.
Ltac frame_split E := repeat (match type of E with
  | context [if ?b then _ else _] => destruct b
  | context [match ?o with Some _ => _ | None => _ end] => destruct o
  end); try discriminate E.
Theorem execution_contract_read_8_make_list_holds : execution_contract_read_8_make_list grace.list_service.makeList.
Proof. intros rt reads n a out E w I. unfold grace.list_service.makeList in E. frame_unfold E. frame_split E. injection E as <-. cbn in I. destruct I as [<-|[]]. eexists. reflexivity. Qed.
Theorem execution_contract_read_8_rename_list_holds : execution_contract_read_8_rename_list grace.list_service.renameList.
Proof. intros rt reads i n out E w I. unfold grace.list_service.renameList in E. frame_unfold E. frame_split E; injection E as <-; cbn in I; try contradiction; destruct I as [<-|[]]; eexists; reflexivity. Qed.
Theorem execution_contract_read_8_delete_list_holds : execution_contract_read_8_delete_list grace.list_service.deleteList.
Proof. intros rt reads i out E w I. unfold grace.list_service.deleteList in E. frame_unfold E.
  repeat (match type of E with
  | context [if ?b then _ else _] => destruct b
  | context [match ?o with Some _ => _ | None => _ end] => destruct o eqn:F
  end); try discriminate E; injection E as <-; cbn in I; try contradiction; destruct I as [<-|[]].
  apply find_some in F. destruct F as [_ F]. cbv beta in F. f_equal. exact (proj1 (equal_means _ _) F). Qed.
Print Assumptions execution_contract_read_8_make_list_holds. Print Assumptions execution_contract_read_8_rename_list_holds. Print Assumptions execution_contract_read_8_delete_list_holds.

