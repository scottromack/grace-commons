(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form key_witness shared_todo_value_statements.
Import ListNotations. Open Scope string_scope.

Theorem value_key_readList_2_w1_holds : value_key_readList_2_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_readList_2_w1_holds.

Theorem reach_readList_task_Ordering_Read_Order_holds : reach_readList_task_Ordering_Read_Order.
Proof. unfold reach_readList_task_Ordering_Read_Order. reach false ["valid"; "permitted"; "x"]. Qed.
Print Assumptions reach_readList_task_Ordering_Read_Order_holds.

Theorem value_key_readList_2_w2_holds : value_key_readList_2_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_readList_2_w2_holds.

Theorem reach_readList_Task_Read_holds : reach_readList_Task_Read.
Proof. unfold reach_readList_Task_Read. reach false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_readList_Task_Read_holds.

Theorem absent_key_readList_2_holds : absent_key_readList_2.
Proof. unfold absent_key_readList_2. say_absent false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_readList_2_holds.

