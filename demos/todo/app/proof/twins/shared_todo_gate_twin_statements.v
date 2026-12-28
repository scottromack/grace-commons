(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form gate_form gate_witness grace.shared_todo_twins.
Import ListNotations. Open Scope string_scope.

Definition twin_gate_renameList_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.renameList_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_renameList_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.renameList_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_renameList_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.renameList_gate1_ahead 1.

Definition twin_gate_renameList_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.renameList_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_renameList_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.renameList_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_renameList_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.renameList_gate2_ahead 2.

Definition twin_gate_renameList_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.renameList_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_renameList_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.renameList_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_deleteList_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.deleteList_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_deleteList_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.deleteList_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_deleteList_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.deleteList_gate1_ahead 1.

Definition twin_gate_deleteList_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.deleteList_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_deleteList_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.deleteList_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_deleteList_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.deleteList_gate2_ahead 2.

Definition twin_gate_deleteList_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.deleteList_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_deleteList_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.deleteList_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_addTask_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.addTask_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_addTask_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.addTask_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_addTask_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.addTask_gate1_ahead 1.

Definition twin_gate_addTask_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.addTask_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_addTask_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.addTask_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_addTask_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.addTask_gate2_ahead 2.

Definition twin_gate_addTask_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.addTask_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_addTask_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.addTask_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_editTask_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.editTask_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_editTask_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.editTask_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_editTask_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.editTask_gate1_ahead 1.

Definition twin_gate_editTask_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.editTask_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_editTask_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.editTask_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_editTask_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.editTask_gate2_ahead 2.

Definition twin_gate_editTask_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.editTask_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_editTask_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.editTask_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_moveTask_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.moveTask_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_moveTask_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.moveTask_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_moveTask_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.moveTask_gate1_ahead 1.

Definition twin_gate_moveTask_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.moveTask_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_moveTask_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.moveTask_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_moveTask_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.moveTask_gate2_ahead 2.

Definition twin_gate_moveTask_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.moveTask_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_moveTask_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.moveTask_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_deleteTask_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.deleteTask_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_deleteTask_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.deleteTask_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_deleteTask_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.deleteTask_gate1_ahead 1.

Definition twin_gate_deleteTask_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.deleteTask_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_deleteTask_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.deleteTask_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_deleteTask_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.deleteTask_gate2_ahead 2.

Definition twin_gate_deleteTask_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.deleteTask_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_deleteTask_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.deleteTask_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_restoreTask_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.restoreTask_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_restoreTask_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.restoreTask_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_restoreTask_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.restoreTask_gate1_ahead 1.

Definition twin_gate_restoreTask_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.restoreTask_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_restoreTask_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.restoreTask_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_restoreTask_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.restoreTask_gate2_ahead 2.

Definition twin_gate_restoreTask_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.restoreTask_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_restoreTask_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.restoreTask_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_moveToList_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.moveToList_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_moveToList_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.moveToList_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_moveToList_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.moveToList_gate1_ahead 1.

Definition twin_gate_moveToList_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.moveToList_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_moveToList_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.moveToList_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_moveToList_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.moveToList_gate2_ahead 2.

Definition twin_gate_moveToList_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.moveToList_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_moveToList_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.moveToList_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_moveToList_3_unread : Prop :=
  gate_ends grace.shared_todo_twins.moveToList_gate3_unread 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) <> "permitted"%string).

Definition twin_gate_moveToList_3_dropped : Prop :=
  gate_asks grace.shared_todo_twins.moveToList_gate3_dropped 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "new list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_moveToList_3_ahead : Prop :=
  gate_first grace.shared_todo_twins.moveToList_gate3_ahead 3.

Definition twin_gate_moveToList_3_subject : Prop :=
  gate_asks grace.shared_todo_twins.moveToList_gate3_subject 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "new list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_moveToList_3_scope : Prop :=
  gate_asks grace.shared_todo_twins.moveToList_gate3_scope 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "new list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_moveToList_3_twice : Prop :=
  gate_asks grace.shared_todo_twins.moveToList_gate3_twice 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "new list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_setDueDate_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.setDueDate_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_setDueDate_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.setDueDate_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_setDueDate_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.setDueDate_gate1_ahead 1.

Definition twin_gate_setDueDate_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.setDueDate_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_setDueDate_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.setDueDate_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_setDueDate_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.setDueDate_gate2_ahead 2.

Definition twin_gate_setDueDate_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.setDueDate_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_setDueDate_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.setDueDate_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_clearDueDate_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.clearDueDate_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_clearDueDate_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.clearDueDate_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_clearDueDate_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.clearDueDate_gate1_ahead 1.

Definition twin_gate_clearDueDate_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.clearDueDate_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_clearDueDate_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.clearDueDate_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_clearDueDate_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.clearDueDate_gate2_ahead 2.

