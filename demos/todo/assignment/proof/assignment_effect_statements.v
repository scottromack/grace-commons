(* Generated from library/atoms/assignment.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.assignment_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.assignment grace.assignment_seam grace.assignment_service.

(* Invariant 1.1: Two active assignments MUST NOT share a task reference. Owed by the atom's invariants: a later form proves that every action keeps it. *)
Definition invariant_1_1 (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) : Prop :=
  forall a b : grace.assignment.Assignment, In a (grace.assignment_seam.read_assignments reads) -> In b (grace.assignment_seam.read_assignments reads) -> grace.assignment.assignment_status a = (grace.assignment.AssignmentState_Active tt) -> grace.assignment.assignment_status b = (grace.assignment.AssignmentState_Active tt) -> grace.assignment.assignment_taskRef a = grace.assignment.assignment_taskRef b -> a = b.

Section AnyBuild.
Variable assign : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.AssignRejection) (grace.assignment_seam.AssignOutcome).
Variable reassign : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReassignRejection) (grace.assignment_seam.ReassignOutcome).
Variable reassignForTask : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReassignForTaskRejection) (grace.assignment_seam.ReassignForTaskOutcome).
Variable recall : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (grace.assignment_seam.RecallRejection) (grace.assignment_seam.RecallOutcome).
Variable recallForTask : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.RecallForTaskOutcome).
Variable release : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReleaseRejection) (grace.assignment_seam.ReleaseOutcome).

(* State 5: [Assign] MUST stamp assignment instant from the injected now. *)
Definition state_5 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* an admitted call *)
    (* not Operation 4: task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = false ->
    (* not Operation 5: assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt assigneeRef = false ->
    (* not Operation 6: an active assignment EXISTS for the task reference *)
    ~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    exists out : grace.assignment_seam.AssignOutcome,
      assign rt reads taskRef assigneeRef = inr out /\
      (* State 5: every assignment the call writes carries the assignment instant it is given, and it writes one at least *)
      (exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.assignOutcome_writes out)) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.assignOutcome_writes out) -> grace.assignment.assignment_assignedAt w = grace.assignment_seam.read_now reads).

(* State 6: [Recall] MUST stamp recall instant from the injected now. *)
Definition state_6 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 9: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 10: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    exists out : grace.assignment_seam.RecallOutcome,
      recall rt reads assignmentId = inr out /\
      (* State 6: every assignment the call writes carries the recall instant it is given, and it writes one at least *)
      (exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.recallOutcome_writes out)) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.recallOutcome_writes out) -> grace.assignment.assignment_recalledAt w = Some (grace.assignment_seam.read_now reads)).

(* State 7: [Reassign] MUST stamp transfer instant from the injected now. *)
Definition state_7 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 15: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 16: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    (* not Operation 17: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = false ->
    (* not Execution Contract Input 3: the assignment id is malformed OR the new assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt assignmentId = false ->
    grace.assignment_seam.runtime_isMalformed rt newAssigneeRef = false ->
    (* Capability requirement 5: the host supplies an assignment id no assignment has carried *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> grace.assignment_seam.read_allocatedAssignmentId reads) (grace.assignment_seam.read_assignments reads) ->
    exists out : grace.assignment_seam.ReassignOutcome,
      reassign rt reads assignmentId newAssigneeRef = inr out /\
      (* State 7: the old assignment, under the key the call addresses, carries the transfer instant it is given *)
      (exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignOutcome_writes out) /\ grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId assignment) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignOutcome_writes out) -> grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId assignment -> grace.assignment.assignment_transferredAt w = Some (grace.assignment_seam.read_now reads)).

