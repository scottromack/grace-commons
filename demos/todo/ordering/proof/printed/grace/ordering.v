(* Generated from library/atoms/ordering.idd by tools/grace/lower_types.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Record Entry : Type := Build_Entry {
entry_itemId : string ;
entry_place : Z ;
entry_sequenceKey : string ;
}.

