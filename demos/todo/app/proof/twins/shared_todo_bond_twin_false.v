(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_twins key_form runner_form gate_witness entries_witness shared_todo_bond_twin_statements.
Import ListNotations. Open Scope string_scope.

Theorem twin_bond_renameList_3_w1_dropped_false : ~ twin_bond_renameList_3_w1_dropped (G false).
Proof. unfold twin_bond_renameList_3_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "none"]. Qed.
Print Assumptions twin_bond_renameList_3_w1_dropped_false.

Theorem twin_bond_renameList_3_w1_ahead_false : ~ twin_bond_renameList_3_w1_ahead (G false).
Proof. unfold twin_bond_renameList_3_w1_ahead. refute_bond false ["valid"; "permitted"; "x"]. Qed.
Print Assumptions twin_bond_renameList_3_w1_ahead_false.

Theorem twin_bond_renameList_3_w2_dropped_false : ~ twin_bond_renameList_3_w2_dropped (G false).
Proof. unfold twin_bond_renameList_3_w2_dropped. refute_bond false ["valid"; "permitted"; "x"; "none"; "x"]. Qed.
Print Assumptions twin_bond_renameList_3_w2_dropped_false.

Theorem twin_bond_addTask_2_w1_dropped_false : ~ twin_bond_addTask_2_w1_dropped (G false).
Proof. unfold twin_bond_addTask_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_addTask_2_w1_dropped_false.

Theorem twin_bond_addTask_2_w1_ahead_false : ~ twin_bond_addTask_2_w1_ahead (G false).
Proof. unfold twin_bond_addTask_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_addTask_2_w1_ahead_false.

Theorem twin_bond_addTask_2_w2_dropped_false : ~ twin_bond_addTask_2_w2_dropped (G false).
Proof. unfold twin_bond_addTask_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_addTask_2_w2_dropped_false.

Theorem twin_bond_addTask_2_w3_dropped_false : ~ twin_bond_addTask_2_w3_dropped (G false).
Proof. unfold twin_bond_addTask_2_w3_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_addTask_2_w3_dropped_false.

Theorem twin_bond_editTask_2_w1_dropped_false : ~ twin_bond_editTask_2_w1_dropped (G false).
Proof. unfold twin_bond_editTask_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_editTask_2_w1_dropped_false.

Theorem twin_bond_editTask_2_w1_ahead_false : ~ twin_bond_editTask_2_w1_ahead (G false).
Proof. unfold twin_bond_editTask_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_editTask_2_w1_ahead_false.

Theorem twin_bond_editTask_2_w2_dropped_false : ~ twin_bond_editTask_2_w2_dropped (G false).
Proof. unfold twin_bond_editTask_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_editTask_2_w2_dropped_false.

Theorem twin_bond_editTask_4_w1_dropped_false : ~ twin_bond_editTask_4_w1_dropped (G false).
Proof. unfold twin_bond_editTask_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_editTask_4_w1_dropped_false.

Theorem twin_bond_editTask_4_w1_ahead_false : ~ twin_bond_editTask_4_w1_ahead (G false).
Proof. unfold twin_bond_editTask_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_editTask_4_w1_ahead_false.

Theorem twin_bond_moveTask_2_w1_dropped_false : ~ twin_bond_moveTask_2_w1_dropped (G false).
Proof. unfold twin_bond_moveTask_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_moveTask_2_w1_dropped_false.

Theorem twin_bond_moveTask_2_w1_ahead_false : ~ twin_bond_moveTask_2_w1_ahead (G false).
Proof. unfold twin_bond_moveTask_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_moveTask_2_w1_ahead_false.

Theorem twin_bond_moveTask_2_w2_dropped_false : ~ twin_bond_moveTask_2_w2_dropped (G false).
Proof. unfold twin_bond_moveTask_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"]. Qed.
Print Assumptions twin_bond_moveTask_2_w2_dropped_false.

Theorem twin_bond_moveTask_2_w3_dropped_false : ~ twin_bond_moveTask_2_w3_dropped (G false).
Proof. unfold twin_bond_moveTask_2_w3_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_moveTask_2_w3_dropped_false.

