(* Generated from library/atoms/assignment.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.assignment_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.assignment grace.assignment_seam grace.assignment_service.
Require hydra.core.lib.ordering.   (* Hydra's order, which the printed service does not load *)
Require Import Stdlib.Sorting.Sorted.   (* a list in one strict order *)

(* Invariant 1.1: Two active assignments MUST NOT share a task reference. Owed by the atom's invariants: a later form proves that every action keeps it. *)
Definition invariant_1_1 (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) : Prop :=
  forall a b : grace.assignment.Assignment, In a (grace.assignment_seam.read_assignments reads) -> In b (grace.assignment_seam.read_assignments reads) -> grace.assignment.assignment_status a = (grace.assignment.AssignmentState_Active tt) -> grace.assignment.assignment_status b = (grace.assignment.AssignmentState_Active tt) -> grace.assignment.assignment_taskRef a = grace.assignment.assignment_taskRef b -> a = b.

(* Execution Contract Database 8: a read lists each assignment once, no two entries of it carry one assignment id. Owed by the store: a write keeps it, which no statement of this folder says. *)
Definition assignment_ids_listed_once (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) : Prop :=
  NoDup (List.map (fun o : grace.assignment.Assignment => grace.assignment.assignment_assignmentId o) (grace.assignment_seam.read_assignments reads)).

(* Execution Contract Read 5: a read lists each assignment in the order of its recording commit, the commit that first wrote it. Owed by the store; the assignments carry no recording commit, so it is a premise by name and says nothing
   over them: it is what a place in the read stands for. *)
Definition assignments_read_by_commit (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) : Prop := True.

Section AnyBuild.
Variable activeFor : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.ActiveForOutcome).
Variable historyFor : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.HistoryForOutcome).
Variable readAssignment : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.ReadAssignmentOutcome).
Variable recall : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (grace.assignment_seam.RecallRejection) (grace.assignment_seam.RecallOutcome).
Variable recallForTask : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.RecallForTaskOutcome).

(* Operation 39: [Recall] MUST answer ok. *)
Definition operation_39 : Prop :=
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
      (* Operation 39: the call answers ok *)
      grace.assignment_seam.recallOutcome_answer out = "ok"%string.

(* Operation 51: [Recall For Task] MUST answer ok. *)
Definition operation_51 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string),
    (* an admitted call *)
    exists out : grace.assignment_seam.RecallForTaskOutcome,
      recallForTask rt reads taskRef = inr out /\
      (* Operation 51: the call answers ok *)
      grace.assignment_seam.recallForTaskOutcome_answer out = "ok"%string.

(* Operation 25: [Active For] MUST answer the active assignment for the task reference. *)
Definition operation_25 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (o : grace.assignment.Assignment),
    (* an admitted call *)
    (* owed by the atom's invariants: Invariant 1.1 *)
    invariant_1_1 rt reads ->
    (* any active assignment the read holds carrying the task reference the call carries *)
    In o (grace.assignment_seam.read_assignments reads) ->
    grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) ->
    grace.assignment.assignment_taskRef o = taskRef ->
    exists out : grace.assignment_seam.ActiveForOutcome,
      activeFor rt reads taskRef = inr out /\
      (* Operation 25: the call answers assignment, carrying that assignment *)
      grace.assignment_seam.activeForOutcome_answer out = (grace.assignment_seam.ActiveForAnswer_Assignment o).

(* Operation 26: [Active For] MUST answer none for a task reference with no active assignment, a blank one included. *)
Definition operation_26 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string),
    (* an admitted call *)
    (* Operation 26: no active assignment the read holds carries the task reference the call carries *)
    ~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    exists out : grace.assignment_seam.ActiveForOutcome,
      activeFor rt reads taskRef = inr out /\
      (* Operation 26: the call answers none *)
      grace.assignment_seam.activeForOutcome_answer out = (grace.assignment_seam.ActiveForAnswer_None tt).

(* Operation 27: [History For] MUST answer EVERY assignment carrying the task reference, none for a blank one. *)
Definition operation_27 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string),
    (* an admitted call *)
    exists out : grace.assignment_seam.HistoryForOutcome,
      historyFor rt reads taskRef = inr out /\
      (* Operation 27: the assignments answered are those the read holds carrying the task reference the call carries, every one, a blank one included as any other value *)
      (forall t : grace.assignment.Assignment, In t (grace.assignment_seam.read_assignments reads) -> grace.assignment.assignment_taskRef t = taskRef -> In t (grace.assignment_seam.historyForOutcome_answer out)) /\
      (forall t : grace.assignment.Assignment, In t (grace.assignment_seam.historyForOutcome_answer out) -> In t (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_taskRef t = taskRef).

(* Operation 28: [History For] MUST order the answer by assignment instant, earliest first. Operation 28a: [History For] MUST order two assignments sharing an assignment instant by recording commit, earliest first. *)
Definition operation_28 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string),
    (* an admitted call *)
    (* owed by the store: Execution Contract Database 8: a read lists each assignment once, no two entries of it carry one assignment id *)
    assignment_ids_listed_once rt reads ->
    (* owed by the store: Execution Contract Read 5: a read lists each assignment in the order of its recording commit, the commit that first wrote it *)
    assignments_read_by_commit rt reads ->
    exists out : grace.assignment_seam.HistoryForOutcome,
      historyFor rt reads taskRef = inr out /\
      (* Operation 28: the assignments answered are strictly in order: one with an earlier assignment instant, or with the same and an earlier place in the read (Operation 28a: the place is the recording commit's) *)
      Stdlib.Sorting.Sorted.StronglySorted (fun a b : grace.assignment.Assignment => hydra.core.lib.ordering.lt (grace.assignment_seam.runtime_instantKey rt (grace.assignment.assignment_assignedAt a)) (grace.assignment_seam.runtime_instantKey rt (grace.assignment.assignment_assignedAt b)) = true \/ (hydra.core.lib.ordering.lt (grace.assignment_seam.runtime_instantKey rt (grace.assignment.assignment_assignedAt b)) (grace.assignment_seam.runtime_instantKey rt (grace.assignment.assignment_assignedAt a)) = false /\ exists p m q : list grace.assignment.Assignment, grace.assignment_seam.read_assignments reads = p ++ a :: m ++ b :: q)) (grace.assignment_seam.historyForOutcome_answer out).

(* Operation 54: IF an assignment carries the assignment id THEN [Read Assignment] MUST answer the assignment. *)
Definition operation_54 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment),
    (* an admitted call *)
    (* Operation 54: an assignment carries the assignment id; the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    exists out : grace.assignment_seam.ReadAssignmentOutcome,
      readAssignment rt reads assignmentId = inr out /\
      (* Operation 54: the call answers assignment, carrying the assignment the call addresses *)
      grace.assignment_seam.readAssignmentOutcome_answer out = (grace.assignment_seam.ReadAssignmentAnswer_Assignment assignment).

(* Operation 55: IF no assignment carries the assignment id THEN [Read Assignment] MUST answer none, a blank or malformed assignment id included (Execution Contract Query 5). *)
Definition operation_55 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string),
    (* an admitted call *)
    (* Operation 55: no assignment carries the assignment id *)
    ~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_assignmentId o = assignmentId) ->
    exists out : grace.assignment_seam.ReadAssignmentOutcome,
      readAssignment rt reads assignmentId = inr out /\
      (* Operation 55: the call answers none *)
      grace.assignment_seam.readAssignmentOutcome_answer out = (grace.assignment_seam.ReadAssignmentAnswer_None tt).


End AnyBuild.