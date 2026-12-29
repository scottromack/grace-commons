(* Generated from library/atoms/task.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.task_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.task grace.task_seam grace.task_service.

(* Identity 4: [Add] MUST NOT take a task id from the business caller. *)
Definition identity_4 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string) (listId' : string) (description' : string) (note' : string),
    (* two calls on one read, each carrying any inputs *)
    match grace.task_service.add rt reads listId description note, grace.task_service.add rt reads listId' description' note' with
    | inr out, inr out' => (* Identity 4: every task the two calls write carries one task id, whatever each carries *)
        forall w w' : grace.task_seam.Write, In w (grace.task_seam.addOutcome_writes out) -> In w' (grace.task_seam.addOutcome_writes out') ->
        match w, w' with grace.task_seam.Write_Record r, grace.task_seam.Write_Record r' => grace.task.task_taskId r = grace.task.task_taskId r' | _, _ => True end
    | _, _ => True
    end.

(* Operation 60: IF the normalized description matches a task in the active set of the list id the call carries THEN [Add] MUST NOT write. *)
Definition operation_60 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (description : string) (note : string),
    (* every call *)
    (* Operation 60: the normalized description matches a task in the active set of the list id the call carries *)
    (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId /\ grace.task.task_state o = (grace.task.TaskState_Pending tt) /\ grace.task.task_removedAt o = None /\ grace.task_seam.runtime_normalize rt (grace.task_seam.runtime_normalize rt description) = grace.task_seam.runtime_normalize rt (grace.task.task_description o)) ->
    match grace.task_service.add rt reads listId description note with
    | inr out => (* Operation 60: the call writes nothing *)
        grace.task_seam.addOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 12: IF the normalized new description EQUALS the task's description THEN [Edit] MUST NOT stamp last edit instant. *)
Definition operation_12 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (newDescription : string) (newNote : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* every call *)
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* Operation 12: the normalized new description EQUALS the task's description *)
    (grace.task_seam.runtime_normalize rt newDescription) = grace.task.task_description task ->
    match grace.task_service.edit rt reads taskId newDescription newNote with
    | inr out => (* Operation 12: every task the call writes keeps the last edit instant the task had *)
        (forall w : grace.task.Task, In (grace.task_seam.Write_Record w) (grace.task_seam.editOutcome_writes out) -> grace.task.task_lastEditedAt w = grace.task.task_lastEditedAt task)
    | inl _ => True
    end.

(* Operation 52: IF no task carries the list id THEN [Delete List Tasks] MUST NOT write. *)
Definition operation_52 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string),
    (* every call *)
    (* Operation 52: no task carries the list id *)
    ~ (exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads) /\ grace.task.task_listId o = listId) ->
    match grace.task_service.deleteListTasks rt reads listId with
    | inr out => (* Operation 52: the call writes nothing *)
        grace.task_seam.deleteListTasksOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 30: [Read] MUST NOT write. *)
Definition operation_30 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (window : string),
    (* every call *)
    match grace.task_service.read rt reads listId window with
    | inr out => (* Operation 30: the call writes nothing *)
        grace.task_seam.readOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 46: IF the window the call carries or takes is not malformed AND a done task's completion instant PRECEDES the window start THEN [Read] MUST NOT answer the task. *)
Definition operation_46 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (window : string) (t : grace.task.Task),
    (* every call *)
    (* Operation 46: the window the call carries or takes is not malformed AND a done task's completion instant PRECEDES the window start *)
    grace.task_seam.runtime_isMalformedWindow rt (if grace.task_seam.runtime_isBlank rt window then grace.task_seam.runtime_defaultWindow rt else window) = false ->
    grace.task.task_state t = (grace.task.TaskState_Done tt) /\ (exists c : string, grace.task.task_completedAt t = Some c /\ hydra.core.lib.ordering.lt (grace.task_seam.runtime_instantKey rt c) (grace.task_seam.runtime_instantKey rt (grace.task_seam.runtime_instantMinus rt (grace.task_seam.read_now reads) (if grace.task_seam.runtime_isBlank rt window then grace.task_seam.runtime_defaultWindow rt else window))) = true) ->
    match grace.task_service.read rt reads listId window with
    | inr out => (* Operation 46: the call does not answer the task *)
        ~ In t (grace.task_seam.readOutcome_answer out)
    | inl _ => True
    end.

(* Operation 68: IF the task is removed THEN [Read] MUST NOT answer the task. *)
Definition operation_68 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string) (window : string) (t : grace.task.Task),
    (* every call *)
    (* Operation 68: the task is removed *)
    grace.task.task_removedAt t <> None ->
    match grace.task_service.read rt reads listId window with
    | inr out => (* Operation 68: the call does not answer the task *)
        ~ In t (grace.task_seam.readOutcome_answer out)
    | inl _ => True
    end.

(* Operation 96: [Read Active] MUST NOT write. *)
Definition operation_96 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (listId : string),
    (* every call *)
    match grace.task_service.readActive rt reads listId with
    | inr out => (* Operation 96: the call writes nothing *)
        grace.task_seam.readActiveOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 56: [Read Task] MUST NOT write. *)
Definition operation_56 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string),
    (* every call *)
    match grace.task_service.readTask rt reads taskId with
    | inr out => (* Operation 56: the call writes nothing *)
        grace.task_seam.readTaskOutcome_writes out = nil
    | inl _ => True
    end.
