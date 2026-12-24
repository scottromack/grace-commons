(* Generated from library/atoms/task.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.task_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.task grace.task_seam grace.task_service.

(* Operation 35: IF the task id is malformed THEN [Edit] MUST answer not-known (Execution Contract Input 1). *)
Definition operation_35 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string),
    (* Operation 35: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = true ->
    grace.task_service.edit rt reads taskId newDescription newNote = inl (grace.task_seam.EditRejection_NotKnown tt).

(* Operation 36: IF the task id is malformed THEN [Complete] MUST answer not-known (Execution Contract Input 1). *)
Definition operation_36 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string),
    (* not Operation 42: the completer EQUALS blank *)
    grace.task_seam.runtime_isBlank rt completer = false ->
    (* not Operation 43: the completer is malformed *)
    grace.task_seam.runtime_isMalformed rt completer = false ->
    (* Operation 36: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = true ->
    grace.task_service.complete rt reads taskId completer = inl (grace.task_seam.CompleteRejection_NotKnown tt).

(* Operation 37: IF the task id is malformed THEN [Delete] MUST answer not-known (Execution Contract Input 1). *)
Definition operation_37 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string),
    (* Operation 37: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = true ->
    grace.task_service.delete rt reads taskId = inl (grace.task_seam.DeleteRejection_NotKnown tt).

(* Operation 62: IF the task id is malformed THEN [Reopen] MUST answer not-known (Execution Contract Input 1). *)
Definition operation_62 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string),
    (* Operation 62: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = true ->
    grace.task_service.reopen rt reads taskId = inl (grace.task_seam.ReopenRejection_NotKnown tt).

(* Operation 69: IF the task id is malformed THEN [Restore] MUST answer not-known (Execution Contract Input 1). *)
Definition operation_69 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string),
    (* Operation 69: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = true ->
    grace.task_service.restore rt reads taskId = inl (grace.task_seam.RestoreRejection_NotKnown tt).

(* Operation 86: IF the task id is malformed THEN [Move] MUST answer not-known (Execution Contract Input 1). *)
Definition operation_86 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string),
    (* Operation 86: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = true ->
    grace.task_service.move rt reads taskId listId = inl (grace.task_seam.MoveRejection_NotKnown tt).

(* Operation 39: IF the list id EQUALS blank THEN [Add] MUST answer invalid-list-id. *)
Definition operation_39 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* Operation 39: the list id EQUALS blank *)
    grace.task_seam.runtime_isBlank rt listId = true ->
    grace.task_service.add rt reads listId description note = inl (grace.task_seam.AddRejection_InvalidListId tt).

(* Operation 40: IF the list id is malformed THEN [Add] MUST answer invalid-list-id (Execution Contract Input 1). *)
Definition operation_40 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* Operation 40: the list id is malformed *)
    grace.task_seam.runtime_isMalformed rt listId = true ->
    grace.task_service.add rt reads listId description note = inl (grace.task_seam.AddRejection_InvalidListId tt).

(* Operation 78: IF the normalized note EXCEEDS the note cap THEN [Add] MUST answer invalid-note (Execution Contract Input 2). *)
Definition operation_78 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* not Operation 39: the list id EQUALS blank *)
    grace.task_seam.runtime_isBlank rt listId = false ->
    (* not Operation 40: the list id is malformed *)
    grace.task_seam.runtime_isMalformed rt listId = false ->
    (* not Description 4: the normalized description EQUALS blank *)
    grace.task_seam.runtime_isBlank rt (grace.task_seam.runtime_normalize rt description) = false ->
    (* not Description 5: the normalized description EXCEEDS the description cap *)
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt description)) <= (grace.task_seam.runtime_descriptionCap rt))%Z ->
    (* not Description 9: the description is malformed *)
    grace.task_seam.runtime_isMalformed rt description = false ->
    (* Operation 78: the normalized note EXCEEDS the note cap *)
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt note)) > (grace.task_seam.runtime_noteCap rt))%Z ->
    grace.task_service.add rt reads listId description note = inl (grace.task_seam.AddRejection_InvalidNote tt).

