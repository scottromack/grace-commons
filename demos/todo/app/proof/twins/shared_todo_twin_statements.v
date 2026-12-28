(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_twins key_form.

Definition twin_key_renameList_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.renameList_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

Definition twin_key_renameList_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.renameList_4_ahead 4 "List"%string "Rename List"%string.

Definition twin_key_renameList_4_value : Prop :=
  key_same grace.shared_todo_twins.renameList_4_value 4 "List"%string "Read List"%string 0 "List"%string "Rename List"%string 0.

Definition twin_key_renameList_4_read : Prop :=
  key_same grace.shared_todo_twins.renameList_4_read 4 "List"%string "Read List"%string 0 "List"%string "Rename List"%string 0.

Definition twin_key_addTask_3_dropped : Prop :=
  key_kept grace.shared_todo_twins.addTask_3_dropped 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

Definition twin_key_addTask_3_ahead : Prop :=
  key_precedes grace.shared_todo_twins.addTask_3_ahead 3 "Task"%string "Add"%string.

Definition twin_key_addTask_3_value : Prop :=
  key_same grace.shared_todo_twins.addTask_3_value 3 "List"%string "Read List"%string 0 "Task"%string "Add"%string 0.

Definition twin_key_addTask_3_read : Prop :=
  key_same grace.shared_todo_twins.addTask_3_read 3 "List"%string "Read List"%string 0 "Task"%string "Add"%string 0.

Definition twin_key_editTask_3_dropped : Prop :=
  key_kept grace.shared_todo_twins.editTask_3_dropped 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

Definition twin_key_editTask_3_ahead : Prop :=
  key_precedes grace.shared_todo_twins.editTask_3_ahead 3 "Task"%string "Read"%string.

Definition twin_key_editTask_3_value : Prop :=
  key_same grace.shared_todo_twins.editTask_3_value 3 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_editTask_3_read : Prop :=
  key_same grace.shared_todo_twins.editTask_3_read 3 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_editTask_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.editTask_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_editTask_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.editTask_5_ahead 5 "Task"%string "Edit"%string.

Definition twin_key_editTask_5_value : Prop :=
  key_held grace.shared_todo_twins.editTask_5_value 5 "Task"%string "Read"%string (found "taskId"%string) "Task"%string "Edit"%string 0.

Definition twin_key_editTask_5_read : Prop :=
  key_held grace.shared_todo_twins.editTask_5_read 5 "Task"%string "Read"%string (found "taskId"%string) "Task"%string "Edit"%string 0.

Definition twin_key_moveTask_3_dropped : Prop :=
  key_kept grace.shared_todo_twins.moveTask_3_dropped 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

Definition twin_key_moveTask_3_ahead : Prop :=
  key_precedes grace.shared_todo_twins.moveTask_3_ahead 3 "Task"%string "Read Active"%string.

Definition twin_key_moveTask_3_value : Prop :=
  key_same grace.shared_todo_twins.moveTask_3_value 3 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_moveTask_3_read : Prop :=
  key_same grace.shared_todo_twins.moveTask_3_read 3 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_moveTask_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.moveTask_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_moveTask_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.moveTask_5_ahead 5 "task Ordering"%string "Move Item"%string.

Definition twin_key_moveTask_5_value : Prop :=
  key_held grace.shared_todo_twins.moveTask_5_value 5 "Task"%string "Read Active"%string (found "taskId"%string) "task Ordering"%string "Move Item"%string 1.

Definition twin_key_moveTask_5_read : Prop :=
  key_held grace.shared_todo_twins.moveTask_5_read 5 "Task"%string "Read Active"%string (found "taskId"%string) "task Ordering"%string "Move Item"%string 1.

Definition twin_key_deleteTask_3_dropped : Prop :=
  key_kept grace.shared_todo_twins.deleteTask_3_dropped 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

Definition twin_key_deleteTask_3_ahead : Prop :=
  key_precedes grace.shared_todo_twins.deleteTask_3_ahead 3 "Task"%string "Read"%string.

Definition twin_key_deleteTask_3_value : Prop :=
  key_same grace.shared_todo_twins.deleteTask_3_value 3 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_deleteTask_3_read : Prop :=
  key_same grace.shared_todo_twins.deleteTask_3_read 3 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_deleteTask_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.deleteTask_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_deleteTask_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.deleteTask_5_ahead 5 "Task"%string "Delete"%string.

Definition twin_key_deleteTask_5_value : Prop :=
  key_held grace.shared_todo_twins.deleteTask_5_value 5 "Task"%string "Read"%string (found "taskId"%string) "Task"%string "Delete"%string 0.

Definition twin_key_deleteTask_5_read : Prop :=
  key_held grace.shared_todo_twins.deleteTask_5_read 5 "Task"%string "Read"%string (found "taskId"%string) "Task"%string "Delete"%string 0.

Definition twin_key_restoreTask_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.restoreTask_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

Definition twin_key_restoreTask_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.restoreTask_4_ahead 4 "list Ordering"%string "Place Item"%string.

Definition twin_key_restoreTask_4_value : Prop :=
  key_same grace.shared_todo_twins.restoreTask_4_value 4 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

Definition twin_key_restoreTask_4_read : Prop :=
  key_same grace.shared_todo_twins.restoreTask_4_read 4 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

Definition twin_key_restoreTask_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.restoreTask_5_dropped 5 (fun rt input session injected answers => hydra.core.lib.logic.not (grace.shared_todo_seam.runtime_same rt (grace.shared_todo_seam.runtime_field rt "listId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers))) (grace.shared_todo_seam.runtime_field rt "list id"%string input)) = true).

Definition twin_key_restoreTask_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.restoreTask_5_ahead 5 "list Ordering"%string "Place Item"%string.

Definition twin_key_restoreTask_5_value : Prop :=
  key_held grace.shared_todo_twins.restoreTask_5_value 5 "Task"%string "Read Task"%string (field_is "listId"%string) "list Ordering"%string "Place Item"%string 1.

Definition twin_key_restoreTask_5_read : Prop :=
  key_held grace.shared_todo_twins.restoreTask_5_read 5 "Task"%string "Read Task"%string (field_is "listId"%string) "list Ordering"%string "Place Item"%string 1.

Definition twin_key_moveToList_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.moveToList_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

Definition twin_key_moveToList_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.moveToList_4_ahead 4 "Task"%string "Read Active"%string.

Definition twin_key_moveToList_4_value : Prop :=
  key_same grace.shared_todo_twins.moveToList_4_value 4 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_moveToList_4_read : Prop :=
  key_same grace.shared_todo_twins.moveToList_4_read 4 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_moveToList_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.moveToList_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "none"%string).

Definition twin_key_moveToList_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.moveToList_5_ahead 5 "Task"%string "Move"%string.

Definition twin_key_moveToList_5_value : Prop :=
  key_same grace.shared_todo_twins.moveToList_5_value 5 "List"%string "Read List"%string 0 "Task"%string "Move"%string 1.

Definition twin_key_moveToList_5_read : Prop :=
  key_same grace.shared_todo_twins.moveToList_5_read 5 "List"%string "Read List"%string 0 "Task"%string "Move"%string 1.

Definition twin_key_moveToList_7_dropped : Prop :=
  key_kept grace.shared_todo_twins.moveToList_7_dropped 7 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (7)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_moveToList_7_ahead : Prop :=
  key_precedes grace.shared_todo_twins.moveToList_7_ahead 7 "Task"%string "Move"%string.

Definition twin_key_moveToList_7_value : Prop :=
  key_held grace.shared_todo_twins.moveToList_7_value 7 "Task"%string "Read Active"%string (found "taskId"%string) "Task"%string "Move"%string 0.

Definition twin_key_moveToList_7_read : Prop :=
  key_held grace.shared_todo_twins.moveToList_7_read 7 "Task"%string "Read Active"%string (found "taskId"%string) "Task"%string "Move"%string 0.

Definition twin_key_setDueDate_3_dropped : Prop :=
  key_kept grace.shared_todo_twins.setDueDate_3_dropped 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

Definition twin_key_setDueDate_3_ahead : Prop :=
  key_precedes grace.shared_todo_twins.setDueDate_3_ahead 3 "Task"%string "Read Active"%string.

Definition twin_key_setDueDate_3_value : Prop :=
  key_same grace.shared_todo_twins.setDueDate_3_value 3 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_setDueDate_3_read : Prop :=
  key_same grace.shared_todo_twins.setDueDate_3_read 3 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_setDueDate_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.setDueDate_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_setDueDate_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.setDueDate_5_ahead 5 "Due Date"%string "Set"%string.

Definition twin_key_setDueDate_5_value : Prop :=
  key_held grace.shared_todo_twins.setDueDate_5_value 5 "Task"%string "Read Active"%string (found "taskId"%string) "Due Date"%string "Set"%string 0.

Definition twin_key_setDueDate_5_read : Prop :=
  key_held grace.shared_todo_twins.setDueDate_5_read 5 "Task"%string "Read Active"%string (found "taskId"%string) "Due Date"%string "Set"%string 0.

Definition twin_key_clearDueDate_3_dropped : Prop :=
  key_kept grace.shared_todo_twins.clearDueDate_3_dropped 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

Definition twin_key_clearDueDate_3_ahead : Prop :=
  key_precedes grace.shared_todo_twins.clearDueDate_3_ahead 3 "Task"%string "Read Active"%string.

Definition twin_key_clearDueDate_3_value : Prop :=
  key_same grace.shared_todo_twins.clearDueDate_3_value 3 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_clearDueDate_3_read : Prop :=
  key_same grace.shared_todo_twins.clearDueDate_3_read 3 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_clearDueDate_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.clearDueDate_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_clearDueDate_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.clearDueDate_5_ahead 5 "Due Date"%string "Clear"%string.

Definition twin_key_clearDueDate_5_value : Prop :=
  key_held grace.shared_todo_twins.clearDueDate_5_value 5 "Task"%string "Read Active"%string (found "taskId"%string) "Due Date"%string "Clear"%string 0.

Definition twin_key_clearDueDate_5_read : Prop :=
  key_held grace.shared_todo_twins.clearDueDate_5_read 5 "Task"%string "Read Active"%string (found "taskId"%string) "Due Date"%string "Clear"%string 0.

Definition twin_key_setReaction_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.setReaction_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_setReaction_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.setReaction_2_ahead 2 "Task"%string "Read"%string.

Definition twin_key_setReaction_2_value : Prop :=
  key_same grace.shared_todo_twins.setReaction_2_value 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_setReaction_2_read : Prop :=
  key_same grace.shared_todo_twins.setReaction_2_read 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_setReaction_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.setReaction_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_setReaction_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.setReaction_4_ahead 4 "Reaction"%string "React"%string.

Definition twin_key_setReaction_4_value : Prop :=
  key_held grace.shared_todo_twins.setReaction_4_value 4 "Task"%string "Read"%string (found "taskId"%string) "Reaction"%string "React"%string 1.

Definition twin_key_setReaction_4_read : Prop :=
  key_held grace.shared_todo_twins.setReaction_4_read 4 "Task"%string "Read"%string (found "taskId"%string) "Reaction"%string "React"%string 1.

Definition twin_key_replaceReaction_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.replaceReaction_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_replaceReaction_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.replaceReaction_2_ahead 2 "Task"%string "Read"%string.

Definition twin_key_replaceReaction_2_value : Prop :=
  key_same grace.shared_todo_twins.replaceReaction_2_value 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_replaceReaction_2_read : Prop :=
  key_same grace.shared_todo_twins.replaceReaction_2_read 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_replaceReaction_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.replaceReaction_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_replaceReaction_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.replaceReaction_4_ahead 4 "Reaction"%string "Clear"%string.

Definition twin_key_replaceReaction_4_value : Prop :=
  key_held grace.shared_todo_twins.replaceReaction_4_value 4 "Task"%string "Read"%string (found "taskId"%string) "Reaction"%string "Clear"%string 0.

Definition twin_key_replaceReaction_4_read : Prop :=
  key_held grace.shared_todo_twins.replaceReaction_4_read 4 "Task"%string "Read"%string (found "taskId"%string) "Reaction"%string "Clear"%string 0.

Definition twin_key_clearReaction_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.clearReaction_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_clearReaction_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.clearReaction_2_ahead 2 "Task"%string "Read"%string.

Definition twin_key_clearReaction_2_value : Prop :=
  key_same grace.shared_todo_twins.clearReaction_2_value 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_clearReaction_2_read : Prop :=
  key_same grace.shared_todo_twins.clearReaction_2_read 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_clearReaction_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.clearReaction_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_clearReaction_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.clearReaction_4_ahead 4 "Reaction"%string "Look Up"%string.

Definition twin_key_clearReaction_4_value : Prop :=
  key_held grace.shared_todo_twins.clearReaction_4_value 4 "Task"%string "Read"%string (found "taskId"%string) "Reaction"%string "Look Up"%string 1.

Definition twin_key_clearReaction_4_read : Prop :=
  key_held grace.shared_todo_twins.clearReaction_4_read 4 "Task"%string "Read"%string (found "taskId"%string) "Reaction"%string "Look Up"%string 1.

Definition twin_key_clearAnyReaction_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.clearAnyReaction_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_clearAnyReaction_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.clearAnyReaction_2_ahead 2 "Task"%string "Read"%string.

Definition twin_key_clearAnyReaction_2_value : Prop :=
  key_same grace.shared_todo_twins.clearAnyReaction_2_value 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_clearAnyReaction_2_read : Prop :=
  key_same grace.shared_todo_twins.clearAnyReaction_2_read 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_clearAnyReaction_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.clearAnyReaction_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_clearAnyReaction_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.clearAnyReaction_4_ahead 4 "Reaction"%string "Clear"%string.

Definition twin_key_clearAnyReaction_4_value : Prop :=
  key_held grace.shared_todo_twins.clearAnyReaction_4_value 4 "Task"%string "Read"%string (found "taskId"%string) "Reaction"%string "Clear"%string 0.

Definition twin_key_clearAnyReaction_4_read : Prop :=
  key_held grace.shared_todo_twins.clearAnyReaction_4_read 4 "Task"%string "Read"%string (found "taskId"%string) "Reaction"%string "Clear"%string 0.

Definition twin_key_take_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.take_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_take_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.take_2_ahead 2 "Task"%string "Read Active"%string.

Definition twin_key_take_2_value : Prop :=
  key_same grace.shared_todo_twins.take_2_value 2 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_take_2_read : Prop :=
  key_same grace.shared_todo_twins.take_2_read 2 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_take_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.take_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_take_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.take_4_ahead 4 "Assignment"%string "Assign"%string.

Definition twin_key_take_4_value : Prop :=
  key_held grace.shared_todo_twins.take_4_value 4 "Task"%string "Read Active"%string (found "taskId"%string) "Assignment"%string "Assign"%string 0.

Definition twin_key_take_4_read : Prop :=
  key_held grace.shared_todo_twins.take_4_read 4 "Task"%string "Read Active"%string (found "taskId"%string) "Assignment"%string "Assign"%string 0.

Definition twin_key_drop_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.drop_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_drop_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.drop_2_ahead 2 "Task"%string "Read Active"%string.

Definition twin_key_drop_2_value : Prop :=
  key_same grace.shared_todo_twins.drop_2_value 2 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_drop_2_read : Prop :=
  key_same grace.shared_todo_twins.drop_2_read 2 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_drop_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.drop_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_drop_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.drop_4_ahead 4 "Assignment"%string "Release"%string.

Definition twin_key_drop_4_value : Prop :=
  key_held grace.shared_todo_twins.drop_4_value 4 "Task"%string "Read Active"%string (found "taskId"%string) "Assignment"%string "Release"%string 0.

Definition twin_key_drop_4_read : Prop :=
  key_held grace.shared_todo_twins.drop_4_read 4 "Task"%string "Read Active"%string (found "taskId"%string) "Assignment"%string "Release"%string 0.

Definition twin_key_unassign_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.unassign_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_unassign_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.unassign_2_ahead 2 "Task"%string "Read Active"%string.

Definition twin_key_unassign_2_value : Prop :=
  key_same grace.shared_todo_twins.unassign_2_value 2 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_unassign_2_read : Prop :=
  key_same grace.shared_todo_twins.unassign_2_read 2 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_unassign_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.unassign_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_unassign_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.unassign_4_ahead 4 "Assignment"%string "Recall For Task"%string.

Definition twin_key_unassign_4_value : Prop :=
  key_held grace.shared_todo_twins.unassign_4_value 4 "Task"%string "Read Active"%string (found "taskId"%string) "Assignment"%string "Recall For Task"%string 0.

Definition twin_key_unassign_4_read : Prop :=
  key_held grace.shared_todo_twins.unassign_4_read 4 "Task"%string "Read Active"%string (found "taskId"%string) "Assignment"%string "Recall For Task"%string 0.

Definition twin_key_reassign_3_dropped : Prop :=
  key_kept grace.shared_todo_twins.reassign_3_dropped 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

Definition twin_key_reassign_3_ahead : Prop :=
  key_precedes grace.shared_todo_twins.reassign_3_ahead 3 "Task"%string "Read Active"%string.

Definition twin_key_reassign_3_value : Prop :=
  key_same grace.shared_todo_twins.reassign_3_value 3 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_reassign_3_read : Prop :=
  key_same grace.shared_todo_twins.reassign_3_read 3 "List"%string "Read List"%string 0 "Task"%string "Read Active"%string 0.

Definition twin_key_reassign_6_dropped : Prop :=
  key_kept grace.shared_todo_twins.reassign_6_dropped 6 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (6)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_reassign_6_ahead : Prop :=
  key_precedes grace.shared_todo_twins.reassign_6_ahead 6 "Assignment"%string "Reassign For Task"%string.

Definition twin_key_reassign_6_value : Prop :=
  key_held grace.shared_todo_twins.reassign_6_value 6 "Task"%string "Read Active"%string (found "taskId"%string) "Assignment"%string "Reassign For Task"%string 0.

Definition twin_key_reassign_6_read : Prop :=
  key_held grace.shared_todo_twins.reassign_6_read 6 "Task"%string "Read Active"%string (found "taskId"%string) "Assignment"%string "Reassign For Task"%string 0.

Definition twin_key_complete_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.complete_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_complete_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.complete_2_ahead 2 "Task"%string "Read"%string.

Definition twin_key_complete_2_value : Prop :=
  key_same grace.shared_todo_twins.complete_2_value 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_complete_2_read : Prop :=
  key_same grace.shared_todo_twins.complete_2_read 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_complete_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.complete_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_complete_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.complete_4_ahead 4 "Task"%string "Complete"%string.

Definition twin_key_complete_4_value : Prop :=
  key_held grace.shared_todo_twins.complete_4_value 4 "Task"%string "Read"%string (found "taskId"%string) "Task"%string "Complete"%string 0.

Definition twin_key_complete_4_read : Prop :=
  key_held grace.shared_todo_twins.complete_4_read 4 "Task"%string "Read"%string (found "taskId"%string) "Task"%string "Complete"%string 0.

Definition twin_key_reopenTask_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.reopenTask_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_reopenTask_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.reopenTask_2_ahead 2 "Task"%string "Read"%string.

Definition twin_key_reopenTask_2_value : Prop :=
  key_same grace.shared_todo_twins.reopenTask_2_value 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_reopenTask_2_read : Prop :=
  key_same grace.shared_todo_twins.reopenTask_2_read 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

Definition twin_key_reopenTask_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.reopenTask_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_reopenTask_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.reopenTask_4_ahead 4 "Task"%string "Reopen"%string.

Definition twin_key_reopenTask_4_value : Prop :=
  key_held grace.shared_todo_twins.reopenTask_4_value 4 "Task"%string "Read"%string (found "taskId"%string) "Task"%string "Reopen"%string 0.

Definition twin_key_reopenTask_4_read : Prop :=
  key_held grace.shared_todo_twins.reopenTask_4_read 4 "Task"%string "Read"%string (found "taskId"%string) "Task"%string "Reopen"%string 0.

Definition twin_key_accept_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.accept_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "none"%string).

Definition twin_key_accept_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.accept_5_ahead 5 "list Ordering"%string "Place Item"%string.

Definition twin_key_accept_5_value : Prop :=
  key_same grace.shared_todo_twins.accept_5_value 5 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

Definition twin_key_accept_5_read : Prop :=
  key_same grace.shared_todo_twins.accept_5_read 5 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

Definition twin_key_readList_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.readList_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_readList_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.readList_2_ahead 2 "task Ordering"%string "Read Order"%string.

Definition twin_key_readList_2_value : Prop :=
  key_same grace.shared_todo_twins.readList_2_value 2 "List"%string "Read List"%string 0 "task Ordering"%string "Read Order"%string 0.

Definition twin_key_readList_2_read : Prop :=
  key_same grace.shared_todo_twins.readList_2_read 2 "List"%string "Read List"%string 0 "task Ordering"%string "Read Order"%string 0.

Definition twin_key_addAgent_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.addAgent_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "none"%string).

Definition twin_key_addAgent_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.addAgent_5_ahead 5 "list Ordering"%string "Place Item"%string.

Definition twin_key_addAgent_5_value : Prop :=
  key_same grace.shared_todo_twins.addAgent_5_value 5 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

Definition twin_key_addAgent_5_read : Prop :=
  key_same grace.shared_todo_twins.addAgent_5_read 5 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

Definition twin_key_removeAgent_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.removeAgent_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

Definition twin_key_removeAgent_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.removeAgent_4_ahead 4 "task Ordering"%string "Read Order"%string.

Definition twin_key_removeAgent_4_value : Prop :=
  key_same grace.shared_todo_twins.removeAgent_4_value 4 "List"%string "Read List"%string 0 "task Ordering"%string "Read Order"%string 0.

Definition twin_key_removeAgent_4_read : Prop :=
  key_same grace.shared_todo_twins.removeAgent_4_read 4 "List"%string "Read List"%string 0 "task Ordering"%string "Read Order"%string 0.

Definition twin_key_leaveList_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.leaveList_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

Definition twin_key_leaveList_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.leaveList_4_ahead 4 "task Ordering"%string "Read Order"%string.

Definition twin_key_leaveList_4_value : Prop :=
  key_same grace.shared_todo_twins.leaveList_4_value 4 "List"%string "Read List"%string 0 "task Ordering"%string "Read Order"%string 0.

Definition twin_key_leaveList_4_read : Prop :=
  key_same grace.shared_todo_twins.leaveList_4_read 4 "List"%string "Read List"%string 0 "task Ordering"%string "Read Order"%string 0.

