(* Generated from library/atoms/due-date.idd by tools/grace/lower_types.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Record DueDate : Type := Build_DueDate {
dueDate_itemReference : string ;
dueDate_dueDay : string ;
}.

