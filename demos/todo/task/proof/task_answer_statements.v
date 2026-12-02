(* Generated from library/atoms/task.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.task_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.task grace.task_seam grace.task_service.

(* Operation 10: IF the task state EQUALS pending AND the normalized new description EQUALS the task's description AND the new description the call carries DOES NOT EXCEED the description cap AND the new description is not malformed THEN [Edit] MUST answer ok. *)
Definition operation_10 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
    (* not Operation 35: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 8: the task state EQUALS done *)
    grace.task.task_state task <> (grace.task.TaskState_Done tt) ->
    (* not Operation 32: the task state EQUALS pending AND the normalized new description DOES NOT EQUAL the task's description AND the normalized new description EQUALS blank *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (grace.task_seam.runtime_normalize rt newDescription) <> grace.task.task_description task /\ grace.task_seam.runtime_isBlank rt (grace.task_seam.runtime_normalize rt newDescription) = true) ->
    (* not Operation 33: the task state EQUALS pending AND the new description the call carries EXCEEDS the description cap *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (Z.of_nat (String.length newDescription) > (grace.task_seam.runtime_descriptionCap rt))%Z) ->
    (* not Operation 34: the task state EQUALS pending AND the new description is malformed *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ grace.task_seam.runtime_isMalformed rt newDescription = true) ->
    (* not Operation 9: the task state EQUALS pending AND the normalized new description matches another task in the active set of the task's list *)
    ~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = grace.task.task_listId task /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_taskId o <> grace.task.task_taskId task /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt newDescription) = grace.task_seam.runtime_normalize rt (grace.task.task_description o))) ->
    (* Operation 10: the task state EQUALS pending AND the normalized new description EQUALS the task's description AND the new description the call carries DOES NOT EXCEED the description cap AND the new description is not malformed *)
    grace.task.task_state task = (grace.task.TaskState_Pending tt) ->
    (grace.task_seam.runtime_normalize rt newDescription) = grace.task.task_description task ->
    (Z.of_nat (String.length newDescription) <= (grace.task_seam.runtime_descriptionCap rt))%Z ->
    grace.task_seam.runtime_isMalformed rt newDescription = false ->
    exists out : grace.task_seam.EditOutcome,
      grace.task_service.edit rt reads taskId newDescription = inr out /\
      (* Operation 10: the call answers ok *)
      grace.task_seam.editOutcome_answer out = "ok"%string.

(* Operation 51: [Delete List Tasks] MUST answer ok. *)
Definition operation_51 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string),
    (* an admitted call *)
    exists out : grace.task_seam.DeleteListTasksOutcome,
      grace.task_service.deleteListTasks rt reads listId = inr out /\
      (* Operation 51: the call answers ok *)
      grace.task_seam.deleteListTasksOutcome_answer out = "ok"%string.

(* Operation 59: IF the list id is malformed THEN [Delete List Tasks] MUST answer ok (Execution Contract Input 3). *)
Definition operation_59 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string),
    (* an admitted call *)
    (* Operation 59: the list id is malformed *)
    grace.task_seam.runtime_isMalformed rt listId = true ->
    exists out : grace.task_seam.DeleteListTasksOutcome,
      grace.task_service.deleteListTasks rt reads listId = inr out /\
      (* Operation 59: the call answers ok *)
      grace.task_seam.deleteListTasksOutcome_answer out = "ok"%string.

(* Operation 55: [Read Task] MUST answer the task's task id, list id, description, addition instant AND task state. *)
Definition operation_55 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 58: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    exists out : grace.task_seam.ReadTaskOutcome,
      grace.task_service.readTask rt reads taskId = inr out /\
      (* Operation 55: the answer carries the task id, list id, description, addition instant, task state of the task the call addresses *)
      grace.task.task_taskId (grace.task_seam.readTaskOutcome_answer out) = grace.task.task_taskId task /\
      grace.task.task_listId (grace.task_seam.readTaskOutcome_answer out) = grace.task.task_listId task /\
      grace.task.task_description (grace.task_seam.readTaskOutcome_answer out) = grace.task.task_description task /\
      grace.task.task_addedAt (grace.task_seam.readTaskOutcome_answer out) = grace.task.task_addedAt task /\
      grace.task.task_state (grace.task_seam.readTaskOutcome_answer out) = grace.task.task_state task.

(* Operation 57: [Read Task] MUST answer EVERY last edit instant, completion instant AND completer the task carries. *)
Definition operation_57 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* an admitted call *)
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* not Operation 58: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    exists out : grace.task_seam.ReadTaskOutcome,
      grace.task_service.readTask rt reads taskId = inr out /\
      (* Operation 57: the answer carries the last edit instant, completion instant, completer of the task the call addresses *)
      grace.task.task_lastEditedAt (grace.task_seam.readTaskOutcome_answer out) = grace.task.task_lastEditedAt task /\
      grace.task.task_completedAt (grace.task_seam.readTaskOutcome_answer out) = grace.task.task_completedAt task /\
      grace.task.task_completedBy (grace.task_seam.readTaskOutcome_answer out) = grace.task.task_completedBy task.