Theorem twin_bond_moveTask_4_w1_dropped_false : ~ twin_bond_moveTask_4_w1_dropped (G false).
Proof. unfold twin_bond_moveTask_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_moveTask_4_w1_dropped_false.

Theorem twin_bond_moveTask_4_w1_ahead_false : ~ twin_bond_moveTask_4_w1_ahead (G false).
Proof. unfold twin_bond_moveTask_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_moveTask_4_w1_ahead_false.

Theorem twin_bond_deleteTask_2_w1_dropped_false : ~ twin_bond_deleteTask_2_w1_dropped (G false).
Proof. unfold twin_bond_deleteTask_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_deleteTask_2_w1_dropped_false.

Theorem twin_bond_deleteTask_2_w1_ahead_false : ~ twin_bond_deleteTask_2_w1_ahead (G false).
Proof. unfold twin_bond_deleteTask_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_deleteTask_2_w1_ahead_false.

Theorem twin_bond_deleteTask_2_w2_dropped_false : ~ twin_bond_deleteTask_2_w2_dropped (G false).
Proof. unfold twin_bond_deleteTask_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_deleteTask_2_w2_dropped_false.

Theorem twin_bond_deleteTask_4_w1_dropped_false : ~ twin_bond_deleteTask_4_w1_dropped (G false).
Proof. unfold twin_bond_deleteTask_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_deleteTask_4_w1_dropped_false.

Theorem twin_bond_deleteTask_4_w1_ahead_false : ~ twin_bond_deleteTask_4_w1_ahead (G false).
Proof. unfold twin_bond_deleteTask_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_deleteTask_4_w1_ahead_false.

Theorem twin_bond_restoreTask_3_w1_dropped_false : ~ twin_bond_restoreTask_3_w1_dropped (G false).
Proof. unfold twin_bond_restoreTask_3_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "none"; "x"; "x"]. Qed.
Print Assumptions twin_bond_restoreTask_3_w1_dropped_false.

Theorem twin_bond_restoreTask_3_w1_ahead_false : ~ twin_bond_restoreTask_3_w1_ahead (G false).
Proof. unfold twin_bond_restoreTask_3_w1_ahead. refute_bond false ["valid"; "permitted"; "x"]. Qed.
Print Assumptions twin_bond_restoreTask_3_w1_ahead_false.

Theorem twin_bond_restoreTask_4_w1_dropped_false : ~ twin_bond_restoreTask_4_w1_dropped (G false).
Proof. unfold twin_bond_restoreTask_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "other"; "x"]. Qed.
Print Assumptions twin_bond_restoreTask_4_w1_dropped_false.

Theorem twin_bond_restoreTask_4_w1_ahead_false : ~ twin_bond_restoreTask_4_w1_ahead (G false).
Proof. unfold twin_bond_restoreTask_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_restoreTask_4_w1_ahead_false.

