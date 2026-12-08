(* Generated from library/atoms/invitation.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.invitation_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.invitation grace.invitation_seam grace.invitation_service.

(* Operation 52, for [Initiate]: [Initiate], [Accept], [Decline] and [Revoke] MUST append one invitation events record through the atom's journal need for EVERY admitted call. *)
Definition operation_52_initiate : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* an admitted call *)
    (* not Operation 1: inviter reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt inviterRef = false ->
    (* not Operation 2: context EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt context = false ->
    (* not Operation 60: offered scope EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt offeredScope = false ->
    (* not Operation 3: lifespan DOES NOT EQUAL blank AND the lifespan IS NOT IN the lifespan bounds *)
    ~ (grace.invitation_seam.runtime_isBlankInt rt lifespan = false /\ grace.invitation_seam.runtime_inLifespanBounds rt lifespan = false) ->
    (* not Operation 48: a supplied lifespan is malformed *)
    grace.invitation_seam.runtime_isMalformedInt rt lifespan = false ->
    (* not Operation 49: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length inviterRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length inviteeRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length context) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length offeredScope) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the inviter ref is malformed OR the invitee ref is malformed OR the context is malformed OR the offered scope is malformed *)
    grace.invitation_seam.runtime_isMalformed rt inviterRef = false ->
    grace.invitation_seam.runtime_isMalformed rt inviteeRef = false ->
    grace.invitation_seam.runtime_isMalformed rt context = false ->
    grace.invitation_seam.runtime_isMalformed rt offeredScope = false ->
    exists out : grace.invitation_seam.InitiateOutcome,
      grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inr out /\
      (* Operation 52: the call appends exactly one invitation events record *)
      List.length (List.filter (fun w => match w with grace.invitation_seam.Write_Append _ => true | _ => false end) (grace.invitation_seam.initiateOutcome_writes out)) = 1.

(* Operation 52, for [Accept]: [Initiate], [Accept], [Decline] and [Revoke] MUST append one invitation events record through the atom's journal need for EVERY admitted call. *)
Definition operation_52_accept : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (acceptingIdentityRef : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* an admitted call *)
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    (* not Operation 23: accepting identity reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt acceptingIdentityRef = false ->
    (* not Operation 50: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length invitationToken) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length acceptingIdentityRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the invitation token is malformed OR the accepting identity ref is malformed *)
    grace.invitation_seam.runtime_isMalformed rt invitationToken = false ->
    grace.invitation_seam.runtime_isMalformed rt acceptingIdentityRef = false ->
    exists out : grace.invitation_seam.AcceptOutcome,
      grace.invitation_service.accept rt reads invitationToken acceptingIdentityRef = inr out /\
      (* Operation 52: the call appends exactly one invitation events record *)
      List.length (List.filter (fun w => match w with grace.invitation_seam.Write_Append _ => true | _ => false end) (grace.invitation_seam.acceptOutcome_writes out)) = 1.

(* Operation 52, for [Decline]: [Initiate], [Accept], [Decline] and [Revoke] MUST append one invitation events record through the atom's journal need for EVERY admitted call. *)
Definition operation_52_decline : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* an admitted call *)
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
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    exists out : grace.invitation_seam.DeclineOutcome,
      grace.invitation_service.decline rt reads invitationToken = inr out /\
      (* Operation 52: the call appends exactly one invitation events record *)
      List.length (List.filter (fun w => match w with grace.invitation_seam.Write_Append _ => true | _ => false end) (grace.invitation_seam.declineOutcome_writes out)) = 1.

(* Operation 52, for [Revoke]: [Initiate], [Accept], [Decline] and [Revoke] MUST append one invitation events record through the atom's journal need for EVERY admitted call. *)
Definition operation_52_revoke : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (revokedByRef : string) (reason : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* an admitted call *)
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    (* not Operation 24: revoked by reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt revokedByRef = false ->
    (* not Operation 25: reason EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt reason = false ->
    (* not Operation 51: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length invitationToken) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length revokedByRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length reason) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the invitation token is malformed OR the revoked by ref is malformed OR the reason is malformed *)
    grace.invitation_seam.runtime_isMalformed rt invitationToken = false ->
    grace.invitation_seam.runtime_isMalformed rt revokedByRef = false ->
    grace.invitation_seam.runtime_isMalformed rt reason = false ->
    exists out : grace.invitation_seam.RevokeOutcome,
      grace.invitation_service.revoke rt reads invitationToken revokedByRef reason = inr out /\
      (* Operation 52: the call appends exactly one invitation events record *)
      List.length (List.filter (fun w => match w with grace.invitation_seam.Write_Append _ => true | _ => false end) (grace.invitation_seam.revokeOutcome_writes out)) = 1.

(* Operation 68, for [Initiate]: An invitation events record an admitted [Initiate], [Accept], [Decline], [Revoke] and [Revoke List Invitations] appends MUST carry the action AND the invitation as the call leaves the invitation. *)
Definition operation_68_initiate : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* an admitted call *)
    (* not Operation 1: inviter reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt inviterRef = false ->
    (* not Operation 2: context EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt context = false ->
    (* not Operation 60: offered scope EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt offeredScope = false ->
    (* not Operation 3: lifespan DOES NOT EQUAL blank AND the lifespan IS NOT IN the lifespan bounds *)
    ~ (grace.invitation_seam.runtime_isBlankInt rt lifespan = false /\ grace.invitation_seam.runtime_inLifespanBounds rt lifespan = false) ->
    (* not Operation 48: a supplied lifespan is malformed *)
    grace.invitation_seam.runtime_isMalformedInt rt lifespan = false ->
    (* not Operation 49: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length inviterRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length inviteeRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length context) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length offeredScope) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the inviter ref is malformed OR the invitee ref is malformed OR the context is malformed OR the offered scope is malformed *)
    grace.invitation_seam.runtime_isMalformed rt inviterRef = false ->
    grace.invitation_seam.runtime_isMalformed rt inviteeRef = false ->
    grace.invitation_seam.runtime_isMalformed rt context = false ->
    grace.invitation_seam.runtime_isMalformed rt offeredScope = false ->
    exists out : grace.invitation_seam.InitiateOutcome,
      grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inr out /\
      (* Operation 68: every record the call appends carries the action's name and an invitation the call writes, as the call leaves it *)
      (forall e : grace.invitation_seam.Event, In (grace.invitation_seam.Write_Append e) (grace.invitation_seam.initiateOutcome_writes out) -> grace.invitation_seam.event_action e = "Initiate"%string /\ In (grace.invitation_seam.Write_Record (grace.invitation_seam.event_invitation e)) (grace.invitation_seam.initiateOutcome_writes out)).

(* Operation 68, for [Accept]: An invitation events record an admitted [Initiate], [Accept], [Decline], [Revoke] and [Revoke List Invitations] appends MUST carry the action AND the invitation as the call leaves the invitation. *)
Definition operation_68_accept : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (acceptingIdentityRef : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* an admitted call *)
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    (* not Operation 23: accepting identity reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt acceptingIdentityRef = false ->
    (* not Operation 50: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length invitationToken) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length acceptingIdentityRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the invitation token is malformed OR the accepting identity ref is malformed *)
    grace.invitation_seam.runtime_isMalformed rt invitationToken = false ->
    grace.invitation_seam.runtime_isMalformed rt acceptingIdentityRef = false ->
    exists out : grace.invitation_seam.AcceptOutcome,
      grace.invitation_service.accept rt reads invitationToken acceptingIdentityRef = inr out /\
      (* Operation 68: every record the call appends carries the action's name and an invitation the call writes, as the call leaves it *)
      (forall e : grace.invitation_seam.Event, In (grace.invitation_seam.Write_Append e) (grace.invitation_seam.acceptOutcome_writes out) -> grace.invitation_seam.event_action e = "Accept"%string /\ In (grace.invitation_seam.Write_Record (grace.invitation_seam.event_invitation e)) (grace.invitation_seam.acceptOutcome_writes out)).

(* Operation 68, for [Decline]: An invitation events record an admitted [Initiate], [Accept], [Decline], [Revoke] and [Revoke List Invitations] appends MUST carry the action AND the invitation as the call leaves the invitation. *)
Definition operation_68_decline : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* an admitted call *)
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
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    exists out : grace.invitation_seam.DeclineOutcome,
      grace.invitation_service.decline rt reads invitationToken = inr out /\
      (* Operation 68: every record the call appends carries the action's name and an invitation the call writes, as the call leaves it *)
      (forall e : grace.invitation_seam.Event, In (grace.invitation_seam.Write_Append e) (grace.invitation_seam.declineOutcome_writes out) -> grace.invitation_seam.event_action e = "Decline"%string /\ In (grace.invitation_seam.Write_Record (grace.invitation_seam.event_invitation e)) (grace.invitation_seam.declineOutcome_writes out)).

(* Operation 68, for [Revoke]: An invitation events record an admitted [Initiate], [Accept], [Decline], [Revoke] and [Revoke List Invitations] appends MUST carry the action AND the invitation as the call leaves the invitation. *)
Definition operation_68_revoke : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (revokedByRef : string) (reason : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* an admitted call *)
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    (* not Operation 24: revoked by reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt revokedByRef = false ->
    (* not Operation 25: reason EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt reason = false ->
    (* not Operation 51: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length invitationToken) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length revokedByRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length reason) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the invitation token is malformed OR the revoked by ref is malformed OR the reason is malformed *)
    grace.invitation_seam.runtime_isMalformed rt invitationToken = false ->
    grace.invitation_seam.runtime_isMalformed rt revokedByRef = false ->
    grace.invitation_seam.runtime_isMalformed rt reason = false ->
    exists out : grace.invitation_seam.RevokeOutcome,
      grace.invitation_service.revoke rt reads invitationToken revokedByRef reason = inr out /\
      (* Operation 68: every record the call appends carries the action's name and an invitation the call writes, as the call leaves it *)
      (forall e : grace.invitation_seam.Event, In (grace.invitation_seam.Write_Append e) (grace.invitation_seam.revokeOutcome_writes out) -> grace.invitation_seam.event_action e = "Revoke"%string /\ In (grace.invitation_seam.Write_Record (grace.invitation_seam.event_invitation e)) (grace.invitation_seam.revokeOutcome_writes out)).

(* Operation 68, for [Revoke List Invitations]: An invitation events record an admitted [Initiate], [Accept], [Decline], [Revoke] and [Revoke List Invitations] appends MUST carry the action AND the invitation as the call leaves the invitation. *)
Definition operation_68_revoke_list_invitations : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (context : string),
    (* an admitted call *)
    (* not Operation 58: no pending invitation that carries the context reads live *)
    (exists o : grace.invitation.Invitation, In o (grace.invitation_seam.read_invitations reads) /\ grace.invitation.invitation_context o = context /\ grace.invitation.invitation_status o = (grace.invitation.InvitationState_Pending tt) /\ grace.invitation.invitation_status o = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt o)) = true) ->
    exists out : grace.invitation_seam.RevokeListInvitationsOutcome,
      grace.invitation_service.revokeListInvitations rt reads context = inr out /\
      (* Operation 68: every record the call appends carries the action's name and an invitation the call writes, as the call leaves it *)
      (forall e : grace.invitation_seam.Event, In (grace.invitation_seam.Write_Append e) (grace.invitation_seam.revokeListInvitationsOutcome_writes out) -> grace.invitation_seam.event_action e = "Revoke List Invitations"%string /\ In (grace.invitation_seam.Write_Record (grace.invitation_seam.event_invitation e)) (grace.invitation_seam.revokeListInvitationsOutcome_writes out)).

(* Operation 8: An admitted initiate MUST assign a fresh invitation token, one whose token digest no invitation of the database instance holds (Identity 5). *)
Definition operation_8 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* an admitted call *)
    (* not Operation 1: inviter reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt inviterRef = false ->
    (* not Operation 2: context EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt context = false ->
    (* not Operation 60: offered scope EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt offeredScope = false ->
    (* not Operation 3: lifespan DOES NOT EQUAL blank AND the lifespan IS NOT IN the lifespan bounds *)
    ~ (grace.invitation_seam.runtime_isBlankInt rt lifespan = false /\ grace.invitation_seam.runtime_inLifespanBounds rt lifespan = false) ->
    (* not Operation 48: a supplied lifespan is malformed *)
    grace.invitation_seam.runtime_isMalformedInt rt lifespan = false ->
    (* not Operation 49: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length inviterRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length inviteeRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length context) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length offeredScope) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the inviter ref is malformed OR the invitee ref is malformed OR the context is malformed OR the offered scope is malformed *)
    grace.invitation_seam.runtime_isMalformed rt inviterRef = false ->
    grace.invitation_seam.runtime_isMalformed rt inviteeRef = false ->
    grace.invitation_seam.runtime_isMalformed rt context = false ->
    grace.invitation_seam.runtime_isMalformed rt offeredScope = false ->
    exists out : grace.invitation_seam.InitiateOutcome,
      grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inr out /\
      (* Operation 8: the call writes exactly one invitation, carrying the token digest the rule names *)
      List.length (List.filter (fun w => match w with grace.invitation_seam.Write_Record _ => true | _ => false end) (grace.invitation_seam.initiateOutcome_writes out)) = 1 /\
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.initiateOutcome_writes out) -> grace.invitation.invitation_tokenDigest w = grace.invitation_seam.read_allocatedTokenDigest reads).

(* Operation 9: An admitted initiate MUST record inviter reference, context and offered scope. *)
Definition operation_9 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* an admitted call *)
    (* not Operation 1: inviter reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt inviterRef = false ->
    (* not Operation 2: context EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt context = false ->
    (* not Operation 60: offered scope EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt offeredScope = false ->
    (* not Operation 3: lifespan DOES NOT EQUAL blank AND the lifespan IS NOT IN the lifespan bounds *)
    ~ (grace.invitation_seam.runtime_isBlankInt rt lifespan = false /\ grace.invitation_seam.runtime_inLifespanBounds rt lifespan = false) ->
    (* not Operation 48: a supplied lifespan is malformed *)
    grace.invitation_seam.runtime_isMalformedInt rt lifespan = false ->
    (* not Operation 49: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length inviterRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length inviteeRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length context) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length offeredScope) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the inviter ref is malformed OR the invitee ref is malformed OR the context is malformed OR the offered scope is malformed *)
    grace.invitation_seam.runtime_isMalformed rt inviterRef = false ->
    grace.invitation_seam.runtime_isMalformed rt inviteeRef = false ->
    grace.invitation_seam.runtime_isMalformed rt context = false ->
    grace.invitation_seam.runtime_isMalformed rt offeredScope = false ->
    exists out : grace.invitation_seam.InitiateOutcome,
      grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inr out /\
      (* Operation 9: the call writes exactly one invitation, carrying the inviter reference, the context, the offered scope the rule names *)
      List.length (List.filter (fun w => match w with grace.invitation_seam.Write_Record _ => true | _ => false end) (grace.invitation_seam.initiateOutcome_writes out)) = 1 /\
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.initiateOutcome_writes out) -> grace.invitation.invitation_inviterRef w = inviterRef /\ grace.invitation.invitation_context w = context /\ grace.invitation.invitation_offeredScope w = offeredScope).

(* Operation 10: IF invitee reference DOES NOT EQUAL blank THEN an admitted initiate MUST record invitee reference. *)
Definition operation_10 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* an admitted call *)
    (* not Operation 1: inviter reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt inviterRef = false ->
    (* not Operation 2: context EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt context = false ->
    (* not Operation 60: offered scope EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt offeredScope = false ->
    (* not Operation 3: lifespan DOES NOT EQUAL blank AND the lifespan IS NOT IN the lifespan bounds *)
    ~ (grace.invitation_seam.runtime_isBlankInt rt lifespan = false /\ grace.invitation_seam.runtime_inLifespanBounds rt lifespan = false) ->
    (* not Operation 48: a supplied lifespan is malformed *)
    grace.invitation_seam.runtime_isMalformedInt rt lifespan = false ->
    (* not Operation 49: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length inviterRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length inviteeRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length context) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length offeredScope) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the inviter ref is malformed OR the invitee ref is malformed OR the context is malformed OR the offered scope is malformed *)
    grace.invitation_seam.runtime_isMalformed rt inviterRef = false ->
    grace.invitation_seam.runtime_isMalformed rt inviteeRef = false ->
    grace.invitation_seam.runtime_isMalformed rt context = false ->
    grace.invitation_seam.runtime_isMalformed rt offeredScope = false ->
    (* Operation 10: invitee reference DOES NOT EQUAL blank *)
    grace.invitation_seam.runtime_isBlank rt inviteeRef = false ->
    exists out : grace.invitation_seam.InitiateOutcome,
      grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inr out /\
      (* Operation 10: the call writes exactly one invitation, carrying the invitee reference it is given *)
      List.length (List.filter (fun w => match w with grace.invitation_seam.Write_Record _ => true | _ => false end) (grace.invitation_seam.initiateOutcome_writes out)) = 1 /\
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.initiateOutcome_writes out) -> grace.invitation.invitation_inviteeRef w = Some (inviteeRef)).

