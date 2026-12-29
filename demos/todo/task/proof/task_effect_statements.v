(* Generated from library/atoms/task.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.task_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.task grace.task_seam grace.task_service.

(* State 5: IF the normalized description matches no task in the active set of the list id the call carries THEN [Add] MUST stamp addition instant from the injected now. *)
Definition state_5 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* an admitted call *)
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
    (* not Operation 78: the normalized note EXCEEDS the note cap *)
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt note)) <= (grace.task_seam.runtime_noteCap rt))%Z ->
    (* not Operation 79: the note is malformed *)
    grace.task_seam.runtime_isMalformed rt note = false ->
    (* not Operation 60: the normalized description matches a task in the active set of the list id the call carries *)
    ~ ((exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt description) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.AddOutcome,
      grace.task_service.add rt reads listId description note = inr out /\
      (* State 5: every task the call writes carries the addition instant it is given, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.addOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.addOutcome_writes out) -> grace.task.task_addedAt w = grace.task_seam.read_now reads).

(* State 6: IF the normalized new description DOES NOT EQUAL the task's description THEN [Edit] MUST stamp last edit instant from the injected now. *)
Definition state_6 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 9: the task state EQUALS pending AND the normalized new description matches another task in the active set of the task's list *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task.task_taskId o <> grace.task.task_taskId task /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt newDescription) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    (* State 6: the normalized new description DOES NOT EQUAL the task's description *)
    (grace.task_seam.runtime_normalize rt newDescription) <> grace.task.task_description task ->
    exists out : grace.task_seam.EditOutcome,
      grace.task_service.edit rt reads taskId newDescription newNote = inr out /\
      (* State 6: every task the call writes carries the last edit instant it is given, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.editOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.editOutcome_writes out) -> grace.task.task_lastEditedAt w = Some (grace.task_seam.read_now reads)).

(* State 7: [Complete] MUST stamp completion instant from the injected now. *)
Definition state_7 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 16: the task state EQUALS done *)
    grace.task.task_state task <> (grace.task.TaskState_Done tt) ->
    exists out : grace.task_seam.CompleteOutcome,
      grace.task_service.complete rt reads taskId completer = inr out /\
      (* State 7: every task the call writes carries the completion instant it is given, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.completeOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.completeOutcome_writes out) -> grace.task.task_completedAt w = Some (grace.task_seam.read_now reads)).

