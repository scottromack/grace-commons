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
Proof. unfold gate_renameList_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_renameList_1_goes_e_holds.

Theorem gate_renameList_1_asks_e_holds : gate_renameList_1_asks_e.
Proof. unfold gate_renameList_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_renameList_1_asks_e_holds.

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
Proof. unfold gate_deleteList_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_deleteList_1_goes_e_holds.

Theorem gate_deleteList_1_asks_e_holds : gate_deleteList_1_asks_e.
Proof. unfold gate_deleteList_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_deleteList_1_asks_e_holds.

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
Proof. unfold gate_addTask_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_addTask_1_goes_e_holds.

Theorem gate_addTask_1_asks_e_holds : gate_addTask_1_asks_e.
Proof. unfold gate_addTask_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_addTask_1_asks_e_holds.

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
Proof. unfold gate_editTask_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_editTask_1_goes_e_holds.

Theorem gate_editTask_1_asks_e_holds : gate_editTask_1_asks_e.
Proof. unfold gate_editTask_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_editTask_1_asks_e_holds.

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
Proof. unfold gate_moveTask_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_moveTask_1_goes_e_holds.

Theorem gate_moveTask_1_asks_e_holds : gate_moveTask_1_asks_e.
Proof. unfold gate_moveTask_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_moveTask_1_asks_e_holds.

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
Proof. unfold gate_deleteTask_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_deleteTask_1_goes_e_holds.

Theorem gate_deleteTask_1_asks_e_holds : gate_deleteTask_1_asks_e.
Proof. unfold gate_deleteTask_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_deleteTask_1_asks_e_holds.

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
Proof. unfold gate_restoreTask_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_restoreTask_1_goes_e_holds.

