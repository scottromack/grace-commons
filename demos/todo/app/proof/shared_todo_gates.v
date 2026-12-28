(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form gate_form gate_witness shared_todo_gate_statements.
Import ListNotations. Open Scope string_scope.

Theorem gate_renameList_known_holds : gate_renameList_known.
Proof. unfold gate_renameList_known. ends_proof. Qed.
Print Assumptions gate_renameList_known_holds.

Theorem gate_renameList_1_ends_holds : gate_renameList_1_ends.
Proof. unfold gate_renameList_1_ends. ends_proof. Qed.
Print Assumptions gate_renameList_1_ends_holds.

Theorem gate_renameList_1_first_holds : gate_renameList_1_first.
Proof. unfold gate_renameList_1_first. first_proof. Qed.
Print Assumptions gate_renameList_1_first_holds.

Theorem gate_renameList_1_denies_holds : gate_renameList_1_denies.
Proof. unfold gate_renameList_1_denies. denies_proof. Qed.
Print Assumptions gate_renameList_1_denies_holds.

Theorem gate_renameList_1_made_holds : gate_renameList_1_made.
Proof. unfold gate_renameList_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_renameList_1_made_holds.

Theorem gate_renameList_1_goes_holds : gate_renameList_1_goes.
Proof. unfold gate_renameList_1_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_renameList_1_goes_holds.

Theorem gate_renameList_2_ends_holds : gate_renameList_2_ends.
Proof. unfold gate_renameList_2_ends. ends_proof. Qed.
Print Assumptions gate_renameList_2_ends_holds.

Theorem gate_renameList_2_first_holds : gate_renameList_2_first.
Proof. unfold gate_renameList_2_first. first_proof. Qed.
Print Assumptions gate_renameList_2_first_holds.

Theorem gate_renameList_2_denies_holds : gate_renameList_2_denies.
Proof. unfold gate_renameList_2_denies. denies_proof. Qed.
Print Assumptions gate_renameList_2_denies_holds.

Theorem gate_renameList_2_made_holds : gate_renameList_2_made.
Proof. unfold gate_renameList_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_renameList_2_made_holds.

Theorem gate_renameList_2_goes_holds : gate_renameList_2_goes.
Proof. unfold gate_renameList_2_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_renameList_2_goes_holds.

Theorem gate_renameList_2_asks_holds : gate_renameList_2_asks.
Proof. unfold gate_renameList_2_asks. asks_proof. Qed.
Print Assumptions gate_renameList_2_asks_holds.

Theorem gate_deleteList_known_holds : gate_deleteList_known.
Proof. unfold gate_deleteList_known. ends_proof. Qed.
Print Assumptions gate_deleteList_known_holds.

Theorem gate_deleteList_1_ends_holds : gate_deleteList_1_ends.
Proof. unfold gate_deleteList_1_ends. ends_proof. Qed.
Print Assumptions gate_deleteList_1_ends_holds.

Theorem gate_deleteList_1_first_holds : gate_deleteList_1_first.
Proof. unfold gate_deleteList_1_first. first_proof. Qed.
Print Assumptions gate_deleteList_1_first_holds.

Theorem gate_deleteList_1_denies_holds : gate_deleteList_1_denies.
Proof. unfold gate_deleteList_1_denies. denies_proof. Qed.
Print Assumptions gate_deleteList_1_denies_holds.

Theorem gate_deleteList_1_made_holds : gate_deleteList_1_made.
Proof. unfold gate_deleteList_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_deleteList_1_made_holds.

Theorem gate_deleteList_1_goes_holds : gate_deleteList_1_goes.
Proof. unfold gate_deleteList_1_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_deleteList_1_goes_holds.

Theorem gate_deleteList_2_ends_holds : gate_deleteList_2_ends.
Proof. unfold gate_deleteList_2_ends. ends_proof. Qed.
Print Assumptions gate_deleteList_2_ends_holds.

Theorem gate_deleteList_2_first_holds : gate_deleteList_2_first.
Proof. unfold gate_deleteList_2_first. first_proof. Qed.
Print Assumptions gate_deleteList_2_first_holds.

Theorem gate_deleteList_2_denies_holds : gate_deleteList_2_denies.
Proof. unfold gate_deleteList_2_denies. denies_proof. Qed.
Print Assumptions gate_deleteList_2_denies_holds.

Theorem gate_deleteList_2_made_holds : gate_deleteList_2_made.
Proof. unfold gate_deleteList_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_deleteList_2_made_holds.

Theorem gate_deleteList_2_goes_holds : gate_deleteList_2_goes.
Proof. unfold gate_deleteList_2_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_deleteList_2_goes_holds.

Theorem gate_deleteList_2_asks_holds : gate_deleteList_2_asks.
Proof. unfold gate_deleteList_2_asks. asks_proof. Qed.
Print Assumptions gate_deleteList_2_asks_holds.

Theorem gate_addTask_known_holds : gate_addTask_known.
Proof. unfold gate_addTask_known. ends_proof. Qed.
Print Assumptions gate_addTask_known_holds.

Theorem gate_addTask_1_ends_holds : gate_addTask_1_ends.
Proof. unfold gate_addTask_1_ends. ends_proof. Qed.
Print Assumptions gate_addTask_1_ends_holds.

Theorem gate_addTask_1_first_holds : gate_addTask_1_first.
Proof. unfold gate_addTask_1_first. first_proof. Qed.
Print Assumptions gate_addTask_1_first_holds.

Theorem gate_addTask_1_denies_holds : gate_addTask_1_denies.
Proof. unfold gate_addTask_1_denies. denies_proof. Qed.
Print Assumptions gate_addTask_1_denies_holds.

Theorem gate_addTask_1_made_holds : gate_addTask_1_made.
Proof. unfold gate_addTask_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_addTask_1_made_holds.

Theorem gate_addTask_1_goes_holds : gate_addTask_1_goes.
Proof. unfold gate_addTask_1_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_addTask_1_goes_holds.

Theorem gate_addTask_2_ends_holds : gate_addTask_2_ends.
Proof. unfold gate_addTask_2_ends. ends_proof. Qed.
Print Assumptions gate_addTask_2_ends_holds.

Theorem gate_addTask_2_first_holds : gate_addTask_2_first.
Proof. unfold gate_addTask_2_first. first_proof. Qed.
Print Assumptions gate_addTask_2_first_holds.

Theorem gate_addTask_2_denies_holds : gate_addTask_2_denies.
Proof. unfold gate_addTask_2_denies. denies_proof. Qed.
Print Assumptions gate_addTask_2_denies_holds.

Theorem gate_addTask_2_made_holds : gate_addTask_2_made.
Proof. unfold gate_addTask_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_addTask_2_made_holds.

Theorem gate_addTask_2_goes_holds : gate_addTask_2_goes.
Proof. unfold gate_addTask_2_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_addTask_2_goes_holds.

Theorem gate_addTask_2_asks_holds : gate_addTask_2_asks.
Proof. unfold gate_addTask_2_asks. asks_proof. Qed.
Print Assumptions gate_addTask_2_asks_holds.

Theorem gate_editTask_known_holds : gate_editTask_known.
Proof. unfold gate_editTask_known. ends_proof. Qed.
Print Assumptions gate_editTask_known_holds.

Theorem gate_editTask_1_ends_holds : gate_editTask_1_ends.
Proof. unfold gate_editTask_1_ends. ends_proof. Qed.
Print Assumptions gate_editTask_1_ends_holds.

Theorem gate_editTask_1_first_holds : gate_editTask_1_first.
Proof. unfold gate_editTask_1_first. first_proof. Qed.
Print Assumptions gate_editTask_1_first_holds.

Theorem gate_editTask_1_denies_holds : gate_editTask_1_denies.
Proof. unfold gate_editTask_1_denies. denies_proof. Qed.
Print Assumptions gate_editTask_1_denies_holds.

Theorem gate_editTask_1_made_holds : gate_editTask_1_made.
Proof. unfold gate_editTask_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_editTask_1_made_holds.

Theorem gate_editTask_1_goes_holds : gate_editTask_1_goes.
Proof. unfold gate_editTask_1_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_editTask_1_goes_holds.

Theorem gate_editTask_2_ends_holds : gate_editTask_2_ends.
Proof. unfold gate_editTask_2_ends. ends_proof. Qed.
Print Assumptions gate_editTask_2_ends_holds.

Theorem gate_editTask_2_first_holds : gate_editTask_2_first.
Proof. unfold gate_editTask_2_first. first_proof. Qed.
Print Assumptions gate_editTask_2_first_holds.

Theorem gate_editTask_2_denies_holds : gate_editTask_2_denies.
Proof. unfold gate_editTask_2_denies. denies_proof. Qed.
Print Assumptions gate_editTask_2_denies_holds.

Theorem gate_editTask_2_made_holds : gate_editTask_2_made.
Proof. unfold gate_editTask_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_editTask_2_made_holds.

Theorem gate_editTask_2_goes_holds : gate_editTask_2_goes.
Proof. unfold gate_editTask_2_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_editTask_2_goes_holds.

Theorem gate_editTask_2_asks_holds : gate_editTask_2_asks.
Proof. unfold gate_editTask_2_asks. asks_proof. Qed.
Print Assumptions gate_editTask_2_asks_holds.

Theorem gate_moveTask_known_holds : gate_moveTask_known.
Proof. unfold gate_moveTask_known. ends_proof. Qed.
Print Assumptions gate_moveTask_known_holds.

Theorem gate_moveTask_1_ends_holds : gate_moveTask_1_ends.
Proof. unfold gate_moveTask_1_ends. ends_proof. Qed.
Print Assumptions gate_moveTask_1_ends_holds.

Theorem gate_moveTask_1_first_holds : gate_moveTask_1_first.
Proof. unfold gate_moveTask_1_first. first_proof. Qed.
Print Assumptions gate_moveTask_1_first_holds.

Theorem gate_moveTask_1_denies_holds : gate_moveTask_1_denies.
Proof. unfold gate_moveTask_1_denies. denies_proof. Qed.
Print Assumptions gate_moveTask_1_denies_holds.

Theorem gate_moveTask_1_made_holds : gate_moveTask_1_made.
Proof. unfold gate_moveTask_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_moveTask_1_made_holds.

Theorem gate_moveTask_1_goes_holds : gate_moveTask_1_goes.
Proof. unfold gate_moveTask_1_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_moveTask_1_goes_holds.

Theorem gate_moveTask_2_ends_holds : gate_moveTask_2_ends.
Proof. unfold gate_moveTask_2_ends. ends_proof. Qed.
Print Assumptions gate_moveTask_2_ends_holds.

Theorem gate_moveTask_2_first_holds : gate_moveTask_2_first.
Proof. unfold gate_moveTask_2_first. first_proof. Qed.
Print Assumptions gate_moveTask_2_first_holds.

Theorem gate_moveTask_2_denies_holds : gate_moveTask_2_denies.
Proof. unfold gate_moveTask_2_denies. denies_proof. Qed.
Print Assumptions gate_moveTask_2_denies_holds.

Theorem gate_moveTask_2_made_holds : gate_moveTask_2_made.
Proof. unfold gate_moveTask_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_moveTask_2_made_holds.

Theorem gate_moveTask_2_goes_holds : gate_moveTask_2_goes.
Proof. unfold gate_moveTask_2_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_moveTask_2_goes_holds.

Theorem gate_moveTask_2_asks_holds : gate_moveTask_2_asks.
Proof. unfold gate_moveTask_2_asks. asks_proof. Qed.
Print Assumptions gate_moveTask_2_asks_holds.

Theorem gate_deleteTask_known_holds : gate_deleteTask_known.
Proof. unfold gate_deleteTask_known. ends_proof. Qed.
Print Assumptions gate_deleteTask_known_holds.

Theorem gate_deleteTask_1_ends_holds : gate_deleteTask_1_ends.
Proof. unfold gate_deleteTask_1_ends. ends_proof. Qed.
Print Assumptions gate_deleteTask_1_ends_holds.

Theorem gate_deleteTask_1_first_holds : gate_deleteTask_1_first.
Proof. unfold gate_deleteTask_1_first. first_proof. Qed.
Print Assumptions gate_deleteTask_1_first_holds.

Theorem gate_deleteTask_1_denies_holds : gate_deleteTask_1_denies.
Proof. unfold gate_deleteTask_1_denies. denies_proof. Qed.
Print Assumptions gate_deleteTask_1_denies_holds.

Theorem gate_deleteTask_1_made_holds : gate_deleteTask_1_made.
Proof. unfold gate_deleteTask_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_deleteTask_1_made_holds.

Theorem gate_deleteTask_1_goes_holds : gate_deleteTask_1_goes.
Proof. unfold gate_deleteTask_1_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_deleteTask_1_goes_holds.

Theorem gate_deleteTask_2_ends_holds : gate_deleteTask_2_ends.
Proof. unfold gate_deleteTask_2_ends. ends_proof. Qed.
Print Assumptions gate_deleteTask_2_ends_holds.

Theorem gate_deleteTask_2_first_holds : gate_deleteTask_2_first.
Proof. unfold gate_deleteTask_2_first. first_proof. Qed.
Print Assumptions gate_deleteTask_2_first_holds.

Theorem gate_deleteTask_2_denies_holds : gate_deleteTask_2_denies.
Proof. unfold gate_deleteTask_2_denies. denies_proof. Qed.
Print Assumptions gate_deleteTask_2_denies_holds.

Theorem gate_deleteTask_2_made_holds : gate_deleteTask_2_made.
Proof. unfold gate_deleteTask_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_deleteTask_2_made_holds.

Theorem gate_deleteTask_2_goes_holds : gate_deleteTask_2_goes.
Proof. unfold gate_deleteTask_2_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_deleteTask_2_goes_holds.

Theorem gate_deleteTask_2_asks_holds : gate_deleteTask_2_asks.
Proof. unfold gate_deleteTask_2_asks. asks_proof. Qed.
Print Assumptions gate_deleteTask_2_asks_holds.

Theorem gate_restoreTask_known_holds : gate_restoreTask_known.
Proof. unfold gate_restoreTask_known. ends_proof. Qed.
Print Assumptions gate_restoreTask_known_holds.

Theorem gate_restoreTask_1_ends_holds : gate_restoreTask_1_ends.
Proof. unfold gate_restoreTask_1_ends. ends_proof. Qed.
Print Assumptions gate_restoreTask_1_ends_holds.

Theorem gate_restoreTask_1_first_holds : gate_restoreTask_1_first.
Proof. unfold gate_restoreTask_1_first. first_proof. Qed.
Print Assumptions gate_restoreTask_1_first_holds.

Theorem gate_restoreTask_1_denies_holds : gate_restoreTask_1_denies.
Proof. unfold gate_restoreTask_1_denies. denies_proof. Qed.
Print Assumptions gate_restoreTask_1_denies_holds.

Theorem gate_restoreTask_1_made_holds : gate_restoreTask_1_made.
Proof. unfold gate_restoreTask_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_restoreTask_1_made_holds.

Theorem gate_restoreTask_1_goes_holds : gate_restoreTask_1_goes.
Proof. unfold gate_restoreTask_1_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_restoreTask_1_goes_holds.

Theorem gate_restoreTask_2_ends_holds : gate_restoreTask_2_ends.
Proof. unfold gate_restoreTask_2_ends. ends_proof. Qed.
Print Assumptions gate_restoreTask_2_ends_holds.

Theorem gate_restoreTask_2_first_holds : gate_restoreTask_2_first.
Proof. unfold gate_restoreTask_2_first. first_proof. Qed.
Print Assumptions gate_restoreTask_2_first_holds.

Theorem gate_restoreTask_2_denies_holds : gate_restoreTask_2_denies.
Proof. unfold gate_restoreTask_2_denies. denies_proof. Qed.
Print Assumptions gate_restoreTask_2_denies_holds.

Theorem gate_restoreTask_2_made_holds : gate_restoreTask_2_made.
Proof. unfold gate_restoreTask_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_restoreTask_2_made_holds.

Theorem gate_restoreTask_2_goes_holds : gate_restoreTask_2_goes.
Proof. unfold gate_restoreTask_2_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_restoreTask_2_goes_holds.

Theorem gate_restoreTask_2_asks_holds : gate_restoreTask_2_asks.
Proof. unfold gate_restoreTask_2_asks. asks_proof. Qed.
Print Assumptions gate_restoreTask_2_asks_holds.

Theorem gate_moveToList_known_holds : gate_moveToList_known.
Proof. unfold gate_moveToList_known. ends_proof. Qed.
Print Assumptions gate_moveToList_known_holds.

Theorem gate_moveToList_1_ends_holds : gate_moveToList_1_ends.
Proof. unfold gate_moveToList_1_ends. ends_proof. Qed.
Print Assumptions gate_moveToList_1_ends_holds.

Theorem gate_moveToList_1_first_holds : gate_moveToList_1_first.
Proof. unfold gate_moveToList_1_first. first_proof. Qed.
Print Assumptions gate_moveToList_1_first_holds.

Theorem gate_moveToList_1_denies_holds : gate_moveToList_1_denies.
Proof. unfold gate_moveToList_1_denies. denies_proof. Qed.
Print Assumptions gate_moveToList_1_denies_holds.

Theorem gate_moveToList_1_made_holds : gate_moveToList_1_made.
Proof. unfold gate_moveToList_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_moveToList_1_made_holds.

Theorem gate_moveToList_1_goes_holds : gate_moveToList_1_goes.
Proof. unfold gate_moveToList_1_goes. go_on true ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_moveToList_1_goes_holds.

Theorem gate_moveToList_2_ends_holds : gate_moveToList_2_ends.
Proof. unfold gate_moveToList_2_ends. ends_proof. Qed.
Print Assumptions gate_moveToList_2_ends_holds.

Theorem gate_moveToList_2_first_holds : gate_moveToList_2_first.
Proof. unfold gate_moveToList_2_first. first_proof. Qed.
Print Assumptions gate_moveToList_2_first_holds.

Theorem gate_moveToList_2_denies_holds : gate_moveToList_2_denies.
Proof. unfold gate_moveToList_2_denies. denies_proof. Qed.
Print Assumptions gate_moveToList_2_denies_holds.

Theorem gate_moveToList_2_made_holds : gate_moveToList_2_made.
Proof. unfold gate_moveToList_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_moveToList_2_made_holds.

Theorem gate_moveToList_2_goes_holds : gate_moveToList_2_goes.
Proof. unfold gate_moveToList_2_goes. go_on true ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_moveToList_2_goes_holds.

Theorem gate_moveToList_2_asks_holds : gate_moveToList_2_asks.
Proof. unfold gate_moveToList_2_asks. asks_proof. Qed.
Print Assumptions gate_moveToList_2_asks_holds.

Theorem gate_moveToList_3_ends_holds : gate_moveToList_3_ends.
Proof. unfold gate_moveToList_3_ends. ends_proof. Qed.
Print Assumptions gate_moveToList_3_ends_holds.

Theorem gate_moveToList_3_first_holds : gate_moveToList_3_first.
Proof. unfold gate_moveToList_3_first. first_proof. Qed.
Print Assumptions gate_moveToList_3_first_holds.

Theorem gate_moveToList_3_denies_holds : gate_moveToList_3_denies.
Proof. unfold gate_moveToList_3_denies. denies_proof. Qed.
Print Assumptions gate_moveToList_3_denies_holds.

Theorem gate_moveToList_3_made_holds : gate_moveToList_3_made.
Proof. unfold gate_moveToList_3_made. made_check false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_moveToList_3_made_holds.

Theorem gate_moveToList_3_goes_holds : gate_moveToList_3_goes.
Proof. unfold gate_moveToList_3_goes. go_on true ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_moveToList_3_goes_holds.

Theorem gate_moveToList_3_asks_holds : gate_moveToList_3_asks.
Proof. unfold gate_moveToList_3_asks. asks_proof. Qed.
Print Assumptions gate_moveToList_3_asks_holds.

Theorem gate_setDueDate_known_holds : gate_setDueDate_known.
Proof. unfold gate_setDueDate_known. ends_proof. Qed.
Print Assumptions gate_setDueDate_known_holds.

Theorem gate_setDueDate_1_ends_holds : gate_setDueDate_1_ends.
Proof. unfold gate_setDueDate_1_ends. ends_proof. Qed.
Print Assumptions gate_setDueDate_1_ends_holds.

Theorem gate_setDueDate_1_first_holds : gate_setDueDate_1_first.
Proof. unfold gate_setDueDate_1_first. first_proof. Qed.
Print Assumptions gate_setDueDate_1_first_holds.

Theorem gate_setDueDate_1_denies_holds : gate_setDueDate_1_denies.
Proof. unfold gate_setDueDate_1_denies. denies_proof. Qed.
Print Assumptions gate_setDueDate_1_denies_holds.

Theorem gate_setDueDate_1_made_holds : gate_setDueDate_1_made.
Proof. unfold gate_setDueDate_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_setDueDate_1_made_holds.

Theorem gate_setDueDate_1_goes_holds : gate_setDueDate_1_goes.
Proof. unfold gate_setDueDate_1_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_setDueDate_1_goes_holds.

Theorem gate_setDueDate_2_ends_holds : gate_setDueDate_2_ends.
Proof. unfold gate_setDueDate_2_ends. ends_proof. Qed.
Print Assumptions gate_setDueDate_2_ends_holds.

Theorem gate_setDueDate_2_first_holds : gate_setDueDate_2_first.
Proof. unfold gate_setDueDate_2_first. first_proof. Qed.
Print Assumptions gate_setDueDate_2_first_holds.

Theorem gate_setDueDate_2_denies_holds : gate_setDueDate_2_denies.
Proof. unfold gate_setDueDate_2_denies. denies_proof. Qed.
Print Assumptions gate_setDueDate_2_denies_holds.

Theorem gate_setDueDate_2_made_holds : gate_setDueDate_2_made.
Proof. unfold gate_setDueDate_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_setDueDate_2_made_holds.

Theorem gate_setDueDate_2_goes_holds : gate_setDueDate_2_goes.
Proof. unfold gate_setDueDate_2_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_setDueDate_2_goes_holds.

Theorem gate_setDueDate_2_asks_holds : gate_setDueDate_2_asks.
Proof. unfold gate_setDueDate_2_asks. asks_proof. Qed.
Print Assumptions gate_setDueDate_2_asks_holds.

Theorem gate_clearDueDate_known_holds : gate_clearDueDate_known.
Proof. unfold gate_clearDueDate_known. ends_proof. Qed.
Print Assumptions gate_clearDueDate_known_holds.

Theorem gate_clearDueDate_1_ends_holds : gate_clearDueDate_1_ends.
Proof. unfold gate_clearDueDate_1_ends. ends_proof. Qed.
Print Assumptions gate_clearDueDate_1_ends_holds.

Theorem gate_clearDueDate_1_first_holds : gate_clearDueDate_1_first.
Proof. unfold gate_clearDueDate_1_first. first_proof. Qed.
Print Assumptions gate_clearDueDate_1_first_holds.

Theorem gate_clearDueDate_1_denies_holds : gate_clearDueDate_1_denies.
Proof. unfold gate_clearDueDate_1_denies. denies_proof. Qed.
Print Assumptions gate_clearDueDate_1_denies_holds.

Theorem gate_clearDueDate_1_made_holds : gate_clearDueDate_1_made.
Proof. unfold gate_clearDueDate_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_clearDueDate_1_made_holds.

Theorem gate_clearDueDate_1_goes_holds : gate_clearDueDate_1_goes.
Proof. unfold gate_clearDueDate_1_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_clearDueDate_1_goes_holds.

Theorem gate_clearDueDate_2_ends_holds : gate_clearDueDate_2_ends.
Proof. unfold gate_clearDueDate_2_ends. ends_proof. Qed.
Print Assumptions gate_clearDueDate_2_ends_holds.

Theorem gate_clearDueDate_2_first_holds : gate_clearDueDate_2_first.
Proof. unfold gate_clearDueDate_2_first. first_proof. Qed.
Print Assumptions gate_clearDueDate_2_first_holds.

Theorem gate_clearDueDate_2_denies_holds : gate_clearDueDate_2_denies.
Proof. unfold gate_clearDueDate_2_denies. denies_proof. Qed.
Print Assumptions gate_clearDueDate_2_denies_holds.

Theorem gate_clearDueDate_2_made_holds : gate_clearDueDate_2_made.
Proof. unfold gate_clearDueDate_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_clearDueDate_2_made_holds.

Theorem gate_clearDueDate_2_goes_holds : gate_clearDueDate_2_goes.
Proof. unfold gate_clearDueDate_2_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_clearDueDate_2_goes_holds.

Theorem gate_clearDueDate_2_asks_holds : gate_clearDueDate_2_asks.
Proof. unfold gate_clearDueDate_2_asks. asks_proof. Qed.
Print Assumptions gate_clearDueDate_2_asks_holds.

Theorem gate_setReaction_known_holds : gate_setReaction_known.
Proof. unfold gate_setReaction_known. ends_proof. Qed.
Print Assumptions gate_setReaction_known_holds.

Theorem gate_setReaction_1_ends_holds : gate_setReaction_1_ends.
Proof. unfold gate_setReaction_1_ends. ends_proof. Qed.
Print Assumptions gate_setReaction_1_ends_holds.

Theorem gate_setReaction_1_first_holds : gate_setReaction_1_first.
Proof. unfold gate_setReaction_1_first. first_proof. Qed.
Print Assumptions gate_setReaction_1_first_holds.

Theorem gate_setReaction_1_denies_holds : gate_setReaction_1_denies.
Proof. unfold gate_setReaction_1_denies. denies_proof. Qed.
Print Assumptions gate_setReaction_1_denies_holds.

Theorem gate_setReaction_1_made_holds : gate_setReaction_1_made.
Proof. unfold gate_setReaction_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_setReaction_1_made_holds.

Theorem gate_setReaction_1_goes_holds : gate_setReaction_1_goes.
Proof. unfold gate_setReaction_1_goes. go_on false ["valid"; "permitted"]. Qed.
Print Assumptions gate_setReaction_1_goes_holds.

Theorem gate_setReaction_1_asks_holds : gate_setReaction_1_asks.
Proof. unfold gate_setReaction_1_asks. asks_proof. Qed.
Print Assumptions gate_setReaction_1_asks_holds.

Theorem gate_replaceReaction_known_holds : gate_replaceReaction_known.
Proof. unfold gate_replaceReaction_known. ends_proof. Qed.
Print Assumptions gate_replaceReaction_known_holds.

Theorem gate_replaceReaction_1_ends_holds : gate_replaceReaction_1_ends.
Proof. unfold gate_replaceReaction_1_ends. ends_proof. Qed.
Print Assumptions gate_replaceReaction_1_ends_holds.

Theorem gate_replaceReaction_1_first_holds : gate_replaceReaction_1_first.
Proof. unfold gate_replaceReaction_1_first. first_proof. Qed.
Print Assumptions gate_replaceReaction_1_first_holds.

Theorem gate_replaceReaction_1_denies_holds : gate_replaceReaction_1_denies.
Proof. unfold gate_replaceReaction_1_denies. denies_proof. Qed.
Print Assumptions gate_replaceReaction_1_denies_holds.

Theorem gate_replaceReaction_1_made_holds : gate_replaceReaction_1_made.
Proof. unfold gate_replaceReaction_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_replaceReaction_1_made_holds.

Theorem gate_replaceReaction_1_goes_holds : gate_replaceReaction_1_goes.
Proof. unfold gate_replaceReaction_1_goes. go_on false ["valid"; "permitted"]. Qed.
Print Assumptions gate_replaceReaction_1_goes_holds.

Theorem gate_replaceReaction_1_asks_holds : gate_replaceReaction_1_asks.
Proof. unfold gate_replaceReaction_1_asks. asks_proof. Qed.
Print Assumptions gate_replaceReaction_1_asks_holds.

Theorem gate_clearReaction_known_holds : gate_clearReaction_known.
Proof. unfold gate_clearReaction_known. ends_proof. Qed.
Print Assumptions gate_clearReaction_known_holds.

Theorem gate_clearReaction_1_ends_holds : gate_clearReaction_1_ends.
Proof. unfold gate_clearReaction_1_ends. ends_proof. Qed.
Print Assumptions gate_clearReaction_1_ends_holds.

Theorem gate_clearReaction_1_first_holds : gate_clearReaction_1_first.
Proof. unfold gate_clearReaction_1_first. first_proof. Qed.
Print Assumptions gate_clearReaction_1_first_holds.

Theorem gate_clearReaction_1_denies_holds : gate_clearReaction_1_denies.
Proof. unfold gate_clearReaction_1_denies. denies_proof. Qed.
Print Assumptions gate_clearReaction_1_denies_holds.

Theorem gate_clearReaction_1_made_holds : gate_clearReaction_1_made.
Proof. unfold gate_clearReaction_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_clearReaction_1_made_holds.

Theorem gate_clearReaction_1_goes_holds : gate_clearReaction_1_goes.
Proof. unfold gate_clearReaction_1_goes. go_on false ["valid"; "permitted"]. Qed.
Print Assumptions gate_clearReaction_1_goes_holds.

Theorem gate_clearReaction_1_asks_holds : gate_clearReaction_1_asks.
Proof. unfold gate_clearReaction_1_asks. asks_proof. Qed.
Print Assumptions gate_clearReaction_1_asks_holds.

Theorem gate_clearAnyReaction_known_holds : gate_clearAnyReaction_known.
Proof. unfold gate_clearAnyReaction_known. ends_proof. Qed.
Print Assumptions gate_clearAnyReaction_known_holds.

Theorem gate_clearAnyReaction_1_ends_holds : gate_clearAnyReaction_1_ends.
Proof. unfold gate_clearAnyReaction_1_ends. ends_proof. Qed.
Print Assumptions gate_clearAnyReaction_1_ends_holds.

Theorem gate_clearAnyReaction_1_first_holds : gate_clearAnyReaction_1_first.
Proof. unfold gate_clearAnyReaction_1_first. first_proof. Qed.
Print Assumptions gate_clearAnyReaction_1_first_holds.

Theorem gate_clearAnyReaction_1_denies_holds : gate_clearAnyReaction_1_denies.
Proof. unfold gate_clearAnyReaction_1_denies. denies_proof. Qed.
Print Assumptions gate_clearAnyReaction_1_denies_holds.

Theorem gate_clearAnyReaction_1_made_holds : gate_clearAnyReaction_1_made.
Proof. unfold gate_clearAnyReaction_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_clearAnyReaction_1_made_holds.

Theorem gate_clearAnyReaction_1_goes_holds : gate_clearAnyReaction_1_goes.
Proof. unfold gate_clearAnyReaction_1_goes. go_on false ["valid"; "permitted"]. Qed.
Print Assumptions gate_clearAnyReaction_1_goes_holds.

Theorem gate_clearAnyReaction_1_asks_holds : gate_clearAnyReaction_1_asks.
Proof. unfold gate_clearAnyReaction_1_asks. asks_proof. Qed.
Print Assumptions gate_clearAnyReaction_1_asks_holds.

Theorem gate_take_known_holds : gate_take_known.
Proof. unfold gate_take_known. ends_proof. Qed.
Print Assumptions gate_take_known_holds.

Theorem gate_take_1_ends_holds : gate_take_1_ends.
Proof. unfold gate_take_1_ends. ends_proof. Qed.
Print Assumptions gate_take_1_ends_holds.

Theorem gate_take_1_first_holds : gate_take_1_first.
Proof. unfold gate_take_1_first. first_proof. Qed.
Print Assumptions gate_take_1_first_holds.

Theorem gate_take_1_denies_holds : gate_take_1_denies.
Proof. unfold gate_take_1_denies. denies_proof. Qed.
Print Assumptions gate_take_1_denies_holds.

Theorem gate_take_1_made_holds : gate_take_1_made.
Proof. unfold gate_take_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_take_1_made_holds.

Theorem gate_take_1_goes_holds : gate_take_1_goes.
Proof. unfold gate_take_1_goes. go_on false ["valid"; "permitted"]. Qed.
Print Assumptions gate_take_1_goes_holds.

Theorem gate_take_1_asks_holds : gate_take_1_asks.
Proof. unfold gate_take_1_asks. asks_proof. Qed.
Print Assumptions gate_take_1_asks_holds.

Theorem gate_drop_known_holds : gate_drop_known.
Proof. unfold gate_drop_known. ends_proof. Qed.
Print Assumptions gate_drop_known_holds.

Theorem gate_drop_1_ends_holds : gate_drop_1_ends.
Proof. unfold gate_drop_1_ends. ends_proof. Qed.
Print Assumptions gate_drop_1_ends_holds.

Theorem gate_drop_1_first_holds : gate_drop_1_first.
Proof. unfold gate_drop_1_first. first_proof. Qed.
Print Assumptions gate_drop_1_first_holds.

Theorem gate_drop_1_denies_holds : gate_drop_1_denies.
Proof. unfold gate_drop_1_denies. denies_proof. Qed.
Print Assumptions gate_drop_1_denies_holds.

Theorem gate_drop_1_made_holds : gate_drop_1_made.
Proof. unfold gate_drop_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_drop_1_made_holds.

Theorem gate_drop_1_goes_holds : gate_drop_1_goes.
Proof. unfold gate_drop_1_goes. go_on false ["valid"; "permitted"]. Qed.
Print Assumptions gate_drop_1_goes_holds.

Theorem gate_drop_1_asks_holds : gate_drop_1_asks.
Proof. unfold gate_drop_1_asks. asks_proof. Qed.
Print Assumptions gate_drop_1_asks_holds.

Theorem gate_unassign_known_holds : gate_unassign_known.
Proof. unfold gate_unassign_known. ends_proof. Qed.
Print Assumptions gate_unassign_known_holds.

Theorem gate_unassign_1_ends_holds : gate_unassign_1_ends.
Proof. unfold gate_unassign_1_ends. ends_proof. Qed.
Print Assumptions gate_unassign_1_ends_holds.

Theorem gate_unassign_1_first_holds : gate_unassign_1_first.
Proof. unfold gate_unassign_1_first. first_proof. Qed.
Print Assumptions gate_unassign_1_first_holds.

Theorem gate_unassign_1_denies_holds : gate_unassign_1_denies.
Proof. unfold gate_unassign_1_denies. denies_proof. Qed.
Print Assumptions gate_unassign_1_denies_holds.

Theorem gate_unassign_1_made_holds : gate_unassign_1_made.
Proof. unfold gate_unassign_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_unassign_1_made_holds.

Theorem gate_unassign_1_goes_holds : gate_unassign_1_goes.
Proof. unfold gate_unassign_1_goes. go_on false ["valid"; "permitted"]. Qed.
Print Assumptions gate_unassign_1_goes_holds.

Theorem gate_unassign_1_asks_holds : gate_unassign_1_asks.
Proof. unfold gate_unassign_1_asks. asks_proof. Qed.
Print Assumptions gate_unassign_1_asks_holds.

Theorem gate_reassign_known_holds : gate_reassign_known.
Proof. unfold gate_reassign_known. ends_proof. Qed.
Print Assumptions gate_reassign_known_holds.

Theorem gate_reassign_1_ends_holds : gate_reassign_1_ends.
Proof. unfold gate_reassign_1_ends. ends_proof. Qed.
Print Assumptions gate_reassign_1_ends_holds.

Theorem gate_reassign_1_first_holds : gate_reassign_1_first.
Proof. unfold gate_reassign_1_first. first_proof. Qed.
Print Assumptions gate_reassign_1_first_holds.

Theorem gate_reassign_1_denies_holds : gate_reassign_1_denies.
Proof. unfold gate_reassign_1_denies. denies_proof. Qed.
Print Assumptions gate_reassign_1_denies_holds.

Theorem gate_reassign_1_made_holds : gate_reassign_1_made.
Proof. unfold gate_reassign_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_reassign_1_made_holds.

Theorem gate_reassign_1_goes_holds : gate_reassign_1_goes.
Proof. unfold gate_reassign_1_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_reassign_1_goes_holds.

Theorem gate_reassign_2_ends_holds : gate_reassign_2_ends.
Proof. unfold gate_reassign_2_ends. ends_proof. Qed.
Print Assumptions gate_reassign_2_ends_holds.

Theorem gate_reassign_2_first_holds : gate_reassign_2_first.
Proof. unfold gate_reassign_2_first. first_proof. Qed.
Print Assumptions gate_reassign_2_first_holds.

Theorem gate_reassign_2_denies_holds : gate_reassign_2_denies.
Proof. unfold gate_reassign_2_denies. denies_proof. Qed.
Print Assumptions gate_reassign_2_denies_holds.

Theorem gate_reassign_2_made_holds : gate_reassign_2_made.
Proof. unfold gate_reassign_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_reassign_2_made_holds.

Theorem gate_reassign_2_goes_holds : gate_reassign_2_goes.
Proof. unfold gate_reassign_2_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_reassign_2_goes_holds.

Theorem gate_reassign_2_asks_holds : gate_reassign_2_asks.
Proof. unfold gate_reassign_2_asks. asks_proof. Qed.
Print Assumptions gate_reassign_2_asks_holds.

Theorem gate_reassign_7_ends_holds : gate_reassign_7_ends.
Proof. unfold gate_reassign_7_ends. ends_proof. Qed.
Print Assumptions gate_reassign_7_ends_holds.

Theorem gate_reassign_7_denies_holds : gate_reassign_7_denies.
Proof. unfold gate_reassign_7_denies. denies_proof. Qed.
Print Assumptions gate_reassign_7_denies_holds.

Theorem gate_reassign_7_made_holds : gate_reassign_7_made.
Proof. unfold gate_reassign_7_made. made_check false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions gate_reassign_7_made_holds.

Theorem gate_reassign_7_goes_holds : gate_reassign_7_goes.
Proof. unfold gate_reassign_7_goes. go_on false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"; "permitted"]. Qed.
Print Assumptions gate_reassign_7_goes_holds.

Theorem gate_complete_known_holds : gate_complete_known.
Proof. unfold gate_complete_known. ends_proof. Qed.
Print Assumptions gate_complete_known_holds.

Theorem gate_complete_1_ends_holds : gate_complete_1_ends.
Proof. unfold gate_complete_1_ends. ends_proof. Qed.
Print Assumptions gate_complete_1_ends_holds.

Theorem gate_complete_1_first_holds : gate_complete_1_first.
Proof. unfold gate_complete_1_first. first_proof. Qed.
Print Assumptions gate_complete_1_first_holds.

Theorem gate_complete_1_denies_holds : gate_complete_1_denies.
Proof. unfold gate_complete_1_denies. denies_proof. Qed.
Print Assumptions gate_complete_1_denies_holds.

Theorem gate_complete_1_made_holds : gate_complete_1_made.
Proof. unfold gate_complete_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_complete_1_made_holds.

Theorem gate_complete_1_goes_holds : gate_complete_1_goes.
Proof. unfold gate_complete_1_goes. go_on false ["valid"; "permitted"]. Qed.
Print Assumptions gate_complete_1_goes_holds.

Theorem gate_complete_1_asks_holds : gate_complete_1_asks.
Proof. unfold gate_complete_1_asks. asks_proof. Qed.
Print Assumptions gate_complete_1_asks_holds.

Theorem gate_reopenTask_known_holds : gate_reopenTask_known.
Proof. unfold gate_reopenTask_known. ends_proof. Qed.
Print Assumptions gate_reopenTask_known_holds.

Theorem gate_reopenTask_1_ends_holds : gate_reopenTask_1_ends.
Proof. unfold gate_reopenTask_1_ends. ends_proof. Qed.
Print Assumptions gate_reopenTask_1_ends_holds.

Theorem gate_reopenTask_1_first_holds : gate_reopenTask_1_first.
Proof. unfold gate_reopenTask_1_first. first_proof. Qed.
Print Assumptions gate_reopenTask_1_first_holds.

Theorem gate_reopenTask_1_denies_holds : gate_reopenTask_1_denies.
Proof. unfold gate_reopenTask_1_denies. denies_proof. Qed.
Print Assumptions gate_reopenTask_1_denies_holds.

Theorem gate_reopenTask_1_made_holds : gate_reopenTask_1_made.
Proof. unfold gate_reopenTask_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_reopenTask_1_made_holds.

Theorem gate_reopenTask_1_goes_holds : gate_reopenTask_1_goes.
Proof. unfold gate_reopenTask_1_goes. go_on false ["valid"; "permitted"]. Qed.
Print Assumptions gate_reopenTask_1_goes_holds.

Theorem gate_reopenTask_1_asks_holds : gate_reopenTask_1_asks.
Proof. unfold gate_reopenTask_1_asks. asks_proof. Qed.
Print Assumptions gate_reopenTask_1_asks_holds.

Theorem gate_cancelInvitation_known_holds : gate_cancelInvitation_known.
Proof. unfold gate_cancelInvitation_known. ends_proof. Qed.
Print Assumptions gate_cancelInvitation_known_holds.

Theorem gate_cancelInvitation_1_ends_holds : gate_cancelInvitation_1_ends.
Proof. unfold gate_cancelInvitation_1_ends. ends_proof. Qed.
Print Assumptions gate_cancelInvitation_1_ends_holds.

Theorem gate_cancelInvitation_1_first_holds : gate_cancelInvitation_1_first.
Proof. unfold gate_cancelInvitation_1_first. first_proof. Qed.
Print Assumptions gate_cancelInvitation_1_first_holds.

Theorem gate_cancelInvitation_1_denies_holds : gate_cancelInvitation_1_denies.
Proof. unfold gate_cancelInvitation_1_denies. denies_proof. Qed.
Print Assumptions gate_cancelInvitation_1_denies_holds.

Theorem gate_cancelInvitation_1_made_holds : gate_cancelInvitation_1_made.
Proof. unfold gate_cancelInvitation_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_cancelInvitation_1_made_holds.

Theorem gate_cancelInvitation_1_goes_holds : gate_cancelInvitation_1_goes.
Proof. unfold gate_cancelInvitation_1_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_cancelInvitation_1_goes_holds.

Theorem gate_cancelInvitation_2_ends_holds : gate_cancelInvitation_2_ends.
Proof. unfold gate_cancelInvitation_2_ends. ends_proof. Qed.
Print Assumptions gate_cancelInvitation_2_ends_holds.

Theorem gate_cancelInvitation_2_first_holds : gate_cancelInvitation_2_first.
Proof. unfold gate_cancelInvitation_2_first. first_proof. Qed.
Print Assumptions gate_cancelInvitation_2_first_holds.

Theorem gate_cancelInvitation_2_denies_holds : gate_cancelInvitation_2_denies.
Proof. unfold gate_cancelInvitation_2_denies. denies_proof. Qed.
Print Assumptions gate_cancelInvitation_2_denies_holds.

Theorem gate_cancelInvitation_2_made_holds : gate_cancelInvitation_2_made.
Proof. unfold gate_cancelInvitation_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_cancelInvitation_2_made_holds.

Theorem gate_cancelInvitation_2_goes_holds : gate_cancelInvitation_2_goes.
Proof. unfold gate_cancelInvitation_2_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_cancelInvitation_2_goes_holds.

Theorem gate_cancelInvitation_2_asks_holds : gate_cancelInvitation_2_asks.
Proof. unfold gate_cancelInvitation_2_asks. asks_proof. Qed.
Print Assumptions gate_cancelInvitation_2_asks_holds.

Theorem gate_accept_known_holds : gate_accept_known.
Proof. unfold gate_accept_known. ends_proof. Qed.
Print Assumptions gate_accept_known_holds.

Theorem gate_accept_1_ends_holds : gate_accept_1_ends.
Proof. unfold gate_accept_1_ends. ends_proof. Qed.
Print Assumptions gate_accept_1_ends_holds.

Theorem gate_accept_1_first_holds : gate_accept_1_first.
Proof. unfold gate_accept_1_first. first_proof. Qed.
Print Assumptions gate_accept_1_first_holds.

Theorem gate_accept_1_denies_holds : gate_accept_1_denies.
Proof. unfold gate_accept_1_denies. denies_proof. Qed.
Print Assumptions gate_accept_1_denies_holds.

Theorem gate_accept_1_made_holds : gate_accept_1_made.
Proof. unfold gate_accept_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_accept_1_made_holds.

Theorem gate_accept_1_goes_holds : gate_accept_1_goes.
Proof. unfold gate_accept_1_goes. go_on false ["valid"; "x"]. Qed.
Print Assumptions gate_accept_1_goes_holds.

Theorem gate_decline_known_holds : gate_decline_known.
Proof. unfold gate_decline_known. ends_proof. Qed.
Print Assumptions gate_decline_known_holds.

Theorem gate_decline_1_ends_holds : gate_decline_1_ends.
Proof. unfold gate_decline_1_ends. ends_proof. Qed.
Print Assumptions gate_decline_1_ends_holds.

Theorem gate_decline_1_first_holds : gate_decline_1_first.
Proof. unfold gate_decline_1_first. first_proof. Qed.
Print Assumptions gate_decline_1_first_holds.

Theorem gate_decline_1_denies_holds : gate_decline_1_denies.
Proof. unfold gate_decline_1_denies. denies_proof. Qed.
Print Assumptions gate_decline_1_denies_holds.

Theorem gate_decline_1_made_holds : gate_decline_1_made.
Proof. unfold gate_decline_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_decline_1_made_holds.

Theorem gate_decline_1_goes_holds : gate_decline_1_goes.
Proof. unfold gate_decline_1_goes. go_on false ["valid"; "x"]. Qed.
Print Assumptions gate_decline_1_goes_holds.

Theorem gate_signOut_known_holds : gate_signOut_known.
Proof. unfold gate_signOut_known. ends_proof. Qed.
Print Assumptions gate_signOut_known_holds.

Theorem gate_signOut_1_ends_holds : gate_signOut_1_ends.
Proof. unfold gate_signOut_1_ends. ends_proof. Qed.
Print Assumptions gate_signOut_1_ends_holds.

Theorem gate_signOut_1_first_holds : gate_signOut_1_first.
Proof. unfold gate_signOut_1_first. first_proof. Qed.
Print Assumptions gate_signOut_1_first_holds.

Theorem gate_signOut_1_denies_holds : gate_signOut_1_denies.
Proof. unfold gate_signOut_1_denies. denies_proof. Qed.
Print Assumptions gate_signOut_1_denies_holds.

Theorem gate_signOut_1_made_holds : gate_signOut_1_made.
Proof. unfold gate_signOut_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_signOut_1_made_holds.

Theorem gate_signOut_1_goes_holds : gate_signOut_1_goes.
Proof. unfold gate_signOut_1_goes. go_on false ["valid"; "x"]. Qed.
Print Assumptions gate_signOut_1_goes_holds.

Theorem gate_setUserName_known_holds : gate_setUserName_known.
Proof. unfold gate_setUserName_known. ends_proof. Qed.
Print Assumptions gate_setUserName_known_holds.

Theorem gate_setUserName_1_ends_holds : gate_setUserName_1_ends.
Proof. unfold gate_setUserName_1_ends. ends_proof. Qed.
Print Assumptions gate_setUserName_1_ends_holds.

Theorem gate_setUserName_1_first_holds : gate_setUserName_1_first.
Proof. unfold gate_setUserName_1_first. first_proof. Qed.
Print Assumptions gate_setUserName_1_first_holds.

Theorem gate_setUserName_1_denies_holds : gate_setUserName_1_denies.
Proof. unfold gate_setUserName_1_denies. denies_proof. Qed.
Print Assumptions gate_setUserName_1_denies_holds.

Theorem gate_setUserName_1_made_holds : gate_setUserName_1_made.
Proof. unfold gate_setUserName_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_setUserName_1_made_holds.

Theorem gate_setUserName_1_goes_holds : gate_setUserName_1_goes.
Proof. unfold gate_setUserName_1_goes. go_on false ["valid"; "x"]. Qed.
Print Assumptions gate_setUserName_1_goes_holds.

Theorem gate_setMyPlace_known_holds : gate_setMyPlace_known.
Proof. unfold gate_setMyPlace_known. ends_proof. Qed.
Print Assumptions gate_setMyPlace_known_holds.

Theorem gate_setMyPlace_1_ends_holds : gate_setMyPlace_1_ends.
Proof. unfold gate_setMyPlace_1_ends. ends_proof. Qed.
Print Assumptions gate_setMyPlace_1_ends_holds.

Theorem gate_setMyPlace_1_first_holds : gate_setMyPlace_1_first.
Proof. unfold gate_setMyPlace_1_first. first_proof. Qed.
Print Assumptions gate_setMyPlace_1_first_holds.

Theorem gate_setMyPlace_1_denies_holds : gate_setMyPlace_1_denies.
Proof. unfold gate_setMyPlace_1_denies. denies_proof. Qed.
Print Assumptions gate_setMyPlace_1_denies_holds.

Theorem gate_setMyPlace_1_made_holds : gate_setMyPlace_1_made.
Proof. unfold gate_setMyPlace_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_setMyPlace_1_made_holds.

Theorem gate_setMyPlace_1_goes_holds : gate_setMyPlace_1_goes.
Proof. unfold gate_setMyPlace_1_goes. go_on false ["valid"; "x"]. Qed.
Print Assumptions gate_setMyPlace_1_goes_holds.

Theorem gate_changePassword_known_holds : gate_changePassword_known.
Proof. unfold gate_changePassword_known. ends_proof. Qed.
Print Assumptions gate_changePassword_known_holds.

Theorem gate_changePassword_1_ends_holds : gate_changePassword_1_ends.
Proof. unfold gate_changePassword_1_ends. ends_proof. Qed.
Print Assumptions gate_changePassword_1_ends_holds.

Theorem gate_changePassword_1_first_holds : gate_changePassword_1_first.
Proof. unfold gate_changePassword_1_first. first_proof. Qed.
Print Assumptions gate_changePassword_1_first_holds.

Theorem gate_changePassword_1_denies_holds : gate_changePassword_1_denies.
Proof. unfold gate_changePassword_1_denies. denies_proof. Qed.
Print Assumptions gate_changePassword_1_denies_holds.

Theorem gate_changePassword_1_made_holds : gate_changePassword_1_made.
Proof. unfold gate_changePassword_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_changePassword_1_made_holds.

Theorem gate_changePassword_1_goes_holds : gate_changePassword_1_goes.
Proof. unfold gate_changePassword_1_goes. go_on false ["valid"; "x"]. Qed.
Print Assumptions gate_changePassword_1_goes_holds.

Theorem gate_readMyEmail_known_holds : gate_readMyEmail_known.
Proof. unfold gate_readMyEmail_known. ends_proof. Qed.
Print Assumptions gate_readMyEmail_known_holds.

Theorem gate_readMyEmail_1_ends_holds : gate_readMyEmail_1_ends.
Proof. unfold gate_readMyEmail_1_ends. ends_proof. Qed.
Print Assumptions gate_readMyEmail_1_ends_holds.

Theorem gate_readMyEmail_1_first_holds : gate_readMyEmail_1_first.
Proof. unfold gate_readMyEmail_1_first. first_proof. Qed.
Print Assumptions gate_readMyEmail_1_first_holds.

Theorem gate_readMyEmail_1_denies_holds : gate_readMyEmail_1_denies.
Proof. unfold gate_readMyEmail_1_denies. denies_proof. Qed.
Print Assumptions gate_readMyEmail_1_denies_holds.

Theorem gate_readMyEmail_1_made_holds : gate_readMyEmail_1_made.
Proof. unfold gate_readMyEmail_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_readMyEmail_1_made_holds.

Theorem gate_readMyEmail_1_goes_holds : gate_readMyEmail_1_goes.
Proof. unfold gate_readMyEmail_1_goes. go_on false ["valid"; "x"]. Qed.
Print Assumptions gate_readMyEmail_1_goes_holds.

Theorem gate_whoAmI_known_holds : gate_whoAmI_known.
Proof. unfold gate_whoAmI_known. ends_proof. Qed.
Print Assumptions gate_whoAmI_known_holds.

Theorem gate_whoAmI_1_ends_holds : gate_whoAmI_1_ends.
Proof. unfold gate_whoAmI_1_ends. ends_proof. Qed.
Print Assumptions gate_whoAmI_1_ends_holds.

Theorem gate_whoAmI_1_first_holds : gate_whoAmI_1_first.
Proof. unfold gate_whoAmI_1_first. first_proof. Qed.
Print Assumptions gate_whoAmI_1_first_holds.

Theorem gate_whoAmI_1_denies_holds : gate_whoAmI_1_denies.
Proof. unfold gate_whoAmI_1_denies. denies_proof. Qed.
Print Assumptions gate_whoAmI_1_denies_holds.

Theorem gate_whoAmI_1_made_holds : gate_whoAmI_1_made.
Proof. unfold gate_whoAmI_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_whoAmI_1_made_holds.

Theorem gate_whoAmI_1_goes_holds : gate_whoAmI_1_goes.
Proof. unfold gate_whoAmI_1_goes. go_on false ["valid"; "x"]. Qed.
Print Assumptions gate_whoAmI_1_goes_holds.

Theorem gate_whoIActFor_known_holds : gate_whoIActFor_known.
Proof. unfold gate_whoIActFor_known. ends_proof. Qed.
Print Assumptions gate_whoIActFor_known_holds.

Theorem gate_whoIActFor_1_ends_holds : gate_whoIActFor_1_ends.
Proof. unfold gate_whoIActFor_1_ends. ends_proof. Qed.
Print Assumptions gate_whoIActFor_1_ends_holds.

Theorem gate_whoIActFor_1_first_holds : gate_whoIActFor_1_first.
Proof. unfold gate_whoIActFor_1_first. first_proof. Qed.
Print Assumptions gate_whoIActFor_1_first_holds.

Theorem gate_whoIActFor_1_denies_holds : gate_whoIActFor_1_denies.
Proof. unfold gate_whoIActFor_1_denies. denies_proof. Qed.
Print Assumptions gate_whoIActFor_1_denies_holds.

Theorem gate_whoIActFor_1_made_holds : gate_whoIActFor_1_made.
Proof. unfold gate_whoIActFor_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_whoIActFor_1_made_holds.

Theorem gate_whoIActFor_1_goes_holds : gate_whoIActFor_1_goes.
Proof. unfold gate_whoIActFor_1_goes. go_on false ["valid"; "permitted"]. Qed.
Print Assumptions gate_whoIActFor_1_goes_holds.

Theorem gate_whoIActFor_1_asks_holds : gate_whoIActFor_1_asks.
Proof. unfold gate_whoIActFor_1_asks. asks_proof. Qed.
Print Assumptions gate_whoIActFor_1_asks_holds.

Theorem gate_readList_known_holds : gate_readList_known.
Proof. unfold gate_readList_known. ends_proof. Qed.
Print Assumptions gate_readList_known_holds.

Theorem gate_readList_1_ends_holds : gate_readList_1_ends.
Proof. unfold gate_readList_1_ends. ends_proof. Qed.
Print Assumptions gate_readList_1_ends_holds.

Theorem gate_readList_1_first_holds : gate_readList_1_first.
Proof. unfold gate_readList_1_first. first_proof. Qed.
Print Assumptions gate_readList_1_first_holds.

Theorem gate_readList_1_denies_holds : gate_readList_1_denies.
Proof. unfold gate_readList_1_denies. denies_proof. Qed.
Print Assumptions gate_readList_1_denies_holds.

Theorem gate_readList_1_made_holds : gate_readList_1_made.
Proof. unfold gate_readList_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_readList_1_made_holds.

Theorem gate_readList_1_goes_holds : gate_readList_1_goes.
Proof. unfold gate_readList_1_goes. go_on false ["valid"; "permitted"]. Qed.
Print Assumptions gate_readList_1_goes_holds.

Theorem gate_readList_1_asks_holds : gate_readList_1_asks.
Proof. unfold gate_readList_1_asks. asks_proof. Qed.
Print Assumptions gate_readList_1_asks_holds.

Theorem gate_readInvitations_known_holds : gate_readInvitations_known.
Proof. unfold gate_readInvitations_known. ends_proof. Qed.
Print Assumptions gate_readInvitations_known_holds.

Theorem gate_readInvitations_1_ends_holds : gate_readInvitations_1_ends.
Proof. unfold gate_readInvitations_1_ends. ends_proof. Qed.
Print Assumptions gate_readInvitations_1_ends_holds.

Theorem gate_readInvitations_1_first_holds : gate_readInvitations_1_first.
Proof. unfold gate_readInvitations_1_first. first_proof. Qed.
Print Assumptions gate_readInvitations_1_first_holds.

Theorem gate_readInvitations_1_denies_holds : gate_readInvitations_1_denies.
Proof. unfold gate_readInvitations_1_denies. denies_proof. Qed.
Print Assumptions gate_readInvitations_1_denies_holds.

Theorem gate_readInvitations_1_made_holds : gate_readInvitations_1_made.
Proof. unfold gate_readInvitations_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_readInvitations_1_made_holds.

Theorem gate_readInvitations_1_goes_holds : gate_readInvitations_1_goes.
Proof. unfold gate_readInvitations_1_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_readInvitations_1_goes_holds.

Theorem gate_readInvitations_2_ends_holds : gate_readInvitations_2_ends.
Proof. unfold gate_readInvitations_2_ends. ends_proof. Qed.
Print Assumptions gate_readInvitations_2_ends_holds.

Theorem gate_readInvitations_2_first_holds : gate_readInvitations_2_first.
Proof. unfold gate_readInvitations_2_first. first_proof. Qed.
Print Assumptions gate_readInvitations_2_first_holds.

Theorem gate_readInvitations_2_denies_holds : gate_readInvitations_2_denies.
Proof. unfold gate_readInvitations_2_denies. denies_proof. Qed.
Print Assumptions gate_readInvitations_2_denies_holds.

Theorem gate_readInvitations_2_made_holds : gate_readInvitations_2_made.
Proof. unfold gate_readInvitations_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_readInvitations_2_made_holds.

Theorem gate_readInvitations_2_goes_holds : gate_readInvitations_2_goes.
Proof. unfold gate_readInvitations_2_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_readInvitations_2_goes_holds.

Theorem gate_readInvitations_2_asks_holds : gate_readInvitations_2_asks.
Proof. unfold gate_readInvitations_2_asks. asks_proof. Qed.
Print Assumptions gate_readInvitations_2_asks_holds.

Theorem gate_makeAgent_known_holds : gate_makeAgent_known.
Proof. unfold gate_makeAgent_known. ends_proof. Qed.
Print Assumptions gate_makeAgent_known_holds.

Theorem gate_makeAgent_1_ends_holds : gate_makeAgent_1_ends.
Proof. unfold gate_makeAgent_1_ends. ends_proof. Qed.
Print Assumptions gate_makeAgent_1_ends_holds.

Theorem gate_makeAgent_1_first_holds : gate_makeAgent_1_first.
Proof. unfold gate_makeAgent_1_first. first_proof. Qed.
Print Assumptions gate_makeAgent_1_first_holds.

Theorem gate_makeAgent_1_denies_holds : gate_makeAgent_1_denies.
Proof. unfold gate_makeAgent_1_denies. denies_proof. Qed.
Print Assumptions gate_makeAgent_1_denies_holds.

Theorem gate_makeAgent_1_made_holds : gate_makeAgent_1_made.
Proof. unfold gate_makeAgent_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_makeAgent_1_made_holds.

Theorem gate_makeAgent_1_goes_holds : gate_makeAgent_1_goes.
Proof. unfold gate_makeAgent_1_goes. go_on false ["valid"; "x"]. Qed.
Print Assumptions gate_makeAgent_1_goes_holds.

Theorem gate_revokeAgentKey_known_holds : gate_revokeAgentKey_known.
Proof. unfold gate_revokeAgentKey_known. ends_proof. Qed.
Print Assumptions gate_revokeAgentKey_known_holds.

Theorem gate_revokeAgentKey_1_ends_holds : gate_revokeAgentKey_1_ends.
Proof. unfold gate_revokeAgentKey_1_ends. ends_proof. Qed.
Print Assumptions gate_revokeAgentKey_1_ends_holds.

Theorem gate_revokeAgentKey_1_first_holds : gate_revokeAgentKey_1_first.
Proof. unfold gate_revokeAgentKey_1_first. first_proof. Qed.
Print Assumptions gate_revokeAgentKey_1_first_holds.

Theorem gate_revokeAgentKey_1_denies_holds : gate_revokeAgentKey_1_denies.
Proof. unfold gate_revokeAgentKey_1_denies. denies_proof. Qed.
Print Assumptions gate_revokeAgentKey_1_denies_holds.

Theorem gate_revokeAgentKey_1_made_holds : gate_revokeAgentKey_1_made.
Proof. unfold gate_revokeAgentKey_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_revokeAgentKey_1_made_holds.

Theorem gate_revokeAgentKey_1_goes_holds : gate_revokeAgentKey_1_goes.
Proof. unfold gate_revokeAgentKey_1_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_revokeAgentKey_1_goes_holds.

Theorem gate_revokeAgentKey_2_ends_holds : gate_revokeAgentKey_2_ends.
Proof. unfold gate_revokeAgentKey_2_ends. ends_proof. Qed.
Print Assumptions gate_revokeAgentKey_2_ends_holds.

Theorem gate_revokeAgentKey_2_first_holds : gate_revokeAgentKey_2_first.
Proof. unfold gate_revokeAgentKey_2_first. first_proof. Qed.
Print Assumptions gate_revokeAgentKey_2_first_holds.

Theorem gate_revokeAgentKey_2_denies_holds : gate_revokeAgentKey_2_denies.
Proof. unfold gate_revokeAgentKey_2_denies. denies_proof. Qed.
Print Assumptions gate_revokeAgentKey_2_denies_holds.

Theorem gate_revokeAgentKey_2_made_holds : gate_revokeAgentKey_2_made.
Proof. unfold gate_revokeAgentKey_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_revokeAgentKey_2_made_holds.

Theorem gate_revokeAgentKey_2_goes_holds : gate_revokeAgentKey_2_goes.
Proof. unfold gate_revokeAgentKey_2_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_revokeAgentKey_2_goes_holds.

Theorem gate_revokeAgentKey_2_asks_holds : gate_revokeAgentKey_2_asks.
Proof. unfold gate_revokeAgentKey_2_asks. asks_proof. Qed.
Print Assumptions gate_revokeAgentKey_2_asks_holds.

Theorem gate_addAgent_known_holds : gate_addAgent_known.
Proof. unfold gate_addAgent_known. ends_proof. Qed.
Print Assumptions gate_addAgent_known_holds.

Theorem gate_addAgent_1_ends_holds : gate_addAgent_1_ends.
Proof. unfold gate_addAgent_1_ends. ends_proof. Qed.
Print Assumptions gate_addAgent_1_ends_holds.

Theorem gate_addAgent_1_first_holds : gate_addAgent_1_first.
Proof. unfold gate_addAgent_1_first. first_proof. Qed.
Print Assumptions gate_addAgent_1_first_holds.

Theorem gate_addAgent_1_denies_holds : gate_addAgent_1_denies.
Proof. unfold gate_addAgent_1_denies. denies_proof. Qed.
Print Assumptions gate_addAgent_1_denies_holds.

Theorem gate_addAgent_1_made_holds : gate_addAgent_1_made.
Proof. unfold gate_addAgent_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_addAgent_1_made_holds.

Theorem gate_addAgent_1_goes_holds : gate_addAgent_1_goes.
Proof. unfold gate_addAgent_1_goes. go_on false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_addAgent_1_goes_holds.

Theorem gate_addAgent_2_ends_holds : gate_addAgent_2_ends.
Proof. unfold gate_addAgent_2_ends. ends_proof. Qed.
Print Assumptions gate_addAgent_2_ends_holds.

Theorem gate_addAgent_2_first_holds : gate_addAgent_2_first.
Proof. unfold gate_addAgent_2_first. first_proof. Qed.
Print Assumptions gate_addAgent_2_first_holds.

Theorem gate_addAgent_2_denies_holds : gate_addAgent_2_denies.
Proof. unfold gate_addAgent_2_denies. denies_proof. Qed.
Print Assumptions gate_addAgent_2_denies_holds.

Theorem gate_addAgent_2_made_holds : gate_addAgent_2_made.
Proof. unfold gate_addAgent_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_addAgent_2_made_holds.

Theorem gate_addAgent_2_goes_holds : gate_addAgent_2_goes.
Proof. unfold gate_addAgent_2_goes. go_on false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_addAgent_2_goes_holds.

Theorem gate_addAgent_2_asks_holds : gate_addAgent_2_asks.
Proof. unfold gate_addAgent_2_asks. asks_proof. Qed.
Print Assumptions gate_addAgent_2_asks_holds.

Theorem gate_addAgent_3_ends_holds : gate_addAgent_3_ends.
Proof. unfold gate_addAgent_3_ends. ends_proof. Qed.
Print Assumptions gate_addAgent_3_ends_holds.

Theorem gate_addAgent_3_first_holds : gate_addAgent_3_first.
Proof. unfold gate_addAgent_3_first. first_proof. Qed.
Print Assumptions gate_addAgent_3_first_holds.

Theorem gate_addAgent_3_denies_holds : gate_addAgent_3_denies.
Proof. unfold gate_addAgent_3_denies. denies_proof. Qed.
Print Assumptions gate_addAgent_3_denies_holds.

Theorem gate_addAgent_3_made_holds : gate_addAgent_3_made.
Proof. unfold gate_addAgent_3_made. made_check false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_addAgent_3_made_holds.

Theorem gate_addAgent_3_goes_holds : gate_addAgent_3_goes.
Proof. unfold gate_addAgent_3_goes. go_on false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_addAgent_3_goes_holds.

Theorem gate_addAgent_3_asks_holds : gate_addAgent_3_asks.
Proof. unfold gate_addAgent_3_asks. asks_proof. Qed.
Print Assumptions gate_addAgent_3_asks_holds.

Theorem gate_removeAgent_known_holds : gate_removeAgent_known.
Proof. unfold gate_removeAgent_known. ends_proof. Qed.
Print Assumptions gate_removeAgent_known_holds.

Theorem gate_removeAgent_1_ends_holds : gate_removeAgent_1_ends.
Proof. unfold gate_removeAgent_1_ends. ends_proof. Qed.
Print Assumptions gate_removeAgent_1_ends_holds.

Theorem gate_removeAgent_1_first_holds : gate_removeAgent_1_first.
Proof. unfold gate_removeAgent_1_first. first_proof. Qed.
Print Assumptions gate_removeAgent_1_first_holds.

Theorem gate_removeAgent_1_denies_holds : gate_removeAgent_1_denies.
Proof. unfold gate_removeAgent_1_denies. denies_proof. Qed.
Print Assumptions gate_removeAgent_1_denies_holds.

Theorem gate_removeAgent_1_made_holds : gate_removeAgent_1_made.
Proof. unfold gate_removeAgent_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_removeAgent_1_made_holds.

Theorem gate_removeAgent_1_goes_holds : gate_removeAgent_1_goes.
Proof. unfold gate_removeAgent_1_goes. go_on false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_removeAgent_1_goes_holds.

Theorem gate_removeAgent_2_ends_holds : gate_removeAgent_2_ends.
Proof. unfold gate_removeAgent_2_ends. ends_proof. Qed.
Print Assumptions gate_removeAgent_2_ends_holds.

Theorem gate_removeAgent_2_first_holds : gate_removeAgent_2_first.
Proof. unfold gate_removeAgent_2_first. first_proof. Qed.
Print Assumptions gate_removeAgent_2_first_holds.

Theorem gate_removeAgent_2_denies_holds : gate_removeAgent_2_denies.
Proof. unfold gate_removeAgent_2_denies. denies_proof. Qed.
Print Assumptions gate_removeAgent_2_denies_holds.

Theorem gate_removeAgent_2_made_holds : gate_removeAgent_2_made.
Proof. unfold gate_removeAgent_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_removeAgent_2_made_holds.

Theorem gate_removeAgent_2_goes_holds : gate_removeAgent_2_goes.
Proof. unfold gate_removeAgent_2_goes. go_on false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_removeAgent_2_goes_holds.

Theorem gate_removeAgent_2_asks_holds : gate_removeAgent_2_asks.
Proof. unfold gate_removeAgent_2_asks. asks_proof. Qed.
Print Assumptions gate_removeAgent_2_asks_holds.

Theorem gate_removeAgent_3_ends_holds : gate_removeAgent_3_ends.
Proof. unfold gate_removeAgent_3_ends. ends_proof. Qed.
Print Assumptions gate_removeAgent_3_ends_holds.

Theorem gate_removeAgent_3_first_holds : gate_removeAgent_3_first.
Proof. unfold gate_removeAgent_3_first. first_proof. Qed.
Print Assumptions gate_removeAgent_3_first_holds.

Theorem gate_removeAgent_3_denies_holds : gate_removeAgent_3_denies.
Proof. unfold gate_removeAgent_3_denies. denies_proof. Qed.
Print Assumptions gate_removeAgent_3_denies_holds.

Theorem gate_removeAgent_3_made_holds : gate_removeAgent_3_made.
Proof. unfold gate_removeAgent_3_made. made_check false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_removeAgent_3_made_holds.

Theorem gate_removeAgent_3_goes_holds : gate_removeAgent_3_goes.
Proof. unfold gate_removeAgent_3_goes. go_on false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_removeAgent_3_goes_holds.

Theorem gate_removeAgent_3_asks_holds : gate_removeAgent_3_asks.
Proof. unfold gate_removeAgent_3_asks. asks_proof. Qed.
Print Assumptions gate_removeAgent_3_asks_holds.

Theorem gate_leaveList_known_holds : gate_leaveList_known.
Proof. unfold gate_leaveList_known. ends_proof. Qed.
Print Assumptions gate_leaveList_known_holds.

Theorem gate_leaveList_1_ends_holds : gate_leaveList_1_ends.
Proof. unfold gate_leaveList_1_ends. ends_proof. Qed.
Print Assumptions gate_leaveList_1_ends_holds.

Theorem gate_leaveList_1_first_holds : gate_leaveList_1_first.
Proof. unfold gate_leaveList_1_first. first_proof. Qed.
Print Assumptions gate_leaveList_1_first_holds.

Theorem gate_leaveList_1_denies_holds : gate_leaveList_1_denies.
Proof. unfold gate_leaveList_1_denies. denies_proof. Qed.
Print Assumptions gate_leaveList_1_denies_holds.

Theorem gate_leaveList_1_made_holds : gate_leaveList_1_made.
Proof. unfold gate_leaveList_1_made. made_check false ["valid"]. Qed.
Print Assumptions gate_leaveList_1_made_holds.

Theorem gate_leaveList_1_goes_holds : gate_leaveList_1_goes.
Proof. unfold gate_leaveList_1_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_leaveList_1_goes_holds.

Theorem gate_leaveList_2_ends_holds : gate_leaveList_2_ends.
Proof. unfold gate_leaveList_2_ends. ends_proof. Qed.
Print Assumptions gate_leaveList_2_ends_holds.

Theorem gate_leaveList_2_first_holds : gate_leaveList_2_first.
Proof. unfold gate_leaveList_2_first. first_proof. Qed.
Print Assumptions gate_leaveList_2_first_holds.

Theorem gate_leaveList_2_denies_holds : gate_leaveList_2_denies.
Proof. unfold gate_leaveList_2_denies. denies_proof. Qed.
Print Assumptions gate_leaveList_2_denies_holds.

Theorem gate_leaveList_2_made_holds : gate_leaveList_2_made.
Proof. unfold gate_leaveList_2_made. made_check false ["valid"; "x"]. Qed.
Print Assumptions gate_leaveList_2_made_holds.

Theorem gate_leaveList_2_goes_holds : gate_leaveList_2_goes.
Proof. unfold gate_leaveList_2_goes. go_on false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_leaveList_2_goes_holds.

Theorem gate_leaveList_2_asks_holds : gate_leaveList_2_asks.
Proof. unfold gate_leaveList_2_asks. asks_proof. Qed.
Print Assumptions gate_leaveList_2_asks_holds.

Theorem gate_leaveList_5_ends_holds : gate_leaveList_5_ends.
Proof. unfold gate_leaveList_5_ends. ends_proof. Qed.
Print Assumptions gate_leaveList_5_ends_holds.

Theorem gate_leaveList_5_denies_holds : gate_leaveList_5_denies.
Proof. unfold gate_leaveList_5_denies. denies_proof. Qed.
Print Assumptions gate_leaveList_5_denies_holds.

Theorem gate_leaveList_5_made_holds : gate_leaveList_5_made.
Proof. unfold gate_leaveList_5_made. made_check false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions gate_leaveList_5_made_holds.

Theorem gate_leaveList_5_goes_holds : gate_leaveList_5_goes.
Proof. unfold gate_leaveList_5_goes. go_on false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions gate_leaveList_5_goes_holds.

