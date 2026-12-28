(* Generated from library/atoms/permissions.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.permissions_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.permissions grace.permissions_seam grace.permissions_service.

Section AnyBuild.
Variable grant : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.permissions_seam.GrantRejection) (grace.permissions_seam.GrantOutcome).
Variable permitted : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (unit) (grace.permissions_seam.PermittedOutcome).
Variable read : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : grace.permissions_seam.Filter) , (sum) (unit) (grace.permissions_seam.ReadOutcome).
Variable readGrant : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , (sum) (unit) (grace.permissions_seam.ReadGrantOutcome).

(* Identity 4: The business caller MUST NOT supply a grant id to [Grant]. *)
Definition identity_4 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string) (subjectRef' : string) (actionScope' : string),
    (* two calls on one read, each carrying any inputs *)
    match grant rt reads subjectRef actionScope, grant rt reads subjectRef' actionScope' with
    | inr out, inr out' => (* Identity 4: every grant the two calls write carries one grant id, whatever each carries *)
        forall w w' : grace.permissions_seam.Write, In w (grace.permissions_seam.grantOutcome_writes out) -> In w' (grace.permissions_seam.grantOutcome_writes out') ->
        match w, w' with grace.permissions_seam.Write_Record r, grace.permissions_seam.Write_Record r' => grace.permissions.grant_grantId r = grace.permissions.grant_grantId r' | _, _ => True end
    | _, _ => True
    end.

(* Operation 34: IF an active grant matches the pair THEN [Grant] MUST NOT write. *)
Definition operation_34 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* every call *)
    (* Operation 34: an active grant matches the pair *)
    (exists o : grace.permissions.Grant, In o (grace.permissions_seam.read_grants reads) /\ grace.permissions.grant_status o = (grace.permissions.GrantState_Active tt) /\ grace.permissions.grant_subjectRef o = subjectRef /\ grace.permissions.grant_actionScope o = actionScope) ->
    match grant rt reads subjectRef actionScope with
    | inr out => (* Operation 34: the call writes nothing *)
        grace.permissions_seam.grantOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 20: [Permitted] MUST NOT write. *)
Definition operation_20 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* every call *)
    match permitted rt reads subjectRef actionScope with
    | inr out => (* Operation 20: the call writes nothing *)
        grace.permissions_seam.permittedOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 41: [Read] MUST NOT refuse a filter. *)
Definition operation_41 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (filter : grace.permissions_seam.Filter),
    (* every call *)
    exists out : grace.permissions_seam.ReadOutcome,
      read rt reads filter = inr out (* Operation 41: the call answers, whatever a filter it carries *).

(* Operation 28: [Read] MUST NOT write. *)
Definition operation_28 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (filter : grace.permissions_seam.Filter),
    (* every call *)
    match read rt reads filter with
    | inr out => (* Operation 28: the call writes nothing *)
        grace.permissions_seam.readOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 38: [Read Grant] MUST NOT write. *)
Definition operation_38 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string),
    (* every call *)
    match readGrant rt reads grantId with
    | inr out => (* Operation 38: the call writes nothing *)
        grace.permissions_seam.readGrantOutcome_writes out = nil
    | inl _ => True
    end.


End AnyBuild.