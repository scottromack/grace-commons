(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_twins key_form.

Definition twin_key_renameList_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.renameList_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

Definition twin_key_renameList_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.renameList_4_ahead 4 "List"%string "Rename List"%string.

Definition twin_key_addTask_3_dropped : Prop :=
  key_kept grace.shared_todo_twins.addTask_3_dropped 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

Definition twin_key_addTask_3_ahead : Prop :=
  key_precedes grace.shared_todo_twins.addTask_3_ahead 3 "Task"%string "Add"%string.

Definition twin_key_editTask_3_dropped : Prop :=
  key_kept grace.shared_todo_twins.editTask_3_dropped 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

Definition twin_key_editTask_3_ahead : Prop :=
  key_precedes grace.shared_todo_twins.editTask_3_ahead 3 "Task"%string "Read"%string.

Definition twin_key_editTask_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.editTask_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_editTask_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.editTask_5_ahead 5 "Task"%string "Edit"%string.

Definition twin_key_moveTask_3_dropped : Prop :=
  key_kept grace.shared_todo_twins.moveTask_3_dropped 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

Definition twin_key_moveTask_3_ahead : Prop :=
  key_precedes grace.shared_todo_twins.moveTask_3_ahead 3 "Task"%string "Read Active"%string.

Definition twin_key_moveTask_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.moveTask_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_moveTask_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.moveTask_5_ahead 5 "task Ordering"%string "Move Item"%string.

Definition twin_key_deleteTask_3_dropped : Prop :=
  key_kept grace.shared_todo_twins.deleteTask_3_dropped 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

Definition twin_key_deleteTask_3_ahead : Prop :=
  key_precedes grace.shared_todo_twins.deleteTask_3_ahead 3 "Task"%string "Read"%string.

Definition twin_key_deleteTask_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.deleteTask_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_deleteTask_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.deleteTask_5_ahead 5 "Task"%string "Delete"%string.

Definition twin_key_restoreTask_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.restoreTask_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

Definition twin_key_restoreTask_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.restoreTask_4_ahead 4 "list Ordering"%string "Place Item"%string.

Definition twin_key_restoreTask_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.restoreTask_5_dropped 5 (fun rt input session injected answers => hydra.core.lib.logic.not (grace.shared_todo_seam.runtime_same rt (grace.shared_todo_seam.runtime_field rt "listId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers))) (grace.shared_todo_seam.runtime_field rt "list id"%string input)) = true).

Definition twin_key_restoreTask_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.restoreTask_5_ahead 5 "list Ordering"%string "Place Item"%string.

Definition twin_key_setDueDate_3_dropped : Prop :=
  key_kept grace.shared_todo_twins.setDueDate_3_dropped 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

Definition twin_key_setDueDate_3_ahead : Prop :=
  key_precedes grace.shared_todo_twins.setDueDate_3_ahead 3 "Task"%string "Read Active"%string.

Definition twin_key_setDueDate_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.setDueDate_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_setDueDate_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.setDueDate_5_ahead 5 "Due Date"%string "Set"%string.

Definition twin_key_clearDueDate_3_dropped : Prop :=
  key_kept grace.shared_todo_twins.clearDueDate_3_dropped 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

Definition twin_key_clearDueDate_3_ahead : Prop :=
  key_precedes grace.shared_todo_twins.clearDueDate_3_ahead 3 "Task"%string "Read Active"%string.

Definition twin_key_clearDueDate_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.clearDueDate_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_clearDueDate_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.clearDueDate_5_ahead 5 "Due Date"%string "Clear"%string.

Definition twin_key_setReaction_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.setReaction_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_setReaction_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.setReaction_2_ahead 2 "Task"%string "Read"%string.

Definition twin_key_setReaction_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.setReaction_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_setReaction_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.setReaction_4_ahead 4 "Reaction"%string "React"%string.

Definition twin_key_replaceReaction_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.replaceReaction_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_replaceReaction_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.replaceReaction_2_ahead 2 "Task"%string "Read"%string.

Definition twin_key_replaceReaction_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.replaceReaction_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_replaceReaction_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.replaceReaction_4_ahead 4 "Reaction"%string "Clear"%string.

Definition twin_key_clearReaction_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.clearReaction_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_clearReaction_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.clearReaction_2_ahead 2 "Task"%string "Read"%string.

Definition twin_key_clearReaction_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.clearReaction_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_clearReaction_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.clearReaction_4_ahead 4 "Reaction"%string "Look Up"%string.

Definition twin_key_clearAnyReaction_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.clearAnyReaction_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_clearAnyReaction_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.clearAnyReaction_2_ahead 2 "Task"%string "Read"%string.

Definition twin_key_clearAnyReaction_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.clearAnyReaction_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_clearAnyReaction_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.clearAnyReaction_4_ahead 4 "Reaction"%string "Clear"%string.

Definition twin_key_take_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.take_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_take_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.take_2_ahead 2 "Task"%string "Read Active"%string.

Definition twin_key_take_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.take_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_take_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.take_4_ahead 4 "Assignment"%string "Assign"%string.

Definition twin_key_drop_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.drop_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_drop_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.drop_2_ahead 2 "Task"%string "Read Active"%string.

Definition twin_key_drop_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.drop_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_drop_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.drop_4_ahead 4 "Assignment"%string "Release"%string.

Definition twin_key_unassign_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.unassign_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_unassign_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.unassign_2_ahead 2 "Task"%string "Read Active"%string.

Definition twin_key_unassign_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.unassign_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_unassign_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.unassign_4_ahead 4 "Assignment"%string "Recall For Task"%string.

Definition twin_key_reassign_3_dropped : Prop :=
  key_kept grace.shared_todo_twins.reassign_3_dropped 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

Definition twin_key_reassign_3_ahead : Prop :=
  key_precedes grace.shared_todo_twins.reassign_3_ahead 3 "Task"%string "Read Active"%string.

Definition twin_key_reassign_6_dropped : Prop :=
  key_kept grace.shared_todo_twins.reassign_6_dropped 6 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (6)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_reassign_6_ahead : Prop :=
  key_precedes grace.shared_todo_twins.reassign_6_ahead 6 "Assignment"%string "Reassign For Task"%string.

Definition twin_key_complete_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.complete_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_complete_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.complete_2_ahead 2 "Task"%string "Read"%string.

Definition twin_key_complete_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.complete_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_complete_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.complete_4_ahead 4 "Task"%string "Complete"%string.

Definition twin_key_reopenTask_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.reopenTask_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_reopenTask_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.reopenTask_2_ahead 2 "Task"%string "Read"%string.

Definition twin_key_reopenTask_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.reopenTask_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

Definition twin_key_reopenTask_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.reopenTask_4_ahead 4 "Task"%string "Reopen"%string.

Definition twin_key_accept_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.accept_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "none"%string).

Definition twin_key_accept_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.accept_5_ahead 5 "list Ordering"%string "Place Item"%string.

Definition twin_key_addAgent_5_dropped : Prop :=
  key_kept grace.shared_todo_twins.addAgent_5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "none"%string).

Definition twin_key_addAgent_5_ahead : Prop :=
  key_precedes grace.shared_todo_twins.addAgent_5_ahead 5 "list Ordering"%string "Place Item"%string.

Definition twin_key_removeAgent_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.removeAgent_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

Definition twin_key_removeAgent_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.removeAgent_4_ahead 4 "task Ordering"%string "Read Order"%string.

Definition twin_key_leaveList_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.leaveList_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

Definition twin_key_leaveList_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.leaveList_4_ahead 4 "task Ordering"%string "Read Order"%string.

