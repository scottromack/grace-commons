(* Generated from library/atoms/invitation.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.invitation.
Record AcceptAccepted : Type := Build_AcceptAccepted {
acceptAccepted_acceptingIdentityRef : string ;
acceptAccepted_offeredScope : string ;
}.

Inductive AcceptAnswer : Type :=
| AcceptAnswer_Accepted : forall (_ : grace.invitation_seam.AcceptAccepted) , AcceptAnswer.

Record Event : Type := Build_Event {
event_action : string ;
event_invitation : grace.invitation.Invitation ;
}.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.invitation.Invitation) , Write
| Write_Append : forall (_ : grace.invitation_seam.Event) , Write
| Write_TakeOut : forall (_ : string) , Write.

Record AcceptOutcome : Type := Build_AcceptOutcome {
acceptOutcome_answer : grace.invitation_seam.AcceptAnswer ;
acceptOutcome_writes : (list) (grace.invitation_seam.Write) ;
}.

Inductive AcceptRejection : Type :=
| AcceptRejection_NotKnown : forall (_ : unit) , AcceptRejection
| AcceptRejection_AlreadyResolved : forall (_ : grace.invitation.InvitationState) , AcceptRejection
| AcceptRejection_Expired : forall (_ : unit) , AcceptRejection
| AcceptRejection_InvalidRequest : forall (_ : unit) , AcceptRejection.

Record DeclineOutcome : Type := Build_DeclineOutcome {
declineOutcome_answer : string ;
declineOutcome_writes : (list) (grace.invitation_seam.Write) ;
}.

Inductive DeclineRejection : Type :=
| DeclineRejection_NotKnown : forall (_ : unit) , DeclineRejection
| DeclineRejection_AlreadyResolved : forall (_ : grace.invitation.InvitationState) , DeclineRejection
| DeclineRejection_Expired : forall (_ : unit) , DeclineRejection.

Definition Filter : Type := unit.

Record InitiateOutcome : Type := Build_InitiateOutcome {
initiateOutcome_answer : string ;
initiateOutcome_writes : (list) (grace.invitation_seam.Write) ;
}.

Inductive InitiateRejection : Type :=
| InitiateRejection_InvalidRequest : forall (_ : unit) , InitiateRejection.

Record Read : Type := Build_Read {
read_now : string ;
read_allocatedTokenDigest : string ;
read_allocatedInvitationId : string ;
read_allocatedInvitationToken : string ;
read_invitations : (list) (grace.invitation.Invitation) ;
read_tokenDigest : string ;
}.

Record ReadInvitation : Type := Build_ReadInvitation {
readInvitation_tokenDigest : string ;
readInvitation_invitationId : string ;
readInvitation_inviterRef : string ;
readInvitation_inviteeRef : (option) (string) ;
readInvitation_context : string ;
readInvitation_offeredScope : string ;
readInvitation_initiatedAt : string ;
readInvitation_expiresAt : string ;
readInvitation_status : grace.invitation.InvitationState ;
readInvitation_acceptingIdentityRef : (option) (string) ;
readInvitation_acceptedAt : (option) (string) ;
readInvitation_declinedAt : (option) (string) ;
readInvitation_revokedAt : (option) (string) ;
readInvitation_revokedByRef : (option) (string) ;
readInvitation_revocationReason : (option) (string) ;
readInvitation_effectiveStatus : string ;
}.

Record ReadOutcome : Type := Build_ReadOutcome {
readOutcome_answer : (list) (grace.invitation_seam.ReadInvitation) ;
readOutcome_writes : (list) (grace.invitation_seam.Write) ;
}.

Record RevokeListInvitationsOutcome : Type := Build_RevokeListInvitationsOutcome {
revokeListInvitationsOutcome_answer : string ;
revokeListInvitationsOutcome_writes : (list) (grace.invitation_seam.Write) ;
}.

Record RevokeOutcome : Type := Build_RevokeOutcome {
revokeOutcome_answer : string ;
revokeOutcome_writes : (list) (grace.invitation_seam.Write) ;
}.

Inductive RevokeRejection : Type :=
| RevokeRejection_NotKnown : forall (_ : unit) , RevokeRejection
| RevokeRejection_AlreadyResolved : forall (_ : grace.invitation.InvitationState) , RevokeRejection
| RevokeRejection_Expired : forall (_ : unit) , RevokeRejection
| RevokeRejection_InvalidRequest : forall (_ : unit) , RevokeRejection.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_defaultLifespan : Z ;
runtime_stringCap : Z ;
runtime_inLifespanBounds : forall (_ : Z) , bool ;
runtime_isMalformedFilter : forall (_ : grace.invitation_seam.Filter) , bool ;
runtime_invitationFilterMatches : forall (_ : grace.invitation_seam.Filter) , forall (_ : grace.invitation.Invitation) , bool ;
runtime_isMalformedTokenDigest : forall (_ : string) , bool ;
runtime_isMalformedInt : forall (_ : Z) , bool ;
runtime_isBlankInt : forall (_ : Z) , bool ;
runtime_instantKey : forall (_ : string) , string ;
runtime_instantMinus : forall (_ : string) , forall (_ : string) , string ;
runtime_instantPlusSeconds : forall (_ : string) , forall (_ : Z) , string ;
}.

