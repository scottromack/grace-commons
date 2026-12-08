(* Generated from library/atoms/actor-identity.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.actor_identity.
Record Event : Type := Build_Event {
event_action : string ;
event_attestation : grace.actor_identity.Attestation ;
}.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.actor_identity.Attestation) , Write
| Write_Append : forall (_ : grace.actor_identity_seam.Event) , Write
| Write_TakeOut : forall (_ : string) , Write
| Write_Actor : forall (_ : grace.actor_identity.Actor) , Write.

Record AttestOutcome : Type := Build_AttestOutcome {
attestOutcome_answer : string ;
attestOutcome_writes : (list) (grace.actor_identity_seam.Write) ;
}.

Inductive AttestRejection : Type :=
| AttestRejection_InvalidRequest : forall (_ : unit) , AttestRejection
| AttestRejection_RegistryUnavailable : forall (_ : unit) , AttestRejection
| AttestRejection_MechanismUnavailable : forall (_ : unit) , AttestRejection
| AttestRejection_InvalidCredential : forall (_ : unit) , AttestRejection.

Inductive CredentialCheck : Type :=
| CredentialCheck_Held : forall (_ : unit) , CredentialCheck
| CredentialCheck_Failed : forall (_ : unit) , CredentialCheck
| CredentialCheck_Unavailable : forall (_ : unit) , CredentialCheck.

Record MintActorIdOutcome : Type := Build_MintActorIdOutcome {
mintActorIdOutcome_answer : string ;
mintActorIdOutcome_writes : (list) (grace.actor_identity_seam.Write) ;
}.

Inductive MintActorIdRejection : Type :=
| MintActorIdRejection_StorageFailure : forall (_ : unit) , MintActorIdRejection.

Inductive ProofCheck : Type :=
| ProofCheck_Held : forall (_ : unit) , ProofCheck
| ProofCheck_Failed : forall (_ : unit) , ProofCheck
| ProofCheck_Unavailable : forall (_ : unit) , ProofCheck.

Inductive RegistryAnswer : Type :=
| RegistryAnswer_Material : forall (_ : unit) , RegistryAnswer
| RegistryAnswer_UnknownActor : forall (_ : unit) , RegistryAnswer
| RegistryAnswer_Unreachable : forall (_ : unit) , RegistryAnswer.

Record Read : Type := Build_Read {
read_now : string ;
read_allocatedAttestationId : string ;
read_allocatedActorId : string ;
read_attestations : (list) (grace.actor_identity.Attestation) ;
read_proof : string ;
read_credentialCheck : grace.actor_identity_seam.CredentialCheck ;
read_proofCheck : grace.actor_identity_seam.ProofCheck ;
read_registryAnswer : grace.actor_identity_seam.RegistryAnswer ;
read_revocationStatusRevokedFrom : (option) (string) ;
read_actors : (list) (grace.actor_identity.Actor) ;
}.

Record ReadActorOutcome : Type := Build_ReadActorOutcome {
readActorOutcome_answer : grace.actor_identity.Actor ;
readActorOutcome_writes : (list) (grace.actor_identity_seam.Write) ;
}.

Inductive ReadActorRejection : Type :=
| ReadActorRejection_NotKnown : forall (_ : unit) , ReadActorRejection.

Inductive ReadAttestationAnswer : Type :=
| ReadAttestationAnswer_Attestation : forall (_ : grace.actor_identity.Attestation) , ReadAttestationAnswer
| ReadAttestationAnswer_None : forall (_ : unit) , ReadAttestationAnswer.

Record ReadAttestationOutcome : Type := Build_ReadAttestationOutcome {
readAttestationOutcome_answer : grace.actor_identity_seam.ReadAttestationAnswer ;
readAttestationOutcome_writes : (list) (grace.actor_identity_seam.Write) ;
}.

Record ReadOutcome : Type := Build_ReadOutcome {
readOutcome_answer : (list) (grace.actor_identity.Attestation) ;
readOutcome_writes : (list) (grace.actor_identity_seam.Write) ;
}.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_stringCap : Z ;
runtime_instantKey : forall (_ : string) , string ;
runtime_instantMinus : forall (_ : string) , forall (_ : string) , string ;
}.

Inductive VerificationFailure : Type :=
| VerificationFailure_ProofInvalid : forall (_ : unit) , VerificationFailure
| VerificationFailure_ActorUnknownInRegistry : forall (_ : unit) , VerificationFailure
| VerificationFailure_RegistryUnavailable : forall (_ : unit) , VerificationFailure
| VerificationFailure_MechanismUnavailable : forall (_ : unit) , VerificationFailure.

Inductive VerifyAnswer : Type :=
| VerifyAnswer_Verified : forall (_ : unit) , VerifyAnswer
| VerifyAnswer_FailedVerification : forall (_ : grace.actor_identity_seam.VerificationFailure) , VerifyAnswer
| VerifyAnswer_NotKnown : forall (_ : unit) , VerifyAnswer.

Record VerifyOutcome : Type := Build_VerifyOutcome {
verifyOutcome_answer : grace.actor_identity_seam.VerifyAnswer ;
verifyOutcome_writes : (list) (grace.actor_identity_seam.Write) ;
}.