(* Operation 48, for [Add]: [Add], [Edit], [Complete], [Reopen], [Delete], [Restore] and [Move] MUST append one task events record through the atom's journal need for EVERY admitted call that is no matched add (Execution Contract Database 1). *)
Definition operation_48_add : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* an admitted call *)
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
    (* not Operation 78: the normalized note EXCEEDS the note cap *)
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt note)) <= (grace.task_seam.runtime_noteCap rt))%Z ->
    (* not Operation 79: the note is malformed *)
    grace.task_seam.runtime_isMalformed rt note = false ->
    (* not Operation 60: the normalized description matches a task in the active set of the list id the call carries *)
    ~ ((exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt description) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.AddOutcome,
      grace.task_service.add rt reads listId description note = inr out /\
      (* Operation 48: the call appends exactly one task events record *)
      List.length (List.filter (fun w => match w with grace.task_seam.Write_Append _ => true | _ => false end) (grace.task_seam.addOutcome_writes out)) = 1.

(* Operation 48, for [Edit]: [Add], [Edit], [Complete], [Reopen], [Delete], [Restore] and [Move] MUST append one task events record through the atom's journal need for EVERY admitted call that is no matched add (Execution Contract Database 1). *)
Definition operation_48_edit : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 9: the task state EQUALS pending AND the normalized new description matches another task in the active set of the task's list *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task.task_taskId o <> grace.task.task_taskId task /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt newDescription) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.EditOutcome,
      grace.task_service.edit rt reads taskId newDescription newNote = inr out /\
      (* Operation 48: the call appends exactly one task events record *)
      List.length (List.filter (fun w => match w with grace.task_seam.Write_Append _ => true | _ => false end) (grace.task_seam.editOutcome_writes out)) = 1.

(* Operation 48, for [Complete]: [Add], [Edit], [Complete], [Reopen], [Delete], [Restore] and [Move] MUST append one task events record through the atom's journal need for EVERY admitted call that is no matched add (Execution Contract Database 1). *)
Definition operation_48_complete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 16: the task state EQUALS done *)
    grace.task.task_state task <> (grace.task.TaskState_Done tt) ->
    exists out : grace.task_seam.CompleteOutcome,
      grace.task_service.complete rt reads taskId completer = inr out /\
      (* Operation 48: the call appends exactly one task events record *)
      List.length (List.filter (fun w => match w with grace.task_seam.Write_Append _ => true | _ => false end) (grace.task_seam.completeOutcome_writes out)) = 1.

(* Operation 48, for [Reopen]: [Add], [Edit], [Complete], [Reopen], [Delete], [Restore] and [Move] MUST append one task events record through the atom's journal need for EVERY admitted call that is no matched add (Execution Contract Database 1). *)
Definition operation_48_reopen : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 64: the task state EQUALS done AND the task's description matches a task in the active set of the task's list *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Done tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.ReopenOutcome,
      grace.task_service.reopen rt reads taskId = inr out /\
      (* Operation 48: the call appends exactly one task events record *)
      List.length (List.filter (fun w => match w with grace.task_seam.Write_Append _ => true | _ => false end) (grace.task_seam.reopenOutcome_writes out)) = 1.

(* Operation 48, for [Delete]: [Add], [Edit], [Complete], [Reopen], [Delete], [Restore] and [Move] MUST append one task events record through the atom's journal need for EVERY admitted call that is no matched add (Execution Contract Database 1). *)
Definition operation_48_delete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
    (* not Operation 37: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 18: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    exists out : grace.task_seam.DeleteOutcome,
      grace.task_service.delete rt reads taskId = inr out /\
      (* Operation 48: the call appends exactly one task events record *)
      List.length (List.filter (fun w => match w with grace.task_seam.Write_Append _ => true | _ => false end) (grace.task_seam.deleteOutcome_writes out)) = 1.

(* Operation 48, for [Restore]: [Add], [Edit], [Complete], [Reopen], [Delete], [Restore] and [Move] MUST append one task events record through the atom's journal need for EVERY admitted call that is no matched add (Execution Contract Database 1). *)
Definition operation_48_restore : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
    (* not Operation 69: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 71: the task's removal instant EQUALS blank *)
    grace.task.task_removedAt task <> None ->
    (* not Operation 72: the task is removed AND the task state EQUALS pending AND the task's description matches a task in the active set of the task's list *)
    ~ (grace.task.task_removedAt task <> None /\ grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.RestoreOutcome,
      grace.task_service.restore rt reads taskId = inr out /\
      (* Operation 48: the call appends exactly one task events record *)
      List.length (List.filter (fun w => match w with grace.task_seam.Write_Append _ => true | _ => false end) (grace.task_seam.restoreOutcome_writes out)) = 1.

(* Operation 48, for [Move]: [Add], [Edit], [Complete], [Reopen], [Delete], [Restore] and [Move] MUST append one task events record through the atom's journal need for EVERY admitted call that is no matched add (Execution Contract Database 1). *)
Definition operation_48_move : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 90: the task state EQUALS pending AND the task's description matches another task in the active set of the list id the call carries *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task.task_taskId o <> grace.task.task_taskId task /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.MoveOutcome,
      grace.task_service.move rt reads taskId listId = inr out /\
      (* Operation 48: the call appends exactly one task events record *)
      List.length (List.filter (fun w => match w with grace.task_seam.Write_Append _ => true | _ => false end) (grace.task_seam.moveOutcome_writes out)) = 1.

(* Operation 75, for [Add]: A task events record an admitted [Add], [Edit], [Complete], [Reopen], [Delete], [Restore] and [Move] appends MUST carry the action AND the task as the call leaves the task. *)
Definition operation_75_add : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* an admitted call *)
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
    (* not Operation 78: the normalized note EXCEEDS the note cap *)
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt note)) <= (grace.task_seam.runtime_noteCap rt))%Z ->
    (* not Operation 79: the note is malformed *)
    grace.task_seam.runtime_isMalformed rt note = false ->
    (* not Operation 60: the normalized description matches a task in the active set of the list id the call carries *)
    ~ ((exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt description) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.AddOutcome,
      grace.task_service.add rt reads listId description note = inr out /\
      (* Operation 75: every record the call appends carries the action's name and a task the call writes, as the call leaves it *)
      (forall e : grace.task_seam.Event, In (grace.task_seam.Write_Append e) (grace.task_seam.addOutcome_writes out) -> grace.task_seam.event_action e = "Add"%string /\ In (grace.task_seam.Write_Record (grace.task_seam.event_task e)) (grace.task_seam.addOutcome_writes out)).

(* Operation 75, for [Edit]: A task events record an admitted [Add], [Edit], [Complete], [Reopen], [Delete], [Restore] and [Move] appends MUST carry the action AND the task as the call leaves the task. *)
Definition operation_75_edit : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 9: the task state EQUALS pending AND the normalized new description matches another task in the active set of the task's list *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task.task_taskId o <> grace.task.task_taskId task /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt newDescription) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.EditOutcome,
      grace.task_service.edit rt reads taskId newDescription newNote = inr out /\
      (* Operation 75: every record the call appends carries the action's name and a task the call writes, as the call leaves it *)
      (forall e : grace.task_seam.Event, In (grace.task_seam.Write_Append e) (grace.task_seam.editOutcome_writes out) -> grace.task_seam.event_action e = "Edit"%string /\ In (grace.task_seam.Write_Record (grace.task_seam.event_task e)) (grace.task_seam.editOutcome_writes out)).

(* Operation 75, for [Complete]: A task events record an admitted [Add], [Edit], [Complete], [Reopen], [Delete], [Restore] and [Move] appends MUST carry the action AND the task as the call leaves the task. *)
Definition operation_75_complete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 16: the task state EQUALS done *)
    grace.task.task_state task <> (grace.task.TaskState_Done tt) ->
    exists out : grace.task_seam.CompleteOutcome,
      grace.task_service.complete rt reads taskId completer = inr out /\
      (* Operation 75: every record the call appends carries the action's name and a task the call writes, as the call leaves it *)
      (forall e : grace.task_seam.Event, In (grace.task_seam.Write_Append e) (grace.task_seam.completeOutcome_writes out) -> grace.task_seam.event_action e = "Complete"%string /\ In (grace.task_seam.Write_Record (grace.task_seam.event_task e)) (grace.task_seam.completeOutcome_writes out)).

(* Operation 75, for [Reopen]: A task events record an admitted [Add], [Edit], [Complete], [Reopen], [Delete], [Restore] and [Move] appends MUST carry the action AND the task as the call leaves the task. *)
Definition operation_75_reopen : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 64: the task state EQUALS done AND the task's description matches a task in the active set of the task's list *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Done tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.ReopenOutcome,
      grace.task_service.reopen rt reads taskId = inr out /\
      (* Operation 75: every record the call appends carries the action's name and a task the call writes, as the call leaves it *)
      (forall e : grace.task_seam.Event, In (grace.task_seam.Write_Append e) (grace.task_seam.reopenOutcome_writes out) -> grace.task_seam.event_action e = "Reopen"%string /\ In (grace.task_seam.Write_Record (grace.task_seam.event_task e)) (grace.task_seam.reopenOutcome_writes out)).

(* Operation 75, for [Delete]: A task events record an admitted [Add], [Edit], [Complete], [Reopen], [Delete], [Restore] and [Move] appends MUST carry the action AND the task as the call leaves the task. *)
Definition operation_75_delete : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
    (* not Operation 37: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 18: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    exists out : grace.task_seam.DeleteOutcome,
      grace.task_service.delete rt reads taskId = inr out /\
      (* Operation 75: every record the call appends carries the action's name and a task the call writes, as the call leaves it *)
      (forall e : grace.task_seam.Event, In (grace.task_seam.Write_Append e) (grace.task_seam.deleteOutcome_writes out) -> grace.task_seam.event_action e = "Delete"%string /\ In (grace.task_seam.Write_Record (grace.task_seam.event_task e)) (grace.task_seam.deleteOutcome_writes out)).

(* Operation 75, for [Restore]: A task events record an admitted [Add], [Edit], [Complete], [Reopen], [Delete], [Restore] and [Move] appends MUST carry the action AND the task as the call leaves the task. *)
Definition operation_75_restore : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
    (* not Operation 69: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 71: the task's removal instant EQUALS blank *)
    grace.task.task_removedAt task <> None ->
    (* not Operation 72: the task is removed AND the task state EQUALS pending AND the task's description matches a task in the active set of the task's list *)
    ~ (grace.task.task_removedAt task <> None /\ grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.RestoreOutcome,
      grace.task_service.restore rt reads taskId = inr out /\
      (* Operation 75: every record the call appends carries the action's name and a task the call writes, as the call leaves it *)
      (forall e : grace.task_seam.Event, In (grace.task_seam.Write_Append e) (grace.task_seam.restoreOutcome_writes out) -> grace.task_seam.event_action e = "Restore"%string /\ In (grace.task_seam.Write_Record (grace.task_seam.event_task e)) (grace.task_seam.restoreOutcome_writes out)).

(* Operation 75, for [Move]: A task events record an admitted [Add], [Edit], [Complete], [Reopen], [Delete], [Restore] and [Move] appends MUST carry the action AND the task as the call leaves the task. *)
Definition operation_75_move : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 90: the task state EQUALS pending AND the task's description matches another task in the active set of the list id the call carries *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task.task_taskId o <> grace.task.task_taskId task /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.MoveOutcome,
      grace.task_service.move rt reads taskId listId = inr out /\
      (* Operation 75: every record the call appends carries the action's name and a task the call writes, as the call leaves it *)
      (forall e : grace.task_seam.Event, In (grace.task_seam.Write_Append e) (grace.task_seam.moveOutcome_writes out) -> grace.task_seam.event_action e = "Move"%string /\ In (grace.task_seam.Write_Record (grace.task_seam.event_task e)) (grace.task_seam.moveOutcome_writes out)).

(* Operation 1: IF the normalized description matches no task in the active set of the list id the call carries THEN [Add] MUST record EXACTLY ONE task per successful call, the task carrying the normalized description. *)
Definition operation_1 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* an admitted call *)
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
    (* not Operation 78: the normalized note EXCEEDS the note cap *)
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt note)) <= (grace.task_seam.runtime_noteCap rt))%Z ->
    (* not Operation 79: the note is malformed *)
    grace.task_seam.runtime_isMalformed rt note = false ->
    (* not Operation 60: the normalized description matches a task in the active set of the list id the call carries *)
    ~ ((exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt description) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.AddOutcome,
      grace.task_service.add rt reads listId description note = inr out /\
      (* Operation 1: the call writes exactly one task, carrying the description it is given *)
      List.length (List.filter (fun w => match w with grace.task_seam.Write_Record _ => true | _ => false end) (grace.task_seam.addOutcome_writes out)) = 1 /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.addOutcome_writes out) -> grace.task.task_description w = (grace.task_seam.runtime_normalize rt description)).

(* Operation 2: [Add] MUST stand the task in pending. *)
Definition operation_2 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* an admitted call *)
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
    (* not Operation 78: the normalized note EXCEEDS the note cap *)
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt note)) <= (grace.task_seam.runtime_noteCap rt))%Z ->
    (* not Operation 79: the note is malformed *)
    grace.task_seam.runtime_isMalformed rt note = false ->
    (* not Operation 60: the normalized description matches a task in the active set of the list id the call carries *)
    ~ ((exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt description) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.AddOutcome,
      grace.task_service.add rt reads listId description note = inr out /\
      (* Operation 2: every task the call writes stands in pending, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.addOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.addOutcome_writes out) -> grace.task.task_state w = (grace.task.TaskState_Pending tt)).

(* Operation 38: [Add] MUST give the task the list id the call carries. *)
Definition operation_38 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* an admitted call *)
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
    (* not Operation 78: the normalized note EXCEEDS the note cap *)
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt note)) <= (grace.task_seam.runtime_noteCap rt))%Z ->
    (* not Operation 79: the note is malformed *)
    grace.task_seam.runtime_isMalformed rt note = false ->
    (* not Operation 60: the normalized description matches a task in the active set of the list id the call carries *)
    ~ ((exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt description) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.AddOutcome,
      grace.task_service.add rt reads listId description note = inr out /\
      (* Operation 38: every task the call writes carries the list id it is given, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.addOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.addOutcome_writes out) -> grace.task.task_listId w = listId).

(* Operation 77: IF the normalized description matches no task in the active set of the list id the call carries AND the normalized note DOES NOT EQUAL blank THEN [Add] MUST give the task the normalized note. *)
Definition operation_77 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* an admitted call *)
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
    (* not Operation 78: the normalized note EXCEEDS the note cap *)
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt note)) <= (grace.task_seam.runtime_noteCap rt))%Z ->
    (* not Operation 79: the note is malformed *)
    grace.task_seam.runtime_isMalformed rt note = false ->
    (* not Operation 60: the normalized description matches a task in the active set of the list id the call carries *)
    ~ ((exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt description) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    grace.task_seam.runtime_isBlank rt (grace.task_seam.runtime_normalize rt note) = false ->
    exists out : grace.task_seam.AddOutcome,
      grace.task_service.add rt reads listId description note = inr out /\
      (* Operation 77: every task the call writes carries the note it is given, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.addOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.addOutcome_writes out) -> grace.task.task_note w = Some ((grace.task_seam.runtime_normalize rt note))).

