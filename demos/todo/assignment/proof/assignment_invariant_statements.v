(* Generated from library/atoms/assignment.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.assignment_service), or any build of the action's type. Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.assignment grace.assignment_seam grace.assignment_service.
Require Import assignment_answer_statements.   (* the invariants the answers take as owed *)
Require Import host_laws.
Require hydra.core.lib.ordering.   (* Hydra's order, which the printed service does not load *)

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. *)
Definition put_assignments (rs : list (grace.assignment.Assignment)) (w : grace.assignment_seam.Write) : list (grace.assignment.Assignment) :=
  match w with
  | grace.assignment_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.assignment.assignment_assignmentId o) (grace.assignment.assignment_assignmentId r))) rs
  | grace.assignment_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.assignment.assignment_assignmentId o) k)) rs
  | _ => rs
  end.
Definition after (r : grace.assignment_seam.Read) (ws : list grace.assignment_seam.Write) : grace.assignment_seam.Read :=
  grace.assignment_seam.Build_Read (grace.assignment_seam.read_now r) (grace.assignment_seam.read_allocatedAssignmentId r) (List.fold_left put_assignments ws (grace.assignment_seam.read_assignments r)).

(* Invariant 6.1: Two assignments MUST NOT share an assignment id. *)
Definition invariant_6_1 (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) : Prop :=
  forall a b : grace.assignment.Assignment, In a (grace.assignment_seam.read_assignments reads) -> In b (grace.assignment_seam.read_assignments reads) -> grace.assignment.assignment_assignmentId a = grace.assignment.assignment_assignmentId b -> a = b.

(* Invariant 8.1: IF recall instant DOES NOT EQUAL blank THEN recall instant MUST NOT PRECEDE assignment instant. *)
Definition invariant_8_1 (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) : Prop :=
  forall (t : grace.assignment.Assignment) (x0 : string), In t (grace.assignment_seam.read_assignments reads) -> grace.assignment.assignment_recalledAt t = Some x0 -> hydra.core.lib.ordering.lt (grace.assignment_seam.runtime_instantKey rt x0) (grace.assignment_seam.runtime_instantKey rt (grace.assignment.assignment_assignedAt t)) = false.

(* Invariant 8.2: IF transfer instant DOES NOT EQUAL blank THEN transfer instant MUST NOT PRECEDE assignment instant. *)
Definition invariant_8_2 (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) : Prop :=
  forall (t : grace.assignment.Assignment) (x0 : string), In t (grace.assignment_seam.read_assignments reads) -> grace.assignment.assignment_transferredAt t = Some x0 -> hydra.core.lib.ordering.lt (grace.assignment_seam.runtime_instantKey rt x0) (grace.assignment_seam.runtime_instantKey rt (grace.assignment.assignment_assignedAt t)) = false.

Section AnyBuild.
Variable assign : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.AssignRejection) (grace.assignment_seam.AssignOutcome).
Variable reassign : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReassignRejection) (grace.assignment_seam.ReassignOutcome).
Variable reassignForTask : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReassignForTaskRejection) (grace.assignment_seam.ReassignForTaskOutcome).
Variable recall : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (grace.assignment_seam.RecallRejection) (grace.assignment_seam.RecallOutcome).
Variable recallForTask : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.RecallForTaskOutcome).
Variable release : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReleaseRejection) (grace.assignment_seam.ReleaseOutcome).

(* Invariant 1.1, kept by [Assign]: Two active assignments MUST NOT share a task reference. *)
Definition invariant_1_1_kept_by_assign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string) (out : grace.assignment_seam.AssignOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    assign rt reads taskRef assigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.assignment_seam.assignOutcome_writes out)).

(* Invariant 1.1, kept by [Recall]: Two active assignments MUST NOT share a task reference. *)
Definition invariant_1_1_kept_by_recall : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (out : grace.assignment_seam.RecallOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    recall rt reads assignmentId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.assignment_seam.recallOutcome_writes out)).

(* Invariant 1.1, kept by [Recall For Task]: Two active assignments MUST NOT share a task reference. *)
Definition invariant_1_1_kept_by_recall_for_task : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (out : grace.assignment_seam.RecallForTaskOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    recallForTask rt reads taskRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.assignment_seam.recallForTaskOutcome_writes out)).

(* Invariant 1.1, kept by [Release]: Two active assignments MUST NOT share a task reference. *)
Definition invariant_1_1_kept_by_release : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string) (out : grace.assignment_seam.ReleaseOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    release rt reads taskRef assigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.assignment_seam.releaseOutcome_writes out)).