(* Operation 40, for [Assign]: [Assign], [Recall], [Reassign] and [Reassign For Task] MUST append one assignment events record through the atom's journal need for EVERY admitted call. *)
Definition operation_40_assign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* an admitted call *)
    (* not Operation 4: task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = false ->
    (* not Operation 5: assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt assigneeRef = false ->
    (* not Operation 6: an active assignment EXISTS for the task reference *)
    ~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    exists out : grace.assignment_seam.AssignOutcome,
      assign rt reads taskRef assigneeRef = inr out /\
      (* Operation 40: the call appends exactly one assignment events record *)
      List.length (List.filter (fun w => match w with grace.assignment_seam.Write_Append _ => true | _ => false end) (grace.assignment_seam.assignOutcome_writes out)) = 1.

(* Operation 40, for [Recall]: [Assign], [Recall], [Reassign] and [Reassign For Task] MUST append one assignment events record through the atom's journal need for EVERY admitted call. *)
Definition operation_40_recall : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 9: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 10: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    exists out : grace.assignment_seam.RecallOutcome,
      recall rt reads assignmentId = inr out /\
      (* Operation 40: the call appends exactly one assignment events record *)
      List.length (List.filter (fun w => match w with grace.assignment_seam.Write_Append _ => true | _ => false end) (grace.assignment_seam.recallOutcome_writes out)) = 1.

(* Operation 40, for [Reassign]: [Assign], [Recall], [Reassign] and [Reassign For Task] MUST append one assignment events record through the atom's journal need for EVERY admitted call. *)
Definition operation_40_reassign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 15: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 16: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    (* not Operation 17: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = false ->
    (* not Execution Contract Input 3: the assignment id is malformed OR the new assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt assignmentId = false ->
    grace.assignment_seam.runtime_isMalformed rt newAssigneeRef = false ->
    exists out : grace.assignment_seam.ReassignOutcome,
      reassign rt reads assignmentId newAssigneeRef = inr out /\
      (* Operation 40: the call appends exactly one assignment events record *)
      List.length (List.filter (fun w => match w with grace.assignment_seam.Write_Append _ => true | _ => false end) (grace.assignment_seam.reassignOutcome_writes out)) = 1.

(* Operation 40, for [Reassign For Task]: [Assign], [Recall], [Reassign] and [Reassign For Task] MUST append one assignment events record through the atom's journal need for EVERY admitted call. *)
Definition operation_40_reassign_for_task : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first active assignment of the read's assignments that carries the task reference the call carries (Operation 57) *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => ~ (grace.assignment.assignment_status r = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef r = taskRef)) before ->
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Active tt) ->
    grace.assignment.assignment_taskRef assignment = taskRef ->
    (* not Operation 58: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the new assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt newAssigneeRef = false ->
    exists out : grace.assignment_seam.ReassignForTaskOutcome,
      reassignForTask rt reads taskRef newAssigneeRef = inr out /\
      (* Operation 40: the call appends exactly one assignment events record *)
      List.length (List.filter (fun w => match w with grace.assignment_seam.Write_Append _ => true | _ => false end) (grace.assignment_seam.reassignForTaskOutcome_writes out)) = 1.

(* Operation 72, for [Assign]: An assignment events record an admitted [Assign], [Recall], [Recall For Task] and [Release] appends MUST carry the action AND the assignment as the call leaves the assignment. *)
Definition operation_72_assign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* an admitted call *)
    (* not Operation 4: task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = false ->
    (* not Operation 5: assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt assigneeRef = false ->
    (* not Operation 6: an active assignment EXISTS for the task reference *)
    ~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    exists out : grace.assignment_seam.AssignOutcome,
      assign rt reads taskRef assigneeRef = inr out /\
      (* Operation 72: every record the call appends carries the action's name and an assignment the call writes, as the call leaves it *)
      (forall e : grace.assignment_seam.Event, In (grace.assignment_seam.Write_Append e) (grace.assignment_seam.assignOutcome_writes out) -> grace.assignment_seam.event_action e = "Assign"%string /\ In (grace.assignment_seam.Write_Record (grace.assignment_seam.event_assignment e)) (grace.assignment_seam.assignOutcome_writes out)).

(* Operation 72, for [Recall]: An assignment events record an admitted [Assign], [Recall], [Recall For Task] and [Release] appends MUST carry the action AND the assignment as the call leaves the assignment. *)
Definition operation_72_recall : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 9: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 10: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    exists out : grace.assignment_seam.RecallOutcome,
      recall rt reads assignmentId = inr out /\
      (* Operation 72: every record the call appends carries the action's name and an assignment the call writes, as the call leaves it *)
      (forall e : grace.assignment_seam.Event, In (grace.assignment_seam.Write_Append e) (grace.assignment_seam.recallOutcome_writes out) -> grace.assignment_seam.event_action e = "Recall"%string /\ In (grace.assignment_seam.Write_Record (grace.assignment_seam.event_assignment e)) (grace.assignment_seam.recallOutcome_writes out)).

(* Operation 72, for [Recall For Task]: An assignment events record an admitted [Assign], [Recall], [Recall For Task] and [Release] appends MUST carry the action AND the assignment as the call leaves the assignment. *)
Definition operation_72_recall_for_task : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string),
    (* an admitted call *)
    (* not Operation 52: no active assignment EXISTS for the task reference *)
    (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    exists out : grace.assignment_seam.RecallForTaskOutcome,
      recallForTask rt reads taskRef = inr out /\
      (* Operation 72: every record the call appends carries the action's name and an assignment the call writes, as the call leaves it *)
      (forall e : grace.assignment_seam.Event, In (grace.assignment_seam.Write_Append e) (grace.assignment_seam.recallForTaskOutcome_writes out) -> grace.assignment_seam.event_action e = "Recall For Task"%string /\ In (grace.assignment_seam.Write_Record (grace.assignment_seam.event_assignment e)) (grace.assignment_seam.recallForTaskOutcome_writes out)).

(* Operation 72, for [Release]: An assignment events record an admitted [Assign], [Recall], [Recall For Task] and [Release] appends MUST carry the action AND the assignment as the call leaves the assignment. *)
Definition operation_72_release : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* an admitted call *)
    (* not Operation 64: the task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = false ->
    (* not Operation 65: the assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt assigneeRef = false ->
    (* not Operation 66: the active assignment of the task reference carries an assignee reference other than the assignee reference of the call *)
    ~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_taskRef o = taskRef /\ grace.assignment.assignment_assigneeRef o <> assigneeRef /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt)) ->
    (* not Operation 70: no active assignment EXISTS for the task reference *)
    (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    exists out : grace.assignment_seam.ReleaseOutcome,
      release rt reads taskRef assigneeRef = inr out /\
      (* Operation 72: every record the call appends carries the action's name and an assignment the call writes, as the call leaves it *)
      (forall e : grace.assignment_seam.Event, In (grace.assignment_seam.Write_Append e) (grace.assignment_seam.releaseOutcome_writes out) -> grace.assignment_seam.event_action e = "Release"%string /\ In (grace.assignment_seam.Write_Record (grace.assignment_seam.event_assignment e)) (grace.assignment_seam.releaseOutcome_writes out)).

(* Operation 73, for [Reassign]: An assignment events record an admitted [Reassign] and [Reassign For Task] appends MUST carry the action AND the old assignment as the call leaves the old assignment. *)
Definition operation_73_reassign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 15: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 16: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    (* not Operation 17: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = false ->
    (* not Execution Contract Input 3: the assignment id is malformed OR the new assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt assignmentId = false ->
    grace.assignment_seam.runtime_isMalformed rt newAssigneeRef = false ->
    exists out : grace.assignment_seam.ReassignOutcome,
      reassign rt reads assignmentId newAssigneeRef = inr out /\
      (* Operation 73: every record the call appends carries the action's name and an assignment the call writes, as the call leaves it, the assignment the call addresses (the old one, not the new one it makes beside it) *)
      (forall e : grace.assignment_seam.Event, In (grace.assignment_seam.Write_Append e) (grace.assignment_seam.reassignOutcome_writes out) -> grace.assignment_seam.event_action e = "Reassign"%string /\ In (grace.assignment_seam.Write_Record (grace.assignment_seam.event_assignment e)) (grace.assignment_seam.reassignOutcome_writes out) /\ grace.assignment.assignment_assignmentId (grace.assignment_seam.event_assignment e) = assignmentId).

(* Operation 73, for [Reassign For Task]: An assignment events record an admitted [Reassign] and [Reassign For Task] appends MUST carry the action AND the old assignment as the call leaves the old assignment. *)
Definition operation_73_reassign_for_task : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first active assignment of the read's assignments that carries the task reference the call carries (Operation 57) *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => ~ (grace.assignment.assignment_status r = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef r = taskRef)) before ->
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Active tt) ->
    grace.assignment.assignment_taskRef assignment = taskRef ->
    (* not Operation 58: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the new assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt newAssigneeRef = false ->
    exists out : grace.assignment_seam.ReassignForTaskOutcome,
      reassignForTask rt reads taskRef newAssigneeRef = inr out /\
      (* Operation 73: every record the call appends carries the action's name and an assignment the call writes, as the call leaves it, the assignment the call addresses (the old one, not the new one it makes beside it) *)
      (forall e : grace.assignment_seam.Event, In (grace.assignment_seam.Write_Append e) (grace.assignment_seam.reassignForTaskOutcome_writes out) -> grace.assignment_seam.event_action e = "Reassign For Task"%string /\ In (grace.assignment_seam.Write_Record (grace.assignment_seam.event_assignment e)) (grace.assignment_seam.reassignForTaskOutcome_writes out) /\ grace.assignment.assignment_assignmentId (grace.assignment_seam.event_assignment e) = grace.assignment.assignment_assignmentId assignment).

(* Operation 1: [Assign] MUST record EXACTLY ONE assignment per successful call. *)
Definition operation_1 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* an admitted call *)
    (* not Operation 4: task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = false ->
    (* not Operation 5: assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt assigneeRef = false ->
    (* not Operation 6: an active assignment EXISTS for the task reference *)
    ~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    exists out : grace.assignment_seam.AssignOutcome,
      assign rt reads taskRef assigneeRef = inr out /\
      (* Operation 1: the call writes exactly one assignment *)
      List.length (List.filter (fun w => match w with grace.assignment_seam.Write_Record _ => true | _ => false end) (grace.assignment_seam.assignOutcome_writes out)) = 1.

(* Operation 2: [Assign] MUST stand the assignment in active. *)
Definition operation_2 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* an admitted call *)
    (* not Operation 4: task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = false ->
    (* not Operation 5: assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt assigneeRef = false ->
    (* not Operation 6: an active assignment EXISTS for the task reference *)
    ~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    exists out : grace.assignment_seam.AssignOutcome,
      assign rt reads taskRef assigneeRef = inr out /\
      (* Operation 2: every assignment the call writes stands in active, and it writes one at least *)
      (exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.assignOutcome_writes out)) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.assignOutcome_writes out) -> grace.assignment.assignment_status w = (grace.assignment.AssignmentState_Active tt)).

(* Operation 11: [Recall] MUST stand the assignment in recalled (Operation 9, Operation 10). *)
Definition operation_11 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 9: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 10: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    exists out : grace.assignment_seam.RecallOutcome,
      recall rt reads assignmentId = inr out /\
      (* Operation 11: every assignment the call writes stands in recalled, and it writes one at least *)
      (exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.recallOutcome_writes out)) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.recallOutcome_writes out) -> grace.assignment.assignment_status w = (grace.assignment.AssignmentState_Recalled tt)).

(* Operation 12: [Recall] MUST leave the assignment's task reference with no active assignment. *)
Definition operation_12 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* owed by the atom's invariants: Invariant 1.1 *)
    invariant_1_1 rt reads ->
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 9: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 10: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    exists out : grace.assignment_seam.RecallOutcome,
      recall rt reads assignmentId = inr out /\
      (* Operation 12: every active assignment the read holds carrying the task reference of the assignment the call addresses is written under its key out of active, and none the call writes carrying it stands in active *)
      (forall t : grace.assignment.Assignment, In t (grace.assignment_seam.read_assignments reads) -> grace.assignment.assignment_status t = (grace.assignment.AssignmentState_Active tt) -> grace.assignment.assignment_taskRef t = grace.assignment.assignment_taskRef assignment -> exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.recallOutcome_writes out) /\ grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId t /\ grace.assignment.assignment_status w <> (grace.assignment.AssignmentState_Active tt)) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.recallOutcome_writes out) -> grace.assignment.assignment_taskRef w = grace.assignment.assignment_taskRef assignment -> grace.assignment.assignment_status w <> (grace.assignment.AssignmentState_Active tt)).

(* Operation 49: IF an active assignment EXISTS for the task reference THEN [Recall For Task] MUST stand the assignment in recalled. *)
Definition operation_49 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string),
    (* an admitted call *)
    (* not Operation 52: no active assignment EXISTS for the task reference *)
    (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    exists out : grace.assignment_seam.RecallForTaskOutcome,
      recallForTask rt reads taskRef = inr out /\
      (* Operation 49: every assignment the call writes stands in recalled, and it writes one at least *)
      (exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.recallForTaskOutcome_writes out)) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.recallForTaskOutcome_writes out) -> grace.assignment.assignment_status w = (grace.assignment.AssignmentState_Recalled tt)).

(* Operation 50: IF [Recall For Task] stands an assignment in recalled THEN [Recall For Task] MUST stamp the assignment's recall instant from the injected now. *)
Definition operation_50 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string),
    (* an admitted call *)
    (* not Operation 52: no active assignment EXISTS for the task reference *)
    (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    exists out : grace.assignment_seam.RecallForTaskOutcome,
      recallForTask rt reads taskRef = inr out /\
      (* Operation 50: every assignment the call writes standing in recalled carries the recall instant it is given *)
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.recallForTaskOutcome_writes out) -> grace.assignment.assignment_status w = (grace.assignment.AssignmentState_Recalled tt) -> grace.assignment.assignment_recalledAt w = Some (grace.assignment_seam.read_now reads)).

(* Operation 53: IF [Recall For Task] stands an assignment in recalled THEN [Recall For Task] MUST append one assignment events record through the atom's journal need. *)
Definition operation_53 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string),
    (* an admitted call *)
    (* not Operation 52: no active assignment EXISTS for the task reference *)
    (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    exists out : grace.assignment_seam.RecallForTaskOutcome,
      recallForTask rt reads taskRef = inr out /\
      (* Operation 53: one assignment events record for every assignment the call writes standing in recalled, and as many *)
      List.length (List.filter (fun w => match w with grace.assignment_seam.Write_Append _ => true | _ => false end) (grace.assignment_seam.recallForTaskOutcome_writes out)) = List.length (List.filter (fun x => match x with grace.assignment_seam.Write_Record y => match grace.assignment.assignment_status y with grace.assignment.AssignmentState_Recalled _ => true | _ => false end | _ => false end) (grace.assignment_seam.recallForTaskOutcome_writes out)).

(* Operation 67: IF the active assignment of the task reference carries the assignee reference of the call THEN [Release] MUST stand the assignment in recalled. *)
Definition operation_67 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* an admitted call *)
    (* not Operation 64: the task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = false ->
    (* not Operation 65: the assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt assigneeRef = false ->
    (* not Operation 66: the active assignment of the task reference carries an assignee reference other than the assignee reference of the call *)
    ~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_taskRef o = taskRef /\ grace.assignment.assignment_assigneeRef o <> assigneeRef /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt)) ->
    (* not Operation 70: no active assignment EXISTS for the task reference *)
    (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    (* Operation 67: the active assignment of the task reference carries the assignee reference of the call *)
    (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_taskRef o = taskRef /\ grace.assignment.assignment_assigneeRef o = assigneeRef /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt)) ->
    exists out : grace.assignment_seam.ReleaseOutcome,
      release rt reads taskRef assigneeRef = inr out /\
      (* Operation 67: every assignment the call writes stands in recalled, and it writes one at least *)
      (exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.releaseOutcome_writes out)) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.releaseOutcome_writes out) -> grace.assignment.assignment_status w = (grace.assignment.AssignmentState_Recalled tt)).

(* Operation 68: IF [Release] stands an assignment in recalled THEN [Release] MUST stamp the assignment's recall instant from the injected now. *)
Definition operation_68 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* an admitted call *)
    (* not Operation 64: the task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = false ->
    (* not Operation 65: the assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt assigneeRef = false ->
    (* not Operation 66: the active assignment of the task reference carries an assignee reference other than the assignee reference of the call *)
    ~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_taskRef o = taskRef /\ grace.assignment.assignment_assigneeRef o <> assigneeRef /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt)) ->
    (* not Operation 70: no active assignment EXISTS for the task reference *)
    (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    exists out : grace.assignment_seam.ReleaseOutcome,
      release rt reads taskRef assigneeRef = inr out /\
      (* Operation 68: every assignment the call writes standing in recalled carries the recall instant it is given *)
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.releaseOutcome_writes out) -> grace.assignment.assignment_status w = (grace.assignment.AssignmentState_Recalled tt) -> grace.assignment.assignment_recalledAt w = Some (grace.assignment_seam.read_now reads)).

(* Operation 69: IF [Release] stands an assignment in recalled THEN [Release] MUST append one assignment events record through the atom's journal need. *)
Definition operation_69 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* an admitted call *)
    (* not Operation 64: the task reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt taskRef = false ->
    (* not Operation 65: the assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt assigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt assigneeRef = false ->
    (* not Operation 66: the active assignment of the task reference carries an assignee reference other than the assignee reference of the call *)
    ~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_taskRef o = taskRef /\ grace.assignment.assignment_assigneeRef o <> assigneeRef /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt)) ->
    (* not Operation 70: no active assignment EXISTS for the task reference *)
    (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    exists out : grace.assignment_seam.ReleaseOutcome,
      release rt reads taskRef assigneeRef = inr out /\
      (* Operation 69: one assignment events record for every assignment the call writes standing in recalled, and as many *)
      List.length (List.filter (fun w => match w with grace.assignment_seam.Write_Append _ => true | _ => false end) (grace.assignment_seam.releaseOutcome_writes out)) = List.length (List.filter (fun x => match x with grace.assignment_seam.Write_Record y => match grace.assignment.assignment_status y with grace.assignment.AssignmentState_Recalled _ => true | _ => false end | _ => false end) (grace.assignment_seam.releaseOutcome_writes out)).

(* Operation 18: [Reassign] MUST stand the old assignment in transferred. *)
Definition operation_18 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 15: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 16: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    (* not Operation 17: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = false ->
    (* not Execution Contract Input 3: the assignment id is malformed OR the new assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt assignmentId = false ->
    grace.assignment_seam.runtime_isMalformed rt newAssigneeRef = false ->
    (* Capability requirement 5: the host supplies an assignment id no assignment has carried *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> grace.assignment_seam.read_allocatedAssignmentId reads) (grace.assignment_seam.read_assignments reads) ->
    exists out : grace.assignment_seam.ReassignOutcome,
      reassign rt reads assignmentId newAssigneeRef = inr out /\
      (* Operation 18: the call writes the old assignment, under another key than the one it addresses, and it carries the status the rule names *)
      (exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignOutcome_writes out) /\ grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId assignment) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignOutcome_writes out) -> grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId assignment -> grace.assignment.assignment_status w = (grace.assignment.AssignmentState_Transferred tt)).

(* Operation 19: [Reassign] MUST record EXACTLY ONE active assignment for the old assignment's task reference. *)
Definition operation_19 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 15: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 16: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    (* not Operation 17: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = false ->
    (* not Execution Contract Input 3: the assignment id is malformed OR the new assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt assignmentId = false ->
    grace.assignment_seam.runtime_isMalformed rt newAssigneeRef = false ->
    (* Capability requirement 5: the host supplies an assignment id no assignment has carried *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> grace.assignment_seam.read_allocatedAssignmentId reads) (grace.assignment_seam.read_assignments reads) ->
    exists out : grace.assignment_seam.ReassignOutcome,
      reassign rt reads assignmentId newAssigneeRef = inr out /\
      (* Operation 19: the call writes exactly one assignment under another key than the one it addresses, the new assignment, and it carries the status, the old assignment's task reference the rule names *)
      List.length (List.filter (fun x => match x with grace.assignment_seam.Write_Record y => negb (String.eqb (grace.assignment.assignment_assignmentId y) (grace.assignment.assignment_assignmentId assignment)) | _ => false end) (grace.assignment_seam.reassignOutcome_writes out)) = 1 /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignOutcome_writes out) -> grace.assignment.assignment_assignmentId w <> grace.assignment.assignment_assignmentId assignment -> grace.assignment.assignment_status w = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef w = grace.assignment.assignment_taskRef assignment).

(* Operation 30b: [Reassign] MUST stamp the new assignment's assignment instant from the injected now. *)
Definition operation_30b : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 15: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 16: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    (* not Operation 17: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = false ->
    (* not Execution Contract Input 3: the assignment id is malformed OR the new assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt assignmentId = false ->
    grace.assignment_seam.runtime_isMalformed rt newAssigneeRef = false ->
    (* Capability requirement 5: the host supplies an assignment id no assignment has carried *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> grace.assignment_seam.read_allocatedAssignmentId reads) (grace.assignment_seam.read_assignments reads) ->
    exists out : grace.assignment_seam.ReassignOutcome,
      reassign rt reads assignmentId newAssigneeRef = inr out /\
      (* Operation 30b: the new assignment, under another key than the one the call addresses, carries the assignment instant it is given *)
      (exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignOutcome_writes out) /\ grace.assignment.assignment_assignmentId w <> grace.assignment.assignment_assignmentId assignment) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignOutcome_writes out) -> grace.assignment.assignment_assignmentId w <> grace.assignment.assignment_assignmentId assignment -> grace.assignment.assignment_assignedAt w = grace.assignment_seam.read_now reads).

(* Operation 38: [Reassign] MUST set the new assignment's assignee reference to the new assignee reference. *)
Definition operation_38 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 15: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 16: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    (* not Operation 17: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = false ->
    (* not Execution Contract Input 3: the assignment id is malformed OR the new assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt assignmentId = false ->
    grace.assignment_seam.runtime_isMalformed rt newAssigneeRef = false ->
    (* Capability requirement 5: the host supplies an assignment id no assignment has carried *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> grace.assignment_seam.read_allocatedAssignmentId reads) (grace.assignment_seam.read_assignments reads) ->
    exists out : grace.assignment_seam.ReassignOutcome,
      reassign rt reads assignmentId newAssigneeRef = inr out /\
      (* Operation 38: the new assignment, under another key than the one the call addresses, carries the assignee reference it is given *)
      (exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignOutcome_writes out) /\ grace.assignment.assignment_assignmentId w <> grace.assignment.assignment_assignmentId assignment) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignOutcome_writes out) -> grace.assignment.assignment_assignmentId w <> grace.assignment.assignment_assignmentId assignment -> grace.assignment.assignment_assigneeRef w = newAssigneeRef).

(* Operation 59: [Reassign For Task] MUST stand the task reference's active assignment in transferred. *)
Definition operation_59 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first active assignment of the read's assignments that carries the task reference the call carries (Operation 57) *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => ~ (grace.assignment.assignment_status r = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef r = taskRef)) before ->
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Active tt) ->
    grace.assignment.assignment_taskRef assignment = taskRef ->
    (* not Operation 58: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the new assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt newAssigneeRef = false ->
    (* Capability requirement 5: the host supplies an assignment id no assignment has carried *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> grace.assignment_seam.read_allocatedAssignmentId reads) (grace.assignment_seam.read_assignments reads) ->
    exists out : grace.assignment_seam.ReassignForTaskOutcome,
      reassignForTask rt reads taskRef newAssigneeRef = inr out /\
      (* Operation 59: the old assignment, under the key the call addresses, stands in transferred *)
      (exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignForTaskOutcome_writes out) /\ grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId assignment) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignForTaskOutcome_writes out) -> grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId assignment -> grace.assignment.assignment_status w = (grace.assignment.AssignmentState_Transferred tt)).

(* Operation 60: [Reassign For Task] MUST record EXACTLY ONE active assignment for the task reference. *)
Definition operation_60 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first active assignment of the read's assignments that carries the task reference the call carries (Operation 57) *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => ~ (grace.assignment.assignment_status r = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef r = taskRef)) before ->
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Active tt) ->
    grace.assignment.assignment_taskRef assignment = taskRef ->
    (* not Operation 58: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the new assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt newAssigneeRef = false ->
    (* Capability requirement 5: the host supplies an assignment id no assignment has carried *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> grace.assignment_seam.read_allocatedAssignmentId reads) (grace.assignment_seam.read_assignments reads) ->
    exists out : grace.assignment_seam.ReassignForTaskOutcome,
      reassignForTask rt reads taskRef newAssigneeRef = inr out /\
      (* Operation 60: the call writes exactly one assignment under another key than the one it addresses, the new assignment, and it carries the status, the task reference the rule names *)
      List.length (List.filter (fun x => match x with grace.assignment_seam.Write_Record y => negb (String.eqb (grace.assignment.assignment_assignmentId y) (grace.assignment.assignment_assignmentId assignment)) | _ => false end) (grace.assignment_seam.reassignForTaskOutcome_writes out)) = 1 /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignForTaskOutcome_writes out) -> grace.assignment.assignment_assignmentId w <> grace.assignment.assignment_assignmentId assignment -> grace.assignment.assignment_status w = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef w = taskRef).