Theorem gate_restoreTask_1_asks_e_holds : gate_restoreTask_1_asks_e.
Proof. unfold gate_restoreTask_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_restoreTask_1_asks_e_holds.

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
Proof. unfold gate_moveToList_1_goes_e. go_on_e true ["valid"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_moveToList_1_goes_e_holds.

Theorem gate_moveToList_1_asks_e_holds : gate_moveToList_1_asks_e.
Proof. unfold gate_moveToList_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_moveToList_1_asks_e_holds.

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
Proof. unfold gate_moveToList_2_made_e. made_check_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_moveToList_2_made_e_holds.

Theorem gate_moveToList_2_goes_e_holds : gate_moveToList_2_goes_e.
Proof. unfold gate_moveToList_2_goes_e. go_on_e true ["valid"; "permitted"; "permitted"]. Qed.
Print Assumptions gate_moveToList_2_goes_e_holds.

Theorem gate_moveToList_2_asks_e_holds : gate_moveToList_2_asks_e.
Proof. unfold gate_moveToList_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_moveToList_2_asks_e_holds.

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
Proof. unfold gate_setDueDate_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_setDueDate_1_goes_e_holds.

Theorem gate_setDueDate_1_asks_e_holds : gate_setDueDate_1_asks_e.
Proof. unfold gate_setDueDate_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_setDueDate_1_asks_e_holds.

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
Proof. unfold gate_clearDueDate_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_clearDueDate_1_goes_e_holds.

Theorem gate_clearDueDate_1_asks_e_holds : gate_clearDueDate_1_asks_e.
Proof. unfold gate_clearDueDate_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_clearDueDate_1_asks_e_holds.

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
Proof. unfold gate_reassign_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_reassign_1_goes_e_holds.

Theorem gate_reassign_1_asks_e_holds : gate_reassign_1_asks_e.
Proof. unfold gate_reassign_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_reassign_1_asks_e_holds.

Theorem gate_reassign_6_ends_e_holds : gate_reassign_6_ends_e.
Proof. unfold gate_reassign_6_ends_e. ends_proof_e. Qed.
Print Assumptions gate_reassign_6_ends_e_holds.

Theorem gate_reassign_6_denies_e_holds : gate_reassign_6_denies_e.
Proof. unfold gate_reassign_6_denies_e. denies_proof_e. Qed.
Print Assumptions gate_reassign_6_denies_e_holds.

Theorem gate_reassign_6_made_e_holds : gate_reassign_6_made_e.
Proof. unfold gate_reassign_6_made_e. made_check_e false ["valid"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions gate_reassign_6_made_e_holds.

Theorem gate_reassign_6_goes_e_holds : gate_reassign_6_goes_e.
Proof. unfold gate_reassign_6_goes_e. go_on_e false ["valid"; "permitted"; "x"; "x"; "x"; "x"; "permitted"]. Qed.
Print Assumptions gate_reassign_6_goes_e_holds.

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

Theorem gate_invite_2_ends_e_holds : gate_invite_2_ends_e.
Proof. unfold gate_invite_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_invite_2_ends_e_holds.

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

Theorem gate_cancelInvitation_2_ends_e_holds : gate_cancelInvitation_2_ends_e.
Proof. unfold gate_cancelInvitation_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_cancelInvitation_2_ends_e_holds.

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
Proof. unfold gate_readInvitations_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_readInvitations_1_goes_e_holds.

Theorem gate_readInvitations_1_asks_e_holds : gate_readInvitations_1_asks_e.
Proof. unfold gate_readInvitations_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_readInvitations_1_asks_e_holds.

Theorem gate_revokeAgentKey_known_e_holds : gate_revokeAgentKey_known_e.
Proof. unfold gate_revokeAgentKey_known_e. ends_proof_e. Qed.
Print Assumptions gate_revokeAgentKey_known_e_holds.

Theorem gate_revokeAgentKey_2_ends_e_holds : gate_revokeAgentKey_2_ends_e.
Proof. unfold gate_revokeAgentKey_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_revokeAgentKey_2_ends_e_holds.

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

Theorem gate_addAgent_2_ends_e_holds : gate_addAgent_2_ends_e.
Proof. unfold gate_addAgent_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_addAgent_2_ends_e_holds.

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

Theorem gate_removeAgent_2_ends_e_holds : gate_removeAgent_2_ends_e.
Proof. unfold gate_removeAgent_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_removeAgent_2_ends_e_holds.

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
Proof. unfold gate_leaveList_1_goes_e. go_on_e false ["valid"; "permitted"]. Qed.
Print Assumptions gate_leaveList_1_goes_e_holds.

Theorem gate_leaveList_1_asks_e_holds : gate_leaveList_1_asks_e.
Proof. unfold gate_leaveList_1_asks_e. asks_proof_e. Qed.
Print Assumptions gate_leaveList_1_asks_e_holds.

Theorem gate_leaveList_4_ends_e_holds : gate_leaveList_4_ends_e.
Proof. unfold gate_leaveList_4_ends_e. ends_proof_e. Qed.
Print Assumptions gate_leaveList_4_ends_e_holds.

Theorem gate_leaveList_4_denies_e_holds : gate_leaveList_4_denies_e.
Proof. unfold gate_leaveList_4_denies_e. denies_proof_e. Qed.
Print Assumptions gate_leaveList_4_denies_e_holds.

Theorem gate_leaveList_4_made_e_holds : gate_leaveList_4_made_e.
Proof. unfold gate_leaveList_4_made_e. made_check_e false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions gate_leaveList_4_made_e_holds.

Theorem gate_leaveList_4_goes_e_holds : gate_leaveList_4_goes_e.
Proof. unfold gate_leaveList_4_goes_e. go_on_e false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions gate_leaveList_4_goes_e_holds.

Theorem gate_removePerson_known_e_holds : gate_removePerson_known_e.
Proof. unfold gate_removePerson_known_e. ends_proof_e. Qed.
Print Assumptions gate_removePerson_known_e_holds.

Theorem gate_removePerson_2_ends_e_holds : gate_removePerson_2_ends_e.
Proof. unfold gate_removePerson_2_ends_e. ends_proof_e. Qed.
Print Assumptions gate_removePerson_2_ends_e_holds.

Theorem gate_removePerson_2_denies_e_holds : gate_removePerson_2_denies_e.
Proof. unfold gate_removePerson_2_denies_e. denies_proof_e. Qed.
Print Assumptions gate_removePerson_2_denies_e_holds.

Theorem gate_removePerson_2_made_e_holds : gate_removePerson_2_made_e.
Proof. unfold gate_removePerson_2_made_e. made_check_e false ["valid"; "x"]. Qed.
Print Assumptions gate_removePerson_2_made_e_holds.

Theorem gate_removePerson_2_goes_e_holds : gate_removePerson_2_goes_e.
Proof. unfold gate_removePerson_2_goes_e. go_on_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions gate_removePerson_2_goes_e_holds.

Theorem gate_removePerson_2_asks_e_holds : gate_removePerson_2_asks_e.
Proof. unfold gate_removePerson_2_asks_e. asks_proof_e. Qed.
Print Assumptions gate_removePerson_2_asks_e_holds.

Theorem gate_removePerson_6_ends_e_holds : gate_removePerson_6_ends_e.
Proof. unfold gate_removePerson_6_ends_e. ends_proof_e. Qed.
Print Assumptions gate_removePerson_6_ends_e_holds.

Theorem gate_removePerson_6_denies_e_holds : gate_removePerson_6_denies_e.
Proof. unfold gate_removePerson_6_denies_e. denies_proof_e. Qed.
Print Assumptions gate_removePerson_6_denies_e_holds.

Theorem gate_removePerson_6_made_e_holds : gate_removePerson_6_made_e.
Proof. unfold gate_removePerson_6_made_e. made_check_e false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions gate_removePerson_6_made_e_holds.

Theorem gate_removePerson_6_goes_e_holds : gate_removePerson_6_goes_e.
Proof. unfold gate_removePerson_6_goes_e. go_on_e false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions gate_removePerson_6_goes_e_holds.

