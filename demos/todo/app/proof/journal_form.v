(* The journal bond, the whole promise as one equation: a stream IS what the committed actions' rules name for it, in
   commit order, numbered 1, 2, 3 and on. Lost, doubled, misnumbered, misordered, misfiled, reworded and extra records
   each break the equation. The numbering is Event Log's own: a row for each stream holds the next number, is read with
   the action, and is written in the same batch (demos/todo/event-log, `append`).
   Not claimed here: that the app's calls are these appends. The app appends to Event Log, each of its three journals a stream
   (gen/shared_todo_journals.ts; grace-commons a2b57d66), and what is not proved is that those appends are the equation's: no page and
   no count names the journal bond as proved for the app. *)
Require Import Stdlib.Lists.List Stdlib.Arith.Arith Stdlib.Bool.Bool Stdlib.micromega.Lia.
Import ListNotations.
Section Journal.
Variables (Stream Data : Type) (sdec : forall a b : Stream, {a = b} + {a <> b}).
Definition Named := (Stream * Data)%type.                      (* what a rule names: a stream and the contents *)
Record Event := { at_stream : Stream ; number : nat ; data : Data }.
Definition Rows := Stream -> option nat.
Record Db := { rows : Rows ; log : list Event }.
Definition next (r : option nat) : nat := match r with Some n => n | None => 1 end.
Definition put (r : Rows) (s : Stream) (n : nat) : Rows := fun t => if sdec t s then Some n else r t.
(* one append after another, each reading the rows with this action's own writes laid over *)
Fixpoint appends (r : Rows) (ns : list Named) : list Event * Rows := match ns with
  | [] => ([], r)
  | (s, d) :: ns => let n := next (r s) in let '(es, r') := appends (put r s (S n)) ns in
      ({| at_stream := s ; number := n ; data := d |} :: es, r') end.
(* the store's test that a read has not gone stale. All that is asked of it: what passes for the same IS the same, a row
   read as absent and there now among them. *)
Variable same : option nat -> option nat -> bool.
Hypothesis same_is : forall a b, same a b = true -> a = b.
(* a try: what the action's rules name on the state it read, and the rows it read. Others may have committed since. *)
Record Try := { named : list Named ; read : Rows }.
Definition fresh (now : Db) (t : Try) : bool := forallb (fun n => same (rows now (fst n)) (read t (fst n))) (named t).
Definition touches (s : Stream) (ns : list Named) : bool := existsb (fun n => if sdec s (fst n) then true else false) ns.
Definition commit (now : Db) (t : Try) : Db := let '(es, r) := appends (read t) (named t) in
  {| log := log now ++ es ; rows := fun s => if touches s (named t) then r s else rows now s |}.
(* any tries at all, in the order they reach the store: a stale one leaves nothing and is not among the committed *)
Fixpoint run (now : Db) (ts : list Try) : Db * list Try := match ts with
  | [] => (now, [])
  | t :: ts => if fresh now t then let '(d, c) := run (commit now t) ts in (d, t :: c) else run now ts end.

Definition of_stream (s : Stream) (es : list Event) : list Event := filter (fun e => if sdec s (at_stream e) then true else false) es.
Definition for_stream (s : Stream) (ns : list Named) : list Data := map snd (filter (fun n => if sdec s (fst n) then true else false) ns).
Fixpoint numbered (s : Stream) (n : nat) (ds : list Data) : list Event := match ds with
  | [] => [] | d :: ds => {| at_stream := s ; number := n ; data := d |} :: numbered s (S n) ds end.

Lemma numbered_app s ds : forall n es, numbered s n (ds ++ es) = numbered s n ds ++ numbered s (n + length ds) es.
Proof. induction ds as [|d ds IH]; intros n es; cbn; [rewrite Nat.add_0_r; reflexivity|]. rewrite IH. do 3 f_equal. lia. Qed.
Lemma appends_stream s ns : forall r es r', appends r ns = (es, r') ->
  of_stream s es = numbered s (next (r s)) (for_stream s ns) /\ next (r' s) = next (r s) + length (for_stream s ns)
  /\ (touches s ns = false -> r' s = r s).
Proof.
  induction ns as [|[t d] ns IH]; intros r es r' H; cbn in H; [injection H as <- <-; cbn; repeat split; lia|].
  destruct (appends (put r t (S (next (r t)))) ns) as [es0 r0] eqn:E. injection H as <- <-. destruct (IH _ _ _ E) as (A & B & C).
  unfold of_stream, for_stream, touches in *. cbn. unfold put in *. destruct (sdec s t) as [->|N]; cbn in *.
  - destruct (sdec t t) as [_|X]; [|destruct (X eq_refl)]. cbn in *. rewrite A, B. repeat split; [lia|discriminate].
  - rewrite A, B. repeat split. exact C.
Qed.
Definition Whole (d : Db) (c : list Try) : Prop := forall s,
  of_stream s (log d) = numbered s 1 (for_stream s (flat_map named c)) /\ next (rows d s) = 1 + length (for_stream s (flat_map named c)).
Lemma for_app s a b : for_stream s (a ++ b) = for_stream s a ++ for_stream s b.
Proof. unfold for_stream. rewrite filter_app, map_app. reflexivity. Qed.
Lemma untouched s ns : touches s ns = false -> for_stream s ns = [].
Proof. unfold touches, for_stream. induction ns as [|[t d] ns IH]; [reflexivity|]. cbn. destruct (sdec s t); cbn; [discriminate|exact IH]. Qed.
Lemma fresh_row now t s : fresh now t = true -> touches s (named t) = true -> rows now s = read t s.
Proof.
  unfold fresh, touches. intros F T. rewrite forallb_forall in F. apply existsb_exists in T as (n & I & E).
  destruct (sdec s (fst n)) as [->|]; [|discriminate E]. exact (same_is _ _ (F n I)).
Qed.
Lemma commit_whole now t c : Whole now c -> fresh now t = true -> Whole (commit now t) (c ++ [t]).
Proof.
  intros W F s. destruct (W s) as (A & B). unfold commit. destruct (appends (read t) (named t)) as [es r] eqn:E.
  destruct (appends_stream s _ _ _ _ E) as (P & Q & R). cbn. rewrite flat_map_app. cbn. rewrite app_nil_r, for_app, numbered_app, app_length.
  unfold of_stream in *. rewrite filter_app, A, P. destruct (touches s (named t)) eqn:T.
  - rewrite <- (fresh_row now t s F T) in *. rewrite Q, B. split; [reflexivity|lia].
  - rewrite (untouched s _ T) in *. cbn. rewrite !app_nil_r. split; [reflexivity|]. rewrite B. cbn. lia.
Qed.
Theorem journal_whole : forall ts now c, Whole now c -> forall d c', run now ts = (d, c') -> Whole d (c ++ c').
Proof.
  induction ts as [|t ts IH]; intros now c W d c' H; cbn in H; [injection H as <- <-; rewrite app_nil_r; exact W|].
  destruct (fresh now t) eqn:F; [|exact (IH _ _ W _ _ H)]. destruct (run (commit now t) ts) as [d0 c0] eqn:E. injection H as <- <-.
  replace (c ++ t :: c0) with ((c ++ [t]) ++ c0) by (rewrite <- app_assoc; reflexivity). exact (IH _ _ (commit_whole _ _ _ W F) _ _ E).
Qed.
Definition empty : Db := {| rows := fun _ => None ; log := [] |}.
Corollary the_journal_bond ts d c : run empty ts = (d, c) -> forall s, of_stream s (log d) = numbered s 1 (for_stream s (flat_map named c)).
Proof. intros H s. assert (W : Whole empty []) by (intros t; cbn; split; reflexivity). exact (proj1 (journal_whole ts empty [] W d c H s)). Qed.
(* 4: what stands stays, at its number: a later log begins with the earlier one *)
Theorem kept_as_written : forall ts now d c, run now ts = (d, c) -> exists more, log d = log now ++ more.
Proof.
  induction ts as [|t ts IH]; intros now d c H; cbn in H; [injection H as <- <-; exists []; rewrite app_nil_r; reflexivity|].
  destruct (fresh now t); [|exact (IH _ _ _ H)]. destruct (run (commit now t) ts) as [d0 c0] eqn:E. injection H as <- <-.
  destruct (IH _ _ _ E) as (m & ->). unfold commit. destruct (appends (read t) (named t)) as [es r]. cbn. exists (es ++ m). rewrite app_assoc. reflexivity.
Qed.
End Journal.
Print Assumptions the_journal_bond. Print Assumptions kept_as_written.