(* Operation 79: IF the note is malformed THEN [Add] MUST answer invalid-note (Execution Contract Input 1). *)
Definition operation_79 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* not Operation 39: the list id EQUALS blank *)
    grace.task_seam.runtime_isBlank rt listId = false ->
    (* not Operation 40: the list id is malformed *)
    grace.task_seam.runtime_isMalformed rt listId = false ->
    (* not Description 4: the normalized description EQUALS blank *)
    grace.task_seam.runtime_isBlank rt (grace.task_seam.runtime_normalize rt description) = false ->
    (* not Description 5: the normalized description EXCEEDS the description cap *)
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt description)) <= (grace.task_seam.runtime_descriptionCap rt))%Z ->
    (* not Description 9: the description is malformed *)
    grace.task_seam.runtime_isMalformed rt description = false ->
    (* Operation 79: the note is malformed *)
    grace.task_seam.runtime_isMalformed rt note = true ->
    grace.task_service.add rt reads listId description note = inl (grace.task_seam.AddRejection_InvalidNote tt).

(* Operation 7: IF no task EXISTS for the task id OR the task is removed THEN [Edit] MUST answer not-known. *)
Definition operation_7 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string),
    (* Operation 7: no task EXISTS for the task id OR the task is removed *)
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) (grace.task_seam.read_tasks reads) ->
    grace.task_service.edit rt reads taskId newDescription newNote = inl (grace.task_seam.EditRejection_NotKnown tt).

(* Operation 7: IF no task EXISTS for the task id OR the task is removed THEN [Edit] MUST answer not-known. *)
Definition operation_7_found : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* Operation 7, the task found: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task <> None ->
    grace.task_service.edit rt reads taskId newDescription newNote = inl (grace.task_seam.EditRejection_NotKnown tt).

(* Operation 8: IF the task state EQUALS done THEN [Edit] MUST answer not-editable. *)
Definition operation_8 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 35: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 7: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    (* Operation 8: the task state EQUALS done *)
    grace.task.task_state task = (grace.task.TaskState_Done tt) ->
    grace.task_service.edit rt reads taskId newDescription newNote = inl (grace.task_seam.EditRejection_NotEditable tt).

(* Operation 9: IF the task state EQUALS pending AND the normalized new description matches another task in the active set of the task's list THEN [Edit] MUST answer duplicate-active (Execution Contract Refusal 1). *)
Definition operation_9 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 35: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 7: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    (* not Operation 8: the task state EQUALS done *)
    grace.task.task_state task <> (grace.task.TaskState_Done tt) ->
    (* not Operation 32: the task state EQUALS pending AND the normalized new description DOES NOT EQUAL the task's description AND the normalized new description EQUALS blank *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (grace.task_seam.runtime_normalize rt newDescription) <> grace.task.task_description task /\ grace.task_seam.runtime_isBlank rt (grace.task_seam.runtime_normalize rt newDescription) = true) ->
    (* not Operation 33: the task state EQUALS pending AND the normalized new description EXCEEDS the description cap *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt newDescription)) > (grace.task_seam.runtime_descriptionCap rt))%Z) ->
    (* not Operation 34: the task state EQUALS pending AND the new description is malformed *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ grace.task_seam.runtime_isMalformed rt newDescription = true) ->
    (* not Operation 81: the task state EQUALS pending AND the normalized new note EXCEEDS the note cap *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt newNote)) > (grace.task_seam.runtime_noteCap rt))%Z) ->
    (* not Operation 82: the task state EQUALS pending AND the new note is malformed *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ grace.task_seam.runtime_isMalformed rt newNote = true) ->
    (* Operation 9: the task state EQUALS pending AND the normalized new description matches another task in the active set of the task's list *)
    grace.task.task_state task = (grace.task.TaskState_Pending tt) ->
    (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task.task_taskId o <> grace.task.task_taskId task /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt newDescription) = grace.task_seam.runtime_normalize rt (grace.task.task_description o)) ->
    grace.task_service.edit rt reads taskId newDescription newNote = inl (grace.task_seam.EditRejection_DuplicateActive tt).

