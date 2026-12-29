(* What equal means for strings, and what Hydra's ordering means on whole numbers and on strings, and for no other type. Hydra's
   library declares hydra_eq and hydra_compare as axioms over every type, so a proof about `equal` or `gt` stops
   there; these statements say what they mean for these two. They are trusted, not proved: a person reads them.
   Nothing of one atom is named here: Task's proofs and List's rest on them alike (moved, word for word, from
   task_equality.v when List's proofs came; unit `proof: Task's forms tried on List, as they stand`). *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.
Require Import hydra.lib.base.

(* 1. Two strings are equal exactly when they are the same string. *)
Axiom equal_string : forall a b : string, @hydra_eq string a b = String.eqb a b.

(* 3. Hydra's comparison of two whole numbers is Rocq's: the order of Z. *)
Axiom compare_z : forall a b : Z, @hydra_compare Z a b = Z.compare a b.

(* 4. Hydra's comparison of two strings is Rocq's: the order of String.compare, character by character. *)
Axiom compare_string : forall a b : string, @hydra_compare string a b = String.compare a b.