(* Operation 11: An admitted initiate MUST record now as initiation instant. *)
Definition operation_11 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* an admitted call *)
    (* not Operation 1: inviter reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt inviterRef = false ->
    (* not Operation 2: context EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt context = false ->
    (* not Operation 60: offered scope EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt offeredScope = false ->
    (* not Operation 3: lifespan DOES NOT EQUAL blank AND the lifespan IS NOT IN the lifespan bounds *)
    ~ (grace.invitation_seam.runtime_isBlankInt rt lifespan = false /\ grace.invitation_seam.runtime_inLifespanBounds rt lifespan = false) ->
    (* not Operation 48: a supplied lifespan is malformed *)
    grace.invitation_seam.runtime_isMalformedInt rt lifespan = false ->
    (* not Operation 49: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length inviterRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length inviteeRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length context) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length offeredScope) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the inviter ref is malformed OR the invitee ref is malformed OR the context is malformed OR the offered scope is malformed *)
    grace.invitation_seam.runtime_isMalformed rt inviterRef = false ->
    grace.invitation_seam.runtime_isMalformed rt inviteeRef = false ->
    grace.invitation_seam.runtime_isMalformed rt context = false ->
    grace.invitation_seam.runtime_isMalformed rt offeredScope = false ->
    exists out : grace.invitation_seam.InitiateOutcome,
      grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inr out /\
      (* Operation 11: the call writes exactly one invitation, carrying the initiation instant the rule names *)
      List.length (List.filter (fun w => match w with grace.invitation_seam.Write_Record _ => true | _ => false end) (grace.invitation_seam.initiateOutcome_writes out)) = 1 /\
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.initiateOutcome_writes out) -> grace.invitation.invitation_initiatedAt w = grace.invitation_seam.read_now reads).