(* Operation 13: IF the normalized new description DOES NOT EQUAL the task's description THEN [Edit] MUST replace the task's description with the normalized new description. *)
Definition operation_13 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 9: the task state EQUALS pending AND the normalized new description matches another task in the active set of the task's list *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task.task_taskId o <> grace.task.task_taskId task /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt newDescription) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    (* Operation 13: the normalized new description DOES NOT EQUAL the task's description *)
    (grace.task_seam.runtime_normalize rt newDescription) <> grace.task.task_description task ->
    exists out : grace.task_seam.EditOutcome,
      grace.task_service.edit rt reads taskId newDescription newNote = inr out /\
      (* Operation 13: every task the call writes carries the description it is given, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.editOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.editOutcome_writes out) -> grace.task.task_description w = (grace.task_seam.runtime_normalize rt newDescription)).

(* Operation 14: [Edit] MUST leave the task standing in pending. *)
Definition operation_14 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 9: the task state EQUALS pending AND the normalized new description matches another task in the active set of the task's list *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task.task_taskId o <> grace.task.task_taskId task /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt newDescription) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.EditOutcome,
      grace.task_service.edit rt reads taskId newDescription newNote = inr out /\
      (* Operation 14: every task the call writes stands in pending *)
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.editOutcome_writes out) -> grace.task.task_state w = (grace.task.TaskState_Pending tt)).

