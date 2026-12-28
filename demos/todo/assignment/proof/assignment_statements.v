(* Generated from library/atoms/assignment.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.assignment_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.assignment grace.assignment_seam grace.assignment_service.

(* Operation 4: IF task reference EQUALS blank THEN [Assign] MUST answer invalid-request. *)
Definition operation_4 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* Operation 4: task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = true ->
    grace.assignment_service.assign rt reads taskRef assigneeRef = inl (grace.assignment_seam.AssignRejection_InvalidRequest tt).

(* Operation 5: IF assignee reference EQUALS blank THEN [Assign] MUST answer invalid-request. *)
Definition operation_5 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* Operation 5: assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = true ->
    grace.assignment_service.assign rt reads taskRef assigneeRef = inl (grace.assignment_seam.AssignRejection_InvalidRequest tt).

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
    grace.assignment_service.assign rt reads taskRef assigneeRef = inl (grace.assignment_seam.AssignRejection_AlreadyAssigned tt).

(* Operation 8: IF no assignment EXISTS for the assignment id THEN [Recall] MUST answer not-known. *)
Definition operation_8 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string),
    (* Operation 8: no assignment EXISTS for the assignment id *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) (grace.assignment_seam.read_assignments reads) ->
    grace.assignment_service.recall rt reads assignmentId = inl (grace.assignment_seam.RecallRejection_NotKnown tt).

(* Operation 9: IF the assignment's status EQUALS recalled THEN [Recall] MUST answer not-active. *)
Definition operation_9 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* Operation 9: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Recalled tt) ->
    grace.assignment_service.recall rt reads assignmentId = inl (grace.assignment_seam.RecallRejection_NotActive tt).

(* Operation 10: IF the assignment's status EQUALS transferred THEN [Recall] MUST answer not-active. *)
Definition operation_10 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* Operation 10: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Transferred tt) ->
    grace.assignment_service.recall rt reads assignmentId = inl (grace.assignment_seam.RecallRejection_NotActive tt).

(* Operation 64: IF the task reference EQUALS blank THEN [Release] MUST answer invalid-request. *)
Definition operation_64 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* Operation 64: the task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = true ->
    grace.assignment_service.release rt reads taskRef assigneeRef = inl (grace.assignment_seam.ReleaseRejection_InvalidRequest tt).

(* Operation 65: IF the assignee reference EQUALS blank THEN [Release] MUST answer invalid-request. *)
Definition operation_65 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* Operation 65: the assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = true ->
    grace.assignment_service.release rt reads taskRef assigneeRef = inl (grace.assignment_seam.ReleaseRejection_InvalidRequest tt).

(* Operation 14: IF no assignment EXISTS for the assignment id THEN [Reassign] MUST answer not-known. *)
Definition operation_14 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string),
    (* Operation 14: no assignment EXISTS for the assignment id *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) (grace.assignment_seam.read_assignments reads) ->
    grace.assignment_service.reassign rt reads assignmentId newAssigneeRef = inl (grace.assignment_seam.ReassignRejection_NotKnown tt).

(* Operation 15: IF the assignment's status EQUALS recalled THEN [Reassign] MUST answer not-active. *)
Definition operation_15 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* Operation 15: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Recalled tt) ->
    grace.assignment_service.reassign rt reads assignmentId newAssigneeRef = inl (grace.assignment_seam.ReassignRejection_NotActive tt).

(* Operation 16: IF the assignment's status EQUALS transferred THEN [Reassign] MUST answer not-active. *)
Definition operation_16 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* Operation 16: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Transferred tt) ->
    grace.assignment_service.reassign rt reads assignmentId newAssigneeRef = inl (grace.assignment_seam.ReassignRejection_NotActive tt).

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
    grace.assignment_service.reassign rt reads assignmentId newAssigneeRef = inl (grace.assignment_seam.ReassignRejection_InvalidRequest tt).