(* Operation 12: An admitted initiate MUST record the expiry bound as expiry instant. *)
Definition operation_12 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* an admitted call *)
    (* not Operation 1: inviter reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt inviterRef = false ->
    (* not Operation 2: context EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt context = false ->
    (* not Operation 60: offered scope EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt offeredScope = false ->
    (* not Operation 3: lifespan DOES NOT EQUAL blank AND the lifespan IS NOT IN the lifespan bounds *)
    ~ (grace.invitation_seam.runtime_isBlankInt rt lifespan = false /\ grace.invitation_seam.runtime_inLifespanBounds rt lifespan = false) ->
    (* not Operation 48: a supplied lifespan is malformed *)
    grace.invitation_seam.runtime_isMalformedInt rt lifespan = false ->
    (* not Operation 49: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length inviterRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length inviteeRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length context) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length offeredScope) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the inviter ref is malformed OR the invitee ref is malformed OR the context is malformed OR the offered scope is malformed *)
    grace.invitation_seam.runtime_isMalformed rt inviterRef = false ->
    grace.invitation_seam.runtime_isMalformed rt inviteeRef = false ->
    grace.invitation_seam.runtime_isMalformed rt context = false ->
    grace.invitation_seam.runtime_isMalformed rt offeredScope = false ->
    exists out : grace.invitation_seam.InitiateOutcome,
      grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inr out /\
      (* Operation 12: the call writes exactly one invitation, carrying the expiry instant the rule names *)
      List.length (List.filter (fun w => match w with grace.invitation_seam.Write_Record _ => true | _ => false end) (grace.invitation_seam.initiateOutcome_writes out)) = 1 /\
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.initiateOutcome_writes out) -> grace.invitation.invitation_expiresAt w = grace.invitation_seam.runtime_instantPlusSeconds rt (grace.invitation.invitation_initiatedAt w) (if grace.invitation_seam.runtime_isBlankInt rt lifespan then grace.invitation_seam.runtime_defaultLifespan rt else lifespan)).