(* Operation 61: [Reassign For Task] MUST set the new assignment's assignee reference to the new assignee reference. *)
Definition operation_61 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first active assignment of the read's assignments that carries the task reference the call carries (Operation 57) *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => ~ (grace.assignment.assignment_status r = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef r = taskRef)) before ->
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Active tt) ->
    grace.assignment.assignment_taskRef assignment = taskRef ->
    (* not Operation 58: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the new assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt newAssigneeRef = false ->
    (* Capability requirement 5: the host supplies an assignment id no assignment has carried *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> grace.assignment_seam.read_allocatedAssignmentId reads) (grace.assignment_seam.read_assignments reads) ->
    exists out : grace.assignment_seam.ReassignForTaskOutcome,
      reassignForTask rt reads taskRef newAssigneeRef = inr out /\
      (* Operation 61: the new assignment, under another key than the one the call addresses, carries the assignee reference it is given *)
      (exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignForTaskOutcome_writes out) /\ grace.assignment.assignment_assignmentId w <> grace.assignment.assignment_assignmentId assignment) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignForTaskOutcome_writes out) -> grace.assignment.assignment_assignmentId w <> grace.assignment.assignment_assignmentId assignment -> grace.assignment.assignment_assigneeRef w = newAssigneeRef).