(* Operation 80: [Edit] MUST replace the task's note with the normalized new note. *)
Definition operation_80 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 9: the task state EQUALS pending AND the normalized new description matches another task in the active set of the task's list *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task.task_taskId o <> grace.task.task_taskId task /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt newDescription) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.EditOutcome,
      grace.task_service.edit rt reads taskId newDescription newNote = inr out /\
      (* Operation 80: every task the call writes carries the note it is given, none where that is blank, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.editOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.editOutcome_writes out) -> grace.task.task_note w = (if grace.task_seam.runtime_isBlank rt ((grace.task_seam.runtime_normalize rt newNote)) then None else Some ((grace.task_seam.runtime_normalize rt newNote)))).

(* Operation 17: [Complete] MUST stand the task in done. *)
Definition operation_17 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 16: the task state EQUALS done *)
    grace.task.task_state task <> (grace.task.TaskState_Done tt) ->
    exists out : grace.task_seam.CompleteOutcome,
      grace.task_service.complete rt reads taskId completer = inr out /\
      (* Operation 17: every task the call writes stands in done, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.completeOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.completeOutcome_writes out) -> grace.task.task_state w = (grace.task.TaskState_Done tt)).

(* Operation 41: [Complete] MUST give the task the completer the call carries. *)
Definition operation_41 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 16: the task state EQUALS done *)
    grace.task.task_state task <> (grace.task.TaskState_Done tt) ->
    exists out : grace.task_seam.CompleteOutcome,
      grace.task_service.complete rt reads taskId completer = inr out /\
      (* Operation 41: every task the call writes carries the completer it is given, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.completeOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.completeOutcome_writes out) -> grace.task.task_completedBy w = Some (completer)).

