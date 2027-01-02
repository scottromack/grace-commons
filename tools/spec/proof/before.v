(* before.v: the order of two texts, code point for code point (Execution Contract Logic confinement 10), in the functions the interpreter's module asks of
   Hydra's library, and equal to Rocq's own order of strings. `before_m` is the module's `beforeStr` with the module's whole-number equality and order put as
   Rocq's own (reading.v); beforeStr_is_ltb is the module's function equal to String.ltb. Written and compiled by planning, 2027-01-02 (before_m and its lemmas), joined to
   the module by step 4 of `spec-first: [Revoke] of Credential has its meaning, and both theorems are said of it`. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool Stdlib.NArith.NArith Stdlib.Strings.Ascii.
From Stdlib Require Import OrderedTypeEx Lia.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.optionals hydra.core.lib.strings hydra.core.lib.math.
Require Import grace.spec_interp reading.
Import ListNotations. Open Scope Z_scope.

(* the module's own equality and order of whole numbers (interpreter.py: isZero, eqZ_l, gtZ_l), as proved in reading.v *)
Definition eqZ_l (a b : Z) : bool := Z.eqb a b.
Definition gtZ_l (a b : Z) : bool := Z.gtb a b.

(* the first place where the two differ decides; where there is none, the shorter comes first *)
Definition before_m (a b : string) : bool :=
  match hydra.core.lib.lists.head (hydra.core.lib.optionals.givens (hydra.core.lib.lists.zipWith (fun x y => if eqZ_l x y then None else Some (gtZ_l y x))
                                 (hydra.core.lib.strings.toList a) (hydra.core.lib.strings.toList b))) with
  | None => gtZ_l (hydra.core.lib.strings.length b) (hydra.core.lib.strings.length a)
  | Some d => d
  end.

Lemma toList_cons : forall c s, toList (String c s) = ascii_to_Z c :: toList s.
Proof. reflexivity. Qed.
Lemma length_cons : forall c s, hydra.core.lib.strings.length (String c s) = 1 + hydra.core.lib.strings.length s.
Proof. intros c s. unfold hydra.core.lib.strings.length. simpl String.length. rewrite Nat2Z.inj_succ. ring. Qed.
Lemma length_pos : forall s, 0 <= hydra.core.lib.strings.length s.
Proof. intros s. unfold hydra.core.lib.strings.length. apply Nat2Z.is_nonneg. Qed.

(* one step: equal first letters are passed by, and the first two that differ decide *)
Lemma before_cons : forall c a d b,
  before_m (String c a) (String d b) = if Z.eqb (ascii_to_Z c) (ascii_to_Z d) then before_m a b else Z.gtb (ascii_to_Z d) (ascii_to_Z c).
Proof.
  intros c a d b. unfold before_m. rewrite !toList_cons, !length_cons. cbn [zipWith]. unfold eqZ_l at 1.
  destruct (Z.eqb (ascii_to_Z c) (ascii_to_Z d)) eqn:E.
  - unfold givens at 1. cbn [flat_map app]. fold (@givens bool).
    change (flat_map (fun o => match o with Some v => [v] | None => [] end)) with (@givens bool).
    destruct (head (givens (zipWith (fun x y : Z => if eqZ_l x y then None else Some (gtZ_l y x)) (toList a) (toList b)))); [reflexivity|].
    unfold gtZ_l. rewrite !Z.gtb_ltb. destruct (Z.ltb_spec (1 + hydra.core.lib.strings.length a) (1 + hydra.core.lib.strings.length b)), (Z.ltb_spec (hydra.core.lib.strings.length a) (hydra.core.lib.strings.length b)); auto; lia.
  - unfold givens. cbn. reflexivity.
Qed.

(* the module's order of two texts is Rocq's own (String.ltb), so every lemma of that order is the library's *)
Theorem before_is_ltb : forall a b, before_m a b = String.ltb a b.
Proof.
  induction a as [|c a IH]; intros [|d b].
  - reflexivity.
  - unfold before_m. cbn [toList list_ascii_of_string List.map zipWith]. unfold givens. cbn [flat_map head]. rewrite length_cons. unfold gtZ_l.
    pose proof (length_pos b). change (String.ltb "" (String d b)) with true. rewrite Z.gtb_ltb. apply Z.ltb_lt. change (hydra.core.lib.strings.length "") with 0%Z. lia.
  - unfold before_m. cbn [toList list_ascii_of_string List.map zipWith]. unfold givens. cbn [flat_map head]. rewrite length_cons. unfold gtZ_l.
    pose proof (length_pos a). change (String.ltb (String c a) "") with false. rewrite Z.gtb_ltb. apply Z.ltb_ge. change (hydra.core.lib.strings.length "") with 0%Z. lia.
  - rewrite before_cons, IH. unfold String.ltb. simpl String.compare. unfold Ascii.compare, ascii_to_Z.
    destruct (N.compare_spec (N_of_ascii c) (N_of_ascii d)) as [E|E|E].
    + rewrite E, Z.eqb_refl. reflexivity.
    + replace (Z.eqb _ _) with false by (symmetry; apply Z.eqb_neq; lia). rewrite Z.gtb_ltb. apply Z.ltb_lt. lia.
    + replace (Z.eqb _ _) with false by (symmetry; apply Z.eqb_neq; lia). rewrite Z.gtb_ltb. apply Z.ltb_ge. lia.
Qed.
Print Assumptions before_is_ltb.

(* what is asked of an order, each from the library: no text is before itself; of two that differ one is before the other and not both; a chain holds *)
Lemma before_lt : forall a b, before_m a b = true <-> String_as_OT.lt a b.
Proof. intros a b. rewrite before_is_ltb. unfold String.ltb. rewrite <- String_as_OT.cmp_lt. change String_as_OT.cmp with String.compare. destruct (String.compare a b); split; intro H; try reflexivity; discriminate H. Qed.
Lemma before_irrefl : forall a, before_m a a = false.
Proof. intros a. destruct (before_m a a) eqn:E; [|reflexivity]. apply before_lt in E. exfalso. exact (String_as_OT.lt_not_eq _ _ E eq_refl). Qed.
Lemma before_trans : forall a b c, before_m a b = true -> before_m b c = true -> before_m a c = true.
Proof. intros a b c H1 H2. apply before_lt in H1, H2. apply before_lt. exact (String_as_OT.lt_trans _ _ _ H1 H2). Qed.
Lemma before_total : forall a b, a <> b -> before_m a b = negb (before_m b a).
Proof.
  intros a b Hn. rewrite !before_is_ltb. unfold String.ltb. rewrite (String.compare_antisym a b).
  destruct (String.compare b a) eqn:E; simpl; try reflexivity. apply String.compare_eq_iff in E. congruence.
Qed.
Print Assumptions before_trans. Print Assumptions before_total.

(* the module's own `beforeStr` is before_m: its equality and order of whole numbers are Z.eqb and Z.gtb (reading.v) *)
Lemma zipWith_ext : forall {A B C} (f g : A -> B -> C), (forall x y, f x y = g x y) -> forall l m, zipWith f l m = zipWith g l m.
Proof. intros A B C f g H. induction l as [|x l IH]; intros [|y m]; simpl; try reflexivity. rewrite H, IH. reflexivity. Qed.

Lemma beforeStr_is_before_m : forall a b, grace.spec_interp.beforeStr a b = before_m a b.
Proof.
  intros a b. unfold grace.spec_interp.beforeStr, before_m, hydra.core.lib.optionals.match_.
  rewrite (zipWith_ext _ (fun x y : Z => if eqZ_l x y then None else Some (gtZ_l y x))).
  - rewrite gtZ_spec. destruct (head (givens (zipWith (fun x y : Z => if eqZ_l x y then None else Some (gtZ_l y x)) (toList a) (toList b)))); reflexivity.
  - intros x y. unfold hydra.core.lib.logic.ifElse, eqZ_l, gtZ_l. rewrite eqZ_spec, gtZ_spec. destruct (Z.eqb x y); reflexivity.
Qed.

Theorem beforeStr_is_ltb : forall a b, grace.spec_interp.beforeStr a b = String.ltb a b.
Proof. intros a b. rewrite beforeStr_is_before_m. apply before_is_ltb. Qed.
Print Assumptions beforeStr_is_ltb.

Lemma beforeStr_irrefl : forall a, grace.spec_interp.beforeStr a a = false.
Proof. intros a. rewrite beforeStr_is_before_m. apply before_irrefl. Qed.
Lemma beforeStr_trans : forall a b c, grace.spec_interp.beforeStr a b = true -> grace.spec_interp.beforeStr b c = true -> grace.spec_interp.beforeStr a c = true.
Proof. intros a b c. rewrite !beforeStr_is_before_m. apply before_trans. Qed.
Lemma beforeStr_total : forall a b, a <> b -> grace.spec_interp.beforeStr a b = negb (grace.spec_interp.beforeStr b a).
Proof. intros a b H. rewrite !beforeStr_is_before_m. apply before_total, H. Qed.
Print Assumptions beforeStr_trans. Print Assumptions beforeStr_total.