(* Operation 13: An admitted initiate MUST stand the invitation in pending. *)
Definition operation_13 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* an admitted call *)
    (* not Operation 1: inviter reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt inviterRef = false ->
    (* not Operation 2: context EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt context = false ->
    (* not Operation 60: offered scope EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt offeredScope = false ->
    (* not Operation 3: lifespan DOES NOT EQUAL blank AND the lifespan IS NOT IN the lifespan bounds *)
    ~ (grace.invitation_seam.runtime_isBlankInt rt lifespan = false /\ grace.invitation_seam.runtime_inLifespanBounds rt lifespan = false) ->
    (* not Operation 48: a supplied lifespan is malformed *)
    grace.invitation_seam.runtime_isMalformedInt rt lifespan = false ->
    (* not Operation 49: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length inviterRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length inviteeRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length context) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length offeredScope) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the inviter ref is malformed OR the invitee ref is malformed OR the context is malformed OR the offered scope is malformed *)
    grace.invitation_seam.runtime_isMalformed rt inviterRef = false ->
    grace.invitation_seam.runtime_isMalformed rt inviteeRef = false ->
    grace.invitation_seam.runtime_isMalformed rt context = false ->
    grace.invitation_seam.runtime_isMalformed rt offeredScope = false ->
    exists out : grace.invitation_seam.InitiateOutcome,
      grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inr out /\
      (* Operation 13: every invitation the call writes stands in pending, and it writes one at least *)
      (exists w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.initiateOutcome_writes out)) /\
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.initiateOutcome_writes out) -> grace.invitation.invitation_status w = (grace.invitation.InvitationState_Pending tt)).

