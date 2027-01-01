(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_runner grace.shared_todo_service key_form gate_form gate_witness gate_entries_form entries_witness.
Import ListNotations. Open Scope string_scope.

(* rename list: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_renameList_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.renameListOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* rename list, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_renameList_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.renameListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_renameList_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.renameListOverEntries 1.

Definition gate_renameList_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.renameListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_renameList_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.renameListOverEntries 1.

Definition gate_renameList_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.renameListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_renameList_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.renameListOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* delete list: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_deleteList_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.deleteListOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* delete list, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_deleteList_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.deleteListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_deleteList_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.deleteListOverEntries 1.

Definition gate_deleteList_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.deleteListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_deleteList_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.deleteListOverEntries 1.

Definition gate_deleteList_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.deleteListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_deleteList_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.deleteListOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* add task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_addTask_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.addTaskOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* add task, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_addTask_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.addTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_addTask_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.addTaskOverEntries 1.

Definition gate_addTask_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.addTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_addTask_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.addTaskOverEntries 1.

Definition gate_addTask_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.addTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_addTask_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.addTaskOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* edit task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_editTask_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.editTaskOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* edit task, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_editTask_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.editTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_editTask_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.editTaskOverEntries 1.

Definition gate_editTask_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.editTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_editTask_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.editTaskOverEntries 1.

Definition gate_editTask_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.editTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_editTask_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.editTaskOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* move task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_moveTask_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.moveTaskOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* move task, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_moveTask_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.moveTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_moveTask_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.moveTaskOverEntries 1.

Definition gate_moveTask_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.moveTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_moveTask_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.moveTaskOverEntries 1.

Definition gate_moveTask_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.moveTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_moveTask_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.moveTaskOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* delete task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_deleteTask_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.deleteTaskOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* delete task, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_deleteTask_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.deleteTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_deleteTask_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.deleteTaskOverEntries 1.

Definition gate_deleteTask_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.deleteTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_deleteTask_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.deleteTaskOverEntries 1.

Definition gate_deleteTask_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.deleteTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_deleteTask_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.deleteTaskOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* restore task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_restoreTask_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.restoreTaskOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* restore task, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_restoreTask_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.restoreTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_restoreTask_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.restoreTaskOverEntries 1.

Definition gate_restoreTask_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.restoreTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_restoreTask_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.restoreTaskOverEntries 1.

Definition gate_restoreTask_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.restoreTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_restoreTask_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.restoreTaskOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* move to list: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_moveToList_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.moveToListOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* move to list, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_moveToList_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.moveToListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_moveToList_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.moveToListOverEntries 1.

Definition gate_moveToList_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.moveToListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_moveToList_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.moveToListOverEntries 1.

Definition gate_moveToList_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.moveToListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_moveToList_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.moveToListOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* move to list, permission check at place 2: Term need permission asks `<new list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_moveToList_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.moveToListOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_moveToList_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.moveToListOverEntries 2.

Definition gate_moveToList_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.moveToListOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_moveToList_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.moveToListOverEntries 2.

Definition gate_moveToList_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.moveToListOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_moveToList_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.moveToListOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "new list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* set due date: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_setDueDate_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.setDueDateOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* set due date, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_setDueDate_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.setDueDateOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_setDueDate_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.setDueDateOverEntries 1.

Definition gate_setDueDate_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.setDueDateOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_setDueDate_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.setDueDateOverEntries 1.

Definition gate_setDueDate_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.setDueDateOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_setDueDate_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.setDueDateOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* clear due date: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_clearDueDate_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.clearDueDateOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* clear due date, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_clearDueDate_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.clearDueDateOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_clearDueDate_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.clearDueDateOverEntries 1.

Definition gate_clearDueDate_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.clearDueDateOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_clearDueDate_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.clearDueDateOverEntries 1.

Definition gate_clearDueDate_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.clearDueDateOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_clearDueDate_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.clearDueDateOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* set reaction: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_setReaction_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.setReactionOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* set reaction, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_setReaction_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.setReactionOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_setReaction_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.setReactionOverEntries 1.

Definition gate_setReaction_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.setReactionOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_setReaction_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.setReactionOverEntries 1.

Definition gate_setReaction_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.setReactionOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_setReaction_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.setReactionOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* replace reaction: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_replaceReaction_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.replaceReactionOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* replace reaction, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_replaceReaction_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.replaceReactionOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_replaceReaction_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.replaceReactionOverEntries 1.

Definition gate_replaceReaction_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.replaceReactionOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_replaceReaction_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.replaceReactionOverEntries 1.

Definition gate_replaceReaction_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.replaceReactionOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_replaceReaction_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.replaceReactionOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* clear reaction: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_clearReaction_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.clearReactionOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* clear reaction, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_clearReaction_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.clearReactionOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_clearReaction_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.clearReactionOverEntries 1.

Definition gate_clearReaction_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.clearReactionOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_clearReaction_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.clearReactionOverEntries 1.

Definition gate_clearReaction_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.clearReactionOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_clearReaction_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.clearReactionOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* clear any reaction: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_clearAnyReaction_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.clearAnyReactionOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* clear any reaction, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_clearAnyReaction_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.clearAnyReactionOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_clearAnyReaction_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.clearAnyReactionOverEntries 1.

Definition gate_clearAnyReaction_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.clearAnyReactionOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_clearAnyReaction_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.clearAnyReactionOverEntries 1.

Definition gate_clearAnyReaction_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.clearAnyReactionOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_clearAnyReaction_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.clearAnyReactionOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* take: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_take_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.takeOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* take, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_take_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.takeOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_take_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.takeOverEntries 1.

Definition gate_take_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.takeOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_take_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.takeOverEntries 1.

Definition gate_take_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.takeOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_take_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.takeOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* drop: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_drop_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.dropOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* drop, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_drop_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.dropOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_drop_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.dropOverEntries 1.

Definition gate_drop_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.dropOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_drop_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.dropOverEntries 1.

Definition gate_drop_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.dropOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_drop_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.dropOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* unassign: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_unassign_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.unassignOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* unassign, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_unassign_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.unassignOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_unassign_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.unassignOverEntries 1.

Definition gate_unassign_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.unassignOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_unassign_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.unassignOverEntries 1.

Definition gate_unassign_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.unassignOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_unassign_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.unassignOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* reassign: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_reassign_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.reassignOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* reassign, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_reassign_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.reassignOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_reassign_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.reassignOverEntries 1.

Definition gate_reassign_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.reassignOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_reassign_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.reassignOverEntries 1.

Definition gate_reassign_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.reassignOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_reassign_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.reassignOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* reassign, permission check at place 6: App check 22 asks the permission check and refuses `denied` where it answers anything but permitted. *)
Definition gate_reassign_6_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.reassignOverEntries 6 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (6)%Z answers))))) <> "permitted"%string).

Definition gate_reassign_6_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.reassignOverEntries 6 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (6)%Z answers))))) <> "permitted"%string).

Definition gate_reassign_6_made_e : Prop :=
  check_made_e grace.shared_todo_service.reassignOverEntries 6.

Definition gate_reassign_6_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.reassignOverEntries 6 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (6)%Z answers))))) <> "permitted"%string).

(* complete: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_complete_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.completeOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* complete, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_complete_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.completeOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_complete_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.completeOverEntries 1.

Definition gate_complete_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.completeOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_complete_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.completeOverEntries 1.

Definition gate_complete_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.completeOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_complete_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.completeOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* reopen task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_reopenTask_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.reopenTaskOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* reopen task, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_reopenTask_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.reopenTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_reopenTask_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.reopenTaskOverEntries 1.

Definition gate_reopenTask_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.reopenTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_reopenTask_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.reopenTaskOverEntries 1.

Definition gate_reopenTask_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.reopenTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_reopenTask_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.reopenTaskOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* invite: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_invite_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.inviteOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* invite, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_invite_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.inviteOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_invite_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.inviteOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_invite_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.inviteOverEntries 2.

Definition gate_invite_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.inviteOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_invite_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.inviteOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* cancel invitation: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_cancelInvitation_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.cancelInvitationOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* cancel invitation, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_cancelInvitation_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.cancelInvitationOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_cancelInvitation_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.cancelInvitationOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_cancelInvitation_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.cancelInvitationOverEntries 2.

Definition gate_cancelInvitation_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.cancelInvitationOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_cancelInvitation_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.cancelInvitationOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* read list: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_readList_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.readListOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* read list, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_readList_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.readListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_readList_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.readListOverEntries 1.

Definition gate_readList_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.readListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_readList_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.readListOverEntries 1.

Definition gate_readList_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.readListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_readList_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.readListOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* read invitations: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_readInvitations_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.readInvitationsOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* read invitations, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_readInvitations_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.readInvitationsOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_readInvitations_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.readInvitationsOverEntries 1.

Definition gate_readInvitations_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.readInvitationsOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_readInvitations_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.readInvitationsOverEntries 1.

Definition gate_readInvitations_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.readInvitationsOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_readInvitations_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.readInvitationsOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* revoke agent key: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_revokeAgentKey_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.revokeAgentKeyOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* revoke agent key, permission check at place 2: Term need permission asks `<agent>:keeper` of the known caller (Bonds permission 2, 3). *)
Definition gate_revokeAgentKey_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.revokeAgentKeyOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_revokeAgentKey_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.revokeAgentKeyOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_revokeAgentKey_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.revokeAgentKeyOverEntries 2.

Definition gate_revokeAgentKey_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.revokeAgentKeyOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_revokeAgentKey_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.revokeAgentKeyOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

(* add agent: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_addAgent_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.addAgentOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* add agent, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_addAgent_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.addAgentOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_addAgent_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.addAgentOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_addAgent_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.addAgentOverEntries 2.

Definition gate_addAgent_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.addAgentOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_addAgent_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.addAgentOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* add agent, permission check at place 3: Term need permission asks `<agent>:keeper` of the known caller (Bonds permission 2, 3). *)
Definition gate_addAgent_3_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.addAgentOverEntries 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (3)%Z answers))))) <> "permitted"%string).

Definition gate_addAgent_3_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.addAgentOverEntries 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (3)%Z answers))))) <> "permitted"%string).

Definition gate_addAgent_3_made_e : Prop :=
  check_made_e grace.shared_todo_service.addAgentOverEntries 3.

Definition gate_addAgent_3_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.addAgentOverEntries 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (3)%Z answers))))) <> "permitted"%string).

Definition gate_addAgent_3_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.addAgentOverEntries 3 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

(* remove agent: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_removeAgent_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.removeAgentOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* remove agent, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_removeAgent_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.removeAgentOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_removeAgent_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.removeAgentOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_removeAgent_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.removeAgentOverEntries 2.

Definition gate_removeAgent_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.removeAgentOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_removeAgent_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.removeAgentOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* remove agent, permission check at place 3: Term need permission asks `<agent>:keeper` of the known caller (Bonds permission 2, 3). *)
Definition gate_removeAgent_3_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.removeAgentOverEntries 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (3)%Z answers))))) <> "permitted"%string).

Definition gate_removeAgent_3_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.removeAgentOverEntries 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (3)%Z answers))))) <> "permitted"%string).

Definition gate_removeAgent_3_made_e : Prop :=
  check_made_e grace.shared_todo_service.removeAgentOverEntries 3.

Definition gate_removeAgent_3_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.removeAgentOverEntries 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (3)%Z answers))))) <> "permitted"%string).

Definition gate_removeAgent_3_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.removeAgentOverEntries 3 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

(* leave list: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_leaveList_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.leaveListOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* leave list, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_leaveList_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.leaveListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_leaveList_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.leaveListOverEntries 1.

Definition gate_leaveList_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.leaveListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_leaveList_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.leaveListOverEntries 1.

Definition gate_leaveList_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.leaveListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_leaveList_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.leaveListOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* leave list, permission check at place 4: App check 81 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_leaveList_4_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.leaveListOverEntries 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (4)%Z answers))))) = "permitted"%string).

Definition gate_leaveList_4_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.leaveListOverEntries 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (4)%Z answers))))) = "permitted"%string).

Definition gate_leaveList_4_made_e : Prop :=
  check_made_e grace.shared_todo_service.leaveListOverEntries 4.

Definition gate_leaveList_4_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.leaveListOverEntries 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (4)%Z answers))))) = "permitted"%string).

(* remove person: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_removePerson_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.removePersonOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* remove person, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_removePerson_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.removePersonOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_removePerson_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.removePersonOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_removePerson_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.removePersonOverEntries 2.

Definition gate_removePerson_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.removePersonOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_removePerson_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.removePersonOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* remove person, permission check at place 6: App check 84 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_removePerson_6_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.removePersonOverEntries 6 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (6)%Z answers))))) = "permitted"%string).

Definition gate_removePerson_6_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.removePersonOverEntries 6 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (6)%Z answers))))) = "permitted"%string).

Definition gate_removePerson_6_made_e : Prop :=
  check_made_e grace.shared_todo_service.removePersonOverEntries 6.

Definition gate_removePerson_6_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.removePersonOverEntries 6 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (6)%Z answers))))) = "permitted"%string).

(* count: 35 checks in 29 steps = 35 over entries + 0 over the flat step alone + 0 named. *)
