(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form gate_form gate_witness.
Import ListNotations. Open Scope string_scope.

(* rename list: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_renameList_known : Prop :=
  gate_ends grace.shared_todo_service.renameList 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* rename list, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_renameList_1_ends : Prop :=
  gate_ends grace.shared_todo_service.renameList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_renameList_1_first : Prop :=
  gate_first grace.shared_todo_service.renameList 1.

Definition gate_renameList_1_denies : Prop :=
  gate_denies grace.shared_todo_service.renameList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_renameList_1_made : Prop :=
  check_made grace.shared_todo_service.renameList 1.

Definition gate_renameList_1_goes : Prop :=
  goes_on grace.shared_todo_service.renameList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* rename list, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_renameList_2_ends : Prop :=
  gate_ends grace.shared_todo_service.renameList 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_renameList_2_first : Prop :=
  gate_first grace.shared_todo_service.renameList 2.

Definition gate_renameList_2_denies : Prop :=
  gate_denies grace.shared_todo_service.renameList 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_renameList_2_made : Prop :=
  check_made grace.shared_todo_service.renameList 2.

Definition gate_renameList_2_goes : Prop :=
  goes_on grace.shared_todo_service.renameList 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_renameList_2_asks : Prop :=
  gate_asks grace.shared_todo_service.renameList 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* delete list: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_deleteList_known : Prop :=
  gate_ends grace.shared_todo_service.deleteList 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* delete list, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_deleteList_1_ends : Prop :=
  gate_ends grace.shared_todo_service.deleteList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_deleteList_1_first : Prop :=
  gate_first grace.shared_todo_service.deleteList 1.

Definition gate_deleteList_1_denies : Prop :=
  gate_denies grace.shared_todo_service.deleteList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_deleteList_1_made : Prop :=
  check_made grace.shared_todo_service.deleteList 1.

Definition gate_deleteList_1_goes : Prop :=
  goes_on grace.shared_todo_service.deleteList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* delete list, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_deleteList_2_ends : Prop :=
  gate_ends grace.shared_todo_service.deleteList 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_deleteList_2_first : Prop :=
  gate_first grace.shared_todo_service.deleteList 2.

Definition gate_deleteList_2_denies : Prop :=
  gate_denies grace.shared_todo_service.deleteList 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_deleteList_2_made : Prop :=
  check_made grace.shared_todo_service.deleteList 2.

Definition gate_deleteList_2_goes : Prop :=
  goes_on grace.shared_todo_service.deleteList 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_deleteList_2_asks : Prop :=
  gate_asks grace.shared_todo_service.deleteList 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* add task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_addTask_known : Prop :=
  gate_ends grace.shared_todo_service.addTask 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* add task, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_addTask_1_ends : Prop :=
  gate_ends grace.shared_todo_service.addTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_addTask_1_first : Prop :=
  gate_first grace.shared_todo_service.addTask 1.

Definition gate_addTask_1_denies : Prop :=
  gate_denies grace.shared_todo_service.addTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_addTask_1_made : Prop :=
  check_made grace.shared_todo_service.addTask 1.

Definition gate_addTask_1_goes : Prop :=
  goes_on grace.shared_todo_service.addTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* add task, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_addTask_2_ends : Prop :=
  gate_ends grace.shared_todo_service.addTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_addTask_2_first : Prop :=
  gate_first grace.shared_todo_service.addTask 2.

Definition gate_addTask_2_denies : Prop :=
  gate_denies grace.shared_todo_service.addTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_addTask_2_made : Prop :=
  check_made grace.shared_todo_service.addTask 2.

Definition gate_addTask_2_goes : Prop :=
  goes_on grace.shared_todo_service.addTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_addTask_2_asks : Prop :=
  gate_asks grace.shared_todo_service.addTask 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* edit task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_editTask_known : Prop :=
  gate_ends grace.shared_todo_service.editTask 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* edit task, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_editTask_1_ends : Prop :=
  gate_ends grace.shared_todo_service.editTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_editTask_1_first : Prop :=
  gate_first grace.shared_todo_service.editTask 1.

Definition gate_editTask_1_denies : Prop :=
  gate_denies grace.shared_todo_service.editTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_editTask_1_made : Prop :=
  check_made grace.shared_todo_service.editTask 1.

Definition gate_editTask_1_goes : Prop :=
  goes_on grace.shared_todo_service.editTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* edit task, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_editTask_2_ends : Prop :=
  gate_ends grace.shared_todo_service.editTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_editTask_2_first : Prop :=
  gate_first grace.shared_todo_service.editTask 2.

Definition gate_editTask_2_denies : Prop :=
  gate_denies grace.shared_todo_service.editTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_editTask_2_made : Prop :=
  check_made grace.shared_todo_service.editTask 2.

Definition gate_editTask_2_goes : Prop :=
  goes_on grace.shared_todo_service.editTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_editTask_2_asks : Prop :=
  gate_asks grace.shared_todo_service.editTask 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* move task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_moveTask_known : Prop :=
  gate_ends grace.shared_todo_service.moveTask 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* move task, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_moveTask_1_ends : Prop :=
  gate_ends grace.shared_todo_service.moveTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_moveTask_1_first : Prop :=
  gate_first grace.shared_todo_service.moveTask 1.

Definition gate_moveTask_1_denies : Prop :=
  gate_denies grace.shared_todo_service.moveTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_moveTask_1_made : Prop :=
  check_made grace.shared_todo_service.moveTask 1.

Definition gate_moveTask_1_goes : Prop :=
  goes_on grace.shared_todo_service.moveTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* move task, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_moveTask_2_ends : Prop :=
  gate_ends grace.shared_todo_service.moveTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_moveTask_2_first : Prop :=
  gate_first grace.shared_todo_service.moveTask 2.

Definition gate_moveTask_2_denies : Prop :=
  gate_denies grace.shared_todo_service.moveTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_moveTask_2_made : Prop :=
  check_made grace.shared_todo_service.moveTask 2.

Definition gate_moveTask_2_goes : Prop :=
  goes_on grace.shared_todo_service.moveTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_moveTask_2_asks : Prop :=
  gate_asks grace.shared_todo_service.moveTask 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* delete task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_deleteTask_known : Prop :=
  gate_ends grace.shared_todo_service.deleteTask 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* delete task, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_deleteTask_1_ends : Prop :=
  gate_ends grace.shared_todo_service.deleteTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_deleteTask_1_first : Prop :=
  gate_first grace.shared_todo_service.deleteTask 1.

Definition gate_deleteTask_1_denies : Prop :=
  gate_denies grace.shared_todo_service.deleteTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_deleteTask_1_made : Prop :=
  check_made grace.shared_todo_service.deleteTask 1.

Definition gate_deleteTask_1_goes : Prop :=
  goes_on grace.shared_todo_service.deleteTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* delete task, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_deleteTask_2_ends : Prop :=
  gate_ends grace.shared_todo_service.deleteTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_deleteTask_2_first : Prop :=
  gate_first grace.shared_todo_service.deleteTask 2.

Definition gate_deleteTask_2_denies : Prop :=
  gate_denies grace.shared_todo_service.deleteTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_deleteTask_2_made : Prop :=
  check_made grace.shared_todo_service.deleteTask 2.

Definition gate_deleteTask_2_goes : Prop :=
  goes_on grace.shared_todo_service.deleteTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_deleteTask_2_asks : Prop :=
  gate_asks grace.shared_todo_service.deleteTask 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* restore task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_restoreTask_known : Prop :=
  gate_ends grace.shared_todo_service.restoreTask 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* restore task, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_restoreTask_1_ends : Prop :=
  gate_ends grace.shared_todo_service.restoreTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_restoreTask_1_first : Prop :=
  gate_first grace.shared_todo_service.restoreTask 1.

Definition gate_restoreTask_1_denies : Prop :=
  gate_denies grace.shared_todo_service.restoreTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_restoreTask_1_made : Prop :=
  check_made grace.shared_todo_service.restoreTask 1.

Definition gate_restoreTask_1_goes : Prop :=
  goes_on grace.shared_todo_service.restoreTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* restore task, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_restoreTask_2_ends : Prop :=
  gate_ends grace.shared_todo_service.restoreTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_restoreTask_2_first : Prop :=
  gate_first grace.shared_todo_service.restoreTask 2.

Definition gate_restoreTask_2_denies : Prop :=
  gate_denies grace.shared_todo_service.restoreTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_restoreTask_2_made : Prop :=
  check_made grace.shared_todo_service.restoreTask 2.

Definition gate_restoreTask_2_goes : Prop :=
  goes_on grace.shared_todo_service.restoreTask 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_restoreTask_2_asks : Prop :=
  gate_asks grace.shared_todo_service.restoreTask 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* move to list: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_moveToList_known : Prop :=
  gate_ends grace.shared_todo_service.moveToList 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* move to list, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_moveToList_1_ends : Prop :=
  gate_ends grace.shared_todo_service.moveToList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_moveToList_1_first : Prop :=
  gate_first grace.shared_todo_service.moveToList 1.

Definition gate_moveToList_1_denies : Prop :=
  gate_denies grace.shared_todo_service.moveToList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_moveToList_1_made : Prop :=
  check_made grace.shared_todo_service.moveToList 1.

Definition gate_moveToList_1_goes : Prop :=
  goes_on grace.shared_todo_service.moveToList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* move to list, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_moveToList_2_ends : Prop :=
  gate_ends grace.shared_todo_service.moveToList 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_moveToList_2_first : Prop :=
  gate_first grace.shared_todo_service.moveToList 2.

Definition gate_moveToList_2_denies : Prop :=
  gate_denies grace.shared_todo_service.moveToList 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_moveToList_2_made : Prop :=
  check_made grace.shared_todo_service.moveToList 2.

Definition gate_moveToList_2_goes : Prop :=
  goes_on grace.shared_todo_service.moveToList 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_moveToList_2_asks : Prop :=
  gate_asks grace.shared_todo_service.moveToList 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* move to list, permission check at place 3: Term need permission asks `<new list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_moveToList_3_ends : Prop :=
  gate_ends grace.shared_todo_service.moveToList 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) <> "permitted"%string).

Definition gate_moveToList_3_first : Prop :=
  gate_first grace.shared_todo_service.moveToList 3.

Definition gate_moveToList_3_denies : Prop :=
  gate_denies grace.shared_todo_service.moveToList 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) <> "permitted"%string).

Definition gate_moveToList_3_made : Prop :=
  check_made grace.shared_todo_service.moveToList 3.

Definition gate_moveToList_3_goes : Prop :=
  goes_on grace.shared_todo_service.moveToList 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) <> "permitted"%string).

Definition gate_moveToList_3_asks : Prop :=
  gate_asks grace.shared_todo_service.moveToList 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "new list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* set due date: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_setDueDate_known : Prop :=
  gate_ends grace.shared_todo_service.setDueDate 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* set due date, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_setDueDate_1_ends : Prop :=
  gate_ends grace.shared_todo_service.setDueDate 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_setDueDate_1_first : Prop :=
  gate_first grace.shared_todo_service.setDueDate 1.

Definition gate_setDueDate_1_denies : Prop :=
  gate_denies grace.shared_todo_service.setDueDate 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_setDueDate_1_made : Prop :=
  check_made grace.shared_todo_service.setDueDate 1.

Definition gate_setDueDate_1_goes : Prop :=
  goes_on grace.shared_todo_service.setDueDate 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* set due date, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_setDueDate_2_ends : Prop :=
  gate_ends grace.shared_todo_service.setDueDate 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_setDueDate_2_first : Prop :=
  gate_first grace.shared_todo_service.setDueDate 2.

Definition gate_setDueDate_2_denies : Prop :=
  gate_denies grace.shared_todo_service.setDueDate 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_setDueDate_2_made : Prop :=
  check_made grace.shared_todo_service.setDueDate 2.

Definition gate_setDueDate_2_goes : Prop :=
  goes_on grace.shared_todo_service.setDueDate 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_setDueDate_2_asks : Prop :=
  gate_asks grace.shared_todo_service.setDueDate 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* clear due date: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_clearDueDate_known : Prop :=
  gate_ends grace.shared_todo_service.clearDueDate 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* clear due date, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_clearDueDate_1_ends : Prop :=
  gate_ends grace.shared_todo_service.clearDueDate 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_clearDueDate_1_first : Prop :=
  gate_first grace.shared_todo_service.clearDueDate 1.

Definition gate_clearDueDate_1_denies : Prop :=
  gate_denies grace.shared_todo_service.clearDueDate 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_clearDueDate_1_made : Prop :=
  check_made grace.shared_todo_service.clearDueDate 1.

Definition gate_clearDueDate_1_goes : Prop :=
  goes_on grace.shared_todo_service.clearDueDate 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* clear due date, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_clearDueDate_2_ends : Prop :=
  gate_ends grace.shared_todo_service.clearDueDate 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_clearDueDate_2_first : Prop :=
  gate_first grace.shared_todo_service.clearDueDate 2.

Definition gate_clearDueDate_2_denies : Prop :=
  gate_denies grace.shared_todo_service.clearDueDate 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_clearDueDate_2_made : Prop :=
  check_made grace.shared_todo_service.clearDueDate 2.

Definition gate_clearDueDate_2_goes : Prop :=
  goes_on grace.shared_todo_service.clearDueDate 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_clearDueDate_2_asks : Prop :=
  gate_asks grace.shared_todo_service.clearDueDate 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* set reaction: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_setReaction_known : Prop :=
  gate_ends grace.shared_todo_service.setReaction 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* set reaction, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_setReaction_1_ends : Prop :=
  gate_ends grace.shared_todo_service.setReaction 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_setReaction_1_first : Prop :=
  gate_first grace.shared_todo_service.setReaction 1.

Definition gate_setReaction_1_denies : Prop :=
  gate_denies grace.shared_todo_service.setReaction 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_setReaction_1_made : Prop :=
  check_made grace.shared_todo_service.setReaction 1.

Definition gate_setReaction_1_goes : Prop :=
  goes_on grace.shared_todo_service.setReaction 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_setReaction_1_asks : Prop :=
  gate_asks grace.shared_todo_service.setReaction 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* replace reaction: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_replaceReaction_known : Prop :=
  gate_ends grace.shared_todo_service.replaceReaction 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* replace reaction, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_replaceReaction_1_ends : Prop :=
  gate_ends grace.shared_todo_service.replaceReaction 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_replaceReaction_1_first : Prop :=
  gate_first grace.shared_todo_service.replaceReaction 1.

Definition gate_replaceReaction_1_denies : Prop :=
  gate_denies grace.shared_todo_service.replaceReaction 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_replaceReaction_1_made : Prop :=
  check_made grace.shared_todo_service.replaceReaction 1.

Definition gate_replaceReaction_1_goes : Prop :=
  goes_on grace.shared_todo_service.replaceReaction 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_replaceReaction_1_asks : Prop :=
  gate_asks grace.shared_todo_service.replaceReaction 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* clear reaction: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_clearReaction_known : Prop :=
  gate_ends grace.shared_todo_service.clearReaction 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* clear reaction, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_clearReaction_1_ends : Prop :=
  gate_ends grace.shared_todo_service.clearReaction 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_clearReaction_1_first : Prop :=
  gate_first grace.shared_todo_service.clearReaction 1.

Definition gate_clearReaction_1_denies : Prop :=
  gate_denies grace.shared_todo_service.clearReaction 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_clearReaction_1_made : Prop :=
  check_made grace.shared_todo_service.clearReaction 1.

Definition gate_clearReaction_1_goes : Prop :=
  goes_on grace.shared_todo_service.clearReaction 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_clearReaction_1_asks : Prop :=
  gate_asks grace.shared_todo_service.clearReaction 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* clear any reaction: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_clearAnyReaction_known : Prop :=
  gate_ends grace.shared_todo_service.clearAnyReaction 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* clear any reaction, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_clearAnyReaction_1_ends : Prop :=
  gate_ends grace.shared_todo_service.clearAnyReaction 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_clearAnyReaction_1_first : Prop :=
  gate_first grace.shared_todo_service.clearAnyReaction 1.

Definition gate_clearAnyReaction_1_denies : Prop :=
  gate_denies grace.shared_todo_service.clearAnyReaction 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_clearAnyReaction_1_made : Prop :=
  check_made grace.shared_todo_service.clearAnyReaction 1.

Definition gate_clearAnyReaction_1_goes : Prop :=
  goes_on grace.shared_todo_service.clearAnyReaction 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_clearAnyReaction_1_asks : Prop :=
  gate_asks grace.shared_todo_service.clearAnyReaction 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* take: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_take_known : Prop :=
  gate_ends grace.shared_todo_service.take 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* take, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_take_1_ends : Prop :=
  gate_ends grace.shared_todo_service.take 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_take_1_first : Prop :=
  gate_first grace.shared_todo_service.take 1.

Definition gate_take_1_denies : Prop :=
  gate_denies grace.shared_todo_service.take 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_take_1_made : Prop :=
  check_made grace.shared_todo_service.take 1.

Definition gate_take_1_goes : Prop :=
  goes_on grace.shared_todo_service.take 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_take_1_asks : Prop :=
  gate_asks grace.shared_todo_service.take 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* drop: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_drop_known : Prop :=
  gate_ends grace.shared_todo_service.drop 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* drop, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_drop_1_ends : Prop :=
  gate_ends grace.shared_todo_service.drop 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_drop_1_first : Prop :=
  gate_first grace.shared_todo_service.drop 1.

Definition gate_drop_1_denies : Prop :=
  gate_denies grace.shared_todo_service.drop 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_drop_1_made : Prop :=
  check_made grace.shared_todo_service.drop 1.

Definition gate_drop_1_goes : Prop :=
  goes_on grace.shared_todo_service.drop 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_drop_1_asks : Prop :=
  gate_asks grace.shared_todo_service.drop 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* unassign: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_unassign_known : Prop :=
  gate_ends grace.shared_todo_service.unassign 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* unassign, permission check at place 1: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_unassign_1_ends : Prop :=
  gate_ends grace.shared_todo_service.unassign 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_unassign_1_first : Prop :=
  gate_first grace.shared_todo_service.unassign 1.

Definition gate_unassign_1_denies : Prop :=
  gate_denies grace.shared_todo_service.unassign 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_unassign_1_made : Prop :=
  check_made grace.shared_todo_service.unassign 1.

Definition gate_unassign_1_goes : Prop :=
  goes_on grace.shared_todo_service.unassign 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_unassign_1_asks : Prop :=
  gate_asks grace.shared_todo_service.unassign 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* reassign: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_reassign_known : Prop :=
  gate_ends grace.shared_todo_service.reassign 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* reassign, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_reassign_1_ends : Prop :=
  gate_ends grace.shared_todo_service.reassign 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_reassign_1_first : Prop :=
  gate_first grace.shared_todo_service.reassign 1.

Definition gate_reassign_1_denies : Prop :=
  gate_denies grace.shared_todo_service.reassign 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_reassign_1_made : Prop :=
  check_made grace.shared_todo_service.reassign 1.

Definition gate_reassign_1_goes : Prop :=
  goes_on grace.shared_todo_service.reassign 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* reassign, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_reassign_2_ends : Prop :=
  gate_ends grace.shared_todo_service.reassign 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_reassign_2_first : Prop :=
  gate_first grace.shared_todo_service.reassign 2.

Definition gate_reassign_2_denies : Prop :=
  gate_denies grace.shared_todo_service.reassign 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_reassign_2_made : Prop :=
  check_made grace.shared_todo_service.reassign 2.

Definition gate_reassign_2_goes : Prop :=
  goes_on grace.shared_todo_service.reassign 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_reassign_2_asks : Prop :=
  gate_asks grace.shared_todo_service.reassign 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* reassign, permission check at place 7: App check 22 asks the permission check and refuses `denied` where it answers anything but permitted. *)
Definition gate_reassign_7_ends : Prop :=
  gate_ends grace.shared_todo_service.reassign 7 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (7)%Z answers)) <> "permitted"%string).

Definition gate_reassign_7_denies : Prop :=
  gate_denies grace.shared_todo_service.reassign 7 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (7)%Z answers)) <> "permitted"%string).

Definition gate_reassign_7_made : Prop :=
  check_made grace.shared_todo_service.reassign 7.

Definition gate_reassign_7_goes : Prop :=
  goes_on grace.shared_todo_service.reassign 7 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (7)%Z answers)) <> "permitted"%string).

(* complete: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_complete_known : Prop :=
  gate_ends grace.shared_todo_service.complete 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* complete, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_complete_1_ends : Prop :=
  gate_ends grace.shared_todo_service.complete 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_complete_1_first : Prop :=
  gate_first grace.shared_todo_service.complete 1.

Definition gate_complete_1_denies : Prop :=
  gate_denies grace.shared_todo_service.complete 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_complete_1_made : Prop :=
  check_made grace.shared_todo_service.complete 1.

Definition gate_complete_1_goes : Prop :=
  goes_on grace.shared_todo_service.complete 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_complete_1_asks : Prop :=
  gate_asks grace.shared_todo_service.complete 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* reopen task: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_reopenTask_known : Prop :=
  gate_ends grace.shared_todo_service.reopenTask 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* reopen task, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_reopenTask_1_ends : Prop :=
  gate_ends grace.shared_todo_service.reopenTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_reopenTask_1_first : Prop :=
  gate_first grace.shared_todo_service.reopenTask 1.

Definition gate_reopenTask_1_denies : Prop :=
  gate_denies grace.shared_todo_service.reopenTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_reopenTask_1_made : Prop :=
  check_made grace.shared_todo_service.reopenTask 1.

Definition gate_reopenTask_1_goes : Prop :=
  goes_on grace.shared_todo_service.reopenTask 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_reopenTask_1_asks : Prop :=
  gate_asks grace.shared_todo_service.reopenTask 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* cancel invitation: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_cancelInvitation_known : Prop :=
  gate_ends grace.shared_todo_service.cancelInvitation 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* cancel invitation, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_cancelInvitation_1_ends : Prop :=
  gate_ends grace.shared_todo_service.cancelInvitation 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_cancelInvitation_1_first : Prop :=
  gate_first grace.shared_todo_service.cancelInvitation 1.

Definition gate_cancelInvitation_1_denies : Prop :=
  gate_denies grace.shared_todo_service.cancelInvitation 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_cancelInvitation_1_made : Prop :=
  check_made grace.shared_todo_service.cancelInvitation 1.

Definition gate_cancelInvitation_1_goes : Prop :=
  goes_on grace.shared_todo_service.cancelInvitation 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* cancel invitation, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_cancelInvitation_2_ends : Prop :=
  gate_ends grace.shared_todo_service.cancelInvitation 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_cancelInvitation_2_first : Prop :=
  gate_first grace.shared_todo_service.cancelInvitation 2.

Definition gate_cancelInvitation_2_denies : Prop :=
  gate_denies grace.shared_todo_service.cancelInvitation 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_cancelInvitation_2_made : Prop :=
  check_made grace.shared_todo_service.cancelInvitation 2.

Definition gate_cancelInvitation_2_goes : Prop :=
  goes_on grace.shared_todo_service.cancelInvitation 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_cancelInvitation_2_asks : Prop :=
  gate_asks grace.shared_todo_service.cancelInvitation 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* accept: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_accept_known : Prop :=
  gate_ends grace.shared_todo_service.accept 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* accept, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_accept_1_ends : Prop :=
  gate_ends grace.shared_todo_service.accept 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_accept_1_first : Prop :=
  gate_first grace.shared_todo_service.accept 1.

Definition gate_accept_1_denies : Prop :=
  gate_denies grace.shared_todo_service.accept 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_accept_1_made : Prop :=
  check_made grace.shared_todo_service.accept 1.

Definition gate_accept_1_goes : Prop :=
  goes_on grace.shared_todo_service.accept 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* decline: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_decline_known : Prop :=
  gate_ends grace.shared_todo_service.decline 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* decline, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_decline_1_ends : Prop :=
  gate_ends grace.shared_todo_service.decline 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_decline_1_first : Prop :=
  gate_first grace.shared_todo_service.decline 1.

Definition gate_decline_1_denies : Prop :=
  gate_denies grace.shared_todo_service.decline 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_decline_1_made : Prop :=
  check_made grace.shared_todo_service.decline 1.

Definition gate_decline_1_goes : Prop :=
  goes_on grace.shared_todo_service.decline 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* sign out: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_signOut_known : Prop :=
  gate_ends grace.shared_todo_service.signOut 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* sign out, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_signOut_1_ends : Prop :=
  gate_ends grace.shared_todo_service.signOut 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_signOut_1_first : Prop :=
  gate_first grace.shared_todo_service.signOut 1.

Definition gate_signOut_1_denies : Prop :=
  gate_denies grace.shared_todo_service.signOut 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_signOut_1_made : Prop :=
  check_made grace.shared_todo_service.signOut 1.

Definition gate_signOut_1_goes : Prop :=
  goes_on grace.shared_todo_service.signOut 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* set user name: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_setUserName_known : Prop :=
  gate_ends grace.shared_todo_service.setUserName 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* set user name, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_setUserName_1_ends : Prop :=
  gate_ends grace.shared_todo_service.setUserName 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_setUserName_1_first : Prop :=
  gate_first grace.shared_todo_service.setUserName 1.

Definition gate_setUserName_1_denies : Prop :=
  gate_denies grace.shared_todo_service.setUserName 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_setUserName_1_made : Prop :=
  check_made grace.shared_todo_service.setUserName 1.

Definition gate_setUserName_1_goes : Prop :=
  goes_on grace.shared_todo_service.setUserName 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* set my place: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_setMyPlace_known : Prop :=
  gate_ends grace.shared_todo_service.setMyPlace 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* set my place, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_setMyPlace_1_ends : Prop :=
  gate_ends grace.shared_todo_service.setMyPlace 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_setMyPlace_1_first : Prop :=
  gate_first grace.shared_todo_service.setMyPlace 1.

Definition gate_setMyPlace_1_denies : Prop :=
  gate_denies grace.shared_todo_service.setMyPlace 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_setMyPlace_1_made : Prop :=
  check_made grace.shared_todo_service.setMyPlace 1.

Definition gate_setMyPlace_1_goes : Prop :=
  goes_on grace.shared_todo_service.setMyPlace 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* change password: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_changePassword_known : Prop :=
  gate_ends grace.shared_todo_service.changePassword 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* change password, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_changePassword_1_ends : Prop :=
  gate_ends grace.shared_todo_service.changePassword 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_changePassword_1_first : Prop :=
  gate_first grace.shared_todo_service.changePassword 1.

Definition gate_changePassword_1_denies : Prop :=
  gate_denies grace.shared_todo_service.changePassword 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_changePassword_1_made : Prop :=
  check_made grace.shared_todo_service.changePassword 1.

Definition gate_changePassword_1_goes : Prop :=
  goes_on grace.shared_todo_service.changePassword 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* read my email: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_readMyEmail_known : Prop :=
  gate_ends grace.shared_todo_service.readMyEmail 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* read my email, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_readMyEmail_1_ends : Prop :=
  gate_ends grace.shared_todo_service.readMyEmail 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_readMyEmail_1_first : Prop :=
  gate_first grace.shared_todo_service.readMyEmail 1.

Definition gate_readMyEmail_1_denies : Prop :=
  gate_denies grace.shared_todo_service.readMyEmail 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_readMyEmail_1_made : Prop :=
  check_made grace.shared_todo_service.readMyEmail 1.

Definition gate_readMyEmail_1_goes : Prop :=
  goes_on grace.shared_todo_service.readMyEmail 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* who am I: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_whoAmI_known : Prop :=
  gate_ends grace.shared_todo_service.whoAmI 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* who am I, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_whoAmI_1_ends : Prop :=
  gate_ends grace.shared_todo_service.whoAmI 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_whoAmI_1_first : Prop :=
  gate_first grace.shared_todo_service.whoAmI 1.

Definition gate_whoAmI_1_denies : Prop :=
  gate_denies grace.shared_todo_service.whoAmI 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_whoAmI_1_made : Prop :=
  check_made grace.shared_todo_service.whoAmI 1.

Definition gate_whoAmI_1_goes : Prop :=
  goes_on grace.shared_todo_service.whoAmI 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* who I act for: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_whoIActFor_known : Prop :=
  gate_ends grace.shared_todo_service.whoIActFor 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* who I act for, permission check at place 1: Term need permission asks `<caller>:is-agent` of the known caller (Bonds permission 2, 3). *)
Definition gate_whoIActFor_1_ends : Prop :=
  gate_ends grace.shared_todo_service.whoIActFor 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_whoIActFor_1_first : Prop :=
  gate_first grace.shared_todo_service.whoIActFor 1.

Definition gate_whoIActFor_1_denies : Prop :=
  gate_denies grace.shared_todo_service.whoIActFor 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_whoIActFor_1_made : Prop :=
  check_made grace.shared_todo_service.whoIActFor 1.

Definition gate_whoIActFor_1_goes : Prop :=
  goes_on grace.shared_todo_service.whoIActFor 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_whoIActFor_1_asks : Prop :=
  gate_asks grace.shared_todo_service.whoIActFor 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [caller_of rt answers; grace.shared_todo_seam.runtime_text rt ":is-agent"%string]).

(* read list: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_readList_known : Prop :=
  gate_ends grace.shared_todo_service.readList 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* read list, permission check at place 1: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_readList_1_ends : Prop :=
  gate_ends grace.shared_todo_service.readList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_readList_1_first : Prop :=
  gate_first grace.shared_todo_service.readList 1.

Definition gate_readList_1_denies : Prop :=
  gate_denies grace.shared_todo_service.readList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_readList_1_made : Prop :=
  check_made grace.shared_todo_service.readList 1.

Definition gate_readList_1_goes : Prop :=
  goes_on grace.shared_todo_service.readList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition gate_readList_1_asks : Prop :=
  gate_asks grace.shared_todo_service.readList 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* read invitations: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_readInvitations_known : Prop :=
  gate_ends grace.shared_todo_service.readInvitations 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* read invitations, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_readInvitations_1_ends : Prop :=
  gate_ends grace.shared_todo_service.readInvitations 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_readInvitations_1_first : Prop :=
  gate_first grace.shared_todo_service.readInvitations 1.

Definition gate_readInvitations_1_denies : Prop :=
  gate_denies grace.shared_todo_service.readInvitations 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_readInvitations_1_made : Prop :=
  check_made grace.shared_todo_service.readInvitations 1.

Definition gate_readInvitations_1_goes : Prop :=
  goes_on grace.shared_todo_service.readInvitations 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* read invitations, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_readInvitations_2_ends : Prop :=
  gate_ends grace.shared_todo_service.readInvitations 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_readInvitations_2_first : Prop :=
  gate_first grace.shared_todo_service.readInvitations 2.

Definition gate_readInvitations_2_denies : Prop :=
  gate_denies grace.shared_todo_service.readInvitations 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_readInvitations_2_made : Prop :=
  check_made grace.shared_todo_service.readInvitations 2.

Definition gate_readInvitations_2_goes : Prop :=
  goes_on grace.shared_todo_service.readInvitations 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_readInvitations_2_asks : Prop :=
  gate_asks grace.shared_todo_service.readInvitations 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* make agent: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_makeAgent_known : Prop :=
  gate_ends grace.shared_todo_service.makeAgent 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* make agent, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_makeAgent_1_ends : Prop :=
  gate_ends grace.shared_todo_service.makeAgent 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_makeAgent_1_first : Prop :=
  gate_first grace.shared_todo_service.makeAgent 1.

Definition gate_makeAgent_1_denies : Prop :=
  gate_denies grace.shared_todo_service.makeAgent 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_makeAgent_1_made : Prop :=
  check_made grace.shared_todo_service.makeAgent 1.

Definition gate_makeAgent_1_goes : Prop :=
  goes_on grace.shared_todo_service.makeAgent 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* revoke agent key: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_revokeAgentKey_known : Prop :=
  gate_ends grace.shared_todo_service.revokeAgentKey 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* revoke agent key, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_revokeAgentKey_1_ends : Prop :=
  gate_ends grace.shared_todo_service.revokeAgentKey 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_revokeAgentKey_1_first : Prop :=
  gate_first grace.shared_todo_service.revokeAgentKey 1.

Definition gate_revokeAgentKey_1_denies : Prop :=
  gate_denies grace.shared_todo_service.revokeAgentKey 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_revokeAgentKey_1_made : Prop :=
  check_made grace.shared_todo_service.revokeAgentKey 1.

Definition gate_revokeAgentKey_1_goes : Prop :=
  goes_on grace.shared_todo_service.revokeAgentKey 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* revoke agent key, permission check at place 2: Term need permission asks `<agent>:keeper` of the known caller (Bonds permission 2, 3). *)
Definition gate_revokeAgentKey_2_ends : Prop :=
  gate_ends grace.shared_todo_service.revokeAgentKey 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_revokeAgentKey_2_first : Prop :=
  gate_first grace.shared_todo_service.revokeAgentKey 2.

Definition gate_revokeAgentKey_2_denies : Prop :=
  gate_denies grace.shared_todo_service.revokeAgentKey 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_revokeAgentKey_2_made : Prop :=
  check_made grace.shared_todo_service.revokeAgentKey 2.

Definition gate_revokeAgentKey_2_goes : Prop :=
  goes_on grace.shared_todo_service.revokeAgentKey 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_revokeAgentKey_2_asks : Prop :=
  gate_asks grace.shared_todo_service.revokeAgentKey 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

(* add agent: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_addAgent_known : Prop :=
  gate_ends grace.shared_todo_service.addAgent 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* add agent, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_addAgent_1_ends : Prop :=
  gate_ends grace.shared_todo_service.addAgent 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_addAgent_1_first : Prop :=
  gate_first grace.shared_todo_service.addAgent 1.

Definition gate_addAgent_1_denies : Prop :=
  gate_denies grace.shared_todo_service.addAgent 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_addAgent_1_made : Prop :=
  check_made grace.shared_todo_service.addAgent 1.

Definition gate_addAgent_1_goes : Prop :=
  goes_on grace.shared_todo_service.addAgent 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* add agent, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_addAgent_2_ends : Prop :=
  gate_ends grace.shared_todo_service.addAgent 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_addAgent_2_first : Prop :=
  gate_first grace.shared_todo_service.addAgent 2.

Definition gate_addAgent_2_denies : Prop :=
  gate_denies grace.shared_todo_service.addAgent 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_addAgent_2_made : Prop :=
  check_made grace.shared_todo_service.addAgent 2.

Definition gate_addAgent_2_goes : Prop :=
  goes_on grace.shared_todo_service.addAgent 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_addAgent_2_asks : Prop :=
  gate_asks grace.shared_todo_service.addAgent 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* add agent, permission check at place 3: Term need permission asks `<agent>:keeper` of the known caller (Bonds permission 2, 3). *)
Definition gate_addAgent_3_ends : Prop :=
  gate_ends grace.shared_todo_service.addAgent 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) <> "permitted"%string).

Definition gate_addAgent_3_first : Prop :=
  gate_first grace.shared_todo_service.addAgent 3.

Definition gate_addAgent_3_denies : Prop :=
  gate_denies grace.shared_todo_service.addAgent 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) <> "permitted"%string).

Definition gate_addAgent_3_made : Prop :=
  check_made grace.shared_todo_service.addAgent 3.

Definition gate_addAgent_3_goes : Prop :=
  goes_on grace.shared_todo_service.addAgent 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) <> "permitted"%string).

Definition gate_addAgent_3_asks : Prop :=
  gate_asks grace.shared_todo_service.addAgent 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

(* remove agent: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_removeAgent_known : Prop :=
  gate_ends grace.shared_todo_service.removeAgent 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* remove agent, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_removeAgent_1_ends : Prop :=
  gate_ends grace.shared_todo_service.removeAgent 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_removeAgent_1_first : Prop :=
  gate_first grace.shared_todo_service.removeAgent 1.

Definition gate_removeAgent_1_denies : Prop :=
  gate_denies grace.shared_todo_service.removeAgent 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_removeAgent_1_made : Prop :=
  check_made grace.shared_todo_service.removeAgent 1.

Definition gate_removeAgent_1_goes : Prop :=
  goes_on grace.shared_todo_service.removeAgent 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* remove agent, permission check at place 2: Term need permission asks `<list id>:author` of the known caller (Bonds permission 2, 3). *)
Definition gate_removeAgent_2_ends : Prop :=
  gate_ends grace.shared_todo_service.removeAgent 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_removeAgent_2_first : Prop :=
  gate_first grace.shared_todo_service.removeAgent 2.

Definition gate_removeAgent_2_denies : Prop :=
  gate_denies grace.shared_todo_service.removeAgent 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_removeAgent_2_made : Prop :=
  check_made grace.shared_todo_service.removeAgent 2.

Definition gate_removeAgent_2_goes : Prop :=
  goes_on grace.shared_todo_service.removeAgent 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_removeAgent_2_asks : Prop :=
  gate_asks grace.shared_todo_service.removeAgent 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

(* remove agent, permission check at place 3: Term need permission asks `<agent>:keeper` of the known caller (Bonds permission 2, 3). *)
Definition gate_removeAgent_3_ends : Prop :=
  gate_ends grace.shared_todo_service.removeAgent 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) <> "permitted"%string).

Definition gate_removeAgent_3_first : Prop :=
  gate_first grace.shared_todo_service.removeAgent 3.

Definition gate_removeAgent_3_denies : Prop :=
  gate_denies grace.shared_todo_service.removeAgent 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) <> "permitted"%string).

Definition gate_removeAgent_3_made : Prop :=
  check_made grace.shared_todo_service.removeAgent 3.

Definition gate_removeAgent_3_goes : Prop :=
  goes_on grace.shared_todo_service.removeAgent 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) <> "permitted"%string).

Definition gate_removeAgent_3_asks : Prop :=
  gate_asks grace.shared_todo_service.removeAgent 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

(* leave list: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it (Bonds permission 6; App answer 34). *)
Definition gate_leaveList_known : Prop :=
  gate_ends grace.shared_todo_service.leaveList 0 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (0)%Z answers)) <> "valid"%string).

(* leave list, permission check at place 1: App check 43 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_leaveList_1_ends : Prop :=
  gate_ends grace.shared_todo_service.leaveList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_leaveList_1_first : Prop :=
  gate_first grace.shared_todo_service.leaveList 1.

Definition gate_leaveList_1_denies : Prop :=
  gate_denies grace.shared_todo_service.leaveList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition gate_leaveList_1_made : Prop :=
  check_made grace.shared_todo_service.leaveList 1.

Definition gate_leaveList_1_goes : Prop :=
  goes_on grace.shared_todo_service.leaveList 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

(* leave list, permission check at place 2: Term need permission asks `<list id>:member` of the known caller (Bonds permission 2, 3). *)
Definition gate_leaveList_2_ends : Prop :=
  gate_ends grace.shared_todo_service.leaveList 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_leaveList_2_first : Prop :=
  gate_first grace.shared_todo_service.leaveList 2.

Definition gate_leaveList_2_denies : Prop :=
  gate_denies grace.shared_todo_service.leaveList 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_leaveList_2_made : Prop :=
  check_made grace.shared_todo_service.leaveList 2.

Definition gate_leaveList_2_goes : Prop :=
  goes_on grace.shared_todo_service.leaveList 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition gate_leaveList_2_asks : Prop :=
  gate_asks grace.shared_todo_service.leaveList 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

(* leave list, permission check at place 5: App check 81 asks the permission check and refuses `denied` where it answers permitted. *)
Definition gate_leaveList_5_ends : Prop :=
  gate_ends grace.shared_todo_service.leaveList 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "permitted"%string).

Definition gate_leaveList_5_denies : Prop :=
  gate_denies grace.shared_todo_service.leaveList 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "permitted"%string).

Definition gate_leaveList_5_made : Prop :=
  check_made grace.shared_todo_service.leaveList 5.

Definition gate_leaveList_5_goes : Prop :=
  goes_on grace.shared_todo_service.leaveList 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "permitted"%string).

(* Not stated, each with why:
   invite: the need names it, and the invite row: `where it answers found (Term link,`: a branch on an answer's contents (the form `when` on contents)
   issue agent key: the need names it, and the issue agent key row: Credential's Revoke of `each effective-active one`: no value the row's words name
   not printed (left to app.ts): invite; sign in with a provider; request sign up; accept and sign up; request reset; delete account; read my lists; issue agent key; App permission 10 (a deployment action); App permission 87 (a deployment action); App permission 89 (a deployment action). *)
