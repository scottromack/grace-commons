(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service runner_form.

(* Key check 1, call 1 (rename list): wherever the step over entries makes List's Rename List with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7). *)
Definition bond_renameList_3_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.renameListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "List"%string /\ grace.shared_todo_seam.call_action q = "Rename List"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 1, call 2 (rename list): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7). *)
Definition bond_renameList_3_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.renameListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 2, call 1 (add task): wherever the step over entries makes Task's Add with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_addTask_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.addTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Add"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 2, call 2 (add task): wherever the step over entries makes task Ordering's Place Item with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_addTask_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.addTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 2, call 3 (add task): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_addTask_2_w3 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.addTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 3, call 1 (edit task): wherever the step over entries makes Task's Read with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_editTask_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.editTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 3, call 2 (edit task): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_editTask_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.editTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 4, call 1 (edit task): wherever the step over entries makes Task's Edit with the value in its argument 0, the step on the entries before it made Task's Read (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the edit task row). *)
Definition bond_editTask_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.editTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Edit"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 5, call 1 (move task): wherever the step over entries makes Task's Read Active with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_moveTask_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 5, call 2 (move task): wherever the step over entries makes task Ordering's Move Item with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_moveTask_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Move Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 5, call 3 (move task): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_moveTask_2_w3 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 6, call 1 (move task): wherever the step over entries makes task Ordering's Move Item with the value in its argument 1, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the move task row). *)
Definition bond_moveTask_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Move Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 7, call 1 (delete task): wherever the step over entries makes Task's Read with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_deleteTask_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.deleteTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 7, call 2 (delete task): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_deleteTask_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.deleteTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 8, call 1 (delete task): wherever the step over entries makes Task's Delete with the value in its argument 0, the step on the entries before it made Task's Read (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the delete task row). *)
Definition bond_deleteTask_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.deleteTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Delete"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 9, call 1 (restore task): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7). *)
Definition bond_restoreTask_3_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.restoreTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 10, call 1 (restore task): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made Task's Read Task (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Bonds Key 33, Key 22). *)
Definition bond_restoreTask_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.restoreTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Task"%string)
    (fun ky a => hydra.core.lib.logic.not (grace.shared_todo_seam.runtime_same rt (grace.shared_todo_seam.runtime_field rt "listId"%string a) ky) = true).