Theorem twin_bond_moveToList_3_w1_ahead_false : ~ twin_bond_moveToList_3_w1_ahead (G true).
Proof. unfold twin_bond_moveToList_3_w1_ahead. refute_bond true ["valid"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_bond_moveToList_3_w1_ahead_false.

Theorem twin_bond_moveToList_6_w1_dropped_false : ~ twin_bond_moveToList_6_w1_dropped (G true).
Proof. unfold twin_bond_moveToList_6_w1_dropped. refute_bond true ["valid"; "permitted"; "permitted"; "x"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_moveToList_6_w1_dropped_false.

Theorem twin_bond_moveToList_6_w1_ahead_false : ~ twin_bond_moveToList_6_w1_ahead (G true).
Proof. unfold twin_bond_moveToList_6_w1_ahead. refute_bond true ["valid"; "permitted"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_moveToList_6_w1_ahead_false.

Theorem twin_bond_moveToList_6_w2_dropped_false : ~ twin_bond_moveToList_6_w2_dropped (G true).
Proof. unfold twin_bond_moveToList_6_w2_dropped. refute_bond true ["valid"; "permitted"; "permitted"; "x"; "x"; "x"; "absent"; "x"]. Qed.
Print Assumptions twin_bond_moveToList_6_w2_dropped_false.

Theorem twin_bond_moveToList_6_w3_dropped_false : ~ twin_bond_moveToList_6_w3_dropped (G true).
Proof. unfold twin_bond_moveToList_6_w3_dropped. refute_bond true ["valid"; "permitted"; "permitted"; "x"; "x"; "x"; "absent"; "x"; "x"]. Qed.
Print Assumptions twin_bond_moveToList_6_w3_dropped_false.

Theorem twin_bond_moveToList_6_w4_dropped_false : ~ twin_bond_moveToList_6_w4_dropped (G true).
Proof. unfold twin_bond_moveToList_6_w4_dropped. refute_bond true ["valid"; "permitted"; "permitted"; "x"; "x"; "x"; "absent"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_moveToList_6_w4_dropped_false.

Theorem twin_bond_moveToList_6_w5_dropped_false : ~ twin_bond_moveToList_6_w5_dropped (G true).
Proof. unfold twin_bond_moveToList_6_w5_dropped. refute_bond true ["valid"; "permitted"; "permitted"; "x"; "x"; "x"; "absent"; "x"; "x"; "x"; "assignment"; "x"; "x"]. Qed.
Print Assumptions twin_bond_moveToList_6_w5_dropped_false.

Theorem twin_bond_moveToList_6_w6_dropped_false : ~ twin_bond_moveToList_6_w6_dropped (G true).
Proof. unfold twin_bond_moveToList_6_w6_dropped. refute_bond true ["valid"; "permitted"; "permitted"; "x"; "x"; "x"; "absent"; "x"; "x"; "x"; "assignment"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_moveToList_6_w6_dropped_false.

Theorem twin_bond_moveToList_6_w7_dropped_false : ~ twin_bond_moveToList_6_w7_dropped (G true).
Proof. unfold twin_bond_moveToList_6_w7_dropped. refute_bond true ["valid"; "permitted"; "permitted"; "x"; "x"; "x"; "absent"; "x"; "x"; "x"; "assignment"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_moveToList_6_w7_dropped_false.

Theorem twin_bond_moveToList_6_w8_dropped_false : ~ twin_bond_moveToList_6_w8_dropped (G true).
Proof. unfold twin_bond_moveToList_6_w8_dropped. refute_bond true ["valid"; "permitted"; "permitted"; "x"; "x"; "x"; "absent"; "x"; "x"; "x"; "assignment"; "x"; "x"; "x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_moveToList_6_w8_dropped_false.

Theorem twin_bond_setDueDate_2_w1_dropped_false : ~ twin_bond_setDueDate_2_w1_dropped (G false).
Proof. unfold twin_bond_setDueDate_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_setDueDate_2_w1_dropped_false.

Theorem twin_bond_setDueDate_2_w1_ahead_false : ~ twin_bond_setDueDate_2_w1_ahead (G false).
Proof. unfold twin_bond_setDueDate_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_setDueDate_2_w1_ahead_false.

Theorem twin_bond_setDueDate_2_w2_dropped_false : ~ twin_bond_setDueDate_2_w2_dropped (G false).
Proof. unfold twin_bond_setDueDate_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_setDueDate_2_w2_dropped_false.

Theorem twin_bond_setDueDate_4_w1_dropped_false : ~ twin_bond_setDueDate_4_w1_dropped (G false).
Proof. unfold twin_bond_setDueDate_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_setDueDate_4_w1_dropped_false.

Theorem twin_bond_setDueDate_4_w1_ahead_false : ~ twin_bond_setDueDate_4_w1_ahead (G false).
Proof. unfold twin_bond_setDueDate_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_setDueDate_4_w1_ahead_false.

Theorem twin_bond_clearDueDate_2_w1_dropped_false : ~ twin_bond_clearDueDate_2_w1_dropped (G false).
Proof. unfold twin_bond_clearDueDate_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_clearDueDate_2_w1_dropped_false.

Theorem twin_bond_clearDueDate_2_w1_ahead_false : ~ twin_bond_clearDueDate_2_w1_ahead (G false).
Proof. unfold twin_bond_clearDueDate_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_clearDueDate_2_w1_ahead_false.

Theorem twin_bond_clearDueDate_2_w2_dropped_false : ~ twin_bond_clearDueDate_2_w2_dropped (G false).
Proof. unfold twin_bond_clearDueDate_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_clearDueDate_2_w2_dropped_false.

Theorem twin_bond_clearDueDate_4_w1_dropped_false : ~ twin_bond_clearDueDate_4_w1_dropped (G false).
Proof. unfold twin_bond_clearDueDate_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_clearDueDate_4_w1_dropped_false.

Theorem twin_bond_clearDueDate_4_w1_ahead_false : ~ twin_bond_clearDueDate_4_w1_ahead (G false).
Proof. unfold twin_bond_clearDueDate_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_clearDueDate_4_w1_ahead_false.

Theorem twin_bond_setReaction_2_w1_dropped_false : ~ twin_bond_setReaction_2_w1_dropped (G false).
Proof. unfold twin_bond_setReaction_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_setReaction_2_w1_dropped_false.

Theorem twin_bond_setReaction_2_w1_ahead_false : ~ twin_bond_setReaction_2_w1_ahead (G false).
Proof. unfold twin_bond_setReaction_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_setReaction_2_w1_ahead_false.

Theorem twin_bond_setReaction_2_w2_dropped_false : ~ twin_bond_setReaction_2_w2_dropped (G false).
Proof. unfold twin_bond_setReaction_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_setReaction_2_w2_dropped_false.

Theorem twin_bond_setReaction_4_w1_dropped_false : ~ twin_bond_setReaction_4_w1_dropped (G false).
Proof. unfold twin_bond_setReaction_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_setReaction_4_w1_dropped_false.

Theorem twin_bond_setReaction_4_w1_ahead_false : ~ twin_bond_setReaction_4_w1_ahead (G false).
Proof. unfold twin_bond_setReaction_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_setReaction_4_w1_ahead_false.

Theorem twin_bond_replaceReaction_2_w1_dropped_false : ~ twin_bond_replaceReaction_2_w1_dropped (G false).
Proof. unfold twin_bond_replaceReaction_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_replaceReaction_2_w1_dropped_false.

Theorem twin_bond_replaceReaction_2_w1_ahead_false : ~ twin_bond_replaceReaction_2_w1_ahead (G false).
Proof. unfold twin_bond_replaceReaction_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_replaceReaction_2_w1_ahead_false.

Theorem twin_bond_replaceReaction_2_w2_dropped_false : ~ twin_bond_replaceReaction_2_w2_dropped (G false).
Proof. unfold twin_bond_replaceReaction_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_replaceReaction_2_w2_dropped_false.

Theorem twin_bond_replaceReaction_4_w1_dropped_false : ~ twin_bond_replaceReaction_4_w1_dropped (G false).
Proof. unfold twin_bond_replaceReaction_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_replaceReaction_4_w1_dropped_false.

Theorem twin_bond_replaceReaction_4_w1_ahead_false : ~ twin_bond_replaceReaction_4_w1_ahead (G false).
Proof. unfold twin_bond_replaceReaction_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_replaceReaction_4_w1_ahead_false.

Theorem twin_bond_replaceReaction_4_w2_dropped_false : ~ twin_bond_replaceReaction_4_w2_dropped (G false).
Proof. unfold twin_bond_replaceReaction_4_w2_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"; "x"]. Qed.
Print Assumptions twin_bond_replaceReaction_4_w2_dropped_false.

Theorem twin_bond_clearReaction_2_w1_dropped_false : ~ twin_bond_clearReaction_2_w1_dropped (G false).
Proof. unfold twin_bond_clearReaction_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_clearReaction_2_w1_dropped_false.

Theorem twin_bond_clearReaction_2_w1_ahead_false : ~ twin_bond_clearReaction_2_w1_ahead (G false).
Proof. unfold twin_bond_clearReaction_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_clearReaction_2_w1_ahead_false.

Theorem twin_bond_clearReaction_2_w2_dropped_false : ~ twin_bond_clearReaction_2_w2_dropped (G false).
Proof. unfold twin_bond_clearReaction_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_clearReaction_2_w2_dropped_false.

Theorem twin_bond_clearReaction_4_w1_dropped_false : ~ twin_bond_clearReaction_4_w1_dropped (G false).
Proof. unfold twin_bond_clearReaction_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_clearReaction_4_w1_dropped_false.

Theorem twin_bond_clearReaction_4_w1_ahead_false : ~ twin_bond_clearReaction_4_w1_ahead (G false).
Proof. unfold twin_bond_clearReaction_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_clearReaction_4_w1_ahead_false.

Theorem twin_bond_clearReaction_4_w2_dropped_false : ~ twin_bond_clearReaction_4_w2_dropped (G false).
Proof. unfold twin_bond_clearReaction_4_w2_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"; "x"]. Qed.
Print Assumptions twin_bond_clearReaction_4_w2_dropped_false.

Theorem twin_bond_clearAnyReaction_2_w1_dropped_false : ~ twin_bond_clearAnyReaction_2_w1_dropped (G false).
Proof. unfold twin_bond_clearAnyReaction_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_clearAnyReaction_2_w1_dropped_false.

Theorem twin_bond_clearAnyReaction_2_w1_ahead_false : ~ twin_bond_clearAnyReaction_2_w1_ahead (G false).
Proof. unfold twin_bond_clearAnyReaction_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_clearAnyReaction_2_w1_ahead_false.

Theorem twin_bond_clearAnyReaction_2_w2_dropped_false : ~ twin_bond_clearAnyReaction_2_w2_dropped (G false).
Proof. unfold twin_bond_clearAnyReaction_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_clearAnyReaction_2_w2_dropped_false.

Theorem twin_bond_clearAnyReaction_4_w1_dropped_false : ~ twin_bond_clearAnyReaction_4_w1_dropped (G false).
Proof. unfold twin_bond_clearAnyReaction_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_clearAnyReaction_4_w1_dropped_false.

Theorem twin_bond_clearAnyReaction_4_w1_ahead_false : ~ twin_bond_clearAnyReaction_4_w1_ahead (G false).
Proof. unfold twin_bond_clearAnyReaction_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_clearAnyReaction_4_w1_ahead_false.

Theorem twin_bond_take_2_w1_dropped_false : ~ twin_bond_take_2_w1_dropped (G false).
Proof. unfold twin_bond_take_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_take_2_w1_dropped_false.

Theorem twin_bond_take_2_w1_ahead_false : ~ twin_bond_take_2_w1_ahead (G false).
Proof. unfold twin_bond_take_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_take_2_w1_ahead_false.

Theorem twin_bond_take_2_w2_dropped_false : ~ twin_bond_take_2_w2_dropped (G false).
Proof. unfold twin_bond_take_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_take_2_w2_dropped_false.

Theorem twin_bond_take_4_w1_dropped_false : ~ twin_bond_take_4_w1_dropped (G false).
Proof. unfold twin_bond_take_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_take_4_w1_dropped_false.

Theorem twin_bond_take_4_w1_ahead_false : ~ twin_bond_take_4_w1_ahead (G false).
Proof. unfold twin_bond_take_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_take_4_w1_ahead_false.

Theorem twin_bond_drop_2_w1_dropped_false : ~ twin_bond_drop_2_w1_dropped (G false).
Proof. unfold twin_bond_drop_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_drop_2_w1_dropped_false.

Theorem twin_bond_drop_2_w1_ahead_false : ~ twin_bond_drop_2_w1_ahead (G false).
Proof. unfold twin_bond_drop_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_drop_2_w1_ahead_false.

Theorem twin_bond_drop_2_w2_dropped_false : ~ twin_bond_drop_2_w2_dropped (G false).
Proof. unfold twin_bond_drop_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_drop_2_w2_dropped_false.

Theorem twin_bond_drop_4_w1_dropped_false : ~ twin_bond_drop_4_w1_dropped (G false).
Proof. unfold twin_bond_drop_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_drop_4_w1_dropped_false.

Theorem twin_bond_drop_4_w1_ahead_false : ~ twin_bond_drop_4_w1_ahead (G false).
Proof. unfold twin_bond_drop_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_drop_4_w1_ahead_false.

Theorem twin_bond_unassign_2_w1_dropped_false : ~ twin_bond_unassign_2_w1_dropped (G false).
Proof. unfold twin_bond_unassign_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_unassign_2_w1_dropped_false.

Theorem twin_bond_unassign_2_w1_ahead_false : ~ twin_bond_unassign_2_w1_ahead (G false).
Proof. unfold twin_bond_unassign_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_unassign_2_w1_ahead_false.

Theorem twin_bond_unassign_2_w2_dropped_false : ~ twin_bond_unassign_2_w2_dropped (G false).
Proof. unfold twin_bond_unassign_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_unassign_2_w2_dropped_false.

Theorem twin_bond_unassign_4_w1_dropped_false : ~ twin_bond_unassign_4_w1_dropped (G false).
Proof. unfold twin_bond_unassign_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_unassign_4_w1_dropped_false.

Theorem twin_bond_unassign_4_w1_ahead_false : ~ twin_bond_unassign_4_w1_ahead (G false).
Proof. unfold twin_bond_unassign_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_unassign_4_w1_ahead_false.

Theorem twin_bond_reassign_2_w1_dropped_false : ~ twin_bond_reassign_2_w1_dropped (G false).
Proof. unfold twin_bond_reassign_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"]. Qed.
Print Assumptions twin_bond_reassign_2_w1_dropped_false.

Theorem twin_bond_reassign_2_w1_ahead_false : ~ twin_bond_reassign_2_w1_ahead (G false).
Proof. unfold twin_bond_reassign_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_reassign_2_w1_ahead_false.

Theorem twin_bond_reassign_2_w2_dropped_false : ~ twin_bond_reassign_2_w2_dropped (G false).
Proof. unfold twin_bond_reassign_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"; "permitted"; "none"; "x"; "x"]. Qed.
Print Assumptions twin_bond_reassign_2_w2_dropped_false.

Theorem twin_bond_reassign_5_w1_dropped_false : ~ twin_bond_reassign_5_w1_dropped (G false).
Proof. unfold twin_bond_reassign_5_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "x"; "absent"; "permitted"]. Qed.
Print Assumptions twin_bond_reassign_5_w1_dropped_false.

Theorem twin_bond_reassign_5_w1_ahead_false : ~ twin_bond_reassign_5_w1_ahead (G false).
Proof. unfold twin_bond_reassign_5_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_reassign_5_w1_ahead_false.

Theorem twin_bond_reassign_5_w2_dropped_false : ~ twin_bond_reassign_5_w2_dropped (G false).
Proof. unfold twin_bond_reassign_5_w2_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "x"; "absent"; "permitted"; "x"]. Qed.
Print Assumptions twin_bond_reassign_5_w2_dropped_false.

Theorem twin_bond_reassign_5_w3_dropped_false : ~ twin_bond_reassign_5_w3_dropped (G false).
Proof. unfold twin_bond_reassign_5_w3_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "x"; "absent"; "permitted"; "assignment"; "x"]. Qed.
Print Assumptions twin_bond_reassign_5_w3_dropped_false.

Theorem twin_bond_complete_2_w1_dropped_false : ~ twin_bond_complete_2_w1_dropped (G false).
Proof. unfold twin_bond_complete_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_complete_2_w1_dropped_false.

Theorem twin_bond_complete_2_w1_ahead_false : ~ twin_bond_complete_2_w1_ahead (G false).
Proof. unfold twin_bond_complete_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_complete_2_w1_ahead_false.

Theorem twin_bond_complete_2_w2_dropped_false : ~ twin_bond_complete_2_w2_dropped (G false).
Proof. unfold twin_bond_complete_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_complete_2_w2_dropped_false.

Theorem twin_bond_complete_4_w1_dropped_false : ~ twin_bond_complete_4_w1_dropped (G false).
Proof. unfold twin_bond_complete_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_complete_4_w1_dropped_false.

Theorem twin_bond_complete_4_w1_ahead_false : ~ twin_bond_complete_4_w1_ahead (G false).
Proof. unfold twin_bond_complete_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_complete_4_w1_ahead_false.

Theorem twin_bond_reopenTask_2_w1_dropped_false : ~ twin_bond_reopenTask_2_w1_dropped (G false).
Proof. unfold twin_bond_reopenTask_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_reopenTask_2_w1_dropped_false.

Theorem twin_bond_reopenTask_2_w1_ahead_false : ~ twin_bond_reopenTask_2_w1_ahead (G false).
Proof. unfold twin_bond_reopenTask_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_reopenTask_2_w1_ahead_false.

Theorem twin_bond_reopenTask_2_w2_dropped_false : ~ twin_bond_reopenTask_2_w2_dropped (G false).
Proof. unfold twin_bond_reopenTask_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_reopenTask_2_w2_dropped_false.

Theorem twin_bond_reopenTask_4_w1_dropped_false : ~ twin_bond_reopenTask_4_w1_dropped (G false).
Proof. unfold twin_bond_reopenTask_4_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_bond_reopenTask_4_w1_dropped_false.

Theorem twin_bond_reopenTask_4_w1_ahead_false : ~ twin_bond_reopenTask_4_w1_ahead (G false).
Proof. unfold twin_bond_reopenTask_4_w1_ahead. refute_bond false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_bond_reopenTask_4_w1_ahead_false.

Theorem twin_bond_invite_4_w1_dropped_false : ~ twin_bond_invite_4_w1_dropped (G true).
Proof. unfold twin_bond_invite_4_w1_dropped. refute_bond true ["valid"; "x"; "permitted"; "x"; "none"; "none"; "x"]. Qed.
Print Assumptions twin_bond_invite_4_w1_dropped_false.

Theorem twin_bond_invite_4_w1_ahead_false : ~ twin_bond_invite_4_w1_ahead (G true).
Proof. unfold twin_bond_invite_4_w1_ahead. refute_bond true ["valid"; "x"; "permitted"; "x"]. Qed.
Print Assumptions twin_bond_invite_4_w1_ahead_false.

Theorem twin_bond_invite_4_w2_dropped_false : ~ twin_bond_invite_4_w2_dropped (G true).
Proof. unfold twin_bond_invite_4_w2_dropped. refute_bond true ["valid"; "x"; "permitted"; "x"; "none"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_invite_4_w2_dropped_false.

Theorem twin_bond_accept_5_w1_dropped_false : ~ twin_bond_accept_5_w1_dropped (G false).
Proof. unfold twin_bond_accept_5_w1_dropped. refute_bond false ["valid"; "x"; "x"; "x"; "none"]. Qed.
Print Assumptions twin_bond_accept_5_w1_dropped_false.

Theorem twin_bond_accept_5_w1_ahead_false : ~ twin_bond_accept_5_w1_ahead (G false).
Proof. unfold twin_bond_accept_5_w1_ahead. refute_bond false ["valid"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_accept_5_w1_ahead_false.

Theorem twin_bond_acceptAndSignUp_7_w1_dropped_false : ~ twin_bond_acceptAndSignUp_7_w1_dropped (G false).
Proof. unfold twin_bond_acceptAndSignUp_7_w1_dropped. refute_bond false ["x"; "x"; "x"; "x"; "x"; "x"; "none"]. Qed.
Print Assumptions twin_bond_acceptAndSignUp_7_w1_dropped_false.

Theorem twin_bond_acceptAndSignUp_7_w1_ahead_false : ~ twin_bond_acceptAndSignUp_7_w1_ahead (G false).
Proof. unfold twin_bond_acceptAndSignUp_7_w1_ahead. refute_bond false ["x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_acceptAndSignUp_7_w1_ahead_false.

Theorem twin_bond_readList_2_w1_dropped_false : ~ twin_bond_readList_2_w1_dropped (G false).
Proof. unfold twin_bond_readList_2_w1_dropped. refute_bond false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions twin_bond_readList_2_w1_dropped_false.

Theorem twin_bond_readList_2_w1_ahead_false : ~ twin_bond_readList_2_w1_ahead (G false).
Proof. unfold twin_bond_readList_2_w1_ahead. refute_bond false ["valid"; "permitted"]. Qed.
Print Assumptions twin_bond_readList_2_w1_ahead_false.

Theorem twin_bond_readList_2_w2_dropped_false : ~ twin_bond_readList_2_w2_dropped (G false).
Proof. unfold twin_bond_readList_2_w2_dropped. refute_bond false ["valid"; "permitted"; "none"; "x"]. Qed.
Print Assumptions twin_bond_readList_2_w2_dropped_false.

Theorem twin_bond_addAgent_5_w1_dropped_false : ~ twin_bond_addAgent_5_w1_dropped (G false).
Proof. unfold twin_bond_addAgent_5_w1_dropped. refute_bond false ["valid"; "x"; "permitted"; "permitted"; "x"; "none"; "x"; "x"]. Qed.
Print Assumptions twin_bond_addAgent_5_w1_dropped_false.

Theorem twin_bond_addAgent_5_w1_ahead_false : ~ twin_bond_addAgent_5_w1_ahead (G false).
Proof. unfold twin_bond_addAgent_5_w1_ahead. refute_bond false ["valid"; "x"; "permitted"; "permitted"; "x"]. Qed.
Print Assumptions twin_bond_addAgent_5_w1_ahead_false.

Theorem twin_bond_removeAgent_4_w1_dropped_false : ~ twin_bond_removeAgent_4_w1_dropped (G false).
Proof. unfold twin_bond_removeAgent_4_w1_dropped. refute_bond false ["valid"; "x"; "permitted"; "permitted"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_removeAgent_4_w1_dropped_false.

Theorem twin_bond_removeAgent_4_w1_ahead_false : ~ twin_bond_removeAgent_4_w1_ahead (G false).
Proof. unfold twin_bond_removeAgent_4_w1_ahead. refute_bond false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_bond_removeAgent_4_w1_ahead_false.

Theorem twin_bond_removeAgent_4_w2_dropped_false : ~ twin_bond_removeAgent_4_w2_dropped (G false).
Proof. unfold twin_bond_removeAgent_4_w2_dropped. refute_bond false ["valid"; "x"; "permitted"; "permitted"; "none"; "x"; "x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_removeAgent_4_w2_dropped_false.

Theorem twin_bond_removeAgent_4_w3_dropped_false : ~ twin_bond_removeAgent_4_w3_dropped (G false).
Proof. unfold twin_bond_removeAgent_4_w3_dropped. refute_bond false ["valid"; "x"; "permitted"; "permitted"; "none"; "x"; "x"; "x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_removeAgent_4_w3_dropped_false.

Theorem twin_bond_leaveList_3_w1_dropped_false : ~ twin_bond_leaveList_3_w1_dropped (G false).
Proof. unfold twin_bond_leaveList_3_w1_dropped. refute_bond false ["valid"; "permitted"; "x"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_leaveList_3_w1_dropped_false.

Theorem twin_bond_leaveList_3_w1_ahead_false : ~ twin_bond_leaveList_3_w1_ahead (G false).
Proof. unfold twin_bond_leaveList_3_w1_ahead. refute_bond false ["valid"; "permitted"; "x"]. Qed.
Print Assumptions twin_bond_leaveList_3_w1_ahead_false.

Theorem twin_bond_leaveList_3_w2_dropped_false : ~ twin_bond_leaveList_3_w2_dropped (G false).
Proof. unfold twin_bond_leaveList_3_w2_dropped. refute_bond false ["valid"; "permitted"; "x"; "none"; "x"; "x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_leaveList_3_w2_dropped_false.

Theorem twin_bond_removePerson_4_w1_dropped_false : ~ twin_bond_removePerson_4_w1_dropped (G false).
Proof. unfold twin_bond_removePerson_4_w1_dropped. refute_bond false ["valid"; "x"; "permitted"; "x"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_removePerson_4_w1_dropped_false.

Theorem twin_bond_removePerson_4_w1_ahead_false : ~ twin_bond_removePerson_4_w1_ahead (G false).
Proof. unfold twin_bond_removePerson_4_w1_ahead. refute_bond false ["valid"; "x"; "permitted"; "x"]. Qed.
Print Assumptions twin_bond_removePerson_4_w1_ahead_false.

Theorem twin_bond_removePerson_4_w2_dropped_false : ~ twin_bond_removePerson_4_w2_dropped (G false).
Proof. unfold twin_bond_removePerson_4_w2_dropped. refute_bond false ["valid"; "x"; "permitted"; "x"; "none"; "x"; "x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_removePerson_4_w2_dropped_false.

Theorem twin_bond_removePerson_4_w3_dropped_false : ~ twin_bond_removePerson_4_w3_dropped (G false).
Proof. unfold twin_bond_removePerson_4_w3_dropped. refute_bond false ["valid"; "x"; "permitted"; "x"; "none"; "x"; "x"; "x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_bond_removePerson_4_w3_dropped_false.

