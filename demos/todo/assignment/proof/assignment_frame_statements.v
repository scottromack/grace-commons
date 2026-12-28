(* Generated from library/atoms/assignment.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.assignment_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.assignment grace.assignment_seam grace.assignment_service.

Section AnyBuild.
Variable activeFor : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.ActiveForOutcome).
Variable historyFor : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.HistoryForOutcome).
Variable readAssignment : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.ReadAssignmentOutcome).
Variable recallForTask : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.RecallForTaskOutcome).
Variable release : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.assignment_seam.ReleaseRejection) (grace.assignment_seam.ReleaseOutcome).

(* Operation 52: IF no active assignment EXISTS for the task reference THEN [Recall For Task] MUST NOT write. *)
Definition operation_52 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string),
    (* every call *)
    (* Operation 52: no active assignment EXISTS for the task reference *)
    ~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    match recallForTask rt reads taskRef with
    | inr out => (* Operation 52: the call writes nothing *)
        grace.assignment_seam.recallForTaskOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 70: IF no active assignment EXISTS for the task reference THEN [Release] MUST NOT write. *)
Definition operation_70 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string) (assigneeRef : string),
    (* every call *)
    (* Operation 70: no active assignment EXISTS for the task reference *)
    ~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\ grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\ grace.assignment.assignment_taskRef o = taskRef) ->
    match release rt reads taskRef assigneeRef with
    | inr out => (* Operation 70: the call writes nothing *)
        grace.assignment_seam.releaseOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 29: [Active For] MUST NOT write. *)
Definition operation_29 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string),
    (* every call *)
    match activeFor rt reads taskRef with
    | inr out => (* Operation 29: the call writes nothing *)
        grace.assignment_seam.activeForOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 30: [History For] MUST NOT write. *)
Definition operation_30 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (taskRef : string),
    (* every call *)
    match historyFor rt reads taskRef with
    | inr out => (* Operation 30: the call writes nothing *)
        grace.assignment_seam.historyForOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 56: [Read Assignment] MUST NOT write. *)
Definition operation_56 : Prop :=
  forall (rt : grace.assignment_seam.Runtime) (reads : grace.assignment_seam.Read) (assignmentId : string),
    (* every call *)
    match readAssignment rt reads assignmentId with
    | inr out => (* Operation 56: the call writes nothing *)
        grace.assignment_seam.readAssignmentOutcome_writes out = nil
    | inl _ => True
    end.


End AnyBuild.