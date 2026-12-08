(* Generated from library/atoms/favorite.idd by tools/grace/lower_types.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Inductive FavoriteState : Type :=
| FavoriteState_Marked : forall (_ : unit) , FavoriteState
| FavoriteState_Unmarked : forall (_ : unit) , FavoriteState.

Record Favorite : Type := Build_Favorite {
favorite_personReference : string ;
favorite_itemReference : string ;
favorite_firstMarkedInstant : string ;
favorite_status : grace.favorite.FavoriteState ;
}.

