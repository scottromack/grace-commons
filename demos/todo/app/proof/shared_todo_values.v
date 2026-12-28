(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form key_witness shared_todo_value_statements.
Import ListNotations. Open Scope string_scope.

Theorem value_key_renameList_4_w1_holds : value_key_renameList_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_renameList_4_w1_holds.

Theorem reach_renameList_List_Rename_List_holds : reach_renameList_List_Rename_List.
Proof. unfold reach_renameList_List_Rename_List. reach false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_renameList_List_Rename_List_holds.

Theorem value_key_renameList_4_w2_holds : value_key_renameList_4_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_renameList_4_w2_holds.

Theorem reach_renameList_list_Ordering_Place_Item_holds : reach_renameList_list_Ordering_Place_Item.
Proof. unfold reach_renameList_list_Ordering_Place_Item. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_renameList_list_Ordering_Place_Item_holds.

Theorem absent_key_renameList_4_holds : absent_key_renameList_4.
Proof. unfold absent_key_renameList_4. say_absent false ["valid"; "x"; "permitted"; "x"; "none"]. Qed.
Print Assumptions absent_key_renameList_4_holds.

Theorem value_key_addTask_3_w1_holds : value_key_addTask_3_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_addTask_3_w1_holds.

Theorem reach_addTask_Task_Add_holds : reach_addTask_Task_Add.
Proof. unfold reach_addTask_Task_Add. reach false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_addTask_Task_Add_holds.

Theorem value_key_addTask_3_w2_holds : value_key_addTask_3_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_addTask_3_w2_holds.

Theorem reach_addTask_task_Ordering_Place_Item_holds : reach_addTask_task_Ordering_Place_Item.
Proof. unfold reach_addTask_task_Ordering_Place_Item. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_addTask_task_Ordering_Place_Item_holds.

Theorem value_key_addTask_3_w3_holds : value_key_addTask_3_w3.
Proof. same_proof. Qed.
Print Assumptions value_key_addTask_3_w3_holds.

Theorem reach_addTask_list_Ordering_Place_Item_holds : reach_addTask_list_Ordering_Place_Item.
Proof. unfold reach_addTask_list_Ordering_Place_Item. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_addTask_list_Ordering_Place_Item_holds.

Theorem absent_key_addTask_3_holds : absent_key_addTask_3.
Proof. unfold absent_key_addTask_3. say_absent false ["valid"; "x"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_addTask_3_holds.

Theorem value_key_editTask_3_w1_holds : value_key_editTask_3_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_editTask_3_w1_holds.

Theorem reach_editTask_Task_Read_holds : reach_editTask_Task_Read.
Proof. unfold reach_editTask_Task_Read. reach false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_editTask_Task_Read_holds.

Theorem value_key_editTask_3_w2_holds : value_key_editTask_3_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_editTask_3_w2_holds.

Theorem reach_editTask_list_Ordering_Place_Item_holds : reach_editTask_list_Ordering_Place_Item.
Proof. unfold reach_editTask_list_Ordering_Place_Item. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_editTask_list_Ordering_Place_Item_holds.

Theorem absent_key_editTask_3_holds : absent_key_editTask_3.
Proof. unfold absent_key_editTask_3. say_absent false ["valid"; "x"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_editTask_3_holds.

Theorem value_key_editTask_5_w1_holds : value_key_editTask_5_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_editTask_5_w1_holds.

Theorem reach_editTask_Task_Edit_holds : reach_editTask_Task_Edit.
Proof. unfold reach_editTask_Task_Edit. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_editTask_Task_Edit_holds.

Theorem absent_key_editTask_5_holds : absent_key_editTask_5.
Proof. unfold absent_key_editTask_5. say_absent false ["valid"; "x"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_editTask_5_holds.

Theorem value_key_moveTask_3_w1_holds : value_key_moveTask_3_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_moveTask_3_w1_holds.

Theorem reach_moveTask_Task_Read_Active_holds : reach_moveTask_Task_Read_Active.
Proof. unfold reach_moveTask_Task_Read_Active. reach false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_moveTask_Task_Read_Active_holds.

Theorem value_key_moveTask_3_w2_holds : value_key_moveTask_3_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_moveTask_3_w2_holds.

Theorem reach_moveTask_task_Ordering_Move_Item_holds : reach_moveTask_task_Ordering_Move_Item.
Proof. unfold reach_moveTask_task_Ordering_Move_Item. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_moveTask_task_Ordering_Move_Item_holds.

Theorem value_key_moveTask_3_w3_holds : value_key_moveTask_3_w3.
Proof. same_proof. Qed.
Print Assumptions value_key_moveTask_3_w3_holds.

Theorem reach_moveTask_list_Ordering_Place_Item_holds : reach_moveTask_list_Ordering_Place_Item.
Proof. unfold reach_moveTask_list_Ordering_Place_Item. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_moveTask_list_Ordering_Place_Item_holds.

Theorem absent_key_moveTask_3_holds : absent_key_moveTask_3.
Proof. unfold absent_key_moveTask_3. say_absent false ["valid"; "x"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_moveTask_3_holds.

Theorem value_key_moveTask_5_w1_holds : value_key_moveTask_5_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_moveTask_5_w1_holds.

Theorem absent_key_moveTask_5_holds : absent_key_moveTask_5.
Proof. unfold absent_key_moveTask_5. say_absent false ["valid"; "x"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_moveTask_5_holds.

Theorem value_key_deleteTask_3_w1_holds : value_key_deleteTask_3_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_deleteTask_3_w1_holds.

Theorem reach_deleteTask_Task_Read_holds : reach_deleteTask_Task_Read.
Proof. unfold reach_deleteTask_Task_Read. reach false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_deleteTask_Task_Read_holds.

Theorem value_key_deleteTask_3_w2_holds : value_key_deleteTask_3_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_deleteTask_3_w2_holds.

Theorem reach_deleteTask_list_Ordering_Place_Item_holds : reach_deleteTask_list_Ordering_Place_Item.
Proof. unfold reach_deleteTask_list_Ordering_Place_Item. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_deleteTask_list_Ordering_Place_Item_holds.

Theorem absent_key_deleteTask_3_holds : absent_key_deleteTask_3.
Proof. unfold absent_key_deleteTask_3. say_absent false ["valid"; "x"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_deleteTask_3_holds.

Theorem value_key_deleteTask_5_w1_holds : value_key_deleteTask_5_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_deleteTask_5_w1_holds.

Theorem reach_deleteTask_Task_Delete_holds : reach_deleteTask_Task_Delete.
Proof. unfold reach_deleteTask_Task_Delete. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_deleteTask_Task_Delete_holds.

Theorem absent_key_deleteTask_5_holds : absent_key_deleteTask_5.
Proof. unfold absent_key_deleteTask_5. say_absent false ["valid"; "x"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_deleteTask_5_holds.

Theorem value_key_restoreTask_4_w1_holds : value_key_restoreTask_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_restoreTask_4_w1_holds.

Theorem reach_restoreTask_list_Ordering_Place_Item_holds : reach_restoreTask_list_Ordering_Place_Item.
Proof. unfold reach_restoreTask_list_Ordering_Place_Item. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_restoreTask_list_Ordering_Place_Item_holds.

Theorem absent_key_restoreTask_4_holds : absent_key_restoreTask_4.
Proof. unfold absent_key_restoreTask_4. say_absent false ["valid"; "x"; "permitted"; "x"; "none"]. Qed.
Print Assumptions absent_key_restoreTask_4_holds.

Theorem value_key_restoreTask_5_w1_holds : value_key_restoreTask_5_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_restoreTask_5_w1_holds.

Theorem absent_key_restoreTask_5_holds : absent_key_restoreTask_5.
Proof. unfold absent_key_restoreTask_5. say_absent false ["valid"; "x"; "permitted"; "x"; "x"; "other"]. Qed.
Print Assumptions absent_key_restoreTask_5_holds.

Theorem value_key_moveToList_4_w1_holds : value_key_moveToList_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_moveToList_4_w1_holds.

Theorem reach_moveToList_Task_Read_Active_holds : reach_moveToList_Task_Read_Active.
Proof. unfold reach_moveToList_Task_Read_Active. reach true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_moveToList_Task_Read_Active_holds.

Theorem value_key_moveToList_4_w2_holds : value_key_moveToList_4_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_moveToList_4_w2_holds.

Theorem reach_moveToList_task_Ordering_Remove_Item_holds : reach_moveToList_task_Ordering_Remove_Item.
Proof. unfold reach_moveToList_task_Ordering_Remove_Item. reach true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "task id"; "x"]. Qed.
Print Assumptions reach_moveToList_task_Ordering_Remove_Item_holds.

Theorem absent_key_moveToList_4_holds : absent_key_moveToList_4.
Proof. unfold absent_key_moveToList_4. say_absent true ["valid"; "x"; "permitted"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_moveToList_4_holds.

Theorem value_key_moveToList_5_w1_holds : value_key_moveToList_5_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_moveToList_5_w1_holds.

Theorem reach_moveToList_Task_Move_holds : reach_moveToList_Task_Move.
Proof. unfold reach_moveToList_Task_Move. reach true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "task id"]. Qed.
Print Assumptions reach_moveToList_Task_Move_holds.

Theorem value_key_moveToList_5_w2_holds : value_key_moveToList_5_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_moveToList_5_w2_holds.

Theorem reach_moveToList_task_Ordering_Place_Item_holds : reach_moveToList_task_Ordering_Place_Item.
Proof. unfold reach_moveToList_task_Ordering_Place_Item. reach true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "task id"; "x"; "x"]. Qed.
Print Assumptions reach_moveToList_task_Ordering_Place_Item_holds.

Theorem absent_key_moveToList_5_holds : absent_key_moveToList_5.
Proof. unfold absent_key_moveToList_5. say_absent true ["valid"; "x"; "permitted"; "permitted"; "x"; "none"]. Qed.
Print Assumptions absent_key_moveToList_5_holds.

Theorem value_key_moveToList_7_w1_holds : value_key_moveToList_7_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_moveToList_7_w1_holds.

Theorem value_key_moveToList_7_w2_holds : value_key_moveToList_7_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_moveToList_7_w2_holds.

Theorem value_key_moveToList_7_w3_holds : value_key_moveToList_7_w3.
Proof. same_proof. Qed.
Print Assumptions value_key_moveToList_7_w3_holds.

Theorem value_key_moveToList_7_w4_holds : value_key_moveToList_7_w4.
Proof. same_proof. Qed.
Print Assumptions value_key_moveToList_7_w4_holds.

Theorem reach_moveToList_Assignment_Active_For_holds : reach_moveToList_Assignment_Active_For.
Proof. unfold reach_moveToList_Assignment_Active_For. reach true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "task id"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_moveToList_Assignment_Active_For_holds.

Theorem value_key_moveToList_7_w5_holds : value_key_moveToList_7_w5.
Proof. same_proof. Qed.
Print Assumptions value_key_moveToList_7_w5_holds.

Theorem reach_moveToList_Assignment_Recall_For_Task_holds : reach_moveToList_Assignment_Recall_For_Task.
Proof. unfold reach_moveToList_Assignment_Recall_For_Task. reach true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "task id"; "x"; "x"; "x"; "assignment"; "x"; "x"]. Qed.
Print Assumptions reach_moveToList_Assignment_Recall_For_Task_holds.

Theorem value_key_moveToList_7_w6_holds : value_key_moveToList_7_w6.
Proof. same_proof. Qed.
Print Assumptions value_key_moveToList_7_w6_holds.

Theorem reach_moveToList_Reaction_Count_holds : reach_moveToList_Reaction_Count.
Proof. unfold reach_moveToList_Reaction_Count. reach true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "task id"; "x"; "x"; "x"; "assignment"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_moveToList_Reaction_Count_holds.

Theorem reach_moveToList_Reaction_Look_Up_holds : reach_moveToList_Reaction_Look_Up.
Proof. unfold reach_moveToList_Reaction_Look_Up. reach true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "task id"; "x"; "x"; "x"; "assignment"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_moveToList_Reaction_Look_Up_holds.

Theorem value_key_moveToList_7_w8_holds : value_key_moveToList_7_w8.
Proof. same_proof. Qed.
Print Assumptions value_key_moveToList_7_w8_holds.

Theorem reach_moveToList_Reaction_Clear_holds : reach_moveToList_Reaction_Clear.
Proof. unfold reach_moveToList_Reaction_Clear. reach true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "task id"; "x"; "x"; "x"; "assignment"; "x"; "x"; "x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_moveToList_Reaction_Clear_holds.

Theorem absent_key_moveToList_7_holds : absent_key_moveToList_7.
Proof. unfold absent_key_moveToList_7. say_absent true ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_moveToList_7_holds.

Theorem value_key_setDueDate_3_w1_holds : value_key_setDueDate_3_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_setDueDate_3_w1_holds.

Theorem reach_setDueDate_Task_Read_Active_holds : reach_setDueDate_Task_Read_Active.
Proof. unfold reach_setDueDate_Task_Read_Active. reach false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_setDueDate_Task_Read_Active_holds.

Theorem value_key_setDueDate_3_w2_holds : value_key_setDueDate_3_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_setDueDate_3_w2_holds.

Theorem reach_setDueDate_list_Ordering_Place_Item_holds : reach_setDueDate_list_Ordering_Place_Item.
Proof. unfold reach_setDueDate_list_Ordering_Place_Item. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_setDueDate_list_Ordering_Place_Item_holds.

Theorem absent_key_setDueDate_3_holds : absent_key_setDueDate_3.
Proof. unfold absent_key_setDueDate_3. say_absent false ["valid"; "x"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_setDueDate_3_holds.

Theorem value_key_setDueDate_5_w1_holds : value_key_setDueDate_5_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_setDueDate_5_w1_holds.

Theorem reach_setDueDate_Due_Date_Set_holds : reach_setDueDate_Due_Date_Set.
Proof. unfold reach_setDueDate_Due_Date_Set. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_setDueDate_Due_Date_Set_holds.

Theorem absent_key_setDueDate_5_holds : absent_key_setDueDate_5.
Proof. unfold absent_key_setDueDate_5. say_absent false ["valid"; "x"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_setDueDate_5_holds.

Theorem value_key_clearDueDate_3_w1_holds : value_key_clearDueDate_3_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_clearDueDate_3_w1_holds.

Theorem reach_clearDueDate_Task_Read_Active_holds : reach_clearDueDate_Task_Read_Active.
Proof. unfold reach_clearDueDate_Task_Read_Active. reach false ["valid"; "x"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_clearDueDate_Task_Read_Active_holds.

Theorem value_key_clearDueDate_3_w2_holds : value_key_clearDueDate_3_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_clearDueDate_3_w2_holds.

Theorem reach_clearDueDate_list_Ordering_Place_Item_holds : reach_clearDueDate_list_Ordering_Place_Item.
Proof. unfold reach_clearDueDate_list_Ordering_Place_Item. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_clearDueDate_list_Ordering_Place_Item_holds.

Theorem absent_key_clearDueDate_3_holds : absent_key_clearDueDate_3.
Proof. unfold absent_key_clearDueDate_3. say_absent false ["valid"; "x"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_clearDueDate_3_holds.

Theorem value_key_clearDueDate_5_w1_holds : value_key_clearDueDate_5_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_clearDueDate_5_w1_holds.

Theorem reach_clearDueDate_Due_Date_Clear_holds : reach_clearDueDate_Due_Date_Clear.
Proof. unfold reach_clearDueDate_Due_Date_Clear. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_clearDueDate_Due_Date_Clear_holds.

Theorem absent_key_clearDueDate_5_holds : absent_key_clearDueDate_5.
Proof. unfold absent_key_clearDueDate_5. say_absent false ["valid"; "x"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_clearDueDate_5_holds.

Theorem value_key_setReaction_2_w1_holds : value_key_setReaction_2_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_setReaction_2_w1_holds.

Theorem reach_setReaction_Task_Read_holds : reach_setReaction_Task_Read.
Proof. unfold reach_setReaction_Task_Read. reach false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_setReaction_Task_Read_holds.

Theorem value_key_setReaction_2_w2_holds : value_key_setReaction_2_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_setReaction_2_w2_holds.

Theorem reach_setReaction_list_Ordering_Place_Item_holds : reach_setReaction_list_Ordering_Place_Item.
Proof. unfold reach_setReaction_list_Ordering_Place_Item. reach false ["valid"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_setReaction_list_Ordering_Place_Item_holds.

Theorem absent_key_setReaction_2_holds : absent_key_setReaction_2.
Proof. unfold absent_key_setReaction_2. say_absent false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_setReaction_2_holds.

Theorem value_key_setReaction_4_w1_holds : value_key_setReaction_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_setReaction_4_w1_holds.

Theorem reach_setReaction_Reaction_React_holds : reach_setReaction_Reaction_React.
Proof. unfold reach_setReaction_Reaction_React. reach false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_setReaction_Reaction_React_holds.

Theorem absent_key_setReaction_4_holds : absent_key_setReaction_4.
Proof. unfold absent_key_setReaction_4. say_absent false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_setReaction_4_holds.

Theorem value_key_replaceReaction_2_w1_holds : value_key_replaceReaction_2_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_replaceReaction_2_w1_holds.

Theorem reach_replaceReaction_Task_Read_holds : reach_replaceReaction_Task_Read.
Proof. unfold reach_replaceReaction_Task_Read. reach false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_replaceReaction_Task_Read_holds.

Theorem value_key_replaceReaction_2_w2_holds : value_key_replaceReaction_2_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_replaceReaction_2_w2_holds.

Theorem reach_replaceReaction_list_Ordering_Place_Item_holds : reach_replaceReaction_list_Ordering_Place_Item.
Proof. unfold reach_replaceReaction_list_Ordering_Place_Item. reach false ["valid"; "permitted"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_replaceReaction_list_Ordering_Place_Item_holds.

Theorem absent_key_replaceReaction_2_holds : absent_key_replaceReaction_2.
Proof. unfold absent_key_replaceReaction_2. say_absent false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_replaceReaction_2_holds.

Theorem value_key_replaceReaction_4_w1_holds : value_key_replaceReaction_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_replaceReaction_4_w1_holds.

Theorem reach_replaceReaction_Reaction_Clear_holds : reach_replaceReaction_Reaction_Clear.
Proof. unfold reach_replaceReaction_Reaction_Clear. reach false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_replaceReaction_Reaction_Clear_holds.

Theorem value_key_replaceReaction_4_w2_holds : value_key_replaceReaction_4_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_replaceReaction_4_w2_holds.

Theorem reach_replaceReaction_Reaction_React_holds : reach_replaceReaction_Reaction_React.
Proof. unfold reach_replaceReaction_Reaction_React. reach false ["valid"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_replaceReaction_Reaction_React_holds.

Theorem absent_key_replaceReaction_4_holds : absent_key_replaceReaction_4.
Proof. unfold absent_key_replaceReaction_4. say_absent false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_replaceReaction_4_holds.

Theorem value_key_clearReaction_2_w1_holds : value_key_clearReaction_2_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_clearReaction_2_w1_holds.

Theorem reach_clearReaction_Task_Read_holds : reach_clearReaction_Task_Read.
Proof. unfold reach_clearReaction_Task_Read. reach false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_clearReaction_Task_Read_holds.

Theorem value_key_clearReaction_2_w2_holds : value_key_clearReaction_2_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_clearReaction_2_w2_holds.

Theorem reach_clearReaction_list_Ordering_Place_Item_holds : reach_clearReaction_list_Ordering_Place_Item.
Proof. unfold reach_clearReaction_list_Ordering_Place_Item. reach false ["valid"; "permitted"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_clearReaction_list_Ordering_Place_Item_holds.

Theorem absent_key_clearReaction_2_holds : absent_key_clearReaction_2.
Proof. unfold absent_key_clearReaction_2. say_absent false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_clearReaction_2_holds.

Theorem value_key_clearReaction_4_w1_holds : value_key_clearReaction_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_clearReaction_4_w1_holds.

Theorem reach_clearReaction_Reaction_Look_Up_holds : reach_clearReaction_Reaction_Look_Up.
Proof. unfold reach_clearReaction_Reaction_Look_Up. reach false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_clearReaction_Reaction_Look_Up_holds.

Theorem value_key_clearReaction_4_w2_holds : value_key_clearReaction_4_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_clearReaction_4_w2_holds.

Theorem reach_clearReaction_Reaction_Withdraw_holds : reach_clearReaction_Reaction_Withdraw.
Proof. unfold reach_clearReaction_Reaction_Withdraw. reach false ["valid"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_clearReaction_Reaction_Withdraw_holds.

Theorem absent_key_clearReaction_4_holds : absent_key_clearReaction_4.
Proof. unfold absent_key_clearReaction_4. say_absent false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_clearReaction_4_holds.

Theorem value_key_clearAnyReaction_2_w1_holds : value_key_clearAnyReaction_2_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_clearAnyReaction_2_w1_holds.

Theorem reach_clearAnyReaction_Task_Read_holds : reach_clearAnyReaction_Task_Read.
Proof. unfold reach_clearAnyReaction_Task_Read. reach false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_clearAnyReaction_Task_Read_holds.

Theorem value_key_clearAnyReaction_2_w2_holds : value_key_clearAnyReaction_2_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_clearAnyReaction_2_w2_holds.

Theorem reach_clearAnyReaction_list_Ordering_Place_Item_holds : reach_clearAnyReaction_list_Ordering_Place_Item.
Proof. unfold reach_clearAnyReaction_list_Ordering_Place_Item. reach false ["valid"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_clearAnyReaction_list_Ordering_Place_Item_holds.

Theorem absent_key_clearAnyReaction_2_holds : absent_key_clearAnyReaction_2.
Proof. unfold absent_key_clearAnyReaction_2. say_absent false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_clearAnyReaction_2_holds.

Theorem value_key_clearAnyReaction_4_w1_holds : value_key_clearAnyReaction_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_clearAnyReaction_4_w1_holds.

Theorem reach_clearAnyReaction_Reaction_Clear_holds : reach_clearAnyReaction_Reaction_Clear.
Proof. unfold reach_clearAnyReaction_Reaction_Clear. reach false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_clearAnyReaction_Reaction_Clear_holds.

Theorem absent_key_clearAnyReaction_4_holds : absent_key_clearAnyReaction_4.
Proof. unfold absent_key_clearAnyReaction_4. say_absent false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_clearAnyReaction_4_holds.

Theorem value_key_take_2_w1_holds : value_key_take_2_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_take_2_w1_holds.

Theorem reach_take_Task_Read_Active_holds : reach_take_Task_Read_Active.
Proof. unfold reach_take_Task_Read_Active. reach false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_take_Task_Read_Active_holds.

Theorem value_key_take_2_w2_holds : value_key_take_2_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_take_2_w2_holds.

Theorem reach_take_list_Ordering_Place_Item_holds : reach_take_list_Ordering_Place_Item.
Proof. unfold reach_take_list_Ordering_Place_Item. reach false ["valid"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_take_list_Ordering_Place_Item_holds.

Theorem absent_key_take_2_holds : absent_key_take_2.
Proof. unfold absent_key_take_2. say_absent false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_take_2_holds.

Theorem value_key_take_4_w1_holds : value_key_take_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_take_4_w1_holds.

Theorem reach_take_Assignment_Assign_holds : reach_take_Assignment_Assign.
Proof. unfold reach_take_Assignment_Assign. reach false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_take_Assignment_Assign_holds.

Theorem absent_key_take_4_holds : absent_key_take_4.
Proof. unfold absent_key_take_4. say_absent false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_take_4_holds.

Theorem value_key_drop_2_w1_holds : value_key_drop_2_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_drop_2_w1_holds.

Theorem reach_drop_Task_Read_Active_holds : reach_drop_Task_Read_Active.
Proof. unfold reach_drop_Task_Read_Active. reach false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_drop_Task_Read_Active_holds.

Theorem value_key_drop_2_w2_holds : value_key_drop_2_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_drop_2_w2_holds.

Theorem reach_drop_list_Ordering_Place_Item_holds : reach_drop_list_Ordering_Place_Item.
Proof. unfold reach_drop_list_Ordering_Place_Item. reach false ["valid"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_drop_list_Ordering_Place_Item_holds.

Theorem absent_key_drop_2_holds : absent_key_drop_2.
Proof. unfold absent_key_drop_2. say_absent false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_drop_2_holds.

Theorem value_key_drop_4_w1_holds : value_key_drop_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_drop_4_w1_holds.

Theorem reach_drop_Assignment_Release_holds : reach_drop_Assignment_Release.
Proof. unfold reach_drop_Assignment_Release. reach false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_drop_Assignment_Release_holds.

Theorem absent_key_drop_4_holds : absent_key_drop_4.
Proof. unfold absent_key_drop_4. say_absent false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_drop_4_holds.

Theorem value_key_unassign_2_w1_holds : value_key_unassign_2_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_unassign_2_w1_holds.

Theorem reach_unassign_Task_Read_Active_holds : reach_unassign_Task_Read_Active.
Proof. unfold reach_unassign_Task_Read_Active. reach false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_unassign_Task_Read_Active_holds.

Theorem value_key_unassign_2_w2_holds : value_key_unassign_2_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_unassign_2_w2_holds.

Theorem reach_unassign_list_Ordering_Place_Item_holds : reach_unassign_list_Ordering_Place_Item.
Proof. unfold reach_unassign_list_Ordering_Place_Item. reach false ["valid"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_unassign_list_Ordering_Place_Item_holds.

Theorem absent_key_unassign_2_holds : absent_key_unassign_2.
Proof. unfold absent_key_unassign_2. say_absent false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_unassign_2_holds.

Theorem value_key_unassign_4_w1_holds : value_key_unassign_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_unassign_4_w1_holds.

Theorem reach_unassign_Assignment_Recall_For_Task_holds : reach_unassign_Assignment_Recall_For_Task.
Proof. unfold reach_unassign_Assignment_Recall_For_Task. reach false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_unassign_Assignment_Recall_For_Task_holds.

Theorem absent_key_unassign_4_holds : absent_key_unassign_4.
Proof. unfold absent_key_unassign_4. say_absent false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_unassign_4_holds.

Theorem value_key_reassign_3_w1_holds : value_key_reassign_3_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_reassign_3_w1_holds.

Theorem reach_reassign_Task_Read_Active_holds : reach_reassign_Task_Read_Active.
Proof. unfold reach_reassign_Task_Read_Active. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_reassign_Task_Read_Active_holds.

Theorem value_key_reassign_3_w2_holds : value_key_reassign_3_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_reassign_3_w2_holds.

Theorem reach_reassign_list_Ordering_Place_Item_holds : reach_reassign_list_Ordering_Place_Item.
Proof. unfold reach_reassign_list_Ordering_Place_Item. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"; "permitted"; "x"]. Qed.
Print Assumptions reach_reassign_list_Ordering_Place_Item_holds.

Theorem absent_key_reassign_3_holds : absent_key_reassign_3.
Proof. unfold absent_key_reassign_3. say_absent false ["valid"; "x"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_reassign_3_holds.

Theorem value_key_reassign_6_w1_holds : value_key_reassign_6_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_reassign_6_w1_holds.

Theorem reach_reassign_Assignment_Reassign_For_Task_holds : reach_reassign_Assignment_Reassign_For_Task.
Proof. unfold reach_reassign_Assignment_Reassign_For_Task. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"; "permitted"]. Qed.
Print Assumptions reach_reassign_Assignment_Reassign_For_Task_holds.

Theorem absent_key_reassign_6_holds : absent_key_reassign_6.
Proof. unfold absent_key_reassign_6. say_absent false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_reassign_6_holds.

Theorem value_key_complete_2_w1_holds : value_key_complete_2_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_complete_2_w1_holds.

Theorem reach_complete_Task_Read_holds : reach_complete_Task_Read.
Proof. unfold reach_complete_Task_Read. reach false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_complete_Task_Read_holds.

Theorem value_key_complete_2_w2_holds : value_key_complete_2_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_complete_2_w2_holds.

Theorem reach_complete_list_Ordering_Place_Item_holds : reach_complete_list_Ordering_Place_Item.
Proof. unfold reach_complete_list_Ordering_Place_Item. reach false ["valid"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_complete_list_Ordering_Place_Item_holds.

Theorem absent_key_complete_2_holds : absent_key_complete_2.
Proof. unfold absent_key_complete_2. say_absent false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_complete_2_holds.

Theorem value_key_complete_4_w1_holds : value_key_complete_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_complete_4_w1_holds.

Theorem reach_complete_Task_Complete_holds : reach_complete_Task_Complete.
Proof. unfold reach_complete_Task_Complete. reach false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_complete_Task_Complete_holds.

Theorem absent_key_complete_4_holds : absent_key_complete_4.
Proof. unfold absent_key_complete_4. say_absent false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_complete_4_holds.

Theorem value_key_reopenTask_2_w1_holds : value_key_reopenTask_2_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_reopenTask_2_w1_holds.

Theorem reach_reopenTask_Task_Read_holds : reach_reopenTask_Task_Read.
Proof. unfold reach_reopenTask_Task_Read. reach false ["valid"; "permitted"; "x"; "x"]. Qed.
Print Assumptions reach_reopenTask_Task_Read_holds.

Theorem value_key_reopenTask_2_w2_holds : value_key_reopenTask_2_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_reopenTask_2_w2_holds.

Theorem reach_reopenTask_list_Ordering_Place_Item_holds : reach_reopenTask_list_Ordering_Place_Item.
Proof. unfold reach_reopenTask_list_Ordering_Place_Item. reach false ["valid"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_reopenTask_list_Ordering_Place_Item_holds.

Theorem absent_key_reopenTask_2_holds : absent_key_reopenTask_2.
Proof. unfold absent_key_reopenTask_2. say_absent false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_reopenTask_2_holds.

Theorem value_key_reopenTask_4_w1_holds : value_key_reopenTask_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_reopenTask_4_w1_holds.

Theorem reach_reopenTask_Task_Reopen_holds : reach_reopenTask_Task_Reopen.
Proof. unfold reach_reopenTask_Task_Reopen. reach false ["valid"; "permitted"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_reopenTask_Task_Reopen_holds.

Theorem absent_key_reopenTask_4_holds : absent_key_reopenTask_4.
Proof. unfold absent_key_reopenTask_4. say_absent false ["valid"; "permitted"; "x"; "x"; "absent"]. Qed.
Print Assumptions absent_key_reopenTask_4_holds.

Theorem value_key_accept_5_w1_holds : value_key_accept_5_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_accept_5_w1_holds.

Theorem reach_accept_list_Ordering_Place_Item_holds : reach_accept_list_Ordering_Place_Item.
Proof. unfold reach_accept_list_Ordering_Place_Item. reach false ["valid"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_accept_list_Ordering_Place_Item_holds.

Theorem absent_key_accept_5_holds : absent_key_accept_5.
Proof. unfold absent_key_accept_5. say_absent false ["valid"; "x"; "x"; "x"; "x"; "none"]. Qed.
Print Assumptions absent_key_accept_5_holds.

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

Theorem value_key_addAgent_5_w1_holds : value_key_addAgent_5_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_addAgent_5_w1_holds.

Theorem reach_addAgent_list_Ordering_Place_Item_holds : reach_addAgent_list_Ordering_Place_Item.
Proof. unfold reach_addAgent_list_Ordering_Place_Item. reach false ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_addAgent_list_Ordering_Place_Item_holds.

Theorem absent_key_addAgent_5_holds : absent_key_addAgent_5.
Proof. unfold absent_key_addAgent_5. say_absent false ["valid"; "x"; "permitted"; "permitted"; "x"; "none"]. Qed.
Print Assumptions absent_key_addAgent_5_holds.

Theorem value_key_removeAgent_4_w1_holds : value_key_removeAgent_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_removeAgent_4_w1_holds.

Theorem reach_removeAgent_task_Ordering_Read_Order_holds : reach_removeAgent_task_Ordering_Read_Order.
Proof. unfold reach_removeAgent_task_Ordering_Read_Order. reach false ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_removeAgent_task_Ordering_Read_Order_holds.

Theorem value_key_removeAgent_4_w2_holds : value_key_removeAgent_4_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_removeAgent_4_w2_holds.

Theorem reach_removeAgent_list_Ordering_Remove_Item_holds : reach_removeAgent_list_Ordering_Remove_Item.
Proof. unfold reach_removeAgent_list_Ordering_Remove_Item. reach false ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_removeAgent_list_Ordering_Remove_Item_holds.

Theorem value_key_removeAgent_4_w3_holds : value_key_removeAgent_4_w3.
Proof. same_proof. Qed.
Print Assumptions value_key_removeAgent_4_w3_holds.

Theorem reach_removeAgent_list_Ordering_Place_Item_holds : reach_removeAgent_list_Ordering_Place_Item.
Proof. unfold reach_removeAgent_list_Ordering_Place_Item. reach false ["valid"; "x"; "permitted"; "permitted"; "x"; "x"; "x"; "x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_removeAgent_list_Ordering_Place_Item_holds.

Theorem absent_key_removeAgent_4_holds : absent_key_removeAgent_4.
Proof. unfold absent_key_removeAgent_4. say_absent false ["valid"; "x"; "permitted"; "permitted"; "none"]. Qed.
Print Assumptions absent_key_removeAgent_4_holds.

Theorem value_key_leaveList_4_w1_holds : value_key_leaveList_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_leaveList_4_w1_holds.

Theorem reach_leaveList_task_Ordering_Read_Order_holds : reach_leaveList_task_Ordering_Read_Order.
Proof. unfold reach_leaveList_task_Ordering_Read_Order. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_leaveList_task_Ordering_Read_Order_holds.

Theorem value_key_leaveList_4_w2_holds : value_key_leaveList_4_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_leaveList_4_w2_holds.

Theorem reach_leaveList_list_Ordering_Remove_Item_holds : reach_leaveList_list_Ordering_Remove_Item.
Proof. unfold reach_leaveList_list_Ordering_Remove_Item. reach false ["valid"; "x"; "permitted"; "x"; "x"; "x"; "x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_leaveList_list_Ordering_Remove_Item_holds.

Theorem absent_key_leaveList_4_holds : absent_key_leaveList_4.
Proof. unfold absent_key_leaveList_4. say_absent false ["valid"; "x"; "permitted"; "x"; "none"]. Qed.
Print Assumptions absent_key_leaveList_4_holds.

(* Stated and not shown, each with why: a value_ statement of a call made where a list answer holds one, which same_proof does not step through (a refusal on two input values being the same is not the reason: the witness's second mode, `W true`, reads each field as its own name):
   value_key_moveToList_7_w7
   *)
