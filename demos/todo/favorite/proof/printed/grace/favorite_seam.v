(* Generated from library/atoms/favorite.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.favorite.
Record Event : Type := Build_Event {
event_action : string ;
event_favorite : grace.favorite.Favorite ;
}.

Record ListFavorites : Type := Build_ListFavorites {
listFavorites_itemReference : string ;
listFavorites_firstMarkedInstant : string ;
}.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.favorite.Favorite) , Write
| Write_Append : forall (_ : grace.favorite_seam.Event) , Write
| Write_TakeOut : forall (_ : grace.favorite.Favorite) , Write.

Record ListOutcome : Type := Build_ListOutcome {
listOutcome_answer : (list) (grace.favorite_seam.ListFavorites) ;
listOutcome_writes : (list) (grace.favorite_seam.Write) ;
}.

Record LookUpOutcome : Type := Build_LookUpOutcome {
lookUpOutcome_answer : string ;
lookUpOutcome_writes : (list) (grace.favorite_seam.Write) ;
}.

Record MarkOutcome : Type := Build_MarkOutcome {
markOutcome_answer : string ;
markOutcome_writes : (list) (grace.favorite_seam.Write) ;
}.

Inductive MarkRejection : Type :=
| MarkRejection_InvalidPersonReference : forall (_ : unit) , MarkRejection
| MarkRejection_InvalidItemReference : forall (_ : unit) , MarkRejection.

Record Read : Type := Build_Read {
read_now : string ;
read_favorites : (list) (grace.favorite.Favorite) ;
}.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_stringCap : Z ;
runtime_instantKey : forall (_ : string) , string ;
runtime_instantMinus : forall (_ : string) , forall (_ : string) , string ;
}.

Record UnmarkOutcome : Type := Build_UnmarkOutcome {
unmarkOutcome_answer : string ;
unmarkOutcome_writes : (list) (grace.favorite_seam.Write) ;
}.

Inductive UnmarkRejection : Type :=
| UnmarkRejection_InvalidPersonReference : forall (_ : unit) , UnmarkRejection
| UnmarkRejection_InvalidItemReference : forall (_ : unit) , UnmarkRejection.

