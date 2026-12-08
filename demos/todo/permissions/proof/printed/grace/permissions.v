(* Generated from library/atoms/permissions.idd by tools/grace/lower_types.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Inductive GrantState : Type :=
| GrantState_Active : forall (_ : unit) , GrantState
| GrantState_Revoked : forall (_ : unit) , GrantState.

Record Grant : Type := Build_Grant {
grant_subjectRef : string ;
grant_actionScope : string ;
grant_grantedAt : string ;
grant_revokedAt : (option) (string) ;
grant_status : grace.permissions.GrantState ;
grant_grantId : string ;
}.

