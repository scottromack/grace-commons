(* The one thing asked of the store is needed. A store that lets a row read as absent pass, though another action has
   made it since, numbers two records 1. *)
Require Import Stdlib.Lists.List Stdlib.Arith.Arith. Require Import journal_form. Import ListNotations.
Definition lax (now was : option nat) : bool := match was, now with None, _ => true | Some a, Some b => Nat.eqb a b | _, None => false end.
Definition t (d : nat) : Try nat nat := {| named := [(0, d)] ; read := fun _ => None |}.
Example two_firsts : map (number nat nat) (log nat nat (fst (run nat nat Nat.eq_dec lax (empty nat nat) [t 7; t 8]))) = [1; 1].
Proof. reflexivity. Qed.
(* a sound store refuses the second, and it is not among the committed *)
Definition sound (now was : option nat) : bool := match was, now with None, None => true | Some a, Some b => Nat.eqb a b | _, _ => false end.
Example one_first : map (number nat nat) (log nat nat (fst (run nat nat Nat.eq_dec sound (empty nat nat) [t 7; t 8]))) = [1].
Proof. reflexivity. Qed.