(* Operation 62: [Reassign For Task] MUST stamp the new assignment's assignment instant AND the old assignment's transfer instant from the injected now. *)
Definition operation_62 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first active assignment of the read's assignments that carries the task reference the call carries (Operation 57) *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => ~ (grace.assignment.assignment_status r = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef r = taskRef)) before ->
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Active tt) ->
    grace.assignment.assignment_taskRef assignment = taskRef ->
    (* not Operation 58: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = false ->
    (* not Execution Contract Input 3: the task ref is malformed OR the new assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt taskRef = false ->
    grace.assignment_seam.runtime_isMalformed rt newAssigneeRef = false ->
    (* Capability requirement 5: the host supplies an assignment id no assignment has carried *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> grace.assignment_seam.read_allocatedAssignmentId reads) (grace.assignment_seam.read_assignments reads) ->
    exists out : grace.assignment_seam.ReassignForTaskOutcome,
      reassignForTask rt reads taskRef newAssigneeRef = inr out /\
      (* Operation 62: the new assignment, under another key than the one the call addresses, carries the assignment instant it is given, and the old assignment, under the key the call addresses, carries the transfer instant it is given *)
      (exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignForTaskOutcome_writes out) /\ grace.assignment.assignment_assignmentId w <> grace.assignment.assignment_assignmentId assignment) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignForTaskOutcome_writes out) -> grace.assignment.assignment_assignmentId w <> grace.assignment.assignment_assignmentId assignment -> grace.assignment.assignment_assignedAt w = grace.assignment_seam.read_now reads) /\
      (exists w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignForTaskOutcome_writes out) /\ grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId assignment) /\
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignForTaskOutcome_writes out) -> grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId assignment -> grace.assignment.assignment_transferredAt w = Some (grace.assignment_seam.read_now reads)).

