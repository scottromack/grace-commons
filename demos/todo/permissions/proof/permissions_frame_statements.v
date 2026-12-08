(* Generated from library/atoms/permissions.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.permissions_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.permissions grace.permissions_seam grace.permissions_service.

(* Operation 34: IF an active grant matches the pair THEN [Grant] MUST NOT write. *)
Definition operation_34 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* every call *)
    (* Operation 34: an active grant matches the pair *)
    (exists o : grace.permissions.Grant, In o (grace.permissions_seam.read_grants reads) /\ grace.permissions.grant_status o = (grace.permissions.GrantState_Active tt) /\ grace.permissions.grant_subjectRef o = subjectRef /\ grace.permissions.grant_actionScope o = actionScope) ->
    match grace.permissions_service.grant rt reads subjectRef actionScope with
    | inr out => (* Operation 34: the call writes nothing *)
        grace.permissions_seam.grantOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 20: [Permitted] MUST NOT write. *)
Definition operation_20 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* every call *)
    match grace.permissions_service.permitted rt reads subjectRef actionScope with
    | inr out => (* Operation 20: the call writes nothing *)
        grace.permissions_seam.permittedOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 28: [Read] MUST NOT write. *)
Definition operation_28 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read),
    (* every call *)
    match grace.permissions_service.read rt reads with
    | inr out => (* Operation 28: the call writes nothing *)
        grace.permissions_seam.readOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 38: [Read Grant] MUST NOT write. *)
Definition operation_38 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string),
    (* every call *)
    match grace.permissions_service.readGrant rt reads grantId with
    | inr out => (* Operation 38: the call writes nothing *)
        grace.permissions_seam.readGrantOutcome_writes out = nil
    | inl _ => True
    end.
