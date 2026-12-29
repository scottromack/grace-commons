(* Generated from library/atoms/assignment.idd by tools/grace/rocq_statements.py: what `equal` means
   on each value set the rules compare. Trusted, not proved: Hydra's library declares hydra_eq an axiom over every type. *)

Require Import grace.assignment.
Require Import hydra.lib.base equality refusal_form.

(* What equal means on AssignmentState, a value set the rules compare: two of its values are equal exactly when they are the same value. Trusted, not proved; a person reads it. *)
Axiom equal_assignment_state : forall a b : grace.assignment.AssignmentState, @hydra_eq grace.assignment.AssignmentState a b = true <-> a = b.
#[export] Instance equal_means_assignment_state : Equal_means grace.assignment.AssignmentState := equal_assignment_state.

