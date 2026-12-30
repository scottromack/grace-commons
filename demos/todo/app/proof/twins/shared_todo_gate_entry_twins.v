(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_runner grace.shared_todo_service key_form gate_form gate_witness gate_entries_form entries_witness grace.shared_todo_twins shared_todo_gate_entry_twin_statements.
Import ListNotations. Open Scope string_scope.

Theorem twin_gate_renameList_1_unread_e_false : ~ twin_gate_renameList_1_unread_e.
Proof. unfold twin_gate_renameList_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_renameList_1_unread_e_false.

Theorem twin_gate_renameList_1_dropped_e_false : ~ twin_gate_renameList_1_dropped_e.
Proof. unfold twin_gate_renameList_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_renameList_1_dropped_e_false.

Theorem twin_gate_renameList_1_ahead_e_false : ~ twin_gate_renameList_1_ahead_e.
Proof. unfold twin_gate_renameList_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_renameList_1_ahead_e_false.

Theorem twin_gate_renameList_2_unread_e_false : ~ twin_gate_renameList_2_unread_e.
Proof. unfold twin_gate_renameList_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_renameList_2_unread_e_false.

Theorem twin_gate_renameList_2_dropped_e_false : ~ twin_gate_renameList_2_dropped_e.
Proof. unfold twin_gate_renameList_2_dropped_e. refute_asks_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_renameList_2_dropped_e_false.

Theorem twin_gate_renameList_2_ahead_e_false : ~ twin_gate_renameList_2_ahead_e.
Proof. unfold twin_gate_renameList_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_renameList_2_ahead_e_false.

Theorem twin_gate_renameList_2_subject_e_false : ~ twin_gate_renameList_2_subject_e.
Proof. unfold twin_gate_renameList_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_renameList_2_subject_e_false.

Theorem twin_gate_renameList_2_scope_e_false : ~ twin_gate_renameList_2_scope_e.
Proof. unfold twin_gate_renameList_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_renameList_2_scope_e_false.

Theorem twin_gate_deleteList_1_unread_e_false : ~ twin_gate_deleteList_1_unread_e.
Proof. unfold twin_gate_deleteList_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_deleteList_1_unread_e_false.

Theorem twin_gate_deleteList_1_dropped_e_false : ~ twin_gate_deleteList_1_dropped_e.
Proof. unfold twin_gate_deleteList_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_deleteList_1_dropped_e_false.

Theorem twin_gate_deleteList_1_ahead_e_false : ~ twin_gate_deleteList_1_ahead_e.
Proof. unfold twin_gate_deleteList_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_deleteList_1_ahead_e_false.

Theorem twin_gate_deleteList_2_unread_e_false : ~ twin_gate_deleteList_2_unread_e.
Proof. unfold twin_gate_deleteList_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_deleteList_2_unread_e_false.

Theorem twin_gate_deleteList_2_dropped_e_false : ~ twin_gate_deleteList_2_dropped_e.
Proof. unfold twin_gate_deleteList_2_dropped_e. refute_asks_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_deleteList_2_dropped_e_false.

Theorem twin_gate_deleteList_2_ahead_e_false : ~ twin_gate_deleteList_2_ahead_e.
Proof. unfold twin_gate_deleteList_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_deleteList_2_ahead_e_false.

Theorem twin_gate_deleteList_2_subject_e_false : ~ twin_gate_deleteList_2_subject_e.
Proof. unfold twin_gate_deleteList_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_deleteList_2_subject_e_false.

Theorem twin_gate_deleteList_2_scope_e_false : ~ twin_gate_deleteList_2_scope_e.
Proof. unfold twin_gate_deleteList_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_deleteList_2_scope_e_false.

Theorem twin_gate_addTask_1_unread_e_false : ~ twin_gate_addTask_1_unread_e.
Proof. unfold twin_gate_addTask_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_addTask_1_unread_e_false.

Theorem twin_gate_addTask_1_dropped_e_false : ~ twin_gate_addTask_1_dropped_e.
Proof. unfold twin_gate_addTask_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_addTask_1_dropped_e_false.

Theorem twin_gate_addTask_1_ahead_e_false : ~ twin_gate_addTask_1_ahead_e.
Proof. unfold twin_gate_addTask_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_addTask_1_ahead_e_false.

Theorem twin_gate_addTask_2_unread_e_false : ~ twin_gate_addTask_2_unread_e.
Proof. unfold twin_gate_addTask_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_addTask_2_unread_e_false.

Theorem twin_gate_addTask_2_dropped_e_false : ~ twin_gate_addTask_2_dropped_e.
Proof. unfold twin_gate_addTask_2_dropped_e. refute_asks_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_addTask_2_dropped_e_false.

Theorem twin_gate_addTask_2_ahead_e_false : ~ twin_gate_addTask_2_ahead_e.
Proof. unfold twin_gate_addTask_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_addTask_2_ahead_e_false.

Theorem twin_gate_addTask_2_subject_e_false : ~ twin_gate_addTask_2_subject_e.
Proof. unfold twin_gate_addTask_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_addTask_2_subject_e_false.

Theorem twin_gate_addTask_2_scope_e_false : ~ twin_gate_addTask_2_scope_e.
Proof. unfold twin_gate_addTask_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_addTask_2_scope_e_false.

Theorem twin_gate_editTask_1_unread_e_false : ~ twin_gate_editTask_1_unread_e.
Proof. unfold twin_gate_editTask_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_editTask_1_unread_e_false.

Theorem twin_gate_editTask_1_dropped_e_false : ~ twin_gate_editTask_1_dropped_e.
Proof. unfold twin_gate_editTask_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_editTask_1_dropped_e_false.

Theorem twin_gate_editTask_1_ahead_e_false : ~ twin_gate_editTask_1_ahead_e.
Proof. unfold twin_gate_editTask_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_editTask_1_ahead_e_false.

Theorem twin_gate_editTask_2_unread_e_false : ~ twin_gate_editTask_2_unread_e.
Proof. unfold twin_gate_editTask_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_editTask_2_unread_e_false.

Theorem twin_gate_editTask_2_dropped_e_false : ~ twin_gate_editTask_2_dropped_e.
Proof. unfold twin_gate_editTask_2_dropped_e. refute_asks_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_editTask_2_dropped_e_false.

Theorem twin_gate_editTask_2_ahead_e_false : ~ twin_gate_editTask_2_ahead_e.
Proof. unfold twin_gate_editTask_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_editTask_2_ahead_e_false.

Theorem twin_gate_editTask_2_subject_e_false : ~ twin_gate_editTask_2_subject_e.
Proof. unfold twin_gate_editTask_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_editTask_2_subject_e_false.

Theorem twin_gate_editTask_2_scope_e_false : ~ twin_gate_editTask_2_scope_e.
Proof. unfold twin_gate_editTask_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_editTask_2_scope_e_false.

Theorem twin_gate_moveTask_1_unread_e_false : ~ twin_gate_moveTask_1_unread_e.
Proof. unfold twin_gate_moveTask_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_moveTask_1_unread_e_false.

Theorem twin_gate_moveTask_1_dropped_e_false : ~ twin_gate_moveTask_1_dropped_e.
Proof. unfold twin_gate_moveTask_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_moveTask_1_dropped_e_false.

Theorem twin_gate_moveTask_1_ahead_e_false : ~ twin_gate_moveTask_1_ahead_e.
Proof. unfold twin_gate_moveTask_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_moveTask_1_ahead_e_false.

Theorem twin_gate_moveTask_2_unread_e_false : ~ twin_gate_moveTask_2_unread_e.
Proof. unfold twin_gate_moveTask_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_moveTask_2_unread_e_false.

Theorem twin_gate_moveTask_2_dropped_e_false : ~ twin_gate_moveTask_2_dropped_e.
Proof. unfold twin_gate_moveTask_2_dropped_e. refute_asks_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_moveTask_2_dropped_e_false.

Theorem twin_gate_moveTask_2_ahead_e_false : ~ twin_gate_moveTask_2_ahead_e.
Proof. unfold twin_gate_moveTask_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_moveTask_2_ahead_e_false.

Theorem twin_gate_moveTask_2_subject_e_false : ~ twin_gate_moveTask_2_subject_e.
Proof. unfold twin_gate_moveTask_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_moveTask_2_subject_e_false.

Theorem twin_gate_moveTask_2_scope_e_false : ~ twin_gate_moveTask_2_scope_e.
Proof. unfold twin_gate_moveTask_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_moveTask_2_scope_e_false.

Theorem twin_gate_deleteTask_1_unread_e_false : ~ twin_gate_deleteTask_1_unread_e.
Proof. unfold twin_gate_deleteTask_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_deleteTask_1_unread_e_false.

Theorem twin_gate_deleteTask_1_dropped_e_false : ~ twin_gate_deleteTask_1_dropped_e.
Proof. unfold twin_gate_deleteTask_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_deleteTask_1_dropped_e_false.

Theorem twin_gate_deleteTask_1_ahead_e_false : ~ twin_gate_deleteTask_1_ahead_e.
Proof. unfold twin_gate_deleteTask_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_deleteTask_1_ahead_e_false.

Theorem twin_gate_deleteTask_2_unread_e_false : ~ twin_gate_deleteTask_2_unread_e.
Proof. unfold twin_gate_deleteTask_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_deleteTask_2_unread_e_false.

Theorem twin_gate_deleteTask_2_dropped_e_false : ~ twin_gate_deleteTask_2_dropped_e.
Proof. unfold twin_gate_deleteTask_2_dropped_e. refute_asks_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_deleteTask_2_dropped_e_false.

Theorem twin_gate_deleteTask_2_ahead_e_false : ~ twin_gate_deleteTask_2_ahead_e.
Proof. unfold twin_gate_deleteTask_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_deleteTask_2_ahead_e_false.

Theorem twin_gate_deleteTask_2_subject_e_false : ~ twin_gate_deleteTask_2_subject_e.
Proof. unfold twin_gate_deleteTask_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_deleteTask_2_subject_e_false.

Theorem twin_gate_deleteTask_2_scope_e_false : ~ twin_gate_deleteTask_2_scope_e.
Proof. unfold twin_gate_deleteTask_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_deleteTask_2_scope_e_false.

Theorem twin_gate_restoreTask_1_unread_e_false : ~ twin_gate_restoreTask_1_unread_e.
Proof. unfold twin_gate_restoreTask_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_restoreTask_1_unread_e_false.

Theorem twin_gate_restoreTask_1_dropped_e_false : ~ twin_gate_restoreTask_1_dropped_e.
Proof. unfold twin_gate_restoreTask_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_restoreTask_1_dropped_e_false.

Theorem twin_gate_restoreTask_1_ahead_e_false : ~ twin_gate_restoreTask_1_ahead_e.
Proof. unfold twin_gate_restoreTask_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_restoreTask_1_ahead_e_false.

Theorem twin_gate_restoreTask_2_unread_e_false : ~ twin_gate_restoreTask_2_unread_e.
Proof. unfold twin_gate_restoreTask_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_restoreTask_2_unread_e_false.

Theorem twin_gate_restoreTask_2_dropped_e_false : ~ twin_gate_restoreTask_2_dropped_e.
Proof. unfold twin_gate_restoreTask_2_dropped_e. refute_asks_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_restoreTask_2_dropped_e_false.

Theorem twin_gate_restoreTask_2_ahead_e_false : ~ twin_gate_restoreTask_2_ahead_e.
Proof. unfold twin_gate_restoreTask_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_restoreTask_2_ahead_e_false.

Theorem twin_gate_restoreTask_2_subject_e_false : ~ twin_gate_restoreTask_2_subject_e.
Proof. unfold twin_gate_restoreTask_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_restoreTask_2_subject_e_false.

Theorem twin_gate_restoreTask_2_scope_e_false : ~ twin_gate_restoreTask_2_scope_e.
Proof. unfold twin_gate_restoreTask_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_restoreTask_2_scope_e_false.

Theorem twin_gate_moveToList_1_unread_e_false : ~ twin_gate_moveToList_1_unread_e.
Proof. unfold twin_gate_moveToList_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_moveToList_1_unread_e_false.

Theorem twin_gate_moveToList_1_dropped_e_false : ~ twin_gate_moveToList_1_dropped_e.
Proof. unfold twin_gate_moveToList_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_moveToList_1_dropped_e_false.

Theorem twin_gate_moveToList_1_ahead_e_false : ~ twin_gate_moveToList_1_ahead_e.
Proof. unfold twin_gate_moveToList_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_moveToList_1_ahead_e_false.

Theorem twin_gate_moveToList_2_unread_e_false : ~ twin_gate_moveToList_2_unread_e.
Proof. unfold twin_gate_moveToList_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_moveToList_2_unread_e_false.

Theorem twin_gate_moveToList_2_dropped_e_false : ~ twin_gate_moveToList_2_dropped_e.
Proof. unfold twin_gate_moveToList_2_dropped_e. refute_asks_e true ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_moveToList_2_dropped_e_false.

Theorem twin_gate_moveToList_2_ahead_e_false : ~ twin_gate_moveToList_2_ahead_e.
Proof. unfold twin_gate_moveToList_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_moveToList_2_ahead_e_false.

Theorem twin_gate_moveToList_2_subject_e_false : ~ twin_gate_moveToList_2_subject_e.
Proof. unfold twin_gate_moveToList_2_subject_e. refute_asks_e true ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_gate_moveToList_2_subject_e_false.

Theorem twin_gate_moveToList_2_scope_e_false : ~ twin_gate_moveToList_2_scope_e.
Proof. unfold twin_gate_moveToList_2_scope_e. refute_asks_e true ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_gate_moveToList_2_scope_e_false.

Theorem twin_gate_moveToList_3_unread_e_false : ~ twin_gate_moveToList_3_unread_e.
Proof. unfold twin_gate_moveToList_3_unread_e. refute_ends_e true ["valid"; "x"; "permitted"; "denied"]. Qed.
Print Assumptions twin_gate_moveToList_3_unread_e_false.

Theorem twin_gate_moveToList_3_dropped_e_false : ~ twin_gate_moveToList_3_dropped_e.
Proof. unfold twin_gate_moveToList_3_dropped_e. refute_asks_e true ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_moveToList_3_dropped_e_false.

Theorem twin_gate_moveToList_3_ahead_e_false : ~ twin_gate_moveToList_3_ahead_e.
Proof. unfold twin_gate_moveToList_3_ahead_e. refute_first_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_moveToList_3_ahead_e_false.

Theorem twin_gate_moveToList_3_subject_e_false : ~ twin_gate_moveToList_3_subject_e.
Proof. unfold twin_gate_moveToList_3_subject_e. refute_asks_e true ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_gate_moveToList_3_subject_e_false.

Theorem twin_gate_moveToList_3_scope_e_false : ~ twin_gate_moveToList_3_scope_e.
Proof. unfold twin_gate_moveToList_3_scope_e. refute_asks_e true ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_gate_moveToList_3_scope_e_false.

Theorem twin_gate_moveToList_3_twice_e_false : ~ twin_gate_moveToList_3_twice_e.
Proof. unfold twin_gate_moveToList_3_twice_e. refute_asks_e true ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_moveToList_3_twice_e_false.

Theorem twin_gate_setDueDate_1_unread_e_false : ~ twin_gate_setDueDate_1_unread_e.
Proof. unfold twin_gate_setDueDate_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_setDueDate_1_unread_e_false.

Theorem twin_gate_setDueDate_1_dropped_e_false : ~ twin_gate_setDueDate_1_dropped_e.
Proof. unfold twin_gate_setDueDate_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_setDueDate_1_dropped_e_false.

Theorem twin_gate_setDueDate_1_ahead_e_false : ~ twin_gate_setDueDate_1_ahead_e.
Proof. unfold twin_gate_setDueDate_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_setDueDate_1_ahead_e_false.

Theorem twin_gate_setDueDate_2_unread_e_false : ~ twin_gate_setDueDate_2_unread_e.
Proof. unfold twin_gate_setDueDate_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_setDueDate_2_unread_e_false.

Theorem twin_gate_setDueDate_2_dropped_e_false : ~ twin_gate_setDueDate_2_dropped_e.
Proof. unfold twin_gate_setDueDate_2_dropped_e. refute_asks_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_setDueDate_2_dropped_e_false.

Theorem twin_gate_setDueDate_2_ahead_e_false : ~ twin_gate_setDueDate_2_ahead_e.
Proof. unfold twin_gate_setDueDate_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_setDueDate_2_ahead_e_false.

Theorem twin_gate_setDueDate_2_subject_e_false : ~ twin_gate_setDueDate_2_subject_e.
Proof. unfold twin_gate_setDueDate_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_setDueDate_2_subject_e_false.

Theorem twin_gate_setDueDate_2_scope_e_false : ~ twin_gate_setDueDate_2_scope_e.
Proof. unfold twin_gate_setDueDate_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_setDueDate_2_scope_e_false.

Theorem twin_gate_clearDueDate_1_unread_e_false : ~ twin_gate_clearDueDate_1_unread_e.
Proof. unfold twin_gate_clearDueDate_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_clearDueDate_1_unread_e_false.

Theorem twin_gate_clearDueDate_1_dropped_e_false : ~ twin_gate_clearDueDate_1_dropped_e.
Proof. unfold twin_gate_clearDueDate_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_clearDueDate_1_dropped_e_false.

Theorem twin_gate_clearDueDate_1_ahead_e_false : ~ twin_gate_clearDueDate_1_ahead_e.
Proof. unfold twin_gate_clearDueDate_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_clearDueDate_1_ahead_e_false.

Theorem twin_gate_clearDueDate_2_unread_e_false : ~ twin_gate_clearDueDate_2_unread_e.
Proof. unfold twin_gate_clearDueDate_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_clearDueDate_2_unread_e_false.

Theorem twin_gate_clearDueDate_2_dropped_e_false : ~ twin_gate_clearDueDate_2_dropped_e.
Proof. unfold twin_gate_clearDueDate_2_dropped_e. refute_asks_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_clearDueDate_2_dropped_e_false.

Theorem twin_gate_clearDueDate_2_ahead_e_false : ~ twin_gate_clearDueDate_2_ahead_e.
Proof. unfold twin_gate_clearDueDate_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_clearDueDate_2_ahead_e_false.

Theorem twin_gate_clearDueDate_2_subject_e_false : ~ twin_gate_clearDueDate_2_subject_e.
Proof. unfold twin_gate_clearDueDate_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_clearDueDate_2_subject_e_false.

Theorem twin_gate_clearDueDate_2_scope_e_false : ~ twin_gate_clearDueDate_2_scope_e.
Proof. unfold twin_gate_clearDueDate_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_clearDueDate_2_scope_e_false.

Theorem twin_gate_setReaction_1_unread_e_false : ~ twin_gate_setReaction_1_unread_e.
Proof. unfold twin_gate_setReaction_1_unread_e. refute_ends_e false ["valid"; "denied"]. Qed.
Print Assumptions twin_gate_setReaction_1_unread_e_false.

Theorem twin_gate_setReaction_1_dropped_e_false : ~ twin_gate_setReaction_1_dropped_e.
Proof. unfold twin_gate_setReaction_1_dropped_e. refute_asks_e false ["valid"]. Qed.
Print Assumptions twin_gate_setReaction_1_dropped_e_false.

Theorem twin_gate_setReaction_1_ahead_e_false : ~ twin_gate_setReaction_1_ahead_e.
Proof. unfold twin_gate_setReaction_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_setReaction_1_ahead_e_false.

Theorem twin_gate_setReaction_1_subject_e_false : ~ twin_gate_setReaction_1_subject_e.
Proof. unfold twin_gate_setReaction_1_subject_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_setReaction_1_subject_e_false.

Theorem twin_gate_setReaction_1_scope_e_false : ~ twin_gate_setReaction_1_scope_e.
Proof. unfold twin_gate_setReaction_1_scope_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_setReaction_1_scope_e_false.

Theorem twin_gate_replaceReaction_1_unread_e_false : ~ twin_gate_replaceReaction_1_unread_e.
Proof. unfold twin_gate_replaceReaction_1_unread_e. refute_ends_e false ["valid"; "denied"]. Qed.
Print Assumptions twin_gate_replaceReaction_1_unread_e_false.

Theorem twin_gate_replaceReaction_1_dropped_e_false : ~ twin_gate_replaceReaction_1_dropped_e.
Proof. unfold twin_gate_replaceReaction_1_dropped_e. refute_asks_e false ["valid"]. Qed.
Print Assumptions twin_gate_replaceReaction_1_dropped_e_false.

Theorem twin_gate_replaceReaction_1_ahead_e_false : ~ twin_gate_replaceReaction_1_ahead_e.
Proof. unfold twin_gate_replaceReaction_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_replaceReaction_1_ahead_e_false.

Theorem twin_gate_replaceReaction_1_subject_e_false : ~ twin_gate_replaceReaction_1_subject_e.
Proof. unfold twin_gate_replaceReaction_1_subject_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_replaceReaction_1_subject_e_false.

Theorem twin_gate_replaceReaction_1_scope_e_false : ~ twin_gate_replaceReaction_1_scope_e.
Proof. unfold twin_gate_replaceReaction_1_scope_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_replaceReaction_1_scope_e_false.

Theorem twin_gate_clearReaction_1_unread_e_false : ~ twin_gate_clearReaction_1_unread_e.
Proof. unfold twin_gate_clearReaction_1_unread_e. refute_ends_e false ["valid"; "denied"]. Qed.
Print Assumptions twin_gate_clearReaction_1_unread_e_false.

Theorem twin_gate_clearReaction_1_dropped_e_false : ~ twin_gate_clearReaction_1_dropped_e.
Proof. unfold twin_gate_clearReaction_1_dropped_e. refute_asks_e false ["valid"]. Qed.
Print Assumptions twin_gate_clearReaction_1_dropped_e_false.

Theorem twin_gate_clearReaction_1_ahead_e_false : ~ twin_gate_clearReaction_1_ahead_e.
Proof. unfold twin_gate_clearReaction_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_clearReaction_1_ahead_e_false.

Theorem twin_gate_clearReaction_1_subject_e_false : ~ twin_gate_clearReaction_1_subject_e.
Proof. unfold twin_gate_clearReaction_1_subject_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_clearReaction_1_subject_e_false.

Theorem twin_gate_clearReaction_1_scope_e_false : ~ twin_gate_clearReaction_1_scope_e.
Proof. unfold twin_gate_clearReaction_1_scope_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_clearReaction_1_scope_e_false.

Theorem twin_gate_clearAnyReaction_1_unread_e_false : ~ twin_gate_clearAnyReaction_1_unread_e.
Proof. unfold twin_gate_clearAnyReaction_1_unread_e. refute_ends_e false ["valid"; "denied"]. Qed.
Print Assumptions twin_gate_clearAnyReaction_1_unread_e_false.

Theorem twin_gate_clearAnyReaction_1_dropped_e_false : ~ twin_gate_clearAnyReaction_1_dropped_e.
Proof. unfold twin_gate_clearAnyReaction_1_dropped_e. refute_asks_e false ["valid"]. Qed.
Print Assumptions twin_gate_clearAnyReaction_1_dropped_e_false.

Theorem twin_gate_clearAnyReaction_1_ahead_e_false : ~ twin_gate_clearAnyReaction_1_ahead_e.
Proof. unfold twin_gate_clearAnyReaction_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_clearAnyReaction_1_ahead_e_false.

Theorem twin_gate_clearAnyReaction_1_subject_e_false : ~ twin_gate_clearAnyReaction_1_subject_e.
Proof. unfold twin_gate_clearAnyReaction_1_subject_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_clearAnyReaction_1_subject_e_false.

Theorem twin_gate_clearAnyReaction_1_scope_e_false : ~ twin_gate_clearAnyReaction_1_scope_e.
Proof. unfold twin_gate_clearAnyReaction_1_scope_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_clearAnyReaction_1_scope_e_false.

Theorem twin_gate_take_1_unread_e_false : ~ twin_gate_take_1_unread_e.
Proof. unfold twin_gate_take_1_unread_e. refute_ends_e false ["valid"; "denied"]. Qed.
Print Assumptions twin_gate_take_1_unread_e_false.

Theorem twin_gate_take_1_dropped_e_false : ~ twin_gate_take_1_dropped_e.
Proof. unfold twin_gate_take_1_dropped_e. refute_asks_e false ["valid"]. Qed.
Print Assumptions twin_gate_take_1_dropped_e_false.

Theorem twin_gate_take_1_ahead_e_false : ~ twin_gate_take_1_ahead_e.
Proof. unfold twin_gate_take_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_take_1_ahead_e_false.

Theorem twin_gate_take_1_subject_e_false : ~ twin_gate_take_1_subject_e.
Proof. unfold twin_gate_take_1_subject_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_take_1_subject_e_false.

Theorem twin_gate_take_1_scope_e_false : ~ twin_gate_take_1_scope_e.
Proof. unfold twin_gate_take_1_scope_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_take_1_scope_e_false.

Theorem twin_gate_drop_1_unread_e_false : ~ twin_gate_drop_1_unread_e.
Proof. unfold twin_gate_drop_1_unread_e. refute_ends_e false ["valid"; "denied"]. Qed.
Print Assumptions twin_gate_drop_1_unread_e_false.

Theorem twin_gate_drop_1_dropped_e_false : ~ twin_gate_drop_1_dropped_e.
Proof. unfold twin_gate_drop_1_dropped_e. refute_asks_e false ["valid"]. Qed.
Print Assumptions twin_gate_drop_1_dropped_e_false.

Theorem twin_gate_drop_1_ahead_e_false : ~ twin_gate_drop_1_ahead_e.
Proof. unfold twin_gate_drop_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_drop_1_ahead_e_false.

Theorem twin_gate_drop_1_subject_e_false : ~ twin_gate_drop_1_subject_e.
Proof. unfold twin_gate_drop_1_subject_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_drop_1_subject_e_false.

Theorem twin_gate_drop_1_scope_e_false : ~ twin_gate_drop_1_scope_e.
Proof. unfold twin_gate_drop_1_scope_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_drop_1_scope_e_false.

Theorem twin_gate_unassign_1_unread_e_false : ~ twin_gate_unassign_1_unread_e.
Proof. unfold twin_gate_unassign_1_unread_e. refute_ends_e false ["valid"; "denied"]. Qed.
Print Assumptions twin_gate_unassign_1_unread_e_false.

Theorem twin_gate_unassign_1_dropped_e_false : ~ twin_gate_unassign_1_dropped_e.
Proof. unfold twin_gate_unassign_1_dropped_e. refute_asks_e false ["valid"]. Qed.
Print Assumptions twin_gate_unassign_1_dropped_e_false.

Theorem twin_gate_unassign_1_ahead_e_false : ~ twin_gate_unassign_1_ahead_e.
Proof. unfold twin_gate_unassign_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_unassign_1_ahead_e_false.

Theorem twin_gate_unassign_1_subject_e_false : ~ twin_gate_unassign_1_subject_e.
Proof. unfold twin_gate_unassign_1_subject_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_unassign_1_subject_e_false.

Theorem twin_gate_unassign_1_scope_e_false : ~ twin_gate_unassign_1_scope_e.
Proof. unfold twin_gate_unassign_1_scope_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_unassign_1_scope_e_false.

Theorem twin_gate_reassign_1_unread_e_false : ~ twin_gate_reassign_1_unread_e.
Proof. unfold twin_gate_reassign_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_reassign_1_unread_e_false.

Theorem twin_gate_reassign_1_dropped_e_false : ~ twin_gate_reassign_1_dropped_e.
Proof. unfold twin_gate_reassign_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_reassign_1_dropped_e_false.

Theorem twin_gate_reassign_1_ahead_e_false : ~ twin_gate_reassign_1_ahead_e.
Proof. unfold twin_gate_reassign_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_reassign_1_ahead_e_false.

Theorem twin_gate_reassign_2_unread_e_false : ~ twin_gate_reassign_2_unread_e.
Proof. unfold twin_gate_reassign_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_reassign_2_unread_e_false.

Theorem twin_gate_reassign_2_dropped_e_false : ~ twin_gate_reassign_2_dropped_e.
Proof. unfold twin_gate_reassign_2_dropped_e. refute_asks_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_reassign_2_dropped_e_false.

Theorem twin_gate_reassign_2_ahead_e_false : ~ twin_gate_reassign_2_ahead_e.
Proof. unfold twin_gate_reassign_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_reassign_2_ahead_e_false.

Theorem twin_gate_reassign_2_subject_e_false : ~ twin_gate_reassign_2_subject_e.
Proof. unfold twin_gate_reassign_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_reassign_2_subject_e_false.

Theorem twin_gate_reassign_2_scope_e_false : ~ twin_gate_reassign_2_scope_e.
Proof. unfold twin_gate_reassign_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_reassign_2_scope_e_false.

Theorem twin_gate_reassign_7_unread_e_false : ~ twin_gate_reassign_7_unread_e.
Proof. unfold twin_gate_reassign_7_unread_e. refute_ends_e false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_reassign_7_unread_e_false.

Theorem twin_gate_reassign_7_dropped_e_false : ~ twin_gate_reassign_7_dropped_e.
Proof. unfold twin_gate_reassign_7_dropped_e. refute_ends_e false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_reassign_7_dropped_e_false.

Theorem twin_gate_complete_1_unread_e_false : ~ twin_gate_complete_1_unread_e.
Proof. unfold twin_gate_complete_1_unread_e. refute_ends_e false ["valid"; "denied"]. Qed.
Print Assumptions twin_gate_complete_1_unread_e_false.

Theorem twin_gate_complete_1_dropped_e_false : ~ twin_gate_complete_1_dropped_e.
Proof. unfold twin_gate_complete_1_dropped_e. refute_asks_e false ["valid"]. Qed.
Print Assumptions twin_gate_complete_1_dropped_e_false.

Theorem twin_gate_complete_1_ahead_e_false : ~ twin_gate_complete_1_ahead_e.
Proof. unfold twin_gate_complete_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_complete_1_ahead_e_false.

Theorem twin_gate_complete_1_subject_e_false : ~ twin_gate_complete_1_subject_e.
Proof. unfold twin_gate_complete_1_subject_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_complete_1_subject_e_false.

Theorem twin_gate_complete_1_scope_e_false : ~ twin_gate_complete_1_scope_e.
Proof. unfold twin_gate_complete_1_scope_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_complete_1_scope_e_false.

Theorem twin_gate_reopenTask_1_unread_e_false : ~ twin_gate_reopenTask_1_unread_e.
Proof. unfold twin_gate_reopenTask_1_unread_e. refute_ends_e false ["valid"; "denied"]. Qed.
Print Assumptions twin_gate_reopenTask_1_unread_e_false.

Theorem twin_gate_reopenTask_1_dropped_e_false : ~ twin_gate_reopenTask_1_dropped_e.
Proof. unfold twin_gate_reopenTask_1_dropped_e. refute_asks_e false ["valid"]. Qed.
Print Assumptions twin_gate_reopenTask_1_dropped_e_false.

Theorem twin_gate_reopenTask_1_ahead_e_false : ~ twin_gate_reopenTask_1_ahead_e.
Proof. unfold twin_gate_reopenTask_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_reopenTask_1_ahead_e_false.

Theorem twin_gate_reopenTask_1_subject_e_false : ~ twin_gate_reopenTask_1_subject_e.
Proof. unfold twin_gate_reopenTask_1_subject_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_reopenTask_1_subject_e_false.

Theorem twin_gate_reopenTask_1_scope_e_false : ~ twin_gate_reopenTask_1_scope_e.
Proof. unfold twin_gate_reopenTask_1_scope_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_reopenTask_1_scope_e_false.

Theorem twin_gate_invite_1_unread_e_false : ~ twin_gate_invite_1_unread_e.
Proof. unfold twin_gate_invite_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_invite_1_unread_e_false.

Theorem twin_gate_invite_1_dropped_e_false : ~ twin_gate_invite_1_dropped_e.
Proof. unfold twin_gate_invite_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_invite_1_dropped_e_false.

Theorem twin_gate_invite_1_ahead_e_false : ~ twin_gate_invite_1_ahead_e.
Proof. unfold twin_gate_invite_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_invite_1_ahead_e_false.

Theorem twin_gate_invite_2_unread_e_false : ~ twin_gate_invite_2_unread_e.
Proof. unfold twin_gate_invite_2_unread_e. refute_ends_e true ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_invite_2_unread_e_false.

Theorem twin_gate_invite_2_dropped_e_false : ~ twin_gate_invite_2_dropped_e.
Proof. unfold twin_gate_invite_2_dropped_e. refute_asks_e true ["valid"; "x"]. Qed.
Print Assumptions twin_gate_invite_2_dropped_e_false.

Theorem twin_gate_invite_2_ahead_e_false : ~ twin_gate_invite_2_ahead_e.
Proof. unfold twin_gate_invite_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_invite_2_ahead_e_false.

Theorem twin_gate_invite_2_subject_e_false : ~ twin_gate_invite_2_subject_e.
Proof. unfold twin_gate_invite_2_subject_e. refute_asks_e true ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_invite_2_subject_e_false.

Theorem twin_gate_invite_2_scope_e_false : ~ twin_gate_invite_2_scope_e.
Proof. unfold twin_gate_invite_2_scope_e. refute_asks_e true ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_invite_2_scope_e_false.

Theorem twin_gate_cancelInvitation_1_unread_e_false : ~ twin_gate_cancelInvitation_1_unread_e.
Proof. unfold twin_gate_cancelInvitation_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_cancelInvitation_1_unread_e_false.

Theorem twin_gate_cancelInvitation_1_dropped_e_false : ~ twin_gate_cancelInvitation_1_dropped_e.
Proof. unfold twin_gate_cancelInvitation_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_cancelInvitation_1_dropped_e_false.

Theorem twin_gate_cancelInvitation_1_ahead_e_false : ~ twin_gate_cancelInvitation_1_ahead_e.
Proof. unfold twin_gate_cancelInvitation_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_cancelInvitation_1_ahead_e_false.

Theorem twin_gate_cancelInvitation_2_unread_e_false : ~ twin_gate_cancelInvitation_2_unread_e.
Proof. unfold twin_gate_cancelInvitation_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_cancelInvitation_2_unread_e_false.

Theorem twin_gate_cancelInvitation_2_dropped_e_false : ~ twin_gate_cancelInvitation_2_dropped_e.
Proof. unfold twin_gate_cancelInvitation_2_dropped_e. refute_asks_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_cancelInvitation_2_dropped_e_false.

Theorem twin_gate_cancelInvitation_2_ahead_e_false : ~ twin_gate_cancelInvitation_2_ahead_e.
Proof. unfold twin_gate_cancelInvitation_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_cancelInvitation_2_ahead_e_false.

Theorem twin_gate_cancelInvitation_2_subject_e_false : ~ twin_gate_cancelInvitation_2_subject_e.
Proof. unfold twin_gate_cancelInvitation_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_cancelInvitation_2_subject_e_false.

Theorem twin_gate_cancelInvitation_2_scope_e_false : ~ twin_gate_cancelInvitation_2_scope_e.
Proof. unfold twin_gate_cancelInvitation_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_cancelInvitation_2_scope_e_false.

Theorem twin_gate_accept_1_unread_e_false : ~ twin_gate_accept_1_unread_e.
Proof. unfold twin_gate_accept_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_accept_1_unread_e_false.

Theorem twin_gate_accept_1_dropped_e_false : ~ twin_gate_accept_1_dropped_e.
Proof. unfold twin_gate_accept_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_accept_1_dropped_e_false.

Theorem twin_gate_accept_1_ahead_e_false : ~ twin_gate_accept_1_ahead_e.
Proof. unfold twin_gate_accept_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_accept_1_ahead_e_false.

Theorem twin_gate_decline_1_unread_e_false : ~ twin_gate_decline_1_unread_e.
Proof. unfold twin_gate_decline_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_decline_1_unread_e_false.

Theorem twin_gate_decline_1_dropped_e_false : ~ twin_gate_decline_1_dropped_e.
Proof. unfold twin_gate_decline_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_decline_1_dropped_e_false.

Theorem twin_gate_decline_1_ahead_e_false : ~ twin_gate_decline_1_ahead_e.
Proof. unfold twin_gate_decline_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_decline_1_ahead_e_false.

Theorem twin_gate_signOut_1_unread_e_false : ~ twin_gate_signOut_1_unread_e.
Proof. unfold twin_gate_signOut_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_signOut_1_unread_e_false.

Theorem twin_gate_signOut_1_dropped_e_false : ~ twin_gate_signOut_1_dropped_e.
Proof. unfold twin_gate_signOut_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_signOut_1_dropped_e_false.

Theorem twin_gate_signOut_1_ahead_e_false : ~ twin_gate_signOut_1_ahead_e.
Proof. unfold twin_gate_signOut_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_signOut_1_ahead_e_false.

Theorem twin_gate_setUserName_1_unread_e_false : ~ twin_gate_setUserName_1_unread_e.
Proof. unfold twin_gate_setUserName_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_setUserName_1_unread_e_false.

Theorem twin_gate_setUserName_1_dropped_e_false : ~ twin_gate_setUserName_1_dropped_e.
Proof. unfold twin_gate_setUserName_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_setUserName_1_dropped_e_false.

Theorem twin_gate_setUserName_1_ahead_e_false : ~ twin_gate_setUserName_1_ahead_e.
Proof. unfold twin_gate_setUserName_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_setUserName_1_ahead_e_false.

Theorem twin_gate_setMyPlace_1_unread_e_false : ~ twin_gate_setMyPlace_1_unread_e.
Proof. unfold twin_gate_setMyPlace_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_setMyPlace_1_unread_e_false.

Theorem twin_gate_setMyPlace_1_dropped_e_false : ~ twin_gate_setMyPlace_1_dropped_e.
Proof. unfold twin_gate_setMyPlace_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_setMyPlace_1_dropped_e_false.

Theorem twin_gate_setMyPlace_1_ahead_e_false : ~ twin_gate_setMyPlace_1_ahead_e.
Proof. unfold twin_gate_setMyPlace_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_setMyPlace_1_ahead_e_false.

Theorem twin_gate_changePassword_1_unread_e_false : ~ twin_gate_changePassword_1_unread_e.
Proof. unfold twin_gate_changePassword_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_changePassword_1_unread_e_false.

Theorem twin_gate_changePassword_1_dropped_e_false : ~ twin_gate_changePassword_1_dropped_e.
Proof. unfold twin_gate_changePassword_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_changePassword_1_dropped_e_false.

Theorem twin_gate_changePassword_1_ahead_e_false : ~ twin_gate_changePassword_1_ahead_e.
Proof. unfold twin_gate_changePassword_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_changePassword_1_ahead_e_false.

Theorem twin_gate_readMyEmail_1_unread_e_false : ~ twin_gate_readMyEmail_1_unread_e.
Proof. unfold twin_gate_readMyEmail_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_readMyEmail_1_unread_e_false.

Theorem twin_gate_readMyEmail_1_dropped_e_false : ~ twin_gate_readMyEmail_1_dropped_e.
Proof. unfold twin_gate_readMyEmail_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_readMyEmail_1_dropped_e_false.

Theorem twin_gate_readMyEmail_1_ahead_e_false : ~ twin_gate_readMyEmail_1_ahead_e.
Proof. unfold twin_gate_readMyEmail_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_readMyEmail_1_ahead_e_false.

Theorem twin_gate_whoAmI_1_unread_e_false : ~ twin_gate_whoAmI_1_unread_e.
Proof. unfold twin_gate_whoAmI_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_whoAmI_1_unread_e_false.

Theorem twin_gate_whoAmI_1_dropped_e_false : ~ twin_gate_whoAmI_1_dropped_e.
Proof. unfold twin_gate_whoAmI_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_whoAmI_1_dropped_e_false.

Theorem twin_gate_whoAmI_1_ahead_e_false : ~ twin_gate_whoAmI_1_ahead_e.
Proof. unfold twin_gate_whoAmI_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_whoAmI_1_ahead_e_false.

Theorem twin_gate_whoIActFor_1_unread_e_false : ~ twin_gate_whoIActFor_1_unread_e.
Proof. unfold twin_gate_whoIActFor_1_unread_e. refute_ends_e false ["valid"; "denied"]. Qed.
Print Assumptions twin_gate_whoIActFor_1_unread_e_false.

Theorem twin_gate_whoIActFor_1_dropped_e_false : ~ twin_gate_whoIActFor_1_dropped_e.
Proof. unfold twin_gate_whoIActFor_1_dropped_e. refute_asks_e false ["valid"]. Qed.
Print Assumptions twin_gate_whoIActFor_1_dropped_e_false.

Theorem twin_gate_whoIActFor_1_ahead_e_false : ~ twin_gate_whoIActFor_1_ahead_e.
Proof. unfold twin_gate_whoIActFor_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_whoIActFor_1_ahead_e_false.

Theorem twin_gate_whoIActFor_1_subject_e_false : ~ twin_gate_whoIActFor_1_subject_e.
Proof. unfold twin_gate_whoIActFor_1_subject_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_whoIActFor_1_subject_e_false.

Theorem twin_gate_whoIActFor_1_scope_e_false : ~ twin_gate_whoIActFor_1_scope_e.
Proof. unfold twin_gate_whoIActFor_1_scope_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_whoIActFor_1_scope_e_false.

Theorem twin_gate_readList_1_unread_e_false : ~ twin_gate_readList_1_unread_e.
Proof. unfold twin_gate_readList_1_unread_e. refute_ends_e false ["valid"; "denied"]. Qed.
Print Assumptions twin_gate_readList_1_unread_e_false.

Theorem twin_gate_readList_1_dropped_e_false : ~ twin_gate_readList_1_dropped_e.
Proof. unfold twin_gate_readList_1_dropped_e. refute_asks_e false ["valid"]. Qed.
Print Assumptions twin_gate_readList_1_dropped_e_false.

Theorem twin_gate_readList_1_ahead_e_false : ~ twin_gate_readList_1_ahead_e.
Proof. unfold twin_gate_readList_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_readList_1_ahead_e_false.

Theorem twin_gate_readList_1_subject_e_false : ~ twin_gate_readList_1_subject_e.
Proof. unfold twin_gate_readList_1_subject_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_readList_1_subject_e_false.

Theorem twin_gate_readList_1_scope_e_false : ~ twin_gate_readList_1_scope_e.
Proof. unfold twin_gate_readList_1_scope_e. refute_asks_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_readList_1_scope_e_false.

Theorem twin_gate_readInvitations_1_unread_e_false : ~ twin_gate_readInvitations_1_unread_e.
Proof. unfold twin_gate_readInvitations_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_readInvitations_1_unread_e_false.

Theorem twin_gate_readInvitations_1_dropped_e_false : ~ twin_gate_readInvitations_1_dropped_e.
Proof. unfold twin_gate_readInvitations_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_readInvitations_1_dropped_e_false.

Theorem twin_gate_readInvitations_1_ahead_e_false : ~ twin_gate_readInvitations_1_ahead_e.
Proof. unfold twin_gate_readInvitations_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_readInvitations_1_ahead_e_false.

Theorem twin_gate_readInvitations_2_unread_e_false : ~ twin_gate_readInvitations_2_unread_e.
Proof. unfold twin_gate_readInvitations_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_readInvitations_2_unread_e_false.

Theorem twin_gate_readInvitations_2_dropped_e_false : ~ twin_gate_readInvitations_2_dropped_e.
Proof. unfold twin_gate_readInvitations_2_dropped_e. refute_asks_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_readInvitations_2_dropped_e_false.

Theorem twin_gate_readInvitations_2_ahead_e_false : ~ twin_gate_readInvitations_2_ahead_e.
Proof. unfold twin_gate_readInvitations_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_readInvitations_2_ahead_e_false.

Theorem twin_gate_readInvitations_2_subject_e_false : ~ twin_gate_readInvitations_2_subject_e.
Proof. unfold twin_gate_readInvitations_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_readInvitations_2_subject_e_false.

Theorem twin_gate_readInvitations_2_scope_e_false : ~ twin_gate_readInvitations_2_scope_e.
Proof. unfold twin_gate_readInvitations_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_readInvitations_2_scope_e_false.

Theorem twin_gate_makeAgent_1_unread_e_false : ~ twin_gate_makeAgent_1_unread_e.
Proof. unfold twin_gate_makeAgent_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_makeAgent_1_unread_e_false.

Theorem twin_gate_makeAgent_1_dropped_e_false : ~ twin_gate_makeAgent_1_dropped_e.
Proof. unfold twin_gate_makeAgent_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_makeAgent_1_dropped_e_false.

Theorem twin_gate_makeAgent_1_ahead_e_false : ~ twin_gate_makeAgent_1_ahead_e.
Proof. unfold twin_gate_makeAgent_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_makeAgent_1_ahead_e_false.

Theorem twin_gate_revokeAgentKey_1_unread_e_false : ~ twin_gate_revokeAgentKey_1_unread_e.
Proof. unfold twin_gate_revokeAgentKey_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_revokeAgentKey_1_unread_e_false.

Theorem twin_gate_revokeAgentKey_1_dropped_e_false : ~ twin_gate_revokeAgentKey_1_dropped_e.
Proof. unfold twin_gate_revokeAgentKey_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_revokeAgentKey_1_dropped_e_false.

Theorem twin_gate_revokeAgentKey_1_ahead_e_false : ~ twin_gate_revokeAgentKey_1_ahead_e.
Proof. unfold twin_gate_revokeAgentKey_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_revokeAgentKey_1_ahead_e_false.

Theorem twin_gate_revokeAgentKey_2_unread_e_false : ~ twin_gate_revokeAgentKey_2_unread_e.
Proof. unfold twin_gate_revokeAgentKey_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_revokeAgentKey_2_unread_e_false.

Theorem twin_gate_revokeAgentKey_2_dropped_e_false : ~ twin_gate_revokeAgentKey_2_dropped_e.
Proof. unfold twin_gate_revokeAgentKey_2_dropped_e. refute_asks_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_revokeAgentKey_2_dropped_e_false.

Theorem twin_gate_revokeAgentKey_2_ahead_e_false : ~ twin_gate_revokeAgentKey_2_ahead_e.
Proof. unfold twin_gate_revokeAgentKey_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_revokeAgentKey_2_ahead_e_false.

Theorem twin_gate_revokeAgentKey_2_subject_e_false : ~ twin_gate_revokeAgentKey_2_subject_e.
Proof. unfold twin_gate_revokeAgentKey_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_revokeAgentKey_2_subject_e_false.

Theorem twin_gate_revokeAgentKey_2_scope_e_false : ~ twin_gate_revokeAgentKey_2_scope_e.
Proof. unfold twin_gate_revokeAgentKey_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_revokeAgentKey_2_scope_e_false.

Theorem twin_gate_addAgent_1_unread_e_false : ~ twin_gate_addAgent_1_unread_e.
Proof. unfold twin_gate_addAgent_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_addAgent_1_unread_e_false.

Theorem twin_gate_addAgent_1_dropped_e_false : ~ twin_gate_addAgent_1_dropped_e.
Proof. unfold twin_gate_addAgent_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_addAgent_1_dropped_e_false.

Theorem twin_gate_addAgent_1_ahead_e_false : ~ twin_gate_addAgent_1_ahead_e.
Proof. unfold twin_gate_addAgent_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_addAgent_1_ahead_e_false.

Theorem twin_gate_addAgent_2_unread_e_false : ~ twin_gate_addAgent_2_unread_e.
Proof. unfold twin_gate_addAgent_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_addAgent_2_unread_e_false.

Theorem twin_gate_addAgent_2_dropped_e_false : ~ twin_gate_addAgent_2_dropped_e.
Proof. unfold twin_gate_addAgent_2_dropped_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_addAgent_2_dropped_e_false.

Theorem twin_gate_addAgent_2_ahead_e_false : ~ twin_gate_addAgent_2_ahead_e.
Proof. unfold twin_gate_addAgent_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_addAgent_2_ahead_e_false.

Theorem twin_gate_addAgent_2_subject_e_false : ~ twin_gate_addAgent_2_subject_e.
Proof. unfold twin_gate_addAgent_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_gate_addAgent_2_subject_e_false.

Theorem twin_gate_addAgent_2_scope_e_false : ~ twin_gate_addAgent_2_scope_e.
Proof. unfold twin_gate_addAgent_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_gate_addAgent_2_scope_e_false.

Theorem twin_gate_addAgent_3_unread_e_false : ~ twin_gate_addAgent_3_unread_e.
Proof. unfold twin_gate_addAgent_3_unread_e. refute_ends_e false ["valid"; "x"; "permitted"; "denied"]. Qed.
Print Assumptions twin_gate_addAgent_3_unread_e_false.

Theorem twin_gate_addAgent_3_dropped_e_false : ~ twin_gate_addAgent_3_dropped_e.
Proof. unfold twin_gate_addAgent_3_dropped_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_addAgent_3_dropped_e_false.

Theorem twin_gate_addAgent_3_ahead_e_false : ~ twin_gate_addAgent_3_ahead_e.
Proof. unfold twin_gate_addAgent_3_ahead_e. refute_first_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_addAgent_3_ahead_e_false.

Theorem twin_gate_addAgent_3_subject_e_false : ~ twin_gate_addAgent_3_subject_e.
Proof. unfold twin_gate_addAgent_3_subject_e. refute_asks_e false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_gate_addAgent_3_subject_e_false.

Theorem twin_gate_addAgent_3_scope_e_false : ~ twin_gate_addAgent_3_scope_e.
Proof. unfold twin_gate_addAgent_3_scope_e. refute_asks_e false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_gate_addAgent_3_scope_e_false.

Theorem twin_gate_addAgent_3_twice_e_false : ~ twin_gate_addAgent_3_twice_e.
Proof. unfold twin_gate_addAgent_3_twice_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_addAgent_3_twice_e_false.

Theorem twin_gate_removeAgent_1_unread_e_false : ~ twin_gate_removeAgent_1_unread_e.
Proof. unfold twin_gate_removeAgent_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_removeAgent_1_unread_e_false.

Theorem twin_gate_removeAgent_1_dropped_e_false : ~ twin_gate_removeAgent_1_dropped_e.
Proof. unfold twin_gate_removeAgent_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_removeAgent_1_dropped_e_false.

Theorem twin_gate_removeAgent_1_ahead_e_false : ~ twin_gate_removeAgent_1_ahead_e.
Proof. unfold twin_gate_removeAgent_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_removeAgent_1_ahead_e_false.

Theorem twin_gate_removeAgent_2_unread_e_false : ~ twin_gate_removeAgent_2_unread_e.
Proof. unfold twin_gate_removeAgent_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_removeAgent_2_unread_e_false.

Theorem twin_gate_removeAgent_2_dropped_e_false : ~ twin_gate_removeAgent_2_dropped_e.
Proof. unfold twin_gate_removeAgent_2_dropped_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_removeAgent_2_dropped_e_false.

Theorem twin_gate_removeAgent_2_ahead_e_false : ~ twin_gate_removeAgent_2_ahead_e.
Proof. unfold twin_gate_removeAgent_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_removeAgent_2_ahead_e_false.

Theorem twin_gate_removeAgent_2_subject_e_false : ~ twin_gate_removeAgent_2_subject_e.
Proof. unfold twin_gate_removeAgent_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_gate_removeAgent_2_subject_e_false.

Theorem twin_gate_removeAgent_2_scope_e_false : ~ twin_gate_removeAgent_2_scope_e.
Proof. unfold twin_gate_removeAgent_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_gate_removeAgent_2_scope_e_false.

Theorem twin_gate_removeAgent_3_unread_e_false : ~ twin_gate_removeAgent_3_unread_e.
Proof. unfold twin_gate_removeAgent_3_unread_e. refute_ends_e false ["valid"; "x"; "permitted"; "denied"]. Qed.
Print Assumptions twin_gate_removeAgent_3_unread_e_false.

Theorem twin_gate_removeAgent_3_dropped_e_false : ~ twin_gate_removeAgent_3_dropped_e.
Proof. unfold twin_gate_removeAgent_3_dropped_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_removeAgent_3_dropped_e_false.

Theorem twin_gate_removeAgent_3_ahead_e_false : ~ twin_gate_removeAgent_3_ahead_e.
Proof. unfold twin_gate_removeAgent_3_ahead_e. refute_first_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_removeAgent_3_ahead_e_false.

Theorem twin_gate_removeAgent_3_subject_e_false : ~ twin_gate_removeAgent_3_subject_e.
Proof. unfold twin_gate_removeAgent_3_subject_e. refute_asks_e false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_gate_removeAgent_3_subject_e_false.

Theorem twin_gate_removeAgent_3_scope_e_false : ~ twin_gate_removeAgent_3_scope_e.
Proof. unfold twin_gate_removeAgent_3_scope_e. refute_asks_e false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_gate_removeAgent_3_scope_e_false.

Theorem twin_gate_removeAgent_3_twice_e_false : ~ twin_gate_removeAgent_3_twice_e.
Proof. unfold twin_gate_removeAgent_3_twice_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_removeAgent_3_twice_e_false.

Theorem twin_gate_leaveList_1_unread_e_false : ~ twin_gate_leaveList_1_unread_e.
Proof. unfold twin_gate_leaveList_1_unread_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_leaveList_1_unread_e_false.

Theorem twin_gate_leaveList_1_dropped_e_false : ~ twin_gate_leaveList_1_dropped_e.
Proof. unfold twin_gate_leaveList_1_dropped_e. refute_ends_e false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_leaveList_1_dropped_e_false.

Theorem twin_gate_leaveList_1_ahead_e_false : ~ twin_gate_leaveList_1_ahead_e.
Proof. unfold twin_gate_leaveList_1_ahead_e. refute_first_e false ["valid"]. Qed.
Print Assumptions twin_gate_leaveList_1_ahead_e_false.

Theorem twin_gate_leaveList_2_unread_e_false : ~ twin_gate_leaveList_2_unread_e.
Proof. unfold twin_gate_leaveList_2_unread_e. refute_ends_e false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_leaveList_2_unread_e_false.

Theorem twin_gate_leaveList_2_dropped_e_false : ~ twin_gate_leaveList_2_dropped_e.
Proof. unfold twin_gate_leaveList_2_dropped_e. refute_asks_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_leaveList_2_dropped_e_false.

Theorem twin_gate_leaveList_2_ahead_e_false : ~ twin_gate_leaveList_2_ahead_e.
Proof. unfold twin_gate_leaveList_2_ahead_e. refute_first_e false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_leaveList_2_ahead_e_false.

Theorem twin_gate_leaveList_2_subject_e_false : ~ twin_gate_leaveList_2_subject_e.
Proof. unfold twin_gate_leaveList_2_subject_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_leaveList_2_subject_e_false.

Theorem twin_gate_leaveList_2_scope_e_false : ~ twin_gate_leaveList_2_scope_e.
Proof. unfold twin_gate_leaveList_2_scope_e. refute_asks_e false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_leaveList_2_scope_e_false.

Theorem twin_gate_leaveList_5_unread_e_false : ~ twin_gate_leaveList_5_unread_e.
Proof. unfold twin_gate_leaveList_5_unread_e. refute_ends_e false ["valid"; "x"; "permitted"; "x"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_leaveList_5_unread_e_false.

Theorem twin_gate_leaveList_5_dropped_e_false : ~ twin_gate_leaveList_5_dropped_e.
Proof. unfold twin_gate_leaveList_5_dropped_e. refute_ends_e false ["valid"; "x"; "permitted"; "x"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_leaveList_5_dropped_e_false.