(* Invariant 1.1, kept by [Reassign]: Two active assignments MUST NOT share a task reference. *)
Definition invariant_1_1_kept_by_reassign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (out : grace.assignment_seam.ReassignOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    reassign rt reads assignmentId newAssigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.assignment_seam.reassignOutcome_writes out)).

(* Invariant 1.1, kept by [Reassign For Task]: Two active assignments MUST NOT share a task reference. *)
Definition invariant_1_1_kept_by_reassign_for_task : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (newAssigneeRef : string) (out : grace.assignment_seam.ReassignForTaskOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    reassignForTask rt reads taskRef newAssigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.assignment_seam.reassignForTaskOutcome_writes out)).

(* Invariant 6.1, kept by [Assign]: Two assignments MUST NOT share an assignment id. *)
Definition invariant_6_1_kept_by_assign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string) (out : grace.assignment_seam.AssignOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    assign rt reads taskRef assigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.assignment_seam.assignOutcome_writes out)).

(* Invariant 6.1, kept by [Recall]: Two assignments MUST NOT share an assignment id. *)
Definition invariant_6_1_kept_by_recall : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (out : grace.assignment_seam.RecallOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    recall rt reads assignmentId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.assignment_seam.recallOutcome_writes out)).

(* Invariant 6.1, kept by [Recall For Task]: Two assignments MUST NOT share an assignment id. *)
Definition invariant_6_1_kept_by_recall_for_task : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (out : grace.assignment_seam.RecallForTaskOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    recallForTask rt reads taskRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.assignment_seam.recallForTaskOutcome_writes out)).

(* Invariant 6.1, kept by [Release]: Two assignments MUST NOT share an assignment id. *)
Definition invariant_6_1_kept_by_release : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string) (out : grace.assignment_seam.ReleaseOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    release rt reads taskRef assigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.assignment_seam.releaseOutcome_writes out)).

(* Invariant 6.1, kept by [Reassign]: Two assignments MUST NOT share an assignment id. *)
Definition invariant_6_1_kept_by_reassign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (out : grace.assignment_seam.ReassignOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    reassign rt reads assignmentId newAssigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.assignment_seam.reassignOutcome_writes out)).

(* Invariant 6.1, kept by [Reassign For Task]: Two assignments MUST NOT share an assignment id. *)
Definition invariant_6_1_kept_by_reassign_for_task : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (newAssigneeRef : string) (out : grace.assignment_seam.ReassignForTaskOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    reassignForTask rt reads taskRef newAssigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.assignment_seam.reassignForTaskOutcome_writes out)).

(* Invariant 8.1, kept by [Assign]: IF recall instant DOES NOT EQUAL blank THEN recall instant MUST NOT PRECEDE assignment instant. *)
Definition invariant_8_1_kept_by_assign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string) (out : grace.assignment_seam.AssignOutcome),
    (* the invariant holds of the read *)
    invariant_8_1 rt reads ->
    assign rt reads taskRef assigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_1 rt (after reads (grace.assignment_seam.assignOutcome_writes out)).

