(* store.v: records under their keys (unit `spec-first: what each rule form means, the two theorems, and List checked, in Rocq`, step 2,
   first bullet, and step 3). Written by hand, once.

   Rocq's own library has a map kept as a list sorted by its key, FMapList.Raw, with the lemmas a store needs: add_sorted, remove_sorted,
   find_1, find_2, add_1 to add_3, remove_1 to remove_3 (read at Rocq 9.x); and orders for strings (OrderedTypeEx.String_as_OT). A record
   is kept under its table and its key. This file shows that the three things a call does to the store, put a record, take a record out,
   look a record up, are the library's add, remove and find, and takes every lemma from there: none is proved again. *)
From Stdlib Require Import FSets.FMapList OrderedTypeEx.
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp meaning_i.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

Module Key := PairOrderedType String_as_OT String_as_OT.
Module Store := FMapList.Make Key.

(* a record's place in the store: its table and the value of the field the atom identifies it by *)
Definition place (r k : string) : Key.t := (r, k).

(* the library's equality of two places is the equality of the pair *)
Lemma key_eq : forall a b : Key.t, Key.eq a b <-> a = b.
Proof.
  intros [a1 a2] [b1 b2]. unfold Key.eq. simpl. split.
  - intros [H1 H2]. unfold String_as_OT.eq in *. subst. reflexivity.
  - intros H. inversion H. subst. split; reflexivity.
Qed.

(* the three things a call does, and no others *)
Definition put (s : Stored) (k : string) (m : Store.t Stored) : Store.t Stored := Store.add (place (stored_rec s) k) s m.
Definition take (r k : string) (m : Store.t Stored) : Store.t Stored := Store.remove (place r k) m.
Definition look (r k : string) (m : Store.t Stored) : option Stored := Store.find (place r k) m.

(* what each leaves, from the library's own lemmas *)
Lemma look_put : forall s k m, look (stored_rec s) k (put s k m) = Some s.
Proof.
  intros s k m. unfold look, put. apply Store.find_1. apply Store.add_1. apply key_eq. reflexivity.
Qed.
Lemma look_put_other : forall s k r k' m, (r, k') <> (stored_rec s, k) -> look r k' (put s k m) = look r k' m.
Proof.
  intros s k r k' m Hne. unfold look, put, place.
  destruct (Store.find (r, k') m) as [e|] eqn:Hm.
  - apply Store.find_1. apply Store.add_2. 
    + intro H. apply Hne. apply key_eq in H. symmetry. exact H.
    + apply Store.find_2. exact Hm.
  - destruct (Store.find (r, k') (Store.add (stored_rec s, k) s m)) as [e|] eqn:Ha; [|reflexivity].
    exfalso. apply Store.find_2 in Ha. apply Store.add_3 in Ha.
    + apply Store.find_1 in Ha. rewrite Hm in Ha. discriminate.
    + intro H. apply Hne. apply key_eq in H. symmetry. exact H.
Qed.
Lemma look_take : forall r k m, look r k (take r k m) = None.
Proof.
  intros r k m. unfold look, take.
  destruct (Store.find (place r k) (Store.remove (place r k) m)) as [e|] eqn:H; [|reflexivity].
  exfalso. apply Store.find_2 in H. eapply Store.remove_1 with (x := place r k) (y := place r k).
  - apply key_eq. reflexivity.
  - exists e. exact H.
Qed.
Lemma look_take_other : forall r k r' k' m, (r', k') <> (r, k) -> look r' k' (take r k m) = look r' k' m.
Proof.
  intros r k r' k' m Hne. unfold look, take, place.
  destruct (Store.find (r', k') m) as [e|] eqn:Hm.
  - apply Store.find_1. apply Store.remove_2.
    + intro H. apply Hne. apply key_eq in H. symmetry. exact H.
    + apply Store.find_2. exact Hm.
  - destruct (Store.find (r', k') (Store.remove (r, k) m)) as [e|] eqn:Hr; [|reflexivity].
    exfalso. apply Store.find_2 in Hr. apply Store.remove_3 in Hr. apply Store.find_1 in Hr. rewrite Hm in Hr. discriminate.
Qed.
Print Assumptions look_put. Print Assumptions look_put_other. Print Assumptions look_take. Print Assumptions look_take_other.
