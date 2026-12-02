(* The proofs for the forms stated over a call, written once and shared by every rule of them
   (tools/grace/rocq_statements.py): `call_form` for a statement about an admitted call, which the effect form
   (`[Action] MUST <effect>`: stand, leave, give, stamp, replace, record, take out, append) and the answer form
   (`[Action] MUST answer <its answer or fields>`) both take; `frame_form` for a statement about every call, which
   the frame form (`[Action] MUST NOT <verb>`) takes. They build on the refusal form's lemmas and tactics
   (refusal_form.v). Nothing of one atom is named here. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.micromega.Lia.
Require Import Stdlib.Bool.Bool.
Require Import hydra.lib.base.
Require Import hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import hydra.core.lib.ordering hydra.core.lib.strings.
Require Import refusal_form.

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

(* The facts a branch gives, in the statement's own terms: a lookup's find, a filter's membership, a test's parts. *)
Ltac call_facts :=
  repeat match goal with
  | E : hydra.core.lib.optionals.isGiven _ = true |- _ => apply given_some in E
  | E : exists _, _ |- _ => destruct E
  | E : hydra.core.lib.lists.find _ _ = Some _ |- _ => apply find_some in E
  | E : In _ (List.filter _ _) |- _ => apply filter_In in E
  | E : (_ && _)%bool = true |- _ => apply andb_true_iff in E
  | E : negb _ = true |- _ => apply negb_true_iff in E
  | E : _ /\ _ |- _ => destruct E
  end;
  hydra_facts;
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
      first [reflexivity | hydra_facts; congruence | split_value | intros; reflexivity | intros; congruence]
  | |- _ \/ _ => in_list
  | |- _ = _ => reflexivity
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
  cbv beta zeta iota;
  repeat (match goal with
          | |- context [if ?b then _ else _] => split_test b
          | |- context [match ?o with Some _ => _ | None => _ end] => let E := fresh "E" in destruct o eqn:E
          end; cbn [andb orb negb] in *;
          try solve [eexists; split; [reflexivity | writes_close] | no_call_branch]);
  try solve [eexists; split; [reflexivity | writes_close]].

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
  cbv beta zeta iota;
  repeat (match goal with
          | |- context [if ?b then _ else _] => split_test b
          | |- context [match ?o with Some _ => _ | None => _ end] => let E := fresh "E" in destruct o eqn:E
          end; cbn [andb orb negb] in *;
          try solve [exact I | writes_close | no_call_branch]);
  try solve [exact I | writes_close | no_call_branch].
