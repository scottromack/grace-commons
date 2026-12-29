(* Generated from library/atoms/task.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.task_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.task grace.task_seam grace.task_service.
Require Import host_laws.

(* Invariant 6.1: Two tasks in one list's active set MUST NOT share a normalized description. Owed by the atom's invariants: a later form proves that every action keeps it. *)
Definition invariant_6_1 (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) : Prop :=
  forall a b : grace.task.Task, In a (grace.task_seam.read_tasks reads) -> In b (grace.task_seam.read_tasks reads) -> grace.task.task_listId a = grace.task.task_listId b -> grace.task.task_state a = (grace.task.TaskState_Pending tt) -> grace.task.task_state b = (grace.task.TaskState_Pending tt) -> grace.task.task_removedAt a = None -> grace.task.task_removedAt b = None -> grace.task_seam.runtime_normalize rt (grace.task.task_description a) = grace.task_seam.runtime_normalize rt (grace.task.task_description b) -> a = b.

(* Operation 4: IF the normalized description matches a task in the active set of the list id the call carries AND the note is not malformed AND the normalized note DOES NOT EXCEED the note cap THEN [Add] MUST answer that task's task id. *)
Definition operation_4 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string) (that : grace.task.Task),
    (* an admitted call *)
    (* owed by the atom's invariants: Invariant 6.1 *)
    invariant_6_1 rt reads ->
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
    (* Operation 4: the normalized description matches a task in the active set of the list id the call carries AND the note is not malformed AND the normalized note DOES NOT EXCEED the note cap; that task: any task the read holds that the condition finds *)
    In that (grace.task_seam.read_tasks reads) ->
    grace.task.task_listId that = listId ->
    grace.task.task_state that = (grace.task.TaskState_Pending tt) ->
    grace.task.task_removedAt that = None ->
    grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt description) = grace.task_seam.runtime_normalize rt (grace.task.task_description that) ->
    exists out : grace.task_seam.AddOutcome,
      grace.task_service.add rt reads listId description note = inr out /\
      (* Operation 4: the call answers that task's task id *)
      grace.task_seam.addOutcome_answer out = grace.task.task_taskId that.

(* Operation 10: IF the task state EQUALS pending AND the normalized new description EQUALS the task's description AND the normalized new description DOES NOT EXCEED the description cap AND the new description is not malformed AND the normalized new note DOES NOT EXCEED the note cap AND the new note is not malformed THEN [Edit] MUST answer ok. *)
Definition operation_10 : Prop :=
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
    (* Operation 10: the task state EQUALS pending AND the normalized new description EQUALS the task's description AND the normalized new description DOES NOT EXCEED the description cap AND the new description is not malformed AND the normalized new note DOES NOT EXCEED the note cap AND the new note is not malformed *)
    grace.task.task_state task = (grace.task.TaskState_Pending tt) ->
    (grace.task_seam.runtime_normalize rt newDescription) = grace.task.task_description task ->
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt newDescription)) <= (grace.task_seam.runtime_descriptionCap rt))%Z ->
    grace.task_seam.runtime_isMalformed rt newDescription = false ->
    (Z.of_nat (String.length (grace.task_seam.runtime_normalize rt newNote)) <= (grace.task_seam.runtime_noteCap rt))%Z ->
    grace.task_seam.runtime_isMalformed rt newNote = false ->
    exists out : grace.task_seam.EditOutcome,
      grace.task_service.edit rt reads taskId newDescription newNote = inr out /\
      (* Operation 10: the call answers ok *)
      grace.task_seam.editOutcome_answer out = "ok"%string.

(* Complete signature 1: [Complete] MUST answer ok. *)
Definition complete_signature_1 : Prop :=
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
      (* Complete signature 1: the call answers ok *)
      grace.task_seam.completeOutcome_answer out = "ok"%string.

(* Reopen signature 1: [Reopen] MUST answer ok. *)
Definition reopen_signature_1 : Prop :=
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
      (* Reopen signature 1: the call answers ok *)
      grace.task_seam.reopenOutcome_answer out = "ok"%string.

(* Delete signature 1: [Delete] MUST answer ok. *)
Definition delete_signature_1 : Prop :=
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
      (* Delete signature 1: the call answers ok *)
      grace.task_seam.deleteOutcome_answer out = "ok"%string.

(* Restore signature 1: [Restore] MUST answer ok. *)
Definition restore_signature_1 : Prop :=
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
      (* Restore signature 1: the call answers ok *)
      grace.task_seam.restoreOutcome_answer out = "ok"%string.

(* Move signature 1: [Move] MUST answer ok. *)
Definition move_signature_1 : Prop :=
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
      (* Move signature 1: the call answers ok *)
      grace.task_seam.moveOutcome_answer out = "ok"%string.

(* Operation 51: [Delete List Tasks] MUST answer the task id of EVERY task the call takes out, in order of addition instant, earliest first, then by task id ascending (Execution Contract Read 5, Execution Contract Logic confinement 10). *)
Definition operation_51 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string),
    (* an admitted call *)
    (* not Operation 59: the list id is malformed *)
    grace.task_seam.runtime_isMalformed rt listId = false ->
    exists out : grace.task_seam.DeleteListTasksOutcome,
      grace.task_service.deleteListTasks rt reads listId = inr out /\
      (* Operation 51: the task ids answered are those of the tasks the call takes out, every one; their order is the generated tests' *)
      (forall t : grace.task.Task, In t (grace.task_seam.read_tasks reads) -> grace.task.task_listId t = listId -> In (grace.task.task_taskId t) (grace.task_seam.deleteListTasksOutcome_answer out)) /\
      (forall k : string, In k (grace.task_seam.deleteListTasksOutcome_answer out) -> exists t : grace.task.Task, In t (grace.task_seam.read_tasks reads) /\ grace.task.task_listId t = listId /\ grace.task.task_taskId t = k).

(* Operation 59: IF the list id is malformed THEN [Delete List Tasks] MUST answer no task ids (Execution Contract Input 3). *)
Definition operation_59 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string),
    (* an admitted call *)
    (* Operation 59: the list id is malformed *)
    grace.task_seam.runtime_isMalformed rt listId = true ->
    exists out : grace.task_seam.DeleteListTasksOutcome,
      grace.task_service.deleteListTasks rt reads listId = inr out /\
      (* Operation 59: the call answers no task ids *)
      (grace.task_seam.deleteListTasksOutcome_answer out) = nil.

