(* The proof for one form of rule, written once and shared by every rule of the form:
   `IF <condition> THEN [Action] MUST answer <refusal>` (tools/grace/rocq_statements.py prints the statements).
   Nothing of one atom is named here. What `equal` means for a type comes from that type's equality statement,
   given as an instance of [Equal_means]; what Hydra's ordering means on whole numbers, from [gt_means]. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.micromega.Lia.
Require Import Stdlib.Bool.Bool.
Require Import hydra.lib.base.
Require Import hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import hydra.core.lib.ordering hydra.core.lib.strings.

(* What Hydra's `equal` means on a type: equal exactly when the same. One instance for each type a rule
   compares, each resting on that type's equality statement. *)
Class Equal_means (A : Type) := equal_means : forall a b : A, @hydra_eq A a b = true <-> a = b.

Lemma equal_false_means {A} `{Equal_means A} (a b : A) : @hydra_eq A a b = false <-> a <> b.
Proof.
  split.
  - intros Hf He. apply equal_means in He. congruence.
  - intros Hn. destruct (@hydra_eq A a b) eqn:E; [apply equal_means in E; contradiction | reflexivity].
Qed.

(* What Hydra's `gt` means on whole numbers, resting on the ordering statement for Z. *)
Class Gt_means := gt_means : forall a b : Z, hydra.core.lib.ordering.gt a b = Z.gtb a b.

(* The lookup by key: the first record the read holds that carries the key. *)
Lemma find_first {A} (p : A -> bool) before x after :
  Forall (fun r => p r = false) before -> p x = true ->
  hydra.core.lib.lists.find p (before ++ x :: after) = Some x.
Proof.
  induction before as [| r before IH]; simpl; intros Hb Hx.
  - rewrite Hx. reflexivity.
  - inversion Hb; subst. rewrite H1. auto.
Qed.

(* No record carries the key. *)
Lemma find_none {A} (p : A -> bool) l :
  Forall (fun r => p r = false) l -> hydra.core.lib.lists.find p l = None.
Proof. induction l as [| r l IH]; simpl; intros H; [reflexivity | inversion H; subst; rewrite H2; auto]. Qed.

(* A record the read holds that the test takes: the lookup finds one. *)
Lemma find_given {A} (p : A -> bool) l x :
  In x l -> p x = true -> hydra.core.lib.optionals.isGiven (hydra.core.lib.lists.find p l) = true.
Proof.
  induction l as [| r l IH]; simpl; [contradiction |].
  intros [-> | Hin] Hx; [rewrite Hx; reflexivity | destruct (p r); [reflexivity | auto]].
Qed.

(* A key the statement says differs, as the test the printed code makes. *)
Lemma key_differs {A K} `{Equal_means K} (k : A -> K) v l :
  Forall (fun r => k r <> v) l -> Forall (fun r => hydra.core.lib.equality.equal (k r) v = false) l.
Proof. intros H'. eapply Forall_impl; [| exact H']. intros r Hr. apply equal_false_means. exact Hr. Qed.

(* Facts of the statement, turned into the boolean tests the printed code makes, and back. *)
Ltac hydra_facts :=
  repeat match goal with
  | E : @hydra_eq ?A ?a ?b = true |- _ => apply (proj1 (equal_means a b)) in E
  | E : @hydra_eq ?A ?a ?b = false |- _ => apply (proj1 (equal_false_means a b)) in E
  | E : hydra.core.lib.ordering.gt ?a ?b = _ |- _ => rewrite gt_means in E
  | E : Z.gtb ?a ?b = true |- _ => apply Z.gtb_lt in E
  | E : Z.gtb ?a ?b = false |- _ => rewrite Z.gtb_ltb in E; apply Z.ltb_ge in E
  | E : _ /\ _ |- _ => destruct E
  | E : exists _, _ |- _ => destruct E
  end.

(* A branch the statement's facts rule out. *)
Ltac no_branch := exfalso; hydra_facts; solve [congruence | lia | intuition congruence | intuition lia].

(* Split on the innermost test of a condition. *)
Ltac split_test b :=
  lazymatch b with
  | andb ?x _ => split_test x
  | orb ?x _ => split_test x
  | negb ?x => split_test x
  (* `isGiven o` unfolded: split on the option itself, so a statement's `o = None` or `o <> None` decides it *)
  | match ?o with Some _ => true | None => false end => let E := fresh "E" in destruct o eqn:E
  | _ => let E := fresh "E" in destruct b eqn:E
  end.

Ltac head_of t := lazymatch t with ?f _ => head_of f | _ => t end.

Ltac refusal_form :=
  hnf;
  intros;
  (* the printed function the statement is about *)
  lazymatch goal with |- ?g = _ => let h := head_of g in unfold h end;
  cbv beta;
  (* the lookup by key *)
  repeat match goal with
  | Hl : ?L = @app _ ?b (?t :: ?a) |- context [hydra.core.lib.lists.find ?p ?L] =>
      rewrite Hl, (find_first p b t a);
      [| apply key_differs; assumption | apply equal_means; assumption]
  | Hn : Forall _ ?L |- context [hydra.core.lib.lists.find ?p ?L] =>
      rewrite (find_none p L) by (apply key_differs; assumption)
  end;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or,
         hydra.core.lib.logic.not, hydra.core.lib.optionals.match_, hydra.core.lib.optionals.isGiven,
         hydra.core.lib.strings.length, hydra.core.lib.equality.equal;
  cbv beta zeta iota;
  repeat (match goal with
          | |- context [if ?b then _ else _] => split_test b
          | |- context [match ?o with Some _ => _ | None => _ end] => let E := fresh "E" in destruct o eqn:E
          end; cbn [andb orb negb] in *; try reflexivity; try solve [no_branch]);
  try reflexivity.
