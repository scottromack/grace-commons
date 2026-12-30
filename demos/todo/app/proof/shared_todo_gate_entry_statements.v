(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_runner grace.shared_todo_service key_form gate_form gate_witness gate_entries_form entries_witness.
Import ListNotations. Open Scope string_scope.

(* rename list: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_renameList_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.renameListOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* rename list, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_renameList_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.renameListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_renameList_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.renameListOverEntries 1.

Definition gate_renameList_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.renameListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_renameList_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.renameListOverEntries 1.

Definition gate_renameList_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.renameListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* rename list, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_renameList_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.renameListOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_renameList_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.renameListOverEntries 2.

Definition gate_renameList_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.renameListOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_renameList_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.renameListOverEntries 2.

Definition gate_renameList_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.renameListOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_renameList_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.renameListOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* delete list: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_deleteList_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.deleteListOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* delete list, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_deleteList_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.deleteListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_deleteList_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.deleteListOverEntries 1.

Definition gate_deleteList_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.deleteListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_deleteList_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.deleteListOverEntries 1.

Definition gate_deleteList_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.deleteListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* delete list, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_deleteList_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.deleteListOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_deleteList_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.deleteListOverEntries 2.

Definition gate_deleteList_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.deleteListOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_deleteList_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.deleteListOverEntries 2.

Definition gate_deleteList_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.deleteListOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_deleteList_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.deleteListOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* add task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_addTask_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.addTaskOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* add task, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_addTask_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.addTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_addTask_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.addTaskOverEntries 1.

Definition gate_addTask_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.addTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_addTask_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.addTaskOverEntries 1.

Definition gate_addTask_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.addTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* add task, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_addTask_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.addTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_addTask_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.addTaskOverEntries 2.

Definition gate_addTask_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.addTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_addTask_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.addTaskOverEntries 2.

Definition gate_addTask_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.addTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_addTask_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.addTaskOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* edit task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_editTask_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.editTaskOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* edit task, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_editTask_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.editTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_editTask_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.editTaskOverEntries 1.

Definition gate_editTask_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.editTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_editTask_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.editTaskOverEntries 1.

Definition gate_editTask_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.editTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* edit task, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_editTask_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.editTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_editTask_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.editTaskOverEntries 2.

Definition gate_editTask_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.editTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_editTask_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.editTaskOverEntries 2.

Definition gate_editTask_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.editTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_editTask_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.editTaskOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* move task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_moveTask_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.moveTaskOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* move task, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_moveTask_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.moveTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_moveTask_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.moveTaskOverEntries 1.

Definition gate_moveTask_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.moveTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_moveTask_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.moveTaskOverEntries 1.

Definition gate_moveTask_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.moveTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* move task, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_moveTask_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.moveTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_moveTask_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.moveTaskOverEntries 2.

Definition gate_moveTask_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.moveTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_moveTask_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.moveTaskOverEntries 2.

Definition gate_moveTask_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.moveTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_moveTask_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.moveTaskOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* delete task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_deleteTask_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.deleteTaskOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* delete task, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_deleteTask_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.deleteTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_deleteTask_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.deleteTaskOverEntries 1.

Definition gate_deleteTask_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.deleteTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_deleteTask_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.deleteTaskOverEntries 1.

Definition gate_deleteTask_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.deleteTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* delete task, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_deleteTask_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.deleteTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_deleteTask_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.deleteTaskOverEntries 2.

Definition gate_deleteTask_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.deleteTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_deleteTask_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.deleteTaskOverEntries 2.

Definition gate_deleteTask_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.deleteTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_deleteTask_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.deleteTaskOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* restore task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_restoreTask_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.restoreTaskOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* restore task, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_restoreTask_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.restoreTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_restoreTask_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.restoreTaskOverEntries 1.

Definition gate_restoreTask_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.restoreTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_restoreTask_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.restoreTaskOverEntries 1.

Definition gate_restoreTask_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.restoreTaskOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* restore task, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_restoreTask_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.restoreTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_restoreTask_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.restoreTaskOverEntries 2.

Definition gate_restoreTask_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.restoreTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_restoreTask_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.restoreTaskOverEntries 2.

Definition gate_restoreTask_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.restoreTaskOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_restoreTask_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.restoreTaskOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* move to list: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_moveToList_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.moveToListOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* move to list, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_moveToList_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.moveToListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_moveToList_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.moveToListOverEntries 1.

Definition gate_moveToList_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.moveToListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_moveToList_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.moveToListOverEntries 1.

Definition gate_moveToList_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.moveToListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* move to list, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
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
  gate_asks_e grace.shared_todo_service.moveToListOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* move to list, permission check at place 3: Term need permission asks `<new list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_moveToList_3_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.moveToListOverEntries 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (3)%Z answers))))) <> "permitted"%string).

Definition gate_moveToList_3_first_e : Prop :=
  gate_first_e grace.shared_todo_service.moveToListOverEntries 3.

Definition gate_moveToList_3_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.moveToListOverEntries 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (3)%Z answers))))) <> "permitted"%string).

Definition gate_moveToList_3_made_e : Prop :=
  check_made_e grace.shared_todo_service.moveToListOverEntries 3.

Definition gate_moveToList_3_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.moveToListOverEntries 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (3)%Z answers))))) <> "permitted"%string).

Definition gate_moveToList_3_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.moveToListOverEntries 3 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "new list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* set due date: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_setDueDate_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.setDueDateOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* set due date, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_setDueDate_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.setDueDateOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_setDueDate_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.setDueDateOverEntries 1.

Definition gate_setDueDate_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.setDueDateOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_setDueDate_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.setDueDateOverEntries 1.

Definition gate_setDueDate_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.setDueDateOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* set due date, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_setDueDate_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.setDueDateOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_setDueDate_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.setDueDateOverEntries 2.

Definition gate_setDueDate_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.setDueDateOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_setDueDate_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.setDueDateOverEntries 2.

Definition gate_setDueDate_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.setDueDateOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_setDueDate_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.setDueDateOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* clear due date: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_clearDueDate_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.clearDueDateOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* clear due date, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_clearDueDate_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.clearDueDateOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_clearDueDate_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.clearDueDateOverEntries 1.

Definition gate_clearDueDate_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.clearDueDateOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_clearDueDate_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.clearDueDateOverEntries 1.

Definition gate_clearDueDate_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.clearDueDateOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* clear due date, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_clearDueDate_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.clearDueDateOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_clearDueDate_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.clearDueDateOverEntries 2.

Definition gate_clearDueDate_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.clearDueDateOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_clearDueDate_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.clearDueDateOverEntries 2.

Definition gate_clearDueDate_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.clearDueDateOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_clearDueDate_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.clearDueDateOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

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

(* reassign, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_reassign_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.reassignOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_reassign_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.reassignOverEntries 1.

Definition gate_reassign_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.reassignOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_reassign_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.reassignOverEntries 1.

Definition gate_reassign_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.reassignOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* reassign, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_reassign_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.reassignOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_reassign_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.reassignOverEntries 2.

Definition gate_reassign_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.reassignOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_reassign_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.reassignOverEntries 2.

Definition gate_reassign_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.reassignOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_reassign_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.reassignOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* reassign, permission check at place 7: App check 22 asks the permission check and refuses `denied` where it answers anything but permitted. *)
Definition gate_reassign_7_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.reassignOverEntries 7 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (7)%Z answers))))) <> "permitted"%string).

Definition gate_reassign_7_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.reassignOverEntries 7 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (7)%Z answers))))) <> "permitted"%string).

Definition gate_reassign_7_made_e : Prop :=
  check_made_e grace.shared_todo_service.reassignOverEntries 7.

Definition gate_reassign_7_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.reassignOverEntries 7 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (7)%Z answers))))) <> "permitted"%string).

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

(* invite, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_invite_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.inviteOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_invite_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.inviteOverEntries 1.

Definition gate_invite_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.inviteOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_invite_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.inviteOverEntries 1.

Definition gate_invite_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.inviteOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* invite, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_invite_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.inviteOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_invite_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.inviteOverEntries 2.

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

(* cancel invitation, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_cancelInvitation_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.cancelInvitationOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_cancelInvitation_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.cancelInvitationOverEntries 1.

Definition gate_cancelInvitation_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.cancelInvitationOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_cancelInvitation_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.cancelInvitationOverEntries 1.

Definition gate_cancelInvitation_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.cancelInvitationOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* cancel invitation, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_cancelInvitation_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.cancelInvitationOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_cancelInvitation_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.cancelInvitationOverEntries 2.

Definition gate_cancelInvitation_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.cancelInvitationOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_cancelInvitation_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.cancelInvitationOverEntries 2.

Definition gate_cancelInvitation_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.cancelInvitationOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_cancelInvitation_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.cancelInvitationOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* accept: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_accept_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.acceptOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* accept, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_accept_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.acceptOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_accept_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.acceptOverEntries 1.

Definition gate_accept_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.acceptOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_accept_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.acceptOverEntries 1.

Definition gate_accept_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.acceptOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* decline: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_decline_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.declineOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* decline, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_decline_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.declineOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_decline_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.declineOverEntries 1.

Definition gate_decline_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.declineOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_decline_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.declineOverEntries 1.

Definition gate_decline_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.declineOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* sign out: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_signOut_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.signOutOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* sign out, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_signOut_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.signOutOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_signOut_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.signOutOverEntries 1.

Definition gate_signOut_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.signOutOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_signOut_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.signOutOverEntries 1.

Definition gate_signOut_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.signOutOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* set user name: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_setUserName_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.setUserNameOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* set user name, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_setUserName_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.setUserNameOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_setUserName_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.setUserNameOverEntries 1.

Definition gate_setUserName_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.setUserNameOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_setUserName_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.setUserNameOverEntries 1.

Definition gate_setUserName_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.setUserNameOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* set my place: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_setMyPlace_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.setMyPlaceOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* set my place, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_setMyPlace_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.setMyPlaceOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_setMyPlace_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.setMyPlaceOverEntries 1.

Definition gate_setMyPlace_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.setMyPlaceOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_setMyPlace_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.setMyPlaceOverEntries 1.

Definition gate_setMyPlace_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.setMyPlaceOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* change password: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_changePassword_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.changePasswordOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* change password, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_changePassword_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.changePasswordOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_changePassword_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.changePasswordOverEntries 1.

Definition gate_changePassword_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.changePasswordOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_changePassword_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.changePasswordOverEntries 1.

Definition gate_changePassword_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.changePasswordOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* read my email: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_readMyEmail_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.readMyEmailOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* read my email, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_readMyEmail_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.readMyEmailOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_readMyEmail_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.readMyEmailOverEntries 1.

Definition gate_readMyEmail_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.readMyEmailOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_readMyEmail_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.readMyEmailOverEntries 1.

Definition gate_readMyEmail_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.readMyEmailOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* who am I: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_whoAmI_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.whoAmIOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* who am I, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_whoAmI_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.whoAmIOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_whoAmI_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.whoAmIOverEntries 1.

Definition gate_whoAmI_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.whoAmIOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_whoAmI_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.whoAmIOverEntries 1.

Definition gate_whoAmI_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.whoAmIOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* who I act for: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_whoIActFor_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.whoIActForOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* who I act for, permission check at place 1: Term need permission asks `<caller>:is-agent` of the known caller (Bonds permission 2, 3). *)
Definition gate_whoIActFor_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.whoIActForOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_whoIActFor_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.whoIActForOverEntries 1.

Definition gate_whoIActFor_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.whoIActForOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_whoIActFor_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.whoIActForOverEntries 1.

Definition gate_whoIActFor_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.whoIActForOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) <> "permitted"%string).

Definition gate_whoIActFor_1_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.whoIActForOverEntries 1 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [caller_of_e rt answers; grace.shared_todo_seam.runtime_text rt ":is-agent"%string]).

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

(* read invitations, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_readInvitations_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.readInvitationsOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_readInvitations_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.readInvitationsOverEntries 1.

Definition gate_readInvitations_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.readInvitationsOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_readInvitations_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.readInvitationsOverEntries 1.

Definition gate_readInvitations_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.readInvitationsOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* read invitations, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_readInvitations_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.readInvitationsOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_readInvitations_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.readInvitationsOverEntries 2.

Definition gate_readInvitations_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.readInvitationsOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_readInvitations_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.readInvitationsOverEntries 2.

Definition gate_readInvitations_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.readInvitationsOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_readInvitations_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.readInvitationsOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* make agent: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_makeAgent_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.makeAgentOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* make agent, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_makeAgent_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.makeAgentOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_makeAgent_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.makeAgentOverEntries 1.

Definition gate_makeAgent_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.makeAgentOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_makeAgent_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.makeAgentOverEntries 1.

Definition gate_makeAgent_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.makeAgentOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* revoke agent key: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_revokeAgentKey_known_e : Prop :=
  gate_ends_e grace.shared_todo_service.revokeAgentKeyOverEntries 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (0)%Z answers))))) <> "valid"%string).

(* revoke agent key, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_revokeAgentKey_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.revokeAgentKeyOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_revokeAgentKey_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.revokeAgentKeyOverEntries 1.

Definition gate_revokeAgentKey_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.revokeAgentKeyOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_revokeAgentKey_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.revokeAgentKeyOverEntries 1.

Definition gate_revokeAgentKey_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.revokeAgentKeyOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* revoke agent key, permission check at place 2: Term need permission asks `<agent>:keeper` of the known caller (Bonds permission 2, 3). *)
Definition gate_revokeAgentKey_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.revokeAgentKeyOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_revokeAgentKey_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.revokeAgentKeyOverEntries 2.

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

(* add agent, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_addAgent_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.addAgentOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_addAgent_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.addAgentOverEntries 1.

Definition gate_addAgent_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.addAgentOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_addAgent_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.addAgentOverEntries 1.

Definition gate_addAgent_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.addAgentOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* add agent, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_addAgent_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.addAgentOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_addAgent_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.addAgentOverEntries 2.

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

Definition gate_addAgent_3_first_e : Prop :=
  gate_first_e grace.shared_todo_service.addAgentOverEntries 3.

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

(* remove agent, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_removeAgent_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.removeAgentOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_removeAgent_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.removeAgentOverEntries 1.

Definition gate_removeAgent_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.removeAgentOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_removeAgent_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.removeAgentOverEntries 1.

Definition gate_removeAgent_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.removeAgentOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* remove agent, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_removeAgent_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.removeAgentOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_removeAgent_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.removeAgentOverEntries 2.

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

Definition gate_removeAgent_3_first_e : Prop :=
  gate_first_e grace.shared_todo_service.removeAgentOverEntries 3.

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

(* leave list, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_leaveList_1_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.leaveListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_leaveList_1_first_e : Prop :=
  gate_first_e grace.shared_todo_service.leaveListOverEntries 1.

Definition gate_leaveList_1_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.leaveListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

Definition gate_leaveList_1_made_e : Prop :=
  check_made_e grace.shared_todo_service.leaveListOverEntries 1.

Definition gate_leaveList_1_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.leaveListOverEntries 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (1)%Z answers))))) = "permitted"%string).

(* leave list, permission check at place 2: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_leaveList_2_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.leaveListOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_leaveList_2_first_e : Prop :=
  gate_first_e grace.shared_todo_service.leaveListOverEntries 2.

Definition gate_leaveList_2_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.leaveListOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_leaveList_2_made_e : Prop :=
  check_made_e grace.shared_todo_service.leaveListOverEntries 2.

Definition gate_leaveList_2_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.leaveListOverEntries 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (2)%Z answers))))) <> "permitted"%string).

Definition gate_leaveList_2_asks_e : Prop :=
  gate_asks_e grace.shared_todo_service.leaveListOverEntries 2 (fun rt input answers => caller_of_e rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* leave list, permission check at place 5: App check 81 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_leaveList_5_ends_e : Prop :=
  gate_ends_e grace.shared_todo_service.leaveListOverEntries 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (5)%Z answers))))) = "permitted"%string).

Definition gate_leaveList_5_denies_e : Prop :=
  gate_denies_e grace.shared_todo_service.leaveListOverEntries 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (5)%Z answers))))) = "permitted"%string).

Definition gate_leaveList_5_made_e : Prop :=
  check_made_e grace.shared_todo_service.leaveListOverEntries 5.

Definition gate_leaveList_5_goes_e : Prop :=
  goes_on_e grace.shared_todo_service.leaveListOverEntries 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z (grace.shared_todo_runner.entry_own (hydra.core.lib.optionals.withDefault (grace.shared_todo_runner.Build_Entry [] []) (hydra.core.lib.lists.at_ (5)%Z answers))))) = "permitted"%string).

(* count: 61 checks in 38 steps = 61 over entries + 0 over the flat step alone + 0 named. *)
