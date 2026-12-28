(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_twins key_form key_witness shared_todo_twin_statements.
Import ListNotations. Open Scope string_scope.

Goal twin_key_renameList_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_renameList_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_renameList_4_dropped_false : ~ twin_key_renameList_4_dropped.
Proof. unfold twin_key_renameList_4_dropped. refute_kept false ["valid"; "x"; "permitted"; "x"; "none"]. Qed.
Print Assumptions twin_key_renameList_4_dropped_false.

Theorem twin_key_renameList_4_ahead_false : ~ twin_key_renameList_4_ahead.
Proof. unfold twin_key_renameList_4_ahead. refute_precedes false ["valid"; "x"; "permitted"; "x"]. Qed.
Print Assumptions twin_key_renameList_4_ahead_false.

Goal twin_key_renameList_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_renameList_4_value_false : ~ twin_key_renameList_4_value.
Proof. unfold twin_key_renameList_4_value. refute_same false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_renameList_4_value_false.

Goal twin_key_renameList_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_renameList_4_read_false : ~ twin_key_renameList_4_read.
Proof. unfold twin_key_renameList_4_read. refute_same false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_renameList_4_read_false.

Goal twin_key_addTask_3_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_addTask_3_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_addTask_3_dropped_false : ~ twin_key_addTask_3_dropped.
Proof. unfold twin_key_addTask_3_dropped. refute_kept false ["valid"; "x"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_addTask_3_dropped_false.

Theorem twin_key_addTask_3_ahead_false : ~ twin_key_addTask_3_ahead.
Proof. unfold twin_key_addTask_3_ahead. refute_precedes false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_key_addTask_3_ahead_false.

Goal twin_key_addTask_3_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_addTask_3_value_false : ~ twin_key_addTask_3_value.
Proof. unfold twin_key_addTask_3_value. refute_same false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_addTask_3_value_false.

Goal twin_key_addTask_3_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_addTask_3_read_false : ~ twin_key_addTask_3_read.
Proof. unfold twin_key_addTask_3_read. refute_same false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_addTask_3_read_false.

Goal twin_key_editTask_3_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_editTask_3_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_editTask_3_dropped_false : ~ twin_key_editTask_3_dropped.
Proof. unfold twin_key_editTask_3_dropped. refute_kept false ["valid"; "x"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_editTask_3_dropped_false.

Theorem twin_key_editTask_3_ahead_false : ~ twin_key_editTask_3_ahead.
Proof. unfold twin_key_editTask_3_ahead. refute_precedes false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_key_editTask_3_ahead_false.

Goal twin_key_editTask_3_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_editTask_3_value_false : ~ twin_key_editTask_3_value.
Proof. unfold twin_key_editTask_3_value. refute_same false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_editTask_3_value_false.

Goal twin_key_editTask_3_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_editTask_3_read_false : ~ twin_key_editTask_3_read.
Proof. unfold twin_key_editTask_3_read. refute_same false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_editTask_3_read_false.

Goal twin_key_editTask_5_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_editTask_5_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_editTask_5_dropped_false : ~ twin_key_editTask_5_dropped.
Proof. unfold twin_key_editTask_5_dropped. refute_kept false ["valid"; "x"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_editTask_5_dropped_false.

Theorem twin_key_editTask_5_ahead_false : ~ twin_key_editTask_5_ahead.
Proof. unfold twin_key_editTask_5_ahead. refute_precedes false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_editTask_5_ahead_false.

Goal twin_key_editTask_5_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_editTask_5_value_false : ~ twin_key_editTask_5_value.
Proof. unfold twin_key_editTask_5_value. refute_held false ["valid"; "x"; "permitted"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_editTask_5_value_false.

Goal twin_key_editTask_5_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_editTask_5_read_false : ~ twin_key_editTask_5_read.
Proof. unfold twin_key_editTask_5_read. refute_held false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_editTask_5_read_false.

Goal twin_key_moveTask_3_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_moveTask_3_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_moveTask_3_dropped_false : ~ twin_key_moveTask_3_dropped.
Proof. unfold twin_key_moveTask_3_dropped. refute_kept false ["valid"; "x"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_moveTask_3_dropped_false.

Theorem twin_key_moveTask_3_ahead_false : ~ twin_key_moveTask_3_ahead.
Proof. unfold twin_key_moveTask_3_ahead. refute_precedes false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_key_moveTask_3_ahead_false.

Goal twin_key_moveTask_3_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_moveTask_3_value_false : ~ twin_key_moveTask_3_value.
Proof. unfold twin_key_moveTask_3_value. refute_same false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_moveTask_3_value_false.

Goal twin_key_moveTask_3_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_moveTask_3_read_false : ~ twin_key_moveTask_3_read.
Proof. unfold twin_key_moveTask_3_read. refute_same false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_moveTask_3_read_false.

Goal twin_key_moveTask_5_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_moveTask_5_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_moveTask_5_dropped_false : ~ twin_key_moveTask_5_dropped.
Proof. unfold twin_key_moveTask_5_dropped. refute_kept false ["valid"; "x"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_moveTask_5_dropped_false.

Theorem twin_key_moveTask_5_ahead_false : ~ twin_key_moveTask_5_ahead.
Proof. unfold twin_key_moveTask_5_ahead. refute_precedes false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_moveTask_5_ahead_false.

Goal twin_key_moveTask_5_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_moveTask_5_value_false : ~ twin_key_moveTask_5_value.
Proof. unfold twin_key_moveTask_5_value. refute_held false ["valid"; "x"; "permitted"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_moveTask_5_value_false.

Goal twin_key_moveTask_5_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_moveTask_5_read_false : ~ twin_key_moveTask_5_read.
Proof. unfold twin_key_moveTask_5_read. refute_held false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_moveTask_5_read_false.

Goal twin_key_deleteTask_3_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_deleteTask_3_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_deleteTask_3_dropped_false : ~ twin_key_deleteTask_3_dropped.
Proof. unfold twin_key_deleteTask_3_dropped. refute_kept false ["valid"; "x"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_deleteTask_3_dropped_false.

Theorem twin_key_deleteTask_3_ahead_false : ~ twin_key_deleteTask_3_ahead.
Proof. unfold twin_key_deleteTask_3_ahead. refute_precedes false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_key_deleteTask_3_ahead_false.

Goal twin_key_deleteTask_3_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_deleteTask_3_value_false : ~ twin_key_deleteTask_3_value.
Proof. unfold twin_key_deleteTask_3_value. refute_same false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_deleteTask_3_value_false.

Goal twin_key_deleteTask_3_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_deleteTask_3_read_false : ~ twin_key_deleteTask_3_read.
Proof. unfold twin_key_deleteTask_3_read. refute_same false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_deleteTask_3_read_false.

Goal twin_key_deleteTask_5_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_deleteTask_5_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_deleteTask_5_dropped_false : ~ twin_key_deleteTask_5_dropped.
Proof. unfold twin_key_deleteTask_5_dropped. refute_kept false ["valid"; "x"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_deleteTask_5_dropped_false.

Theorem twin_key_deleteTask_5_ahead_false : ~ twin_key_deleteTask_5_ahead.
Proof. unfold twin_key_deleteTask_5_ahead. refute_precedes false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_deleteTask_5_ahead_false.

Goal twin_key_deleteTask_5_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_deleteTask_5_value_false : ~ twin_key_deleteTask_5_value.
Proof. unfold twin_key_deleteTask_5_value. refute_held false ["valid"; "x"; "permitted"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_deleteTask_5_value_false.

Goal twin_key_deleteTask_5_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_deleteTask_5_read_false : ~ twin_key_deleteTask_5_read.
Proof. unfold twin_key_deleteTask_5_read. refute_held false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_deleteTask_5_read_false.

Goal twin_key_restoreTask_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_restoreTask_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_restoreTask_4_dropped_false : ~ twin_key_restoreTask_4_dropped.
Proof. unfold twin_key_restoreTask_4_dropped. refute_kept false ["valid"; "x"; "permitted"; "x"; "none"]. Qed.
Print Assumptions twin_key_restoreTask_4_dropped_false.

Theorem twin_key_restoreTask_4_ahead_false : ~ twin_key_restoreTask_4_ahead.
Proof. unfold twin_key_restoreTask_4_ahead. refute_precedes false ["valid"; "x"; "permitted"; "x"]. Qed.
Print Assumptions twin_key_restoreTask_4_ahead_false.

Goal twin_key_restoreTask_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_restoreTask_4_value_false : ~ twin_key_restoreTask_4_value.
Proof. unfold twin_key_restoreTask_4_value. refute_same false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_restoreTask_4_value_false.

Goal twin_key_restoreTask_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_restoreTask_4_read_false : ~ twin_key_restoreTask_4_read.
Proof. unfold twin_key_restoreTask_4_read. refute_same false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_restoreTask_4_read_false.

Goal twin_key_restoreTask_5_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_restoreTask_5_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_restoreTask_5_dropped_false : ~ twin_key_restoreTask_5_dropped.
Proof. unfold twin_key_restoreTask_5_dropped. refute_kept false ["valid"; "x"; "permitted"; "x"; "x"; "other"]. Qed.
Print Assumptions twin_key_restoreTask_5_dropped_false.

Theorem twin_key_restoreTask_5_ahead_false : ~ twin_key_restoreTask_5_ahead.
Proof. unfold twin_key_restoreTask_5_ahead. refute_precedes false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_restoreTask_5_ahead_false.

Goal twin_key_restoreTask_5_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_restoreTask_5_value_false : ~ twin_key_restoreTask_5_value.
Proof. unfold twin_key_restoreTask_5_value. refute_held false ["valid"; "x"; "permitted"; "x"; "x"; "another value"; "x"]. Qed.
Print Assumptions twin_key_restoreTask_5_value_false.

Goal twin_key_restoreTask_5_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_restoreTask_5_read_false : ~ twin_key_restoreTask_5_read.
Proof. unfold twin_key_restoreTask_5_read. refute_held false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_restoreTask_5_read_false.

Goal twin_key_moveToList_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_moveToList_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_moveToList_4_dropped_false : ~ twin_key_moveToList_4_dropped.
Proof. unfold twin_key_moveToList_4_dropped. refute_kept true ["valid"; "x"; "permitted"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_moveToList_4_dropped_false.

Theorem twin_key_moveToList_4_ahead_false : ~ twin_key_moveToList_4_ahead.
Proof. unfold twin_key_moveToList_4_ahead. refute_precedes true ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_key_moveToList_4_ahead_false.

Goal twin_key_moveToList_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_moveToList_4_value_false : ~ twin_key_moveToList_4_value.
Proof. unfold twin_key_moveToList_4_value. refute_same true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_moveToList_4_value_false.

Goal twin_key_moveToList_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_moveToList_4_read_false : ~ twin_key_moveToList_4_read.
Proof. unfold twin_key_moveToList_4_read. refute_same true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_moveToList_4_read_false.

Goal twin_key_moveToList_5_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_moveToList_5_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_moveToList_5_dropped_false : ~ twin_key_moveToList_5_dropped.
Proof. unfold twin_key_moveToList_5_dropped. refute_kept true ["valid"; "x"; "permitted"; "permitted"; "x"; "none"]. Qed.
Print Assumptions twin_key_moveToList_5_dropped_false.

Theorem twin_key_moveToList_5_ahead_false : ~ twin_key_moveToList_5_ahead.
Proof. unfold twin_key_moveToList_5_ahead. refute_precedes true ["valid"; "x"; "permitted"; "permitted"; "x"]. Qed.
Print Assumptions twin_key_moveToList_5_ahead_false.

Goal twin_key_moveToList_5_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_moveToList_5_value_false : ~ twin_key_moveToList_5_value.
Proof. unfold twin_key_moveToList_5_value. refute_same true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "task id"]. Qed.
Print Assumptions twin_key_moveToList_5_value_false.

Goal twin_key_moveToList_5_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_moveToList_5_read_false : ~ twin_key_moveToList_5_read.
Proof. unfold twin_key_moveToList_5_read. refute_same true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "task id"]. Qed.
Print Assumptions twin_key_moveToList_5_read_false.

Goal twin_key_moveToList_7_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_moveToList_7_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_moveToList_7_dropped_false : ~ twin_key_moveToList_7_dropped.
Proof. unfold twin_key_moveToList_7_dropped. refute_kept true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_moveToList_7_dropped_false.

Theorem twin_key_moveToList_7_ahead_false : ~ twin_key_moveToList_7_ahead.
Proof. unfold twin_key_moveToList_7_ahead. refute_precedes true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_moveToList_7_ahead_false.

Goal twin_key_moveToList_7_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_moveToList_7_value_false : ~ twin_key_moveToList_7_value.
Proof. unfold twin_key_moveToList_7_value. refute_held true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_moveToList_7_value_false.

Goal twin_key_moveToList_7_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_moveToList_7_read_false : ~ twin_key_moveToList_7_read.
Proof. unfold twin_key_moveToList_7_read. refute_held true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "task id"]. Qed.
Print Assumptions twin_key_moveToList_7_read_false.

Goal twin_key_setDueDate_3_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_setDueDate_3_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_setDueDate_3_dropped_false : ~ twin_key_setDueDate_3_dropped.
Proof. unfold twin_key_setDueDate_3_dropped. refute_kept false ["valid"; "x"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_setDueDate_3_dropped_false.

Theorem twin_key_setDueDate_3_ahead_false : ~ twin_key_setDueDate_3_ahead.
Proof. unfold twin_key_setDueDate_3_ahead. refute_precedes false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_key_setDueDate_3_ahead_false.

Goal twin_key_setDueDate_3_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_setDueDate_3_value_false : ~ twin_key_setDueDate_3_value.
Proof. unfold twin_key_setDueDate_3_value. refute_same false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_setDueDate_3_value_false.

Goal twin_key_setDueDate_3_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_setDueDate_3_read_false : ~ twin_key_setDueDate_3_read.
Proof. unfold twin_key_setDueDate_3_read. refute_same false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_setDueDate_3_read_false.

Goal twin_key_setDueDate_5_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_setDueDate_5_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_setDueDate_5_dropped_false : ~ twin_key_setDueDate_5_dropped.
Proof. unfold twin_key_setDueDate_5_dropped. refute_kept false ["valid"; "x"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_setDueDate_5_dropped_false.

Theorem twin_key_setDueDate_5_ahead_false : ~ twin_key_setDueDate_5_ahead.
Proof. unfold twin_key_setDueDate_5_ahead. refute_precedes false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_setDueDate_5_ahead_false.

Goal twin_key_setDueDate_5_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_setDueDate_5_value_false : ~ twin_key_setDueDate_5_value.
Proof. unfold twin_key_setDueDate_5_value. refute_held false ["valid"; "x"; "permitted"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_setDueDate_5_value_false.

Goal twin_key_setDueDate_5_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_setDueDate_5_read_false : ~ twin_key_setDueDate_5_read.
Proof. unfold twin_key_setDueDate_5_read. refute_held false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_setDueDate_5_read_false.

Goal twin_key_clearDueDate_3_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_clearDueDate_3_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_clearDueDate_3_dropped_false : ~ twin_key_clearDueDate_3_dropped.
Proof. unfold twin_key_clearDueDate_3_dropped. refute_kept false ["valid"; "x"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_clearDueDate_3_dropped_false.

Theorem twin_key_clearDueDate_3_ahead_false : ~ twin_key_clearDueDate_3_ahead.
Proof. unfold twin_key_clearDueDate_3_ahead. refute_precedes false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_key_clearDueDate_3_ahead_false.

Goal twin_key_clearDueDate_3_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_clearDueDate_3_value_false : ~ twin_key_clearDueDate_3_value.
Proof. unfold twin_key_clearDueDate_3_value. refute_same false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_clearDueDate_3_value_false.

Goal twin_key_clearDueDate_3_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_clearDueDate_3_read_false : ~ twin_key_clearDueDate_3_read.
Proof. unfold twin_key_clearDueDate_3_read. refute_same false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_clearDueDate_3_read_false.

Goal twin_key_clearDueDate_5_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_clearDueDate_5_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_clearDueDate_5_dropped_false : ~ twin_key_clearDueDate_5_dropped.
Proof. unfold twin_key_clearDueDate_5_dropped. refute_kept false ["valid"; "x"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_clearDueDate_5_dropped_false.

Theorem twin_key_clearDueDate_5_ahead_false : ~ twin_key_clearDueDate_5_ahead.
Proof. unfold twin_key_clearDueDate_5_ahead. refute_precedes false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_clearDueDate_5_ahead_false.

Goal twin_key_clearDueDate_5_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_clearDueDate_5_value_false : ~ twin_key_clearDueDate_5_value.
Proof. unfold twin_key_clearDueDate_5_value. refute_held false ["valid"; "x"; "permitted"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_clearDueDate_5_value_false.

Goal twin_key_clearDueDate_5_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_clearDueDate_5_read_false : ~ twin_key_clearDueDate_5_read.
Proof. unfold twin_key_clearDueDate_5_read. refute_held false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_clearDueDate_5_read_false.

Goal twin_key_setReaction_2_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_setReaction_2_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_setReaction_2_dropped_false : ~ twin_key_setReaction_2_dropped.
Proof. unfold twin_key_setReaction_2_dropped. refute_kept false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_setReaction_2_dropped_false.

Theorem twin_key_setReaction_2_ahead_false : ~ twin_key_setReaction_2_ahead.
Proof. unfold twin_key_setReaction_2_ahead. refute_precedes false ["valid"; "permitted"]. Qed.
Print Assumptions twin_key_setReaction_2_ahead_false.

Goal twin_key_setReaction_2_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_setReaction_2_value_false : ~ twin_key_setReaction_2_value.
Proof. unfold twin_key_setReaction_2_value. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_setReaction_2_value_false.

Goal twin_key_setReaction_2_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_setReaction_2_read_false : ~ twin_key_setReaction_2_read.
Proof. unfold twin_key_setReaction_2_read. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_setReaction_2_read_false.

Goal twin_key_setReaction_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_setReaction_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_setReaction_4_dropped_false : ~ twin_key_setReaction_4_dropped.
Proof. unfold twin_key_setReaction_4_dropped. refute_kept false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_setReaction_4_dropped_false.

Theorem twin_key_setReaction_4_ahead_false : ~ twin_key_setReaction_4_ahead.
Proof. unfold twin_key_setReaction_4_ahead. refute_precedes false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_setReaction_4_ahead_false.

Goal twin_key_setReaction_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_setReaction_4_value_false : ~ twin_key_setReaction_4_value.
Proof. unfold twin_key_setReaction_4_value. refute_held false ["valid"; "permitted"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_setReaction_4_value_false.

Goal twin_key_setReaction_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_setReaction_4_read_false : ~ twin_key_setReaction_4_read.
Proof. unfold twin_key_setReaction_4_read. refute_held false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_setReaction_4_read_false.

Goal twin_key_replaceReaction_2_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_replaceReaction_2_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_replaceReaction_2_dropped_false : ~ twin_key_replaceReaction_2_dropped.
Proof. unfold twin_key_replaceReaction_2_dropped. refute_kept false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_replaceReaction_2_dropped_false.

Theorem twin_key_replaceReaction_2_ahead_false : ~ twin_key_replaceReaction_2_ahead.
Proof. unfold twin_key_replaceReaction_2_ahead. refute_precedes false ["valid"; "permitted"]. Qed.
Print Assumptions twin_key_replaceReaction_2_ahead_false.

Goal twin_key_replaceReaction_2_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_replaceReaction_2_value_false : ~ twin_key_replaceReaction_2_value.
Proof. unfold twin_key_replaceReaction_2_value. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_replaceReaction_2_value_false.

Goal twin_key_replaceReaction_2_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_replaceReaction_2_read_false : ~ twin_key_replaceReaction_2_read.
Proof. unfold twin_key_replaceReaction_2_read. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_replaceReaction_2_read_false.

Goal twin_key_replaceReaction_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_replaceReaction_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_replaceReaction_4_dropped_false : ~ twin_key_replaceReaction_4_dropped.
Proof. unfold twin_key_replaceReaction_4_dropped. refute_kept false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_replaceReaction_4_dropped_false.

Theorem twin_key_replaceReaction_4_ahead_false : ~ twin_key_replaceReaction_4_ahead.
Proof. unfold twin_key_replaceReaction_4_ahead. refute_precedes false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_replaceReaction_4_ahead_false.

Goal twin_key_replaceReaction_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_replaceReaction_4_value_false : ~ twin_key_replaceReaction_4_value.
Proof. unfold twin_key_replaceReaction_4_value. refute_held false ["valid"; "permitted"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_replaceReaction_4_value_false.

Goal twin_key_replaceReaction_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_replaceReaction_4_read_false : ~ twin_key_replaceReaction_4_read.
Proof. unfold twin_key_replaceReaction_4_read. refute_held false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_replaceReaction_4_read_false.

Goal twin_key_clearReaction_2_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_clearReaction_2_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_clearReaction_2_dropped_false : ~ twin_key_clearReaction_2_dropped.
Proof. unfold twin_key_clearReaction_2_dropped. refute_kept false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_clearReaction_2_dropped_false.

Theorem twin_key_clearReaction_2_ahead_false : ~ twin_key_clearReaction_2_ahead.
Proof. unfold twin_key_clearReaction_2_ahead. refute_precedes false ["valid"; "permitted"]. Qed.
Print Assumptions twin_key_clearReaction_2_ahead_false.

Goal twin_key_clearReaction_2_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_clearReaction_2_value_false : ~ twin_key_clearReaction_2_value.
Proof. unfold twin_key_clearReaction_2_value. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_clearReaction_2_value_false.

Goal twin_key_clearReaction_2_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_clearReaction_2_read_false : ~ twin_key_clearReaction_2_read.
Proof. unfold twin_key_clearReaction_2_read. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_clearReaction_2_read_false.

Goal twin_key_clearReaction_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_clearReaction_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_clearReaction_4_dropped_false : ~ twin_key_clearReaction_4_dropped.
Proof. unfold twin_key_clearReaction_4_dropped. refute_kept false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_clearReaction_4_dropped_false.

Theorem twin_key_clearReaction_4_ahead_false : ~ twin_key_clearReaction_4_ahead.
Proof. unfold twin_key_clearReaction_4_ahead. refute_precedes false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_clearReaction_4_ahead_false.

Goal twin_key_clearReaction_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_clearReaction_4_value_false : ~ twin_key_clearReaction_4_value.
Proof. unfold twin_key_clearReaction_4_value. refute_held false ["valid"; "permitted"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_clearReaction_4_value_false.

Goal twin_key_clearReaction_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_clearReaction_4_read_false : ~ twin_key_clearReaction_4_read.
Proof. unfold twin_key_clearReaction_4_read. refute_held false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_clearReaction_4_read_false.

Goal twin_key_clearAnyReaction_2_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_clearAnyReaction_2_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_clearAnyReaction_2_dropped_false : ~ twin_key_clearAnyReaction_2_dropped.
Proof. unfold twin_key_clearAnyReaction_2_dropped. refute_kept false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_clearAnyReaction_2_dropped_false.

Theorem twin_key_clearAnyReaction_2_ahead_false : ~ twin_key_clearAnyReaction_2_ahead.
Proof. unfold twin_key_clearAnyReaction_2_ahead. refute_precedes false ["valid"; "permitted"]. Qed.
Print Assumptions twin_key_clearAnyReaction_2_ahead_false.

Goal twin_key_clearAnyReaction_2_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_clearAnyReaction_2_value_false : ~ twin_key_clearAnyReaction_2_value.
Proof. unfold twin_key_clearAnyReaction_2_value. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_clearAnyReaction_2_value_false.

Goal twin_key_clearAnyReaction_2_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_clearAnyReaction_2_read_false : ~ twin_key_clearAnyReaction_2_read.
Proof. unfold twin_key_clearAnyReaction_2_read. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_clearAnyReaction_2_read_false.

Goal twin_key_clearAnyReaction_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_clearAnyReaction_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_clearAnyReaction_4_dropped_false : ~ twin_key_clearAnyReaction_4_dropped.
Proof. unfold twin_key_clearAnyReaction_4_dropped. refute_kept false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_clearAnyReaction_4_dropped_false.

Theorem twin_key_clearAnyReaction_4_ahead_false : ~ twin_key_clearAnyReaction_4_ahead.
Proof. unfold twin_key_clearAnyReaction_4_ahead. refute_precedes false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_clearAnyReaction_4_ahead_false.

Goal twin_key_clearAnyReaction_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_clearAnyReaction_4_value_false : ~ twin_key_clearAnyReaction_4_value.
Proof. unfold twin_key_clearAnyReaction_4_value. refute_held false ["valid"; "permitted"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_clearAnyReaction_4_value_false.

Goal twin_key_clearAnyReaction_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_clearAnyReaction_4_read_false : ~ twin_key_clearAnyReaction_4_read.
Proof. unfold twin_key_clearAnyReaction_4_read. refute_held false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_clearAnyReaction_4_read_false.

Goal twin_key_take_2_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_take_2_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_take_2_dropped_false : ~ twin_key_take_2_dropped.
Proof. unfold twin_key_take_2_dropped. refute_kept false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_take_2_dropped_false.

Theorem twin_key_take_2_ahead_false : ~ twin_key_take_2_ahead.
Proof. unfold twin_key_take_2_ahead. refute_precedes false ["valid"; "permitted"]. Qed.
Print Assumptions twin_key_take_2_ahead_false.

Goal twin_key_take_2_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_take_2_value_false : ~ twin_key_take_2_value.
Proof. unfold twin_key_take_2_value. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_take_2_value_false.

Goal twin_key_take_2_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_take_2_read_false : ~ twin_key_take_2_read.
Proof. unfold twin_key_take_2_read. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_take_2_read_false.

Goal twin_key_take_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_take_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_take_4_dropped_false : ~ twin_key_take_4_dropped.
Proof. unfold twin_key_take_4_dropped. refute_kept false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_take_4_dropped_false.

Theorem twin_key_take_4_ahead_false : ~ twin_key_take_4_ahead.
Proof. unfold twin_key_take_4_ahead. refute_precedes false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_take_4_ahead_false.

Goal twin_key_take_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_take_4_value_false : ~ twin_key_take_4_value.
Proof. unfold twin_key_take_4_value. refute_held false ["valid"; "permitted"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_take_4_value_false.

Goal twin_key_take_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_take_4_read_false : ~ twin_key_take_4_read.
Proof. unfold twin_key_take_4_read. refute_held false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_take_4_read_false.

Goal twin_key_drop_2_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_drop_2_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_drop_2_dropped_false : ~ twin_key_drop_2_dropped.
Proof. unfold twin_key_drop_2_dropped. refute_kept false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_drop_2_dropped_false.

Theorem twin_key_drop_2_ahead_false : ~ twin_key_drop_2_ahead.
Proof. unfold twin_key_drop_2_ahead. refute_precedes false ["valid"; "permitted"]. Qed.
Print Assumptions twin_key_drop_2_ahead_false.

Goal twin_key_drop_2_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_drop_2_value_false : ~ twin_key_drop_2_value.
Proof. unfold twin_key_drop_2_value. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_drop_2_value_false.

Goal twin_key_drop_2_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_drop_2_read_false : ~ twin_key_drop_2_read.
Proof. unfold twin_key_drop_2_read. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_drop_2_read_false.

Goal twin_key_drop_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_drop_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_drop_4_dropped_false : ~ twin_key_drop_4_dropped.
Proof. unfold twin_key_drop_4_dropped. refute_kept false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_drop_4_dropped_false.

Theorem twin_key_drop_4_ahead_false : ~ twin_key_drop_4_ahead.
Proof. unfold twin_key_drop_4_ahead. refute_precedes false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_drop_4_ahead_false.

Goal twin_key_drop_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_drop_4_value_false : ~ twin_key_drop_4_value.
Proof. unfold twin_key_drop_4_value. refute_held false ["valid"; "permitted"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_drop_4_value_false.

Goal twin_key_drop_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_drop_4_read_false : ~ twin_key_drop_4_read.
Proof. unfold twin_key_drop_4_read. refute_held false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_drop_4_read_false.

Goal twin_key_unassign_2_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_unassign_2_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_unassign_2_dropped_false : ~ twin_key_unassign_2_dropped.
Proof. unfold twin_key_unassign_2_dropped. refute_kept false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_unassign_2_dropped_false.

Theorem twin_key_unassign_2_ahead_false : ~ twin_key_unassign_2_ahead.
Proof. unfold twin_key_unassign_2_ahead. refute_precedes false ["valid"; "permitted"]. Qed.
Print Assumptions twin_key_unassign_2_ahead_false.

Goal twin_key_unassign_2_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_unassign_2_value_false : ~ twin_key_unassign_2_value.
Proof. unfold twin_key_unassign_2_value. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_unassign_2_value_false.

Goal twin_key_unassign_2_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_unassign_2_read_false : ~ twin_key_unassign_2_read.
Proof. unfold twin_key_unassign_2_read. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_unassign_2_read_false.

Goal twin_key_unassign_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_unassign_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_unassign_4_dropped_false : ~ twin_key_unassign_4_dropped.
Proof. unfold twin_key_unassign_4_dropped. refute_kept false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_unassign_4_dropped_false.

Theorem twin_key_unassign_4_ahead_false : ~ twin_key_unassign_4_ahead.
Proof. unfold twin_key_unassign_4_ahead. refute_precedes false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_unassign_4_ahead_false.

Goal twin_key_unassign_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_unassign_4_value_false : ~ twin_key_unassign_4_value.
Proof. unfold twin_key_unassign_4_value. refute_held false ["valid"; "permitted"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_unassign_4_value_false.

Goal twin_key_unassign_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_unassign_4_read_false : ~ twin_key_unassign_4_read.
Proof. unfold twin_key_unassign_4_read. refute_held false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_unassign_4_read_false.

Goal twin_key_reassign_3_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_reassign_3_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_reassign_3_dropped_false : ~ twin_key_reassign_3_dropped.
Proof. unfold twin_key_reassign_3_dropped. refute_kept false ["valid"; "x"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_reassign_3_dropped_false.

Theorem twin_key_reassign_3_ahead_false : ~ twin_key_reassign_3_ahead.
Proof. unfold twin_key_reassign_3_ahead. refute_precedes false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_key_reassign_3_ahead_false.

Goal twin_key_reassign_3_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_reassign_3_value_false : ~ twin_key_reassign_3_value.
Proof. unfold twin_key_reassign_3_value. refute_same false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_reassign_3_value_false.

Goal twin_key_reassign_3_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_reassign_3_read_false : ~ twin_key_reassign_3_read.
Proof. unfold twin_key_reassign_3_read. refute_same false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_reassign_3_read_false.

Goal twin_key_reassign_6_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_reassign_6_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_reassign_6_dropped_false : ~ twin_key_reassign_6_dropped.
Proof. unfold twin_key_reassign_6_dropped. refute_kept false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_reassign_6_dropped_false.

Theorem twin_key_reassign_6_ahead_false : ~ twin_key_reassign_6_ahead.
Proof. unfold twin_key_reassign_6_ahead. refute_precedes false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_reassign_6_ahead_false.

Goal twin_key_reassign_6_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_reassign_6_value_false : ~ twin_key_reassign_6_value.
Proof. unfold twin_key_reassign_6_value. refute_held false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "another value"; "permitted"]. Qed.
Print Assumptions twin_key_reassign_6_value_false.

Goal twin_key_reassign_6_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_reassign_6_read_false : ~ twin_key_reassign_6_read.
Proof. unfold twin_key_reassign_6_read. refute_held false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"; "permitted"]. Qed.
Print Assumptions twin_key_reassign_6_read_false.

Goal twin_key_complete_2_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_complete_2_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_complete_2_dropped_false : ~ twin_key_complete_2_dropped.
Proof. unfold twin_key_complete_2_dropped. refute_kept false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_complete_2_dropped_false.

Theorem twin_key_complete_2_ahead_false : ~ twin_key_complete_2_ahead.
Proof. unfold twin_key_complete_2_ahead. refute_precedes false ["valid"; "permitted"]. Qed.
Print Assumptions twin_key_complete_2_ahead_false.

Goal twin_key_complete_2_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_complete_2_value_false : ~ twin_key_complete_2_value.
Proof. unfold twin_key_complete_2_value. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_complete_2_value_false.

Goal twin_key_complete_2_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_complete_2_read_false : ~ twin_key_complete_2_read.
Proof. unfold twin_key_complete_2_read. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_complete_2_read_false.

Goal twin_key_complete_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_complete_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_complete_4_dropped_false : ~ twin_key_complete_4_dropped.
Proof. unfold twin_key_complete_4_dropped. refute_kept false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_complete_4_dropped_false.

Theorem twin_key_complete_4_ahead_false : ~ twin_key_complete_4_ahead.
Proof. unfold twin_key_complete_4_ahead. refute_precedes false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_complete_4_ahead_false.

Goal twin_key_complete_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_complete_4_value_false : ~ twin_key_complete_4_value.
Proof. unfold twin_key_complete_4_value. refute_held false ["valid"; "permitted"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_complete_4_value_false.

Goal twin_key_complete_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_complete_4_read_false : ~ twin_key_complete_4_read.
Proof. unfold twin_key_complete_4_read. refute_held false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_complete_4_read_false.

Goal twin_key_reopenTask_2_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_reopenTask_2_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_reopenTask_2_dropped_false : ~ twin_key_reopenTask_2_dropped.
Proof. unfold twin_key_reopenTask_2_dropped. refute_kept false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_reopenTask_2_dropped_false.

Theorem twin_key_reopenTask_2_ahead_false : ~ twin_key_reopenTask_2_ahead.
Proof. unfold twin_key_reopenTask_2_ahead. refute_precedes false ["valid"; "permitted"]. Qed.
Print Assumptions twin_key_reopenTask_2_ahead_false.

Goal twin_key_reopenTask_2_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_reopenTask_2_value_false : ~ twin_key_reopenTask_2_value.
Proof. unfold twin_key_reopenTask_2_value. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_reopenTask_2_value_false.

Goal twin_key_reopenTask_2_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_reopenTask_2_read_false : ~ twin_key_reopenTask_2_read.
Proof. unfold twin_key_reopenTask_2_read. refute_same false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_reopenTask_2_read_false.

Goal twin_key_reopenTask_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_reopenTask_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_reopenTask_4_dropped_false : ~ twin_key_reopenTask_4_dropped.
Proof. unfold twin_key_reopenTask_4_dropped. refute_kept false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions twin_key_reopenTask_4_dropped_false.

Theorem twin_key_reopenTask_4_ahead_false : ~ twin_key_reopenTask_4_ahead.
Proof. unfold twin_key_reopenTask_4_ahead. refute_precedes false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions twin_key_reopenTask_4_ahead_false.

Goal twin_key_reopenTask_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_reopenTask_4_value_false : ~ twin_key_reopenTask_4_value.
Proof. unfold twin_key_reopenTask_4_value. refute_held false ["valid"; "permitted"; "x"; "x"; "another value"]. Qed.
Print Assumptions twin_key_reopenTask_4_value_false.

Goal twin_key_reopenTask_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_reopenTask_4_read_false : ~ twin_key_reopenTask_4_read.
Proof. unfold twin_key_reopenTask_4_read. refute_held false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_reopenTask_4_read_false.

Goal twin_key_accept_5_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_accept_5_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_accept_5_dropped_false : ~ twin_key_accept_5_dropped.
Proof. unfold twin_key_accept_5_dropped. refute_kept false ["valid"; "x"; "x"; "x"; "x"; "none"]. Qed.
Print Assumptions twin_key_accept_5_dropped_false.

Theorem twin_key_accept_5_ahead_false : ~ twin_key_accept_5_ahead.
Proof. unfold twin_key_accept_5_ahead. refute_precedes false ["valid"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_accept_5_ahead_false.

Goal twin_key_accept_5_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_accept_5_value_false : ~ twin_key_accept_5_value.
Proof. unfold twin_key_accept_5_value. refute_same false ["valid"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_accept_5_value_false.

Goal twin_key_accept_5_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_accept_5_read_false : ~ twin_key_accept_5_read.
Proof. unfold twin_key_accept_5_read. refute_same false ["valid"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_accept_5_read_false.

Goal twin_key_readList_2_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_readList_2_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_readList_2_dropped_false : ~ twin_key_readList_2_dropped.
Proof. unfold twin_key_readList_2_dropped. refute_kept false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_readList_2_dropped_false.

Theorem twin_key_readList_2_ahead_false : ~ twin_key_readList_2_ahead.
Proof. unfold twin_key_readList_2_ahead. refute_precedes false ["valid"; "permitted"]. Qed.
Print Assumptions twin_key_readList_2_ahead_false.

Goal twin_key_readList_2_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_readList_2_value_false : ~ twin_key_readList_2_value.
Proof. unfold twin_key_readList_2_value. refute_same false ["valid"; "permitted"; "x"]. Qed.
Print Assumptions twin_key_readList_2_value_false.

Goal twin_key_readList_2_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_readList_2_read_false : ~ twin_key_readList_2_read.
Proof. unfold twin_key_readList_2_read. refute_same false ["valid"; "permitted"; "x"]. Qed.
Print Assumptions twin_key_readList_2_read_false.

Goal twin_key_addAgent_5_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_addAgent_5_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_addAgent_5_dropped_false : ~ twin_key_addAgent_5_dropped.
Proof. unfold twin_key_addAgent_5_dropped. refute_kept false ["valid"; "x"; "permitted"; "permitted"; "x"; "none"]. Qed.
Print Assumptions twin_key_addAgent_5_dropped_false.

Theorem twin_key_addAgent_5_ahead_false : ~ twin_key_addAgent_5_ahead.
Proof. unfold twin_key_addAgent_5_ahead. refute_precedes false ["valid"; "x"; "permitted"; "permitted"; "x"]. Qed.
Print Assumptions twin_key_addAgent_5_ahead_false.

Goal twin_key_addAgent_5_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_addAgent_5_value_false : ~ twin_key_addAgent_5_value.
Proof. unfold twin_key_addAgent_5_value. refute_same false ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_addAgent_5_value_false.

Goal twin_key_addAgent_5_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_addAgent_5_read_false : ~ twin_key_addAgent_5_read.
Proof. unfold twin_key_addAgent_5_read. refute_same false ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_addAgent_5_read_false.

Goal twin_key_removeAgent_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_removeAgent_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_removeAgent_4_dropped_false : ~ twin_key_removeAgent_4_dropped.
Proof. unfold twin_key_removeAgent_4_dropped. refute_kept false ["valid"; "x"; "permitted"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_removeAgent_4_dropped_false.

Theorem twin_key_removeAgent_4_ahead_false : ~ twin_key_removeAgent_4_ahead.
Proof. unfold twin_key_removeAgent_4_ahead. refute_precedes false ["valid"; "x"; "permitted"; "permitted"]. Qed.
Print Assumptions twin_key_removeAgent_4_ahead_false.

Goal twin_key_removeAgent_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_removeAgent_4_value_false : ~ twin_key_removeAgent_4_value.
Proof. unfold twin_key_removeAgent_4_value. refute_same false ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_removeAgent_4_value_false.

Goal twin_key_removeAgent_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_removeAgent_4_read_false : ~ twin_key_removeAgent_4_read.
Proof. unfold twin_key_removeAgent_4_read. refute_same false ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_removeAgent_4_read_false.

Goal twin_key_leaveList_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_leaveList_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_leaveList_4_dropped_false : ~ twin_key_leaveList_4_dropped.
Proof. unfold twin_key_leaveList_4_dropped. refute_kept false ["valid"; "x"; "permitted"; "x"; "none"]. Qed.
Print Assumptions twin_key_leaveList_4_dropped_false.

Theorem twin_key_leaveList_4_ahead_false : ~ twin_key_leaveList_4_ahead.
Proof. unfold twin_key_leaveList_4_ahead. refute_precedes false ["valid"; "x"; "permitted"; "x"]. Qed.
Print Assumptions twin_key_leaveList_4_ahead_false.

Goal twin_key_leaveList_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_leaveList_4_value_false : ~ twin_key_leaveList_4_value.
Proof. unfold twin_key_leaveList_4_value. refute_same false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_leaveList_4_value_false.

Goal twin_key_leaveList_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_leaveList_4_read_false : ~ twin_key_leaveList_4_read.
Proof. unfold twin_key_leaveList_4_read. refute_same false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_leaveList_4_read_false.

