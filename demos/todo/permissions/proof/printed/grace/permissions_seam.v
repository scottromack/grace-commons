(* Generated from library/atoms/permissions.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.permissions.
Record Event : Type := Build_Event {
event_action : string ;
event_grant : grace.permissions.Grant ;
}.

Definition Filter : Type := string.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.permissions.Grant) , Write
| Write_Append : forall (_ : grace.permissions_seam.Event) , Write
| Write_TakeOut : forall (_ : string) , Write.

Record GrantOutcome : Type := Build_GrantOutcome {
grantOutcome_answer : string ;
grantOutcome_writes : (list) (grace.permissions_seam.Write) ;
}.

Inductive GrantRejection : Type :=
| GrantRejection_InvalidRequest : forall (_ : unit) , GrantRejection.

Record PermittedOutcome : Type := Build_PermittedOutcome {
permittedOutcome_answer : string ;
permittedOutcome_writes : (list) (grace.permissions_seam.Write) ;
}.

Record Read : Type := Build_Read {
read_now : string ;
read_allocatedGrantId : string ;
read_grants : (list) (grace.permissions.Grant) ;
}.

Record ReadGrant : Type := Build_ReadGrant {
readGrant_subjectRef : string ;
readGrant_actionScope : string ;
readGrant_grantedAt : string ;
readGrant_revokedAt : (option) (string) ;
readGrant_status : grace.permissions.GrantState ;
readGrant_grantId : string ;
}.

Inductive ReadGrantAnswer : Type :=
| ReadGrantAnswer_Grant : forall (_ : grace.permissions.Grant) , ReadGrantAnswer
| ReadGrantAnswer_None : forall (_ : unit) , ReadGrantAnswer.

Record ReadGrantOutcome : Type := Build_ReadGrantOutcome {
readGrantOutcome_answer : grace.permissions_seam.ReadGrantAnswer ;
readGrantOutcome_writes : (list) (grace.permissions_seam.Write) ;
}.

Record ReadOutcome : Type := Build_ReadOutcome {
readOutcome_answer : (list) (grace.permissions_seam.ReadGrant) ;
readOutcome_writes : (list) (grace.permissions_seam.Write) ;
}.

Record RevokeOutcome : Type := Build_RevokeOutcome {
revokeOutcome_answer : string ;
revokeOutcome_writes : (list) (grace.permissions_seam.Write) ;
}.

Inductive RevokeRejection : Type :=
| RevokeRejection_NotKnown : forall (_ : unit) , RevokeRejection
| RevokeRejection_NotActive : forall (_ : unit) , RevokeRejection.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_stringCap : Z ;
runtime_isMalformedFilter : forall (_ : grace.permissions_seam.Filter) , bool ;
runtime_grantFilterMatches : forall (_ : grace.permissions_seam.Filter) , forall (_ : grace.permissions.Grant) , bool ;
runtime_instantKey : forall (_ : string) , string ;
runtime_instantMinus : forall (_ : string) , forall (_ : string) , string ;
}.