(* Operation 28: IF the window the call carries or takes is not malformed THEN [Read] MUST answer EVERY pending task that carries the list id the call carries AND carries no removal instant. *)
Definition operation_28 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (window : string),
    (* an admitted call *)
    (* the host owes it: Shared vocabulary Term malformed, cited by the page: a blank input is not malformed *)
    host_laws.blank_not_malformed (grace.task_seam.runtime_isBlank rt) (grace.task_seam.runtime_isMalformedWindow rt) ->
    (* Operation 28: the window the call carries or takes is not malformed *)
    grace.task_seam.runtime_isMalformedWindow rt (if grace.task_seam.runtime_isBlank rt window then grace.task_seam.runtime_defaultWindow rt else window) = false ->
    exists out : grace.task_seam.ReadOutcome,
      grace.task_service.read rt reads listId window = inr out /\
      (* Operation 28: every pending task that carries the list id AND carries no removal instant the read holds is among the tasks the call answers *)
      (forall t : grace.task.Task, In t (grace.task_seam.read_tasks reads) -> grace.task.task_removedAt t = None -> grace.task.task_state t = (grace.task.TaskState_Pending tt) -> grace.task.task_listId t = listId -> In t (grace.task_seam.readOutcome_answer out)).

(* Operation 29: IF [Read] answers a task THEN [Read] MUST answer the task's task id, list id, description, note, task state, addition instant, last edit instant, completion instant AND completer. *)
Definition operation_29 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (window : string),
    (* every call *)
    match grace.task_service.read rt reads listId window with
    | inr out => (* Operation 29: every task the call answers carries the task id, list id, description, note, task state, addition instant, last edit instant, completion instant, completer of one the read holds *)
        (forall t : grace.task.Task, In t (grace.task_seam.readOutcome_answer out) -> exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_taskId t = grace.task.task_taskId o /\ grace.task.task_listId t = grace.task.task_listId o /\ grace.task.task_description t = grace.task.task_description o /\ grace.task.task_note t = grace.task.task_note o /\ grace.task.task_state t = grace.task.task_state o /\ grace.task.task_addedAt t = grace.task.task_addedAt o /\ grace.task.task_lastEditedAt t = grace.task.task_lastEditedAt o /\ grace.task.task_completedAt t = grace.task.task_completedAt o /\ grace.task.task_completedBy t = grace.task.task_completedBy o)
    | inl _ => True
    end.

(* Operation 45: IF the window the call carries or takes is not malformed AND a done task carries the list id the call carries AND the task's removal instant EQUALS blank AND the task's completion instant DOES NOT PRECEDE the window start THEN [Read] MUST answer the task. *)
Definition operation_45 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (window : string) (t : grace.task.Task),
    (* an admitted call *)
    (* the host owes it: Shared vocabulary Term malformed, cited by the page: a blank input is not malformed *)
    host_laws.blank_not_malformed (grace.task_seam.runtime_isBlank rt) (grace.task_seam.runtime_isMalformedWindow rt) ->
    (* Operation 45: the window the call carries or takes is not malformed AND a done task carries the list id the call carries AND the task's removal instant EQUALS blank AND the task's completion instant DOES NOT PRECEDE the window start *)
    grace.task_seam.runtime_isMalformedWindow rt (if grace.task_seam.runtime_isBlank rt window then grace.task_seam.runtime_defaultWindow rt else window) = false ->
    In t (grace.task_seam.read_tasks reads) ->
    grace.task.task_listId t = listId ->
    grace.task.task_state t = (grace.task.TaskState_Done tt) ->
    grace.task.task_removedAt t = None ->
    (exists c : string, grace.task.task_completedAt t = Some c /\ hydra.core.lib.ordering.lt (grace.task_seam.runtime_instantKey rt c) (grace.task_seam.runtime_instantKey rt (grace.task_seam.runtime_instantMinus rt (grace.task_seam.read_now reads) (if grace.task_seam.runtime_isBlank rt window then grace.task_seam.runtime_defaultWindow rt else window))) = false) ->
    exists out : grace.task_seam.ReadOutcome,
      grace.task_service.read rt reads listId window = inr out /\
      (* Operation 45: the task is among the tasks the call answers *)
      In t (grace.task_seam.readOutcome_answer out).

(* Operation 47: IF no task carries the list id the call carries THEN [Read] MUST answer no tasks (Execution Contract Query 5). *)
Definition operation_47 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (window : string),
    (* an admitted call *)
    (* Operation 47: no task carries the list id the call carries *)
    ~ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId) ->
    exists out : grace.task_seam.ReadOutcome,
      grace.task_service.read rt reads listId window = inr out /\
      (* Operation 47: the call answers no tasks *)
      (grace.task_seam.readOutcome_answer out) = nil.