(* Invariant 8.1, kept by [Recall]: IF recall instant DOES NOT EQUAL blank THEN recall instant MUST NOT PRECEDE assignment instant. *)
Definition invariant_8_1_kept_by_recall : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (out : grace.assignment_seam.RecallOutcome),
    (* the invariant holds of the read *)
    invariant_8_1 rt reads ->
    (* the host owes it: Execution Contract Logic confinement 24, cited by Term now: the call's reading is no earlier than an instant the read holds that a call stamped as its own reading *)
    host_laws.clock_never_back (fun a b : string => hydra.core.lib.ordering.lt (grace.assignment_seam.runtime_instantKey rt a) (grace.assignment_seam.runtime_instantKey rt b)) (grace.assignment_seam.read_now reads) (fun i : string => exists t : grace.assignment.Assignment, In t (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_assignedAt t = i) ->
    recall rt reads assignmentId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_1 rt (after reads (grace.assignment_seam.recallOutcome_writes out)).

(* Invariant 8.1, kept by [Recall For Task]: IF recall instant DOES NOT EQUAL blank THEN recall instant MUST NOT PRECEDE assignment instant. *)
Definition invariant_8_1_kept_by_recall_for_task : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (out : grace.assignment_seam.RecallForTaskOutcome),
    (* the invariant holds of the read *)
    invariant_8_1 rt reads ->
    (* the host owes it: Execution Contract Logic confinement 24, cited by Term now: the call's reading is no earlier than an instant the read holds that a call stamped as its own reading *)
    host_laws.clock_never_back (fun a b : string => hydra.core.lib.ordering.lt (grace.assignment_seam.runtime_instantKey rt a) (grace.assignment_seam.runtime_instantKey rt b)) (grace.assignment_seam.read_now reads) (fun i : string => exists t : grace.assignment.Assignment, In t (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_assignedAt t = i) ->
    recallForTask rt reads taskRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_1 rt (after reads (grace.assignment_seam.recallForTaskOutcome_writes out)).

(* Invariant 8.1, kept by [Release]: IF recall instant DOES NOT EQUAL blank THEN recall instant MUST NOT PRECEDE assignment instant. *)
Definition invariant_8_1_kept_by_release : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string) (out : grace.assignment_seam.ReleaseOutcome),
    (* the invariant holds of the read *)
    invariant_8_1 rt reads ->
    (* the host owes it: Execution Contract Logic confinement 24, cited by Term now: the call's reading is no earlier than an instant the read holds that a call stamped as its own reading *)
    host_laws.clock_never_back (fun a b : string => hydra.core.lib.ordering.lt (grace.assignment_seam.runtime_instantKey rt a) (grace.assignment_seam.runtime_instantKey rt b)) (grace.assignment_seam.read_now reads) (fun i : string => exists t : grace.assignment.Assignment, In t (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_assignedAt t = i) ->
    release rt reads taskRef assigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_1 rt (after reads (grace.assignment_seam.releaseOutcome_writes out)).

(* Invariant 8.1, kept by [Reassign]: IF recall instant DOES NOT EQUAL blank THEN recall instant MUST NOT PRECEDE assignment instant. *)
Definition invariant_8_1_kept_by_reassign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (out : grace.assignment_seam.ReassignOutcome),
    (* the invariant holds of the read *)
    invariant_8_1 rt reads ->
    reassign rt reads assignmentId newAssigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_1 rt (after reads (grace.assignment_seam.reassignOutcome_writes out)).

(* Invariant 8.1, kept by [Reassign For Task]: IF recall instant DOES NOT EQUAL blank THEN recall instant MUST NOT PRECEDE assignment instant. *)
Definition invariant_8_1_kept_by_reassign_for_task : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (newAssigneeRef : string) (out : grace.assignment_seam.ReassignForTaskOutcome),
    (* the invariant holds of the read *)
    invariant_8_1 rt reads ->
    reassignForTask rt reads taskRef newAssigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_1 rt (after reads (grace.assignment_seam.reassignForTaskOutcome_writes out)).

(* Invariant 8.2, kept by [Assign]: IF transfer instant DOES NOT EQUAL blank THEN transfer instant MUST NOT PRECEDE assignment instant. *)
Definition invariant_8_2_kept_by_assign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string) (out : grace.assignment_seam.AssignOutcome),
    (* the invariant holds of the read *)
    invariant_8_2 rt reads ->
    assign rt reads taskRef assigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_2 rt (after reads (grace.assignment_seam.assignOutcome_writes out)).

(* Invariant 8.2, kept by [Recall]: IF transfer instant DOES NOT EQUAL blank THEN transfer instant MUST NOT PRECEDE assignment instant. *)
Definition invariant_8_2_kept_by_recall : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (out : grace.assignment_seam.RecallOutcome),
    (* the invariant holds of the read *)
    invariant_8_2 rt reads ->
    recall rt reads assignmentId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_2 rt (after reads (grace.assignment_seam.recallOutcome_writes out)).

(* Invariant 8.2, kept by [Recall For Task]: IF transfer instant DOES NOT EQUAL blank THEN transfer instant MUST NOT PRECEDE assignment instant. *)
Definition invariant_8_2_kept_by_recall_for_task : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (out : grace.assignment_seam.RecallForTaskOutcome),
    (* the invariant holds of the read *)
    invariant_8_2 rt reads ->
    recallForTask rt reads taskRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_2 rt (after reads (grace.assignment_seam.recallForTaskOutcome_writes out)).

(* Invariant 8.2, kept by [Release]: IF transfer instant DOES NOT EQUAL blank THEN transfer instant MUST NOT PRECEDE assignment instant. *)
Definition invariant_8_2_kept_by_release : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string) (out : grace.assignment_seam.ReleaseOutcome),
    (* the invariant holds of the read *)
    invariant_8_2 rt reads ->
    release rt reads taskRef assigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_2 rt (after reads (grace.assignment_seam.releaseOutcome_writes out)).

(* Invariant 8.2, kept by [Reassign]: IF transfer instant DOES NOT EQUAL blank THEN transfer instant MUST NOT PRECEDE assignment instant. *)
Definition invariant_8_2_kept_by_reassign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (out : grace.assignment_seam.ReassignOutcome),
    (* the invariant holds of the read *)
    invariant_8_2 rt reads ->
    (* the host owes it: Execution Contract Logic confinement 24, cited by Term now: the call's reading is no earlier than an instant the read holds that a call stamped as its own reading *)
    host_laws.clock_never_back (fun a b : string => hydra.core.lib.ordering.lt (grace.assignment_seam.runtime_instantKey rt a) (grace.assignment_seam.runtime_instantKey rt b)) (grace.assignment_seam.read_now reads) (fun i : string => exists t : grace.assignment.Assignment, In t (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_assignedAt t = i) ->
    reassign rt reads assignmentId newAssigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_2 rt (after reads (grace.assignment_seam.reassignOutcome_writes out)).

(* Invariant 8.2, kept by [Reassign For Task]: IF transfer instant DOES NOT EQUAL blank THEN transfer instant MUST NOT PRECEDE assignment instant. *)
Definition invariant_8_2_kept_by_reassign_for_task : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (newAssigneeRef : string) (out : grace.assignment_seam.ReassignForTaskOutcome),
    (* the invariant holds of the read *)
    invariant_8_2 rt reads ->
    (* the host owes it: Execution Contract Logic confinement 24, cited by Term now: the call's reading is no earlier than an instant the read holds that a call stamped as its own reading *)
    host_laws.clock_never_back (fun a b : string => hydra.core.lib.ordering.lt (grace.assignment_seam.runtime_instantKey rt a) (grace.assignment_seam.runtime_instantKey rt b)) (grace.assignment_seam.read_now reads) (fun i : string => exists t : grace.assignment.Assignment, In t (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_assignedAt t = i) ->
    reassignForTask rt reads taskRef newAssigneeRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_2 rt (after reads (grace.assignment_seam.reassignForTaskOutcome_writes out)).

(* Invariant 2.1, of [Recall]: A recorded assignment's assignment id, task reference, assignee reference and assignment instant MUST NOT change. *)
Definition invariant_2_1_unchanging_recall : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment) (out : grace.assignment_seam.RecallOutcome),
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    recall rt reads assignmentId = inr out ->
    (* every assignment the call writes carries the addressed one's value of each field *)
    forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.recallOutcome_writes out) -> grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId assignment /\ grace.assignment.assignment_taskRef w = grace.assignment.assignment_taskRef assignment /\ grace.assignment.assignment_assigneeRef w = grace.assignment.assignment_assigneeRef assignment /\ grace.assignment.assignment_assignedAt w = grace.assignment.assignment_assignedAt assignment.

(* Invariant 2.1, of [Reassign]: A recorded assignment's assignment id, task reference, assignee reference and assignment instant MUST NOT change. *)
Definition invariant_2_1_unchanging_reassign : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string) (newAssigneeRef : string) (before after : list grace.assignment.Assignment) (assignment : grace.assignment.Assignment) (out : grace.assignment_seam.ReassignOutcome),
    (* the assignment the call addresses: the first of the read's assignments that carries the assignment id the call carries *)
    grace.assignment_seam.read_assignments reads = before ++ assignment :: after ->
    Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> assignmentId) before ->
    grace.assignment.assignment_assignmentId assignment = assignmentId ->
    reassign rt reads assignmentId newAssigneeRef = inr out ->
    (* every assignment the call writes carries the addressed one's value of each field *)
    forall w : grace.assignment.Assignment, In (grace.assignment_seam.Write_Record w) (grace.assignment_seam.reassignOutcome_writes out) -> grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId assignment /\ grace.assignment.assignment_taskRef w = grace.assignment.assignment_taskRef assignment /\ grace.assignment.assignment_assigneeRef w = grace.assignment.assignment_assigneeRef assignment /\ grace.assignment.assignment_assignedAt w = grace.assignment.assignment_assignedAt assignment.


End AnyBuild.