(* Operation 65: [Initiate] MUST give the invitation the invitation id the host allocated for the call (Identity 15). *)
Definition operation_65 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (inviterRef : string) (inviteeRef : string) (context : string) (offeredScope : string) (lifespan : Z),
    (* an admitted call *)
    (* not Operation 1: inviter reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt inviterRef = false ->
    (* not Operation 2: context EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt context = false ->
    (* not Operation 60: offered scope EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt offeredScope = false ->
    (* not Operation 3: lifespan DOES NOT EQUAL blank AND the lifespan IS NOT IN the lifespan bounds *)
    ~ (grace.invitation_seam.runtime_isBlankInt rt lifespan = false /\ grace.invitation_seam.runtime_inLifespanBounds rt lifespan = false) ->
    (* not Operation 48: a supplied lifespan is malformed *)
    grace.invitation_seam.runtime_isMalformedInt rt lifespan = false ->
    (* not Operation 49: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length inviterRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length inviteeRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length context) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length offeredScope) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the inviter ref is malformed OR the invitee ref is malformed OR the context is malformed OR the offered scope is malformed *)
    grace.invitation_seam.runtime_isMalformed rt inviterRef = false ->
    grace.invitation_seam.runtime_isMalformed rt inviteeRef = false ->
    grace.invitation_seam.runtime_isMalformed rt context = false ->
    grace.invitation_seam.runtime_isMalformed rt offeredScope = false ->
    exists out : grace.invitation_seam.InitiateOutcome,
      grace.invitation_service.initiate rt reads inviterRef inviteeRef context offeredScope lifespan = inr out /\
      (* Operation 65: every invitation the call writes carries the invitation id it is given, and it writes one at least *)
      (exists w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.initiateOutcome_writes out)) /\
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.initiateOutcome_writes out) -> grace.invitation.invitation_invitationId w = (grace.invitation_seam.read_allocatedInvitationId reads)).

