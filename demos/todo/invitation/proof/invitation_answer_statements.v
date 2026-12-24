(* Generated from library/atoms/invitation.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.invitation_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.invitation grace.invitation_seam grace.invitation_service.

(* Operation 14: An admitted initiate MUST answer the invitation token. *)
Definition operation_14 : Prop :=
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
      (* Operation 14: the call answers the invitation token the seam allocated for it *)
      grace.invitation_seam.initiateOutcome_answer out = grace.invitation_seam.read_allocatedInvitationToken reads.

(* Operation 61: An admitted accept MUST answer accepted carrying the accepting identity reference the accept records AND the invitation's offered scope. *)
Definition operation_61 : Prop :=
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
      (* Operation 61: the call answers accepted, carrying the accepting identity ref the call carries and the offered scope of the invitation the call addresses *)
      grace.invitation_seam.acceptOutcome_answer out = (grace.invitation_seam.AcceptAnswer_Accepted (grace.invitation_seam.Build_AcceptAccepted acceptingIdentityRef (grace.invitation.invitation_offeredScope invitation))).

(* Operation 57: [Revoke List Invitations] MUST answer ok. *)
Definition operation_57 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (context : string),
    (* an admitted call *)
    exists out : grace.invitation_seam.RevokeListInvitationsOutcome,
      grace.invitation_service.revokeListInvitations rt reads context = inr out /\
      (* Operation 57: the call answers ok *)
      grace.invitation_seam.revokeListInvitationsOutcome_answer out = "ok"%string.

(* Operation 64: IF the context is malformed THEN [Revoke List Invitations] MUST answer ok (Execution Contract Input 3). *)
Definition operation_64 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (context : string),
    (* an admitted call *)
    (* Operation 64: the context is malformed *)
    grace.invitation_seam.runtime_isMalformed rt context = true ->
    exists out : grace.invitation_seam.RevokeListInvitationsOutcome,
      grace.invitation_service.revokeListInvitations rt reads context = inr out /\
      (* Operation 64: the call answers ok *)
      grace.invitation_seam.revokeListInvitationsOutcome_answer out = "ok"%string.

(* Operation 42: An admitted read MUST answer the effective status PER matching invitation (Execution Contract Logic confinement 20). *)
Definition operation_42 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (filter : grace.invitation_seam.Filter),
    (* an admitted call *)
    exists out : grace.invitation_seam.ReadOutcome,
      grace.invitation_service.read rt reads filter = inr out /\
      (* Operation 42: every invitation the read holds that the filter matches is answered, carrying the effective status its Term derives *)
      (forall t : grace.invitation.Invitation, In t (grace.invitation_seam.read_invitations reads) -> grace.invitation_seam.runtime_invitationFilterMatches rt filter t = true -> exists a : grace.invitation_seam.ReadInvitation, In a (grace.invitation_seam.readOutcome_answer out) /\ grace.invitation_seam.readInvitation_tokenDigest a = grace.invitation.invitation_tokenDigest t /\ grace.invitation_seam.readInvitation_effectiveStatus a = (match grace.invitation.invitation_status t with grace.invitation.InvitationState_Pending _ => if hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.read_now reads)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation.invitation_expiresAt t)) then "pending"%string else "expired"%string | grace.invitation.InvitationState_Accepted _ => "accepted"%string | grace.invitation.InvitationState_Declined _ => "declined"%string | grace.invitation.InvitationState_Revoked _ => "revoked"%string end)).

(* Operation 66: [Read] MUST answer the matching invitations in initiation instant order, earliest first, then by invitation id ascending (Execution Contract Read 5, Execution Contract Logic confinement 10). *)
Definition operation_66 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (filter : grace.invitation_seam.Filter),
    (* an admitted call *)
    exists out : grace.invitation_seam.ReadOutcome,
      grace.invitation_service.read rt reads filter = inr out /\
      (* Operation 66: no invitation answered comes before one with an earlier initiation instant, or with the same and an invitation id before its own *)
      (forall (before rest : list grace.invitation_seam.ReadInvitation) (a : grace.invitation_seam.ReadInvitation), (grace.invitation_seam.readOutcome_answer out) = before ++ a :: rest -> forall b : grace.invitation_seam.ReadInvitation, In b rest -> hydra.core.lib.ordering.lt (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.readInvitation_initiatedAt b)) (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.readInvitation_initiatedAt a)) = false /\ ((grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.readInvitation_initiatedAt a)) = (grace.invitation_seam.runtime_instantKey rt (grace.invitation_seam.readInvitation_initiatedAt b)) -> hydra.core.lib.ordering.lt (grace.invitation_seam.readInvitation_invitationId b) (grace.invitation_seam.readInvitation_invitationId a) = false)).

(* Operation 67: [Read] MUST carry the invitation id on EVERY answered invitation. *)
Definition operation_67 : Prop :=
  forall (rt : grace.invitation_seam.Runtime) (reads : grace.invitation_seam.Read) (filter : grace.invitation_seam.Filter),
    (* an admitted call *)
    exists out : grace.invitation_seam.ReadOutcome,
      grace.invitation_service.read rt reads filter = inr out /\
      (* Operation 67: every invitation answered is one the read holds that the filter matches, carrying its invitation id *)
      (forall a : grace.invitation_seam.ReadInvitation, In a (grace.invitation_seam.readOutcome_answer out) -> exists t : grace.invitation.Invitation, In t (grace.invitation_seam.read_invitations reads) /\ grace.invitation_seam.runtime_invitationFilterMatches rt filter t = true /\ grace.invitation_seam.readInvitation_tokenDigest a = grace.invitation.invitation_tokenDigest t /\ grace.invitation_seam.readInvitation_invitationId a = grace.invitation.invitation_invitationId t).
