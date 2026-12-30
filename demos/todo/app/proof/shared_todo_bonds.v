(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form runner_form shared_todo_bond_statements.

Theorem bond_renameList_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_renameList_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_renameList_4_w1_holds.

Theorem bond_renameList_4_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_renameList_4_w2 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_renameList_4_w2_holds.

Theorem bond_addTask_3_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_addTask_3_w1 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_addTask_3_w1_holds.

Theorem bond_addTask_3_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_addTask_3_w2 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_addTask_3_w2_holds.

Theorem bond_addTask_3_w3_holds (rt : grace.shared_todo_seam.Runtime) : bond_addTask_3_w3 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_addTask_3_w3_holds.

Theorem bond_editTask_3_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_editTask_3_w1 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_editTask_3_w1_holds.

Theorem bond_editTask_3_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_editTask_3_w2 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_editTask_3_w2_holds.

Theorem bond_editTask_5_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_editTask_5_w1 rt.
Proof. bond_proof 5. Qed.
Print Assumptions bond_editTask_5_w1_holds.

Theorem bond_moveTask_3_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveTask_3_w1 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_moveTask_3_w1_holds.

Theorem bond_moveTask_3_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveTask_3_w2 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_moveTask_3_w2_holds.

Theorem bond_moveTask_3_w3_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveTask_3_w3 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_moveTask_3_w3_holds.

Theorem bond_moveTask_5_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveTask_5_w1 rt.
Proof. bond_proof 5. Qed.
Print Assumptions bond_moveTask_5_w1_holds.

Theorem bond_deleteTask_3_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_deleteTask_3_w1 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_deleteTask_3_w1_holds.

Theorem bond_deleteTask_3_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_deleteTask_3_w2 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_deleteTask_3_w2_holds.

Theorem bond_deleteTask_5_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_deleteTask_5_w1 rt.
Proof. bond_proof 5. Qed.
Print Assumptions bond_deleteTask_5_w1_holds.

Theorem bond_restoreTask_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_restoreTask_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_restoreTask_4_w1_holds.

Theorem bond_restoreTask_5_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_restoreTask_5_w1 rt.
Proof. bond_proof 5. Qed.
Print Assumptions bond_restoreTask_5_w1_holds.

Theorem bond_moveToList_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveToList_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_moveToList_4_w1_holds.

Theorem bond_moveToList_4_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveToList_4_w2 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_moveToList_4_w2_holds.

Theorem bond_moveToList_5_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveToList_5_w1 rt.
Proof. bond_proof 5. Qed.
Print Assumptions bond_moveToList_5_w1_holds.

Theorem bond_moveToList_5_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveToList_5_w2 rt.
Proof. bond_proof 5. Qed.
Print Assumptions bond_moveToList_5_w2_holds.

Theorem bond_moveToList_7_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveToList_7_w1 rt.
Proof. bond_proof 7. Qed.
Print Assumptions bond_moveToList_7_w1_holds.

Theorem bond_moveToList_7_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveToList_7_w2 rt.
Proof. bond_proof 7. Qed.
Print Assumptions bond_moveToList_7_w2_holds.

Theorem bond_moveToList_7_w3_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveToList_7_w3 rt.
Proof. bond_proof 7. Qed.
Print Assumptions bond_moveToList_7_w3_holds.

Theorem bond_moveToList_7_w4_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveToList_7_w4 rt.
Proof. bond_proof 7. Qed.
Print Assumptions bond_moveToList_7_w4_holds.

Theorem bond_moveToList_7_w5_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveToList_7_w5 rt.
Proof. bond_proof 7. Qed.
Print Assumptions bond_moveToList_7_w5_holds.

Theorem bond_moveToList_7_w6_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveToList_7_w6 rt.
Proof. bond_proof 7. Qed.
Print Assumptions bond_moveToList_7_w6_holds.

Theorem bond_moveToList_7_w7_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveToList_7_w7 rt.
Proof. bond_proof 7. Qed.
Print Assumptions bond_moveToList_7_w7_holds.

Theorem bond_moveToList_7_w8_holds (rt : grace.shared_todo_seam.Runtime) : bond_moveToList_7_w8 rt.
Proof. bond_proof 7. Qed.
Print Assumptions bond_moveToList_7_w8_holds.

Theorem bond_setDueDate_3_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_setDueDate_3_w1 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_setDueDate_3_w1_holds.

Theorem bond_setDueDate_3_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_setDueDate_3_w2 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_setDueDate_3_w2_holds.

Theorem bond_setDueDate_5_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_setDueDate_5_w1 rt.
Proof. bond_proof 5. Qed.
Print Assumptions bond_setDueDate_5_w1_holds.

Theorem bond_clearDueDate_3_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_clearDueDate_3_w1 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_clearDueDate_3_w1_holds.

Theorem bond_clearDueDate_3_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_clearDueDate_3_w2 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_clearDueDate_3_w2_holds.

Theorem bond_clearDueDate_5_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_clearDueDate_5_w1 rt.
Proof. bond_proof 5. Qed.
Print Assumptions bond_clearDueDate_5_w1_holds.

Theorem bond_setReaction_2_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_setReaction_2_w1 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_setReaction_2_w1_holds.

Theorem bond_setReaction_2_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_setReaction_2_w2 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_setReaction_2_w2_holds.

Theorem bond_setReaction_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_setReaction_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_setReaction_4_w1_holds.

Theorem bond_replaceReaction_2_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_replaceReaction_2_w1 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_replaceReaction_2_w1_holds.

Theorem bond_replaceReaction_2_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_replaceReaction_2_w2 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_replaceReaction_2_w2_holds.

Theorem bond_replaceReaction_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_replaceReaction_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_replaceReaction_4_w1_holds.

Theorem bond_replaceReaction_4_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_replaceReaction_4_w2 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_replaceReaction_4_w2_holds.

Theorem bond_clearReaction_2_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_clearReaction_2_w1 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_clearReaction_2_w1_holds.

Theorem bond_clearReaction_2_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_clearReaction_2_w2 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_clearReaction_2_w2_holds.

Theorem bond_clearReaction_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_clearReaction_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_clearReaction_4_w1_holds.

Theorem bond_clearReaction_4_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_clearReaction_4_w2 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_clearReaction_4_w2_holds.

Theorem bond_clearAnyReaction_2_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_clearAnyReaction_2_w1 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_clearAnyReaction_2_w1_holds.

Theorem bond_clearAnyReaction_2_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_clearAnyReaction_2_w2 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_clearAnyReaction_2_w2_holds.

Theorem bond_clearAnyReaction_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_clearAnyReaction_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_clearAnyReaction_4_w1_holds.

Theorem bond_take_2_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_take_2_w1 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_take_2_w1_holds.

Theorem bond_take_2_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_take_2_w2 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_take_2_w2_holds.

Theorem bond_take_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_take_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_take_4_w1_holds.

Theorem bond_drop_2_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_drop_2_w1 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_drop_2_w1_holds.

Theorem bond_drop_2_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_drop_2_w2 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_drop_2_w2_holds.

Theorem bond_drop_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_drop_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_drop_4_w1_holds.

Theorem bond_unassign_2_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_unassign_2_w1 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_unassign_2_w1_holds.

Theorem bond_unassign_2_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_unassign_2_w2 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_unassign_2_w2_holds.

Theorem bond_unassign_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_unassign_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_unassign_4_w1_holds.

Theorem bond_reassign_3_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_reassign_3_w1 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_reassign_3_w1_holds.

Theorem bond_reassign_3_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_reassign_3_w2 rt.
Proof. bond_proof 3. Qed.
Print Assumptions bond_reassign_3_w2_holds.

Theorem bond_reassign_6_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_reassign_6_w1 rt.
Proof. bond_proof 6. Qed.
Print Assumptions bond_reassign_6_w1_holds.

Theorem bond_complete_2_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_complete_2_w1 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_complete_2_w1_holds.

Theorem bond_complete_2_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_complete_2_w2 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_complete_2_w2_holds.

Theorem bond_complete_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_complete_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_complete_4_w1_holds.

Theorem bond_reopenTask_2_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_reopenTask_2_w1 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_reopenTask_2_w1_holds.

Theorem bond_reopenTask_2_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_reopenTask_2_w2 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_reopenTask_2_w2_holds.

Theorem bond_reopenTask_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_reopenTask_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_reopenTask_4_w1_holds.

Theorem bond_invite_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_invite_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_invite_4_w1_holds.

Theorem bond_invite_4_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_invite_4_w2 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_invite_4_w2_holds.

Theorem bond_accept_5_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_accept_5_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_accept_5_w1_holds.

Theorem bond_acceptAndSignUp_7_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_acceptAndSignUp_7_w1 rt.
Proof. bond_proof 6. Qed.
Print Assumptions bond_acceptAndSignUp_7_w1_holds.

Theorem bond_readList_2_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_readList_2_w1 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_readList_2_w1_holds.

Theorem bond_readList_2_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_readList_2_w2 rt.
Proof. bond_proof 2. Qed.
Print Assumptions bond_readList_2_w2_holds.

Theorem bond_addAgent_5_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_addAgent_5_w1 rt.
Proof. bond_proof 5. Qed.
Print Assumptions bond_addAgent_5_w1_holds.

Theorem bond_removeAgent_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_removeAgent_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_removeAgent_4_w1_holds.

Theorem bond_removeAgent_4_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_removeAgent_4_w2 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_removeAgent_4_w2_holds.

Theorem bond_removeAgent_4_w3_holds (rt : grace.shared_todo_seam.Runtime) : bond_removeAgent_4_w3 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_removeAgent_4_w3_holds.

Theorem bond_leaveList_4_w1_holds (rt : grace.shared_todo_seam.Runtime) : bond_leaveList_4_w1 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_leaveList_4_w1_holds.

Theorem bond_leaveList_4_w2_holds (rt : grace.shared_todo_seam.Runtime) : bond_leaveList_4_w2 rt.
Proof. bond_proof 4. Qed.
Print Assumptions bond_leaveList_4_w2_holds.

