(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_twins key_form runner_form shared_todo_bond_twin_statements.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_renameList_3_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 3]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_addTask_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_addTask_2_w3_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_editTask_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveTask_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveTask_2_w3_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_deleteTask_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveToList_3_w1_dropped rt.
Proof. intro rt. Fail (solve [bond_proof 3]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveToList_3_w2_dropped rt.
Proof. intro rt. Fail (solve [bond_proof 3]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveToList_3_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 3]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveToList_4_w1_dropped rt.
Proof. intro rt. Fail (solve [bond_proof 4]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveToList_4_w1_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 4]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveToList_4_w2_dropped rt.
Proof. intro rt. Fail (solve [bond_proof 4]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveToList_4_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 4]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveToList_6_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 6]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveToList_6_w3_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 6]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveToList_6_w4_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 6]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveToList_6_w5_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 6]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveToList_6_w6_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 6]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveToList_6_w7_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 6]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_moveToList_6_w8_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 6]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_setDueDate_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_clearDueDate_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_setReaction_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_replaceReaction_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_replaceReaction_4_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 4]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_clearReaction_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_clearReaction_4_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 4]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_clearAnyReaction_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_take_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_drop_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_unassign_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_reassign_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_reassign_5_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 5]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_reassign_5_w3_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 5]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_complete_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_reopenTask_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_invite_4_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 4]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_readList_2_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 2]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_removeAgent_4_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 4]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_removeAgent_4_w3_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 4]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_leaveList_3_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 3]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_removePerson_4_w2_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 4]). Abort.

Goal forall rt : grace.shared_todo_seam.Runtime, twin_bond_removePerson_4_w3_ahead rt.
Proof. intro rt. Fail (solve [bond_proof 4]). Abort.

