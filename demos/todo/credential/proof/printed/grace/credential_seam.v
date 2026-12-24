(* Generated from library/atoms/credential.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.credential.
Inductive CheckFunction : Type :=
| CheckFunction_Match : forall (_ : unit) , CheckFunction
| CheckFunction_NoMatch : forall (_ : unit) , CheckFunction
| CheckFunction_Refused : forall (_ : unit) , CheckFunction.

Inductive DerivationFunction : Type :=
| DerivationFunction_NoFunction : forall (_ : unit) , DerivationFunction
| DerivationFunction_Refused : forall (_ : unit) , DerivationFunction
| DerivationFunction_Derived : forall (_ : unit) , DerivationFunction.

Record Event : Type := Build_Event {
event_action : string ;
event_credential : grace.credential.Credential ;
}.

Definition Filter : Type := unit.

Record Read : Type := Build_Read {
read_now : string ;
read_allocatedCredentialId : string ;
read_credentials : (list) (grace.credential.Credential) ;
read_derivationFunction : grace.credential_seam.DerivationFunction ;
read_derivedVerifier : string ;
read_checkFunction : forall (_ : string) , grace.credential_seam.CheckFunction ;
}.

Record ReadCredential : Type := Build_ReadCredential {
readCredential_credentialId : string ;
readCredential_principalRef : string ;
readCredential_credentialType : string ;
readCredential_status : grace.credential.CredentialState ;
readCredential_registeredAt : string ;
readCredential_expiresAt : (option) (string) ;
readCredential_rotatedAt : (option) (string) ;
readCredential_successorCredentialId : (option) (string) ;
readCredential_revokedAt : (option) (string) ;
readCredential_revokedByRef : (option) (string) ;
readCredential_revocationReason : (option) (string) ;
readCredential_effectiveStatus : string ;
}.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.credential.Credential) , Write
| Write_Append : forall (_ : grace.credential_seam.Event) , Write
| Write_TakeOut : forall (_ : string) , Write.

Record ReadOutcome : Type := Build_ReadOutcome {
readOutcome_answer : (list) (grace.credential_seam.ReadCredential) ;
readOutcome_writes : (list) (grace.credential_seam.Write) ;
}.

Record RegisterOutcome : Type := Build_RegisterOutcome {
registerOutcome_answer : string ;
registerOutcome_writes : (list) (grace.credential_seam.Write) ;
}.

Inductive RegisterRejection : Type :=
| RegisterRejection_InvalidRequest : forall (_ : unit) , RegisterRejection
| RegisterRejection_DuplicateActiveCredential : forall (_ : unit) , RegisterRejection.

Record RevokeOutcome : Type := Build_RevokeOutcome {
revokeOutcome_answer : string ;
revokeOutcome_writes : (list) (grace.credential_seam.Write) ;
}.

Inductive RevokeRejection : Type :=
| RevokeRejection_NotKnown : forall (_ : unit) , RevokeRejection
| RevokeRejection_AlreadyTerminal : forall (_ : unit) , RevokeRejection
| RevokeRejection_InvalidRequest : forall (_ : unit) , RevokeRejection.

Record RotateOutcome : Type := Build_RotateOutcome {
rotateOutcome_answer : string ;
rotateOutcome_writes : (list) (grace.credential_seam.Write) ;
}.

Inductive RotateRejection : Type :=
| RotateRejection_NotKnown : forall (_ : unit) , RotateRejection
| RotateRejection_NotActive : forall (_ : unit) , RotateRejection
| RotateRejection_InvalidRequest : forall (_ : unit) , RotateRejection.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_defaultValidity : (option) (Z) ;
runtime_lengthBound : Z ;
runtime_materialBound : Z ;
runtime_inEmptyMaterial : forall (_ : string) , bool ;
runtime_credentialFilterMatches : forall (_ : grace.credential_seam.Filter) , forall (_ : grace.credential.Credential) , bool ;
runtime_noExpiry : string ;
runtime_instantKey : forall (_ : string) , string ;
runtime_instantMinus : forall (_ : string) , forall (_ : string) , string ;
runtime_instantPlusSeconds : forall (_ : string) , forall (_ : Z) , string ;
}.

Inductive VerificationFailure : Type :=
| VerificationFailure_MaterialMismatch : forall (_ : unit) , VerificationFailure
| VerificationFailure_NoActiveCredential : forall (_ : unit) , VerificationFailure.

Record VerifyVerified : Type := Build_VerifyVerified {
verifyVerified_principalRef : string ;
verifyVerified_credentialId : string ;
}.

Inductive VerifyAnswer : Type :=
| VerifyAnswer_Verified : forall (_ : grace.credential_seam.VerifyVerified) , VerifyAnswer
| VerifyAnswer_FailedVerification : forall (_ : grace.credential_seam.VerificationFailure) , VerifyAnswer.

Record VerifyOutcome : Type := Build_VerifyOutcome {
verifyOutcome_answer : grace.credential_seam.VerifyAnswer ;
verifyOutcome_writes : (list) (grace.credential_seam.Write) ;
}.

