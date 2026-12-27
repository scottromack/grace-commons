(* Generated from library/atoms/session.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.session.
Record Event : Type := Build_Event {
event_action : string ;
event_session : grace.session.Session ;
}.

Definition Filter : Type := string.

Record IssueIssued : Type := Build_IssueIssued {
issueIssued_sessionTokenDigest : string ;
issueIssued_sessionId : string ;
}.

Inductive IssueAnswer : Type :=
| IssueAnswer_Issued : forall (_ : grace.session_seam.IssueIssued) , IssueAnswer.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.session.Session) , Write
| Write_Append : forall (_ : grace.session_seam.Event) , Write
| Write_TakeOut : forall (_ : string) , Write.

Record IssueOutcome : Type := Build_IssueOutcome {
issueOutcome_answer : grace.session_seam.IssueAnswer ;
issueOutcome_writes : (list) (grace.session_seam.Write) ;
}.

Inductive IssueRejection : Type :=
| IssueRejection_InvalidRequest : forall (_ : unit) , IssueRejection.

Record Read : Type := Build_Read {
read_now : string ;
read_allocatedSessionTokenDigest : string ;
read_allocatedSessionId : string ;
read_sessions : (list) (grace.session.Session) ;
}.

Record ReadSession : Type := Build_ReadSession {
readSession_effectiveStatus : string ;
readSession_principalRef : string ;
readSession_credentialId : string ;
readSession_issuedByRef : string ;
readSession_issuedAt : string ;
readSession_expiresAt : string ;
readSession_status : grace.session.SessionState ;
readSession_revokedAt : (option) (string) ;
readSession_revokedByRef : (option) (string) ;
readSession_revocationReason : (option) (string) ;
readSession_sessionId : string ;
}.

Record ReadOutcome : Type := Build_ReadOutcome {
readOutcome_answer : (list) (grace.session_seam.ReadSession) ;
readOutcome_writes : (list) (grace.session_seam.Write) ;
}.

Record ReadSessionAnswer : Type := Build_ReadSessionAnswer {
readSessionAnswer_sessionId : string ;
readSessionAnswer_principalRef : string ;
readSessionAnswer_credentialId : string ;
readSessionAnswer_issuedByRef : string ;
readSessionAnswer_issuedAt : string ;
readSessionAnswer_expiresAt : string ;
readSessionAnswer_effectiveStatus : string ;
readSessionAnswer_revokedAt : (option) (string) ;
readSessionAnswer_revokedByRef : (option) (string) ;
readSessionAnswer_revocationReason : (option) (string) ;
}.

Record ReadSessionOutcome : Type := Build_ReadSessionOutcome {
readSessionOutcome_answer : grace.session_seam.ReadSessionAnswer ;
readSessionOutcome_writes : (list) (grace.session_seam.Write) ;
}.

Inductive ReadSessionRejection : Type :=
| ReadSessionRejection_NotKnown : forall (_ : unit) , ReadSessionRejection.

Record RevokeOutcome : Type := Build_RevokeOutcome {
revokeOutcome_answer : string ;
revokeOutcome_writes : (list) (grace.session_seam.Write) ;
}.

Inductive RevokeRejection : Type :=
| RevokeRejection_InvalidRequest : forall (_ : unit) , RevokeRejection
| RevokeRejection_AlreadyTerminal : forall (_ : unit) , RevokeRejection
| RevokeRejection_NotKnown : forall (_ : unit) , RevokeRejection.

Record RevokeSessionsForCredentialOutcome : Type := Build_RevokeSessionsForCredentialOutcome {
revokeSessionsForCredentialOutcome_answer : string ;
revokeSessionsForCredentialOutcome_writes : (list) (grace.session_seam.Write) ;
}.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_tokenEntropy : Z ;
runtime_defaultSessionDuration : Z ;
runtime_zeroDuration : Z ;
runtime_maximumLength : Z ;
runtime_filterMatches : forall (_ : grace.session_seam.Filter) , forall (_ : grace.session.Session) , bool ;
runtime_isMalformedInt : forall (_ : Z) , bool ;
runtime_isBlankInt : forall (_ : Z) , bool ;
runtime_instantKey : forall (_ : string) , string ;
runtime_instantMinus : forall (_ : string) , forall (_ : string) , string ;
runtime_instantPlusSeconds : forall (_ : string) , forall (_ : Z) , string ;
}.

Record ValidateValid : Type := Build_ValidateValid {
validateValid_principalRef : string ;
validateValid_expiresAt : string ;
}.

Inductive ValidationFailure : Type :=
| ValidationFailure_Expired : forall (_ : unit) , ValidationFailure
| ValidationFailure_Revoked : forall (_ : unit) , ValidationFailure
| ValidationFailure_NotKnown : forall (_ : unit) , ValidationFailure.

Inductive ValidateAnswer : Type :=
| ValidateAnswer_Valid : forall (_ : grace.session_seam.ValidateValid) , ValidateAnswer
| ValidateAnswer_Invalid : forall (_ : grace.session_seam.ValidationFailure) , ValidateAnswer.

Record ValidateOutcome : Type := Build_ValidateOutcome {
validateOutcome_answer : grace.session_seam.ValidateAnswer ;
validateOutcome_writes : (list) (grace.session_seam.Write) ;
}.