(* Operation 28: An admitted accept MUST stand the invitation in accepted. *)
Definition operation_28 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (acceptingIdentityRef : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* an admitted call *)
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    (* not Operation 23: accepting identity reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt acceptingIdentityRef = false ->
    (* not Operation 50: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length invitationToken) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length acceptingIdentityRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the invitation token is malformed OR the accepting identity ref is malformed *)
    grace.invitation_seam.runtime_isMalformed rt invitationToken = false ->
    grace.invitation_seam.runtime_isMalformed rt acceptingIdentityRef = false ->
    exists out : grace.invitation_seam.AcceptOutcome,
      grace.invitation_service.accept rt reads invitationToken acceptingIdentityRef = inr out /\
      (* Operation 28: every invitation the call writes stands in accepted, and it writes one at least *)
      (exists w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.acceptOutcome_writes out)) /\
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.acceptOutcome_writes out) -> grace.invitation.invitation_status w = (grace.invitation.InvitationState_Accepted tt)).

(* Operation 29: An admitted accept MUST record accepting identity reference and now as acceptance instant. *)
Definition operation_29 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (acceptingIdentityRef : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* an admitted call *)
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    (* not Operation 23: accepting identity reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt acceptingIdentityRef = false ->
    (* not Operation 50: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length invitationToken) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length acceptingIdentityRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the invitation token is malformed OR the accepting identity ref is malformed *)
    grace.invitation_seam.runtime_isMalformed rt invitationToken = false ->
    grace.invitation_seam.runtime_isMalformed rt acceptingIdentityRef = false ->
    exists out : grace.invitation_seam.AcceptOutcome,
      grace.invitation_service.accept rt reads invitationToken acceptingIdentityRef = inr out /\
      (* Operation 29: the call writes exactly one invitation, carrying the accepting identity reference, the acceptance instant the rule names *)
      List.length (List.filter (fun w => match w with grace.invitation_seam.Write_Record _ => true | _ => false end) (grace.invitation_seam.acceptOutcome_writes out)) = 1 /\
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.acceptOutcome_writes out) -> grace.invitation.invitation_acceptingIdentityRef w = Some (acceptingIdentityRef) /\ grace.invitation.invitation_acceptedAt w = Some (grace.invitation_seam.read_now reads)).

