(* Generated from library/atoms/invitation.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.invitation_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.invitation grace.invitation_seam grace.invitation_service.

(* Operation 15, for [Accept]: IF no invitation EXISTS for the token digest of the call THEN a resolving write MUST answer not-known. *)
Definition operation_15_accept : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (acceptingIdentityRef : string),
    (* Operation 15: no invitation EXISTS for the token digest of the call *)
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) (grace.invitation_seam.read_invitations reads) ->
    grace.invitation_service.accept rt reads invitationToken acceptingIdentityRef = inl (grace.invitation_seam.AcceptRejection_NotKnown tt).

(* Operation 15, for [Decline]: IF no invitation EXISTS for the token digest of the call THEN a resolving write MUST answer not-known. *)
Definition operation_15_decline : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string),
    (* Operation 15: no invitation EXISTS for the token digest of the call *)
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) (grace.invitation_seam.read_invitations reads) ->
    grace.invitation_service.decline rt reads invitationToken = inl (grace.invitation_seam.DeclineRejection_NotKnown tt).

(* Operation 15, for [Revoke]: IF no invitation EXISTS for the token digest of the call THEN a resolving write MUST answer not-known. *)
Definition operation_15_revoke : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (revokedByRef : string) (reason : string),
    (* Operation 15: no invitation EXISTS for the token digest of the call *)
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) (grace.invitation_seam.read_invitations reads) ->
    grace.invitation_service.revoke rt reads invitationToken revokedByRef reason = inl (grace.invitation_seam.RevokeRejection_NotKnown tt).

(* Operation 16, for [Accept]: IF the invitation's status IS IN the stored terminals THEN a resolving write MUST answer already-resolved. *)
Definition operation_16_accept : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (acceptingIdentityRef : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Accepted tt) \/ grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Declined tt) \/ grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Revoked tt)) ->
    grace.invitation_service.accept rt reads invitationToken acceptingIdentityRef = inl (grace.invitation_seam.AcceptRejection_AlreadyResolved (grace.invitation.invitation_status invitation)).

(* Operation 16, for [Decline]: IF the invitation's status IS IN the stored terminals THEN a resolving write MUST answer already-resolved. *)
Definition operation_16_decline : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 62: the invitation token EXCEEDS the string cap *)
    (Z.of_nat (String.length invitationToken) <= (grace.invitation_seam.runtime_stringCap rt))%Z ->
    (* not Operation 63: the invitation token is malformed *)
    grace.invitation_seam.runtime_isMalformed rt invitationToken = false ->
    (* Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Accepted tt) \/ grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Declined tt) \/ grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Revoked tt)) ->
    grace.invitation_service.decline rt reads invitationToken = inl (grace.invitation_seam.DeclineRejection_AlreadyResolved (grace.invitation.invitation_status invitation)).

(* Operation 16, for [Revoke]: IF the invitation's status IS IN the stored terminals THEN a resolving write MUST answer already-resolved. *)
Definition operation_16_revoke : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (revokedByRef : string) (reason : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Accepted tt) \/ grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Declined tt) \/ grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Revoked tt)) ->
    grace.invitation_service.revoke rt reads invitationToken revokedByRef reason = inl (grace.invitation_seam.RevokeRejection_AlreadyResolved (grace.invitation.invitation_status invitation)).

(* Operation 20, for [Accept]: IF the invitation reads lapsed THEN a resolving write MUST answer expired. *)
Definition operation_20_accept : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (acceptingIdentityRef : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* Operation 20: the invitation reads lapsed *)
    grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false ->
    grace.invitation_service.accept rt reads invitationToken acceptingIdentityRef = inl (grace.invitation_seam.AcceptRejection_Expired tt).

(* Operation 20, for [Decline]: IF the invitation reads lapsed THEN a resolving write MUST answer expired. *)
Definition operation_20_decline : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 62: the invitation token EXCEEDS the string cap *)
    (Z.of_nat (String.length invitationToken) <= (grace.invitation_seam.runtime_stringCap rt))%Z ->
    (* not Operation 63: the invitation token is malformed *)
    grace.invitation_seam.runtime_isMalformed rt invitationToken = false ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* Operation 20: the invitation reads lapsed *)
    grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false ->
    grace.invitation_service.decline rt reads invitationToken = inl (grace.invitation_seam.DeclineRejection_Expired tt).

(* Operation 20, for [Revoke]: IF the invitation reads lapsed THEN a resolving write MUST answer expired. *)
Definition operation_20_revoke : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (revokedByRef : string) (reason : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* Operation 20: the invitation reads lapsed *)
    grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false ->
    grace.invitation_service.revoke rt reads invitationToken revokedByRef reason = inl (grace.invitation_seam.RevokeRejection_Expired tt).

(* Operation 1: IF inviter reference EQUALS blank THEN [Initiate] MUST answer invalid-request. *)
Definition operation_1 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* Operation 1: inviter reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt inviterRef = true ->
    grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inl (grace.invitation_seam.InitiateRejection_InvalidRequest tt).

(* Operation 2: IF context EQUALS blank THEN [Initiate] MUST answer invalid-request. *)
Definition operation_2 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* Operation 2: context EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt context = true ->
    grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inl (grace.invitation_seam.InitiateRejection_InvalidRequest tt).