(* Execution Contract Input 4, for [Recall]: an admitted call records the inputs its record keeps. *)
Definition execution_contract_input_4_recall : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 9: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 10: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    exists out : grace.assignment_seam.RecallOutcome,
      recall rt reads assignmentId = inr out /\
      (* Execution Contract Input 4: every list the call writes carries the assignment id the call carries *)
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.recallOutcome_writes out) -> grace.assignment.assignment_assignmentId w = assignmentId).

(* Execution Contract Input 4, for [Reassign]: an admitted call records the inputs its record keeps. *)
Definition execution_contract_input_4_reassign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* not Operation 15: the assignment's status EQUALS recalled *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Recalled tt) ->
    (* not Operation 16: the assignment's status EQUALS transferred *)
    grace.assignment.assignment_status assignment <> (grace.assignment.AssignmentState_Transferred tt) ->
    (* not Operation 17: new assignee reference EQUALS blank *)
    grace.assignment_seam.runtime_isBlank rt newAssigneeRef = false ->
    (* not Execution Contract Input 3: the assignment id is malformed OR the new assignee ref is malformed *)
    grace.assignment_seam.runtime_isMalformed rt assignmentId = false ->
    grace.assignment_seam.runtime_isMalformed rt newAssigneeRef = false ->
    exists out : grace.assignment_seam.ReassignOutcome,
      reassign rt reads assignmentId newAssigneeRef = inr out /\
      (* Execution Contract Input 4: every list the call writes carries the assignment id the call carries *)
      (forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignOutcome_writes out) -> grace.assignment.assignment_assignmentId w = assignmentId).