Definition twin_gate_clearDueDate_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.clearDueDate_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_clearDueDate_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.clearDueDate_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_setReaction_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.setReaction_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition twin_gate_setReaction_1_dropped : Prop :=
  gate_asks grace.shared_todo_twins.setReaction_gate1_dropped 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_setReaction_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.setReaction_gate1_ahead 1.

Definition twin_gate_setReaction_1_subject : Prop :=
  gate_asks grace.shared_todo_twins.setReaction_gate1_subject 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_setReaction_1_scope : Prop :=
  gate_asks grace.shared_todo_twins.setReaction_gate1_scope 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_replaceReaction_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.replaceReaction_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition twin_gate_replaceReaction_1_dropped : Prop :=
  gate_asks grace.shared_todo_twins.replaceReaction_gate1_dropped 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_replaceReaction_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.replaceReaction_gate1_ahead 1.

Definition twin_gate_replaceReaction_1_subject : Prop :=
  gate_asks grace.shared_todo_twins.replaceReaction_gate1_subject 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_replaceReaction_1_scope : Prop :=
  gate_asks grace.shared_todo_twins.replaceReaction_gate1_scope 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_clearReaction_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.clearReaction_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition twin_gate_clearReaction_1_dropped : Prop :=
  gate_asks grace.shared_todo_twins.clearReaction_gate1_dropped 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_clearReaction_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.clearReaction_gate1_ahead 1.

Definition twin_gate_clearReaction_1_subject : Prop :=
  gate_asks grace.shared_todo_twins.clearReaction_gate1_subject 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_clearReaction_1_scope : Prop :=
  gate_asks grace.shared_todo_twins.clearReaction_gate1_scope 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_clearAnyReaction_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.clearAnyReaction_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition twin_gate_clearAnyReaction_1_dropped : Prop :=
  gate_asks grace.shared_todo_twins.clearAnyReaction_gate1_dropped 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_clearAnyReaction_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.clearAnyReaction_gate1_ahead 1.

Definition twin_gate_clearAnyReaction_1_subject : Prop :=
  gate_asks grace.shared_todo_twins.clearAnyReaction_gate1_subject 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_clearAnyReaction_1_scope : Prop :=
  gate_asks grace.shared_todo_twins.clearAnyReaction_gate1_scope 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_take_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.take_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition twin_gate_take_1_dropped : Prop :=
  gate_asks grace.shared_todo_twins.take_gate1_dropped 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_take_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.take_gate1_ahead 1.

Definition twin_gate_take_1_subject : Prop :=
  gate_asks grace.shared_todo_twins.take_gate1_subject 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_take_1_scope : Prop :=
  gate_asks grace.shared_todo_twins.take_gate1_scope 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_drop_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.drop_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition twin_gate_drop_1_dropped : Prop :=
  gate_asks grace.shared_todo_twins.drop_gate1_dropped 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_drop_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.drop_gate1_ahead 1.

Definition twin_gate_drop_1_subject : Prop :=
  gate_asks grace.shared_todo_twins.drop_gate1_subject 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_drop_1_scope : Prop :=
  gate_asks grace.shared_todo_twins.drop_gate1_scope 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_unassign_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.unassign_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition twin_gate_unassign_1_dropped : Prop :=
  gate_asks grace.shared_todo_twins.unassign_gate1_dropped 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_unassign_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.unassign_gate1_ahead 1.

Definition twin_gate_unassign_1_subject : Prop :=
  gate_asks grace.shared_todo_twins.unassign_gate1_subject 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_unassign_1_scope : Prop :=
  gate_asks grace.shared_todo_twins.unassign_gate1_scope 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_reassign_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.reassign_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_reassign_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.reassign_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_reassign_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.reassign_gate1_ahead 1.

Definition twin_gate_reassign_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.reassign_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_reassign_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.reassign_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_reassign_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.reassign_gate2_ahead 2.

Definition twin_gate_reassign_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.reassign_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_reassign_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.reassign_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_reassign_7_unread : Prop :=
  gate_ends grace.shared_todo_twins.reassign_gate7_unread 7 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (7)%Z answers)) <> "permitted"%string).

Definition twin_gate_reassign_7_dropped : Prop :=
  gate_ends grace.shared_todo_twins.reassign_gate7_dropped 7 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (7)%Z answers)) <> "permitted"%string).

Definition twin_gate_complete_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.complete_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition twin_gate_complete_1_dropped : Prop :=
  gate_asks grace.shared_todo_twins.complete_gate1_dropped 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_complete_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.complete_gate1_ahead 1.

