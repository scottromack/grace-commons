(* Generated from library/atoms/credential.idd by tools/grace/lower_types.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Inductive CredentialState : Type :=
| CredentialState_Active : forall (_ : unit) , CredentialState
| CredentialState_Rotated : forall (_ : unit) , CredentialState
| CredentialState_Revoked : forall (_ : unit) , CredentialState.

Record Credential : Type := Build_Credential {
credential_credentialId : string ;
credential_principalRef : string ;
credential_credentialType : string ;
credential_verifier : string ;
credential_status : grace.credential.CredentialState ;
credential_registeredAt : string ;
credential_expiresAt : (option) (string) ;
credential_rotatedAt : (option) (string) ;
credential_successorCredentialId : (option) (string) ;
credential_revokedAt : (option) (string) ;
credential_revokedByRef : (option) (string) ;
credential_revocationReason : (option) (string) ;
credential_effectiveStatus : (option) (string) ;
}.