(* Operation 60: IF offered scope EQUALS blank THEN [Initiate] MUST answer invalid-request. *)
Definition operation_60 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* Operation 60: offered scope EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt offeredScope = true ->
    grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inl (grace.invitation_seam.InitiateRejection_InvalidRequest tt).

(* Operation 3: IF lifespan DOES NOT EQUAL blank AND the lifespan IS NOT IN the lifespan bounds THEN [Initiate] MUST answer invalid-request. *)
Definition operation_3 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* Operation 3: lifespan DOES NOT EQUAL blank AND the lifespan IS NOT IN the lifespan bounds *)
    grace.invitation_seam.runtime_isBlankInt rt lifespan = false ->
    grace.invitation_seam.runtime_inLifespanBounds rt lifespan = false ->
    grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inl (grace.invitation_seam.InitiateRejection_InvalidRequest tt).

(* Operation 48: IF a supplied lifespan is malformed THEN [Initiate] MUST answer invalid-request (Execution Contract Input 1). *)
Definition operation_48 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* Operation 48: a supplied lifespan is malformed *)
    grace.invitation_seam.runtime_isMalformedInt rt lifespan = true ->
    grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inl (grace.invitation_seam.InitiateRejection_InvalidRequest tt).

(* Operation 49: IF a string input EXCEEDS the string cap THEN [Initiate] MUST answer invalid-request (Execution Contract Input 2). *)
Definition operation_49 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* Operation 49: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length inviterRef) > (grace.invitation_seam.runtime_stringCap rt))%Z) \/ ((Z.of_nat (String.length inviteeRef) > (grace.invitation_seam.runtime_stringCap rt))%Z) \/ ((Z.of_nat (String.length context) > (grace.invitation_seam.runtime_stringCap rt))%Z) \/ ((Z.of_nat (String.length offeredScope) > (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inl (grace.invitation_seam.InitiateRejection_InvalidRequest tt).

(* Operation 23: IF accepting identity reference EQUALS blank THEN [Accept] MUST answer invalid-request. *)
Definition operation_23 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (acceptingIdentityRef : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    (* Operation 23: accepting identity reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt acceptingIdentityRef = true ->
    grace.invitation_service.accept rt reads invitationToken acceptingIdentityRef = inl (grace.invitation_seam.AcceptRejection_InvalidRequest tt).

(* Operation 50: IF a string input EXCEEDS the string cap THEN [Accept] MUST answer invalid-request (Execution Contract Input 2). *)
Definition operation_50 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (acceptingIdentityRef : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    (* Operation 50: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length invitationToken) > (grace.invitation_seam.runtime_stringCap rt))%Z) \/ ((Z.of_nat (String.length acceptingIdentityRef) > (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    grace.invitation_service.accept rt reads invitationToken acceptingIdentityRef = inl (grace.invitation_seam.AcceptRejection_InvalidRequest tt).

(* Operation 62: IF the invitation token EXCEEDS the string cap THEN [Decline] MUST answer not-known (Execution Contract Input 2). *)
Definition operation_62 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string),
    (* Operation 62: the invitation token EXCEEDS the string cap *)
    (Z.of_nat (String.length invitationToken) > (grace.invitation_seam.runtime_stringCap rt))%Z ->
    grace.invitation_service.decline rt reads invitationToken = inl (grace.invitation_seam.DeclineRejection_NotKnown tt).

(* Operation 63: IF the invitation token is malformed THEN [Decline] MUST answer not-known (Execution Contract Input 3). *)
Definition operation_63 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string),
    (* Operation 63: the invitation token is malformed *)
    grace.invitation_seam.runtime_isMalformed rt invitationToken = true ->
    grace.invitation_service.decline rt reads invitationToken = inl (grace.invitation_seam.DeclineRejection_NotKnown tt).

(* Operation 24: IF revoked by reference EQUALS blank THEN [Revoke] MUST answer invalid-request. *)
Definition operation_24 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (revokedByRef : string) (reason : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    (* Operation 24: revoked by reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt revokedByRef = true ->
    grace.invitation_service.revoke rt reads invitationToken revokedByRef reason = inl (grace.invitation_seam.RevokeRejection_InvalidRequest tt).

(* Operation 25: IF reason EQUALS blank THEN [Revoke] MUST answer invalid-request. *)
Definition operation_25 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (revokedByRef : string) (reason : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    (* Operation 25: reason EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt reason = true ->
    grace.invitation_service.revoke rt reads invitationToken revokedByRef reason = inl (grace.invitation_seam.RevokeRejection_InvalidRequest tt).

(* Operation 51: IF a string input EXCEEDS the string cap THEN [Revoke] MUST answer invalid-request (Execution Contract Input 2). *)
Definition operation_51 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (revokedByRef : string) (reason : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    (* Operation 51: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length invitationToken) > (grace.invitation_seam.runtime_stringCap rt))%Z) \/ ((Z.of_nat (String.length revokedByRef) > (grace.invitation_seam.runtime_stringCap rt))%Z) \/ ((Z.of_nat (String.length reason) > (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    grace.invitation_service.revoke rt reads invitationToken revokedByRef reason = inl (grace.invitation_seam.RevokeRejection_InvalidRequest tt).