(* Operation 32: IF the task state EQUALS pending AND the normalized new description DOES NOT EQUAL the task's description AND the normalized new description EQUALS blank THEN [Edit] MUST answer invalid-description. *)
Definition operation_32 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 35: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 7: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    (* not Operation 8: the task state EQUALS done *)
    grace.task.task_state task <> (grace.task.TaskState_Done tt) ->
    (* Operation 32: the task state EQUALS pending AND the normalized new description DOES NOT EQUAL the task's description AND the normalized new description EQUALS blank *)
    grace.task.task_state task = (grace.task.TaskState_Pending tt) ->
    (grace.task_seam.runtime_normalize rt newDescription) <> grace.task.task_description task ->
    grace.task_seam.runtime_isBlank rt (grace.task_seam.runtime_normalize rt newDescription) = true ->
    grace.task_service.edit rt reads taskId newDescription newNote = inl (grace.task_seam.EditRejection_InvalidDescription tt).

(* Operation 33: IF the task state EQUALS pending AND the normalized new description EXCEEDS the description cap THEN [Edit] MUST answer invalid-description (Execution Contract Input 2, Execution Contract Refusal 1). *)
Definition operation_33 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 35: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 7: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    (* not Operation 8: the task state EQUALS done *)
    grace.task.task_state task <> (grace.task.TaskState_Done tt) ->
    (* Operation 33: the task state EQUALS pending AND the normalized new description EXCEEDS the description cap *)
    grace.task.task_state task = (grace.task.TaskState_Pending tt) ->
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt newDescription)) > (grace.task_seam.runtime_descriptionCap rt))%Z ->
    grace.task_service.edit rt reads taskId newDescription newNote = inl (grace.task_seam.EditRejection_InvalidDescription tt).

(* Operation 34: IF the task state EQUALS pending AND the new description is malformed THEN [Edit] MUST answer invalid-description (Execution Contract Input 1). *)
Definition operation_34 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 35: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 7: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    (* not Operation 8: the task state EQUALS done *)
    grace.task.task_state task <> (grace.task.TaskState_Done tt) ->
    (* Operation 34: the task state EQUALS pending AND the new description is malformed *)
    grace.task.task_state task = (grace.task.TaskState_Pending tt) ->
    grace.task_seam.runtime_isMalformed rt newDescription = true ->
    grace.task_service.edit rt reads taskId newDescription newNote = inl (grace.task_seam.EditRejection_InvalidDescription tt).

(* Operation 81: IF the task state EQUALS pending AND the normalized new note EXCEEDS the note cap THEN [Edit] MUST answer invalid-note (Execution Contract Input 2, Execution Contract Refusal 1). *)
Definition operation_81 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 35: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 7: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    (* not Operation 8: the task state EQUALS done *)
    grace.task.task_state task <> (grace.task.TaskState_Done tt) ->
    (* not Operation 32: the task state EQUALS pending AND the normalized new description DOES NOT EQUAL the task's description AND the normalized new description EQUALS blank *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (grace.task_seam.runtime_normalize rt newDescription) <> grace.task.task_description task /\ grace.task_seam.runtime_isBlank rt (grace.task_seam.runtime_normalize rt newDescription) = true) ->
    (* not Operation 33: the task state EQUALS pending AND the normalized new description EXCEEDS the description cap *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt newDescription)) > (grace.task_seam.runtime_descriptionCap rt))%Z) ->
    (* not Operation 34: the task state EQUALS pending AND the new description is malformed *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ grace.task_seam.runtime_isMalformed rt newDescription = true) ->
    (* Operation 81: the task state EQUALS pending AND the normalized new note EXCEEDS the note cap *)
    grace.task.task_state task = (grace.task.TaskState_Pending tt) ->
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt newNote)) > (grace.task_seam.runtime_noteCap rt))%Z ->
    grace.task_service.edit rt reads taskId newDescription newNote = inl (grace.task_seam.EditRejection_InvalidNote tt).

