(* Event Log's printed `append`, called for each record in turn, is the journal bond's `appends` (unit `proof: the journal bond,
   on Task alone`, step 3). journal_form.v proves the equation of the log for a model: a row for each stream holds the next
   number, is read with the action, is laid over by the action's own writes, and the records come out numbered from it. This
   file proves that the printed `append` is that model: each call is made on a read that holds the earlier calls' writes laid
   over it (a record put in the events, a row put before the rows, which `find` reads first), and what the calls write is
   `appends`: the stream, the number, the data of each record and the number each stream's row holds after them.
   Left out of the equation, because the host's and not the atom's: the event id and the instant a record carries
   (`read_allocatedEventId`, `read_now`). The number Event Log keeps is a whole number (Z); the model's is a natural number, and
   the two meet where each row holds a number of one or more (Event Log's own: a first record is numbered 1, and a row is
   written with one more than the number it gave). That, the host's checks of the supplied stream and of the payload (the
   premises of an admitted call) and `equal_string` of equality.v are all it rests on. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.micromega.Lia.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.equality hydra.core.lib.logic hydra.core.lib.optionals hydra.core.lib.math hydra.core.lib.ordering.
Require Import grace.event_log grace.event_log_seam grace.event_log_service equality journal_form.
Import ListNotations.

(* the rows of a read, as the model has them: the first row found for the stream, its number *)
Definition rows_of (streams : list grace.event_log.EventLogStream) : string -> option nat :=
  fun s => match hydra.core.lib.lists.find (fun r => hydra.core.lib.equality.equal (grace.event_log.eventLogStream_stream r) s) streams with
           | Some r => Some (Z.to_nat (grace.event_log.eventLogStream_nextSequenceNumber r)) | None => None end.
(* every row holds a number of one or more *)
Definition rows_ok (streams : list grace.event_log.EventLogStream) : Prop :=
  forall r, In r streams -> (1 <= grace.event_log.eventLogStream_nextSequenceNumber r)%Z.
(* a read for the call that appends to `s` *)
Definition for_stream (reads : grace.event_log_seam.Read) (s : string) : grace.event_log_seam.Read :=
  grace.event_log_seam.Build_Read (grace.event_log_seam.read_now reads) (grace.event_log_seam.read_allocatedEventId reads)
    (grace.event_log_seam.read_events reads) s (grace.event_log_seam.read_eventLogStreams reads).