(* Operation 83: [Complete] MUST leave EVERY field of the task other than task state, completion instant AND completer. *)
Definition operation_83 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 16: the task state EQUALS done *)
    grace.task.task_state task <> (grace.task.TaskState_Done tt) ->
    exists out : grace.task_seam.CompleteOutcome,
      grace.task_service.complete rt reads taskId completer = inr out /\
      (* Operation 83: every task the call writes carries the description, note, addition instant, last edit instant, removal instant, task id, list id the task had *)
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.completeOutcome_writes out) -> grace.task.task_description w = grace.task.task_description task /\ grace.task.task_note w = grace.task.task_note task /\ grace.task.task_addedAt w = grace.task.task_addedAt task /\ grace.task.task_lastEditedAt w = grace.task.task_lastEditedAt task /\ grace.task.task_removedAt w = grace.task.task_removedAt task /\ grace.task.task_taskId w = grace.task.task_taskId task /\ grace.task.task_listId w = grace.task.task_listId task).

(* Operation 65: [Reopen] MUST stand the task in pending. *)
Definition operation_65 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 64: the task state EQUALS done AND the task's description matches a task in the active set of the task's list *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Done tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.ReopenOutcome,
      grace.task_service.reopen rt reads taskId = inr out /\
      (* Operation 65: every task the call writes stands in pending, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.reopenOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.reopenOutcome_writes out) -> grace.task.task_state w = (grace.task.TaskState_Pending tt)).