(* Operation 82: IF the task state EQUALS pending AND the new note is malformed THEN [Edit] MUST answer invalid-note (Execution Contract Input 1). *)
Definition operation_82 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 35: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 7: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    (* not Operation 8: the task state EQUALS done *)
    grace.task.task_state task <> (grace.task.TaskState_Done tt) ->
    (* not Operation 32: the task state EQUALS pending AND the normalized new description DOES NOT EQUAL the task's description AND the normalized new description EQUALS blank *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (grace.task_seam.runtime_normalize rt newDescription) <> grace.task.task_description task /\ grace.task_seam.runtime_isBlank rt (grace.task_seam.runtime_normalize rt newDescription) = true) ->
    (* not Operation 33: the task state EQUALS pending AND the normalized new description EXCEEDS the description cap *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt newDescription)) > (grace.task_seam.runtime_descriptionCap rt))%Z) ->
    (* not Operation 34: the task state EQUALS pending AND the new description is malformed *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ grace.task_seam.runtime_isMalformed rt newDescription = true) ->
    (* Operation 82: the task state EQUALS pending AND the new note is malformed *)
    grace.task.task_state task = (grace.task.TaskState_Pending tt) ->
    grace.task_seam.runtime_isMalformed rt newNote = true ->
    grace.task_service.edit rt reads taskId newDescription newNote = inl (grace.task_seam.EditRejection_InvalidNote tt).

(* Operation 15: IF no task EXISTS for the task id OR the task is removed THEN [Complete] MUST answer not-known. *)
Definition operation_15 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string),
    (* not Operation 42: the completer EQUALS blank *)
    grace.task_seam.runtime_isBlank rt completer = false ->
    (* not Operation 43: the completer is malformed *)
    grace.task_seam.runtime_isMalformed rt completer = false ->
    (* Operation 15: no task EXISTS for the task id OR the task is removed *)
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) (grace.task_seam.read_tasks reads) ->
    grace.task_service.complete rt reads taskId completer = inl (grace.task_seam.CompleteRejection_NotKnown tt).

(* Operation 15: IF no task EXISTS for the task id OR the task is removed THEN [Complete] MUST answer not-known. *)
Definition operation_15_found : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 42: the completer EQUALS blank *)
    grace.task_seam.runtime_isBlank rt completer = false ->
    (* not Operation 43: the completer is malformed *)
    grace.task_seam.runtime_isMalformed rt completer = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* Operation 15, the task found: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task <> None ->
    grace.task_service.complete rt reads taskId completer = inl (grace.task_seam.CompleteRejection_NotKnown tt).

(* Operation 16: IF the task state EQUALS done THEN [Complete] MUST answer not-pending. *)
Definition operation_16 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 42: the completer EQUALS blank *)
    grace.task_seam.runtime_isBlank rt completer = false ->
    (* not Operation 43: the completer is malformed *)
    grace.task_seam.runtime_isMalformed rt completer = false ->
    (* not Operation 36: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 15: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    (* Operation 16: the task state EQUALS done *)
    grace.task.task_state task = (grace.task.TaskState_Done tt) ->
    grace.task_service.complete rt reads taskId completer = inl (grace.task_seam.CompleteRejection_NotPending tt).

(* Operation 42: IF the completer EQUALS blank THEN [Complete] MUST answer invalid-completer. *)
Definition operation_42 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string),
    (* Operation 42: the completer EQUALS blank *)
    grace.task_seam.runtime_isBlank rt completer = true ->
    grace.task_service.complete rt reads taskId completer = inl (grace.task_seam.CompleteRejection_InvalidCompleter tt).

(* Operation 43: IF the completer is malformed THEN [Complete] MUST answer invalid-completer (Execution Contract Input 1). *)
Definition operation_43 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string),
    (* Operation 43: the completer is malformed *)
    grace.task_seam.runtime_isMalformed rt completer = true ->
    grace.task_service.complete rt reads taskId completer = inl (grace.task_seam.CompleteRejection_InvalidCompleter tt).

(* Operation 61: IF no task EXISTS for the task id OR the task is removed THEN [Reopen] MUST answer not-known. *)
Definition operation_61 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string),
    (* Operation 61: no task EXISTS for the task id OR the task is removed *)
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) (grace.task_seam.read_tasks reads) ->
    grace.task_service.reopen rt reads taskId = inl (grace.task_seam.ReopenRejection_NotKnown tt).

