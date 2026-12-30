(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_runner grace.shared_todo_service key_form gate_form gate_witness gate_entries_form entries_witness shared_todo_gate_entry_statements.
Import ListNotations. Open Scope string_scope.

Theorem gate_renameList_known_e_holds : gate_renameList_known_e.
Proof. unfold gate_renameList_known_e. ends_proof_e. Qed.
Print Assumptions gate_renameList_known_e_holds.

Theorem gate_renameList_1_ends_e_holds : gate_renameList_1_ends_e.
Proof. unfold gate_renameList_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_renameList_1_ends_e_holds.

Theorem gate_renameList_1_first_e_holds : gate_renameList_1_first_e.
Proof. unfold gate_renameList_1_first_e. first_proof_e. Qed.
Print Assumptions gate_renameList_1_first_e_holds.

Theorem gate_renameList_1_denies_e_holds : gate_renameList_1_denies_e.
Proof. unfold gate_renameList_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_renameList_1_denies_e_holds.

Theorem gate_renameList_1_made_e_holds : gate_renameList_1_made_e.
Proof. unfold gate_renameList_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_renameList_1_made_e_holds.

Theorem gate_renameList_1_goes_e_holds : gate_renameList_1_goes_e.
Proof. unfold gate_renameList_1_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_renameList_1_goes_e_holds.

Theorem gate_renameList_2_ends_e_holds : gate_renameList_2_ends_e.
Proof. unfold gate_renameList_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_renameList_2_ends_e_holds.

Theorem gate_renameList_2_first_e_holds : gate_renameList_2_first_e.
Proof. unfold gate_renameList_2_first_e. first_proof_e. Qed.
Print Assumptions gate_renameList_2_first_e_holds.

Theorem gate_renameList_2_denies_e_holds : gate_renameList_2_denies_e.
Proof. unfold gate_renameList_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_renameList_2_denies_e_holds.

Theorem gate_renameList_2_made_e_holds : gate_renameList_2_made_e.
Proof. unfold gate_renameList_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_renameList_2_made_e_holds.

Theorem gate_renameList_2_goes_e_holds : gate_renameList_2_goes_e.
Proof. unfold gate_renameList_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_renameList_2_goes_e_holds.

Theorem gate_renameList_2_asks_e_holds : gate_renameList_2_asks_e.
Proof. unfold gate_renameList_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_renameList_2_asks_e_holds.

Theorem gate_deleteList_known_e_holds : gate_deleteList_known_e.
Proof. unfold gate_deleteList_known_e. ends_proof_e. Qed.
Print Assumptions gate_deleteList_known_e_holds.

Theorem gate_deleteList_1_ends_e_holds : gate_deleteList_1_ends_e.
Proof. unfold gate_deleteList_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_deleteList_1_ends_e_holds.

Theorem gate_deleteList_1_first_e_holds : gate_deleteList_1_first_e.
Proof. unfold gate_deleteList_1_first_e. first_proof_e. Qed.
Print Assumptions gate_deleteList_1_first_e_holds.

Theorem gate_deleteList_1_denies_e_holds : gate_deleteList_1_denies_e.
Proof. unfold gate_deleteList_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_deleteList_1_denies_e_holds.

Theorem gate_deleteList_1_made_e_holds : gate_deleteList_1_made_e.
Proof. unfold gate_deleteList_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_deleteList_1_made_e_holds.

Theorem gate_deleteList_1_goes_e_holds : gate_deleteList_1_goes_e.
Proof. unfold gate_deleteList_1_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_deleteList_1_goes_e_holds.

Theorem gate_deleteList_2_ends_e_holds : gate_deleteList_2_ends_e.
Proof. unfold gate_deleteList_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_deleteList_2_ends_e_holds.

Theorem gate_deleteList_2_first_e_holds : gate_deleteList_2_first_e.
Proof. unfold gate_deleteList_2_first_e. first_proof_e. Qed.
Print Assumptions gate_deleteList_2_first_e_holds.

Theorem gate_deleteList_2_denies_e_holds : gate_deleteList_2_denies_e.
Proof. unfold gate_deleteList_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_deleteList_2_denies_e_holds.

Theorem gate_deleteList_2_made_e_holds : gate_deleteList_2_made_e.
Proof. unfold gate_deleteList_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_deleteList_2_made_e_holds.

Theorem gate_deleteList_2_goes_e_holds : gate_deleteList_2_goes_e.
Proof. unfold gate_deleteList_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_deleteList_2_goes_e_holds.

Theorem gate_deleteList_2_asks_e_holds : gate_deleteList_2_asks_e.
Proof. unfold gate_deleteList_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_deleteList_2_asks_e_holds.

Theorem gate_addTask_known_e_holds : gate_addTask_known_e.
Proof. unfold gate_addTask_known_e. ends_proof_e. Qed.
Print Assumptions gate_addTask_known_e_holds.

Theorem gate_addTask_1_ends_e_holds : gate_addTask_1_ends_e.
Proof. unfold gate_addTask_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_addTask_1_ends_e_holds.

Theorem gate_addTask_1_first_e_holds : gate_addTask_1_first_e.
Proof. unfold gate_addTask_1_first_e. first_proof_e. Qed.
Print Assumptions gate_addTask_1_first_e_holds.

Theorem gate_addTask_1_denies_e_holds : gate_addTask_1_denies_e.
Proof. unfold gate_addTask_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_addTask_1_denies_e_holds.

Theorem gate_addTask_1_made_e_holds : gate_addTask_1_made_e.
Proof. unfold gate_addTask_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_addTask_1_made_e_holds.

Theorem gate_addTask_1_goes_e_holds : gate_addTask_1_goes_e.
Proof. unfold gate_addTask_1_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_addTask_1_goes_e_holds.

Theorem gate_addTask_2_ends_e_holds : gate_addTask_2_ends_e.
Proof. unfold gate_addTask_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_addTask_2_ends_e_holds.

Theorem gate_addTask_2_first_e_holds : gate_addTask_2_first_e.
Proof. unfold gate_addTask_2_first_e. first_proof_e. Qed.
Print Assumptions gate_addTask_2_first_e_holds.

Theorem gate_addTask_2_denies_e_holds : gate_addTask_2_denies_e.
Proof. unfold gate_addTask_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_addTask_2_denies_e_holds.

Theorem gate_addTask_2_made_e_holds : gate_addTask_2_made_e.
Proof. unfold gate_addTask_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_addTask_2_made_e_holds.

Theorem gate_addTask_2_goes_e_holds : gate_addTask_2_goes_e.
Proof. unfold gate_addTask_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_addTask_2_goes_e_holds.

Theorem gate_addTask_2_asks_e_holds : gate_addTask_2_asks_e.
Proof. unfold gate_addTask_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_addTask_2_asks_e_holds.

Theorem gate_editTask_known_e_holds : gate_editTask_known_e.
Proof. unfold gate_editTask_known_e. ends_proof_e. Qed.
Print Assumptions gate_editTask_known_e_holds.

Theorem gate_editTask_1_ends_e_holds : gate_editTask_1_ends_e.
Proof. unfold gate_editTask_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_editTask_1_ends_e_holds.

Theorem gate_editTask_1_first_e_holds : gate_editTask_1_first_e.
Proof. unfold gate_editTask_1_first_e. first_proof_e. Qed.
Print Assumptions gate_editTask_1_first_e_holds.

Theorem gate_editTask_1_denies_e_holds : gate_editTask_1_denies_e.
Proof. unfold gate_editTask_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_editTask_1_denies_e_holds.

Theorem gate_editTask_1_made_e_holds : gate_editTask_1_made_e.
Proof. unfold gate_editTask_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_editTask_1_made_e_holds.

Theorem gate_editTask_1_goes_e_holds : gate_editTask_1_goes_e.
Proof. unfold gate_editTask_1_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_editTask_1_goes_e_holds.

Theorem gate_editTask_2_ends_e_holds : gate_editTask_2_ends_e.
Proof. unfold gate_editTask_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_editTask_2_ends_e_holds.

Theorem gate_editTask_2_first_e_holds : gate_editTask_2_first_e.
Proof. unfold gate_editTask_2_first_e. first_proof_e. Qed.
Print Assumptions gate_editTask_2_first_e_holds.

Theorem gate_editTask_2_denies_e_holds : gate_editTask_2_denies_e.
Proof. unfold gate_editTask_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_editTask_2_denies_e_holds.

Theorem gate_editTask_2_made_e_holds : gate_editTask_2_made_e.
Proof. unfold gate_editTask_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_editTask_2_made_e_holds.

Theorem gate_editTask_2_goes_e_holds : gate_editTask_2_goes_e.
Proof. unfold gate_editTask_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_editTask_2_goes_e_holds.

Theorem gate_editTask_2_asks_e_holds : gate_editTask_2_asks_e.
Proof. unfold gate_editTask_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_editTask_2_asks_e_holds.

Theorem gate_moveTask_known_e_holds : gate_moveTask_known_e.
Proof. unfold gate_moveTask_known_e. ends_proof_e. Qed.
Print Assumptions gate_moveTask_known_e_holds.

Theorem gate_moveTask_1_ends_e_holds : gate_moveTask_1_ends_e.
Proof. unfold gate_moveTask_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_moveTask_1_ends_e_holds.

Theorem gate_moveTask_1_first_e_holds : gate_moveTask_1_first_e.
Proof. unfold gate_moveTask_1_first_e. first_proof_e. Qed.
Print Assumptions gate_moveTask_1_first_e_holds.

Theorem gate_moveTask_1_denies_e_holds : gate_moveTask_1_denies_e.
Proof. unfold gate_moveTask_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_moveTask_1_denies_e_holds.

Theorem gate_moveTask_1_made_e_holds : gate_moveTask_1_made_e.
Proof. unfold gate_moveTask_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_moveTask_1_made_e_holds.

Theorem gate_moveTask_1_goes_e_holds : gate_moveTask_1_goes_e.
Proof. unfold gate_moveTask_1_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_moveTask_1_goes_e_holds.

Theorem gate_moveTask_2_ends_e_holds : gate_moveTask_2_ends_e.
Proof. unfold gate_moveTask_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_moveTask_2_ends_e_holds.

Theorem gate_moveTask_2_first_e_holds : gate_moveTask_2_first_e.
Proof. unfold gate_moveTask_2_first_e. first_proof_e. Qed.
Print Assumptions gate_moveTask_2_first_e_holds.

Theorem gate_moveTask_2_denies_e_holds : gate_moveTask_2_denies_e.
Proof. unfold gate_moveTask_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_moveTask_2_denies_e_holds.

Theorem gate_moveTask_2_made_e_holds : gate_moveTask_2_made_e.
Proof. unfold gate_moveTask_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_moveTask_2_made_e_holds.

Theorem gate_moveTask_2_goes_e_holds : gate_moveTask_2_goes_e.
Proof. unfold gate_moveTask_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_moveTask_2_goes_e_holds.

Theorem gate_moveTask_2_asks_e_holds : gate_moveTask_2_asks_e.
Proof. unfold gate_moveTask_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_moveTask_2_asks_e_holds.

Theorem gate_deleteTask_known_e_holds : gate_deleteTask_known_e.
Proof. unfold gate_deleteTask_known_e. ends_proof_e. Qed.
Print Assumptions gate_deleteTask_known_e_holds.

Theorem gate_deleteTask_1_ends_e_holds : gate_deleteTask_1_ends_e.
Proof. unfold gate_deleteTask_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_deleteTask_1_ends_e_holds.

Theorem gate_deleteTask_1_first_e_holds : gate_deleteTask_1_first_e.
Proof. unfold gate_deleteTask_1_first_e. first_proof_e. Qed.
Print Assumptions gate_deleteTask_1_first_e_holds.

Theorem gate_deleteTask_1_denies_e_holds : gate_deleteTask_1_denies_e.
Proof. unfold gate_deleteTask_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_deleteTask_1_denies_e_holds.

Theorem gate_deleteTask_1_made_e_holds : gate_deleteTask_1_made_e.
Proof. unfold gate_deleteTask_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_deleteTask_1_made_e_holds.

Theorem gate_deleteTask_1_goes_e_holds : gate_deleteTask_1_goes_e.
Proof. unfold gate_deleteTask_1_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_deleteTask_1_goes_e_holds.

Theorem gate_deleteTask_2_ends_e_holds : gate_deleteTask_2_ends_e.
Proof. unfold gate_deleteTask_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_deleteTask_2_ends_e_holds.

Theorem gate_deleteTask_2_first_e_holds : gate_deleteTask_2_first_e.
Proof. unfold gate_deleteTask_2_first_e. first_proof_e. Qed.
Print Assumptions gate_deleteTask_2_first_e_holds.

Theorem gate_deleteTask_2_denies_e_holds : gate_deleteTask_2_denies_e.
Proof. unfold gate_deleteTask_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_deleteTask_2_denies_e_holds.

Theorem gate_deleteTask_2_made_e_holds : gate_deleteTask_2_made_e.
Proof. unfold gate_deleteTask_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_deleteTask_2_made_e_holds.

Theorem gate_deleteTask_2_goes_e_holds : gate_deleteTask_2_goes_e.
Proof. unfold gate_deleteTask_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_deleteTask_2_goes_e_holds.

Theorem gate_deleteTask_2_asks_e_holds : gate_deleteTask_2_asks_e.
Proof. unfold gate_deleteTask_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_deleteTask_2_asks_e_holds.

Theorem gate_restoreTask_known_e_holds : gate_restoreTask_known_e.
Proof. unfold gate_restoreTask_known_e. ends_proof_e. Qed.
Print Assumptions gate_restoreTask_known_e_holds.

Theorem gate_restoreTask_1_ends_e_holds : gate_restoreTask_1_ends_e.
Proof. unfold gate_restoreTask_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_restoreTask_1_ends_e_holds.

Theorem gate_restoreTask_1_first_e_holds : gate_restoreTask_1_first_e.
Proof. unfold gate_restoreTask_1_first_e. first_proof_e. Qed.
Print Assumptions gate_restoreTask_1_first_e_holds.

Theorem gate_restoreTask_1_denies_e_holds : gate_restoreTask_1_denies_e.
Proof. unfold gate_restoreTask_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_restoreTask_1_denies_e_holds.

Theorem gate_restoreTask_1_made_e_holds : gate_restoreTask_1_made_e.
Proof. unfold gate_restoreTask_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_restoreTask_1_made_e_holds.

Theorem gate_restoreTask_1_goes_e_holds : gate_restoreTask_1_goes_e.
Proof. unfold gate_restoreTask_1_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_restoreTask_1_goes_e_holds.

Theorem gate_restoreTask_2_ends_e_holds : gate_restoreTask_2_ends_e.
Proof. unfold gate_restoreTask_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_restoreTask_2_ends_e_holds.

Theorem gate_restoreTask_2_first_e_holds : gate_restoreTask_2_first_e.
Proof. unfold gate_restoreTask_2_first_e. first_proof_e. Qed.
Print Assumptions gate_restoreTask_2_first_e_holds.

Theorem gate_restoreTask_2_denies_e_holds : gate_restoreTask_2_denies_e.
Proof. unfold gate_restoreTask_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_restoreTask_2_denies_e_holds.

Theorem gate_restoreTask_2_made_e_holds : gate_restoreTask_2_made_e.
Proof. unfold gate_restoreTask_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_restoreTask_2_made_e_holds.

Theorem gate_restoreTask_2_goes_e_holds : gate_restoreTask_2_goes_e.
Proof. unfold gate_restoreTask_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_restoreTask_2_goes_e_holds.

Theorem gate_restoreTask_2_asks_e_holds : gate_restoreTask_2_asks_e.
Proof. unfold gate_restoreTask_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_restoreTask_2_asks_e_holds.

Theorem gate_moveToList_known_e_holds : gate_moveToList_known_e.
Proof. unfold gate_moveToList_known_e. ends_proof_e. Qed.
Print Assumptions gate_moveToList_known_e_holds.

Theorem gate_moveToList_1_ends_e_holds : gate_moveToList_1_ends_e.
Proof. unfold gate_moveToList_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_moveToList_1_ends_e_holds.

Theorem gate_moveToList_1_first_e_holds : gate_moveToList_1_first_e.
Proof. unfold gate_moveToList_1_first_e. first_proof_e. Qed.
Print Assumptions gate_moveToList_1_first_e_holds.

Theorem gate_moveToList_1_denies_e_holds : gate_moveToList_1_denies_e.
Proof. unfold gate_moveToList_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_moveToList_1_denies_e_holds.

Theorem gate_moveToList_1_made_e_holds : gate_moveToList_1_made_e.
Proof. unfold gate_moveToList_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_moveToList_1_made_e_holds.

Theorem gate_moveToList_1_goes_e_holds : gate_moveToList_1_goes_e.
Proof. unfold gate_moveToList_1_goes_e. go_on_e true ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_moveToList_1_goes_e_holds.

Theorem gate_moveToList_2_ends_e_holds : gate_moveToList_2_ends_e.
Proof. unfold gate_moveToList_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_moveToList_2_ends_e_holds.

Theorem gate_moveToList_2_first_e_holds : gate_moveToList_2_first_e.
Proof. unfold gate_moveToList_2_first_e. first_proof_e. Qed.
Print Assumptions gate_moveToList_2_first_e_holds.

Theorem gate_moveToList_2_denies_e_holds : gate_moveToList_2_denies_e.
Proof. unfold gate_moveToList_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_moveToList_2_denies_e_holds.

Theorem gate_moveToList_2_made_e_holds : gate_moveToList_2_made_e.
Proof. unfold gate_moveToList_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_moveToList_2_made_e_holds.

Theorem gate_moveToList_2_goes_e_holds : gate_moveToList_2_goes_e.
Proof. unfold gate_moveToList_2_goes_e. go_on_e true ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_moveToList_2_goes_e_holds.

Theorem gate_moveToList_2_asks_e_holds : gate_moveToList_2_asks_e.
Proof. unfold gate_moveToList_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_moveToList_2_asks_e_holds.

Theorem gate_moveToList_3_ends_e_holds : gate_moveToList_3_ends_e.
Proof. unfold gate_moveToList_3_ends_e. ends_proof_e. Qed.
Print Assumptions gate_moveToList_3_ends_e_holds.

Theorem gate_moveToList_3_first_e_holds : gate_moveToList_3_first_e.
Proof. unfold gate_moveToList_3_first_e. first_proof_e. Qed.
Print Assumptions gate_moveToList_3_first_e_holds.

Theorem gate_moveToList_3_denies_e_holds : gate_moveToList_3_denies_e.
Proof. unfold gate_moveToList_3_denies_e. denies_proof_e. Qed.
Print Assumptions gate_moveToList_3_denies_e_holds.

Theorem gate_moveToList_3_made_e_holds : gate_moveToList_3_made_e.
Proof. unfold gate_moveToList_3_made_e. made_check_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_moveToList_3_made_e_holds.

Theorem gate_moveToList_3_goes_e_holds : gate_moveToList_3_goes_e.
Proof. unfold gate_moveToList_3_goes_e. go_on_e true ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_moveToList_3_goes_e_holds.

Theorem gate_moveToList_3_asks_e_holds : gate_moveToList_3_asks_e.
Proof. unfold gate_moveToList_3_asks_e. asks_proof_e. Qed.
Print Assumptions gate_moveToList_3_asks_e_holds.

Theorem gate_setDueDate_known_e_holds : gate_setDueDate_known_e.
Proof. unfold gate_setDueDate_known_e. ends_proof_e. Qed.
Print Assumptions gate_setDueDate_known_e_holds.

Theorem gate_setDueDate_1_ends_e_holds : gate_setDueDate_1_ends_e.
Proof. unfold gate_setDueDate_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_setDueDate_1_ends_e_holds.

Theorem gate_setDueDate_1_first_e_holds : gate_setDueDate_1_first_e.
Proof. unfold gate_setDueDate_1_first_e. first_proof_e. Qed.
Print Assumptions gate_setDueDate_1_first_e_holds.

Theorem gate_setDueDate_1_denies_e_holds : gate_setDueDate_1_denies_e.
Proof. unfold gate_setDueDate_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_setDueDate_1_denies_e_holds.

Theorem gate_setDueDate_1_made_e_holds : gate_setDueDate_1_made_e.
Proof. unfold gate_setDueDate_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_setDueDate_1_made_e_holds.

Theorem gate_setDueDate_1_goes_e_holds : gate_setDueDate_1_goes_e.
Proof. unfold gate_setDueDate_1_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_setDueDate_1_goes_e_holds.

Theorem gate_setDueDate_2_ends_e_holds : gate_setDueDate_2_ends_e.
Proof. unfold gate_setDueDate_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_setDueDate_2_ends_e_holds.

Theorem gate_setDueDate_2_first_e_holds : gate_setDueDate_2_first_e.
Proof. unfold gate_setDueDate_2_first_e. first_proof_e. Qed.
Print Assumptions gate_setDueDate_2_first_e_holds.

Theorem gate_setDueDate_2_denies_e_holds : gate_setDueDate_2_denies_e.
Proof. unfold gate_setDueDate_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_setDueDate_2_denies_e_holds.

Theorem gate_setDueDate_2_made_e_holds : gate_setDueDate_2_made_e.
Proof. unfold gate_setDueDate_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_setDueDate_2_made_e_holds.

Theorem gate_setDueDate_2_goes_e_holds : gate_setDueDate_2_goes_e.
Proof. unfold gate_setDueDate_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_setDueDate_2_goes_e_holds.

Theorem gate_setDueDate_2_asks_e_holds : gate_setDueDate_2_asks_e.
Proof. unfold gate_setDueDate_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_setDueDate_2_asks_e_holds.

Theorem gate_clearDueDate_known_e_holds : gate_clearDueDate_known_e.
Proof. unfold gate_clearDueDate_known_e. ends_proof_e. Qed.
Print Assumptions gate_clearDueDate_known_e_holds.

Theorem gate_clearDueDate_1_ends_e_holds : gate_clearDueDate_1_ends_e.
Proof. unfold gate_clearDueDate_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_clearDueDate_1_ends_e_holds.

Theorem gate_clearDueDate_1_first_e_holds : gate_clearDueDate_1_first_e.
Proof. unfold gate_clearDueDate_1_first_e. first_proof_e. Qed.
Print Assumptions gate_clearDueDate_1_first_e_holds.

Theorem gate_clearDueDate_1_denies_e_holds : gate_clearDueDate_1_denies_e.
Proof. unfold gate_clearDueDate_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_clearDueDate_1_denies_e_holds.

Theorem gate_clearDueDate_1_made_e_holds : gate_clearDueDate_1_made_e.
Proof. unfold gate_clearDueDate_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_clearDueDate_1_made_e_holds.

Theorem gate_clearDueDate_1_goes_e_holds : gate_clearDueDate_1_goes_e.
Proof. unfold gate_clearDueDate_1_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_clearDueDate_1_goes_e_holds.

Theorem gate_clearDueDate_2_ends_e_holds : gate_clearDueDate_2_ends_e.
Proof. unfold gate_clearDueDate_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_clearDueDate_2_ends_e_holds.

Theorem gate_clearDueDate_2_first_e_holds : gate_clearDueDate_2_first_e.
Proof. unfold gate_clearDueDate_2_first_e. first_proof_e. Qed.
Print Assumptions gate_clearDueDate_2_first_e_holds.

Theorem gate_clearDueDate_2_denies_e_holds : gate_clearDueDate_2_denies_e.
Proof. unfold gate_clearDueDate_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_clearDueDate_2_denies_e_holds.

Theorem gate_clearDueDate_2_made_e_holds : gate_clearDueDate_2_made_e.
Proof. unfold gate_clearDueDate_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_clearDueDate_2_made_e_holds.

Theorem gate_clearDueDate_2_goes_e_holds : gate_clearDueDate_2_goes_e.
Proof. unfold gate_clearDueDate_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_clearDueDate_2_goes_e_holds.

Theorem gate_clearDueDate_2_asks_e_holds : gate_clearDueDate_2_asks_e.
Proof. unfold gate_clearDueDate_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_clearDueDate_2_asks_e_holds.

Theorem gate_setReaction_known_e_holds : gate_setReaction_known_e.
Proof. unfold gate_setReaction_known_e. ends_proof_e. Qed.
Print Assumptions gate_setReaction_known_e_holds.

Theorem gate_setReaction_1_ends_e_holds : gate_setReaction_1_ends_e.
Proof. unfold gate_setReaction_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_setReaction_1_ends_e_holds.

Theorem gate_setReaction_1_first_e_holds : gate_setReaction_1_first_e.
Proof. unfold gate_setReaction_1_first_e. first_proof_e. Qed.
Print Assumptions gate_setReaction_1_first_e_holds.

Theorem gate_setReaction_1_denies_e_holds : gate_setReaction_1_denies_e.
Proof. unfold gate_setReaction_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_setReaction_1_denies_e_holds.

Theorem gate_setReaction_1_made_e_holds : gate_setReaction_1_made_e.
Proof. unfold gate_setReaction_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_setReaction_1_made_e_holds.

Theorem gate_setReaction_1_goes_e_holds : gate_setReaction_1_goes_e.
Proof. unfold gate_setReaction_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_setReaction_1_goes_e_holds.

Theorem gate_setReaction_1_asks_e_holds : gate_setReaction_1_asks_e.
Proof. unfold gate_setReaction_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_setReaction_1_asks_e_holds.

Theorem gate_replaceReaction_known_e_holds : gate_replaceReaction_known_e.
Proof. unfold gate_replaceReaction_known_e. ends_proof_e. Qed.
Print Assumptions gate_replaceReaction_known_e_holds.

Theorem gate_replaceReaction_1_ends_e_holds : gate_replaceReaction_1_ends_e.
Proof. unfold gate_replaceReaction_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_replaceReaction_1_ends_e_holds.

Theorem gate_replaceReaction_1_first_e_holds : gate_replaceReaction_1_first_e.
Proof. unfold gate_replaceReaction_1_first_e. first_proof_e. Qed.
Print Assumptions gate_replaceReaction_1_first_e_holds.

Theorem gate_replaceReaction_1_denies_e_holds : gate_replaceReaction_1_denies_e.
Proof. unfold gate_replaceReaction_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_replaceReaction_1_denies_e_holds.

Theorem gate_replaceReaction_1_made_e_holds : gate_replaceReaction_1_made_e.
Proof. unfold gate_replaceReaction_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_replaceReaction_1_made_e_holds.

Theorem gate_replaceReaction_1_goes_e_holds : gate_replaceReaction_1_goes_e.
Proof. unfold gate_replaceReaction_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_replaceReaction_1_goes_e_holds.

Theorem gate_replaceReaction_1_asks_e_holds : gate_replaceReaction_1_asks_e.
Proof. unfold gate_replaceReaction_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_replaceReaction_1_asks_e_holds.

Theorem gate_clearReaction_known_e_holds : gate_clearReaction_known_e.
Proof. unfold gate_clearReaction_known_e. ends_proof_e. Qed.
Print Assumptions gate_clearReaction_known_e_holds.

Theorem gate_clearReaction_1_ends_e_holds : gate_clearReaction_1_ends_e.
Proof. unfold gate_clearReaction_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_clearReaction_1_ends_e_holds.

Theorem gate_clearReaction_1_first_e_holds : gate_clearReaction_1_first_e.
Proof. unfold gate_clearReaction_1_first_e. first_proof_e. Qed.
Print Assumptions gate_clearReaction_1_first_e_holds.

Theorem gate_clearReaction_1_denies_e_holds : gate_clearReaction_1_denies_e.
Proof. unfold gate_clearReaction_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_clearReaction_1_denies_e_holds.

Theorem gate_clearReaction_1_made_e_holds : gate_clearReaction_1_made_e.
Proof. unfold gate_clearReaction_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_clearReaction_1_made_e_holds.

Theorem gate_clearReaction_1_goes_e_holds : gate_clearReaction_1_goes_e.
Proof. unfold gate_clearReaction_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_clearReaction_1_goes_e_holds.

Theorem gate_clearReaction_1_asks_e_holds : gate_clearReaction_1_asks_e.
Proof. unfold gate_clearReaction_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_clearReaction_1_asks_e_holds.

Theorem gate_clearAnyReaction_known_e_holds : gate_clearAnyReaction_known_e.
Proof. unfold gate_clearAnyReaction_known_e. ends_proof_e. Qed.
Print Assumptions gate_clearAnyReaction_known_e_holds.

Theorem gate_clearAnyReaction_1_ends_e_holds : gate_clearAnyReaction_1_ends_e.
Proof. unfold gate_clearAnyReaction_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_clearAnyReaction_1_ends_e_holds.

Theorem gate_clearAnyReaction_1_first_e_holds : gate_clearAnyReaction_1_first_e.
Proof. unfold gate_clearAnyReaction_1_first_e. first_proof_e. Qed.
Print Assumptions gate_clearAnyReaction_1_first_e_holds.

Theorem gate_clearAnyReaction_1_denies_e_holds : gate_clearAnyReaction_1_denies_e.
Proof. unfold gate_clearAnyReaction_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_clearAnyReaction_1_denies_e_holds.

Theorem gate_clearAnyReaction_1_made_e_holds : gate_clearAnyReaction_1_made_e.
Proof. unfold gate_clearAnyReaction_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_clearAnyReaction_1_made_e_holds.

Theorem gate_clearAnyReaction_1_goes_e_holds : gate_clearAnyReaction_1_goes_e.
Proof. unfold gate_clearAnyReaction_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_clearAnyReaction_1_goes_e_holds.

Theorem gate_clearAnyReaction_1_asks_e_holds : gate_clearAnyReaction_1_asks_e.
Proof. unfold gate_clearAnyReaction_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_clearAnyReaction_1_asks_e_holds.

Theorem gate_take_known_e_holds : gate_take_known_e.
Proof. unfold gate_take_known_e. ends_proof_e. Qed.
Print Assumptions gate_take_known_e_holds.

Theorem gate_take_1_ends_e_holds : gate_take_1_ends_e.
Proof. unfold gate_take_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_take_1_ends_e_holds.

Theorem gate_take_1_first_e_holds : gate_take_1_first_e.
Proof. unfold gate_take_1_first_e. first_proof_e. Qed.
Print Assumptions gate_take_1_first_e_holds.

Theorem gate_take_1_denies_e_holds : gate_take_1_denies_e.
Proof. unfold gate_take_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_take_1_denies_e_holds.

Theorem gate_take_1_made_e_holds : gate_take_1_made_e.
Proof. unfold gate_take_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_take_1_made_e_holds.

Theorem gate_take_1_goes_e_holds : gate_take_1_goes_e.
Proof. unfold gate_take_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_take_1_goes_e_holds.

Theorem gate_take_1_asks_e_holds : gate_take_1_asks_e.
Proof. unfold gate_take_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_take_1_asks_e_holds.

Theorem gate_drop_known_e_holds : gate_drop_known_e.
Proof. unfold gate_drop_known_e. ends_proof_e. Qed.
Print Assumptions gate_drop_known_e_holds.

Theorem gate_drop_1_ends_e_holds : gate_drop_1_ends_e.
Proof. unfold gate_drop_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_drop_1_ends_e_holds.

Theorem gate_drop_1_first_e_holds : gate_drop_1_first_e.
Proof. unfold gate_drop_1_first_e. first_proof_e. Qed.
Print Assumptions gate_drop_1_first_e_holds.

Theorem gate_drop_1_denies_e_holds : gate_drop_1_denies_e.
Proof. unfold gate_drop_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_drop_1_denies_e_holds.

Theorem gate_drop_1_made_e_holds : gate_drop_1_made_e.
Proof. unfold gate_drop_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_drop_1_made_e_holds.

Theorem gate_drop_1_goes_e_holds : gate_drop_1_goes_e.
Proof. unfold gate_drop_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_drop_1_goes_e_holds.

Theorem gate_drop_1_asks_e_holds : gate_drop_1_asks_e.
Proof. unfold gate_drop_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_drop_1_asks_e_holds.

Theorem gate_unassign_known_e_holds : gate_unassign_known_e.
Proof. unfold gate_unassign_known_e. ends_proof_e. Qed.
Print Assumptions gate_unassign_known_e_holds.

Theorem gate_unassign_1_ends_e_holds : gate_unassign_1_ends_e.
Proof. unfold gate_unassign_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_unassign_1_ends_e_holds.

Theorem gate_unassign_1_first_e_holds : gate_unassign_1_first_e.
Proof. unfold gate_unassign_1_first_e. first_proof_e. Qed.
Print Assumptions gate_unassign_1_first_e_holds.

Theorem gate_unassign_1_denies_e_holds : gate_unassign_1_denies_e.
Proof. unfold gate_unassign_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_unassign_1_denies_e_holds.

Theorem gate_unassign_1_made_e_holds : gate_unassign_1_made_e.
Proof. unfold gate_unassign_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_unassign_1_made_e_holds.

Theorem gate_unassign_1_goes_e_holds : gate_unassign_1_goes_e.
Proof. unfold gate_unassign_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_unassign_1_goes_e_holds.

Theorem gate_unassign_1_asks_e_holds : gate_unassign_1_asks_e.
Proof. unfold gate_unassign_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_unassign_1_asks_e_holds.

Theorem gate_reassign_known_e_holds : gate_reassign_known_e.
Proof. unfold gate_reassign_known_e. ends_proof_e. Qed.
Print Assumptions gate_reassign_known_e_holds.

Theorem gate_reassign_1_ends_e_holds : gate_reassign_1_ends_e.
Proof. unfold gate_reassign_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_reassign_1_ends_e_holds.

Theorem gate_reassign_1_first_e_holds : gate_reassign_1_first_e.
Proof. unfold gate_reassign_1_first_e. first_proof_e. Qed.
Print Assumptions gate_reassign_1_first_e_holds.

Theorem gate_reassign_1_denies_e_holds : gate_reassign_1_denies_e.
Proof. unfold gate_reassign_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_reassign_1_denies_e_holds.

Theorem gate_reassign_1_made_e_holds : gate_reassign_1_made_e.
Proof. unfold gate_reassign_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_reassign_1_made_e_holds.

Theorem gate_reassign_1_goes_e_holds : gate_reassign_1_goes_e.
Proof. unfold gate_reassign_1_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_reassign_1_goes_e_holds.

Theorem gate_reassign_2_ends_e_holds : gate_reassign_2_ends_e.
Proof. unfold gate_reassign_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_reassign_2_ends_e_holds.

Theorem gate_reassign_2_first_e_holds : gate_reassign_2_first_e.
Proof. unfold gate_reassign_2_first_e. first_proof_e. Qed.
Print Assumptions gate_reassign_2_first_e_holds.

Theorem gate_reassign_2_denies_e_holds : gate_reassign_2_denies_e.
Proof. unfold gate_reassign_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_reassign_2_denies_e_holds.

Theorem gate_reassign_2_made_e_holds : gate_reassign_2_made_e.
Proof. unfold gate_reassign_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_reassign_2_made_e_holds.

Theorem gate_reassign_2_goes_e_holds : gate_reassign_2_goes_e.
Proof. unfold gate_reassign_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_reassign_2_goes_e_holds.

Theorem gate_reassign_2_asks_e_holds : gate_reassign_2_asks_e.
Proof. unfold gate_reassign_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_reassign_2_asks_e_holds.

Theorem gate_reassign_7_ends_e_holds : gate_reassign_7_ends_e.
Proof. unfold gate_reassign_7_ends_e. ends_proof_e. Qed.
Print Assumptions gate_reassign_7_ends_e_holds.

Theorem gate_reassign_7_denies_e_holds : gate_reassign_7_denies_e.
Proof. unfold gate_reassign_7_denies_e. denies_proof_e. Qed.
Print Assumptions gate_reassign_7_denies_e_holds.

Theorem gate_reassign_7_made_e_holds : gate_reassign_7_made_e.
Proof. unfold gate_reassign_7_made_e. made_check_e false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions gate_reassign_7_made_e_holds.

Theorem gate_reassign_7_goes_e_holds : gate_reassign_7_goes_e.
Proof. unfold gate_reassign_7_goes_e. go_on_e false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"; "permitted"]. Qed.
Print Assumptions gate_reassign_7_goes_e_holds.

Theorem gate_complete_known_e_holds : gate_complete_known_e.
Proof. unfold gate_complete_known_e. ends_proof_e. Qed.
Print Assumptions gate_complete_known_e_holds.

Theorem gate_complete_1_ends_e_holds : gate_complete_1_ends_e.
Proof. unfold gate_complete_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_complete_1_ends_e_holds.

Theorem gate_complete_1_first_e_holds : gate_complete_1_first_e.
Proof. unfold gate_complete_1_first_e. first_proof_e. Qed.
Print Assumptions gate_complete_1_first_e_holds.

Theorem gate_complete_1_denies_e_holds : gate_complete_1_denies_e.
Proof. unfold gate_complete_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_complete_1_denies_e_holds.

Theorem gate_complete_1_made_e_holds : gate_complete_1_made_e.
Proof. unfold gate_complete_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_complete_1_made_e_holds.

Theorem gate_complete_1_goes_e_holds : gate_complete_1_goes_e.
Proof. unfold gate_complete_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_complete_1_goes_e_holds.

Theorem gate_complete_1_asks_e_holds : gate_complete_1_asks_e.
Proof. unfold gate_complete_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_complete_1_asks_e_holds.

Theorem gate_reopenTask_known_e_holds : gate_reopenTask_known_e.
Proof. unfold gate_reopenTask_known_e. ends_proof_e. Qed.
Print Assumptions gate_reopenTask_known_e_holds.

Theorem gate_reopenTask_1_ends_e_holds : gate_reopenTask_1_ends_e.
Proof. unfold gate_reopenTask_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_reopenTask_1_ends_e_holds.

Theorem gate_reopenTask_1_first_e_holds : gate_reopenTask_1_first_e.
Proof. unfold gate_reopenTask_1_first_e. first_proof_e. Qed.
Print Assumptions gate_reopenTask_1_first_e_holds.

Theorem gate_reopenTask_1_denies_e_holds : gate_reopenTask_1_denies_e.
Proof. unfold gate_reopenTask_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_reopenTask_1_denies_e_holds.

Theorem gate_reopenTask_1_made_e_holds : gate_reopenTask_1_made_e.
Proof. unfold gate_reopenTask_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_reopenTask_1_made_e_holds.

Theorem gate_reopenTask_1_goes_e_holds : gate_reopenTask_1_goes_e.
Proof. unfold gate_reopenTask_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_reopenTask_1_goes_e_holds.

Theorem gate_reopenTask_1_asks_e_holds : gate_reopenTask_1_asks_e.
Proof. unfold gate_reopenTask_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_reopenTask_1_asks_e_holds.

Theorem gate_invite_known_e_holds : gate_invite_known_e.
Proof. unfold gate_invite_known_e. ends_proof_e. Qed.
Print Assumptions gate_invite_known_e_holds.

Theorem gate_invite_1_ends_e_holds : gate_invite_1_ends_e.
Proof. unfold gate_invite_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_invite_1_ends_e_holds.

Theorem gate_invite_1_first_e_holds : gate_invite_1_first_e.
Proof. unfold gate_invite_1_first_e. first_proof_e. Qed.
Print Assumptions gate_invite_1_first_e_holds.

Theorem gate_invite_1_denies_e_holds : gate_invite_1_denies_e.
Proof. unfold gate_invite_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_invite_1_denies_e_holds.

Theorem gate_invite_1_made_e_holds : gate_invite_1_made_e.
Proof. unfold gate_invite_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_invite_1_made_e_holds.

Theorem gate_invite_1_goes_e_holds : gate_invite_1_goes_e.
Proof. unfold gate_invite_1_goes_e. go_on_e true ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_invite_1_goes_e_holds.

Theorem gate_invite_2_ends_e_holds : gate_invite_2_ends_e.
Proof. unfold gate_invite_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_invite_2_ends_e_holds.

Theorem gate_invite_2_first_e_holds : gate_invite_2_first_e.
Proof. unfold gate_invite_2_first_e. first_proof_e. Qed.
Print Assumptions gate_invite_2_first_e_holds.

Theorem gate_invite_2_denies_e_holds : gate_invite_2_denies_e.
Proof. unfold gate_invite_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_invite_2_denies_e_holds.

Theorem gate_invite_2_made_e_holds : gate_invite_2_made_e.
Proof. unfold gate_invite_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_invite_2_made_e_holds.

Theorem gate_invite_2_goes_e_holds : gate_invite_2_goes_e.
Proof. unfold gate_invite_2_goes_e. go_on_e true ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_invite_2_goes_e_holds.

Theorem gate_invite_2_asks_e_holds : gate_invite_2_asks_e.
Proof. unfold gate_invite_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_invite_2_asks_e_holds.

Theorem gate_cancelInvitation_known_e_holds : gate_cancelInvitation_known_e.
Proof. unfold gate_cancelInvitation_known_e. ends_proof_e. Qed.
Print Assumptions gate_cancelInvitation_known_e_holds.

Theorem gate_cancelInvitation_1_ends_e_holds : gate_cancelInvitation_1_ends_e.
Proof. unfold gate_cancelInvitation_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_cancelInvitation_1_ends_e_holds.

Theorem gate_cancelInvitation_1_first_e_holds : gate_cancelInvitation_1_first_e.
Proof. unfold gate_cancelInvitation_1_first_e. first_proof_e. Qed.
Print Assumptions gate_cancelInvitation_1_first_e_holds.

Theorem gate_cancelInvitation_1_denies_e_holds : gate_cancelInvitation_1_denies_e.
Proof. unfold gate_cancelInvitation_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_cancelInvitation_1_denies_e_holds.

Theorem gate_cancelInvitation_1_made_e_holds : gate_cancelInvitation_1_made_e.
Proof. unfold gate_cancelInvitation_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_cancelInvitation_1_made_e_holds.

Theorem gate_cancelInvitation_1_goes_e_holds : gate_cancelInvitation_1_goes_e.
Proof. unfold gate_cancelInvitation_1_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_cancelInvitation_1_goes_e_holds.

Theorem gate_cancelInvitation_2_ends_e_holds : gate_cancelInvitation_2_ends_e.
Proof. unfold gate_cancelInvitation_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_cancelInvitation_2_ends_e_holds.

Theorem gate_cancelInvitation_2_first_e_holds : gate_cancelInvitation_2_first_e.
Proof. unfold gate_cancelInvitation_2_first_e. first_proof_e. Qed.
Print Assumptions gate_cancelInvitation_2_first_e_holds.

Theorem gate_cancelInvitation_2_denies_e_holds : gate_cancelInvitation_2_denies_e.
Proof. unfold gate_cancelInvitation_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_cancelInvitation_2_denies_e_holds.

Theorem gate_cancelInvitation_2_made_e_holds : gate_cancelInvitation_2_made_e.
Proof. unfold gate_cancelInvitation_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_cancelInvitation_2_made_e_holds.

Theorem gate_cancelInvitation_2_goes_e_holds : gate_cancelInvitation_2_goes_e.
Proof. unfold gate_cancelInvitation_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_cancelInvitation_2_goes_e_holds.

Theorem gate_cancelInvitation_2_asks_e_holds : gate_cancelInvitation_2_asks_e.
Proof. unfold gate_cancelInvitation_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_cancelInvitation_2_asks_e_holds.

Theorem gate_accept_known_e_holds : gate_accept_known_e.
Proof. unfold gate_accept_known_e. ends_proof_e. Qed.
Print Assumptions gate_accept_known_e_holds.

Theorem gate_accept_1_ends_e_holds : gate_accept_1_ends_e.
Proof. unfold gate_accept_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_accept_1_ends_e_holds.

Theorem gate_accept_1_first_e_holds : gate_accept_1_first_e.
Proof. unfold gate_accept_1_first_e. first_proof_e. Qed.
Print Assumptions gate_accept_1_first_e_holds.

Theorem gate_accept_1_denies_e_holds : gate_accept_1_denies_e.
Proof. unfold gate_accept_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_accept_1_denies_e_holds.

Theorem gate_accept_1_made_e_holds : gate_accept_1_made_e.
Proof. unfold gate_accept_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_accept_1_made_e_holds.

Theorem gate_accept_1_goes_e_holds : gate_accept_1_goes_e.
Proof. unfold gate_accept_1_goes_e. go_on_e false ["valid"; "x"]. Qed.
Print Assumptions gate_accept_1_goes_e_holds.

Theorem gate_decline_known_e_holds : gate_decline_known_e.
Proof. unfold gate_decline_known_e. ends_proof_e. Qed.
Print Assumptions gate_decline_known_e_holds.

Theorem gate_decline_1_ends_e_holds : gate_decline_1_ends_e.
Proof. unfold gate_decline_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_decline_1_ends_e_holds.

Theorem gate_decline_1_first_e_holds : gate_decline_1_first_e.
Proof. unfold gate_decline_1_first_e. first_proof_e. Qed.
Print Assumptions gate_decline_1_first_e_holds.

Theorem gate_decline_1_denies_e_holds : gate_decline_1_denies_e.
Proof. unfold gate_decline_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_decline_1_denies_e_holds.

Theorem gate_decline_1_made_e_holds : gate_decline_1_made_e.
Proof. unfold gate_decline_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_decline_1_made_e_holds.

Theorem gate_decline_1_goes_e_holds : gate_decline_1_goes_e.
Proof. unfold gate_decline_1_goes_e. go_on_e false ["valid"; "x"]. Qed.
Print Assumptions gate_decline_1_goes_e_holds.

Theorem gate_signOut_known_e_holds : gate_signOut_known_e.
Proof. unfold gate_signOut_known_e. ends_proof_e. Qed.
Print Assumptions gate_signOut_known_e_holds.

Theorem gate_signOut_1_ends_e_holds : gate_signOut_1_ends_e.
Proof. unfold gate_signOut_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_signOut_1_ends_e_holds.

Theorem gate_signOut_1_first_e_holds : gate_signOut_1_first_e.
Proof. unfold gate_signOut_1_first_e. first_proof_e. Qed.
Print Assumptions gate_signOut_1_first_e_holds.

Theorem gate_signOut_1_denies_e_holds : gate_signOut_1_denies_e.
Proof. unfold gate_signOut_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_signOut_1_denies_e_holds.

Theorem gate_signOut_1_made_e_holds : gate_signOut_1_made_e.
Proof. unfold gate_signOut_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_signOut_1_made_e_holds.

Theorem gate_signOut_1_goes_e_holds : gate_signOut_1_goes_e.
Proof. unfold gate_signOut_1_goes_e. go_on_e false ["valid"; "x"]. Qed.
Print Assumptions gate_signOut_1_goes_e_holds.

Theorem gate_setUserName_known_e_holds : gate_setUserName_known_e.
Proof. unfold gate_setUserName_known_e. ends_proof_e. Qed.
Print Assumptions gate_setUserName_known_e_holds.

Theorem gate_setUserName_1_ends_e_holds : gate_setUserName_1_ends_e.
Proof. unfold gate_setUserName_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_setUserName_1_ends_e_holds.

Theorem gate_setUserName_1_first_e_holds : gate_setUserName_1_first_e.
Proof. unfold gate_setUserName_1_first_e. first_proof_e. Qed.
Print Assumptions gate_setUserName_1_first_e_holds.

Theorem gate_setUserName_1_denies_e_holds : gate_setUserName_1_denies_e.
Proof. unfold gate_setUserName_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_setUserName_1_denies_e_holds.

Theorem gate_setUserName_1_made_e_holds : gate_setUserName_1_made_e.
Proof. unfold gate_setUserName_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_setUserName_1_made_e_holds.

Theorem gate_setUserName_1_goes_e_holds : gate_setUserName_1_goes_e.
Proof. unfold gate_setUserName_1_goes_e. go_on_e false ["valid"; "x"]. Qed.
Print Assumptions gate_setUserName_1_goes_e_holds.

Theorem gate_setMyPlace_known_e_holds : gate_setMyPlace_known_e.
Proof. unfold gate_setMyPlace_known_e. ends_proof_e. Qed.
Print Assumptions gate_setMyPlace_known_e_holds.

Theorem gate_setMyPlace_1_ends_e_holds : gate_setMyPlace_1_ends_e.
Proof. unfold gate_setMyPlace_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_setMyPlace_1_ends_e_holds.

Theorem gate_setMyPlace_1_first_e_holds : gate_setMyPlace_1_first_e.
Proof. unfold gate_setMyPlace_1_first_e. first_proof_e. Qed.
Print Assumptions gate_setMyPlace_1_first_e_holds.

Theorem gate_setMyPlace_1_denies_e_holds : gate_setMyPlace_1_denies_e.
Proof. unfold gate_setMyPlace_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_setMyPlace_1_denies_e_holds.

Theorem gate_setMyPlace_1_made_e_holds : gate_setMyPlace_1_made_e.
Proof. unfold gate_setMyPlace_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_setMyPlace_1_made_e_holds.

Theorem gate_setMyPlace_1_goes_e_holds : gate_setMyPlace_1_goes_e.
Proof. unfold gate_setMyPlace_1_goes_e. go_on_e false ["valid"; "x"]. Qed.
Print Assumptions gate_setMyPlace_1_goes_e_holds.

Theorem gate_changePassword_known_e_holds : gate_changePassword_known_e.
Proof. unfold gate_changePassword_known_e. ends_proof_e. Qed.
Print Assumptions gate_changePassword_known_e_holds.

Theorem gate_changePassword_1_ends_e_holds : gate_changePassword_1_ends_e.
Proof. unfold gate_changePassword_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_changePassword_1_ends_e_holds.

Theorem gate_changePassword_1_first_e_holds : gate_changePassword_1_first_e.
Proof. unfold gate_changePassword_1_first_e. first_proof_e. Qed.
Print Assumptions gate_changePassword_1_first_e_holds.

Theorem gate_changePassword_1_denies_e_holds : gate_changePassword_1_denies_e.
Proof. unfold gate_changePassword_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_changePassword_1_denies_e_holds.

Theorem gate_changePassword_1_made_e_holds : gate_changePassword_1_made_e.
Proof. unfold gate_changePassword_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_changePassword_1_made_e_holds.

Theorem gate_changePassword_1_goes_e_holds : gate_changePassword_1_goes_e.
Proof. unfold gate_changePassword_1_goes_e. go_on_e false ["valid"; "x"]. Qed.
Print Assumptions gate_changePassword_1_goes_e_holds.

Theorem gate_readMyEmail_known_e_holds : gate_readMyEmail_known_e.
Proof. unfold gate_readMyEmail_known_e. ends_proof_e. Qed.
Print Assumptions gate_readMyEmail_known_e_holds.

Theorem gate_readMyEmail_1_ends_e_holds : gate_readMyEmail_1_ends_e.
Proof. unfold gate_readMyEmail_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_readMyEmail_1_ends_e_holds.

Theorem gate_readMyEmail_1_first_e_holds : gate_readMyEmail_1_first_e.
Proof. unfold gate_readMyEmail_1_first_e. first_proof_e. Qed.
Print Assumptions gate_readMyEmail_1_first_e_holds.

Theorem gate_readMyEmail_1_denies_e_holds : gate_readMyEmail_1_denies_e.
Proof. unfold gate_readMyEmail_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_readMyEmail_1_denies_e_holds.

Theorem gate_readMyEmail_1_made_e_holds : gate_readMyEmail_1_made_e.
Proof. unfold gate_readMyEmail_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_readMyEmail_1_made_e_holds.

Theorem gate_readMyEmail_1_goes_e_holds : gate_readMyEmail_1_goes_e.
Proof. unfold gate_readMyEmail_1_goes_e. go_on_e false ["valid"; "x"]. Qed.
Print Assumptions gate_readMyEmail_1_goes_e_holds.

Theorem gate_whoAmI_known_e_holds : gate_whoAmI_known_e.
Proof. unfold gate_whoAmI_known_e. ends_proof_e. Qed.
Print Assumptions gate_whoAmI_known_e_holds.

Theorem gate_whoAmI_1_ends_e_holds : gate_whoAmI_1_ends_e.
Proof. unfold gate_whoAmI_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_whoAmI_1_ends_e_holds.

Theorem gate_whoAmI_1_first_e_holds : gate_whoAmI_1_first_e.
Proof. unfold gate_whoAmI_1_first_e. first_proof_e. Qed.
Print Assumptions gate_whoAmI_1_first_e_holds.

Theorem gate_whoAmI_1_denies_e_holds : gate_whoAmI_1_denies_e.
Proof. unfold gate_whoAmI_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_whoAmI_1_denies_e_holds.

Theorem gate_whoAmI_1_made_e_holds : gate_whoAmI_1_made_e.
Proof. unfold gate_whoAmI_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_whoAmI_1_made_e_holds.

Theorem gate_whoAmI_1_goes_e_holds : gate_whoAmI_1_goes_e.
Proof. unfold gate_whoAmI_1_goes_e. go_on_e false ["valid"; "x"]. Qed.
Print Assumptions gate_whoAmI_1_goes_e_holds.

Theorem gate_whoIActFor_known_e_holds : gate_whoIActFor_known_e.
Proof. unfold gate_whoIActFor_known_e. ends_proof_e. Qed.
Print Assumptions gate_whoIActFor_known_e_holds.

Theorem gate_whoIActFor_1_ends_e_holds : gate_whoIActFor_1_ends_e.
Proof. unfold gate_whoIActFor_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_whoIActFor_1_ends_e_holds.

Theorem gate_whoIActFor_1_first_e_holds : gate_whoIActFor_1_first_e.
Proof. unfold gate_whoIActFor_1_first_e. first_proof_e. Qed.
Print Assumptions gate_whoIActFor_1_first_e_holds.

Theorem gate_whoIActFor_1_denies_e_holds : gate_whoIActFor_1_denies_e.
Proof. unfold gate_whoIActFor_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_whoIActFor_1_denies_e_holds.

Theorem gate_whoIActFor_1_made_e_holds : gate_whoIActFor_1_made_e.
Proof. unfold gate_whoIActFor_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_whoIActFor_1_made_e_holds.

Theorem gate_whoIActFor_1_goes_e_holds : gate_whoIActFor_1_goes_e.
Proof. unfold gate_whoIActFor_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_whoIActFor_1_goes_e_holds.

Theorem gate_whoIActFor_1_asks_e_holds : gate_whoIActFor_1_asks_e.
Proof. unfold gate_whoIActFor_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_whoIActFor_1_asks_e_holds.

Theorem gate_readList_known_e_holds : gate_readList_known_e.
Proof. unfold gate_readList_known_e. ends_proof_e. Qed.
Print Assumptions gate_readList_known_e_holds.

Theorem gate_readList_1_ends_e_holds : gate_readList_1_ends_e.
Proof. unfold gate_readList_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_readList_1_ends_e_holds.

Theorem gate_readList_1_first_e_holds : gate_readList_1_first_e.
Proof. unfold gate_readList_1_first_e. first_proof_e. Qed.
Print Assumptions gate_readList_1_first_e_holds.

Theorem gate_readList_1_denies_e_holds : gate_readList_1_denies_e.
Proof. unfold gate_readList_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_readList_1_denies_e_holds.

Theorem gate_readList_1_made_e_holds : gate_readList_1_made_e.
Proof. unfold gate_readList_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_readList_1_made_e_holds.

Theorem gate_readList_1_goes_e_holds : gate_readList_1_goes_e.
Proof. unfold gate_readList_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_readList_1_goes_e_holds.

Theorem gate_readList_1_asks_e_holds : gate_readList_1_asks_e.
Proof. unfold gate_readList_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_readList_1_asks_e_holds.

Theorem gate_readInvitations_known_e_holds : gate_readInvitations_known_e.
Proof. unfold gate_readInvitations_known_e. ends_proof_e. Qed.
Print Assumptions gate_readInvitations_known_e_holds.

Theorem gate_readInvitations_1_ends_e_holds : gate_readInvitations_1_ends_e.
Proof. unfold gate_readInvitations_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_readInvitations_1_ends_e_holds.

Theorem gate_readInvitations_1_first_e_holds : gate_readInvitations_1_first_e.
Proof. unfold gate_readInvitations_1_first_e. first_proof_e. Qed.
Print Assumptions gate_readInvitations_1_first_e_holds.

Theorem gate_readInvitations_1_denies_e_holds : gate_readInvitations_1_denies_e.
Proof. unfold gate_readInvitations_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_readInvitations_1_denies_e_holds.

Theorem gate_readInvitations_1_made_e_holds : gate_readInvitations_1_made_e.
Proof. unfold gate_readInvitations_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_readInvitations_1_made_e_holds.

Theorem gate_readInvitations_1_goes_e_holds : gate_readInvitations_1_goes_e.
Proof. unfold gate_readInvitations_1_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_readInvitations_1_goes_e_holds.

Theorem gate_readInvitations_2_ends_e_holds : gate_readInvitations_2_ends_e.
Proof. unfold gate_readInvitations_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_readInvitations_2_ends_e_holds.

Theorem gate_readInvitations_2_first_e_holds : gate_readInvitations_2_first_e.
Proof. unfold gate_readInvitations_2_first_e. first_proof_e. Qed.
Print Assumptions gate_readInvitations_2_first_e_holds.

Theorem gate_readInvitations_2_denies_e_holds : gate_readInvitations_2_denies_e.
Proof. unfold gate_readInvitations_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_readInvitations_2_denies_e_holds.

Theorem gate_readInvitations_2_made_e_holds : gate_readInvitations_2_made_e.
Proof. unfold gate_readInvitations_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_readInvitations_2_made_e_holds.

Theorem gate_readInvitations_2_goes_e_holds : gate_readInvitations_2_goes_e.
Proof. unfold gate_readInvitations_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_readInvitations_2_goes_e_holds.

Theorem gate_readInvitations_2_asks_e_holds : gate_readInvitations_2_asks_e.
Proof. unfold gate_readInvitations_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_readInvitations_2_asks_e_holds.

Theorem gate_makeAgent_known_e_holds : gate_makeAgent_known_e.
Proof. unfold gate_makeAgent_known_e. ends_proof_e. Qed.
Print Assumptions gate_makeAgent_known_e_holds.

Theorem gate_makeAgent_1_ends_e_holds : gate_makeAgent_1_ends_e.
Proof. unfold gate_makeAgent_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_makeAgent_1_ends_e_holds.

Theorem gate_makeAgent_1_first_e_holds : gate_makeAgent_1_first_e.
Proof. unfold gate_makeAgent_1_first_e. first_proof_e. Qed.
Print Assumptions gate_makeAgent_1_first_e_holds.

Theorem gate_makeAgent_1_denies_e_holds : gate_makeAgent_1_denies_e.
Proof. unfold gate_makeAgent_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_makeAgent_1_denies_e_holds.

Theorem gate_makeAgent_1_made_e_holds : gate_makeAgent_1_made_e.
Proof. unfold gate_makeAgent_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_makeAgent_1_made_e_holds.

Theorem gate_makeAgent_1_goes_e_holds : gate_makeAgent_1_goes_e.
Proof. unfold gate_makeAgent_1_goes_e. go_on_e false ["valid"; "x"]. Qed.
Print Assumptions gate_makeAgent_1_goes_e_holds.

Theorem gate_revokeAgentKey_known_e_holds : gate_revokeAgentKey_known_e.
Proof. unfold gate_revokeAgentKey_known_e. ends_proof_e. Qed.
Print Assumptions gate_revokeAgentKey_known_e_holds.

Theorem gate_revokeAgentKey_1_ends_e_holds : gate_revokeAgentKey_1_ends_e.
Proof. unfold gate_revokeAgentKey_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_revokeAgentKey_1_ends_e_holds.

Theorem gate_revokeAgentKey_1_first_e_holds : gate_revokeAgentKey_1_first_e.
Proof. unfold gate_revokeAgentKey_1_first_e. first_proof_e. Qed.
Print Assumptions gate_revokeAgentKey_1_first_e_holds.

Theorem gate_revokeAgentKey_1_denies_e_holds : gate_revokeAgentKey_1_denies_e.
Proof. unfold gate_revokeAgentKey_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_revokeAgentKey_1_denies_e_holds.

Theorem gate_revokeAgentKey_1_made_e_holds : gate_revokeAgentKey_1_made_e.
Proof. unfold gate_revokeAgentKey_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_revokeAgentKey_1_made_e_holds.

Theorem gate_revokeAgentKey_1_goes_e_holds : gate_revokeAgentKey_1_goes_e.
Proof. unfold gate_revokeAgentKey_1_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_revokeAgentKey_1_goes_e_holds.

Theorem gate_revokeAgentKey_2_ends_e_holds : gate_revokeAgentKey_2_ends_e.
Proof. unfold gate_revokeAgentKey_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_revokeAgentKey_2_ends_e_holds.

Theorem gate_revokeAgentKey_2_first_e_holds : gate_revokeAgentKey_2_first_e.
Proof. unfold gate_revokeAgentKey_2_first_e. first_proof_e. Qed.
Print Assumptions gate_revokeAgentKey_2_first_e_holds.

Theorem gate_revokeAgentKey_2_denies_e_holds : gate_revokeAgentKey_2_denies_e.
Proof. unfold gate_revokeAgentKey_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_revokeAgentKey_2_denies_e_holds.

Theorem gate_revokeAgentKey_2_made_e_holds : gate_revokeAgentKey_2_made_e.
Proof. unfold gate_revokeAgentKey_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_revokeAgentKey_2_made_e_holds.

Theorem gate_revokeAgentKey_2_goes_e_holds : gate_revokeAgentKey_2_goes_e.
Proof. unfold gate_revokeAgentKey_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_revokeAgentKey_2_goes_e_holds.

Theorem gate_revokeAgentKey_2_asks_e_holds : gate_revokeAgentKey_2_asks_e.
Proof. unfold gate_revokeAgentKey_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_revokeAgentKey_2_asks_e_holds.

Theorem gate_addAgent_known_e_holds : gate_addAgent_known_e.
Proof. unfold gate_addAgent_known_e. ends_proof_e. Qed.
Print Assumptions gate_addAgent_known_e_holds.

Theorem gate_addAgent_1_ends_e_holds : gate_addAgent_1_ends_e.
Proof. unfold gate_addAgent_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_addAgent_1_ends_e_holds.

Theorem gate_addAgent_1_first_e_holds : gate_addAgent_1_first_e.
Proof. unfold gate_addAgent_1_first_e. first_proof_e. Qed.
Print Assumptions gate_addAgent_1_first_e_holds.

Theorem gate_addAgent_1_denies_e_holds : gate_addAgent_1_denies_e.
Proof. unfold gate_addAgent_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_addAgent_1_denies_e_holds.

Theorem gate_addAgent_1_made_e_holds : gate_addAgent_1_made_e.
Proof. unfold gate_addAgent_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_addAgent_1_made_e_holds.

Theorem gate_addAgent_1_goes_e_holds : gate_addAgent_1_goes_e.
Proof. unfold gate_addAgent_1_goes_e. go_on_e false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_addAgent_1_goes_e_holds.

Theorem gate_addAgent_2_ends_e_holds : gate_addAgent_2_ends_e.
Proof. unfold gate_addAgent_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_addAgent_2_ends_e_holds.

Theorem gate_addAgent_2_first_e_holds : gate_addAgent_2_first_e.
Proof. unfold gate_addAgent_2_first_e. first_proof_e. Qed.
Print Assumptions gate_addAgent_2_first_e_holds.

Theorem gate_addAgent_2_denies_e_holds : gate_addAgent_2_denies_e.
Proof. unfold gate_addAgent_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_addAgent_2_denies_e_holds.

Theorem gate_addAgent_2_made_e_holds : gate_addAgent_2_made_e.
Proof. unfold gate_addAgent_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_addAgent_2_made_e_holds.

Theorem gate_addAgent_2_goes_e_holds : gate_addAgent_2_goes_e.
Proof. unfold gate_addAgent_2_goes_e. go_on_e false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_addAgent_2_goes_e_holds.

Theorem gate_addAgent_2_asks_e_holds : gate_addAgent_2_asks_e.
Proof. unfold gate_addAgent_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_addAgent_2_asks_e_holds.

Theorem gate_addAgent_3_ends_e_holds : gate_addAgent_3_ends_e.
Proof. unfold gate_addAgent_3_ends_e. ends_proof_e. Qed.
Print Assumptions gate_addAgent_3_ends_e_holds.

Theorem gate_addAgent_3_first_e_holds : gate_addAgent_3_first_e.
Proof. unfold gate_addAgent_3_first_e. first_proof_e. Qed.
Print Assumptions gate_addAgent_3_first_e_holds.

Theorem gate_addAgent_3_denies_e_holds : gate_addAgent_3_denies_e.
Proof. unfold gate_addAgent_3_denies_e. denies_proof_e. Qed.
Print Assumptions gate_addAgent_3_denies_e_holds.

Theorem gate_addAgent_3_made_e_holds : gate_addAgent_3_made_e.
Proof. unfold gate_addAgent_3_made_e. made_check_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_addAgent_3_made_e_holds.

Theorem gate_addAgent_3_goes_e_holds : gate_addAgent_3_goes_e.
Proof. unfold gate_addAgent_3_goes_e. go_on_e false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_addAgent_3_goes_e_holds.

Theorem gate_addAgent_3_asks_e_holds : gate_addAgent_3_asks_e.
Proof. unfold gate_addAgent_3_asks_e. asks_proof_e. Qed.
Print Assumptions gate_addAgent_3_asks_e_holds.

Theorem gate_removeAgent_known_e_holds : gate_removeAgent_known_e.
Proof. unfold gate_removeAgent_known_e. ends_proof_e. Qed.
Print Assumptions gate_removeAgent_known_e_holds.

Theorem gate_removeAgent_1_ends_e_holds : gate_removeAgent_1_ends_e.
Proof. unfold gate_removeAgent_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_removeAgent_1_ends_e_holds.

Theorem gate_removeAgent_1_first_e_holds : gate_removeAgent_1_first_e.
Proof. unfold gate_removeAgent_1_first_e. first_proof_e. Qed.
Print Assumptions gate_removeAgent_1_first_e_holds.

Theorem gate_removeAgent_1_denies_e_holds : gate_removeAgent_1_denies_e.
Proof. unfold gate_removeAgent_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_removeAgent_1_denies_e_holds.

Theorem gate_removeAgent_1_made_e_holds : gate_removeAgent_1_made_e.
Proof. unfold gate_removeAgent_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_removeAgent_1_made_e_holds.

Theorem gate_removeAgent_1_goes_e_holds : gate_removeAgent_1_goes_e.
Proof. unfold gate_removeAgent_1_goes_e. go_on_e false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_removeAgent_1_goes_e_holds.

Theorem gate_removeAgent_2_ends_e_holds : gate_removeAgent_2_ends_e.
Proof. unfold gate_removeAgent_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_removeAgent_2_ends_e_holds.

Theorem gate_removeAgent_2_first_e_holds : gate_removeAgent_2_first_e.
Proof. unfold gate_removeAgent_2_first_e. first_proof_e. Qed.
Print Assumptions gate_removeAgent_2_first_e_holds.

Theorem gate_removeAgent_2_denies_e_holds : gate_removeAgent_2_denies_e.
Proof. unfold gate_removeAgent_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_removeAgent_2_denies_e_holds.

Theorem gate_removeAgent_2_made_e_holds : gate_removeAgent_2_made_e.
Proof. unfold gate_removeAgent_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_removeAgent_2_made_e_holds.

Theorem gate_removeAgent_2_goes_e_holds : gate_removeAgent_2_goes_e.
Proof. unfold gate_removeAgent_2_goes_e. go_on_e false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_removeAgent_2_goes_e_holds.

Theorem gate_removeAgent_2_asks_e_holds : gate_removeAgent_2_asks_e.
Proof. unfold gate_removeAgent_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_removeAgent_2_asks_e_holds.

Theorem gate_removeAgent_3_ends_e_holds : gate_removeAgent_3_ends_e.
Proof. unfold gate_removeAgent_3_ends_e. ends_proof_e. Qed.
Print Assumptions gate_removeAgent_3_ends_e_holds.

Theorem gate_removeAgent_3_first_e_holds : gate_removeAgent_3_first_e.
Proof. unfold gate_removeAgent_3_first_e. first_proof_e. Qed.
Print Assumptions gate_removeAgent_3_first_e_holds.

Theorem gate_removeAgent_3_denies_e_holds : gate_removeAgent_3_denies_e.
Proof. unfold gate_removeAgent_3_denies_e. denies_proof_e. Qed.
Print Assumptions gate_removeAgent_3_denies_e_holds.

Theorem gate_removeAgent_3_made_e_holds : gate_removeAgent_3_made_e.
Proof. unfold gate_removeAgent_3_made_e. made_check_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_removeAgent_3_made_e_holds.

Theorem gate_removeAgent_3_goes_e_holds : gate_removeAgent_3_goes_e.
Proof. unfold gate_removeAgent_3_goes_e. go_on_e false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_removeAgent_3_goes_e_holds.

Theorem gate_removeAgent_3_asks_e_holds : gate_removeAgent_3_asks_e.
Proof. unfold gate_removeAgent_3_asks_e. asks_proof_e. Qed.
Print Assumptions gate_removeAgent_3_asks_e_holds.

Theorem gate_leaveList_known_e_holds : gate_leaveList_known_e.
Proof. unfold gate_leaveList_known_e. ends_proof_e. Qed.
Print Assumptions gate_leaveList_known_e_holds.

Theorem gate_leaveList_1_ends_e_holds : gate_leaveList_1_ends_e.
Proof. unfold gate_leaveList_1_ends_e. ends_proof_e. Qed.
Print Assumptions gate_leaveList_1_ends_e_holds.

Theorem gate_leaveList_1_first_e_holds : gate_leaveList_1_first_e.
Proof. unfold gate_leaveList_1_first_e. first_proof_e. Qed.
Print Assumptions gate_leaveList_1_first_e_holds.

Theorem gate_leaveList_1_denies_e_holds : gate_leaveList_1_denies_e.
Proof. unfold gate_leaveList_1_denies_e. denies_proof_e. Qed.
Print Assumptions gate_leaveList_1_denies_e_holds.

Theorem gate_leaveList_1_made_e_holds : gate_leaveList_1_made_e.
Proof. unfold gate_leaveList_1_made_e. made_check_e false ["valid"]. Qed.
Print Assumptions gate_leaveList_1_made_e_holds.

Theorem gate_leaveList_1_goes_e_holds : gate_leaveList_1_goes_e.
Proof. unfold gate_leaveList_1_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_leaveList_1_goes_e_holds.

Theorem gate_leaveList_2_ends_e_holds : gate_leaveList_2_ends_e.
Proof. unfold gate_leaveList_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_leaveList_2_ends_e_holds.

Theorem gate_leaveList_2_first_e_holds : gate_leaveList_2_first_e.
Proof. unfold gate_leaveList_2_first_e. first_proof_e. Qed.
Print Assumptions gate_leaveList_2_first_e_holds.

Theorem gate_leaveList_2_denies_e_holds : gate_leaveList_2_denies_e.
Proof. unfold gate_leaveList_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_leaveList_2_denies_e_holds.

Theorem gate_leaveList_2_made_e_holds : gate_leaveList_2_made_e.
Proof. unfold gate_leaveList_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_leaveList_2_made_e_holds.

Theorem gate_leaveList_2_goes_e_holds : gate_leaveList_2_goes_e.
Proof. unfold gate_leaveList_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_leaveList_2_goes_e_holds.

Theorem gate_leaveList_2_asks_e_holds : gate_leaveList_2_asks_e.
Proof. unfold gate_leaveList_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_leaveList_2_asks_e_holds.

Theorem gate_leaveList_5_ends_e_holds : gate_leaveList_5_ends_e.
Proof. unfold gate_leaveList_5_ends_e. ends_proof_e. Qed.
Print Assumptions gate_leaveList_5_ends_e_holds.

Theorem gate_leaveList_5_denies_e_holds : gate_leaveList_5_denies_e.
Proof. unfold gate_leaveList_5_denies_e. denies_proof_e. Qed.
Print Assumptions gate_leaveList_5_denies_e_holds.

Theorem gate_leaveList_5_made_e_holds : gate_leaveList_5_made_e.
Proof. unfold gate_leaveList_5_made_e. made_check_e false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions gate_leaveList_5_made_e_holds.

Theorem gate_leaveList_5_goes_e_holds : gate_leaveList_5_goes_e.
Proof. unfold gate_leaveList_5_goes_e. go_on_e false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions gate_leaveList_5_goes_e_holds.