(* Operation 66: [Reopen] MUST replace the completion instant AND the completer with blank. *)
Definition operation_66 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 64: the task state EQUALS done AND the task's description matches a task in the active set of the task's list *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Done tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.ReopenOutcome,
      grace.task_service.reopen rt reads taskId = inr out /\
      (* Operation 66: every task the call writes carries no completion instant and no completer, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.reopenOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.reopenOutcome_writes out) -> grace.task.task_completedAt w = None) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.reopenOutcome_writes out) -> grace.task.task_completedBy w = None).

(* Operation 67: [Reopen] MUST leave EVERY field of the task other than task state, completion instant AND completer. *)
Definition operation_67 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 64: the task state EQUALS done AND the task's description matches a task in the active set of the task's list *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Done tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.ReopenOutcome,
      grace.task_service.reopen rt reads taskId = inr out /\
      (* Operation 67: every task the call writes carries the description, note, addition instant, last edit instant, removal instant, task id, list id the task had *)
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.reopenOutcome_writes out) -> grace.task.task_description w = grace.task.task_description task /\ grace.task.task_note w = grace.task.task_note task /\ grace.task.task_addedAt w = grace.task.task_addedAt task /\ grace.task.task_lastEditedAt w = grace.task.task_lastEditedAt task /\ grace.task.task_removedAt w = grace.task.task_removedAt task /\ grace.task.task_taskId w = grace.task.task_taskId task /\ grace.task.task_listId w = grace.task.task_listId task).