(* Execution Contract Read 8, for [Assign]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_assign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string) (out : grace.assignment_seam.AssignOutcome),
    assign rt reads taskRef assigneeRef = inr out ->
    (* every write the call makes is one a rule of the action names: a record or a journal record *)
    forall w, In w (grace.assignment_seam.assignOutcome_writes out) -> (exists r : grace.assignment.Assignment, w = grace.assignment_seam.Write_Record r) \/ (exists e : grace.assignment_seam.Event, w = grace.assignment_seam.Write_Append e).

(* Execution Contract Read 8, for [Recall]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_recall : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (out : grace.assignment_seam.RecallOutcome),
    recall rt reads assignmentId = inr out ->
    (* every write the call makes is one a rule of the action names: a record or a journal record *)
    forall w, In w (grace.assignment_seam.recallOutcome_writes out) -> (exists r : grace.assignment.Assignment, w = grace.assignment_seam.Write_Record r) \/ (exists e : grace.assignment_seam.Event, w = grace.assignment_seam.Write_Append e).

(* Execution Contract Read 8, the fields, for [Recall]: a record the call writes under the key of the record it addresses keeps that record's value of each field no rule of the action names (assignment id, recall instant, status named). *)
Definition execution_contract_read_8_fields_recall : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment) (out : grace.assignment_seam.RecallOutcome),
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    recall rt reads assignmentId = inr out ->
    forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.recallOutcome_writes out) -> grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId assignment ->
      grace.assignment.assignment_taskRef w = grace.assignment.assignment_taskRef assignment /\ grace.assignment.assignment_assigneeRef w = grace.assignment.assignment_assigneeRef assignment /\ grace.assignment.assignment_assignedAt w = grace.assignment.assignment_assignedAt assignment /\ grace.assignment.assignment_transferredAt w = grace.assignment.assignment_transferredAt assignment.

