(* Generated from library/atoms/profile.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.profile.
Record Event : Type := Build_Event {
event_action : string ;
event_profile : grace.profile.Profile ;
}.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.profile.Profile) , Write
| Write_Append : forall (_ : grace.profile_seam.Event) , Write
| Write_TakeOut : forall (_ : grace.profile.Profile) , Write
| Write_Erase : forall (_ : grace.profile.Profile) , Write.

Record CreateOutcome : Type := Build_CreateOutcome {
createOutcome_answer : string ;
createOutcome_writes : (list) (grace.profile_seam.Write) ;
}.

Inductive CreateRejection : Type :=
| CreateRejection_InvalidRequest : forall (_ : unit) , CreateRejection
| CreateRejection_InvalidActor : forall (_ : unit) , CreateRejection
| CreateRejection_InvalidEmail : forall (_ : unit) , CreateRejection
| CreateRejection_InvalidUserName : forall (_ : unit) , CreateRejection
| CreateRejection_ProfileExists : forall (_ : unit) , CreateRejection
| CreateRejection_EmailTaken : forall (_ : unit) , CreateRejection.

Record DestroyDestroyed : Type := Build_DestroyDestroyed {
destroyDestroyed_actorId : string ;
}.

Inductive DestroyAnswer : Type :=
| DestroyAnswer_Destroyed : forall (_ : grace.profile_seam.DestroyDestroyed) , DestroyAnswer
| DestroyAnswer_None : forall (_ : unit) , DestroyAnswer.

Record DestroyOutcome : Type := Build_DestroyOutcome {
destroyOutcome_answer : grace.profile_seam.DestroyAnswer ;
destroyOutcome_writes : (list) (grace.profile_seam.Write) ;
}.

Inductive DestroyRejection : Type :=
| DestroyRejection_InvalidRequest : forall (_ : unit) , DestroyRejection
| DestroyRejection_InvalidActor : forall (_ : unit) , DestroyRejection.

Record FindByEmailFound : Type := Build_FindByEmailFound {
findByEmailFound_actorId : string ;
findByEmailFound_userName : (option) (string) ;
findByEmailFound_displayName : string ;
findByEmailFound_creationInstant : string ;
}.

Inductive FindByEmailAnswer : Type :=
| FindByEmailAnswer_Found : forall (_ : grace.profile_seam.FindByEmailFound) , FindByEmailAnswer
| FindByEmailAnswer_None : forall (_ : unit) , FindByEmailAnswer.

Record FindByEmailOutcome : Type := Build_FindByEmailOutcome {
findByEmailOutcome_answer : grace.profile_seam.FindByEmailAnswer ;
findByEmailOutcome_writes : (list) (grace.profile_seam.Write) ;
}.

Record Read : Type := Build_Read {
read_now : string ;
read_profiles : (list) (grace.profile.Profile) ;
}.

Record ReadProfileFound : Type := Build_ReadProfileFound {
readProfileFound_email : string ;
readProfileFound_userName : (option) (string) ;
readProfileFound_displayName : string ;
readProfileFound_creationInstant : string ;
}.

Inductive ReadProfileAnswer : Type :=
| ReadProfileAnswer_Found : forall (_ : grace.profile_seam.ReadProfileFound) , ReadProfileAnswer
| ReadProfileAnswer_None : forall (_ : unit) , ReadProfileAnswer.

Record ReadProfileOutcome : Type := Build_ReadProfileOutcome {
readProfileOutcome_answer : grace.profile_seam.ReadProfileAnswer ;
readProfileOutcome_writes : (list) (grace.profile_seam.Write) ;
}.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_emailCap : Z ;
runtime_userNameCap : Z ;
runtime_trim : forall (_ : string) , string ;
runtime_normalizeEmail : forall (_ : string) , string ;
runtime_inValidEmails : forall (_ : string) , bool ;
}.

Record SetUserNameOutcome : Type := Build_SetUserNameOutcome {
setUserNameOutcome_answer : string ;
setUserNameOutcome_writes : (list) (grace.profile_seam.Write) ;
}.

Inductive SetUserNameRejection : Type :=
| SetUserNameRejection_InvalidRequest : forall (_ : unit) , SetUserNameRejection
| SetUserNameRejection_InvalidActor : forall (_ : unit) , SetUserNameRejection
| SetUserNameRejection_InvalidUserName : forall (_ : unit) , SetUserNameRejection
| SetUserNameRejection_UnknownProfile : forall (_ : unit) , SetUserNameRejection.