(* Operation 61: IF no task EXISTS for the task id OR the task is removed THEN [Reopen] MUST answer not-known. *)
Definition operation_61_found : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* Operation 61, the task found: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task <> None ->
    grace.task_service.reopen rt reads taskId = inl (grace.task_seam.ReopenRejection_NotKnown tt).

(* Operation 63: IF the task state EQUALS pending THEN [Reopen] MUST answer not-done. *)
Definition operation_63 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 62: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 61: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    (* Operation 63: the task state EQUALS pending *)
    grace.task.task_state task = (grace.task.TaskState_Pending tt) ->
    grace.task_service.reopen rt reads taskId = inl (grace.task_seam.ReopenRejection_NotDone tt).

(* Operation 64: IF the task state EQUALS done AND the task's description matches a task in the active set of the task's list THEN [Reopen] MUST answer duplicate-active. *)
Definition operation_64 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 62: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 61: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    (* not Operation 63: the task state EQUALS pending *)
    grace.task.task_state task <> (grace.task.TaskState_Pending tt) ->
    (* Operation 64: the task state EQUALS done AND the task's description matches a task in the active set of the task's list *)
    grace.task.task_state task = (grace.task.TaskState_Done tt) ->
    (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o)) ->
    grace.task_service.reopen rt reads taskId = inl (grace.task_seam.ReopenRejection_DuplicateActive tt).

(* Operation 18: IF no task EXISTS for the task id OR the task is removed THEN [Delete] MUST answer not-known. *)
Definition operation_18 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string),
    (* Operation 18: no task EXISTS for the task id OR the task is removed *)
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) (grace.task_seam.read_tasks reads) ->
    grace.task_service.delete rt reads taskId = inl (grace.task_seam.DeleteRejection_NotKnown tt).

(* Operation 18: IF no task EXISTS for the task id OR the task is removed THEN [Delete] MUST answer not-known. *)
Definition operation_18_found : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* Operation 18, the task found: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task <> None ->
    grace.task_service.delete rt reads taskId = inl (grace.task_seam.DeleteRejection_NotKnown tt).

(* Operation 70: IF no task EXISTS for the task id THEN [Restore] MUST answer not-known. *)
Definition operation_70 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string),
    (* Operation 70: no task EXISTS for the task id *)
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) (grace.task_seam.read_tasks reads) ->
    grace.task_service.restore rt reads taskId = inl (grace.task_seam.RestoreRejection_NotKnown tt).

(* Operation 71: IF the task's removal instant EQUALS blank THEN [Restore] MUST answer not-removed. *)
Definition operation_71 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 69: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* Operation 71: the task's removal instant EQUALS blank *)
    grace.task.task_removedAt task = None ->
    grace.task_service.restore rt reads taskId = inl (grace.task_seam.RestoreRejection_NotRemoved tt).

(* Operation 72: IF the task is removed AND the task state EQUALS pending AND the task's description matches a task in the active set of the task's list THEN [Restore] MUST answer duplicate-active. *)
Definition operation_72 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 69: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 71: the task's removal instant EQUALS blank *)
    grace.task.task_removedAt task <> None ->
    (* Operation 72: the task is removed AND the task state EQUALS pending AND the task's description matches a task in the active set of the task's list *)
    grace.task.task_removedAt task <> None ->
    grace.task.task_state task = (grace.task.TaskState_Pending tt) ->
    (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o)) ->
    grace.task_service.restore rt reads taskId = inl (grace.task_seam.RestoreRejection_DuplicateActive tt).

(* Operation 87: IF no task EXISTS for the task id OR the task is removed THEN [Move] MUST answer not-known. *)
Definition operation_87 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string),
    (* Operation 87: no task EXISTS for the task id OR the task is removed *)
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) (grace.task_seam.read_tasks reads) ->
    grace.task_service.move rt reads taskId listId = inl (grace.task_seam.MoveRejection_NotKnown tt).

(* Operation 87: IF no task EXISTS for the task id OR the task is removed THEN [Move] MUST answer not-known. *)
Definition operation_87_found : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* Operation 87, the task found: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task <> None ->
    grace.task_service.move rt reads taskId listId = inl (grace.task_seam.MoveRejection_NotKnown tt).

