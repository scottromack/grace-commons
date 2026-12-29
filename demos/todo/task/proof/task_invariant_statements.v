(* Generated from library/atoms/task.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.task_service). Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.task grace.task_seam grace.task_service.
Require Import task_answer_statements.   (* the invariants the answers take as owed *)
Require Import host_laws.

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. *)
Definition put_tasks (rs : list (grace.task.Task)) (w : grace.task_seam.Write) : list (grace.task.Task) :=
  match w with
  | grace.task_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.task.task_taskId o) (grace.task.task_taskId r))) rs
  | grace.task_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.task.task_taskId o) k)) rs
  | _ => rs
  end.
Definition after (r : grace.task_seam.Read) (ws : list grace.task_seam.Write) : grace.task_seam.Read :=
  grace.task_seam.Build_Read (grace.task_seam.read_now r) (grace.task_seam.read_allocatedTaskId r) (List.fold_left put_tasks ws (grace.task_seam.read_tasks r)).

(* Identity 5: The atom MUST NOT reuse a task id. *)
Definition identity_5 (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) : Prop :=
  forall a b : grace.task.Task, In a (grace.task_seam.read_tasks reads) -> In b (grace.task_seam.read_tasks reads) -> grace.task.task_taskId a = grace.task.task_taskId b -> a = b.

(* Invariant 7.1: IF last edit instant DOES NOT EQUAL blank THEN last edit instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_1 (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) : Prop :=
  forall (t : grace.task.Task) (x0 : string), In t (grace.task_seam.read_tasks reads) -> grace.task.task_lastEditedAt t = Some x0 -> hydra.core.lib.ordering.lt (grace.task_seam.runtime_instantKey rt x0) (grace.task_seam.runtime_instantKey rt (grace.task.task_addedAt t)) = false.

(* State 14: A task carrying completion instant MUST stand in done. *)
Definition state_14 (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) : Prop :=
  forall t : grace.task.Task, In t (grace.task_seam.read_tasks reads) -> grace.task.task_completedAt t <> None -> grace.task.task_state t = (grace.task.TaskState_Done tt).

(* Invariant 7.2: IF completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_2 (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) : Prop :=
  forall (t : grace.task.Task) (x0 : string), In t (grace.task_seam.read_tasks reads) -> grace.task.task_completedAt t = Some x0 -> hydra.core.lib.ordering.lt (grace.task_seam.runtime_instantKey rt x0) (grace.task_seam.runtime_instantKey rt (grace.task.task_addedAt t)) = false.

(* Invariant 7.3: IF last edit instant DOES NOT EQUAL blank AND completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE last edit instant. *)
Definition invariant_7_3 (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) : Prop :=
  forall (t : grace.task.Task) (x0 : string) (x1 : string), In t (grace.task_seam.read_tasks reads) -> grace.task.task_lastEditedAt t = Some x0 -> grace.task.task_completedAt t = Some x1 -> hydra.core.lib.ordering.lt (grace.task_seam.runtime_instantKey rt x1) (grace.task_seam.runtime_instantKey rt x0) = false.

(* Identity 5, kept by [Add]: The atom MUST NOT reuse a task id. *)
Definition identity_5_kept_by_add : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string) (out : grace.task_seam.AddOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    grace.task_service.add rt reads listId description note = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.task_seam.addOutcome_writes out)).

(* Identity 5, kept by [Edit]: The atom MUST NOT reuse a task id. *)
Definition identity_5_kept_by_edit : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (out : grace.task_seam.EditOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    grace.task_service.edit rt reads taskId newDescription newNote = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.task_seam.editOutcome_writes out)).

(* Identity 5, kept by [Complete]: The atom MUST NOT reuse a task id. *)
Definition identity_5_kept_by_complete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (out : grace.task_seam.CompleteOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    grace.task_service.complete rt reads taskId completer = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.task_seam.completeOutcome_writes out)).

(* Identity 5, kept by [Reopen]: The atom MUST NOT reuse a task id. *)
Definition identity_5_kept_by_reopen : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.ReopenOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    grace.task_service.reopen rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.task_seam.reopenOutcome_writes out)).

