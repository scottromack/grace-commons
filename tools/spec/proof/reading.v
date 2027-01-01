(* reading.v: the interpreter's small functions are Rocq's own (unit `spec-first: what each rule form means, the two theorems, and List checked,
   in Rocq`, step 5). The interpreter spells equality and order out (Hydra's own are axioms in its Rocq library), so a string is equal to
   another where their code points are, whole numbers by `math.sub`. Here each is shown to be the library's: `eqStr` is `String.eqb`, `eqZ` is
   `Z.eqb`, `gtZ` is `Z.gtb`, `indices n` is the numbers from 1 to n. Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Strings.Ascii Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
From Stdlib Require Import micromega.Lia Sorting.Sorted.
Require Import grace.spec_tree grace.spec_interp.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

Lemma isZero_spec : forall d, isZero d = Z.eqb d 0.
Proof.
  intros d. unfold isZero, hydra.core.lib.optionals.isNone, hydra.core.lib.math.div.
  destruct (Z.eqb d 0) eqn:E; reflexivity.
Qed.

Lemma eqZ_spec : forall a b, eqZ a b = Z.eqb a b.
Proof.
  intros a b. unfold eqZ, hydra.core.lib.math.sub. rewrite isZero_spec.
  destruct (Z.eqb (a - b) 0) eqn:E.
  - apply Z.eqb_eq in E. symmetry. apply Z.eqb_eq. lia.
  - symmetry. apply Z.eqb_neq. apply Z.eqb_neq in E. lia.
Qed.

Lemma gtZ_spec : forall a b, gtZ a b = Z.gtb a b.
Proof.
  intros a b. apply Bool.eq_iff_eq_true. rewrite Z.gtb_lt.
  unfold gtZ, hydra.core.lib.logic.and, hydra.core.lib.logic.not, hydra.core.lib.math.sub, hydra.core.lib.math.abs.
  rewrite !isZero_spec, andb_true_iff, Bool.negb_true_iff, Z.eqb_neq, Z.eqb_eq.
  split.
  - intros [H1 H2]. lia.
  - intros H. split; lia.
Qed.

(* two strings are equal where their code points are, one for one *)
Lemma ascii_to_Z_inj : forall a b, hydra.core.lib.strings.ascii_to_Z a = hydra.core.lib.strings.ascii_to_Z b -> a = b.
Proof.
  intros a b H. unfold hydra.core.lib.strings.ascii_to_Z in H. apply Znat.Z_of_N_eq_iff in H.
  rewrite <- (Ascii.ascii_N_embedding a), <- (Ascii.ascii_N_embedding b). rewrite H. reflexivity.
Qed.

Lemma toList_cons : forall c s, hydra.core.lib.strings.toList (String c s) = hydra.core.lib.strings.ascii_to_Z c :: hydra.core.lib.strings.toList s.
Proof. reflexivity. Qed.
Lemma toList_nil : hydra.core.lib.strings.toList "" = [].
Proof. reflexivity. Qed.

(* a conjunction folded over a list is true where every item is *)
Lemma fold_and : forall (ys : list bool) (acc : bool), List.fold_left (fun a2 b2 => hydra.core.lib.logic.and a2 b2) ys acc = acc && forallb (fun x => x) ys.
Proof.
  induction ys as [|y ys IH]; intros acc; simpl.
  - rewrite andb_true_r. reflexivity.
  - rewrite IH. unfold hydra.core.lib.logic.and. rewrite andb_assoc. reflexivity.
Qed.
Definition all_b (xs : list bool) : bool := hydra.core.lib.lists.foldl (fun a2 b2 => hydra.core.lib.logic.and a2 b2) true xs.
Lemma all_b_forallb : forall xs, all_b xs = forallb (fun x => x) xs.
Proof. intros xs. unfold all_b, hydra.core.lib.lists.foldl. rewrite fold_and. reflexivity. Qed.
Lemma all_b_cons : forall x xs, all_b (x :: xs) = x && all_b xs.
Proof. intros x xs. rewrite !all_b_forallb. reflexivity. Qed.
Lemma all_b_nil : all_b [] = true.
Proof. reflexivity. Qed.

Lemma ascii_eqb_Z : forall c d, Ascii.eqb c d = Z.eqb (hydra.core.lib.strings.ascii_to_Z c) (hydra.core.lib.strings.ascii_to_Z d).
Proof.
  intros c d. destruct (Ascii.eqb c d) eqn:E.
  - apply Ascii.eqb_eq in E. subst. symmetry. apply Z.eqb_refl.
  - symmetry. apply Z.eqb_neq. intro H. apply ascii_to_Z_inj in H. subst. rewrite Ascii.eqb_refl in E. discriminate.
Qed.

Lemma zip_eqZ : forall xs ys, hydra.core.lib.lists.zipWith (fun x y => eqZ x y) xs ys = hydra.core.lib.lists.zipWith (fun x y => Z.eqb x y) xs ys.
Proof.
  induction xs as [|x xs IH]; intros [|y ys]; simpl; try reflexivity. rewrite eqZ_spec, IH. reflexivity.
Qed.

Lemma eqStr_core : forall a b,
  (Z.eqb (Z.of_nat (String.length a)) (Z.of_nat (String.length b)) &&
   all_b (hydra.core.lib.lists.zipWith (fun x y => Z.eqb x y) (hydra.core.lib.strings.toList a) (hydra.core.lib.strings.toList b)))%bool = String.eqb a b.
Proof.
  induction a as [|c a IH]; intros b.
  - destruct b as [|d b]; reflexivity.
  - destruct b as [|d b]; [reflexivity|].
    rewrite !toList_cons. simpl hydra.core.lib.lists.zipWith. rewrite all_b_cons.
    cbn [String.length String.eqb]. rewrite ascii_eqb_Z.
    specialize (IH b). rewrite <- IH.
    assert (E2 : Z.eqb (Z.of_nat (S (String.length a))) (Z.of_nat (S (String.length b))) = Z.eqb (Z.of_nat (String.length a)) (Z.of_nat (String.length b))).
    { destruct (Z.eqb (Z.of_nat (String.length a)) (Z.of_nat (String.length b))) eqn:E3.
      - apply Z.eqb_eq in E3. apply Z.eqb_eq. lia.
      - apply Z.eqb_neq in E3. apply Z.eqb_neq. lia. }
    rewrite E2.
    destruct (Z.eqb (Z.of_nat (String.length a)) (Z.of_nat (String.length b))), (Z.eqb (hydra.core.lib.strings.ascii_to_Z c) (hydra.core.lib.strings.ascii_to_Z d)),
      (all_b (hydra.core.lib.lists.zipWith (fun x y : Z => Z.eqb x y) (hydra.core.lib.strings.toList a) (hydra.core.lib.strings.toList b))); reflexivity.
Qed.

Lemma eqStr_spec : forall a b, eqStr a b = String.eqb a b.
Proof.
  intros a b. unfold eqStr. rewrite zip_eqZ. unfold hydra.core.lib.logic.and, hydra.core.lib.strings.length. rewrite eqZ_spec.
  change (hydra.core.lib.lists.foldl (fun a2 b2 : bool => hydra.core.lib.logic.and a2 b2) true _) with (all_b (hydra.core.lib.lists.zipWith (fun x y => Z.eqb x y) (hydra.core.lib.strings.toList a) (hydra.core.lib.strings.toList b))).
  apply eqStr_core.
Qed.
Print Assumptions eqStr_spec.

(* ------------------------------------------------------------------------------------------------ Hydra's list functions are Stdlib's *)
Lemma lists_find : forall {A} (p : A -> bool) xs, hydra.core.lib.lists.find p xs = List.find p xs.
Proof. induction xs as [|x xs IH]; simpl; [reflexivity|]. rewrite IH. reflexivity. Qed.
Lemma find_congr : forall {A} (p q : A -> bool) xs, (forall x, p x = q x) -> List.find p xs = List.find q xs.
Proof. intros A p q xs H. induction xs as [|x xs IH]; simpl; [reflexivity|]. rewrite H, IH. reflexivity. Qed.

Lemma fold_or : forall (ys : list bool) (acc : bool), List.fold_left (fun a2 b2 => hydra.core.lib.logic.or a2 b2) ys acc = acc || existsb (fun x => x) ys.
Proof.
  induction ys as [|y ys IH]; intros acc; simpl.
  - rewrite orb_false_r. reflexivity.
  - rewrite IH. unfold hydra.core.lib.logic.or. rewrite orb_assoc. reflexivity.
Qed.
Definition any_b (xs : list bool) : bool := hydra.core.lib.lists.foldl (fun a2 b2 => hydra.core.lib.logic.or a2 b2) false xs.
Lemma any_b_existsb : forall xs, any_b xs = existsb (fun x => x) xs.
Proof. intros xs. unfold any_b, hydra.core.lib.lists.foldl. rewrite fold_or. reflexivity. Qed.
Lemma any_b_map : forall {A} (f : A -> bool) xs, any_b (List.map f xs) = existsb f xs.
Proof.
  intros A f xs. rewrite any_b_existsb. induction xs as [|x xs IH]; simpl; [reflexivity|]. rewrite IH. reflexivity.
Qed.
Lemma all_b_map : forall {A} (f : A -> bool) xs, all_b (List.map f xs) = forallb f xs.
Proof.
  intros A f xs. rewrite all_b_forallb. induction xs as [|x xs IH]; simpl; [reflexivity|]. rewrite IH. reflexivity.
Qed.
Lemma range_aux_in : forall (k : nat) (cur i : Z), In i (hydra.core.lib.math.range_aux k cur) <-> cur <= i < cur + Z.of_nat k.
Proof.
  induction k as [|k IH]; intros cur i; simpl.
  - split; [intros [] | intros [H1 H2]; lia].
  - split.
    + intros [H|H]; [subst; lia|]. apply IH in H. lia.
    + intros [H1 H2]. destruct (Z.eq_dec cur i); [left; assumption|right]. apply IH. lia.
Qed.
Lemma range_aux_sorted : forall (k : nat) (cur : Z), StronglySorted Z.lt (hydra.core.lib.math.range_aux k cur).
Proof.
  induction k as [|k IH]; intros cur; simpl; constructor.
  - apply IH.
  - apply Forall_forall. intros x Hx. apply range_aux_in in Hx. lia.
Qed.
Lemma indices_spec : forall n i, In i (indices n) <-> 1 <= i <= n.
Proof.
  intros n i. unfold indices, hydra.core.lib.lists.filter. rewrite filter_In. unfold hydra.core.lib.logic.not. rewrite Bool.negb_true_iff, gtZ_spec.
  unfold hydra.core.lib.math.range, hydra.core.lib.math.add.
  pose proof (range_aux_in) as R.
  destruct (Z.leb (n + 1 - 1 + 1) 0) eqn:E.
  - apply Z.leb_le in E. simpl. split; [intros [[] _]|intros [H1 H2]; lia].
  - apply Z.leb_gt in E. rewrite R. rewrite Z2Nat.id by lia. rewrite Z.gtb_ltb. split.
    + intros [[H1 H2] H3]. apply Z.ltb_ge in H3. lia.
    + intros [H1 H2]. split; [lia|]. apply Z.ltb_ge. lia.
Qed.
Print Assumptions indices_spec.

Lemma indices_sorted : forall n, StronglySorted Z.lt (indices n).
Proof.
  intros n. unfold indices, hydra.core.lib.lists.filter, hydra.core.lib.math.range.
  destruct (Z.leb (hydra.core.lib.math.add n 1 - 1 + 1) 0); [constructor|].
  induction (range_aux_sorted (Z.to_nat (hydra.core.lib.math.add n 1 - 1 + 1)) 1) as [|x l Hs IH Hf].
  - constructor.
  - simpl. destruct (hydra.core.lib.logic.not (gtZ x n)); [|exact IH]. constructor; [exact IH|]. apply Forall_forall. intros y Hy. apply filter_In in Hy as [Hy _].
    rewrite Forall_forall in Hf. apply Hf. exact Hy.
Qed.
Lemma find_first_sorted : forall (p : Z -> bool) (l : list Z) j, StronglySorted Z.lt l -> List.find p l = Some j -> p j = true /\ In j l /\ forall i, In i l -> i < j -> p i = false.
Proof.
  intros p l j Hs. induction Hs as [|x l Hs IH Hf]; intros H; simpl in H; [discriminate|].
  destruct (p x) eqn:Ex.
  - inversion H. subst j. split; [exact Ex|]. split; [left; reflexivity|]. intros i [Hi|Hi] Hlt; [lia|]. rewrite Forall_forall in Hf. specialize (Hf i Hi). lia.
  - destruct (IH H) as [H1 [H2 H3]]. split; [exact H1|]. split; [right; exact H2|]. intros i [Hi|Hi] Hlt; [subst; exact Ex|]. apply H3; assumption.
Qed.
Lemma find_none_all : forall {A} (p : A -> bool) l, List.find p l = None -> forall i, In i l -> p i = false.
Proof.
  intros A p l H i Hi. induction l as [|x l IH]; [destruct Hi|]. simpl in H. destruct (p x) eqn:Ex; [discriminate|].
  destruct Hi as [Hi|Hi]; [subst; exact Ex|]. apply IH; assumption.
Qed.
Print Assumptions find_first_sorted.

Lemma append_assoc_s : forall a b c : string, ((a ++ b) ++ c)%string = (a ++ (b ++ c))%string.
Proof. induction a as [|x a IH]; intros b c; simpl; [reflexivity|]. rewrite IH. reflexivity. Qed.

Lemma existsb_congr : forall {A} (f g : A -> bool) l, (forall x, f x = g x) -> existsb f l = existsb g l.
Proof. intros A f g l H. induction l as [|x l IH]; simpl; [reflexivity|]. rewrite H, IH. reflexivity. Qed.
Lemma forallb_congr : forall {A} (f g : A -> bool) l, (forall x, f x = g x) -> forallb f l = forallb g l.
Proof. intros A f g l H. induction l as [|x l IH]; simpl; [reflexivity|]. rewrite H, IH. reflexivity. Qed.
Lemma eqb_reflx_str : forall s : string, String.eqb s s = true.
Proof. intros s. apply String.eqb_eq. reflexivity. Qed.

(* ------------------------------------------------------------------------------------------------ a bind over the rules of the action *)
Lemma flat_map_flat : forall {A B C} (f : A -> list B) (g : B -> list C) l, List.flat_map g (List.flat_map f l) = List.flat_map (fun x => List.flat_map g (f x)) l.
Proof. intros A B C f g l. induction l as [|a l IH]; simpl; [reflexivity|]. rewrite List.flat_map_app, IH. reflexivity. Qed.

(* the interpreter's `actionRules` binds as the rules of the call's action: one pass over the spec's rules *)
Lemma bind_actionRules : forall (cx : Ctx) {B} (f : RDoArgs -> list B),
  hydra.core.lib.lists.bind (actionRules cx) f =
  List.flat_map (fun ru => match ru with Rule_PRun (Run_RDo x) => if String.eqb (rDoArgs_a x) (actDecl_name (ctx_act cx)) then f x else [] | _ => [] end) (ctx_rules cx).
Proof.
  intros cx B f. unfold actionRules, hydra.core.lib.lists.bind. rewrite flat_map_flat. apply flat_map_ext. intros ru.
  destruct ru as [u|u|u|u|u]; try reflexivity. destruct u as [x]. cbn. rewrite eqStr_spec.
  destruct (String.eqb (rDoArgs_a x) (actDecl_name (ctx_act cx))); simpl; [rewrite app_nil_r|]; reflexivity.
Qed.

(* a bind over the refusal rules of the action: one pass over the spec's rules, keeping the rules that refuse *)
Lemma bind_filter : forall {A B} (p : A -> bool) (f : A -> list B) (l : list A), hydra.core.lib.lists.bind (hydra.core.lib.lists.filter p l) f = hydra.core.lib.lists.bind l (fun x => if p x then f x else []).
Proof. intros A B p f l. unfold hydra.core.lib.lists.bind, hydra.core.lib.lists.filter. induction l as [|a l IH]; simpl; [reflexivity|]. destruct (p a); simpl; rewrite IH; reflexivity. Qed.

Lemma bind_refusalRules : forall (cx : Ctx) {B} (f : RDoArgs -> list B),
  hydra.core.lib.lists.bind (refusalRules cx) f =
  List.flat_map (fun ru => match ru with
                           | Rule_PRun (Run_RDo x) => if String.eqb (rDoArgs_a x) (actDecl_name (ctx_act cx)) then match rDoArgs_eff x with Eff_ERefuse _ => f x | _ => [] end else []
                           | _ => [] end) (ctx_rules cx).
Proof.
  intros cx B f. unfold refusalRules. rewrite bind_filter, bind_actionRules. apply flat_map_ext. intros ru. destruct ru as [u|u|u|u|u]; try reflexivity. destruct u as [x].
  destruct (String.eqb (rDoArgs_a x) (actDecl_name (ctx_act cx))); [|reflexivity]. unfold refusalWord. destruct (rDoArgs_eff x); reflexivity.
Qed.