Definition twin_gate_complete_1_subject : Prop :=
  gate_asks grace.shared_todo_twins.complete_gate1_subject 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_complete_1_scope : Prop :=
  gate_asks grace.shared_todo_twins.complete_gate1_scope 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_reopenTask_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.reopenTask_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition twin_gate_reopenTask_1_dropped : Prop :=
  gate_asks grace.shared_todo_twins.reopenTask_gate1_dropped 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_reopenTask_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.reopenTask_gate1_ahead 1.

Definition twin_gate_reopenTask_1_subject : Prop :=
  gate_asks grace.shared_todo_twins.reopenTask_gate1_subject 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_reopenTask_1_scope : Prop :=
  gate_asks grace.shared_todo_twins.reopenTask_gate1_scope 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_cancelInvitation_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.cancelInvitation_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_cancelInvitation_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.cancelInvitation_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_cancelInvitation_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.cancelInvitation_gate1_ahead 1.

Definition twin_gate_cancelInvitation_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.cancelInvitation_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_cancelInvitation_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.cancelInvitation_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_cancelInvitation_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.cancelInvitation_gate2_ahead 2.

Definition twin_gate_cancelInvitation_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.cancelInvitation_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_cancelInvitation_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.cancelInvitation_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_accept_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.accept_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_accept_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.accept_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_accept_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.accept_gate1_ahead 1.

Definition twin_gate_decline_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.decline_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_decline_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.decline_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_decline_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.decline_gate1_ahead 1.

Definition twin_gate_signOut_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.signOut_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_signOut_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.signOut_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_signOut_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.signOut_gate1_ahead 1.

Definition twin_gate_setUserName_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.setUserName_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_setUserName_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.setUserName_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_setUserName_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.setUserName_gate1_ahead 1.

Definition twin_gate_setMyPlace_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.setMyPlace_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_setMyPlace_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.setMyPlace_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_setMyPlace_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.setMyPlace_gate1_ahead 1.

Definition twin_gate_changePassword_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.changePassword_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_changePassword_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.changePassword_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_changePassword_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.changePassword_gate1_ahead 1.

Definition twin_gate_readMyEmail_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.readMyEmail_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_readMyEmail_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.readMyEmail_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_readMyEmail_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.readMyEmail_gate1_ahead 1.

Definition twin_gate_whoAmI_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.whoAmI_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_whoAmI_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.whoAmI_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_whoAmI_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.whoAmI_gate1_ahead 1.

Definition twin_gate_whoIActFor_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.whoIActFor_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition twin_gate_whoIActFor_1_dropped : Prop :=
  gate_asks grace.shared_todo_twins.whoIActFor_gate1_dropped 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [caller_of rt answers; grace.shared_todo_seam.runtime_text rt ":is-agent"%string]).

Definition twin_gate_whoIActFor_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.whoIActFor_gate1_ahead 1.

Definition twin_gate_whoIActFor_1_subject : Prop :=
  gate_asks grace.shared_todo_twins.whoIActFor_gate1_subject 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [caller_of rt answers; grace.shared_todo_seam.runtime_text rt ":is-agent"%string]).

Definition twin_gate_whoIActFor_1_scope : Prop :=
  gate_asks grace.shared_todo_twins.whoIActFor_gate1_scope 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [caller_of rt answers; grace.shared_todo_seam.runtime_text rt ":is-agent"%string]).

Definition twin_gate_readList_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.readList_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) <> "permitted"%string).

Definition twin_gate_readList_1_dropped : Prop :=
  gate_asks grace.shared_todo_twins.readList_gate1_dropped 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_readList_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.readList_gate1_ahead 1.

Definition twin_gate_readList_1_subject : Prop :=
  gate_asks grace.shared_todo_twins.readList_gate1_subject 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_readList_1_scope : Prop :=
  gate_asks grace.shared_todo_twins.readList_gate1_scope 1 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_readInvitations_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.readInvitations_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_readInvitations_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.readInvitations_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_readInvitations_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.readInvitations_gate1_ahead 1.

Definition twin_gate_readInvitations_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.readInvitations_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_readInvitations_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.readInvitations_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_readInvitations_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.readInvitations_gate2_ahead 2.

Definition twin_gate_readInvitations_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.readInvitations_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_readInvitations_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.readInvitations_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_makeAgent_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.makeAgent_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_makeAgent_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.makeAgent_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_makeAgent_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.makeAgent_gate1_ahead 1.

Definition twin_gate_revokeAgentKey_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.revokeAgentKey_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_revokeAgentKey_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.revokeAgentKey_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_revokeAgentKey_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.revokeAgentKey_gate1_ahead 1.

Definition twin_gate_revokeAgentKey_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.revokeAgentKey_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_revokeAgentKey_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.revokeAgentKey_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

Definition twin_gate_revokeAgentKey_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.revokeAgentKey_gate2_ahead 2.

