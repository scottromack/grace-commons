(* Generated from library/atoms/invitation.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.invitation_service). Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.invitation grace.invitation_seam grace.invitation_service.

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. *)
Definition put_invitations (rs : list (grace.invitation.Invitation)) (w : grace.invitation_seam.Write) : list (grace.invitation.Invitation) :=
  match w with
  | grace.invitation_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.invitation.invitation_tokenDigest o) (grace.invitation.invitation_tokenDigest r))) rs
  | grace.invitation_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.invitation.invitation_tokenDigest o) k)) rs
  | _ => rs
  end.
Definition after (r : grace.invitation_seam.Read) (ws : list grace.invitation_seam.Write) : grace.invitation_seam.Read :=
  grace.invitation_seam.Build_Read (grace.invitation_seam.read_now r) (grace.invitation_seam.read_allocatedTokenDigest r) (grace.invitation_seam.read_allocatedInvitationId r) (grace.invitation_seam.read_allocatedInvitationToken r) (List.fold_left put_invitations ws (grace.invitation_seam.read_invitations r)) (grace.invitation_seam.read_tokenDigest r).

(* Invariant 3.1: EVERY accepted invitation MUST carry an accepting identity reference that DOES NOT EQUAL blank. *)
Definition invariant_3_1 (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) : Prop :=
  forall t : grace.invitation.Invitation, In t (grace.invitation_seam.read_invitations reads) -> grace.invitation.invitation_status t = (grace.invitation.InvitationState_Accepted tt) -> exists x : string, grace.invitation.invitation_acceptingIdentityRef t = Some x /\ grace.invitation_seam.runtime_isBlank rt x = false.

(* Invariant 8.3: EVERY revoked invitation MUST carry a revocation instant. *)
Definition invariant_8_3 (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) : Prop :=
  forall t : grace.invitation.Invitation, In t (grace.invitation_seam.read_invitations reads) -> grace.invitation.invitation_status t = (grace.invitation.InvitationState_Revoked tt) -> grace.invitation.invitation_revokedAt t <> None.

(* Invariant 11.1: A token digest MUST resolve to EXACTLY ONE invitation. *)
Definition invariant_11_1 (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) : Prop :=
  forall a b : grace.invitation.Invitation, In a (grace.invitation_seam.read_invitations reads) -> In b (grace.invitation_seam.read_invitations reads) -> grace.invitation.invitation_tokenDigest a = grace.invitation.invitation_tokenDigest b -> a = b.

(* Invariant 3.1, kept by [Initiate]: EVERY accepted invitation MUST carry an accepting identity reference that DOES NOT EQUAL blank. *)
Definition invariant_3_1_kept_by_initiate : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z) (out : grace.invitation_seam.InitiateOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.invitation_seam.initiateOutcome_writes out)).

(* Invariant 3.1, kept by [Accept]: EVERY accepted invitation MUST carry an accepting identity reference that DOES NOT EQUAL blank. *)
Definition invariant_3_1_kept_by_accept : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (acceptingIdentityRef : string) (out : grace.invitation_seam.AcceptOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    grace.invitation_service.accept rt reads invitationToken acceptingIdentityRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.invitation_seam.acceptOutcome_writes out)).

(* Invariant 3.1, kept by [Decline]: EVERY accepted invitation MUST carry an accepting identity reference that DOES NOT EQUAL blank. *)
Definition invariant_3_1_kept_by_decline : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (out : grace.invitation_seam.DeclineOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    grace.invitation_service.decline rt reads invitationToken = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.invitation_seam.declineOutcome_writes out)).

(* Invariant 3.1, kept by [Revoke]: EVERY accepted invitation MUST carry an accepting identity reference that DOES NOT EQUAL blank. *)
Definition invariant_3_1_kept_by_revoke : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (revokedByRef : string) (reason : string) (out : grace.invitation_seam.RevokeOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    grace.invitation_service.revoke rt reads invitationToken revokedByRef reason = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.invitation_seam.revokeOutcome_writes out)).

(* Invariant 3.1, kept by [Revoke List Invitations]: EVERY accepted invitation MUST carry an accepting identity reference that DOES NOT EQUAL blank. *)
Definition invariant_3_1_kept_by_revoke_list_invitations : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (context : string) (out : grace.invitation_seam.RevokeListInvitationsOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    grace.invitation_service.revokeListInvitations rt reads context = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.invitation_seam.revokeListInvitationsOutcome_writes out)).