(* Identity 5, kept by [Delete]: The atom MUST NOT reuse a task id. *)
Definition identity_5_kept_by_delete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.DeleteOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    grace.task_service.delete rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.task_seam.deleteOutcome_writes out)).

(* Identity 5, kept by [Restore]: The atom MUST NOT reuse a task id. *)
Definition identity_5_kept_by_restore : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.RestoreOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    grace.task_service.restore rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.task_seam.restoreOutcome_writes out)).

(* Identity 5, kept by [Move]: The atom MUST NOT reuse a task id. *)
Definition identity_5_kept_by_move : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (out : grace.task_seam.MoveOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    grace.task_service.move rt reads taskId listId = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.task_seam.moveOutcome_writes out)).

(* Identity 5, kept by [Delete List Tasks]: The atom MUST NOT reuse a task id. *)
Definition identity_5_kept_by_delete_list_tasks : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (out : grace.task_seam.DeleteListTasksOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    grace.task_service.deleteListTasks rt reads listId = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.task_seam.deleteListTasksOutcome_writes out)).

(* Invariant 6.1, kept by [Add]: Two tasks in one list's active set MUST NOT share a normalized description. *)
Definition invariant_6_1_kept_by_add : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string) (out : grace.task_seam.AddOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    grace.task_service.add rt reads listId description note = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.task_seam.addOutcome_writes out)).

(* Invariant 6.1, kept by [Edit]: Two tasks in one list's active set MUST NOT share a normalized description. *)
Definition invariant_6_1_kept_by_edit : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (out : grace.task_seam.EditOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    grace.task_service.edit rt reads taskId newDescription newNote = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.task_seam.editOutcome_writes out)).

(* Invariant 6.1, kept by [Complete]: Two tasks in one list's active set MUST NOT share a normalized description. *)
Definition invariant_6_1_kept_by_complete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (out : grace.task_seam.CompleteOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    grace.task_service.complete rt reads taskId completer = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.task_seam.completeOutcome_writes out)).

(* Invariant 6.1, kept by [Reopen]: Two tasks in one list's active set MUST NOT share a normalized description. *)
Definition invariant_6_1_kept_by_reopen : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.ReopenOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    grace.task_service.reopen rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.task_seam.reopenOutcome_writes out)).

(* Invariant 6.1, kept by [Delete]: Two tasks in one list's active set MUST NOT share a normalized description. *)
Definition invariant_6_1_kept_by_delete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.DeleteOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    grace.task_service.delete rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.task_seam.deleteOutcome_writes out)).

(* Invariant 6.1, kept by [Restore]: Two tasks in one list's active set MUST NOT share a normalized description. *)
Definition invariant_6_1_kept_by_restore : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.RestoreOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    grace.task_service.restore rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.task_seam.restoreOutcome_writes out)).

(* Invariant 6.1, kept by [Move]: Two tasks in one list's active set MUST NOT share a normalized description. *)
Definition invariant_6_1_kept_by_move : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (out : grace.task_seam.MoveOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    grace.task_service.move rt reads taskId listId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.task_seam.moveOutcome_writes out)).

(* Invariant 6.1, kept by [Delete List Tasks]: Two tasks in one list's active set MUST NOT share a normalized description. *)
Definition invariant_6_1_kept_by_delete_list_tasks : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (out : grace.task_seam.DeleteListTasksOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    grace.task_service.deleteListTasks rt reads listId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.task_seam.deleteListTasksOutcome_writes out)).

(* Invariant 7.1, kept by [Add]: IF last edit instant DOES NOT EQUAL blank THEN last edit instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_1_kept_by_add : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string) (out : grace.task_seam.AddOutcome),
    (* the invariant holds of the read *)
    invariant_7_1 rt reads ->
    grace.task_service.add rt reads listId description note = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_1 rt (after reads (grace.task_seam.addOutcome_writes out)).