(* Operation 49: IF the window the call carries is malformed THEN [Read] MUST answer no tasks. *)
Definition operation_49 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (window : string),
    (* an admitted call *)
    (* Operation 49: the window the call carries is malformed *)
    grace.task_seam.runtime_isMalformedWindow rt window = true ->
    exists out : grace.task_seam.ReadOutcome,
      grace.task_service.read rt reads listId window = inr out /\
      (* Operation 49: the call answers no tasks *)
      (grace.task_seam.readOutcome_answer out) = nil.

(* Operation 95: IF [Read Active] answers a task THEN [Read Active] MUST answer the task's task id, list id, description, note, task state, addition instant, last edit instant, completion instant AND completer. *)
Definition operation_95 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string),
    (* every call *)
    match grace.task_service.readActive rt reads listId with
    | inr out => (* Operation 95: every task the call answers carries the task id, list id, description, note, task state, addition instant, last edit instant, completion instant, completer of one the read holds *)
        (forall t : grace.task.Task, In t (grace.task_seam.readActiveOutcome_answer out) -> exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_taskId t = grace.task.task_taskId o /\ grace.task.task_listId t = grace.task.task_listId o /\ grace.task.task_description t = grace.task.task_description o /\ grace.task.task_note t = grace.task.task_note o /\ grace.task.task_state t = grace.task.task_state o /\ grace.task.task_addedAt t = grace.task.task_addedAt o /\ grace.task.task_lastEditedAt t = grace.task.task_lastEditedAt o /\ grace.task.task_completedAt t = grace.task.task_completedAt o /\ grace.task.task_completedBy t = grace.task.task_completedBy o)
    | inl _ => True
    end.

(* Operation 97: IF the list id is malformed THEN [Read Active] MUST answer no tasks (Execution Contract Query 5). *)
Definition operation_97 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string),
    (* an admitted call *)
    (* Operation 97: the list id is malformed *)
    grace.task_seam.runtime_isMalformed rt listId = true ->
    exists out : grace.task_seam.ReadActiveOutcome,
      grace.task_service.readActive rt reads listId = inr out /\
      (* Operation 97: the call answers no tasks *)
      (grace.task_seam.readActiveOutcome_answer out) = nil.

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

(* Operation 57: [Read Task] MUST answer EVERY note, last edit instant, completion instant, completer AND removal instant the task carries. *)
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
      (* Operation 57: the answer carries the note, last edit instant, completion instant, completer, removal instant of the task the call addresses *)
      grace.task.task_note (grace.task_seam.readTaskOutcome_answer out) = grace.task.task_note task /\
      grace.task.task_lastEditedAt (grace.task_seam.readTaskOutcome_answer out) = grace.task.task_lastEditedAt task /\
      grace.task.task_completedAt (grace.task_seam.readTaskOutcome_answer out) = grace.task.task_completedAt task /\
      grace.task.task_completedBy (grace.task_seam.readTaskOutcome_answer out) = grace.task.task_completedBy task /\
      grace.task.task_removedAt (grace.task_seam.readTaskOutcome_answer out) = grace.task.task_removedAt task.
