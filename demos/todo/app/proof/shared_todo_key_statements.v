(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form.

(* Key check 1: rename list: List's Read List, the answer at place 4 among the answers (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7)); the calls after it: List's Rename List, list Ordering's Place Item. *)
Definition key_renameList_4 : Prop :=
  key_kept grace.shared_todo_service.renameList 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

(* Key check 1, call 1: List's Rename List takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_renameList_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.renameList 4 "List"%string "Rename List"%string.

(* Key check 1, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_renameList_4_w2 : Prop :=
  key_precedes grace.shared_todo_service.renameList 4 "list Ordering"%string "Place Item"%string.

(* Key check 2: add task: List's Read List, the answer at place 3 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Add, Task's Read Task, task Ordering's Place Item, list Ordering's Place Item. *)
Definition key_addTask_3 : Prop :=
  key_kept grace.shared_todo_service.addTask 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

(* Key check 2, call 1: Task's Add takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_addTask_3_w1 : Prop :=
  key_precedes grace.shared_todo_service.addTask 3 "Task"%string "Add"%string.

(* Key check 2, call 2: task Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_addTask_3_w2 : Prop :=
  key_precedes grace.shared_todo_service.addTask 3 "task Ordering"%string "Place Item"%string.

(* Key check 2, call 3: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_addTask_3_w3 : Prop :=
  key_precedes grace.shared_todo_service.addTask 3 "list Ordering"%string "Place Item"%string.

(* Key check 3: edit task: List's Read List, the answer at place 3 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read, Task's Edit, list Ordering's Place Item. *)
Definition key_editTask_3 : Prop :=
  key_kept grace.shared_todo_service.editTask 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

(* Key check 3, call 1: Task's Read takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_editTask_3_w1 : Prop :=
  key_precedes grace.shared_todo_service.editTask 3 "Task"%string "Read"%string.

(* Key check 3, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_editTask_3_w2 : Prop :=
  key_precedes grace.shared_todo_service.editTask 3 "list Ordering"%string "Place Item"%string.

(* Key check 4: edit task: Task's Read, the answer at place 5 among the answers (the edit task row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Task's Edit, list Ordering's Place Item. *)
Definition key_editTask_5 : Prop :=
  key_kept grace.shared_todo_service.editTask 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 4, call 1: Task's Edit takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_editTask_5_w1 : Prop :=
  key_precedes grace.shared_todo_service.editTask 5 "Task"%string "Edit"%string.

(* Key check 5: move task: List's Read List, the answer at place 3 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read Active, task Ordering's Move Item, list Ordering's Place Item. *)
Definition key_moveTask_3 : Prop :=
  key_kept grace.shared_todo_service.moveTask 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

(* Key check 5, call 1: Task's Read Active takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveTask_3_w1 : Prop :=
  key_precedes grace.shared_todo_service.moveTask 3 "Task"%string "Read Active"%string.

(* Key check 5, call 2: task Ordering's Move Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveTask_3_w2 : Prop :=
  key_precedes grace.shared_todo_service.moveTask 3 "task Ordering"%string "Move Item"%string.

(* Key check 5, call 3: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveTask_3_w3 : Prop :=
  key_precedes grace.shared_todo_service.moveTask 3 "list Ordering"%string "Place Item"%string.

(* Key check 6: move task: Task's Read Active, the answer at place 5 among the answers (the move task row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: task Ordering's Move Item, list Ordering's Place Item. *)
Definition key_moveTask_5 : Prop :=
  key_kept grace.shared_todo_service.moveTask 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 6, call 1: task Ordering's Move Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveTask_5_w1 : Prop :=
  key_precedes grace.shared_todo_service.moveTask 5 "task Ordering"%string "Move Item"%string.

(* Key check 7: delete task: List's Read List, the answer at place 3 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read, Task's Delete, list Ordering's Place Item. *)
Definition key_deleteTask_3 : Prop :=
  key_kept grace.shared_todo_service.deleteTask 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

(* Key check 7, call 1: Task's Read takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_deleteTask_3_w1 : Prop :=
  key_precedes grace.shared_todo_service.deleteTask 3 "Task"%string "Read"%string.

(* Key check 7, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_deleteTask_3_w2 : Prop :=
  key_precedes grace.shared_todo_service.deleteTask 3 "list Ordering"%string "Place Item"%string.

(* Key check 8: delete task: Task's Read, the answer at place 5 among the answers (the delete task row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Task's Delete, list Ordering's Place Item. *)
Definition key_deleteTask_5 : Prop :=
  key_kept grace.shared_todo_service.deleteTask 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 8, call 1: Task's Delete takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_deleteTask_5_w1 : Prop :=
  key_precedes grace.shared_todo_service.deleteTask 5 "Task"%string "Delete"%string.

(* Key check 9: restore task: List's Read List, the answer at place 4 among the answers (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7)); the calls after it: Task's Read Task, Task's Restore, list Ordering's Place Item. *)
Definition key_restoreTask_4 : Prop :=
  key_kept grace.shared_todo_service.restoreTask 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

(* Key check 9, call 1: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_restoreTask_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.restoreTask 4 "list Ordering"%string "Place Item"%string.

(* Key check 10: restore task: Task's Read Task, the answer at place 5 among the answers (Bonds Key 33, Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 33, Key 34); the calls after it: Task's Restore, list Ordering's Place Item. *)
Definition key_restoreTask_5 : Prop :=
  key_kept grace.shared_todo_service.restoreTask 5 (fun rt input session injected answers => hydra.core.lib.logic.not (grace.shared_todo_seam.runtime_same rt (grace.shared_todo_seam.runtime_field rt "listId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers))) (grace.shared_todo_seam.runtime_field rt "list id"%string input)) = true).

(* Key check 10, call 1: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_restoreTask_5_w1 : Prop :=
  key_precedes grace.shared_todo_service.restoreTask 5 "list Ordering"%string "Place Item"%string.

(* Key check 11: move to list: List's Read List, the answer at place 4 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: List's Read List, Actor Identity's Read Actor, Task's Read Active, Task's Move, task Ordering's Remove Item, task Ordering's Place Item, Assignment's Active For, Actor Identity's Read Actor, Permissions's Permitted, Assignment's Recall For Task, Reaction's Count, Permissions's Read, Reaction's Look Up, Actor Identity's Read Actor, Permissions's Permitted, Reaction's Clear, list Ordering's Place Item. *)
Definition key_moveToList_4 : Prop :=
  key_kept grace.shared_todo_service.moveToList 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

(* Key check 11, call 1: Task's Read Active takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveToList_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.moveToList 4 "Task"%string "Read Active"%string.

(* Key check 11, call 2: task Ordering's Remove Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveToList_4_w2 : Prop :=
  key_precedes grace.shared_todo_service.moveToList 4 "task Ordering"%string "Remove Item"%string.

(* Key check 12: move to list: List's Read List, the answer at place 5 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read Active, Task's Move, task Ordering's Remove Item, task Ordering's Place Item, Assignment's Active For, Actor Identity's Read Actor, Permissions's Permitted, Assignment's Recall For Task, Reaction's Count, Permissions's Read, Reaction's Look Up, Actor Identity's Read Actor, Permissions's Permitted, Reaction's Clear, list Ordering's Place Item. *)
Definition key_moveToList_5 : Prop :=
  key_kept grace.shared_todo_service.moveToList 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "none"%string).

(* Key check 12, call 1: Task's Move takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveToList_5_w1 : Prop :=
  key_precedes grace.shared_todo_service.moveToList 5 "Task"%string "Move"%string.

(* Key check 12, call 2: task Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveToList_5_w2 : Prop :=
  key_precedes grace.shared_todo_service.moveToList 5 "task Ordering"%string "Place Item"%string.

(* Key check 13: move to list: Task's Read Active, the answer at place 7 among the answers (the move to list row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Task's Move, task Ordering's Remove Item, task Ordering's Place Item, Assignment's Active For, Actor Identity's Read Actor, Permissions's Permitted, Assignment's Recall For Task, Reaction's Count, Permissions's Read, Reaction's Look Up, Actor Identity's Read Actor, Permissions's Permitted, Reaction's Clear, list Ordering's Place Item. *)
Definition key_moveToList_7 : Prop :=
  key_kept grace.shared_todo_service.moveToList 7 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (7)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 13, call 1: Task's Move takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveToList_7_w1 : Prop :=
  key_precedes grace.shared_todo_service.moveToList 7 "Task"%string "Move"%string.

(* Key check 13, call 2: task Ordering's Remove Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveToList_7_w2 : Prop :=
  key_precedes grace.shared_todo_service.moveToList 7 "task Ordering"%string "Remove Item"%string.

(* Key check 13, call 3: task Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveToList_7_w3 : Prop :=
  key_precedes grace.shared_todo_service.moveToList 7 "task Ordering"%string "Place Item"%string.

(* Key check 13, call 4: Assignment's Active For takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveToList_7_w4 : Prop :=
  key_precedes grace.shared_todo_service.moveToList 7 "Assignment"%string "Active For"%string.

(* Key check 13, call 5: Assignment's Recall For Task takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveToList_7_w5 : Prop :=
  key_precedes grace.shared_todo_service.moveToList 7 "Assignment"%string "Recall For Task"%string.

(* Key check 13, call 6: Reaction's Count takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveToList_7_w6 : Prop :=
  key_precedes grace.shared_todo_service.moveToList 7 "Reaction"%string "Count"%string.

(* Key check 13, call 7: Reaction's Look Up takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveToList_7_w7 : Prop :=
  key_precedes grace.shared_todo_service.moveToList 7 "Reaction"%string "Look Up"%string.

(* Key check 13, call 8: Reaction's Clear takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_moveToList_7_w8 : Prop :=
  key_precedes grace.shared_todo_service.moveToList 7 "Reaction"%string "Clear"%string.

(* Key check 14: set due date: List's Read List, the answer at place 3 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read Active, Due Date's Set, list Ordering's Place Item. *)
Definition key_setDueDate_3 : Prop :=
  key_kept grace.shared_todo_service.setDueDate 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

(* Key check 14, call 1: Task's Read Active takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_setDueDate_3_w1 : Prop :=
  key_precedes grace.shared_todo_service.setDueDate 3 "Task"%string "Read Active"%string.

(* Key check 14, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_setDueDate_3_w2 : Prop :=
  key_precedes grace.shared_todo_service.setDueDate 3 "list Ordering"%string "Place Item"%string.

(* Key check 15: set due date: Task's Read Active, the answer at place 5 among the answers (the set due date row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Due Date's Set, list Ordering's Place Item. *)
Definition key_setDueDate_5 : Prop :=
  key_kept grace.shared_todo_service.setDueDate 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 15, call 1: Due Date's Set takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_setDueDate_5_w1 : Prop :=
  key_precedes grace.shared_todo_service.setDueDate 5 "Due Date"%string "Set"%string.

(* Key check 16: clear due date: List's Read List, the answer at place 3 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read Active, Due Date's Clear, list Ordering's Place Item. *)
Definition key_clearDueDate_3 : Prop :=
  key_kept grace.shared_todo_service.clearDueDate 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

(* Key check 16, call 1: Task's Read Active takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_clearDueDate_3_w1 : Prop :=
  key_precedes grace.shared_todo_service.clearDueDate 3 "Task"%string "Read Active"%string.

(* Key check 16, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_clearDueDate_3_w2 : Prop :=
  key_precedes grace.shared_todo_service.clearDueDate 3 "list Ordering"%string "Place Item"%string.

(* Key check 17: clear due date: Task's Read Active, the answer at place 5 among the answers (the clear due date row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Due Date's Clear, list Ordering's Place Item. *)
Definition key_clearDueDate_5 : Prop :=
  key_kept grace.shared_todo_service.clearDueDate 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 17, call 1: Due Date's Clear takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_clearDueDate_5_w1 : Prop :=
  key_precedes grace.shared_todo_service.clearDueDate 5 "Due Date"%string "Clear"%string.

(* Key check 18: set reaction: List's Read List, the answer at place 2 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read, Reaction's React, list Ordering's Place Item. *)
Definition key_setReaction_2 : Prop :=
  key_kept grace.shared_todo_service.setReaction 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 18, call 1: Task's Read takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_setReaction_2_w1 : Prop :=
  key_precedes grace.shared_todo_service.setReaction 2 "Task"%string "Read"%string.

(* Key check 18, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_setReaction_2_w2 : Prop :=
  key_precedes grace.shared_todo_service.setReaction 2 "list Ordering"%string "Place Item"%string.

(* Key check 19: set reaction: Task's Read, the answer at place 4 among the answers (the set reaction row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Reaction's React, list Ordering's Place Item. *)
Definition key_setReaction_4 : Prop :=
  key_kept grace.shared_todo_service.setReaction 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 19, call 1: Reaction's React takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_setReaction_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.setReaction 4 "Reaction"%string "React"%string.

(* Key check 20: replace reaction: List's Read List, the answer at place 2 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read, Reaction's Clear, Reaction's React, list Ordering's Place Item. *)
Definition key_replaceReaction_2 : Prop :=
  key_kept grace.shared_todo_service.replaceReaction 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 20, call 1: Task's Read takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_replaceReaction_2_w1 : Prop :=
  key_precedes grace.shared_todo_service.replaceReaction 2 "Task"%string "Read"%string.

(* Key check 20, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_replaceReaction_2_w2 : Prop :=
  key_precedes grace.shared_todo_service.replaceReaction 2 "list Ordering"%string "Place Item"%string.

(* Key check 21: replace reaction: Task's Read, the answer at place 4 among the answers (the replace reaction row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Reaction's Clear, Reaction's React, list Ordering's Place Item. *)
Definition key_replaceReaction_4 : Prop :=
  key_kept grace.shared_todo_service.replaceReaction 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 21, call 1: Reaction's Clear takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_replaceReaction_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.replaceReaction 4 "Reaction"%string "Clear"%string.

(* Key check 21, call 2: Reaction's React takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_replaceReaction_4_w2 : Prop :=
  key_precedes grace.shared_todo_service.replaceReaction 4 "Reaction"%string "React"%string.

(* Key check 22: clear reaction: List's Read List, the answer at place 2 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read, Reaction's Look Up, Reaction's Withdraw, list Ordering's Place Item. *)
Definition key_clearReaction_2 : Prop :=
  key_kept grace.shared_todo_service.clearReaction 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 22, call 1: Task's Read takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_clearReaction_2_w1 : Prop :=
  key_precedes grace.shared_todo_service.clearReaction 2 "Task"%string "Read"%string.

(* Key check 22, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_clearReaction_2_w2 : Prop :=
  key_precedes grace.shared_todo_service.clearReaction 2 "list Ordering"%string "Place Item"%string.

(* Key check 23: clear reaction: Task's Read, the answer at place 4 among the answers (the clear reaction row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Reaction's Look Up, Reaction's Withdraw, list Ordering's Place Item. *)
Definition key_clearReaction_4 : Prop :=
  key_kept grace.shared_todo_service.clearReaction 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 23, call 1: Reaction's Look Up takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_clearReaction_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.clearReaction 4 "Reaction"%string "Look Up"%string.

(* Key check 23, call 2: Reaction's Withdraw takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_clearReaction_4_w2 : Prop :=
  key_precedes grace.shared_todo_service.clearReaction 4 "Reaction"%string "Withdraw"%string.

(* Key check 24: clear any reaction: List's Read List, the answer at place 2 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read, Reaction's Clear, list Ordering's Place Item. *)
Definition key_clearAnyReaction_2 : Prop :=
  key_kept grace.shared_todo_service.clearAnyReaction 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 24, call 1: Task's Read takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_clearAnyReaction_2_w1 : Prop :=
  key_precedes grace.shared_todo_service.clearAnyReaction 2 "Task"%string "Read"%string.

(* Key check 24, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_clearAnyReaction_2_w2 : Prop :=
  key_precedes grace.shared_todo_service.clearAnyReaction 2 "list Ordering"%string "Place Item"%string.

(* Key check 25: clear any reaction: Task's Read, the answer at place 4 among the answers (the clear any reaction row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Reaction's Clear, list Ordering's Place Item. *)
Definition key_clearAnyReaction_4 : Prop :=
  key_kept grace.shared_todo_service.clearAnyReaction 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 25, call 1: Reaction's Clear takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_clearAnyReaction_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.clearAnyReaction 4 "Reaction"%string "Clear"%string.

(* Key check 26: take: List's Read List, the answer at place 2 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read Active, Assignment's Assign, list Ordering's Place Item. *)
Definition key_take_2 : Prop :=
  key_kept grace.shared_todo_service.take 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 26, call 1: Task's Read Active takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_take_2_w1 : Prop :=
  key_precedes grace.shared_todo_service.take 2 "Task"%string "Read Active"%string.

(* Key check 26, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_take_2_w2 : Prop :=
  key_precedes grace.shared_todo_service.take 2 "list Ordering"%string "Place Item"%string.

(* Key check 27: take: Task's Read Active, the answer at place 4 among the answers (the take row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Assignment's Assign, list Ordering's Place Item. *)
Definition key_take_4 : Prop :=
  key_kept grace.shared_todo_service.take 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 27, call 1: Assignment's Assign takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_take_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.take 4 "Assignment"%string "Assign"%string.

(* Key check 28: drop: List's Read List, the answer at place 2 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read Active, Assignment's Release, list Ordering's Place Item. *)
Definition key_drop_2 : Prop :=
  key_kept grace.shared_todo_service.drop 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 28, call 1: Task's Read Active takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_drop_2_w1 : Prop :=
  key_precedes grace.shared_todo_service.drop 2 "Task"%string "Read Active"%string.

(* Key check 28, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_drop_2_w2 : Prop :=
  key_precedes grace.shared_todo_service.drop 2 "list Ordering"%string "Place Item"%string.

(* Key check 29: drop: Task's Read Active, the answer at place 4 among the answers (the drop row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Assignment's Release, list Ordering's Place Item. *)
Definition key_drop_4 : Prop :=
  key_kept grace.shared_todo_service.drop 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 29, call 1: Assignment's Release takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_drop_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.drop 4 "Assignment"%string "Release"%string.

(* Key check 30: unassign: List's Read List, the answer at place 2 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read Active, Assignment's Recall For Task, list Ordering's Place Item. *)
Definition key_unassign_2 : Prop :=
  key_kept grace.shared_todo_service.unassign 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 30, call 1: Task's Read Active takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_unassign_2_w1 : Prop :=
  key_precedes grace.shared_todo_service.unassign 2 "Task"%string "Read Active"%string.

(* Key check 30, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_unassign_2_w2 : Prop :=
  key_precedes grace.shared_todo_service.unassign 2 "list Ordering"%string "Place Item"%string.

(* Key check 31: unassign: Task's Read Active, the answer at place 4 among the answers (the unassign row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Assignment's Recall For Task, list Ordering's Place Item. *)
Definition key_unassign_4 : Prop :=
  key_kept grace.shared_todo_service.unassign 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 31, call 1: Assignment's Recall For Task takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_unassign_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.unassign 4 "Assignment"%string "Recall For Task"%string.

(* Key check 32: reassign: List's Read List, the answer at place 3 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Actor Identity's Read Actor, Task's Read Active, Permissions's Permitted, Assignment's Reassign For Task, list Ordering's Place Item. *)
Definition key_reassign_3 : Prop :=
  key_kept grace.shared_todo_service.reassign 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) = "none"%string).

(* Key check 32, call 1: Task's Read Active takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_reassign_3_w1 : Prop :=
  key_precedes grace.shared_todo_service.reassign 3 "Task"%string "Read Active"%string.

(* Key check 32, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_reassign_3_w2 : Prop :=
  key_precedes grace.shared_todo_service.reassign 3 "list Ordering"%string "Place Item"%string.

(* Key check 33: reassign: Task's Read Active, the answer at place 6 among the answers (the reassign row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Permissions's Permitted, Assignment's Reassign For Task, list Ordering's Place Item. *)
Definition key_reassign_6 : Prop :=
  key_kept grace.shared_todo_service.reassign 6 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (6)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 33, call 1: Assignment's Reassign For Task takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_reassign_6_w1 : Prop :=
  key_precedes grace.shared_todo_service.reassign 6 "Assignment"%string "Reassign For Task"%string.

(* Key check 34: complete: List's Read List, the answer at place 2 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read, Task's Complete, list Ordering's Place Item. *)
Definition key_complete_2 : Prop :=
  key_kept grace.shared_todo_service.complete 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 34, call 1: Task's Read takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_complete_2_w1 : Prop :=
  key_precedes grace.shared_todo_service.complete 2 "Task"%string "Read"%string.

(* Key check 34, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_complete_2_w2 : Prop :=
  key_precedes grace.shared_todo_service.complete 2 "list Ordering"%string "Place Item"%string.

(* Key check 35: complete: Task's Read, the answer at place 4 among the answers (the complete row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Task's Complete, list Ordering's Place Item. *)
Definition key_complete_4 : Prop :=
  key_kept grace.shared_todo_service.complete 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 35, call 1: Task's Complete takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_complete_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.complete 4 "Task"%string "Complete"%string.

(* Key check 36: reopen task: List's Read List, the answer at place 2 among the answers (Task's key need of list id that pairs tasks, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); the calls after it: Actor Identity's Read Actor, Task's Read, Task's Reopen, list Ordering's Place Item. *)
Definition key_reopenTask_2 : Prop :=
  key_kept grace.shared_todo_service.reopenTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 36, call 1: Task's Read takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_reopenTask_2_w1 : Prop :=
  key_precedes grace.shared_todo_service.reopenTask 2 "Task"%string "Read"%string.

(* Key check 36, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_reopenTask_2_w2 : Prop :=
  key_precedes grace.shared_todo_service.reopenTask 2 "list Ordering"%string "Place Item"%string.

(* Key check 37: reopen task: Task's Read, the answer at place 4 among the answers (the reopen task row); where it says the parent is absent, the step refuses not-known (App check 1, Bonds Key 24 (the Actions section)); the calls after it: Task's Reopen, list Ordering's Place Item. *)
Definition key_reopenTask_4 : Prop :=
  key_kept grace.shared_todo_service.reopenTask 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) (grace.shared_todo_seam.runtime_field rt "task id"%string input)) = true).

(* Key check 37, call 1: Task's Reopen takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_reopenTask_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.reopenTask 4 "Task"%string "Reopen"%string.

(* Key check 38: accept: List's Read List, the answer at place 5 among the answers (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7)); the calls after it: list Ordering's Place Item. *)
Definition key_accept_5 : Prop :=
  key_kept grace.shared_todo_service.accept 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "none"%string).

(* Key check 38, call 1: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_accept_5_w1 : Prop :=
  key_precedes grace.shared_todo_service.accept 5 "list Ordering"%string "Place Item"%string.

(* Key check 39: read list: List's Read List, the answer at place 2 among the answers (the read list row, Bonds Key 21, Key 24); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (the row's own Read List, Bonds Key 21)); the calls after it: task Ordering's Read Order, Task's Read, Assignment's Active For, Assignment's History For, Permissions's Read, Profile's Read Profile, Permissions's Read, Profile's Read Profile, Due Date's Read, Reaction's Count, Reaction's Look Up, Profile's Read Profile, Permissions's Read, Profile's Read Profile, Calendar Time's Read, Calendar Time's Day. *)
Definition key_readList_2 : Prop :=
  key_kept grace.shared_todo_service.readList 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 39, call 1: task Ordering's Read Order takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_readList_2_w1 : Prop :=
  key_precedes grace.shared_todo_service.readList 2 "task Ordering"%string "Read Order"%string.

(* Key check 39, call 2: Task's Read takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_readList_2_w2 : Prop :=
  key_precedes grace.shared_todo_service.readList 2 "Task"%string "Read"%string.

(* Key check 40: add agent: List's Read List, the answer at place 5 among the answers (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7)); the calls after it: Actor Identity's Read Actor, Permissions's Grant, list Ordering's Place Item, list Ordering's Place Item. *)
Definition key_addAgent_5 : Prop :=
  key_kept grace.shared_todo_service.addAgent 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "none"%string).

(* Key check 40, call 1: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_addAgent_5_w1 : Prop :=
  key_precedes grace.shared_todo_service.addAgent 5 "list Ordering"%string "Place Item"%string.

(* Key check 41: remove agent: List's Read List, the answer at place 4 among the answers (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6)); the calls after it: Actor Identity's Read Actor, Actor Identity's Read Actor, Permissions's Read, Permissions's Revoke, task Ordering's Read Order, Task's Read Task, Assignment's Active For, Assignment's Recall, list Ordering's Remove Item, list Ordering's Place Item. *)
Definition key_removeAgent_4 : Prop :=
  key_kept grace.shared_todo_service.removeAgent 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

(* Key check 41, call 1: task Ordering's Read Order takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_removeAgent_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.removeAgent 4 "task Ordering"%string "Read Order"%string.

(* Key check 41, call 2: list Ordering's Remove Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_removeAgent_4_w2 : Prop :=
  key_precedes grace.shared_todo_service.removeAgent 4 "list Ordering"%string "Remove Item"%string.

(* Key check 41, call 3: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_removeAgent_4_w3 : Prop :=
  key_precedes grace.shared_todo_service.removeAgent 4 "list Ordering"%string "Place Item"%string.

(* Key check 42: leave list: List's Read List, the answer at place 4 among the answers (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6)); the calls after it: Permissions's Permitted, Permissions's Read, Permissions's Revoke, task Ordering's Read Order, Task's Read Task, Assignment's Active For, Assignment's Recall, list Ordering's Remove Item. *)
Definition key_leaveList_4 : Prop :=
  key_kept grace.shared_todo_service.leaveList 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

(* Key check 42, call 1: task Ordering's Read Order takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_leaveList_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.leaveList 4 "task Ordering"%string "Read Order"%string.

(* Key check 42, call 2: list Ordering's Remove Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_leaveList_4_w2 : Prop :=
  key_precedes grace.shared_todo_service.leaveList 4 "list Ordering"%string "Remove Item"%string.

(* Not stated, each with why:
   make list: a call before the check is made only where an earlier answer says so, so the check has no one place among the answers
   cancel invitation: the check's refusal is a `no record carrying`
   read invitations: the call that takes the checked value takes it in a filter (Invitation's Read), and the key promise states the input of a call, not the field of a filter
   not printed (left to app.ts): invite; sign in with a provider; request sign up; accept and sign up; request reset; delete account; read my lists; issue agent key; App permission 10 (a deployment action); App permission 87 (a deployment action); App permission 89 (a deployment action). *)
