(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_twins runner_form.

Definition twin_bond_renameList_3_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.renameList_3_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "List"%string /\ grace.shared_todo_seam.call_action q = "Rename List"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_renameList_3_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.renameList_3_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "List"%string /\ grace.shared_todo_seam.call_action q = "Rename List"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_renameList_3_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.renameList_3_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_renameList_3_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.renameList_3_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_addTask_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.addTask_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Add"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_addTask_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.addTask_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Add"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_addTask_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.addTask_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_addTask_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.addTask_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_addTask_2_w3_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.addTask_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_addTask_2_w3_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.addTask_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_editTask_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.editTask_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_editTask_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.editTask_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_editTask_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.editTask_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_editTask_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.editTask_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_editTask_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.editTask_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Edit"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_editTask_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.editTask_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Edit"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveTask_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveTask_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_moveTask_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveTask_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_moveTask_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveTask_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Move Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_moveTask_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveTask_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Move Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_moveTask_2_w3_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveTask_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_moveTask_2_w3_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveTask_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_moveTask_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveTask_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Move Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveTask_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveTask_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Move Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_deleteTask_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.deleteTask_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_deleteTask_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.deleteTask_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_deleteTask_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.deleteTask_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_deleteTask_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.deleteTask_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_deleteTask_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.deleteTask_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Delete"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_deleteTask_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.deleteTask_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Delete"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_restoreTask_3_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.restoreTask_3_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_restoreTask_3_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.restoreTask_3_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_restoreTask_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.restoreTask_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Task"%string)
    (fun ky a => hydra.core.lib.logic.not (grace.shared_todo_seam.runtime_same rt (grace.shared_todo_seam.runtime_field rt "listId"%string a) ky) = true).

Definition twin_bond_restoreTask_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.restoreTask_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Task"%string)
    (fun ky a => hydra.core.lib.logic.not (grace.shared_todo_seam.runtime_same rt (grace.shared_todo_seam.runtime_field rt "listId"%string a) ky) = true).

Definition twin_bond_moveToList_3_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_3_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_moveToList_3_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_3_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_moveToList_3_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_3_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_moveToList_3_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_3_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_moveToList_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Move"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_moveToList_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Move"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_moveToList_4_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_moveToList_4_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_moveToList_6_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Move"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Move"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w3_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w3_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w4_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Active For"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w4_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Active For"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w5_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Recall For Task"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w5_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Recall For Task"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w6_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Count"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w6_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Count"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w7_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Look Up"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w7_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Look Up"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w8_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Clear"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_moveToList_6_w8_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.moveToList_6_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Clear"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_setDueDate_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.setDueDate_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_setDueDate_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.setDueDate_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_setDueDate_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.setDueDate_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_setDueDate_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.setDueDate_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_setDueDate_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.setDueDate_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Due Date"%string /\ grace.shared_todo_seam.call_action q = "Set"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_setDueDate_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.setDueDate_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Due Date"%string /\ grace.shared_todo_seam.call_action q = "Set"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_clearDueDate_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearDueDate_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_clearDueDate_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearDueDate_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_clearDueDate_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearDueDate_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_clearDueDate_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearDueDate_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_clearDueDate_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearDueDate_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Due Date"%string /\ grace.shared_todo_seam.call_action q = "Clear"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_clearDueDate_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearDueDate_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Due Date"%string /\ grace.shared_todo_seam.call_action q = "Clear"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_setReaction_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.setReaction_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_setReaction_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.setReaction_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_setReaction_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.setReaction_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_setReaction_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.setReaction_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_setReaction_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.setReaction_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "React"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_setReaction_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.setReaction_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "React"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_replaceReaction_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.replaceReaction_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_replaceReaction_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.replaceReaction_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_replaceReaction_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.replaceReaction_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_replaceReaction_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.replaceReaction_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_replaceReaction_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.replaceReaction_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Clear"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_replaceReaction_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.replaceReaction_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Clear"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_replaceReaction_4_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.replaceReaction_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "React"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_replaceReaction_4_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.replaceReaction_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "React"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_clearReaction_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearReaction_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_clearReaction_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearReaction_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_clearReaction_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearReaction_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_clearReaction_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearReaction_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_clearReaction_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearReaction_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Look Up"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_clearReaction_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearReaction_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Look Up"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_clearReaction_4_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearReaction_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Withdraw"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_clearReaction_4_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearReaction_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Withdraw"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_clearAnyReaction_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearAnyReaction_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_clearAnyReaction_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearAnyReaction_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_clearAnyReaction_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearAnyReaction_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_clearAnyReaction_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearAnyReaction_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_clearAnyReaction_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearAnyReaction_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Clear"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_clearAnyReaction_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.clearAnyReaction_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Reaction"%string /\ grace.shared_todo_seam.call_action q = "Clear"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_take_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.take_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_take_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.take_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_take_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.take_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_take_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.take_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_take_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.take_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Assign"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_take_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.take_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Assign"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_drop_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.drop_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_drop_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.drop_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_drop_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.drop_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_drop_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.drop_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_drop_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.drop_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Release"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_drop_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.drop_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Release"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_unassign_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.unassign_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_unassign_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.unassign_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_unassign_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.unassign_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_unassign_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.unassign_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_unassign_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.unassign_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Recall For Task"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_unassign_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.unassign_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Recall For Task"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_reassign_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reassign_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_reassign_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reassign_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read Active"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_reassign_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reassign_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_reassign_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reassign_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_reassign_5_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reassign_5_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Active For"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_reassign_5_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reassign_5_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Active For"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_reassign_5_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reassign_5_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Reassign For Task"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_reassign_5_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reassign_5_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Reassign For Task"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_reassign_5_w3_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reassign_5_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Assign"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_reassign_5_w3_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reassign_5_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Assignment"%string /\ grace.shared_todo_seam.call_action q = "Assign"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read Active"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_complete_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.complete_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_complete_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.complete_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_complete_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.complete_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_complete_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.complete_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_complete_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.complete_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Complete"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_complete_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.complete_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Complete"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_reopenTask_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reopenTask_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_reopenTask_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reopenTask_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_reopenTask_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reopenTask_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_reopenTask_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reopenTask_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_reopenTask_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reopenTask_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Reopen"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_reopenTask_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.reopenTask_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Reopen"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "Task"%string /\ grace.shared_todo_seam.call_action ck = "Read"%string)
    (fun ky a => grace.shared_todo_seam.runtime_isAbsent rt (grace.shared_todo_seam.runtime_find rt "taskId"%string a ky) = true).