(* Key check 11, call 1 (move to list): wherever the step over entries makes Task's Read Active with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_moveToList_3_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveToListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 11, call 2 (move to list): wherever the step over entries makes task Ordering's Remove Item with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_moveToList_3_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveToListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 12, call 1 (move to list): wherever the step over entries makes Task's Move with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_moveToList_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveToListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Move"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 12, call 2 (move to list): wherever the step over entries makes task Ordering's Place Item with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_moveToList_4_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveToListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 13, call 1 (move to list): wherever the step over entries makes Task's Move with the value in its argument 0, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the move to list row). *)
Definition bond_moveToList_6_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveToListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Move"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 13, call 2 (move to list): wherever the step over entries makes task Ordering's Remove Item with the value in its argument 1, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the move to list row). *)
Definition bond_moveToList_6_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveToListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 13, call 3 (move to list): wherever the step over entries makes task Ordering's Place Item with the value in its argument 1, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the move to list row). *)
Definition bond_moveToList_6_w3 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveToListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 13, call 4 (move to list): wherever the step over entries makes Assignment's Active For with the value in its argument 0, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the move to list row). *)
Definition bond_moveToList_6_w4 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveToListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Active For"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 13, call 5 (move to list): wherever the step over entries makes Assignment's Recall For Task with the value in its argument 0, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the move to list row). *)
Definition bond_moveToList_6_w5 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveToListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Recall For Task"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 13, call 6 (move to list): wherever the step over entries makes Reaction's Count with the value in its argument 0, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the move to list row). *)
Definition bond_moveToList_6_w6 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveToListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Count"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 13, call 7 (move to list): wherever the step over entries makes Reaction's Look Up with the value in its argument 1, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the move to list row). *)
Definition bond_moveToList_6_w7 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveToListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Look Up"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 13, call 8 (move to list): wherever the step over entries makes Reaction's Clear with the value in its argument 0, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the move to list row). *)
Definition bond_moveToList_6_w8 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.moveToListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Clear"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 14, call 1 (set due date): wherever the step over entries makes Task's Read Active with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_setDueDate_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.setDueDateOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 14, call 2 (set due date): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_setDueDate_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.setDueDateOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 15, call 1 (set due date): wherever the step over entries makes Due Date's Set with the value in its argument 0, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the set due date row). *)
Definition bond_setDueDate_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.setDueDateOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Due Date"%string /\ grace.shared_todo_seam.call_action q = "Set"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 16, call 1 (clear due date): wherever the step over entries makes Task's Read Active with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_clearDueDate_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.clearDueDateOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 16, call 2 (clear due date): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_clearDueDate_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.clearDueDateOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 17, call 1 (clear due date): wherever the step over entries makes Due Date's Clear with the value in its argument 0, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the clear due date row). *)
Definition bond_clearDueDate_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.clearDueDateOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Due Date"%string /\ grace.shared_todo_seam.call_action q = "Clear"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 18, call 1 (set reaction): wherever the step over entries makes Task's Read with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_setReaction_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.setReactionOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 18, call 2 (set reaction): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_setReaction_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.setReactionOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 19, call 1 (set reaction): wherever the step over entries makes Reaction's React with the value in its argument 1, the step on the entries before it made Task's Read (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the set reaction row). *)
Definition bond_setReaction_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.setReactionOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "React"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 20, call 1 (replace reaction): wherever the step over entries makes Task's Read with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_replaceReaction_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.replaceReactionOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 20, call 2 (replace reaction): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_replaceReaction_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.replaceReactionOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 21, call 1 (replace reaction): wherever the step over entries makes Reaction's Clear with the value in its argument 0, the step on the entries before it made Task's Read (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the replace reaction row). *)
Definition bond_replaceReaction_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.replaceReactionOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Clear"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 21, call 2 (replace reaction): wherever the step over entries makes Reaction's React with the value in its argument 1, the step on the entries before it made Task's Read (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the replace reaction row). *)
Definition bond_replaceReaction_4_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.replaceReactionOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "React"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 22, call 1 (clear reaction): wherever the step over entries makes Task's Read with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_clearReaction_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.clearReactionOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 22, call 2 (clear reaction): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_clearReaction_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.clearReactionOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 23, call 1 (clear reaction): wherever the step over entries makes Reaction's Look Up with the value in its argument 1, the step on the entries before it made Task's Read (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the clear reaction row). *)
Definition bond_clearReaction_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.clearReactionOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Look Up"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 23, call 2 (clear reaction): wherever the step over entries makes Reaction's Withdraw with the value in its argument 1, the step on the entries before it made Task's Read (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the clear reaction row). *)
Definition bond_clearReaction_4_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.clearReactionOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Withdraw"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 24, call 1 (clear any reaction): wherever the step over entries makes Task's Read with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_clearAnyReaction_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.clearAnyReactionOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 24, call 2 (clear any reaction): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_clearAnyReaction_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.clearAnyReactionOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 25, call 1 (clear any reaction): wherever the step over entries makes Reaction's Clear with the value in its argument 0, the step on the entries before it made Task's Read (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the clear any reaction row). *)
Definition bond_clearAnyReaction_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.clearAnyReactionOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Clear"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 26, call 1 (take): wherever the step over entries makes Task's Read Active with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_take_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.takeOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 26, call 2 (take): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_take_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.takeOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 27, call 1 (take): wherever the step over entries makes Assignment's Assign with the value in its argument 0, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the take row). *)
Definition bond_take_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.takeOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Assign"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 28, call 1 (drop): wherever the step over entries makes Task's Read Active with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_drop_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.dropOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 28, call 2 (drop): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_drop_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.dropOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 29, call 1 (drop): wherever the step over entries makes Assignment's Release with the value in its argument 0, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the drop row). *)
Definition bond_drop_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.dropOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Release"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 30, call 1 (unassign): wherever the step over entries makes Task's Read Active with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_unassign_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.unassignOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 30, call 2 (unassign): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_unassign_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.unassignOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 31, call 1 (unassign): wherever the step over entries makes Assignment's Recall For Task with the value in its argument 0, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the unassign row). *)
Definition bond_unassign_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.unassignOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Recall For Task"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 32, call 1 (reassign): wherever the step over entries makes Task's Read Active with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_reassign_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.reassignOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 32, call 2 (reassign): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_reassign_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.reassignOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 33, call 1 (reassign): wherever the step over entries makes Assignment's Active For with the value in its argument 0, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the reassign row). *)
Definition bond_reassign_5_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.reassignOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Active For"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 33, call 2 (reassign): wherever the step over entries makes Assignment's Reassign For Task with the value in its argument 0, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the reassign row). *)
Definition bond_reassign_5_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.reassignOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Reassign For Task"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 33, call 3 (reassign): wherever the step over entries makes Assignment's Assign with the value in its argument 0, the step on the entries before it made Task's Read Active (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the reassign row). *)
Definition bond_reassign_5_w3 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.reassignOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Assign"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 34, call 1 (complete): wherever the step over entries makes Task's Read with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_complete_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.completeOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 34, call 2 (complete): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_complete_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.completeOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 35, call 1 (complete): wherever the step over entries makes Task's Complete with the value in its argument 0, the step on the entries before it made Task's Read (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the complete row). *)
Definition bond_complete_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.completeOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Complete"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 36, call 1 (reopen task): wherever the step over entries makes Task's Read with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_reopenTask_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.reopenTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 36, call 2 (reopen task): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Task's key need of list id that pairs tasks, Bonds Key 22). *)
Definition bond_reopenTask_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.reopenTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 37, call 1 (reopen task): wherever the step over entries makes Task's Reopen with the value in its argument 0, the step on the entries before it made Task's Read (whose answer holds that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the reopen task row). *)
Definition bond_reopenTask_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.reopenTaskOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Reopen"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

