(* Generated from library/atoms/notification.idd by tools/grace/rocq_statements.py: what `equal` means
   on each value set the rules compare. Trusted, not proved: Hydra's library declares hydra_eq an axiom over every type. *)

Require Import grace.notification.
Require Import hydra.lib.base equality refusal_form.

(* What equal means on NotificationState, a value set the rules compare: two of its values are equal exactly when they are the same value. Trusted, not proved; a person reads it. *)
Axiom equal_notification_state : forall a b : grace.notification.NotificationState, @hydra_eq grace.notification.NotificationState a b = true <-> a = b.
#[export] Instance equal_means_notification_state : Equal_means grace.notification.NotificationState := equal_notification_state.

