(* Event Log's invariants kept by every action that writes: each statement generated from its invariant's rule
   (event_log_invariant_statements.v, by tools/grace/rocq_statements.py) and proved here. Identity 5 and Invariant 6.1
   close by the shared proof for the form (invariant_form.v). Invariant 3.1 by [Append] is false, shown by a read of
   its own: a stream whose next sequence number is the one its landed event already carries holds Invariant 3.1, and
   [Append] lands a second event with that number. No rule of the page says, of one read, that a stream's next
   sequence number stands above every sequence number its landed events carry. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.event_log grace.event_log_seam grace.event_log_service.
Require Import equality refusal_form event_log_refusals call_form invariant_form event_log_answer_statements event_log_invariant_statements.
Import ListNotations.

(* By the shared proof for the form. *)
Theorem identity_5_kept_by_append_holds : identity_5_kept_by_append. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_append_holds : invariant_6_1_kept_by_append. Proof. kept_form. Qed.

(* The one that is false. *)
Open Scope string_scope.

Definition rt0 : grace.event_log_seam.Runtime :=
  grace.event_log_seam.Build_Runtime (fun _ => false) (fun _ => false) (fun s => s) 10%Z (fun _ => false)
    (fun _ _ => false) (fun _ => false) (fun _ => false) (fun _ => false) (fun _ => 1%Z).
Definition landed : grace.event_log.Event := grace.event_log.Build_Event "s" 1%Z "t0" "d0" "e1".
Definition reads0 : grace.event_log_seam.Read :=
  grace.event_log_seam.Build_Read "t1" "e2" [landed] "s" [grace.event_log.Build_EventLogStream "s" 1%Z].

Theorem invariant_3_1_not_kept_by_append : ~ invariant_3_1_kept_by_append.
Proof.
  intro H.
  destruct (grace.event_log_service.append rt0 reads0 "d1") as [r | out] eqn:Hc.
  - revert Hc. unfold grace.event_log_service.append, hydra.core.lib.logic.ifElse, hydra.core.lib.logic.or,
      hydra.core.lib.optionals.match_. cbn. rewrite gt_means. cbn. discriminate.
  - assert (Hk := H rt0 reads0 "d1" out).
    revert Hk Hc. unfold grace.event_log_service.append, hydra.core.lib.logic.ifElse, hydra.core.lib.logic.or,
      hydra.core.lib.optionals.match_. cbn. rewrite gt_means, equal_string. cbn.
    intros Hk Hc. injection Hc as <-.
    unfold invariant_3_1 in Hk. cbn in Hk.
    assert (Hn := Hk ltac:(intros a b [<- | []] [<- | []] _ _; reflexivity) eq_refl).
    specialize (Hn (grace.event_log.Build_Event "s" 1%Z "t1" "d1" "e2") landed).
    cbn in Hn. discriminate (Hn (or_introl eq_refl) (or_intror (or_introl eq_refl)) eq_refl eq_refl).
Qed.
