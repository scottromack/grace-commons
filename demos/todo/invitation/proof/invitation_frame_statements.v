(* Generated from library/atoms/invitation.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.invitation_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.invitation grace.invitation_seam grace.invitation_service.

(* Operation 55: [Revoke List Invitations] MUST NOT record a resolution field but revocation instant. *)
Definition operation_55 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (context : string),
    (* every call *)
    match grace.invitation_service.revokeListInvitations rt reads context with
    | inr out => (* Operation 55: every invitation the call writes carries the accepting identity reference, acceptance instant, declination instant, revoked by reference, revocation reason the invitation of its token digest had *)
        (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.revokeListInvitationsOutcome_writes out) -> exists r : grace.invitation.Invitation, In r (grace.invitation_seam.read_invitations reads) /\ grace.invitation.invitation_tokenDigest r = grace.invitation.invitation_tokenDigest w /\ grace.invitation.invitation_acceptingIdentityRef w = grace.invitation.invitation_acceptingIdentityRef r /\ grace.invitation.invitation_acceptedAt w = grace.invitation.invitation_acceptedAt r /\ grace.invitation.invitation_declinedAt w = grace.invitation.invitation_declinedAt r /\ grace.invitation.invitation_revokedByRef w = grace.invitation.invitation_revokedByRef r /\ grace.invitation.invitation_revocationReason w = grace.invitation.invitation_revocationReason r)
    | inl _ => True
    end.

(* Operation 56: [Revoke List Invitations] MUST NOT write an invitation other than one Operation 53 stands in revoked. *)
Definition operation_56 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (context : string),
    (* every call *)
    match grace.invitation_service.revokeListInvitations rt reads context with
    | inr out => (* Operation 56: every invitation the call writes is one the read holds that the call stands in revoked, under its token digest *)
        (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.revokeListInvitationsOutcome_writes out) -> exists r : grace.invitation.Invitation, In r (grace.invitation_seam.read_invitations reads) /\ grace.invitation.invitation_tokenDigest r = grace.invitation.invitation_tokenDigest w /\ grace.invitation.invitation_context r = context /\ grace.invitation.invitation_status r = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt r)) = true)
    | inl _ => True
    end.

(* Operation 58: IF no pending invitation that carries the context reads live THEN [Revoke List Invitations] MUST NOT write. *)
Definition operation_58 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (context : string),
    (* every call *)
    (* Operation 58: no pending invitation that carries the context reads live *)
    ~ (exists o : grace.invitation.Invitation, In o (grace.invitation_seam.read_invitations reads) /\ grace.invitation.invitation_context o = context /\ grace.invitation.invitation_status o = (grace.invitation.InvitationState_Pending tt) /\ grace.invitation.invitation_status o = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt o)) = true) ->
    match grace.invitation_service.revokeListInvitations rt reads context with
    | inr out => (* Operation 58: the call writes nothing *)
        grace.invitation_seam.revokeListInvitationsOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 43: [Read] MUST NOT record a field. *)
Definition operation_43 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (filter : grace.invitation_seam.Filter),
    (* every call *)
    match grace.invitation_service.read rt reads filter with
    | inr out => (* Operation 43: the call writes nothing *)
        grace.invitation_seam.readOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 44: [Read] MUST NOT refuse a filter. *)
Definition operation_44 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (filter : grace.invitation_seam.Filter),
    (* every call *)
    exists out : grace.invitation_seam.ReadOutcome,
      grace.invitation_service.read rt reads filter = inr out (* Operation 44: the call answers, whatever a filter it carries *).