(* Key check 38, call 1 (invite): wherever the step over entries makes Invitation's Initiate with the value in its argument 2, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Invitation's key need of list id that pairs invitations, Bonds Key 22). *)
Definition bond_invite_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.inviteOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Invitation"%string /\ grace.shared_todo_seam.call_action q = "Initiate"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 2 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 38, call 2 (invite): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (Invitation's key need of list id that pairs invitations, Bonds Key 22). *)
Definition bond_invite_4_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.inviteOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 39, call 1 (accept): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7). *)
Definition bond_accept_5_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.acceptOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 40, call 1 (accept and sign up): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7). *)
Definition bond_acceptAndSignUp_7_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.acceptAndSignUpOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 41, call 1 (read list): wherever the step over entries makes task Ordering's Read Order with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the read list row, Bonds Key 21, Key 24). *)
Definition bond_readList_2_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.readListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Read Order"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 41, call 2 (read list): wherever the step over entries makes Task's Read with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (the read list row, Bonds Key 21, Key 24). *)
Definition bond_readList_2_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.readListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 42, call 1 (add agent): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7). *)
Definition bond_addAgent_5_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.addAgentOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 43, call 1 (remove agent): wherever the step over entries makes task Ordering's Read Order with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6). *)
Definition bond_removeAgent_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.removeAgentOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Read Order"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 43, call 2 (remove agent): wherever the step over entries makes list Ordering's Remove Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6). *)
Definition bond_removeAgent_4_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.removeAgentOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 43, call 3 (remove agent): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6). *)
Definition bond_removeAgent_4_w3 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.removeAgentOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 44, call 1 (leave list): wherever the step over entries makes task Ordering's Read Order with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6). *)
Definition bond_leaveList_3_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.leaveListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Read Order"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 44, call 2 (leave list): wherever the step over entries makes list Ordering's Remove Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6). *)
Definition bond_leaveList_3_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.leaveListOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 45, call 1 (remove person): wherever the step over entries makes task Ordering's Read Order with the value in its argument 0, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6). *)
Definition bond_removePerson_4_w1 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.removePersonOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Read Order"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 45, call 2 (remove person): wherever the step over entries makes list Ordering's Remove Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6). *)
Definition bond_removePerson_4_w2 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.removePersonOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Key check 45, call 3 (remove person): wherever the step over entries makes list Ordering's Place Item with the value in its argument 1, the step on the entries before it made List's Read List (asking about that value), its refusal not read as an answer, and the answer it was given does not say the parent is absent (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6). *)
Definition bond_removePerson_4_w3 (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_service.removePersonOverEntries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

(* Not stated, each with why:
   *)
