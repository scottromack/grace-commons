(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form key_witness.

(* Key check 1, call 1: List's Read List is asked about the very value List's Rename List takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_renameList_4_w1 : Prop :=
  key_same grace.shared_todo_service.renameList 4 "List"%string "Read List"%string 0 "List"%string "Rename List"%string 0.

(* rename list makes List's Rename List on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_renameList_List_Rename_List : Prop :=
  reached grace.shared_todo_service.renameList "List"%string "Rename List"%string.

(* Key check 1, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_renameList_4_w2 : Prop :=
  key_same grace.shared_todo_service.renameList 4 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* rename list makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_renameList_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.renameList "list Ordering"%string "Place Item"%string.

(* rename list's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_renameList_4 : Prop :=
  says_absent grace.shared_todo_service.renameList 4 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

(* Key check 2, call 1: List's Read List is asked about the very value Task's Add takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_addTask_3_w1 : Prop :=
  key_same grace.shared_todo_service.addTask 3 "List"%string "Read List"%string 0 "Task"%string "Add"%string 0.

(* add task makes Task's Add on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_addTask_Task_Add : Prop :=
  reached grace.shared_todo_service.addTask "Task"%string "Add"%string.

(* Key check 2, call 2: List's Read List is asked about the very value task Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_addTask_3_w2 : Prop :=
  key_same grace.shared_todo_service.addTask 3 "List"%string "Read List"%string 0 "task Ordering"%string "Place Item"%string 0.

(* add task makes task Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_addTask_task_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.addTask "task Ordering"%string "Place Item"%string.

(* Key check 2, call 3: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_addTask_3_w3 : Prop :=
  key_same grace.shared_todo_service.addTask 3 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* add task makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_addTask_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.addTask "list Ordering"%string "Place Item"%string.

(* add task's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_addTask_3 : Prop :=
  says_absent grace.shared_todo_service.addTask 3 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

(* Key check 3, call 1: List's Read List is asked about the very value Task's Read takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_editTask_3_w1 : Prop :=
  key_same grace.shared_todo_service.editTask 3 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

(* edit task makes Task's Read on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_editTask_Task_Read : Prop :=
  reached grace.shared_todo_service.editTask "Task"%string "Read"%string.

(* Key check 3, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_editTask_3_w2 : Prop :=
  key_same grace.shared_todo_service.editTask 3 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* edit task makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_editTask_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.editTask "list Ordering"%string "Place Item"%string.

(* edit task's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_editTask_3 : Prop :=
  says_absent grace.shared_todo_service.editTask 3 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

(* Key check 4, call 1: Task's Read is asked about the very value Task's Edit takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_editTask_5_w1 : Prop :=
  key_held grace.shared_todo_service.editTask 5 "Task"%string "Read"%string (found "taskId"%string) "Task"%string "Edit"%string 0.

(* edit task makes Task's Edit on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_editTask_Task_Edit : Prop :=
  reached grace.shared_todo_service.editTask "Task"%string "Edit"%string.

(* edit task's check (Task's Read) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_editTask_5 : Prop :=
  says_absent grace.shared_todo_service.editTask 5 "Task"%string "Read"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 5, call 1: List's Read List is asked about the very value Task's Read Active takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveTask_3_w1 : Prop :=
  key_same grace.shared_todo_service.moveTask 3 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

(* move task makes Task's Read Active on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_moveTask_Task_Read_Active : Prop :=
  reached grace.shared_todo_service.moveTask "Task"%string "Read Active"%string.

(* Key check 5, call 2: List's Read List is asked about the very value task Ordering's Move Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveTask_3_w2 : Prop :=
  key_same grace.shared_todo_service.moveTask 3 "List"%string "Read List"%string 0 "task Ordering"%string "Move Item"%string 0.

(* move task makes task Ordering's Move Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_moveTask_task_Ordering_Move_Item : Prop :=
  reached grace.shared_todo_service.moveTask "task Ordering"%string "Move Item"%string.

(* Key check 5, call 3: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveTask_3_w3 : Prop :=
  key_same grace.shared_todo_service.moveTask 3 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* move task makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_moveTask_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.moveTask "list Ordering"%string "Place Item"%string.

(* move task's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_moveTask_3 : Prop :=
  says_absent grace.shared_todo_service.moveTask 3 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

(* Key check 6, call 1: Task's Read Active is asked about the very value task Ordering's Move Item takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveTask_5_w1 : Prop :=
  key_held grace.shared_todo_service.moveTask 5 "Task"%string "Read Active"%string (found "taskId"%string) "task Ordering"%string "Move Item"%string 1.

(* move task's check (Task's Read Active) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_moveTask_5 : Prop :=
  says_absent grace.shared_todo_service.moveTask 5 "Task"%string "Read Active"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 7, call 1: List's Read List is asked about the very value Task's Read takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_deleteTask_3_w1 : Prop :=
  key_same grace.shared_todo_service.deleteTask 3 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

(* delete task makes Task's Read on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_deleteTask_Task_Read : Prop :=
  reached grace.shared_todo_service.deleteTask "Task"%string "Read"%string.

(* Key check 7, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_deleteTask_3_w2 : Prop :=
  key_same grace.shared_todo_service.deleteTask 3 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* delete task makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_deleteTask_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.deleteTask "list Ordering"%string "Place Item"%string.

(* delete task's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_deleteTask_3 : Prop :=
  says_absent grace.shared_todo_service.deleteTask 3 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

(* Key check 8, call 1: Task's Read is asked about the very value Task's Delete takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_deleteTask_5_w1 : Prop :=
  key_held grace.shared_todo_service.deleteTask 5 "Task"%string "Read"%string (found "taskId"%string) "Task"%string "Delete"%string 0.

(* delete task makes Task's Delete on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_deleteTask_Task_Delete : Prop :=
  reached grace.shared_todo_service.deleteTask "Task"%string "Delete"%string.

(* delete task's check (Task's Read) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_deleteTask_5 : Prop :=
  says_absent grace.shared_todo_service.deleteTask 5 "Task"%string "Read"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 9, call 1: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_restoreTask_4_w1 : Prop :=
  key_same grace.shared_todo_service.restoreTask 4 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* restore task makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_restoreTask_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.restoreTask "list Ordering"%string "Place Item"%string.

(* restore task's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_restoreTask_4 : Prop :=
  says_absent grace.shared_todo_service.restoreTask 4 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

(* Key check 10, call 1: Task's Read Task is asked about the very value list Ordering's Place Item takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_restoreTask_5_w1 : Prop :=
  key_held grace.shared_todo_service.restoreTask 5 "Task"%string "Read Task"%string (field_is "listId"%string) "list Ordering"%string "Place Item"%string 1.

(* restore task's check (Task's Read Task) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_restoreTask_5 : Prop :=
  says_absent grace.shared_todo_service.restoreTask 5 "Task"%string "Read Task"%string
    (fun rt input session injected answers => hydra.core.lib.logic.not (grace.shared_todo_seam.runtime_same rt (grace.shared_todo_seam.runtime_field rt "listId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers))) (grace.shared_todo_seam.runtime_field rt "list id"%string input)) = true).

(* Key check 11, call 1: List's Read List is asked about the very value Task's Read Active takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveToList_4_w1 : Prop :=
  key_same grace.shared_todo_service.moveToList 4 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

(* move to list makes Task's Read Active on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_moveToList_Task_Read_Active : Prop :=
  reached grace.shared_todo_service.moveToList "Task"%string "Read Active"%string.

(* Key check 11, call 2: List's Read List is asked about the very value task Ordering's Remove Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveToList_4_w2 : Prop :=
  key_same grace.shared_todo_service.moveToList 4 "List"%string "Read List"%string 0 "task Ordering"%string "Remove Item"%string 0.

(* move to list makes task Ordering's Remove Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_moveToList_task_Ordering_Remove_Item : Prop :=
  reached grace.shared_todo_service.moveToList "task Ordering"%string "Remove Item"%string.

(* move to list's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_moveToList_4 : Prop :=
  says_absent grace.shared_todo_service.moveToList 4 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

(* Key check 12, call 1: List's Read List is asked about the very value Task's Move takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveToList_5_w1 : Prop :=
  key_same grace.shared_todo_service.moveToList 5 "List"%string "Read List"%string 0 "Task"%string "Move"%string 1.

(* move to list makes Task's Move on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_moveToList_Task_Move : Prop :=
  reached grace.shared_todo_service.moveToList "Task"%string "Move"%string.

(* Key check 12, call 2: List's Read List is asked about the very value task Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveToList_5_w2 : Prop :=
  key_same grace.shared_todo_service.moveToList 5 "List"%string "Read List"%string 0 "task Ordering"%string "Place Item"%string 0.

(* move to list makes task Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_moveToList_task_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.moveToList "task Ordering"%string "Place Item"%string.

(* move to list's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_moveToList_5 : Prop :=
  says_absent grace.shared_todo_service.moveToList 5 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "none"%string).

(* Key check 13, call 1: Task's Read Active is asked about the very value Task's Move takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveToList_7_w1 : Prop :=
  key_held grace.shared_todo_service.moveToList 7 "Task"%string "Read Active"%string (found "taskId"%string) "Task"%string "Move"%string 0.

(* Key check 13, call 2: Task's Read Active is asked about the very value task Ordering's Remove Item takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveToList_7_w2 : Prop :=
  key_held grace.shared_todo_service.moveToList 7 "Task"%string "Read Active"%string (found "taskId"%string) "task Ordering"%string "Remove Item"%string 1.

(* Key check 13, call 3: Task's Read Active is asked about the very value task Ordering's Place Item takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveToList_7_w3 : Prop :=
  key_held grace.shared_todo_service.moveToList 7 "Task"%string "Read Active"%string (found "taskId"%string) "task Ordering"%string "Place Item"%string 1.

(* Key check 13, call 4: Task's Read Active is asked about the very value Assignment's Active For takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveToList_7_w4 : Prop :=
  key_held grace.shared_todo_service.moveToList 7 "Task"%string "Read Active"%string (found "taskId"%string) "Assignment"%string "Active For"%string 0.

(* move to list makes Assignment's Active For on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_moveToList_Assignment_Active_For : Prop :=
  reached grace.shared_todo_service.moveToList "Assignment"%string "Active For"%string.

(* Key check 13, call 5: Task's Read Active is asked about the very value Assignment's Recall For Task takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveToList_7_w5 : Prop :=
  key_held grace.shared_todo_service.moveToList 7 "Task"%string "Read Active"%string (found "taskId"%string) "Assignment"%string "Recall For Task"%string 0.

(* move to list makes Assignment's Recall For Task on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_moveToList_Assignment_Recall_For_Task : Prop :=
  reached grace.shared_todo_service.moveToList "Assignment"%string "Recall For Task"%string.

(* Key check 13, call 6: Task's Read Active is asked about the very value Reaction's Count takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveToList_7_w6 : Prop :=
  key_held grace.shared_todo_service.moveToList 7 "Task"%string "Read Active"%string (found "taskId"%string) "Reaction"%string "Count"%string 0.

(* move to list makes Reaction's Count on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_moveToList_Reaction_Count : Prop :=
  reached grace.shared_todo_service.moveToList "Reaction"%string "Count"%string.

(* Key check 13, call 7: Task's Read Active is asked about the very value Reaction's Look Up takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveToList_7_w7 : Prop :=
  key_held grace.shared_todo_service.moveToList 7 "Task"%string "Read Active"%string (found "taskId"%string) "Reaction"%string "Look Up"%string 1.

(* move to list makes Reaction's Look Up on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_moveToList_Reaction_Look_Up : Prop :=
  reached grace.shared_todo_service.moveToList "Reaction"%string "Look Up"%string.

(* Key check 13, call 8: Task's Read Active is asked about the very value Reaction's Clear takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_moveToList_7_w8 : Prop :=
  key_held grace.shared_todo_service.moveToList 7 "Task"%string "Read Active"%string (found "taskId"%string) "Reaction"%string "Clear"%string 0.

(* move to list makes Reaction's Clear on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_moveToList_Reaction_Clear : Prop :=
  reached grace.shared_todo_service.moveToList "Reaction"%string "Clear"%string.

(* move to list's check (Task's Read Active) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_moveToList_7 : Prop :=
  says_absent grace.shared_todo_service.moveToList 7 "Task"%string "Read Active"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (7)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 14, call 1: List's Read List is asked about the very value Task's Read Active takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_setDueDate_3_w1 : Prop :=
  key_same grace.shared_todo_service.setDueDate 3 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

(* set due date makes Task's Read Active on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_setDueDate_Task_Read_Active : Prop :=
  reached grace.shared_todo_service.setDueDate "Task"%string "Read Active"%string.

(* Key check 14, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_setDueDate_3_w2 : Prop :=
  key_same grace.shared_todo_service.setDueDate 3 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* set due date makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_setDueDate_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.setDueDate "list Ordering"%string "Place Item"%string.

(* set due date's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_setDueDate_3 : Prop :=
  says_absent grace.shared_todo_service.setDueDate 3 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

(* Key check 15, call 1: Task's Read Active is asked about the very value Due Date's Set takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_setDueDate_5_w1 : Prop :=
  key_held grace.shared_todo_service.setDueDate 5 "Task"%string "Read Active"%string (found "taskId"%string) "Due Date"%string "Set"%string 0.

(* set due date makes Due Date's Set on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_setDueDate_Due_Date_Set : Prop :=
  reached grace.shared_todo_service.setDueDate "Due Date"%string "Set"%string.

(* set due date's check (Task's Read Active) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_setDueDate_5 : Prop :=
  says_absent grace.shared_todo_service.setDueDate 5 "Task"%string "Read Active"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 16, call 1: List's Read List is asked about the very value Task's Read Active takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_clearDueDate_3_w1 : Prop :=
  key_same grace.shared_todo_service.clearDueDate 3 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

(* clear due date makes Task's Read Active on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_clearDueDate_Task_Read_Active : Prop :=
  reached grace.shared_todo_service.clearDueDate "Task"%string "Read Active"%string.

(* Key check 16, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_clearDueDate_3_w2 : Prop :=
  key_same grace.shared_todo_service.clearDueDate 3 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* clear due date makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_clearDueDate_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.clearDueDate "list Ordering"%string "Place Item"%string.

(* clear due date's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_clearDueDate_3 : Prop :=
  says_absent grace.shared_todo_service.clearDueDate 3 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

(* Key check 17, call 1: Task's Read Active is asked about the very value Due Date's Clear takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_clearDueDate_5_w1 : Prop :=
  key_held grace.shared_todo_service.clearDueDate 5 "Task"%string "Read Active"%string (found "taskId"%string) "Due Date"%string "Clear"%string 0.

(* clear due date makes Due Date's Clear on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_clearDueDate_Due_Date_Clear : Prop :=
  reached grace.shared_todo_service.clearDueDate "Due Date"%string "Clear"%string.

(* clear due date's check (Task's Read Active) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_clearDueDate_5 : Prop :=
  says_absent grace.shared_todo_service.clearDueDate 5 "Task"%string "Read Active"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 18, call 1: List's Read List is asked about the very value Task's Read takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_setReaction_2_w1 : Prop :=
  key_same grace.shared_todo_service.setReaction 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

(* set reaction makes Task's Read on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_setReaction_Task_Read : Prop :=
  reached grace.shared_todo_service.setReaction "Task"%string "Read"%string.

(* Key check 18, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_setReaction_2_w2 : Prop :=
  key_same grace.shared_todo_service.setReaction 2 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* set reaction makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_setReaction_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.setReaction "list Ordering"%string "Place Item"%string.

(* set reaction's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_setReaction_2 : Prop :=
  says_absent grace.shared_todo_service.setReaction 2 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 19, call 1: Task's Read is asked about the very value Reaction's React takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_setReaction_4_w1 : Prop :=
  key_held grace.shared_todo_service.setReaction 4 "Task"%string "Read"%string (found "taskId"%string) "Reaction"%string "React"%string 1.

(* set reaction makes Reaction's React on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_setReaction_Reaction_React : Prop :=
  reached grace.shared_todo_service.setReaction "Reaction"%string "React"%string.

(* set reaction's check (Task's Read) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_setReaction_4 : Prop :=
  says_absent grace.shared_todo_service.setReaction 4 "Task"%string "Read"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 20, call 1: List's Read List is asked about the very value Task's Read takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_replaceReaction_2_w1 : Prop :=
  key_same grace.shared_todo_service.replaceReaction 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

(* replace reaction makes Task's Read on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_replaceReaction_Task_Read : Prop :=
  reached grace.shared_todo_service.replaceReaction "Task"%string "Read"%string.

(* Key check 20, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_replaceReaction_2_w2 : Prop :=
  key_same grace.shared_todo_service.replaceReaction 2 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* replace reaction makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_replaceReaction_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.replaceReaction "list Ordering"%string "Place Item"%string.

(* replace reaction's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_replaceReaction_2 : Prop :=
  says_absent grace.shared_todo_service.replaceReaction 2 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 21, call 1: Task's Read is asked about the very value Reaction's Clear takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_replaceReaction_4_w1 : Prop :=
  key_held grace.shared_todo_service.replaceReaction 4 "Task"%string "Read"%string (found "taskId"%string) "Reaction"%string "Clear"%string 0.

(* replace reaction makes Reaction's Clear on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_replaceReaction_Reaction_Clear : Prop :=
  reached grace.shared_todo_service.replaceReaction "Reaction"%string "Clear"%string.

(* Key check 21, call 2: Task's Read is asked about the very value Reaction's React takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_replaceReaction_4_w2 : Prop :=
  key_held grace.shared_todo_service.replaceReaction 4 "Task"%string "Read"%string (found "taskId"%string) "Reaction"%string "React"%string 1.

(* replace reaction makes Reaction's React on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_replaceReaction_Reaction_React : Prop :=
  reached grace.shared_todo_service.replaceReaction "Reaction"%string "React"%string.

(* replace reaction's check (Task's Read) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_replaceReaction_4 : Prop :=
  says_absent grace.shared_todo_service.replaceReaction 4 "Task"%string "Read"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 22, call 1: List's Read List is asked about the very value Task's Read takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_clearReaction_2_w1 : Prop :=
  key_same grace.shared_todo_service.clearReaction 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

(* clear reaction makes Task's Read on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_clearReaction_Task_Read : Prop :=
  reached grace.shared_todo_service.clearReaction "Task"%string "Read"%string.

(* Key check 22, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_clearReaction_2_w2 : Prop :=
  key_same grace.shared_todo_service.clearReaction 2 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* clear reaction makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_clearReaction_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.clearReaction "list Ordering"%string "Place Item"%string.

(* clear reaction's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_clearReaction_2 : Prop :=
  says_absent grace.shared_todo_service.clearReaction 2 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 23, call 1: Task's Read is asked about the very value Reaction's Look Up takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_clearReaction_4_w1 : Prop :=
  key_held grace.shared_todo_service.clearReaction 4 "Task"%string "Read"%string (found "taskId"%string) "Reaction"%string "Look Up"%string 1.

(* clear reaction makes Reaction's Look Up on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_clearReaction_Reaction_Look_Up : Prop :=
  reached grace.shared_todo_service.clearReaction "Reaction"%string "Look Up"%string.

(* Key check 23, call 2: Task's Read is asked about the very value Reaction's Withdraw takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_clearReaction_4_w2 : Prop :=
  key_held grace.shared_todo_service.clearReaction 4 "Task"%string "Read"%string (found "taskId"%string) "Reaction"%string "Withdraw"%string 1.

(* clear reaction makes Reaction's Withdraw on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_clearReaction_Reaction_Withdraw : Prop :=
  reached grace.shared_todo_service.clearReaction "Reaction"%string "Withdraw"%string.

(* clear reaction's check (Task's Read) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_clearReaction_4 : Prop :=
  says_absent grace.shared_todo_service.clearReaction 4 "Task"%string "Read"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 24, call 1: List's Read List is asked about the very value Task's Read takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_clearAnyReaction_2_w1 : Prop :=
  key_same grace.shared_todo_service.clearAnyReaction 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

(* clear any reaction makes Task's Read on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_clearAnyReaction_Task_Read : Prop :=
  reached grace.shared_todo_service.clearAnyReaction "Task"%string "Read"%string.

(* Key check 24, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_clearAnyReaction_2_w2 : Prop :=
  key_same grace.shared_todo_service.clearAnyReaction 2 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* clear any reaction makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_clearAnyReaction_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.clearAnyReaction "list Ordering"%string "Place Item"%string.

(* clear any reaction's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_clearAnyReaction_2 : Prop :=
  says_absent grace.shared_todo_service.clearAnyReaction 2 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 25, call 1: Task's Read is asked about the very value Reaction's Clear takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_clearAnyReaction_4_w1 : Prop :=
  key_held grace.shared_todo_service.clearAnyReaction 4 "Task"%string "Read"%string (found "taskId"%string) "Reaction"%string "Clear"%string 0.

(* clear any reaction makes Reaction's Clear on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_clearAnyReaction_Reaction_Clear : Prop :=
  reached grace.shared_todo_service.clearAnyReaction "Reaction"%string "Clear"%string.

(* clear any reaction's check (Task's Read) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_clearAnyReaction_4 : Prop :=
  says_absent grace.shared_todo_service.clearAnyReaction 4 "Task"%string "Read"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 26, call 1: List's Read List is asked about the very value Task's Read Active takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_take_2_w1 : Prop :=
  key_same grace.shared_todo_service.take 2 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

(* take makes Task's Read Active on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_take_Task_Read_Active : Prop :=
  reached grace.shared_todo_service.take "Task"%string "Read Active"%string.

(* Key check 26, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_take_2_w2 : Prop :=
  key_same grace.shared_todo_service.take 2 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* take makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_take_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.take "list Ordering"%string "Place Item"%string.

(* take's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_take_2 : Prop :=
  says_absent grace.shared_todo_service.take 2 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 27, call 1: Task's Read Active is asked about the very value Assignment's Assign takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_take_4_w1 : Prop :=
  key_held grace.shared_todo_service.take 4 "Task"%string "Read Active"%string (found "taskId"%string) "Assignment"%string "Assign"%string 0.

(* take makes Assignment's Assign on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_take_Assignment_Assign : Prop :=
  reached grace.shared_todo_service.take "Assignment"%string "Assign"%string.

(* take's check (Task's Read Active) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_take_4 : Prop :=
  says_absent grace.shared_todo_service.take 4 "Task"%string "Read Active"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 28, call 1: List's Read List is asked about the very value Task's Read Active takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_drop_2_w1 : Prop :=
  key_same grace.shared_todo_service.drop 2 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

(* drop makes Task's Read Active on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_drop_Task_Read_Active : Prop :=
  reached grace.shared_todo_service.drop "Task"%string "Read Active"%string.

(* Key check 28, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_drop_2_w2 : Prop :=
  key_same grace.shared_todo_service.drop 2 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* drop makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_drop_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.drop "list Ordering"%string "Place Item"%string.

(* drop's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_drop_2 : Prop :=
  says_absent grace.shared_todo_service.drop 2 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 29, call 1: Task's Read Active is asked about the very value Assignment's Release takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_drop_4_w1 : Prop :=
  key_held grace.shared_todo_service.drop 4 "Task"%string "Read Active"%string (found "taskId"%string) "Assignment"%string "Release"%string 0.

(* drop makes Assignment's Release on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_drop_Assignment_Release : Prop :=
  reached grace.shared_todo_service.drop "Assignment"%string "Release"%string.

(* drop's check (Task's Read Active) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_drop_4 : Prop :=
  says_absent grace.shared_todo_service.drop 4 "Task"%string "Read Active"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 30, call 1: List's Read List is asked about the very value Task's Read Active takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_unassign_2_w1 : Prop :=
  key_same grace.shared_todo_service.unassign 2 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

(* unassign makes Task's Read Active on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_unassign_Task_Read_Active : Prop :=
  reached grace.shared_todo_service.unassign "Task"%string "Read Active"%string.

(* Key check 30, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_unassign_2_w2 : Prop :=
  key_same grace.shared_todo_service.unassign 2 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* unassign makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_unassign_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.unassign "list Ordering"%string "Place Item"%string.

(* unassign's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_unassign_2 : Prop :=
  says_absent grace.shared_todo_service.unassign 2 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 31, call 1: Task's Read Active is asked about the very value Assignment's Recall For Task takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_unassign_4_w1 : Prop :=
  key_held grace.shared_todo_service.unassign 4 "Task"%string "Read Active"%string (found "taskId"%string) "Assignment"%string "Recall For Task"%string 0.

(* unassign makes Assignment's Recall For Task on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_unassign_Assignment_Recall_For_Task : Prop :=
  reached grace.shared_todo_service.unassign "Assignment"%string "Recall For Task"%string.

(* unassign's check (Task's Read Active) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_unassign_4 : Prop :=
  says_absent grace.shared_todo_service.unassign 4 "Task"%string "Read Active"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 32, call 1: List's Read List is asked about the very value Task's Read Active takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_reassign_3_w1 : Prop :=
  key_same grace.shared_todo_service.reassign 3 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

(* reassign makes Task's Read Active on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_reassign_Task_Read_Active : Prop :=
  reached grace.shared_todo_service.reassign "Task"%string "Read Active"%string.

(* Key check 32, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_reassign_3_w2 : Prop :=
  key_same grace.shared_todo_service.reassign 3 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* reassign makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_reassign_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.reassign "list Ordering"%string "Place Item"%string.

(* reassign's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_reassign_3 : Prop :=
  says_absent grace.shared_todo_service.reassign 3 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

(* Key check 33, call 1: Task's Read Active is asked about the very value Assignment's Reassign For Task takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_reassign_6_w1 : Prop :=
  key_held grace.shared_todo_service.reassign 6 "Task"%string "Read Active"%string (found "taskId"%string) "Assignment"%string "Reassign For Task"%string 0.

(* reassign makes Assignment's Reassign For Task on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_reassign_Assignment_Reassign_For_Task : Prop :=
  reached grace.shared_todo_service.reassign "Assignment"%string "Reassign For Task"%string.

(* reassign's check (Task's Read Active) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_reassign_6 : Prop :=
  says_absent grace.shared_todo_service.reassign 6 "Task"%string "Read Active"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (6)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 34, call 1: List's Read List is asked about the very value Task's Read takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_complete_2_w1 : Prop :=
  key_same grace.shared_todo_service.complete 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

(* complete makes Task's Read on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_complete_Task_Read : Prop :=
  reached grace.shared_todo_service.complete "Task"%string "Read"%string.

(* Key check 34, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_complete_2_w2 : Prop :=
  key_same grace.shared_todo_service.complete 2 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* complete makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_complete_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.complete "list Ordering"%string "Place Item"%string.

(* complete's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_complete_2 : Prop :=
  says_absent grace.shared_todo_service.complete 2 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 35, call 1: Task's Read is asked about the very value Task's Complete takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_complete_4_w1 : Prop :=
  key_held grace.shared_todo_service.complete 4 "Task"%string "Read"%string (found "taskId"%string) "Task"%string "Complete"%string 0.

(* complete makes Task's Complete on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_complete_Task_Complete : Prop :=
  reached grace.shared_todo_service.complete "Task"%string "Complete"%string.

(* complete's check (Task's Read) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_complete_4 : Prop :=
  says_absent grace.shared_todo_service.complete 4 "Task"%string "Read"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 36, call 1: List's Read List is asked about the very value Task's Read takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_reopenTask_2_w1 : Prop :=
  key_same grace.shared_todo_service.reopenTask 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

(* reopen task makes Task's Read on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_reopenTask_Task_Read : Prop :=
  reached grace.shared_todo_service.reopenTask "Task"%string "Read"%string.

(* Key check 36, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_reopenTask_2_w2 : Prop :=
  key_same grace.shared_todo_service.reopenTask 2 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* reopen task makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_reopenTask_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.reopenTask "list Ordering"%string "Place Item"%string.

(* reopen task's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_reopenTask_2 : Prop :=
  says_absent grace.shared_todo_service.reopenTask 2 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 37, call 1: Task's Read is asked about the very value Task's Reopen takes (the answer holds it, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_reopenTask_4_w1 : Prop :=
  key_held grace.shared_todo_service.reopenTask 4 "Task"%string "Read"%string (found "taskId"%string) "Task"%string "Reopen"%string 0.

(* reopen task makes Task's Reopen on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_reopenTask_Task_Reopen : Prop :=
  reached grace.shared_todo_service.reopenTask "Task"%string "Reopen"%string.

(* reopen task's check (Task's Read) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_reopenTask_4 : Prop :=
  says_absent grace.shared_todo_service.reopenTask 4 "Task"%string "Read"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 38, call 1: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_accept_5_w1 : Prop :=
  key_same grace.shared_todo_service.accept 5 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* accept makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_accept_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.accept "list Ordering"%string "Place Item"%string.

(* accept's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_accept_5 : Prop :=
  says_absent grace.shared_todo_service.accept 5 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "none"%string).

(* Key check 39, call 1: List's Read List is asked about the very value task Ordering's Read Order takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_readList_2_w1 : Prop :=
  key_same grace.shared_todo_service.readList 2 "List"%string "Read List"%string 0 "task Ordering"%string "Read Order"%string 0.

(* read list makes task Ordering's Read Order on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_readList_task_Ordering_Read_Order : Prop :=
  reached grace.shared_todo_service.readList "task Ordering"%string "Read Order"%string.

(* Key check 39, call 2: List's Read List is asked about the very value Task's Read takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_readList_2_w2 : Prop :=
  key_same grace.shared_todo_service.readList 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

(* read list makes Task's Read on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_readList_Task_Read : Prop :=
  reached grace.shared_todo_service.readList "Task"%string "Read"%string.

(* read list's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_readList_2 : Prop :=
  says_absent grace.shared_todo_service.readList 2 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 40, call 1: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_addAgent_5_w1 : Prop :=
  key_same grace.shared_todo_service.addAgent 5 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* add agent makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_addAgent_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.addAgent "list Ordering"%string "Place Item"%string.

(* add agent's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_addAgent_5 : Prop :=
  says_absent grace.shared_todo_service.addAgent 5 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "none"%string).

(* Key check 41, call 1: List's Read List is asked about the very value task Ordering's Read Order takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_removeAgent_4_w1 : Prop :=
  key_same grace.shared_todo_service.removeAgent 4 "List"%string "Read List"%string 0 "task Ordering"%string "Read Order"%string 0.

(* remove agent makes task Ordering's Read Order on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_removeAgent_task_Ordering_Read_Order : Prop :=
  reached grace.shared_todo_service.removeAgent "task Ordering"%string "Read Order"%string.

(* Key check 41, call 2: List's Read List is asked about the very value list Ordering's Remove Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_removeAgent_4_w2 : Prop :=
  key_same grace.shared_todo_service.removeAgent 4 "List"%string "Read List"%string 0 "list Ordering"%string "Remove Item"%string 1.

(* remove agent makes list Ordering's Remove Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_removeAgent_list_Ordering_Remove_Item : Prop :=
  reached grace.shared_todo_service.removeAgent "list Ordering"%string "Remove Item"%string.

(* Key check 41, call 3: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_removeAgent_4_w3 : Prop :=
  key_same grace.shared_todo_service.removeAgent 4 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* remove agent makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_removeAgent_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.removeAgent "list Ordering"%string "Place Item"%string.

(* remove agent's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_removeAgent_4 : Prop :=
  says_absent grace.shared_todo_service.removeAgent 4 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

(* Key check 42, call 1: List's Read List is asked about the very value task Ordering's Read Order takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_leaveList_4_w1 : Prop :=
  key_same grace.shared_todo_service.leaveList 4 "List"%string "Read List"%string 0 "task Ordering"%string "Read Order"%string 0.

(* leave list makes task Ordering's Read Order on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_leaveList_task_Ordering_Read_Order : Prop :=
  reached grace.shared_todo_service.leaveList "task Ordering"%string "Read Order"%string.

(* Key check 42, call 2: List's Read List is asked about the very value list Ordering's Remove Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_leaveList_4_w2 : Prop :=
  key_same grace.shared_todo_service.leaveList 4 "List"%string "Read List"%string 0 "list Ordering"%string "Remove Item"%string 1.

(* leave list makes list Ordering's Remove Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_leaveList_list_Ordering_Remove_Item : Prop :=
  reached grace.shared_todo_service.leaveList "list Ordering"%string "Remove Item"%string.

(* leave list's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_leaveList_4 : Prop :=
  says_absent grace.shared_todo_service.leaveList 4 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