(* Operation 30: An admitted decline MUST stand the invitation in declined. *)
Definition operation_30 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* an admitted call *)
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
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    exists out : grace.invitation_seam.DeclineOutcome,
      grace.invitation_service.decline rt reads invitationToken = inr out /\
      (* Operation 30: every invitation the call writes stands in declined, and it writes one at least *)
      (exists w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.declineOutcome_writes out)) /\
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.declineOutcome_writes out) -> grace.invitation.invitation_status w = (grace.invitation.InvitationState_Declined tt)).

(* Operation 31: An admitted decline MUST record now as declination instant. *)
Definition operation_31 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* an admitted call *)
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
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    exists out : grace.invitation_seam.DeclineOutcome,
      grace.invitation_service.decline rt reads invitationToken = inr out /\
      (* Operation 31: the call writes exactly one invitation, carrying the declination instant the rule names *)
      List.length (List.filter (fun w => match w with grace.invitation_seam.Write_Record _ => true | _ => false end) (grace.invitation_seam.declineOutcome_writes out)) = 1 /\
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.declineOutcome_writes out) -> grace.invitation.invitation_declinedAt w = Some (grace.invitation_seam.read_now reads)).

(* Operation 32: An admitted revoke MUST stand the invitation in revoked. *)
Definition operation_32 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (revokedByRef : string) (reason : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* an admitted call *)
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    (* not Operation 24: revoked by reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt revokedByRef = false ->
    (* not Operation 25: reason EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt reason = false ->
    (* not Operation 51: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length invitationToken) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length revokedByRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length reason) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the invitation token is malformed OR the revoked by ref is malformed OR the reason is malformed *)
    grace.invitation_seam.runtime_isMalformed rt invitationToken = false ->
    grace.invitation_seam.runtime_isMalformed rt revokedByRef = false ->
    grace.invitation_seam.runtime_isMalformed rt reason = false ->
    exists out : grace.invitation_seam.RevokeOutcome,
      grace.invitation_service.revoke rt reads invitationToken revokedByRef reason = inr out /\
      (* Operation 32: every invitation the call writes stands in revoked, and it writes one at least *)
      (exists w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.revokeOutcome_writes out)) /\
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.revokeOutcome_writes out) -> grace.invitation.invitation_status w = (grace.invitation.InvitationState_Revoked tt)).

(* Operation 33: An admitted revoke MUST record revoked by reference, reason as revocation reason and now as revocation instant. *)
Definition operation_33 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (invitationToken : string) (revokedByRef : string) (reason : string) (before after : list grace.invitation.Invitation) (invitation : grace.invitation.Invitation),
    (* an admitted call *)
    (* the invitation the call addresses: the first of the read's invitations that carries the token digest the call carries *)
    grace.invitation_seam.read_invitations reads = before ++ invitation :: after ->
    Forall (fun r : grace.invitation.Invitation => grace.invitation.invitation_tokenDigest r <> (grace.invitation_seam.read_tokenDigest reads)) before ->
    grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->
    (* not Operation 16: the invitation's status IS IN the stored terminals *)
    (grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Accepted tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Declined tt) /\ grace.invitation.invitation_status invitation <> (grace.invitation.InvitationState_Revoked tt)) ->
    (* not Operation 20: the invitation reads lapsed *)
    ~ (grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt invitation)) = false) ->
    (* not Operation 24: revoked by reference EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt revokedByRef = false ->
    (* not Operation 25: reason EQUALS blank *)
    grace.invitation_seam.runtime_isBlank rt reason = false ->
    (* not Operation 51: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length invitationToken) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length revokedByRef) <= (grace.invitation_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length reason) <= (grace.invitation_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the invitation token is malformed OR the revoked by ref is malformed OR the reason is malformed *)
    grace.invitation_seam.runtime_isMalformed rt invitationToken = false ->
    grace.invitation_seam.runtime_isMalformed rt revokedByRef = false ->
    grace.invitation_seam.runtime_isMalformed rt reason = false ->
    exists out : grace.invitation_seam.RevokeOutcome,
      grace.invitation_service.revoke rt reads invitationToken revokedByRef reason = inr out /\
      (* Operation 33: the call writes exactly one invitation, carrying the revoked by reference, the revocation reason, the revocation instant the rule names *)
      List.length (List.filter (fun w => match w with grace.invitation_seam.Write_Record _ => true | _ => false end) (grace.invitation_seam.revokeOutcome_writes out)) = 1 /\
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.revokeOutcome_writes out) -> grace.invitation.invitation_revokedByRef w = Some (revokedByRef) /\ grace.invitation.invitation_revocationReason w = Some (reason) /\ grace.invitation.invitation_revokedAt w = Some (grace.invitation_seam.read_now reads)).

