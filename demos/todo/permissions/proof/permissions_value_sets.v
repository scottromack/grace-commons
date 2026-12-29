(* Generated from library/atoms/permissions.idd by tools/grace/rocq_statements.py: what `equal` means
   on each value set the rules compare. Trusted, not proved: Hydra's library declares hydra_eq an axiom over every type. *)

Require Import grace.permissions.
Require Import hydra.lib.base equality refusal_form.

(* What equal means on GrantState, a value set the rules compare: two of its values are equal exactly when they are the same value. Trusted, not proved; a person reads it. *)
Axiom equal_grant_state : forall a b : grace.permissions.GrantState, @hydra_eq grace.permissions.GrantState a b = true <-> a = b.
#[export] Instance equal_means_grant_state : Equal_means grace.permissions.GrantState := equal_grant_state.

