(* Generated from library/atoms/invitation.idd by tools/grace/lower_types.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Inductive InvitationState : Type :=
| InvitationState_Pending : forall (_ : unit) , InvitationState
| InvitationState_Accepted : forall (_ : unit) , InvitationState
| InvitationState_Declined : forall (_ : unit) , InvitationState
| InvitationState_Revoked : forall (_ : unit) , InvitationState.

Record Invitation : Type := Build_Invitation {
invitation_tokenDigest : string ;
invitation_invitationId : string ;
invitation_inviterRef : string ;
invitation_inviteeRef : (option) (string) ;
invitation_context : string ;
invitation_offeredScope : string ;
invitation_initiatedAt : string ;
invitation_expiresAt : string ;
invitation_status : grace.invitation.InvitationState ;
invitation_acceptingIdentityRef : (option) (string) ;
invitation_acceptedAt : (option) (string) ;
invitation_declinedAt : (option) (string) ;
invitation_revokedAt : (option) (string) ;
invitation_revokedByRef : (option) (string) ;
invitation_revocationReason : (option) (string) ;
invitation_effectiveStatus : (option) (string) ;
}.