(* Invariant 8.3, kept by [Initiate]: EVERY revoked invitation MUST carry a revocation instant. *)
Definition invariant_8_3_kept_by_initiate : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z) (out : grace.invitation_seam.InitiateOutcome),
    (* the invariant holds of the read *)
    invariant_8_3 rt reads ->
    grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_3 rt (after reads (grace.invitation_seam.initiateOutcome_writes out)).

(* Invariant 8.3, kept by [Accept]: EVERY revoked invitation MUST carry a revocation instant. *)
Definition invariant_8_3_kept_by_accept : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (acceptingIdentityRef : string) (out : grace.invitation_seam.AcceptOutcome),
    (* the invariant holds of the read *)
    invariant_8_3 rt reads ->
    grace.invitation_service.accept rt reads invitationToken acceptingIdentityRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_3 rt (after reads (grace.invitation_seam.acceptOutcome_writes out)).

(* Invariant 8.3, kept by [Decline]: EVERY revoked invitation MUST carry a revocation instant. *)
Definition invariant_8_3_kept_by_decline : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (out : grace.invitation_seam.DeclineOutcome),
    (* the invariant holds of the read *)
    invariant_8_3 rt reads ->
    grace.invitation_service.decline rt reads invitationToken = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_3 rt (after reads (grace.invitation_seam.declineOutcome_writes out)).

(* Invariant 8.3, kept by [Revoke]: EVERY revoked invitation MUST carry a revocation instant. *)
Definition invariant_8_3_kept_by_revoke : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (revokedByRef : string) (reason : string) (out : grace.invitation_seam.RevokeOutcome),
    (* the invariant holds of the read *)
    invariant_8_3 rt reads ->
    grace.invitation_service.revoke rt reads invitationToken revokedByRef reason = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_3 rt (after reads (grace.invitation_seam.revokeOutcome_writes out)).

(* Invariant 8.3, kept by [Revoke List Invitations]: EVERY revoked invitation MUST carry a revocation instant. *)
Definition invariant_8_3_kept_by_revoke_list_invitations : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (context : string) (out : grace.invitation_seam.RevokeListInvitationsOutcome),
    (* the invariant holds of the read *)
    invariant_8_3 rt reads ->
    grace.invitation_service.revokeListInvitations rt reads context = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_3 rt (after reads (grace.invitation_seam.revokeListInvitationsOutcome_writes out)).

(* Invariant 11.1, kept by [Initiate]: A token digest MUST resolve to EXACTLY ONE invitation. *)
Definition invariant_11_1_kept_by_initiate : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z) (out : grace.invitation_seam.InitiateOutcome),
    (* the invariant holds of the read *)
    invariant_11_1 rt reads ->
    grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_11_1 rt (after reads (grace.invitation_seam.initiateOutcome_writes out)).

(* Invariant 11.1, kept by [Accept]: A token digest MUST resolve to EXACTLY ONE invitation. *)
Definition invariant_11_1_kept_by_accept : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (acceptingIdentityRef : string) (out : grace.invitation_seam.AcceptOutcome),
    (* the invariant holds of the read *)
    invariant_11_1 rt reads ->
    grace.invitation_service.accept rt reads invitationToken acceptingIdentityRef = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_11_1 rt (after reads (grace.invitation_seam.acceptOutcome_writes out)).

(* Invariant 11.1, kept by [Decline]: A token digest MUST resolve to EXACTLY ONE invitation. *)
Definition invariant_11_1_kept_by_decline : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (out : grace.invitation_seam.DeclineOutcome),
    (* the invariant holds of the read *)
    invariant_11_1 rt reads ->
    grace.invitation_service.decline rt reads invitationToken = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_11_1 rt (after reads (grace.invitation_seam.declineOutcome_writes out)).

(* Invariant 11.1, kept by [Revoke]: A token digest MUST resolve to EXACTLY ONE invitation. *)
Definition invariant_11_1_kept_by_revoke : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (revokedByRef : string) (reason : string) (out : grace.invitation_seam.RevokeOutcome),
    (* the invariant holds of the read *)
    invariant_11_1 rt reads ->
    grace.invitation_service.revoke rt reads invitationToken revokedByRef reason = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_11_1 rt (after reads (grace.invitation_seam.revokeOutcome_writes out)).

(* Invariant 11.1, kept by [Revoke List Invitations]: A token digest MUST resolve to EXACTLY ONE invitation. *)
Definition invariant_11_1_kept_by_revoke_list_invitations : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (context : string) (out : grace.invitation_seam.RevokeListInvitationsOutcome),
    (* the invariant holds of the read *)
    invariant_11_1 rt reads ->
    grace.invitation_service.revokeListInvitations rt reads context = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_11_1 rt (after reads (grace.invitation_seam.revokeListInvitationsOutcome_writes out)).