Definition twin_bond_invite_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.invite_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Invitation"%string /\ grace.shared_todo_seam.call_action q = "Initiate"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 2 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_invite_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.invite_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Invitation"%string /\ grace.shared_todo_seam.call_action q = "Initiate"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 2 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_invite_4_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.invite_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_invite_4_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.invite_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_accept_5_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.accept_5_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_accept_5_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.accept_5_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_acceptAndSignUp_7_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.acceptAndSignUp_7_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_acceptAndSignUp_7_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.acceptAndSignUp_7_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_readList_2_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.readList_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Read Order"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_readList_2_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.readList_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Read Order"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_readList_2_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.readList_2_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_readList_2_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.readList_2_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "Task"%string /\ grace.shared_todo_seam.call_action q = "Read"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_addAgent_5_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.addAgent_5_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_addAgent_5_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.addAgent_5_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_removeAgent_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.removeAgent_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Read Order"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_removeAgent_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.removeAgent_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Read Order"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_removeAgent_4_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.removeAgent_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_removeAgent_4_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.removeAgent_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_removeAgent_4_w3_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.removeAgent_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_removeAgent_4_w3_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.removeAgent_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_leaveList_3_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.leaveList_3_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Read Order"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_leaveList_3_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.leaveList_3_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Read Order"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_leaveList_3_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.leaveList_3_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_leaveList_3_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.leaveList_3_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_removePerson_4_w1_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.removePerson_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Read Order"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_removePerson_4_w1_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.removePerson_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "task Ordering"%string /\ grace.shared_todo_seam.call_action q = "Read Order"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 0 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_removePerson_4_w2_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.removePerson_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_removePerson_4_w2_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.removePerson_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Remove Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_removePerson_4_w3_dropped (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.removePerson_4_dropped_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

Definition twin_bond_removePerson_4_w3_ahead (rt : grace.shared_todo_seam.Runtime) : Prop :=
  bond_in_step (grace.shared_todo_seam.Value * grace.shared_todo_seam.Value * grace.shared_todo_seam.Value)
    (fun g d => let '(input, session, injected) := g in grace.shared_todo_twins.removePerson_4_ahead_entries rt input session injected d)
    (fun q ky => grace.shared_todo_seam.call_atom q = "list Ordering"%string /\ grace.shared_todo_seam.call_action q = "Place Item"%string /\ List.nth_error (grace.shared_todo_seam.call_args q) 1 = Some ky)
    (fun ck ky => grace.shared_todo_seam.call_atom ck = "List"%string /\ grace.shared_todo_seam.call_action ck = "Read List"%string /\ List.nth_error (grace.shared_todo_seam.call_args ck) 0 = Some ky)
    (fun _ a => grace.shared_todo_seam.runtime_tagOf rt a = "none"%string).

