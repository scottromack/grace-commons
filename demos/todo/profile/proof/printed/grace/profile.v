(* Generated from library/atoms/profile.idd by tools/grace/lower_types.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Record Profile : Type := Build_Profile {
profile_actorId : string ;
profile_email : string ;
profile_userName : (option) (string) ;
profile_creationInstant : string ;
}.

