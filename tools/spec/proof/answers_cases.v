(* answers_cases.v: an action's answer rules are shown covered, case by case (unit `spec-first: an action with three answers or more is shown covered,
   case by case`, step 5). The check lists the atoms of the answer rules, each once (atomsOf), takes every way of giving each atom yes or no (casesOf),
   and names each case none of the rules holds in (uncovered). Here: where it names none, for any way a call gives the atoms one of the rules has each of
   its literals true. Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data meaning_i reading iface lits lits_cover.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ------------------------------------------------------------------------------------------------ the atoms of some literals *)
Lemma atomsOf_fold : forall lits acc a,
  In a (List.fold_left (fun (acc : list (list string)) (l : Lit) =>
          hydra.core.lib.logic.ifElse (hydra.core.lib.lists.foldl (fun a b : bool => hydra.core.lib.logic.or a b) false
                                        (hydra.core.lib.lists.map (fun a0 : list string => eqWords a0 (lit_atom l)) acc))
                                      acc (hydra.core.lib.lists.concat2 acc [lit_atom l])) lits acc) <->
  In a acc \/ exists l, In l lits /\ lit_atom l = a.
Proof.
  induction lits as [|l lits IH]; intros acc a; simpl fold_left.
  - split; [intros H; left; exact H|]. intros [H|[l [[] _]]]; exact H.
  - rewrite IH. unfold hydra.core.lib.logic.ifElse. unfold hydra.core.lib.lists.foldl, hydra.core.lib.lists.map. rewrite fold_or, orb_false_l.
    destruct (existsb (fun x => x) (List.map (fun a0 => eqWords a0 (lit_atom l)) acc)) eqn:E.
    + apply existsb_exists in E. destruct E as [b [Hb Eb]]. apply in_map_iff in Hb. destruct Hb as [a0 [<- Ha0]]. apply eqWords_spec in Eb.
      split.
      * intros [H|[l' [Hl' <-]]]; [left; exact H|right; exists l'; split; [right; exact Hl'|reflexivity]].
      * intros [H|[l' [[<-|Hl'] <-]]]; [left; exact H|left; subst a0; exact Ha0|right; exists l'; auto].
    + unfold hydra.core.lib.lists.concat2. split.
      * intros [H|[l' [Hl' <-]]]; [|right; exists l'; split; [right; exact Hl'|reflexivity]].
        apply in_app_or in H. destruct H as [H|H]; [left; exact H|]. simpl in H. destruct H as [<-|[]]. right. exists l. split; [left; reflexivity|reflexivity].
      * intros [H|[l' [[<-|Hl'] <-]]]; [left; apply in_or_app; left; exact H|left; apply in_or_app; right; left; reflexivity|right; exists l'; auto].
Qed.

Lemma atomsOf_in : forall lits a, In a (atomsOf lits) <-> exists l, In l lits /\ lit_atom l = a.
Proof.
  intros lits a. unfold atomsOf. unfold hydra.core.lib.lists.foldl. rewrite atomsOf_fold.
  split; [intros [[]|H]; exact H|intros H; right; exact H].
Qed.

(* ------------------------------------------------------------------------------------------------ the cases *)
Lemma casesOf_fold : forall (f : list string -> bool) (atoms : list (list string)) (acc : list (list Lit)) (pre : list Lit), In pre acc ->
  In (pre ++ List.map (fun a => Build_Lit a (f a)) atoms)%list
     (List.fold_left (fun (acc : list (list Lit)) (a : list string) =>
        hydra.core.lib.lists.bind acc (fun c => [hydra.core.lib.lists.concat2 c [Build_Lit a true]; hydra.core.lib.lists.concat2 c [Build_Lit a false]])) atoms acc).
Proof.
  intros f. induction atoms as [|a atoms IH]; intros acc pre Hpre; simpl.
  - rewrite app_nil_r. exact Hpre.
  - replace (pre ++ Build_Lit a (f a) :: List.map (fun a0 => Build_Lit a0 (f a0)) atoms)%list
      with ((pre ++ [Build_Lit a (f a)]) ++ List.map (fun a0 => Build_Lit a0 (f a0)) atoms)%list by (rewrite <- app_assoc; reflexivity).
    apply IH. unfold hydra.core.lib.lists.bind. apply in_flat_map. exists pre. split; [exact Hpre|]. unfold hydra.core.lib.lists.concat2.
    destruct (f a); simpl; [left|right; left]; reflexivity.
Qed.

Lemma casesOf_total : forall (f : list string -> bool) atoms, In (List.map (fun a => Build_Lit a (f a)) atoms) (casesOf atoms).
Proof.
  intros f atoms. unfold casesOf, hydra.core.lib.lists.foldl.
  pose proof (casesOf_fold f atoms [[]] [] (or_introl eq_refl)) as H. simpl in H. exact H.
Qed.

Lemma inCase_spec : forall case l, inCase case l = true <-> exists x, In x case /\ lit_atom x = lit_atom l /\ lit_positive x = lit_positive l.
Proof.
  intros case l. unfold inCase, hydra.core.lib.lists.foldl, hydra.core.lib.lists.map. rewrite fold_or, orb_false_l. rewrite existsb_exists.
  split.
  - intros [b [Hb Eb]]. apply in_map_iff in Hb. destruct Hb as [x [<- Hx]]. exists x. split; [exact Hx|].
    unfold hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not in Eb. apply andb_prop in Eb. destruct Eb as [Ea Ep].
    apply eqWords_spec in Ea. split; [exact Ea|]. destruct (lit_positive x), (lit_positive l); simpl in Ep; try discriminate Ep; reflexivity.
  - intros [x [Hx [Ea Ep]]]. exists (hydra.core.lib.logic.and (eqWords (lit_atom x) (lit_atom l))
        (hydra.core.lib.logic.or (hydra.core.lib.logic.and (lit_positive x) (lit_positive l)) (hydra.core.lib.logic.and (hydra.core.lib.logic.not (lit_positive x)) (hydra.core.lib.logic.not (lit_positive l))))).
    split; [apply in_map_iff; exists x; auto|].
    unfold hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not. rewrite Ea, Ep, eqWords_refl. destruct (lit_positive l); reflexivity.
Qed.

Lemma forallb_id_map_cases : forall {A} (f : A -> bool) ys, forallb (fun x => x) (List.map f ys) = forallb f ys.
Proof. intros A f ys. induction ys as [|y ys IH]; simpl; [reflexivity|]. rewrite IH. reflexivity. Qed.

Lemma holdsIn_spec : forall case lits, holdsIn case lits = true <-> forall l, In l lits -> inCase case l = true.
Proof.
  intros case lits. unfold holdsIn, hydra.core.lib.lists.foldl, hydra.core.lib.lists.map. rewrite fold_and. simpl. rewrite forallb_id_map_cases.
  split; intros H; [intros l Hl; rewrite forallb_forall in H; exact (H l Hl)|apply forallb_forall; exact H].
Qed.

Lemma coveredBy_spec : forall ans case, coveredBy ans case = true <-> exists r, In r ans /\ holdsIn case (rInfo_lits r) = true.
Proof.
  intros ans case. unfold coveredBy, hydra.core.lib.lists.foldl, hydra.core.lib.lists.map. rewrite fold_or, orb_false_l, existsb_exists.
  split.
  - intros [b [Hb Eb]]. apply in_map_iff in Hb. destruct Hb as [r [<- Hr]]. exists r. auto.
  - intros [r [Hr H]]. exists (holdsIn case (rInfo_lits r)). split; [apply in_map_iff; exists r; auto|exact H].
Qed.

(* where the check names no case no rule holds in, each way of giving the atoms yes or no has a rule whose literals are all that way *)
Theorem cover_truth : forall ans (tv : list string -> bool), uncovered ans = [] ->
  exists r, In r ans /\ forall l, In l (rInfo_lits r) -> tv (lit_atom l) = lit_positive l.
Proof.
  intros ans tv Hu.
  set (case := List.map (fun a => Build_Lit a (tv a)) (atomsOf (answerLits ans))).
  assert (Hin : In case (casesOf (atomsOf (answerLits ans)))) by exact (casesOf_total tv _).
  assert (Hc : coveredBy ans case = true).
  { destruct (coveredBy ans case) eqn:E; [reflexivity|]. exfalso.
    assert (Hf : In case (uncovered ans)).
    { unfold uncovered, hydra.core.lib.lists.filter. apply filter_In. split; [exact Hin|]. unfold hydra.core.lib.logic.not. rewrite E. reflexivity. }
    rewrite Hu in Hf. destruct Hf. }
  destruct (proj1 (coveredBy_spec _ _) Hc) as [r [Hr Hh]]. exists r. split; [exact Hr|].
  intros l Hl. pose proof (proj1 (holdsIn_spec _ _) Hh l Hl) as Hi. destruct (proj1 (inCase_spec _ _) Hi) as [x [Hx [Ea Ep]]].
  subst case. apply in_map_iff in Hx. destruct Hx as [a [<- _]]. cbn [lit_atom lit_positive] in Ea, Ep. rewrite <- Ea. exact Ep.
Qed.
Print Assumptions cover_truth.

(* ------------------------------------------------------------------------------------------------ one atom, one truth *)
(* two literals of one atom and one sign are true together: the atom says one thing of the call (lits.v's src_excl and lits_cover.v's src_cover are the
   opposite signs) *)
Lemma src_same : forall cx s1 s2,
  lit_atom (src_lit s1) = lit_atom (src_lit s2) -> lit_positive (src_lit s1) = lit_positive (src_lit s2) -> src_true cx s1 = src_true cx s2.
Proof.
  intros cx s1 s2 A P.
  destruct s1 as [m|r ref p|n p]; destruct s2 as [m'|r' ref' p'|n' p''].
  - destruct m as [[v op v2]|y]; destruct m' as [[w op' w2]|y'].
    + cbn [src_lit] in A, P. destruct (cmp_atom_inj cx _ _ _ _ _ _ A) as [Hn [E3 E4]].
      rewrite !litOfCmp_cmp in P. cbn [lit_positive] in P. cbn [src_true cmpHolds cmpOfArgs_val cmpOfArgs_op cmpOfArgs_val2].
      destruct op as [u|u|u|u|u|u]; destruct op' as [u'|u'|u'|u'|u'|u']; simpl in Hn, P; try discriminate Hn; try discriminate P; (try rewrite E3; try rewrite E4; reflexivity).
    + cbn [src_lit lit_atom] in A. rewrite litOfCmp_cmp, litOfCmp_lat in A. cbn [lit_atom] in A.
      destruct op as [u|u|u|u|u|u]; simpl in A; first [discriminate A | reflexivity].
    + cbn [src_lit lit_atom] in A. rewrite litOfCmp_cmp, litOfCmp_lat in A. cbn [lit_atom] in A.
      destruct op' as [u|u|u|u|u|u]; simpl in A; first [discriminate A | reflexivity].
    + reflexivity.
  - destruct m as [[v op v2]|y]; cbn [src_lit lit_atom] in A.
    + rewrite litOfCmp_cmp in A. cbn [lit_atom] in A. destruct op; simpl in A; discriminate A.
    + rewrite litOfCmp_lat in A. cbn [lit_atom] in A. discriminate A.
  - destruct m as [[v op v2]|y]; cbn [src_lit lit_atom] in A.
    + rewrite litOfCmp_cmp in A. cbn [lit_atom] in A. destruct op; simpl in A; discriminate A.
    + rewrite litOfCmp_lat in A. cbn [lit_atom] in A. discriminate A.
  - destruct m' as [[v op v2]|y]; cbn [src_lit lit_atom] in A.
    + rewrite litOfCmp_cmp in A. cbn [lit_atom] in A. destruct op; simpl in A; discriminate A.
    + rewrite litOfCmp_lat in A. cbn [lit_atom] in A. discriminate A.
  - cbn [src_lit lit_atom lit_positive] in A, P. injection A as E1 E2. subst r'. subst p'.
    assert (Ee : existsFor cx r ref = existsFor cx r ref').
    { unfold existsFor, refOperand. rewrite E2. reflexivity. }
    simpl. rewrite Ee. reflexivity.
  - cbn [src_lit lit_atom] in A. discriminate A.
  - destruct m' as [[v op v2]|y]; cbn [src_lit lit_atom] in A.
    + rewrite litOfCmp_cmp in A. cbn [lit_atom] in A. destruct op; simpl in A; discriminate A.
    + rewrite litOfCmp_lat in A. cbn [lit_atom] in A. discriminate A.
  - cbn [src_lit lit_atom] in A. discriminate A.
  - cbn [src_lit lit_atom lit_positive] in A, P. injection A as E1. subst n'. subst p''. reflexivity.
Qed.

(* of two literals of one atom, each is as true as its sign says, or neither is *)
Lemma src_consistent : forall cx s1 s2, lit_atom (src_lit s1) = lit_atom (src_lit s2) ->
  Bool.eqb (src_true cx s1) (lit_positive (src_lit s1)) = Bool.eqb (src_true cx s2) (lit_positive (src_lit s2)).
Proof.
  intros cx s1 s2 A. destruct (Bool.bool_dec (lit_positive (src_lit s1)) (lit_positive (src_lit s2))) as [P|P].
  - rewrite (src_same cx s1 s2 A P), P. reflexivity.
  - pose proof (src_cover cx s1 s2 A P) as Hc. pose proof (src_excl cx s1 s2 A P) as Hx.
    destruct (src_true cx s1), (src_true cx s2), (lit_positive (src_lit s1)), (lit_positive (src_lit s2)); simpl in *; try reflexivity;
      try (exfalso; apply P; reflexivity); try (exfalso; apply Hx; reflexivity); try (destruct Hc as [Hc|Hc]; discriminate Hc).
Qed.

(* ------------------------------------------------------------------------------------------------ the way a call gives the atoms *)
(* every literal of every rule of the call's spec: an atom is yes where a literal of it holds with its sign (each does or none does, src_consistent) *)
Definition all_srcs (cx : Ctx) : list Src :=
  flat_map (fun ru => match ru with Rule_PRun u => run_srcs (ctx_decls cx) u | _ => [] end) (ctx_rules cx).

Definition tv (cx : Ctx) (a : list string) : bool :=
  existsb (fun s => eqWords a (lit_atom (src_lit s)) && Bool.eqb (src_true cx s) (lit_positive (src_lit s))) (all_srcs cx).

Lemma tv_spec : forall cx s, In s (all_srcs cx) -> tv cx (lit_atom (src_lit s)) = Bool.eqb (src_true cx s) (lit_positive (src_lit s)).
Proof.
  intros cx s Hs. unfold tv. destruct (existsb _ (all_srcs cx)) eqn:E.
  - apply existsb_exists in E. destruct E as [s' [Hs' Hb]]. apply andb_prop in Hb. destruct Hb as [Ha Hb]. apply eqWords_spec in Ha.
    rewrite (src_consistent cx s s' Ha). symmetry. exact Hb.
  - destruct (Bool.eqb (src_true cx s) (lit_positive (src_lit s))) eqn:Eb; [|reflexivity]. exfalso.
    assert (Ht : existsb (fun s' => eqWords (lit_atom (src_lit s)) (lit_atom (src_lit s')) && Bool.eqb (src_true cx s') (lit_positive (src_lit s'))) (all_srcs cx) = true).
    { apply existsb_exists. exists s. split; [exact Hs|]. rewrite eqWords_refl, Eb. reflexivity. }
    rewrite E in Ht. discriminate Ht.
Qed.

(* where no case is uncovered, some answer rule of the call has every one of its literals true: the rule holds. P is what the caller knows of the rules an
   answer's place is of (the rule is an answer rule of the call's action) *)
Theorem answers_cases : forall cx ans (P : Z -> Run -> Prop), (forall r, In r ans -> exists (n : Z) (u : Run), In (Rule_PRun u) (ctx_rules cx) /\ r = info_of cx n u /\ P n u) -> uncovered ans = [] ->
  exists (n : Z) (u : Run), In (Rule_PRun u) (ctx_rules cx) /\ P n u /\ forall s, In s (run_srcs (ctx_decls cx) u) -> src_true cx s = true.
Proof.
  intros cx ans P Horig Hu. destruct (cover_truth ans (tv cx) Hu) as [r [Hr Hl]]. destruct (Horig r Hr) as [n [u [Hu' [Er Hp]]]]. exists n, u. split; [exact Hu'|]. split; [exact Hp|].
  intros s Hs.
  assert (Hin : In s (all_srcs cx)).
  { unfold all_srcs. apply in_flat_map. exists (Rule_PRun u). split; [exact Hu'|exact Hs]. }
  specialize (Hl (src_lit s)). rewrite Er in Hl. unfold info_of in Hl. rewrite info_lits in Hl. specialize (Hl (in_map _ _ _ Hs)).
  rewrite (tv_spec cx s Hin) in Hl. destruct (src_true cx s), (lit_positive (src_lit s)); simpl in Hl; first [reflexivity|discriminate Hl].
Qed.
Print Assumptions answers_cases.

(* ------------------------------------------------------------------------------------------------ a rule whose literals are all true holds *)
Lemma forallb_id_map2 : forall {A} (f : A -> bool) ys, forallb (fun x => x) (List.map f ys) = forallb f ys.
Proof. intros A f ys. induction ys as [|y ys IH]; simpl; [reflexivity|]. rewrite IH. reflexivity. Qed.

Lemma and_fold_parts : forall cx x, hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.and a b) true (List.map (fun p => partHolds cx p) (condParts (Cond_CAnd x))) = forallb (fun p => partHolds cx p) (condParts (Cond_CAnd x)).
Proof. intros cx x. exact (all_b_map _ _). Qed.

(* a condition of the form the check decides holds where each of its literals is true (condHolds_srcs is the other way) *)
Lemma cnd_holds_of_srcs : forall cx k, cndCanon k = true -> (forall s, In s (cndSrcs k) -> src_true cx s = true) -> cndHolds cx k = true.
Proof.
  intros cx [u|c] Hc H; [reflexivity|]. unfold cndCanon in Hc. cbn in Hc. unfold cndHolds. cbn [cndHolds]. destruct c as [p|x|x].
  - cbn in H. specialize (H _ (or_introl eq_refl)). cbn in H. unfold condHolds. rewrite partHolds_src. exact H.
  - unfold condHolds. cbv beta iota. unfold hydra.core.lib.lists.map. rewrite and_fold_parts. apply forallb_forall. intros p Hp.
    rewrite partHolds_src. apply H. cbn [cndSrcs condSrcs]. apply in_map_iff. exists p. split; [reflexivity|exact Hp].
  - discriminate Hc.
Qed.