(* Operation 19: [Delete] MUST stamp removal instant from the injected now. *)
Definition operation_19 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
    (* not Operation 37: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 18: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    exists out : grace.task_seam.DeleteOutcome,
      grace.task_service.delete rt reads taskId = inr out /\
      (* Operation 19: every task the call writes carries the removal instant it is given, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.deleteOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.deleteOutcome_writes out) -> grace.task.task_removedAt w = Some (grace.task_seam.read_now reads)).

(* Operation 20: [Delete] MUST leave EVERY field of the task other than removal instant. *)
Definition operation_20 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
    (* not Operation 37: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 18: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
    exists out : grace.task_seam.DeleteOutcome,
      grace.task_service.delete rt reads taskId = inr out /\
      (* Operation 20: every task the call writes carries the description, note, addition instant, last edit instant, completion instant, completer, task id, list id, task state the task had *)
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.deleteOutcome_writes out) -> grace.task.task_description w = grace.task.task_description task /\ grace.task.task_note w = grace.task.task_note task /\ grace.task.task_addedAt w = grace.task.task_addedAt task /\ grace.task.task_lastEditedAt w = grace.task.task_lastEditedAt task /\ grace.task.task_completedAt w = grace.task.task_completedAt task /\ grace.task.task_completedBy w = grace.task.task_completedBy task /\ grace.task.task_taskId w = grace.task.task_taskId task /\ grace.task.task_listId w = grace.task.task_listId task /\ grace.task.task_state w = grace.task.task_state task).

(* Operation 73: [Restore] MUST replace the removal instant with blank. *)
Definition operation_73 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
    (* not Operation 69: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 71: the task's removal instant EQUALS blank *)
    grace.task.task_removedAt task <> None ->
    (* not Operation 72: the task is removed AND the task state EQUALS pending AND the task's description matches a task in the active set of the task's list *)
    ~ (grace.task.task_removedAt task <> None /\ grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.RestoreOutcome,
      grace.task_service.restore rt reads taskId = inr out /\
      (* Operation 73: every task the call writes carries no removal instant, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.restoreOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.restoreOutcome_writes out) -> grace.task.task_removedAt w = None).

(* Operation 74: [Restore] MUST leave EVERY field of the task other than removal instant. *)
Definition operation_74 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
    (* not Operation 69: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 71: the task's removal instant EQUALS blank *)
    grace.task.task_removedAt task <> None ->
    (* not Operation 72: the task is removed AND the task state EQUALS pending AND the task's description matches a task in the active set of the task's list *)
    ~ (grace.task.task_removedAt task <> None /\ grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.RestoreOutcome,
      grace.task_service.restore rt reads taskId = inr out /\
      (* Operation 74: every task the call writes carries the description, note, addition instant, last edit instant, completion instant, completer, task id, list id, task state the task had *)
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.restoreOutcome_writes out) -> grace.task.task_description w = grace.task.task_description task /\ grace.task.task_note w = grace.task.task_note task /\ grace.task.task_addedAt w = grace.task.task_addedAt task /\ grace.task.task_lastEditedAt w = grace.task.task_lastEditedAt task /\ grace.task.task_completedAt w = grace.task.task_completedAt task /\ grace.task.task_completedBy w = grace.task.task_completedBy task /\ grace.task.task_taskId w = grace.task.task_taskId task /\ grace.task.task_listId w = grace.task.task_listId task /\ grace.task.task_state w = grace.task.task_state task).

(* Operation 91: [Move] MUST give the task the list id the call carries. *)
Definition operation_91 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 90: the task state EQUALS pending AND the task's description matches another task in the active set of the list id the call carries *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task.task_taskId o <> grace.task.task_taskId task /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.MoveOutcome,
      grace.task_service.move rt reads taskId listId = inr out /\
      (* Operation 91: every task the call writes carries the list id it is given, and it writes one at least *)
      (exists w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.moveOutcome_writes out)) /\
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.moveOutcome_writes out) -> grace.task.task_listId w = listId).