(* Invariant 7.1, kept by [Edit]: IF last edit instant DOES NOT EQUAL blank THEN last edit instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_1_kept_by_edit : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (out : grace.task_seam.EditOutcome),
    (* the invariant holds of the read *)
    invariant_7_1 rt reads ->
    (* the host owes it: Execution Contract Logic confinement 24, cited by Term now: the call's reading is no earlier than an instant the read holds that a call stamped as its own reading *)
    host_laws.clock_never_back (fun a b : string => hydra.core.lib.ordering.lt (grace.task_seam.runtime_instantKey rt a) (grace.task_seam.runtime_instantKey rt b)) (grace.task_seam.read_now reads) (fun i : string => exists t : grace.task.Task, In t (grace.task_seam.read_tasks reads) /\ grace.task.task_addedAt t = i) ->
    grace.task_service.edit rt reads taskId newDescription newNote = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_1 rt (after reads (grace.task_seam.editOutcome_writes out)).

(* Invariant 7.1, kept by [Complete]: IF last edit instant DOES NOT EQUAL blank THEN last edit instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_1_kept_by_complete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (out : grace.task_seam.CompleteOutcome),
    (* the invariant holds of the read *)
    invariant_7_1 rt reads ->
    grace.task_service.complete rt reads taskId completer = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_1 rt (after reads (grace.task_seam.completeOutcome_writes out)).

(* Invariant 7.1, kept by [Reopen]: IF last edit instant DOES NOT EQUAL blank THEN last edit instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_1_kept_by_reopen : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.ReopenOutcome),
    (* the invariant holds of the read *)
    invariant_7_1 rt reads ->
    grace.task_service.reopen rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_1 rt (after reads (grace.task_seam.reopenOutcome_writes out)).

(* Invariant 7.1, kept by [Delete]: IF last edit instant DOES NOT EQUAL blank THEN last edit instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_1_kept_by_delete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.DeleteOutcome),
    (* the invariant holds of the read *)
    invariant_7_1 rt reads ->
    grace.task_service.delete rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_1 rt (after reads (grace.task_seam.deleteOutcome_writes out)).

(* Invariant 7.1, kept by [Restore]: IF last edit instant DOES NOT EQUAL blank THEN last edit instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_1_kept_by_restore : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.RestoreOutcome),
    (* the invariant holds of the read *)
    invariant_7_1 rt reads ->
    grace.task_service.restore rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_1 rt (after reads (grace.task_seam.restoreOutcome_writes out)).

(* Invariant 7.1, kept by [Move]: IF last edit instant DOES NOT EQUAL blank THEN last edit instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_1_kept_by_move : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (out : grace.task_seam.MoveOutcome),
    (* the invariant holds of the read *)
    invariant_7_1 rt reads ->
    grace.task_service.move rt reads taskId listId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_1 rt (after reads (grace.task_seam.moveOutcome_writes out)).

(* Invariant 7.1, kept by [Delete List Tasks]: IF last edit instant DOES NOT EQUAL blank THEN last edit instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_1_kept_by_delete_list_tasks : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (out : grace.task_seam.DeleteListTasksOutcome),
    (* the invariant holds of the read *)
    invariant_7_1 rt reads ->
    grace.task_service.deleteListTasks rt reads listId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_1 rt (after reads (grace.task_seam.deleteListTasksOutcome_writes out)).

(* Invariant 7.2, kept by [Add]: IF completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_2_kept_by_add : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string) (out : grace.task_seam.AddOutcome),
    (* the invariant holds of the read *)
    invariant_7_2 rt reads ->
    grace.task_service.add rt reads listId description note = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_2 rt (after reads (grace.task_seam.addOutcome_writes out)).

(* Invariant 7.2, kept by [Edit]: IF completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_2_kept_by_edit : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (out : grace.task_seam.EditOutcome),
    (* the invariant holds of the read *)
    invariant_7_2 rt reads ->
    grace.task_service.edit rt reads taskId newDescription newNote = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_2 rt (after reads (grace.task_seam.editOutcome_writes out)).

(* Invariant 7.2, kept by [Complete]: IF completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_2_kept_by_complete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (out : grace.task_seam.CompleteOutcome),
    (* the invariant holds of the read *)
    invariant_7_2 rt reads ->
    (* the host owes it: Execution Contract Logic confinement 24, cited by Term now: the call's reading is no earlier than an instant the read holds that a call stamped as its own reading *)
    host_laws.clock_never_back (fun a b : string => hydra.core.lib.ordering.lt (grace.task_seam.runtime_instantKey rt a) (grace.task_seam.runtime_instantKey rt b)) (grace.task_seam.read_now reads) (fun i : string => exists t : grace.task.Task, In t (grace.task_seam.read_tasks reads) /\ grace.task.task_addedAt t = i) ->
    grace.task_service.complete rt reads taskId completer = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_2 rt (after reads (grace.task_seam.completeOutcome_writes out)).

(* Invariant 7.2, kept by [Reopen]: IF completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_2_kept_by_reopen : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.ReopenOutcome),
    (* the invariant holds of the read *)
    invariant_7_2 rt reads ->
    grace.task_service.reopen rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_2 rt (after reads (grace.task_seam.reopenOutcome_writes out)).

(* Invariant 7.2, kept by [Delete]: IF completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_2_kept_by_delete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.DeleteOutcome),
    (* the invariant holds of the read *)
    invariant_7_2 rt reads ->
    grace.task_service.delete rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_2 rt (after reads (grace.task_seam.deleteOutcome_writes out)).

(* Invariant 7.2, kept by [Restore]: IF completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_2_kept_by_restore : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.RestoreOutcome),
    (* the invariant holds of the read *)
    invariant_7_2 rt reads ->
    grace.task_service.restore rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_2 rt (after reads (grace.task_seam.restoreOutcome_writes out)).

(* Invariant 7.2, kept by [Move]: IF completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_2_kept_by_move : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (out : grace.task_seam.MoveOutcome),
    (* the invariant holds of the read *)
    invariant_7_2 rt reads ->
    grace.task_service.move rt reads taskId listId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_2 rt (after reads (grace.task_seam.moveOutcome_writes out)).

(* Invariant 7.2, kept by [Delete List Tasks]: IF completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE addition instant. *)
Definition invariant_7_2_kept_by_delete_list_tasks : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (out : grace.task_seam.DeleteListTasksOutcome),
    (* the invariant holds of the read *)
    invariant_7_2 rt reads ->
    grace.task_service.deleteListTasks rt reads listId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_2 rt (after reads (grace.task_seam.deleteListTasksOutcome_writes out)).

(* Invariant 7.3, kept by [Add]: IF last edit instant DOES NOT EQUAL blank AND completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE last edit instant. *)
Definition invariant_7_3_kept_by_add : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string) (out : grace.task_seam.AddOutcome),
    (* the invariant holds of the read *)
    invariant_7_3 rt reads ->
    grace.task_service.add rt reads listId description note = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_3 rt (after reads (grace.task_seam.addOutcome_writes out)).

(* Invariant 7.3, kept by [Edit]: IF last edit instant DOES NOT EQUAL blank AND completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE last edit instant. *)
Definition invariant_7_3_kept_by_edit : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (out : grace.task_seam.EditOutcome),
    (* the invariant holds of the read *)
    invariant_7_3 rt reads ->
    (* State 14 holds of the read too *)
    state_14 rt reads ->
    grace.task_service.edit rt reads taskId newDescription newNote = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_3 rt (after reads (grace.task_seam.editOutcome_writes out)).

(* Invariant 7.3, kept by [Complete]: IF last edit instant DOES NOT EQUAL blank AND completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE last edit instant. *)
Definition invariant_7_3_kept_by_complete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (out : grace.task_seam.CompleteOutcome),
    (* the invariant holds of the read *)
    invariant_7_3 rt reads ->
    (* the host owes it: Execution Contract Logic confinement 24, cited by Term now: the call's reading is no earlier than an instant the read holds that a call stamped as its own reading *)
    host_laws.clock_never_back (fun a b : string => hydra.core.lib.ordering.lt (grace.task_seam.runtime_instantKey rt a) (grace.task_seam.runtime_instantKey rt b)) (grace.task_seam.read_now reads) (fun i : string => exists t : grace.task.Task, In t (grace.task_seam.read_tasks reads) /\ grace.task.task_lastEditedAt t = Some i) ->
    grace.task_service.complete rt reads taskId completer = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_3 rt (after reads (grace.task_seam.completeOutcome_writes out)).

(* Invariant 7.3, kept by [Reopen]: IF last edit instant DOES NOT EQUAL blank AND completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE last edit instant. *)
Definition invariant_7_3_kept_by_reopen : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.ReopenOutcome),
    (* the invariant holds of the read *)
    invariant_7_3 rt reads ->
    grace.task_service.reopen rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_3 rt (after reads (grace.task_seam.reopenOutcome_writes out)).

(* Invariant 7.3, kept by [Delete]: IF last edit instant DOES NOT EQUAL blank AND completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE last edit instant. *)
Definition invariant_7_3_kept_by_delete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.DeleteOutcome),
    (* the invariant holds of the read *)
    invariant_7_3 rt reads ->
    grace.task_service.delete rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_3 rt (after reads (grace.task_seam.deleteOutcome_writes out)).

(* Invariant 7.3, kept by [Restore]: IF last edit instant DOES NOT EQUAL blank AND completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE last edit instant. *)
Definition invariant_7_3_kept_by_restore : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.RestoreOutcome),
    (* the invariant holds of the read *)
    invariant_7_3 rt reads ->
    grace.task_service.restore rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_3 rt (after reads (grace.task_seam.restoreOutcome_writes out)).

(* Invariant 7.3, kept by [Move]: IF last edit instant DOES NOT EQUAL blank AND completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE last edit instant. *)
Definition invariant_7_3_kept_by_move : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (out : grace.task_seam.MoveOutcome),
    (* the invariant holds of the read *)
    invariant_7_3 rt reads ->
    grace.task_service.move rt reads taskId listId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_3 rt (after reads (grace.task_seam.moveOutcome_writes out)).

(* Invariant 7.3, kept by [Delete List Tasks]: IF last edit instant DOES NOT EQUAL blank AND completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT PRECEDE last edit instant. *)
Definition invariant_7_3_kept_by_delete_list_tasks : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (out : grace.task_seam.DeleteListTasksOutcome),
    (* the invariant holds of the read *)
    invariant_7_3 rt reads ->
    grace.task_service.deleteListTasks rt reads listId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_3 rt (after reads (grace.task_seam.deleteListTasksOutcome_writes out)).

(* Invariant 8.2, of [Edit]: A task id MUST NOT change. *)
Definition invariant_8_2_unchanging_edit : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task) (out : grace.task_seam.EditOutcome),
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    grace.task_service.edit rt reads taskId newDescription newNote = inr out ->
    (* every task the call writes carries the addressed one's value of each field *)
    forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.editOutcome_writes out) -> grace.task.task_taskId w = grace.task.task_taskId task.

(* Invariant 8.2, of [Complete]: A task id MUST NOT change. *)
Definition invariant_8_2_unchanging_complete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (before after : list grace.task.Task) (task : grace.task.Task) (out : grace.task_seam.CompleteOutcome),
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    grace.task_service.complete rt reads taskId completer = inr out ->
    (* every task the call writes carries the addressed one's value of each field *)
    forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.completeOutcome_writes out) -> grace.task.task_taskId w = grace.task.task_taskId task.

(* Invariant 8.2, of [Reopen]: A task id MUST NOT change. *)
Definition invariant_8_2_unchanging_reopen : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task) (out : grace.task_seam.ReopenOutcome),
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    grace.task_service.reopen rt reads taskId = inr out ->
    (* every task the call writes carries the addressed one's value of each field *)
    forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.reopenOutcome_writes out) -> grace.task.task_taskId w = grace.task.task_taskId task.

(* Invariant 8.2, of [Delete]: A task id MUST NOT change. *)
Definition invariant_8_2_unchanging_delete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task) (out : grace.task_seam.DeleteOutcome),
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    grace.task_service.delete rt reads taskId = inr out ->
    (* every task the call writes carries the addressed one's value of each field *)
    forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.deleteOutcome_writes out) -> grace.task.task_taskId w = grace.task.task_taskId task.

(* Invariant 8.2, of [Restore]: A task id MUST NOT change. *)
Definition invariant_8_2_unchanging_restore : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task) (out : grace.task_seam.RestoreOutcome),
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    grace.task_service.restore rt reads taskId = inr out ->
    (* every task the call writes carries the addressed one's value of each field *)
    forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.restoreOutcome_writes out) -> grace.task.task_taskId w = grace.task.task_taskId task.

(* Invariant 8.2, of [Move]: A task id MUST NOT change. *)
Definition invariant_8_2_unchanging_move : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (before after : list grace.task.Task) (task : grace.task.Task) (out : grace.task_seam.MoveOutcome),
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    grace.task_service.move rt reads taskId listId = inr out ->
    (* every task the call writes carries the addressed one's value of each field *)
    forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.moveOutcome_writes out) -> grace.task.task_taskId w = grace.task.task_taskId task.

(* State 14, kept by [Add]: A task carrying completion instant MUST stand in done. *)
Definition state_14_kept_by_add : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string) (out : grace.task_seam.AddOutcome),
    (* the invariant holds of the read *)
    state_14 rt reads ->
    grace.task_service.add rt reads listId description note = inr out ->
    (* it holds of the read after the call's writes *)
    state_14 rt (after reads (grace.task_seam.addOutcome_writes out)).

(* State 14, kept by [Edit]: A task carrying completion instant MUST stand in done. *)
Definition state_14_kept_by_edit : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (out : grace.task_seam.EditOutcome),
    (* the invariant holds of the read *)
    state_14 rt reads ->
    grace.task_service.edit rt reads taskId newDescription newNote = inr out ->
    (* it holds of the read after the call's writes *)
    state_14 rt (after reads (grace.task_seam.editOutcome_writes out)).

(* State 14, kept by [Complete]: A task carrying completion instant MUST stand in done. *)
Definition state_14_kept_by_complete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (out : grace.task_seam.CompleteOutcome),
    (* the invariant holds of the read *)
    state_14 rt reads ->
    grace.task_service.complete rt reads taskId completer = inr out ->
    (* it holds of the read after the call's writes *)
    state_14 rt (after reads (grace.task_seam.completeOutcome_writes out)).

(* State 14, kept by [Reopen]: A task carrying completion instant MUST stand in done. *)
Definition state_14_kept_by_reopen : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.ReopenOutcome),
    (* the invariant holds of the read *)
    state_14 rt reads ->
    grace.task_service.reopen rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    state_14 rt (after reads (grace.task_seam.reopenOutcome_writes out)).

(* State 14, kept by [Delete]: A task carrying completion instant MUST stand in done. *)
Definition state_14_kept_by_delete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.DeleteOutcome),
    (* the invariant holds of the read *)
    state_14 rt reads ->
    grace.task_service.delete rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    state_14 rt (after reads (grace.task_seam.deleteOutcome_writes out)).

(* State 14, kept by [Restore]: A task carrying completion instant MUST stand in done. *)
Definition state_14_kept_by_restore : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (out : grace.task_seam.RestoreOutcome),
    (* the invariant holds of the read *)
    state_14 rt reads ->
    grace.task_service.restore rt reads taskId = inr out ->
    (* it holds of the read after the call's writes *)
    state_14 rt (after reads (grace.task_seam.restoreOutcome_writes out)).

(* State 14, kept by [Move]: A task carrying completion instant MUST stand in done. *)
Definition state_14_kept_by_move : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (out : grace.task_seam.MoveOutcome),
    (* the invariant holds of the read *)
    state_14 rt reads ->
    grace.task_service.move rt reads taskId listId = inr out ->
    (* it holds of the read after the call's writes *)
    state_14 rt (after reads (grace.task_seam.moveOutcome_writes out)).

(* State 14, kept by [Delete List Tasks]: A task carrying completion instant MUST stand in done. *)
Definition state_14_kept_by_delete_list_tasks : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (out : grace.task_seam.DeleteListTasksOutcome),
    (* the invariant holds of the read *)
    state_14 rt reads ->
    grace.task_service.deleteListTasks rt reads listId = inr out ->
    (* it holds of the read after the call's writes *)
    state_14 rt (after reads (grace.task_seam.deleteListTasksOutcome_writes out)).
