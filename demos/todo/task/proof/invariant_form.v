(* The proof for the invariant form, written once and shared by every invariant and every action that writes
   (tools/grace/rocq_statements.py, `IF <invariant> holds of the read THEN it holds of the read after the call's
   writes`): the call's branch that answers its right side, the read after its writes as the store keeps them, and
   each record of that read either one the read held or one the call wrote. Nothing of one atom is named here. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.micromega.Lia.
Require Import Stdlib.Bool.Bool.
Require Import hydra.lib.base.
Require Import hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import hydra.core.lib.ordering hydra.core.lib.strings.
Require Import refusal_form call_form host_laws.

(* A record of the read after writes none of which writes a record: one the read held. *)
Lemma fold_keeps {T W} (put : list T -> W -> list T) (ws : list W) (rs : list T) :
  (forall w, In w ws -> forall l x, In x (put l w) -> In x l) ->
  forall x, In x (List.fold_left put ws rs) -> In x rs.
Proof.
  revert rs. induction ws as [| w ws IH]; cbn; intros rs Hw x Hx; [exact Hx |].
  apply (Hw w (or_introl eq_refl) rs x). apply (IH (put rs w)); [intros; eapply Hw; eauto | exact Hx].
Qed.

Lemma given_none {A} (o : option A) : hydra.core.lib.optionals.isGiven o = false -> o = None.
Proof. destruct o; [discriminate | reflexivity]. Qed.

(* A test the facts already decide, read as its value: an equality the facts state, then what a conjunction of it
   leaves; a lookup whose answer is not given found nothing. *)
Ltac kept_facts :=
  repeat match goal with
  | H : ?a = ?b, E : context [@hydra_eq ?A ?a ?b] |- _ =>
      rewrite (proj2 (equal_means a b) H) in E; cbn [andb orb negb] in E
  | E : hydra.core.lib.optionals.isGiven _ = false |- _ => apply given_none in E
  (* a test decided by another fact, read into the conjunction it stands in (Restore's guard: the task is removed,
     pending and a match is given) *)
  | E : negb ?b = false |- _ => apply negb_false_iff in E
  | E : hydra.core.lib.optionals.isGiven ?x = true, E2 : context [hydra.core.lib.optionals.isGiven ?x] |- _ =>
      rewrite E in E2; cbn [andb orb negb] in E2
  end.

(* The writes of a call that writes no record (each block a take out and an append): every record of the read after
   is one the read held. *)
Ltac kept_no_record :=
  let w := fresh "w" in let Hw := fresh "Hw" in let l := fresh "l" in let x := fresh "x" in let Hx := fresh "Hx" in
  intros w Hw l x Hx;
  repeat match goal with
  | Hw : In _ (List.concat _) |- _ => apply in_concat in Hw; destruct Hw as (? & ? & Hw)
  | H : In _ (List.map _ _) |- _ => apply in_map_iff in H; destruct H as (? & <- & ?)
  end;
  cbn in Hw; repeat destruct Hw as [<- | Hw]; try contradiction; cbn in Hx;
  repeat match goal with H : In _ (List.filter _ _) |- _ => apply filter_In in H; destruct H as [H ?] end;
  assumption.

(* The branch of the call that answers its right side: every test and every lookup in turn, a refusal ruled out. *)
Ltac kept_branch H :=
  cbv beta zeta iota in H;
  repeat (match type of H with
          | context [if ?b then _ else _] => let E := fresh "E" in destruct b eqn:E
          | context [match ?o with Some _ => _ | None => _ end] => let E := fresh "E" in destruct o eqn:E
          end; cbn [andb orb negb] in *; try discriminate H);
  injection H as <-.

(* A record of the read after the writes: the one written, or one the read held whose key the write did not name. *)
Ltac kept_members :=
  repeat match goal with
  | H : In _ (_ :: _) |- _ => destruct H as [<- | H]
  | H : ?r = ?a \/ In ?a _ |- _ => is_var a; destruct H as [H | H]; [subst a |]
  | H : In _ (List.filter _ _) |- _ => apply filter_In in H; destruct H as [H ?]
  | H : negb (String.eqb _ _) = true |- _ => apply negb_true_iff, String.eqb_neq in H
  | H : In ?x (List.fold_left ?put ?ws ?rs) |- _ => apply (fold_keeps put ws rs) in H; [| kept_no_record]
  end.

(* A lookup that found nothing, against a record of the read the facts say it would have taken: the test is
   decided on that record, which the facts rule out. *)
Ltac kept_none :=
  match goal with
  | E : hydra.core.lib.lists.find ?p ?L = None, Hb : In ?b ?rs |- _ =>
      let Hbl := fresh "Hbl" in let Hpb := fresh "Hpb" in
      assert (Hbl : In b L) by (repeat (apply filter_In; split); first [exact Hb | cbv beta; test_close]);
      pose proof (find_none_all p L E b Hbl) as Hpb; revert Hpb; cbv beta; test_close
  end.

(* Each case closed: the read's invariant itself, the one record written, a key the write took out, a field the facts
   rule out, or a lookup that found nothing where the facts say it would have found the record. *)
(* A value the facts say is neither of two members: each member in turn, ruled out. *)
Ltac kept_member :=
  exfalso;
  match goal with H1 : ?x <> ?c1, H2 : ?x <> ?c2 |- _ =>
    lazymatch c1 with c2 => fail | _ => idtac end;
    destruct x; repeat match goal with u : unit |- _ => destruct u end; congruence end.

(* An equality test the facts leave open, split: each case, and the facts it gives. *)
Ltac kept_split :=
  match goal with E : context [@hydra_eq ?A ?x ?y] |- _ =>
    let Ex := fresh "Ex" in destruct (@hydra_eq A x y) eqn:Ex; cbn [andb orb negb] in E; hydra_facts; kept_facts end.

Ltac kept_close :=
  first [ reflexivity
        | solve [eauto]
        | solve [exfalso; congruence]
        | solve [exfalso; hydra_facts; congruence]
        | solve [exfalso; kept_none]
        | solve [match goal with H : forall t : _, _ |- _ => eapply H; eauto; congruence end]
        (* the call's own reading against an instant the read holds: the clock never goes back (host_laws.v, 5) *)
        | solve [match goal with H : host_laws.clock_never_back _ _ _ |- _ =>
                   repeat match goal with E : Some _ = Some _ |- _ => injection E as <- end;
                   refine (H _ _); eexists; split; [eassumption | first [reflexivity | eassumption | congruence]] end]
        | solve [kept_member]
        | solve [kept_split; kept_close] ].

Ltac kept_setup :=
  hnf; intros;
  match goal with H : ?call = inr _ |- _ =>
    let h := head_of call in unfold h in H;
    unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or,
           hydra.core.lib.logic.not, hydra.core.lib.optionals.match_, hydra.core.lib.strings.length,
           hydra.core.lib.equality.equal, hydra.core.lib.lists.filter, hydra.core.lib.lists.concat,
           hydra.core.lib.lists.map in H;
    kept_branch H
  end;
  (* the invariant, of the read and of the read after *)
  owed_unfold;
  lazymatch goal with |- ?f ?rt ?r => let T := eval cbv delta [f] beta in (f rt r) in change T end;
  cbn; intros; kept_members; cbn in *; call_facts; kept_facts.

Ltac kept_form := kept_setup; kept_close.

(* A rule that a field of a record MUST NOT change (`A <record>'s <field> MUST NOT change between two versions of the
   <record>`, tools/grace/rocq_statements.py, unit `proof: one outcome is one line an action, and an unchanging field
   prints`): for an action that addresses a record by the key the call carries, every record the call writes carries
   the addressed record's value of the field. The addressed record is the first the read holds that carries the key
   (the statement's facts); the call finds it, and each write of a record is built from it. *)
Lemma find_first {A K} `{Equal_means K} (k : A -> K) (v : K) (b : list A) (x : A) (a : list A) :
  Forall (fun r => k r <> v) b -> k x = v ->
  hydra.core.lib.lists.find (fun r => hydra.core.lib.equality.equal (k r) v) (b ++ x :: a) = Some x.
Proof.
  intros F E. induction b as [|r b IH]; unfold hydra.core.lib.equality.equal in *; cbn.
  - rewrite (proj2 (equal_means (k x) v) E). reflexivity.
  - inversion F as [|? ? Hr Fb]. destruct (hydra_eq (k r) v) eqn:Er.
    + apply equal_means in Er. contradiction.
    + apply IH. exact Fb.
Qed.

Ltac unchanging_form :=
  hnf; intros;
  match goal with
  | L : _ = List.app ?b (List.cons ?x ?a), F : Forall _ ?b, K : _ = _, H : ?call = inr _ |- _ =>
      let h := head_of call in unfold h in H; cbv beta in H; rewrite L in H;
      rewrite (find_first _ _ _ _ _ F K) in H;
      unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or,
             hydra.core.lib.logic.not, hydra.core.lib.optionals.match_, hydra.core.lib.strings.length,
             hydra.core.lib.equality.equal in H;
      kept_branch H
  end;
  (* each branch that answers: a write of a record is the one the call builds from the addressed record *)
  match goal with Hin : In _ _ |- _ => cbn in Hin;
    repeat (destruct Hin as [Hin|Hin]; [first [discriminate Hin | (injection Hin as <-; cbn; reflexivity)] |]); try contradiction end.

(* Execution Contract Read 8, the fields (unit `proof: no printed statement is false of the printed code, and four open
   actions close`): where a record the call writes carries the key of the record it addresses, each field no rule of the
   action names has the addressed record's value. The unchanging form's proof, over each field at once. *)
Ltac fields_form :=
  hnf; intros;
  match goal with
  | L : _ = List.app ?b (List.cons ?x ?a), F : Forall _ ?b, K : _ = _, H : ?call = inr _ |- _ =>
      let h := head_of call in unfold h in H; cbv beta in H; rewrite L in H;
      rewrite (find_first _ _ _ _ _ F K) in H;
      unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or,
             hydra.core.lib.logic.not, hydra.core.lib.optionals.match_, hydra.core.lib.strings.length,
             hydra.core.lib.equality.equal in H;
      kept_branch H
  end;
  match goal with Hin : In _ _ |- _ => cbn in Hin;
    repeat (destruct Hin as [Hin|Hin]; [first [discriminate Hin | (injection Hin as <-; cbn; repeat split; reflexivity)] |]); try contradiction end.