Definition twin_gate_revokeAgentKey_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.revokeAgentKey_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

Definition twin_gate_revokeAgentKey_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.revokeAgentKey_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

Definition twin_gate_addAgent_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.addAgent_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_addAgent_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.addAgent_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_addAgent_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.addAgent_gate1_ahead 1.

Definition twin_gate_addAgent_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.addAgent_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_addAgent_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.addAgent_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_addAgent_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.addAgent_gate2_ahead 2.

Definition twin_gate_addAgent_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.addAgent_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_addAgent_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.addAgent_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_addAgent_3_unread : Prop :=
  gate_ends grace.shared_todo_twins.addAgent_gate3_unread 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) <> "permitted"%string).

Definition twin_gate_addAgent_3_dropped : Prop :=
  gate_asks grace.shared_todo_twins.addAgent_gate3_dropped 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

Definition twin_gate_addAgent_3_ahead : Prop :=
  gate_first grace.shared_todo_twins.addAgent_gate3_ahead 3.

Definition twin_gate_addAgent_3_subject : Prop :=
  gate_asks grace.shared_todo_twins.addAgent_gate3_subject 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

Definition twin_gate_addAgent_3_scope : Prop :=
  gate_asks grace.shared_todo_twins.addAgent_gate3_scope 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

Definition twin_gate_addAgent_3_twice : Prop :=
  gate_asks grace.shared_todo_twins.addAgent_gate3_twice 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

Definition twin_gate_removeAgent_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.removeAgent_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_removeAgent_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.removeAgent_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_removeAgent_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.removeAgent_gate1_ahead 1.

Definition twin_gate_removeAgent_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.removeAgent_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_removeAgent_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.removeAgent_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_removeAgent_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.removeAgent_gate2_ahead 2.

Definition twin_gate_removeAgent_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.removeAgent_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_removeAgent_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.removeAgent_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":author"%string]).

Definition twin_gate_removeAgent_3_unread : Prop :=
  gate_ends grace.shared_todo_twins.removeAgent_gate3_unread 3 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (3)%Z answers)) <> "permitted"%string).

Definition twin_gate_removeAgent_3_dropped : Prop :=
  gate_asks grace.shared_todo_twins.removeAgent_gate3_dropped 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

Definition twin_gate_removeAgent_3_ahead : Prop :=
  gate_first grace.shared_todo_twins.removeAgent_gate3_ahead 3.

Definition twin_gate_removeAgent_3_subject : Prop :=
  gate_asks grace.shared_todo_twins.removeAgent_gate3_subject 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

Definition twin_gate_removeAgent_3_scope : Prop :=
  gate_asks grace.shared_todo_twins.removeAgent_gate3_scope 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

Definition twin_gate_removeAgent_3_twice : Prop :=
  gate_asks grace.shared_todo_twins.removeAgent_gate3_twice 3 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "agent"%string input; grace.shared_todo_seam.runtime_text rt ":keeper"%string]).

Definition twin_gate_leaveList_1_unread : Prop :=
  gate_ends grace.shared_todo_twins.leaveList_gate1_unread 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_leaveList_1_dropped : Prop :=
  gate_ends grace.shared_todo_twins.leaveList_gate1_dropped 1 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (1)%Z answers)) = "permitted"%string).

Definition twin_gate_leaveList_1_ahead : Prop :=
  gate_first grace.shared_todo_twins.leaveList_gate1_ahead 1.

Definition twin_gate_leaveList_2_unread : Prop :=
  gate_ends grace.shared_todo_twins.leaveList_gate2_unread 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) <> "permitted"%string).

Definition twin_gate_leaveList_2_dropped : Prop :=
  gate_asks grace.shared_todo_twins.leaveList_gate2_dropped 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_leaveList_2_ahead : Prop :=
  gate_first grace.shared_todo_twins.leaveList_gate2_ahead 2.

Definition twin_gate_leaveList_2_subject : Prop :=
  gate_asks grace.shared_todo_twins.leaveList_gate2_subject 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_leaveList_2_scope : Prop :=
  gate_asks grace.shared_todo_twins.leaveList_gate2_scope 2 (fun rt input answers => caller_of rt answers) (fun rt input answers => grace.shared_todo_seam.runtime_join rt [grace.shared_todo_seam.runtime_field rt "list id"%string input; grace.shared_todo_seam.runtime_text rt ":member"%string]).

Definition twin_gate_leaveList_5_unread : Prop :=
  gate_ends grace.shared_todo_twins.leaveList_gate5_unread 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "permitted"%string).

Definition twin_gate_leaveList_5_dropped : Prop :=
  gate_ends grace.shared_todo_twins.leaveList_gate5_dropped 5 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (5)%Z answers)) = "permitted"%string).

