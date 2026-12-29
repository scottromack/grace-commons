(* The proofs for the forms stated over a call, written once and shared by every rule of them
   (tools/grace/rocq_statements.py): `call_form` for a statement about an admitted call, which the effect form
   (`[Action] MUST <effect>`: stand, leave, give, stamp, replace, record, take out, append) and the answer form
   (`[Action] MUST answer <its answer or fields>`) both take; `frame_form` for a statement about every call, which
   the frame form (`[Action] MUST NOT <verb>`) takes; `caller_form` for the frame form's statement about two calls on
   one read, that the call takes no <field> from its caller. They build on the refusal form's lemmas and tactics
   (refusal_form.v). Nothing of one atom is named here. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.micromega.Lia.
Require Import Stdlib.Bool.Bool.
Require Import hydra.lib.base.
Require Import hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import hydra.core.lib.ordering hydra.core.lib.strings.
Require Import refusal_form host_laws.

(* What the lookup found is a record the list holds that the test takes. *)
Lemma find_some {A} (p : A -> bool) l x :
  hydra.core.lib.lists.find p l = Some x -> In x l /\ p x = true.
Proof.
  induction l as [| r l IH]; simpl; [discriminate |].
  destruct (p r) eqn:E; [intros H; injection H as <-; auto | intros H; destruct (IH H); auto].
Qed.

(* A lookup that answers one answers some record. *)
(* A lookup that found nothing: no record of the list passes the test. *)
Lemma find_none_all {A} (p : A -> bool) l :
  hydra.core.lib.lists.find p l = None -> forall x, In x l -> p x = false.
Proof.
  induction l as [| r l IH]; simpl; [contradiction |].
  destruct (p r) eqn:E; [discriminate | intros H x [<- | Hx]; auto].
Qed.

Lemma given_some {A} (o : option A) : hydra.core.lib.optionals.isGiven o = true -> exists x, o = Some x.
Proof. destruct o; [eauto | discriminate]. Qed.

(* A sorted list holds what the list held (Hydra's insertion sort, sortBy): an answer read as membership, its order
   being no rule's here. *)
Lemma in_insertBy {A} (cmp : A -> A -> comparison) v l a : In a (insertBy cmp v l) <-> a = v \/ In a l.
Proof.
  induction l as [| h t IH]; simpl; [intuition congruence |].
  destruct (cmp v h); simpl; try rewrite IH; intuition congruence.
Qed.

Lemma in_sortBy {A B} (f : A -> B) l a : In a (sortBy f l) <-> In a l.
Proof.
  unfold sortBy. induction l as [| h t IH]; simpl; [tauto |].
  rewrite in_insertBy, IH. intuition congruence.
Qed.

(* No record the list holds passes the test: the filter holds none. *)
Lemma filter_none {A} (p : A -> bool) l : (forall a, In a l -> p a = false) -> List.filter p l = nil.
Proof. induction l as [| h t IH]; simpl; intros H; [reflexivity | rewrite H by auto; apply IH; auto]. Qed.

(* Under the atom's rule that no two records the list holds share what the test reads, the lookup finds the one
   record that passes it (an answer read on any record the condition finds, owed by the atom's invariants). *)
Lemma find_unique {A} (p : A -> bool) l x :
  In x l -> p x = true -> (forall a, In a l -> p a = true -> a = x) -> hydra.core.lib.lists.find p l = Some x.
Proof.
  induction l as [| r l IH]; simpl; [contradiction |]. intros Hx Hp Hu.
  destruct (p r) eqn:E.
  - f_equal. apply Hu; auto.
  - destruct Hx as [<- | Hx]; [congruence | apply IH; auto].
Qed.

(* What the host owes, from the laws a statement takes (host_laws.v), as facts about this call: a blank input is
   not malformed; an empty sequence of bytes is neither omitted nor malformed; a cap is no less than 0. *)
Ltac law_facts :=
  repeat match goal with
  | L : host_laws.cap_whole ?c |- _ => unfold host_laws.cap_whole in L
  | L : host_laws.blank_not_malformed ?bl ?mf, E : ?bl ?s = true |- _ =>
      lazymatch goal with _ : mf s = false |- _ => fail | _ => pose proof (L s E) end
  | L : host_laws.empty_bytes_not_omitted ?bl ?om, E : ?bl ?d = 0%Z |- _ =>
      lazymatch goal with _ : om d = false |- _ => fail | _ => pose proof (L d E) end
  | L : host_laws.empty_bytes_well_formed ?bl ?mf, E : ?bl ?d = 0%Z |- _ =>
      lazymatch goal with _ : mf d = false |- _ => fail | _ => pose proof (L d E) end
  end.

(* The facts a branch gives, in the statement's own terms: a lookup's find, a filter's membership, a test's parts. *)
Ltac call_facts :=
  repeat match goal with
  | E : hydra.core.lib.optionals.isGiven _ = true |- _ => apply given_some in E
  | E : exists _, _ |- _ => destruct E
  | E : hydra.core.lib.lists.find _ _ = Some _ |- _ => apply find_some in E
  | E : In _ (List.filter _ _) |- _ => apply filter_In in E
  | E : (_ && _)%bool = true |- _ => apply andb_true_iff in E
  | E : negb _ = true |- _ => apply negb_true_iff in E
  (* `isGiven o` unfolded, as a fact: o itself, given or none (Task's removal instant, since Restore) *)
  | E : match ?o with Some _ => true | None => false end = false |- _ =>
      let Eo := fresh "Eo" in destruct o eqn:Eo; [discriminate E | clear E]
  | E : match ?o with Some _ => true | None => false end = true |- _ =>
      let Eo := fresh "Eo" in destruct o eqn:Eo; [clear E | discriminate E]
  | E : _ /\ _ |- _ => destruct E
  end;
  hydra_facts; law_facts;
  (* the read as the statement names it *)
  repeat match goal with Hl : ?L = @app _ ?b (?t :: ?a), E : context [@app _ ?b (?t :: ?a)] |- _ =>
           rewrite <- Hl in E end.

(* A branch the statement's facts rule out, a lookup's find among them. *)
Ltac no_call_branch :=
  exfalso; call_facts;
  solve [congruence | lia | intuition congruence | intuition lia
        | match goal with H : ~ _ |- False => apply H; firstorder congruence end].

(* A member of a list written out: one of its disjuncts. *)
Ltac in_list := solve [repeat (solve [left; reflexivity] || right)].

(* A field whose value is one member of a value set: each member in turn, the facts ruling out all but one. *)
Ltac split_value :=
  hydra_facts;
  lazymatch goal with |- ?x = _ =>
    let Ex := fresh "Ex" in destruct x eqn:Ex;
    repeat match goal with u : unit |- _ => destruct u end;
    first [reflexivity | exfalso; congruence]
  end.

(* A row kept for one <noun>, as the statement names its field: the first the read holds that carries the noun, or
   none and the number the page begins the field at. One case each, the name put for the value it has there. *)
Ltac row_cases :=
  repeat match goal with
  | H : (exists _ : list _, _) \/ (Forall _ _ /\ _) |- _ =>
      let b := fresh "row_before" in let a := fresh "row_after" in let r := fresh "row" in
      let Hl := fresh "Hl" in let Hb := fresh "Hb" in let Hk := fresh "Hk" in let Hv := fresh "Hv" in
      destruct H as [(b & a & r & Hl & Hb & Hk & Hv) | (Hb & Hv)];
      match type of Hv with ?x = _ => subst x end
  end.

(* What the admitted call writes, read off the outcome: one at least, every one, a count, a take out. *)
Ltac writes_close :=
  cbn; unfold hydra.core.lib.lists.cons_; cbn;
  repeat match goal with |- _ /\ _ => split end;
  repeat match goal with
  | |- exists w, _ /\ _ => eexists; split; [in_list | cbn; reflexivity]
  | |- exists w, _ => eexists; in_list
  | |- forall w, _ -> _ =>
      let w := fresh "w" in let Hw := fresh "Hw" in
      intros w Hw; repeat destruct Hw as [Hw | Hw]; try discriminate; try contradiction;
      injection Hw as Hw; subst w; cbn;
      first [reflexivity | hydra_facts; congruence | split_value | intros; reflexivity | intros; congruence
            (* every field the write carries as the record had it: a conjunction, one equation each *)
            | solve [repeat split; reflexivity]]
  | |- _ \/ _ => in_list
  | |- _ = _ => reflexivity
  end.

(* A test the statement reads through a value it takes (the window the call carries or takes): each case of the test,
   the hypothesis read in it. *)
Ltac if_facts :=
  repeat match goal with
  | E : ?b = true, H : context [if ?b then _ else _] |- _ => rewrite E in H; cbv iota in H
  | E : ?b = false, H : context [if ?b then _ else _] |- _ => rewrite E in H; cbv iota in H
  | H : context [if ?b then _ else _] |- _ => let E := fresh "E" in destruct b eqn:E
  end.

(* A filter's test on one record, decided from the facts: each test it makes, in turn, its cases ruled out. *)
Ltac test_close :=
  (* `isGiven o` read as the match on o it is, so a fact `o = None` decides it (Task's active set since Restore) *)
  cbv beta; try unfold hydra.core.lib.optionals.isGiven; if_facts; call_facts;
  repeat (match goal with
          | |- context [@hydra_eq ?A ?a ?b] => let E := fresh "E" in destruct (@hydra_eq A a b) eqn:E
          | |- context [negb ?b] =>
              lazymatch b with true => fail | false => fail
                             | match _ with Some _ => _ | None => _ end => fail
                             | _ => let E := fresh "E" in destruct b eqn:E end
          | |- context [match ?o with Some _ => _ | None => _ end] => let E := fresh "E" in destruct o eqn:E
          end; cbn [andb orb negb] in *);
  hydra_facts; law_facts;
  first [reflexivity | let Hb := fresh "Hb" in intro Hb; discriminate Hb
        | (* a test the statement's hypothesis decides for every record the read holds *) solve [eauto]
        | intros; exfalso; solve [congruence | intuition congruence
                                 | match goal with H : ~ _ |- False => apply H; firstorder congruence end]].

(* What an answer of a list of records says, read as membership (the answer form's lists, call_form's last step):
   a record of the lookup is among those answered; none is; a record answered is one the read holds. *)
Ltac answers_close :=
  cbn -[hydra.core.lib.lists.sortBy List.filter]; repeat intro;
  try match goal with H : False |- _ => destruct H end;
  repeat match goal with H : In _ (sortBy _ _) |- _ => rewrite in_sortBy in H end;
  repeat rewrite in_sortBy;
  first
  [ (* none is answered *)
    rewrite filter_none; [reflexivity | let a := fresh "a" in let Ha := fresh "Ha" in intros a Ha; test_close]
  | (* a record of the lookup is answered *)
    rewrite filter_In; split; [assumption | test_close]
  | (* a record answered: the filter's test took it, which the facts rule out *)
    match goal with H : In ?t (List.filter _ _) |- False =>
      apply filter_In in H; let Hm := fresh "Hm" in let Hp := fresh "Hp" in destruct H as [Hm Hp]; revert Hp; test_close end
  | (* a record answered is one the read holds, with every field it has *)
    match goal with H : In ?t (List.filter _ _) |- exists o, In o _ /\ _ =>
      apply filter_In in H; let Hm := fresh "Hm" in destruct H as [Hm _]; exists t; split; [exact Hm | repeat split] end
  | exfalso; if_facts; call_facts; solve [congruence | intuition congruence] ].

(* A hypothesis owed by the atom's invariants (a Definition the statement module prints for the page's rule that no
   two records the read holds share a key: Task's Invariant 6.1, Event Log's Identity 5), unfolded to what it says.
   A host law is left as it stands (law_facts reads it). *)
Ltac owed_unfold :=
  repeat match goal with H : ?f ?r ?s |- _ =>
    is_const f;
    lazymatch f with
    | host_laws.blank_not_malformed => fail
    | host_laws.empty_bytes_not_omitted => fail
    | host_laws.empty_bytes_well_formed => fail
    | _ => let T := eval cbv delta [f] beta in (f r s) in lazymatch T with forall _ : _, _ => change T in H end
    end
  end.

(* An answer read on any record the condition finds, under the owed rule that no two records the read holds share
   what the lookup's test reads: the record the lookup found is that record, and a lookup that found none is ruled
   out by that record. *)
Ltac owed_close :=
  owed_unfold; call_facts;
  match goal with
  | E : hydra.core.lib.lists.find ?p ?L = None, Hu : forall a b : ?T, In a ?l -> _, Hx : In ?x ?l |- _ =>
      exfalso;
      let Hxl := fresh "Hxl" in let Hpx := fresh "Hpx" in
      assert (Hxl : In x L) by first [exact Hx | apply filter_In; split; [exact Hx | cbv beta; test_close]];
      pose proof (find_none_all p L E x Hxl) as Hpx; revert Hpx; cbv beta; test_close
  | Hu : forall a b : ?T, In a ?l -> In b ?l -> _, Ha : In ?a ?l, Hb : In ?b ?l |- _ =>
      lazymatch a with b => fail | _ => idtac end;
      let Hab := fresh "Hab" in
      assert (Hab : a = b) by (apply Hu; solve [assumption | congruence]); subst a;
      solve [eexists; split; [reflexivity | writes_close] | no_call_branch]
  end.

Ltac call_form :=
  hnf; intros; row_cases;
  (* the printed function the statement is about *)
  lazymatch goal with |- exists _, ?g = _ /\ _ => let h := head_of g in unfold h end;
  cbv beta;
  (* the lookup by key, or no record carrying the key *)
  repeat match goal with
  | Hl : ?L = @app _ ?b (?t :: ?a) |- context [hydra.core.lib.lists.find ?p ?L] =>
      rewrite Hl, (find_first p b t a);
      [| apply key_differs; assumption | apply equal_means; assumption]
  | Hn : Forall _ ?L |- context [hydra.core.lib.lists.find ?p ?L] =>
      rewrite (find_none p L) by (apply key_differs; assumption)
  end;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or,
         hydra.core.lib.logic.not, hydra.core.lib.optionals.match_, hydra.core.lib.strings.length,
         hydra.core.lib.equality.equal, hydra.core.lib.lists.filter;
  (* `isGiven o` as the match on o it is, which split_test splits on o (Task's removal instant, since Restore) *)
  try unfold hydra.core.lib.optionals.isGiven;
  cbv beta zeta iota;
  repeat (match goal with
          | |- context [if ?b then _ else _] => split_test b
          | |- context [match ?o with Some _ => _ | None => _ end] => let E := fresh "E" in destruct o eqn:E
          end; cbn [andb orb negb] in *;
          try solve [eexists; split; [reflexivity | writes_close] | no_call_branch]);
  try solve [eexists; split; [reflexivity | writes_close]];
  (* an answer of a list of records, read as membership *)
  try solve [eexists; split; [reflexivity | answers_close]];
  (* an answer read on any record the condition finds, under the rule owed by the atom's invariants *)
  try solve [owed_close].

Ltac frame_form :=
  hnf; intros;
  (* the printed function the statement is about *)
  lazymatch goal with |- match ?g with _ => _ end => let h := head_of g in unfold h end;
  cbv beta;
  repeat match goal with
  | Hl : ?L = @app _ ?b (?t :: ?a) |- context [hydra.core.lib.lists.find ?p ?L] =>
      rewrite Hl, (find_first p b t a);
      [| apply key_differs; assumption | apply equal_means; assumption]
  end;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or,
         hydra.core.lib.logic.not, hydra.core.lib.optionals.match_, hydra.core.lib.strings.length,
         hydra.core.lib.equality.equal, hydra.core.lib.lists.filter;
  (* `isGiven o` as the match on o it is, which split_test splits on o (Task's removal instant, since Restore) *)
  try unfold hydra.core.lib.optionals.isGiven;
  cbv beta zeta iota;
  repeat (match goal with
          | |- context [if ?b then _ else _] => split_test b
          | |- context [match ?o with Some _ => _ | None => _ end] => let E := fresh "E" in destruct o eqn:E
          end; cbn [andb orb negb] in *;
          try solve [exact I | writes_close | no_call_branch]);
  try solve [exact I | writes_close | no_call_branch];
  (* a refusal other than the one the frame excludes; an answer of a list of records, read as membership *)
  try solve [discriminate | answers_close].

(* `[A] MUST NOT take a <field> from the business caller` (the caller form, rocq_statements.py's caller_statement): two
   calls on one read, each carrying any inputs. Every test the two calls make is split, each branch computed: where
   both answer their right side, every record either writes is read off its writes, and the <field> it carries is the
   read's or the runtime's, never an input, so the two are one. *)
Ltac caller_close :=
  let w := fresh "w" in let w' := fresh "w'" in let H := fresh "Hw" in let H' := fresh "Hw'" in
  intros w w' H H'; cbn in H, H';
  repeat destruct H as [H | H]; try contradiction; subst w;
  repeat destruct H' as [H' | H']; try contradiction; subst w'; cbn;
  solve [exact I | reflexivity].

Ltac caller_form :=
  hnf; intros;
  (* the printed function the statement is about, both calls of it *)
  lazymatch goal with |- match ?g with _ => _ end => let h := head_of g in unfold h end;
  cbv beta;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or,
         hydra.core.lib.logic.not, hydra.core.lib.optionals.match_, hydra.core.lib.strings.length,
         hydra.core.lib.equality.equal, hydra.core.lib.lists.filter;
  try unfold hydra.core.lib.optionals.isGiven;
  cbv beta zeta iota;
  repeat (match goal with
          | |- context [if ?b then _ else _] => let E := fresh "E" in destruct b eqn:E
          | |- context [match ?o with Some _ => _ | None => _ end] => let E := fresh "E" in destruct o eqn:E
          end; cbn in *;
          try solve [exact I | discriminate | caller_close]);
  (* a branch the splits ruled out (a test both true and false) *)
  solve [exact I | discriminate | caller_close].

(* `journal_form`, for a statement about an admitted call that ends in what the journal's record holds (a record carrying the
   action AND the record the call leaves, Task Operation 75, Assignment Operation 72 and 73): after `call_form` has made each
   branch of the call its outcome, every record the call appends is the one the printed function builds, and the record it
   carries is one the call writes (and, where the statement says so, the one under the key the call carries, which a premise
   gives). Nothing of one atom is named. Unit `proof: a take out names the record it takes, and Due Date closes whole`. *)
Ltac journal_form := eexists; split; [reflexivity|]; intros e I; cbn in I;
  repeat match goal with H : _ \/ _ |- _ => destruct H as [H|H] end; try contradiction; try discriminate;
  match goal with H : ?c _ = ?c e |- _ => injection H as <-; cbn; repeat split;
    first [ reflexivity | assumption | (cbn; repeat first [ left; reflexivity | right ]) ] end.
