(* Event Log's invariants kept by every action that writes: each statement generated from its invariant's rule
   (event_log_invariant_statements.v, by tools/grace/rocq_statements.py) and proved here. Identity 5 and Invariant 6.1
   close by the shared proof for the form (invariant_form.v). Invariant 4.2 and Invariant 3.1 are proved by hand: they
   are about the row that keeps a stream's next sequence number, which the shared form does not read. Invariant 3.1 by
   [Append] was shown false until the page said Invariant 4.2, since a stream whose next number is one a landed event
   already carries holds Invariant 3.1 and lands a second event with it. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool Stdlib.micromega.Lia.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.event_log grace.event_log_seam grace.event_log_service.
Require Import equality refusal_form event_log_refusals call_form invariant_form event_log_answer_statements event_log_invariant_statements.
Import ListNotations.
Arguments string_dec : simpl never.

(* By the shared proof for the form. *)
Theorem identity_5_kept_by_append_holds : identity_5_kept_by_append. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_append_holds : invariant_6_1_kept_by_append. Proof. kept_form. Qed.

(* A stream's next sequence number in one read: what the statement says of it, and what [Append] looks up, are one. *)
Definition next_is (rows : list grace.event_log.EventLogStream) (s : string) (n : Z) : Prop :=
  (exists (row_before row_after : list grace.event_log.EventLogStream) (row : grace.event_log.EventLogStream), rows = row_before ++ row :: row_after /\ Forall (fun r : grace.event_log.EventLogStream => grace.event_log.eventLogStream_stream r <> s) row_before /\ grace.event_log.eventLogStream_stream row = s /\ n = grace.event_log.eventLogStream_nextSequenceNumber row) \/ (Forall (fun r : grace.event_log.EventLogStream => grace.event_log.eventLogStream_stream r <> s) rows /\ n = 1%Z).

Definition next_of (rows : list grace.event_log.EventLogStream) (s : string) : Z :=
  match hydra.core.lib.lists.find (fun r => hydra.core.lib.equality.equal (grace.event_log.eventLogStream_stream r) s) rows with
  | Some row => grace.event_log.eventLogStream_nextSequenceNumber row | None => 1%Z end.

Lemma next_cons r rows s :
  next_of (r :: rows) s = if string_dec (grace.event_log.eventLogStream_stream r) s then grace.event_log.eventLogStream_nextSequenceNumber r else next_of rows s.
Proof.
  unfold next_of, hydra.core.lib.equality.equal. cbn. destruct (string_dec _ s) as [E | E].
  - rewrite (proj2 (equal_means _ _) E). reflexivity.
  - destruct (hydra_eq _ _) eqn:Q; [apply equal_means in Q; contradiction | reflexivity].
Qed.

Lemma next_is_of rows s n : next_is rows s n <-> n = next_of rows s.
Proof.
  induction rows as [| r rows IH].
  - unfold next_is, next_of. cbn. split; [intros [(b & a & x & Hx & _) | [_ ->]] | intros ->; right; auto]; [destruct b; discriminate Hx | reflexivity].
  - rewrite next_cons. destruct (string_dec (grace.event_log.eventLogStream_stream r) s) as [E | E].
    + split; [| intros ->; left; exists [], rows, r; auto].
      intros [(b & a & x & Hx & F & Hs & ->) | [F _]].
      * destruct b as [| y b]; injection Hx as <- _; [reflexivity | inversion F; contradiction].
      * inversion F; contradiction.
    + rewrite <- IH. split.
      * intros [(b & a & x & Hx & F & Hs & ->) | [F ->]]; [| right; inversion F; auto].
        destruct b as [| y b]; injection Hx as -> Hx; [contradiction | left; exists b, a, x; inversion F; auto].
      * intros [(b & a & x & -> & F & Hs & ->) | [F ->]]; [left; exists (r :: b), a, x; auto | right; auto].
Qed.

(* A row put under one stream leaves every other stream's number as it was. *)
Lemma next_filter rows s0 s : s <> s0 ->
  next_of (List.filter (fun o => negb (String.eqb (grace.event_log.eventLogStream_stream o) s0)) rows) s = next_of rows s.
Proof.
  intro D. induction rows as [| r rows IH]; [reflexivity |]. cbn [List.filter].
  destruct (String.eqb_spec (grace.event_log.eventLogStream_stream r) s0) as [E | E]; cbn [negb];
    rewrite !next_cons, ?IH; destruct (string_dec _ s); congruence.
Qed.

(* The read after an [Append] that landed. *)
Lemma append_after rt reads data out :
  grace.event_log_service.append rt reads data = inr out ->
  let s := grace.event_log_seam.read_suppliedStream reads in let n := next_of (grace.event_log_seam.read_eventLogStreams reads) s in
  let e := grace.event_log.Build_Event s n (grace.event_log_seam.read_now reads) data (grace.event_log_seam.read_allocatedEventId reads) in
  let r := after reads (grace.event_log_seam.appendOutcome_writes out) in
  (forall x, In x (grace.event_log_seam.read_events r) -> x = e \/ In x (grace.event_log_seam.read_events reads)) /\
  (forall s', next_of (grace.event_log_seam.read_eventLogStreams r) s' = if string_dec s s' then (n + 1)%Z else next_of (grace.event_log_seam.read_eventLogStreams reads) s').
Proof.
  unfold grace.event_log_service.append, hydra.core.lib.logic.ifElse. intro H.
  repeat match type of H with (if ?b then _ else _) = _ => destruct b; [discriminate H |] end.
  injection H as <-. cbn. split.
  - intros x [<- | Hx]; [left; reflexivity | right; apply filter_In in Hx; tauto].
  - intro s'. rewrite next_cons. cbn. destruct (string_dec _ s') as [E | E]; [reflexivity | apply next_filter; congruence].
Qed.

Theorem invariant_4_2_kept_by_append_holds : invariant_4_2_kept_by_append.
Proof.
  intros rt reads data out H Hc t n Hin Hn. destruct (append_after _ _ _ _ Hc) as [He Hr].
  apply (next_is_of _ (grace.event_log.event_stream t)) in Hn. rewrite Hr in Hn.
  assert (Old : In t (grace.event_log_seam.read_events reads) -> (grace.event_log.event_sequenceNumber t < next_of (grace.event_log_seam.read_eventLogStreams reads) (grace.event_log.event_stream t))%Z)
    by (intro Ht; apply (H t _ Ht); apply next_is_of; reflexivity).
  destruct (He t Hin) as [-> | Ht].
  - cbn in *. destruct (string_dec _ _); [lia | contradiction].
  - specialize (Old Ht). destruct (string_dec _ _) as [E | E]; [rewrite E in Hn |]; lia.
Qed.

Theorem invariant_3_1_kept_by_append_holds : invariant_3_1_kept_by_append.
Proof.
  intros rt reads data out H N Hc a b Ha Hb Hs Hq. destruct (append_after _ _ _ _ Hc) as [He _].
  assert (Below : forall t, In t (grace.event_log_seam.read_events reads) -> (grace.event_log.event_sequenceNumber t < next_of (grace.event_log_seam.read_eventLogStreams reads) (grace.event_log.event_stream t))%Z)
    by (intros t Ht; apply (N t _ Ht); apply next_is_of; reflexivity).
  destruct (He a Ha) as [-> | Ha'], (He b Hb) as [-> | Hb']; [reflexivity | | | exact (H a b Ha' Hb' Hs Hq)]; cbn in *.
  - specialize (Below b Hb'). rewrite <- Hs in Below. lia.
  - specialize (Below a Ha'). rewrite Hs in Below. lia.
Qed.