(* Operation 88: IF the list id EQUALS blank THEN [Move] MUST answer invalid-list-id. *)
Definition operation_88 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 86: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 87: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    (* Operation 88: the list id EQUALS blank *)
    grace.task_seam.runtime_isBlank rt listId = true ->
    grace.task_service.move rt reads taskId listId = inl (grace.task_seam.MoveRejection_InvalidListId tt).

(* Operation 89: IF the list id is malformed THEN [Move] MUST answer invalid-list-id (Execution Contract Input 1). *)
Definition operation_89 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 86: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 87: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    (* Operation 89: the list id is malformed *)
    grace.task_seam.runtime_isMalformed rt listId = true ->
    grace.task_service.move rt reads taskId listId = inl (grace.task_seam.MoveRejection_InvalidListId tt).

(* Operation 90: IF the task state EQUALS pending AND the task's description matches another task in the active set of the list id the call carries THEN [Move] MUST answer duplicate-active. *)
Definition operation_90 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 86: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 87: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    (* not Operation 88: the list id EQUALS blank *)
    grace.task_seam.runtime_isBlank rt listId = false ->
    (* not Operation 89: the list id is malformed *)
    grace.task_seam.runtime_isMalformed rt listId = false ->
    (* Operation 90: the task state EQUALS pending AND the task's description matches another task in the active set of the list id the call carries *)
    grace.task.task_state task = (grace.task.TaskState_Pending tt) ->
    (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task.task_taskId o <> grace.task.task_taskId task /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o)) ->
    grace.task_service.move rt reads taskId listId = inl (grace.task_seam.MoveRejection_DuplicateActive tt).

(* Operation 54: IF no task EXISTS for the task id THEN [Read Task] MUST answer not-known. *)
Definition operation_54 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string),
    (* Operation 54: no task EXISTS for the task id *)
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) (grace.task_seam.read_tasks reads) ->
    grace.task_service.readTask rt reads taskId = inl (grace.task_seam.ReadTaskRejection_NotKnown tt).

(* Operation 58: IF the task id is malformed THEN [Read Task] MUST answer not-known (Execution Contract Query 5). *)
Definition operation_58 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string),
    (* Operation 58: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = true ->
    grace.task_service.readTask rt reads taskId = inl (grace.task_seam.ReadTaskRejection_NotKnown tt).

(* Description 4: IF the normalized description EQUALS blank THEN [Add] MUST answer invalid-description. *)
Definition description_4 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* not Operation 39: the list id EQUALS blank *)
    grace.task_seam.runtime_isBlank rt listId = false ->
    (* not Operation 40: the list id is malformed *)
    grace.task_seam.runtime_isMalformed rt listId = false ->
    (* Description 4: the normalized description EQUALS blank *)
    grace.task_seam.runtime_isBlank rt (grace.task_seam.runtime_normalize rt description) = true ->
    grace.task_service.add rt reads listId description note = inl (grace.task_seam.AddRejection_InvalidDescription tt).

(* Description 5: IF the normalized description EXCEEDS the description cap THEN [Add] MUST answer invalid-description (Execution Contract Input 2). *)
Definition description_5 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* not Operation 39: the list id EQUALS blank *)
    grace.task_seam.runtime_isBlank rt listId = false ->
    (* not Operation 40: the list id is malformed *)
    grace.task_seam.runtime_isMalformed rt listId = false ->
    (* Description 5: the normalized description EXCEEDS the description cap *)
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt description)) > (grace.task_seam.runtime_descriptionCap rt))%Z ->
    grace.task_service.add rt reads listId description note = inl (grace.task_seam.AddRejection_InvalidDescription tt).

(* Description 9: IF the description is malformed THEN [Add] MUST answer invalid-description (Execution Contract Input 1). *)
Definition description_9 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* not Operation 39: the list id EQUALS blank *)
    grace.task_seam.runtime_isBlank rt listId = false ->
    (* not Operation 40: the list id is malformed *)
    grace.task_seam.runtime_isMalformed rt listId = false ->
    (* Description 9: the description is malformed *)
    grace.task_seam.runtime_isMalformed rt description = true ->
    grace.task_service.add rt reads listId description note = inl (grace.task_seam.AddRejection_InvalidDescription tt).