(* Execution Contract Read 8, for [Recall For Task]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_recall_for_task : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (out : grace.assignment_seam.RecallForTaskOutcome),
    recallForTask rt reads taskRef = inr out ->
    (* every write the call makes is one a rule of the action names: a record or a journal record *)
    forall w, In w (grace.assignment_seam.recallForTaskOutcome_writes out) -> (exists r : grace.assignment.Assignment, w = grace.assignment_seam.Write_Record r) \/ (exists e : grace.assignment_seam.Event, w = grace.assignment_seam.Write_Append e).

(* Execution Contract Read 8, for [Release]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_release : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string) (out : grace.assignment_seam.ReleaseOutcome),
    release rt reads taskRef assigneeRef = inr out ->
    (* every write the call makes is one a rule of the action names: a record or a journal record *)
    forall w, In w (grace.assignment_seam.releaseOutcome_writes out) -> (exists r : grace.assignment.Assignment, w = grace.assignment_seam.Write_Record r) \/ (exists e : grace.assignment_seam.Event, w = grace.assignment_seam.Write_Append e).

(* Execution Contract Read 8, for [Reassign]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_reassign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (out : grace.assignment_seam.ReassignOutcome),
    reassign rt reads assignmentId newAssigneeRef = inr out ->
    (* every write the call makes is one a rule of the action names: a record or a journal record *)
    forall w, In w (grace.assignment_seam.reassignOutcome_writes out) -> (exists r : grace.assignment.Assignment, w = grace.assignment_seam.Write_Record r) \/ (exists e : grace.assignment_seam.Event, w = grace.assignment_seam.Write_Append e).

(* Execution Contract Read 8, the fields, for [Reassign]: a record the call writes under the key of the record it addresses keeps that record's value of each field no rule of the action names (assignment id, status, transfer instant named). *)
Definition execution_contract_read_8_fields_reassign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment) (out : grace.assignment_seam.ReassignOutcome),
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    (* Capability requirement 5: the host supplies an assignment id no assignment has carried *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> grace.assignment_seam.read_allocatedAssignmentId reads) (grace.assignment_seam.read_assignments reads) ->
    reassign rt reads assignmentId newAssigneeRef = inr out ->
    forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignOutcome_writes out) -> grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId assignment ->
      grace.assignment.assignment_taskRef w = grace.assignment.assignment_taskRef assignment /\ grace.assignment.assignment_assigneeRef w = grace.assignment.assignment_assigneeRef assignment /\ grace.assignment.assignment_assignedAt w = grace.assignment.assignment_assignedAt assignment /\ grace.assignment.assignment_recalledAt w = grace.assignment.assignment_recalledAt assignment.

(* Execution Contract Read 8, for [Reassign For Task]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_reassign_for_task : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (newAssigneeRef : string) (out : grace.assignment_seam.ReassignForTaskOutcome),
    reassignForTask rt reads taskRef newAssigneeRef = inr out ->
    (* every write the call makes is one a rule of the action names: a journal record or a record *)
    forall w, In w (grace.assignment_seam.reassignForTaskOutcome_writes out) -> (exists e : grace.assignment_seam.Event, w = grace.assignment_seam.Write_Append e) \/ (exists r : grace.assignment.Assignment, w = grace.assignment_seam.Write_Record r).

(* Execution Contract Read 8, the fields, for [Reassign For Task]: a record the call writes under the key of the record it addresses keeps that record's value of each field no rule of the action names (status, transfer instant named). *)
Definition execution_contract_read_8_fields_reassign_for_task : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment) (out : grace.assignment_seam.ReassignForTaskOutcome),
    (* the assignment the call addresses: the first active assignment of the read's assignments that carries the task reference the call carries (Operation 57) *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => ~ (grace.assignment.assignment_status r = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef r = taskRef)) before ->
    grace.assignment.assignment_status assignment = (grace.assignment.AssignmentState_Active tt) ->
    grace.assignment.assignment_taskRef assignment = taskRef ->
    (* Capability requirement 5: the host supplies an assignment id no assignment has carried *)
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> grace.assignment_seam.read_allocatedAssignmentId reads) (grace.assignment_seam.read_assignments reads) ->
    reassignForTask rt reads taskRef newAssigneeRef = inr out ->
    forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignForTaskOutcome_writes out) -> grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId assignment ->
      grace.assignment.assignment_taskRef w = grace.assignment.assignment_taskRef assignment /\ grace.assignment.assignment_assigneeRef w = grace.assignment.assignment_assigneeRef assignment /\ grace.assignment.assignment_assignedAt w = grace.assignment.assignment_assignedAt assignment /\ grace.assignment.assignment_recalledAt w = grace.assignment.assignment_recalledAt assignment.


End AnyBuild.