(* Operation 53: [Revoke List Invitations] MUST stand in revoked EVERY pending invitation that carries the context AND reads live. *)
Definition operation_53 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (context : string),
    (* an admitted call *)
    (* not Operation 58: no pending invitation that carries the context reads live *)
    (exists o : grace.invitation.Invitation, In o (grace.invitation_seam.read_invitations reads) /\ grace.invitation.invitation_context o = context /\ grace.invitation.invitation_status o = (grace.invitation.InvitationState_Pending tt) /\ grace.invitation.invitation_status o = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt o)) = true) ->
    exists out : grace.invitation_seam.RevokeListInvitationsOutcome,
      grace.invitation_service.revokeListInvitations rt reads context = inr out /\
      (* Operation 53: every invitation the call writes stands in revoked, and it writes one at least *)
      (exists w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.revokeListInvitationsOutcome_writes out)) /\
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.revokeListInvitationsOutcome_writes out) -> grace.invitation.invitation_status w = (grace.invitation.InvitationState_Revoked tt)).

(* Operation 54: IF a pending invitation that carries the context reads live THEN [Revoke List Invitations] MUST record now as revocation instant on EVERY invitation the call stands in revoked. *)
Definition operation_54 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (context : string),
    (* an admitted call *)
    (* not Operation 58: no pending invitation that carries the context reads live *)
    (exists o : grace.invitation.Invitation, In o (grace.invitation_seam.read_invitations reads) /\ grace.invitation.invitation_context o = context /\ grace.invitation.invitation_status o = (grace.invitation.InvitationState_Pending tt) /\ grace.invitation.invitation_status o = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt o)) = true) ->
    exists out : grace.invitation_seam.RevokeListInvitationsOutcome,
      grace.invitation_service.revokeListInvitations rt reads context = inr out /\
      (* Operation 54: every invitation the call writes standing in revoked carries the revocation instant it is given *)
      (forall w : grace.invitation.Invitation, In (grace.invitation_seam.Write_Record w) (grace.invitation_seam.revokeListInvitationsOutcome_writes out) -> grace.invitation.invitation_status w = (grace.invitation.InvitationState_Revoked tt) -> grace.invitation.invitation_revokedAt w = Some (grace.invitation_seam.read_now reads)).

(* Operation 59: IF a pending invitation that carries the context reads live THEN [Revoke List Invitations] MUST append one invitation events record through the atom's journal need for EVERY invitation the call stands in revoked. *)
Definition operation_59 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (context : string),
    (* an admitted call *)
    (* not Operation 58: no pending invitation that carries the context reads live *)
    (exists o : grace.invitation.Invitation, In o (grace.invitation_seam.read_invitations reads) /\ grace.invitation.invitation_context o = context /\ grace.invitation.invitation_status o = (grace.invitation.InvitationState_Pending tt) /\ grace.invitation.invitation_status o = (grace.invitation.InvitationState_Pending tt) /\ hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt o)) = true) ->
    exists out : grace.invitation_seam.RevokeListInvitationsOutcome,
      grace.invitation_service.revokeListInvitations rt reads context = inr out /\
      (* Operation 59: one invitation events record for every invitation the call writes standing in revoked, and as many *)
      List.length (List.filter (fun w => match w with grace.invitation_seam.Write_Append _ => true | _ => false end) (grace.invitation_seam.revokeListInvitationsOutcome_writes out)) = List.length (List.filter (fun x => match x with grace.invitation_seam.Write_Record y => match grace.invitation.invitation_status y with grace.invitation.InvitationState_Revoked _ => true | _ => false end | _ => false end) (grace.invitation_seam.revokeListInvitationsOutcome_writes out)).