(* a read with the action's own writes laid over it *)
Fixpoint lay (reads : grace.event_log_seam.Read) (ws : list grace.event_log_seam.Write) : grace.event_log_seam.Read :=
  match ws with
  | [] => reads
  | grace.event_log_seam.Write_Record e :: ws => lay (grace.event_log_seam.Build_Read (grace.event_log_seam.read_now reads)
      (grace.event_log_seam.read_allocatedEventId reads) (e :: grace.event_log_seam.read_events reads)
      (grace.event_log_seam.read_suppliedStream reads) (grace.event_log_seam.read_eventLogStreams reads)) ws
  | grace.event_log_seam.Write_EventLogStream w :: ws => lay (grace.event_log_seam.Build_Read (grace.event_log_seam.read_now reads)
      (grace.event_log_seam.read_allocatedEventId reads) (grace.event_log_seam.read_events reads)
      (grace.event_log_seam.read_suppliedStream reads) (w :: grace.event_log_seam.read_eventLogStreams reads)) ws
  | _ :: ws => lay reads ws
  end.
Definition records_of (ws : list grace.event_log_seam.Write) : list grace.event_log.Event :=
  flat_map (fun w => match w with grace.event_log_seam.Write_Record e => [e] | _ => [] end) ws.
(* the records `append` writes for each (stream, data) in turn, and the read they leave *)
Fixpoint append_each (rt : grace.event_log_seam.Runtime) (reads : grace.event_log_seam.Read) (ns : list (string * string))
  : option (list grace.event_log.Event * grace.event_log_seam.Read) :=
  match ns with
  | [] => Some ([], reads)
  | (s, d) :: ns =>
    match grace.event_log_service.append rt (for_stream reads s) d with
    | inr out => match append_each rt (lay reads (grace.event_log_seam.appendOutcome_writes out)) ns with
                 | Some (es, r) => Some (records_of (grace.event_log_seam.appendOutcome_writes out) ++ es, r) | None => None end
    | inl _ => None
    end
  end.
(* what the model calls a record *)
Definition model_event (e : grace.event_log.Event) : journal_form.Event string string :=
  {| at_stream := grace.event_log.event_stream e; number := Z.to_nat (grace.event_log.event_sequenceNumber e); data := grace.event_log.event_data e |}.
(* what the host's checks of an admitted call say of each append *)
Definition admitted (rt : grace.event_log_seam.Runtime) (ns : list (string * string)) : Prop :=
  forall s d, In (s, d) ns ->
    grace.event_log_seam.runtime_isMalformedSuppliedStream rt s = false /\
    grace.event_log_seam.runtime_isOmittedBytes rt d = false /\ grace.event_log_seam.runtime_isMalformedBytes rt d = false /\
    (grace.event_log_seam.runtime_byteLength rt d <= grace.event_log_seam.runtime_maxPayloadSize rt)%Z.

Lemma find_rows (streams : list grace.event_log.EventLogStream) (s : string) :
  hydra.core.lib.lists.find (fun r => hydra.core.lib.equality.equal (grace.event_log.eventLogStream_stream r) s) streams
  = List.find (fun r => String.eqb (grace.event_log.eventLogStream_stream r) s) streams.
Proof. induction streams as [|r rs IH]; [reflexivity|]. cbn. unfold hydra.core.lib.equality.equal. rewrite equal_string. destruct (String.eqb _ _); [reflexivity|exact IH]. Qed.

(* one call: the outcome's two writes *)
Lemma append_one rt reads s d (H : admitted rt [(s, d)]) :
  exists out, grace.event_log_service.append rt (for_stream reads s) d = inr out /\
  grace.event_log_seam.appendOutcome_writes out =
    [grace.event_log_seam.Write_Record (grace.event_log.Build_Event s
        (match List.find (fun r => String.eqb (grace.event_log.eventLogStream_stream r) s) (grace.event_log_seam.read_eventLogStreams reads) with
         | Some r => grace.event_log.eventLogStream_nextSequenceNumber r | None => 1%Z end)
        (grace.event_log_seam.read_now reads) d (grace.event_log_seam.read_allocatedEventId reads));
     grace.event_log_seam.Write_EventLogStream (grace.event_log.Build_EventLogStream s
        ((match List.find (fun r => String.eqb (grace.event_log.eventLogStream_stream r) s) (grace.event_log_seam.read_eventLogStreams reads) with
          | Some r => grace.event_log.eventLogStream_nextSequenceNumber r | None => 1%Z end) + 1)%Z)].
Proof.
  destruct (H s d (or_introl eq_refl)) as (A & B & C & D).
  unfold grace.event_log_service.append, hydra.core.lib.logic.ifElse, hydra.core.lib.logic.or, hydra.core.lib.ordering.gt.
  cbn. rewrite A, B, C. cbn. rewrite compare_z. 
  destruct (Z.compare _ _) eqn:E; try (exfalso; apply Z.compare_gt_iff in E; lia).
  all: rewrite find_rows; eexists; split; reflexivity.
Qed.

Lemma rows_cons_put (streams : list grace.event_log.EventLogStream) (s : string) (n : Z) (r : Rows string) :
  (forall t, rows_of streams t = r t) -> (0 <= n)%Z ->
  (match List.find (fun x => String.eqb (grace.event_log.eventLogStream_stream x) s) streams with
   | Some x => grace.event_log.eventLogStream_nextSequenceNumber x | None => 1%Z end) = n ->
  forall t, rows_of (grace.event_log.Build_EventLogStream s (n + 1) :: streams) t = put string string_dec r s (S (Z.to_nat n)) t.
Proof.
  intros R N _ t. unfold put. unfold rows_of in *. cbn. unfold hydra.core.lib.equality.equal at 1. rewrite equal_string.
  destruct (String.eqb s t) eqn:E.
  - apply String.eqb_eq in E. subst t. destruct (string_dec s s) as [_|X]; [|destruct (X eq_refl)].
    f_equal. f_equal. cbn. rewrite Z.add_1_r, Z2Nat.inj_succ by assumption. reflexivity.
  - rewrite <- (R t). destruct (string_dec t s) as [->|NE]; [rewrite String.eqb_refl in E; discriminate|reflexivity].
Qed.

Lemma rows_next (streams : list grace.event_log.EventLogStream) (s : string) (r : Rows string) :
  rows_ok streams -> (forall t, rows_of streams t = r t) ->
  (0 <= match List.find (fun x => String.eqb (grace.event_log.eventLogStream_stream x) s) streams with
        | Some x => grace.event_log.eventLogStream_nextSequenceNumber x | None => 1%Z end)%Z /\
  Z.to_nat (match List.find (fun x => String.eqb (grace.event_log.eventLogStream_stream x) s) streams with
            | Some x => grace.event_log.eventLogStream_nextSequenceNumber x | None => 1%Z end) = next (r s).
Proof.
  intros OK R. specialize (R s). unfold rows_of in R. rewrite find_rows in R.
  destruct (List.find _ streams) as [x|] eqn:E.
  - cbn in R. rewrite <- R. cbn. split; [|reflexivity]. apply find_some in E as [I _]. specialize (OK x I). lia.
  - cbn in R. rewrite <- R. cbn. split; [lia|reflexivity].
Qed.

(* the printed `append`, called for each (stream, data) in turn on a read that holds the earlier calls' writes, writes what the model's `appends` has *)
Theorem append_is_appends (rt : grace.event_log_seam.Runtime) (ns : list (string * string)) : admitted rt ns ->
  forall (reads : grace.event_log_seam.Read) (r : Rows string),
  rows_ok (grace.event_log_seam.read_eventLogStreams reads) -> (forall t, rows_of (grace.event_log_seam.read_eventLogStreams reads) t = r t) ->
  exists es reads', append_each rt reads ns = Some (es, reads') /\
    List.map model_event es = fst (appends string string string_dec r ns) /\
    rows_ok (grace.event_log_seam.read_eventLogStreams reads') /\
    (forall t, rows_of (grace.event_log_seam.read_eventLogStreams reads') t = snd (appends string string string_dec r ns) t).
Proof.
  induction ns as [|[s d] ns IH]; intros A reads r OK R.
  - cbn. exists [], reads. repeat split; auto.
  - assert (A1 : admitted rt [(s, d)]) by (intros s' d' [E|[]]; apply A; left; exact E).
    assert (A2 : admitted rt ns) by (intros s' d' I; apply A; right; exact I).
    destruct (append_one rt reads s d A1) as (out & Ho & Hw).
    destruct (rows_next _ s r OK R) as (N0 & N1).
    remember (match List.find (fun x => String.eqb (grace.event_log.eventLogStream_stream x) s) (grace.event_log_seam.read_eventLogStreams reads) with
              | Some x => grace.event_log.eventLogStream_nextSequenceNumber x | None => 1%Z end) as nz eqn:Enz.
    set (reads1 := lay reads (grace.event_log_seam.appendOutcome_writes out)).
    assert (R1 : grace.event_log_seam.read_eventLogStreams reads1 = grace.event_log.Build_EventLogStream s (nz + 1) :: grace.event_log_seam.read_eventLogStreams reads)
      by (subst reads1; rewrite Hw; reflexivity).
    assert (OK1 : rows_ok (grace.event_log_seam.read_eventLogStreams reads1)).
    { rewrite R1. intros x [<-|I]; [cbn; lia|exact (OK x I)]. }
    assert (RR : forall t, rows_of (grace.event_log_seam.read_eventLogStreams reads1) t = put string string_dec r s (S (Z.to_nat nz)) t)
      by (rewrite R1; exact (rows_cons_put _ s nz r R N0 (eq_sym Enz))).
    destruct (IH A2 reads1 _ OK1 RR) as (es & reads' & Hs & Hm & OK' & R').
    exists (records_of (grace.event_log_seam.appendOutcome_writes out) ++ es), reads'. cbn [append_each]. rewrite Ho. fold reads1. rewrite Hs.
    cbn [appends]. rewrite <- N1 in *. destruct (appends string string string_dec (put string string_dec r s (S (Z.to_nat nz))) ns) as [es0 r0] eqn:Ea.
    rewrite Hw. cbn [fst snd] in *. cbn [records_of flat_map app]. repeat split.
    all: first [exact OK' | exact R' | (cbn [List.map]; rewrite Hm; unfold model_event; cbn; f_equal; rewrite Enz; reflexivity)].
Qed.
Print Assumptions append_is_appends.
