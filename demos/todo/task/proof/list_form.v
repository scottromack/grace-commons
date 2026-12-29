(* A list answer, the method: two lists in one strict order that hold the same records are one list, and the list
   Hydra's two sorts of a read give is in the order Execution Contract Read 5 states. Nothing of one atom is named here.
   The first form is copied: stdpp's Sorted_unique, mathcomp's irr_sorted_eq, Isabelle's sorted_distinct_set_unique. The
   second rests on what equality.v says of Hydra's order on strings (trusted, not proved). The sort by a whole number
   (Event Log's [Read], by sequence number) is the third: rising, and strictly where no two entries share one, on what
   equality.v says of Hydra's order on whole numbers (compare_z, trusted, not proved). *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.Sorting.Sorted Stdlib.Structures.OrderedTypeEx.
Require Import Stdlib.ZArith.ZArith Stdlib.micromega.Lia.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.ordering equality refusal_form.
Import ListNotations.
Local Open Scope list_scope.

Section Order.
Context {A : Type} (before : A -> A -> Prop).
Hypothesis never_itself : forall a, ~ before a a.
Hypothesis carries_on : forall a b c, before a b -> before b c -> before a c.
Theorem one_list (l m : list A) : StronglySorted before l -> StronglySorted before m ->
  (forall a, In a l <-> In a m) -> l = m.
Proof.
  revert m. induction l as [|x l IH]; intros m Sl Sm E.
  - destruct m as [|y m]; [reflexivity|]. destruct (proj2 (E y) (or_introl eq_refl)).
  - destruct m as [|y m]; [destruct (proj1 (E x) (or_introl eq_refl))|].
    apply StronglySorted_inv in Sl as [Sl Fx]. apply StronglySorted_inv in Sm as [Sm Fy].
    rewrite Forall_forall in Fx, Fy.
    assert (x = y) as <-.
    { destruct (proj1 (E x) (or_introl eq_refl)) as [->|I]; [reflexivity|].
      destruct (proj2 (E y) (or_introl eq_refl)) as [->|J]; [reflexivity|].
      destruct (never_itself x). exact (carries_on _ _ _ (Fx _ J) (Fy _ I)). }
    f_equal. apply IH; [exact Sl|exact Sm|]. intros a. split; intros I.
    + destruct (proj1 (E a) (or_intror I)) as [->|K]; [destruct (never_itself a (Fx _ I))|exact K].
    + destruct (proj2 (E a) (or_intror I)) as [->|K]; [destruct (never_itself a (Fy _ I))|exact K].
Qed.
End Order.

(* Hydra's order on two strings, from equality.v's compare_string: a strict order of which any two are one, the other
   or equal. *)
Lemma lt_string (a b : string) : hydra.core.lib.ordering.lt a b = true <-> String_as_OT.lt a b.
Proof.
  unfold hydra.core.lib.ordering.lt. rewrite compare_string. rewrite <- String_as_OT.cmp_lt. change String.compare with String_as_OT.cmp.
  destruct (String_as_OT.cmp a b); split; intros H; first [reflexivity | discriminate | exact H].
Qed.
Lemma lt_trans (a b c : string) : hydra.core.lib.ordering.lt a b = true -> hydra.core.lib.ordering.lt b c = true -> hydra.core.lib.ordering.lt a c = true.
Proof. rewrite !lt_string. apply String_as_OT.lt_trans. Qed.
Lemma lt_irrefl (a : string) : hydra.core.lib.ordering.lt a a = false.
Proof. destruct (hydra.core.lib.ordering.lt a a) eqn:E; [|reflexivity]. apply lt_string in E. destruct (String_as_OT.lt_not_eq _ _ E). reflexivity. Qed.
Lemma lt_trich (a b : string) : hydra.core.lib.ordering.lt a b = true \/ a = b \/ hydra.core.lib.ordering.lt b a = true.
Proof.
  unfold hydra.core.lib.ordering.lt. rewrite !compare_string. destruct (String.compare a b) eqn:E.
  - right. left. apply String.compare_eq_iff. exact E.
  - left. reflexivity.
  - right. right. rewrite String.compare_antisym, E. reflexivity.
Qed.
Lemma lt_asym (a b : string) : hydra.core.lib.ordering.lt a b = true -> hydra.core.lib.ordering.lt b a = false.
Proof. intros H. destruct (hydra.core.lib.ordering.lt b a) eqn:E; [|reflexivity]. pose proof (lt_trans _ _ _ H E) as F. rewrite lt_irrefl in F. discriminate. Qed.

(* What Hydra's sort keeps: its members. *)
Lemma in_insertBy {A} (c : A -> A -> comparison) (v : A) (l : list A) (x : A) :
  In x (hydra.core.lib.lists.insertBy c v l) <-> x = v \/ In x l.
Proof.
  induction l as [|h t IH]; cbn; [split; intros [H|H]; first [contradiction | left; congruence]|].
  destruct (c v h); cbn; rewrite ?IH; split; intros [H|[H|H]]; first [contradiction | tauto | (left; congruence) | (right; left; congruence)].
Qed.
Lemma in_sortByCmp {A} (c : A -> A -> comparison) (l : list A) (x : A) : In x (hydra.core.lib.lists.sortByCmp c l) <-> In x l.
Proof.
  induction l as [|h t IH]; cbn; [tauto|]. rewrite in_insertBy, IH. split; intros [H|H]; first [(left; congruence) | tauto].
Qed.
Lemma in_sortBy {A} (f : A -> string) (l : list A) (x : A) : In x (hydra.core.lib.lists.sortBy f l) <-> In x l.
Proof. apply in_sortByCmp. Qed.

(* Strings, the order's laws as the sort needs them: no more than, and one before the other. *)
Definition le_str (a b : string) : Prop := hydra.core.lib.ordering.lt b a = false.
Lemma lt_le_trans a b c : hydra.core.lib.ordering.lt a b = true -> le_str b c -> hydra.core.lib.ordering.lt a c = true.
Proof.
  unfold le_str. intros H G. destruct (lt_trich b c) as [K|[->|K]]; [exact (lt_trans _ _ _ H K)|exact H|rewrite G in K; discriminate].
Qed.
Lemma le_lt_trans a b c : le_str a b -> hydra.core.lib.ordering.lt b c = true -> hydra.core.lib.ordering.lt a c = true.
Proof.
  unfold le_str. intros G H. destruct (lt_trich a b) as [K|[->|K]]; [exact (lt_trans _ _ _ K H)|exact H|rewrite G in K; discriminate].
Qed.
Lemma le_trans a b c : le_str a b -> le_str b c -> le_str a c.
Proof.
  unfold le_str. intros G H. destruct (hydra.core.lib.ordering.lt c a) eqn:E; [|reflexivity]. exfalso.
  pose proof (lt_le_trans _ _ _ E G) as F. unfold le_str in H. rewrite F in H. discriminate.
Qed.
Lemma lt_le a b : hydra.core.lib.ordering.lt a b = true -> le_str a b.
Proof. intros H. unfold le_str. apply lt_asym. exact H. Qed.
Lemma eq_le a b : a = b -> le_str a b.
Proof. intros ->. unfold le_str. apply lt_irrefl. Qed.

Lemma nodup_map_filter {A B : Type} (f : A -> B) (p : A -> bool) (l : list A) : NoDup (List.map f l) -> NoDup (List.map f (List.filter p l)).
Proof.
  induction l as [|a l IH]; cbn; intros N; [exact N|]. inversion N as [|? ? Nin Nl]; subst.
  destruct (p a); [|exact (IH Nl)]. cbn. constructor; [|exact (IH Nl)].
  intros I. apply Nin. apply in_map_iff in I as (x & E & Ix). apply filter_In in Ix as [Ix _]. apply in_map_iff. exists x. split; assumption.
Qed.

Section ByKeyThenId.
Context {A : Type} (key id : A -> string).
Local Abbreviation lt := hydra.core.lib.ordering.lt.
(* Execution Contract Read 5's order: earlier by the key, and of two with one key, lower by the id. *)
Definition before (a b : A) : Prop := lt (key a) (key b) = true \/ (lt (key b) (key a) = false /\ lt (id a) (id b) = true).
Lemma before_irrefl a : ~ before a a.
Proof. unfold before. rewrite !lt_irrefl. intros [H|[_ H]]; discriminate. Qed.
Lemma before_trans a b c : before a b -> before b c -> before a c.
Proof.
  unfold before. intros [H|[H1 H2]] [G|[G1 G2]].
  - left. exact (lt_trans _ _ _ H G).
  - left. exact (lt_le_trans _ _ _ H G1).
  - left. exact (le_lt_trans _ _ _ H1 G).
  - right. split; [exact (le_trans _ _ _ H1 G1)|exact (lt_trans _ _ _ H2 G2)].
Qed.

(* The ids of a list are strictly before one another: the first sort, by id, of a list whose ids are all different. *)
Definition by_id (a b : A) : Prop := lt (id a) (id b) = true.
Lemma insert_by_id (v : A) (m : list A) : StronglySorted by_id m -> (forall h, In h m -> id v <> id h) ->
  StronglySorted by_id (hydra.core.lib.lists.insertBy (fun a b => hydra_compare (id a) (id b)) v m).
Proof.
  induction m as [|h t IH]; intros S D; cbn; [constructor; [constructor|constructor]|].
  apply StronglySorted_inv in S as [St Fh]. rewrite compare_string.
  destruct (String.compare (id v) (id h)) eqn:E.
  - exfalso. apply String.compare_eq_iff in E. exact (D h (or_introl eq_refl) E).
  - assert (Lh : lt (id v) (id h) = true) by (unfold hydra.core.lib.ordering.lt; rewrite compare_string, E; reflexivity).
    constructor; [constructor; [exact St|exact Fh]|]. constructor; [exact Lh|].
    eapply Forall_impl; [|exact Fh]. intros y Hy. exact (lt_trans _ _ _ Lh Hy).
  - constructor.
    + apply IH; [exact St|]. intros y Hy. apply D. right. exact Hy.
    + apply Forall_forall. intros y Hy. apply in_insertBy in Hy as [->|Hy].
      * unfold by_id. unfold hydra.core.lib.ordering.lt. rewrite compare_string, String.compare_antisym, E. reflexivity.
      * rewrite Forall_forall in Fh. exact (Fh _ Hy).
Qed.
Lemma sorted_by_id (l : list A) : NoDup (map id l) -> StronglySorted by_id (hydra.core.lib.lists.sortBy id l).
Proof.
  induction l as [|v t IH]; intros N; [constructor|]. cbn in N. inversion N as [|? ? Nin Nt]; subst.
  unfold hydra.core.lib.lists.sortBy in *. cbn. apply insert_by_id; [apply IH; exact Nt|].
  intros h Hh Eq. apply in_sortByCmp in Hh. apply Nin. rewrite Eq. apply in_map. exact Hh.
Qed.

(* The second sort, by the key, leaves ids in order where keys are one: it puts each id-first record before the
   first record whose key it does not follow, and every record after it has a greater id. *)
Lemma insert_before (v : A) (m : list A) : StronglySorted before m -> (forall h, In h m -> lt (id v) (id h) = true) ->
  StronglySorted before (hydra.core.lib.lists.insertBy (fun a b => hydra_compare (key a) (key b)) v m).
Proof.
  induction m as [|h t IH]; intros S D; cbn; [constructor; [constructor|constructor]|].
  apply StronglySorted_inv in S as [St Fh]. rewrite compare_string.
  destruct (String.compare (key v) (key h)) eqn:E.
  - assert (B : before v h).
    { right. apply String.compare_eq_iff in E. rewrite E. split; [apply lt_irrefl|exact (D h (or_introl eq_refl))]. }
    constructor; [constructor; [exact St|exact Fh]|]. constructor; [exact B|].
    eapply Forall_impl; [|exact Fh]. intros y Hy. exact (before_trans _ _ _ B Hy).
  - assert (B : before v h).
    { left. unfold hydra.core.lib.ordering.lt. rewrite compare_string, E. reflexivity. }
    constructor; [constructor; [exact St|exact Fh]|]. constructor; [exact B|].
    eapply Forall_impl; [|exact Fh]. intros y Hy. exact (before_trans _ _ _ B Hy).
  - constructor.
    + apply IH; [exact St|]. intros y Hy. apply D. right. exact Hy.
    + apply Forall_forall. intros y Hy. apply in_insertBy in Hy as [->|Hy].
      * left. unfold hydra.core.lib.ordering.lt. rewrite compare_string, String.compare_antisym, E. reflexivity.
      * rewrite Forall_forall in Fh. exact (Fh _ Hy).
Qed.
Lemma sorted_before (l : list A) : StronglySorted by_id l -> StronglySorted before (hydra.core.lib.lists.sortBy key l).
Proof.
  induction l as [|v t IH]; intros S; [constructor|]. apply StronglySorted_inv in S as [St Fv].
  unfold hydra.core.lib.lists.sortBy in *. cbn. apply insert_before; [apply IH; exact St|].
  intros h Hh. apply in_sortByCmp in Hh. rewrite Forall_forall in Fv. exact (Fv _ Hh).
Qed.

(* A list whose ids are all different, sorted by id and then by key, is in the order, and holds the same records. *)
Theorem sort_by_key_then_id (l : list A) : NoDup (map id l) ->
  StronglySorted before (hydra.core.lib.lists.sortBy key (hydra.core.lib.lists.sortBy id l))
  /\ forall x, In x (hydra.core.lib.lists.sortBy key (hydra.core.lib.lists.sortBy id l)) <-> In x l.
Proof.
  intros N. split; [apply sorted_before, sorted_by_id; exact N|].
  intros x. rewrite in_sortBy, in_sortBy. reflexivity.
Qed.
End ByKeyThenId.

(* The same sorts, where the tie is broken by any strict order the list already stands in (ByKeyThenId's is the ids' order):
   the last sort by a key leaves two records of one key as they stood, and what stood is strict. Hydra's one sort by a
   key, of a list already strictly in R, is strictly in "earlier key, or one key and R". *)
Section ByKeyThen.
Context {A : Type} (key : A -> string) (R : A -> A -> Prop).
Local Abbreviation lt := hydra.core.lib.ordering.lt.
Hypothesis R_irrefl : forall a, ~ R a a.
Hypothesis R_trans : forall a b c, R a b -> R b c -> R a c.
Definition before_then (a b : A) : Prop := lt (key a) (key b) = true \/ (lt (key b) (key a) = false /\ R a b).
Lemma before_then_irrefl a : ~ before_then a a.
Proof. unfold before_then. rewrite lt_irrefl. intros [H|[_ H]]; [discriminate|exact (R_irrefl _ H)]. Qed.
Lemma before_then_trans a b c : before_then a b -> before_then b c -> before_then a c.
Proof.
  unfold before_then. intros [H|[H1 H2]] [G|[G1 G2]].
  - left. exact (lt_trans _ _ _ H G).
  - left. exact (lt_le_trans _ _ _ H G1).
  - left. exact (le_lt_trans _ _ _ H1 G).
  - right. split; [exact (le_trans _ _ _ H1 G1)|exact (R_trans _ _ _ H2 G2)].
Qed.
Lemma insert_before_then (v : A) (m : list A) : StronglySorted before_then m -> (forall h, In h m -> R v h) ->
  StronglySorted before_then (hydra.core.lib.lists.insertBy (fun a b => hydra_compare (key a) (key b)) v m).
Proof.
  induction m as [|h t IH]; intros S D; cbn; [constructor; [constructor|constructor]|].
  apply StronglySorted_inv in S as [St Fh]. rewrite compare_string.
  destruct (String.compare (key v) (key h)) eqn:E.
  - assert (B : before_then v h).
    { right. apply String.compare_eq_iff in E. rewrite E. split; [apply lt_irrefl|exact (D h (or_introl eq_refl))]. }
    constructor; [constructor; [exact St|exact Fh]|]. constructor; [exact B|].
    eapply Forall_impl; [|exact Fh]. intros y Hy. exact (before_then_trans _ _ _ B Hy).
  - assert (B : before_then v h).
    { left. unfold hydra.core.lib.ordering.lt. rewrite compare_string, E. reflexivity. }
    constructor; [constructor; [exact St|exact Fh]|]. constructor; [exact B|].
    eapply Forall_impl; [|exact Fh]. intros y Hy. exact (before_then_trans _ _ _ B Hy).
  - constructor.
    + apply IH; [exact St|]. intros y Hy. apply D. right. exact Hy.
    + apply Forall_forall. intros y Hy. apply in_insertBy in Hy as [->|Hy].
      * left. unfold hydra.core.lib.ordering.lt. rewrite compare_string, String.compare_antisym, E. reflexivity.
      * rewrite Forall_forall in Fh. exact (Fh _ Hy).
Qed.
Lemma sorted_before_then (l : list A) : StronglySorted R l -> StronglySorted before_then (hydra.core.lib.lists.sortBy key l).
Proof.
  induction l as [|v t IH]; intros S; [constructor|]. apply StronglySorted_inv in S as [St Fv].
  unfold hydra.core.lib.lists.sortBy in *. cbn. apply insert_before_then; [apply IH; exact St|].
  intros h Hh. apply in_sortByCmp in Hh. rewrite Forall_forall in Fv. exact (Fv _ Hh).
Qed.
End ByKeyThen.

(* The place of a record in a list that lists each once: a is before b where the list is some p ++ a :: m ++ b :: q. *)
Section Place.
Context {A : Type} (r : list A).
Definition earlier_in (a b : A) : Prop := exists p m q, r = p ++ a :: m ++ b :: q.
Hypothesis one_each : NoDup r.
Lemma earlier_irrefl a : ~ earlier_in a a.
Proof.
  intros (p & m & q & E). rewrite E in one_each. apply NoDup_remove_2 in one_each. apply one_each.
  apply in_or_app. right. apply in_or_app. right. left. reflexivity.
Qed.
(* where a stands once, what stands before and after it is one: two splits of the list at a are one split. *)
Lemma split_once (p1 p2 q1 q2 : list A) (a : A) : NoDup (p1 ++ a :: q1) -> p1 ++ a :: q1 = p2 ++ a :: q2 -> p1 = p2 /\ q1 = q2.
Proof.
  revert p2. induction p1 as [|x p1 IH]; intros [|y p2] N E; cbn in E.
  - injection E as <-. split; reflexivity.
  - injection E as H1 H2. subst. exfalso. inversion N as [|? ? Nin _]; subst. apply Nin. apply in_or_app. right. left. reflexivity.
  - injection E as H1 H2. subst. exfalso. inversion N as [|? ? Nin _]; subst. apply Nin. apply in_or_app. right. left. reflexivity.
  - injection E as <- E. inversion N as [|? ? Nin Nl]; subst. destruct (IH p2 Nl E) as [-> ->]. split; reflexivity.
Qed.
Lemma earlier_trans a b c : earlier_in a b -> earlier_in b c -> earlier_in a c.
Proof.
  intros (p1 & m1 & q1 & E1) (p2 & m2 & q2 & E2).
  assert (E1' : r = (p1 ++ a :: m1) ++ b :: q1) by (rewrite E1, <- app_assoc; reflexivity).
  assert (N : NoDup ((p1 ++ a :: m1) ++ b :: q1)) by (rewrite <- E1'; exact one_each).
  assert (E3 : (p1 ++ a :: m1) ++ b :: q1 = p2 ++ b :: m2 ++ c :: q2) by (rewrite <- E1'; exact E2).
  destruct (split_once _ _ _ _ b N E3) as [Hp Hq].
  exists p1, (m1 ++ b :: m2), q2. rewrite E1, Hq. rewrite <- app_assoc. reflexivity.
Qed.
End Place.
Lemma filter_earlier {A} (p : A -> bool) (l : list A) : forall pre : list A, StronglySorted (earlier_in (pre ++ l)) (List.filter p l).
Proof.
  induction l as [|x l IH]; intros pre; cbn; [constructor|].
  assert (IH' := IH (pre ++ [x])). rewrite <- app_assoc in IH'. cbn in IH'.
  destruct (p x); [|exact IH']. constructor; [exact IH'|]. apply Forall_forall. intros y Hy.
  apply filter_In in Hy as [Hy _]. apply in_split in Hy as (m & q & ->). exists pre, m, q. reflexivity.
Qed.

(* One answer: a build's list of ids, of a list of the records in the order, holding the records a condition names, and the
   printed answer, the ids of the same records sorted by id and then by key, are one list. *)
Lemma list_answer {A} (key id : A -> string) (p : A -> bool) (r l : list A) (cond : A -> Prop) (ans : list string) :
  ans = List.map id l -> StronglySorted (before key id) l -> (forall t, In t l <-> In t r /\ cond t) ->
  NoDup (List.map id r) -> (forall t, p t = true <-> cond t) ->
  ans = hydra.core.lib.lists.map id (hydra.core.lib.lists.sortBy key (hydra.core.lib.lists.sortBy id (hydra.core.lib.lists.filter p r))).
Proof.
  intros Ha Hs Hm N Hp. subst ans. unfold hydra.core.lib.lists.map. f_equal.
  destruct (sort_by_key_then_id key id (hydra.core.lib.lists.filter p r) (nodup_map_filter id p r N)) as [Hs' Hm'].
  apply (one_list (before key id) (before_irrefl key id) (before_trans key id)); [exact Hs|exact Hs'|].
  intros a. rewrite Hm, Hm'. unfold hydra.core.lib.lists.filter. rewrite filter_In, Hp. reflexivity.
Qed.

(* Whole records, in the order of one key and then their place in the read: Hydra's one sort by the key, of the records the
   test keeps (in the read's order), is strictly in that order, and holds the records the test keeps. *)
Theorem sort_by_key_place {A} (key : A -> string) (p : A -> bool) (r : list A) : NoDup r ->
  StronglySorted (before_then key (earlier_in r)) (hydra.core.lib.lists.sortBy key (hydra.core.lib.lists.filter p r))
  /\ forall x, In x (hydra.core.lib.lists.sortBy key (hydra.core.lib.lists.filter p r)) <-> In x r /\ p x = true.
Proof.
  intros N. split.
  - apply sorted_before_then; [exact (earlier_trans r N)|].
    pose proof (filter_earlier p r []) as F. cbn in F. exact F.
  - intros x. rewrite in_sortBy. unfold hydra.core.lib.lists.filter. rewrite filter_In. tauto.
Qed.
(* One answer of whole records: a build's list, in that order, holding the records a condition names (said as the page does,
   both ways), and the printed answer, the records the test keeps sorted by the key, are one list. *)
Lemma list_answer_place {A} (key : A -> string) (p : A -> bool) (r ans : list A) (cond : A -> Prop) :
  StronglySorted (before_then key (earlier_in r)) ans -> (forall t, In t r -> cond t -> In t ans) -> (forall t, In t ans -> In t r /\ cond t) ->
  NoDup r -> (forall t, p t = true <-> cond t) ->
  ans = hydra.core.lib.lists.sortBy key (hydra.core.lib.lists.filter p r).
Proof.
  intros Hs Ha Hb N Hp.
  destruct (sort_by_key_place key p r N) as [Hs' Hm'].
  apply (one_list (before_then key (earlier_in r)) (before_then_irrefl key _ (earlier_irrefl r N)) (before_then_trans key _ (earlier_trans r N))); [exact Hs|exact Hs'|].
  intros a. rewrite Hm', Hp. split; intros I; [exact (Hb a I)|]. destruct I as [I C]. exact (Ha a I C).
Qed.

(* What the read lists once, as the hypothesis of the call says it; and the filter's test, as the statement says it. *)
Ltac nodup_hyp := match goal with H : ?T |- _ => let T' := eval hnf in T in match T' with NoDup _ => exact H end end.
Ltac test_means := intros ?t; cbv beta; unfold hydra.core.lib.logic.and, hydra.core.lib.equality.equal; rewrite ?Bool.andb_true_iff;
  repeat match goal with |- context [@hydra_eq ?A ?a ?b = true] => rewrite (equal_means a b) end; tauto.
Ltac list_answer := match goal with
  | Ha : ?x = List.map _ ?l, Hs : StronglySorted _ ?l, Hm : forall t, In t ?l <-> _ |- ?x = _ =>
      eapply list_answer; [exact Ha | exact Hs | exact Hm | nodup_hyp | test_means]
  | Hs : StronglySorted _ ?x, Ha : forall t, In t ?r -> _ -> In t ?x, Hb : forall t, In t ?x -> In t ?r /\ _ |- ?x = _ =>
      eapply list_answer_place; [exact Hs | exact Ha | exact Hb | eapply NoDup_map_inv; nodup_hyp | test_means] end.

(* Hydra's sort by a whole number: rising, and strictly where no two share one. *)
Section ByNumber.
Context {A : Type} (key : A -> Z).
Let lt_key (a b : A) := (key a < key b)%Z.
Lemma insert_number (v : A) (m : list A) : StronglySorted lt_key m -> (forall h, In h m -> key v <> key h) ->
  StronglySorted lt_key (insertBy (fun a b => hydra_compare (key a) (key b)) v m).
Proof.
  induction m as [|h m IH]; intros S D; cbn; [repeat constructor|]. inversion S as [|? ? Sm F]; subst.
  rewrite compare_z. destruct (Z.compare_spec (key v) (key h)) as [E|L|G].
  - exfalso. apply (D h); [now left|exact E].
  - constructor; [exact S|]. constructor; [exact L|]. eapply Forall_impl; [|exact F]. unfold lt_key. intros a ?. lia.
  - constructor; [apply IH; [exact Sm|intros; apply D; now right]|]. apply Forall_forall. intros x Ix. apply in_insertBy in Ix as [->|Ix]; [exact G|].
    rewrite Forall_forall in F. exact (F x Ix).
Qed.
Lemma sorted_number (l : list A) : NoDup (List.map key l) -> StronglySorted lt_key (hydra.core.lib.lists.sortBy key l).
Proof.
  unfold hydra.core.lib.lists.sortBy. induction l as [|a l IH]; cbn; intros N; [constructor|]. inversion N as [|? ? Nin Nl]; subst.
  apply insert_number; [exact (IH Nl)|]. intros h Ih E. apply Nin. rewrite E. apply in_map. apply in_sortByCmp in Ih. exact Ih.
Qed.
End ByNumber.
