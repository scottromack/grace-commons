(* Generated from library/atoms/assignment.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.assignment_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.assignment grace.assignment_seam grace.assignment_service.

Section AnyBuild.
Variable assign : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.AssignRejection) (grace.assignment_seam.AssignOutcome).
Variable reassign : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReassignRejection) (grace.assignment_seam.ReassignOutcome).
Variable reassignForTask : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReassignForTaskRejection) (grace.assignment_seam.ReassignForTaskOutcome).
Variable recall : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (grace.assignment_seam.RecallRejection) (grace.assignment_seam.RecallOutcome).
Variable release : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReleaseRejection) (grace.assignment_seam.ReleaseOutcome).

(* Execution Contract Input 3, for [Assign]: IF the task ref is malformed OR the assignee ref is malformed THEN [Assign] MUST answer invalid-request (Execution Contract Input 2 and Input 3). *)
Definition execution_contract_input_3_assign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* Execution Contract Input 3: the task ref is malformed OR the assignee ref is malformed *)
    (grace.assignment_seam.runtime_isMalformed rt taskRef = true \/ grace.assignment_seam.runtime_isMalformed rt assigneeRef = true) ->
    assign rt reads taskRef assigneeRef = inl (grace.assignment_seam.AssignRejection_InvalidRequest tt).

(* Execution Contract Input 3, for [Release]: IF the task ref is malformed OR the assignee ref is malformed THEN [Release] MUST answer invalid-request (Execution Contract Input 2 and Input 3). *)
Definition execution_contract_input_3_release : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* Execution Contract Input 3: the task ref is malformed OR the assignee ref is malformed *)
    (grace.assignment_seam.runtime_isMalformed rt taskRef = true \/ grace.assignment_seam.runtime_isMalformed rt assigneeRef = true) ->
    release rt reads taskRef assigneeRef = inl (grace.assignment_seam.ReleaseRejection_InvalidRequest tt).

(* Operation 4: IF task reference EQUALS blank THEN [Assign] MUST answer invalid-request. *)
Definition operation_4 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* Operation 4: task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = true ->
    assign rt reads taskRef assigneeRef = inl (grace.assignment_seam.AssignRejection_InvalidRequest tt).

(* Operation 5: IF assignee reference EQUALS blank THEN [Assign] MUST answer invalid-request. *)
Definition operation_5 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* Operation 5: assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = true ->
    assign rt reads taskRef assigneeRef = inl (grace.assignment_seam.AssignRejection_InvalidRequest tt).

(* Operation 6: IF an active assignment EXISTS for the task reference THEN [Assign] MUST answer already-assigned. *)
Definition operation_6 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* not Operation 4: task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = false ->
    (* not Operation 5: assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt assigneeRef = false ->
    (* Operation 6: an active assignment EXISTS for the task reference *)
    (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    assign rt reads taskRef assigneeRef = inl (grace.assignment_seam.AssignRejection_AlreadyAssigned tt).

(* Operation 8: IF no assignment EXISTS for the assignment id THEN [Recall] MUST answer not-known. *)
Definition operation_8 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string),
    (* Operation 8: no assignment EXISTS for the assignment id *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) (grace.assignment_seam.read_assignments reads) ->
    recall rt reads assignmentId = inl (grace.assignment_seam.RecallRejection_NotKnown tt).

(* Operation 9: IF the assignment's status EQUALS recalled THEN [Recall] MUST answer not-active. *)
Definition operation_9 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* Operation 9: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Recalled tt) ->
    recall rt reads assignmentId = inl (grace.assignment_seam.RecallRejection_NotActive tt).

(* Operation 10: IF the assignment's status EQUALS transferred THEN [Recall] MUST answer not-active. *)
Definition operation_10 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* Operation 10: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Transferred tt) ->
    recall rt reads assignmentId = inl (grace.assignment_seam.RecallRejection_NotActive tt).

(* Operation 64: IF the task reference EQUALS blank THEN [Release] MUST answer invalid-request. *)
Definition operation_64 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* Operation 64: the task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = true ->
    release rt reads taskRef assigneeRef = inl (grace.assignment_seam.ReleaseRejection_InvalidRequest tt).

(* Operation 65: IF the assignee reference EQUALS blank THEN [Release] MUST answer invalid-request. *)
Definition operation_65 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* Operation 65: the assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = true ->
    release rt reads taskRef assigneeRef = inl (grace.assignment_seam.ReleaseRejection_InvalidRequest tt).

(* Operation 66: IF the active assignment of the task reference carries an assignee reference other than the assignee reference of the call THEN [Release] MUST answer not-held. *)
Definition operation_66 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* not Operation 64: the task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = false ->
    (* not Operation 65: the assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt assigneeRef = false ->
    (* Operation 66: the active assignment of the task reference carries an assignee reference other than the assignee reference of the call *)
    (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_taskRef o = taskRef /\ grace.assignment.assignment_assigneeRef o <> assigneeRef /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt)) ->
    release rt reads taskRef assigneeRef = inl (grace.assignment_seam.ReleaseRejection_NotHeld tt).

(* Operation 14: IF no assignment EXISTS for the assignment id THEN [Reassign] MUST answer not-known. *)
Definition operation_14 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string),
    (* Operation 14: no assignment EXISTS for the assignment id *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) (grace.assignment_seam.read_assignments reads) ->
    reassign rt reads assignmentId newAssigneeRef = inl (grace.assignment_seam.ReassignRejection_NotKnown tt).

(* Operation 15: IF the assignment's status EQUALS recalled THEN [Reassign] MUST answer not-active. *)
Definition operation_15 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* Operation 15: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Recalled tt) ->
    reassign rt reads assignmentId newAssigneeRef = inl (grace.assignment_seam.ReassignRejection_NotActive tt).

(* Operation 16: IF the assignment's status EQUALS transferred THEN [Reassign] MUST answer not-active. *)
Definition operation_16 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* Operation 16: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Transferred tt) ->
    reassign rt reads assignmentId newAssigneeRef = inl (grace.assignment_seam.ReassignRejection_NotActive tt).

(* Operation 17: IF new assignee reference EQUALS blank THEN [Reassign] MUST answer invalid-request. *)
Definition operation_17 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 15: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 16: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    (* Operation 17: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = true ->
    reassign rt reads assignmentId newAssigneeRef = inl (grace.assignment_seam.ReassignRejection_InvalidRequest tt).

(* Operation 57: IF no active assignment EXISTS for the task reference THEN [Reassign For Task] MUST answer not-known. *)
Definition operation_57 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (newAssigneeRef : string),
    (* Operation 57: no active assignment EXISTS for the task reference *)
    ~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    reassignForTask rt reads taskRef newAssigneeRef = inl (grace.assignment_seam.ReassignForTaskRejection_NotKnown tt).

(* Operation 58: IF new assignee reference EQUALS blank THEN [Reassign For Task] MUST answer invalid-request. *)
Definition operation_58 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* the assignment the call addresses: the first active assignment of the read's assignments that carries the task reference the call carries (Operation 57) *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => ~ (grace.assignment.assignment_status r = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef r = taskRef)) before ->
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Active tt) ->
    grace.assignment.assignment_taskRef assignment = taskRef ->
    (* Operation 58: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = true ->
    reassignForTask rt reads taskRef newAssigneeRef = inl (grace.assignment_seam.ReassignForTaskRejection_InvalidRequest tt).


End AnyBuild.