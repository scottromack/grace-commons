(* List's rules of the form `[Action] MUST answer <its answer or fields>`: each statement generated from its rule's
   tree (list_answer_statements.v) and proved here by the shared proof for a call (call_form.v, Task's,
   unchanged). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.list grace.list_seam grace.list_service.
Require Import equality refusal_form list_refusals call_form list_answer_statements.
Import ListNotations.

Theorem operation_4_holds : list_answer_statements.operation_4 grace.list_service.makeList. Proof. call_form. Qed.
Theorem operation_6_holds : list_answer_statements.operation_6 grace.list_service.renameList. Proof. call_form. Qed.
Theorem operation_8_holds : list_answer_statements.operation_8 grace.list_service.deleteList. Proof. call_form. Qed.
Theorem operation_10_holds : list_answer_statements.operation_10 grace.list_service.readList. Proof. call_form. Qed.
Theorem operation_11_holds : list_answer_statements.operation_11 grace.list_service.readList. Proof. call_form. Qed.

Print Assumptions operation_4_holds.
Print Assumptions operation_6_holds.
Print Assumptions operation_8_holds.
Print Assumptions operation_10_holds.
Print Assumptions operation_11_holds.