(* Operation 92: [Move] MUST leave EVERY field of the task other than list id. *)
Definition operation_92 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (listId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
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
    (* not Operation 90: the task state EQUALS pending AND the task's description matches another task in the active set of the list id the call carries *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task.task_taskId o <> grace.task.task_taskId task /\ grace.task_seam.runtime_normalize rt (grace.task.task_description task) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    exists out : grace.task_seam.MoveOutcome,
      grace.task_service.move rt reads taskId listId = inr out /\
      (* Operation 92: every task the call writes carries the description, note, addition instant, last edit instant, completion instant, completer, removal instant, task id, task state the task had *)
      (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.moveOutcome_writes out) -> grace.task.task_description w = grace.task.task_description task /\ grace.task.task_note w = grace.task.task_note task /\ grace.task.task_addedAt w = grace.task.task_addedAt task /\ grace.task.task_lastEditedAt w = grace.task.task_lastEditedAt task /\ grace.task.task_completedAt w = grace.task.task_completedAt task /\ grace.task.task_completedBy w = grace.task.task_completedBy task /\ grace.task.task_removedAt w = grace.task.task_removedAt task /\ grace.task.task_taskId w = grace.task.task_taskId task /\ grace.task.task_state w = grace.task.task_state task).

(* Operation 50: [Delete List Tasks] MUST take EVERY task carrying the list id out of the tasks, pending AND done, removed AND not removed. *)
Definition operation_50 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string),
    (* an admitted call *)
    (* not Operation 59: the list id is malformed *)
    grace.task_seam.runtime_isMalformed rt listId = false ->
    (* not Operation 52: no task carries the list id *)
    (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId) ->
    exists out : grace.task_seam.DeleteListTasksOutcome,
      grace.task_service.deleteListTasks rt reads listId = inr out /\
      (* Operation 50: every task the read holds that carries the list id the call carries is taken out *)
      (forall t : grace.task.Task, In t (grace.task_seam.read_tasks reads) -> grace.task.task_listId t = listId -> In (grace.task_seam.Write_TakeOut (grace.task.task_taskId t)) (grace.task_seam.deleteListTasksOutcome_writes out)).

(* Operation 53: IF a task carries the list id THEN [Delete List Tasks] MUST append one task events record through the atom's journal need for EVERY task the call takes out, in order of addition instant, earliest first, then by task id ascending (Execution Contract Database 1, Execution Contract Logic confinement 10). *)
Definition operation_53 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string),
    (* an admitted call *)
    (* not Operation 59: the list id is malformed *)
    grace.task_seam.runtime_isMalformed rt listId = false ->
    (* not Operation 52: no task carries the list id *)
    (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId) ->
    exists out : grace.task_seam.DeleteListTasksOutcome,
      grace.task_service.deleteListTasks rt reads listId = inr out /\
      (* Operation 53: one task events record for every task the call takes out, and as many; their order is the generated tests' *)
      List.length (List.filter (fun w => match w with grace.task_seam.Write_Append _ => true | _ => false end) (grace.task_seam.deleteListTasksOutcome_writes out)) = List.length (List.filter (fun w => match w with grace.task_seam.Write_TakeOut _ => true | _ => false end) (grace.task_seam.deleteListTasksOutcome_writes out)) /\
      (forall k : string, In (grace.task_seam.Write_TakeOut k) (grace.task_seam.deleteListTasksOutcome_writes out) -> exists e, In (grace.task_seam.Write_Append e) (grace.task_seam.deleteListTasksOutcome_writes out) /\ grace.task.task_taskId (grace.task_seam.event_task e) = k).
