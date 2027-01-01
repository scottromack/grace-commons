(* lits_cover.v: the other half of lits.v (unit `spec-first: what each rule form means, the two theorems, and List checked, in Rocq`, step 4a/5).
   lits.v says that two literals of one atom with opposite signs are not both true. Here: they are not both false. Where the check finds two
   canonical rules of an action whose literal lists are each one literal and denials of one another (its `complement`), one of the two rules is
   in force on every call. A refusal is left out: a refusal's condition is held only where no input it reads is bad (`condHeld`), so two
   refusals that are each other's complement are both silent on a bad input. Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Strings.Ascii Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
From Stdlib Require Import micromega.Lia.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data meaning_i reading iface lits.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* two literals of one atom and opposite signs: one of them is true *)
Lemma src_cover : forall cx s1 s2,
  lit_atom (src_lit s1) = lit_atom (src_lit s2) -> lit_positive (src_lit s1) <> lit_positive (src_lit s2) ->
  src_true cx s1 = true \/ src_true cx s2 = true.
Proof.
  intros cx s1 s2 A P.
  destruct s1 as [m|r ref p]; destruct s2 as [m'|r' ref' p'].
  - destruct m as [[v op v2]|y|y]; destruct m' as [[w op' w2]|y'|y'].
    + cbn [src_lit] in A, P. destruct (cmp_atom_inj cx _ _ _ _ _ _ A) as [Hn [E3 E4]].
      rewrite !litOfCmp_cmp in P. cbn [lit_positive] in P. cbn [src_true cmpHolds cmpOfArgs_val cmpOfArgs_op cmpOfArgs_val2].
      destruct op as [u|u|u|u|u|u]; destruct op' as [u'|u'|u'|u'|u'|u']; simpl in Hn, P; try (exfalso; apply P; reflexivity); try discriminate Hn;
        (rewrite E3, E4; unfold hydra.core.lib.logic.not;
         match goal with |- context [sameOp ?a ?b ?d] => destruct (sameOp a b d) | |- context [exceedsOp ?a ?b ?d] => destruct (exceedsOp a b d) end; simpl; auto).
    (* a comparison no run gives a meaning yet has the sign true, so of two literals of one atom and opposite signs neither is one of them *)
    + cbn [src_lit lit_atom lit_positive] in A, P. rewrite litOfCmp_cmp, ?litOfCmp_mal, ?litOfCmp_nmal in A, P. cbn [lit_atom lit_positive] in A, P.
      destruct op; simpl in A, P; first [exfalso; apply P; reflexivity | discriminate A].
    + cbn [src_lit lit_atom lit_positive] in A, P. rewrite litOfCmp_cmp, ?litOfCmp_mal, ?litOfCmp_nmal in A, P. cbn [lit_atom lit_positive] in A, P.
      destruct op; simpl in A, P; first [exfalso; apply P; reflexivity | discriminate A].
    + cbn [src_lit lit_atom lit_positive] in A, P. rewrite litOfCmp_cmp, ?litOfCmp_mal, ?litOfCmp_nmal in A, P. cbn [lit_atom lit_positive] in A, P.
      destruct op'; simpl in A, P; first [exfalso; apply P; reflexivity | discriminate A | symmetry in A; discriminate A].
    + cbn [src_lit lit_positive] in P. rewrite ?litOfCmp_mal, ?litOfCmp_nmal in P. cbn [lit_positive] in P. exfalso. apply P. reflexivity.
    + cbn [src_lit lit_positive] in P. rewrite ?litOfCmp_mal, ?litOfCmp_nmal in P. cbn [lit_positive] in P. exfalso. apply P. reflexivity.
    + cbn [src_lit lit_atom lit_positive] in A, P. rewrite litOfCmp_cmp, ?litOfCmp_mal, ?litOfCmp_nmal in A, P. cbn [lit_atom lit_positive] in A, P.
      destruct op'; simpl in A, P; first [exfalso; apply P; reflexivity | discriminate A | symmetry in A; discriminate A].
    + cbn [src_lit lit_positive] in P. rewrite ?litOfCmp_mal, ?litOfCmp_nmal in P. cbn [lit_positive] in P. exfalso. apply P. reflexivity.
    + cbn [src_lit lit_positive] in P. rewrite ?litOfCmp_mal, ?litOfCmp_nmal in P. cbn [lit_positive] in P. exfalso. apply P. reflexivity.
  - destruct m as [[v op v2]|y|y]; [| cbn [src_lit lit_atom] in A; rewrite litOfCmp_mal in A; cbn [lit_atom] in A; discriminate A | cbn [src_lit lit_atom] in A; rewrite litOfCmp_nmal in A; cbn [lit_atom] in A; discriminate A].
    cbn [src_lit lit_atom] in A. rewrite litOfCmp_cmp in A. cbn [lit_atom] in A. destruct op; simpl in A; discriminate A.
  - destruct m' as [[v op v2]|y|y]; [| cbn [src_lit lit_atom] in A; rewrite litOfCmp_mal in A; cbn [lit_atom] in A; discriminate A | cbn [src_lit lit_atom] in A; rewrite litOfCmp_nmal in A; cbn [lit_atom] in A; discriminate A].
    cbn [src_lit lit_atom] in A. rewrite litOfCmp_cmp in A. cbn [lit_atom] in A. destruct op; simpl in A; discriminate A.
  - cbn [src_lit lit_atom lit_positive] in A, P. injection A as E1 E2. subst r'.
    assert (Ee : existsFor cx r ref = existsFor cx r ref').
    { unfold existsFor, refOperand. rewrite E2. reflexivity. }
    simpl. rewrite <- Ee. destruct (existsFor cx r ref), p, p'; simpl in P |- *; auto; exfalso; apply P; reflexivity.
Qed.

(* a condition of one literal holds where its literal is true *)
Lemma condHolds_single : forall cx c s, condSrcs c = [s] -> condHolds cx c = src_true cx s.
Proof.
  intros cx c s H. destruct c as [m|x|x|x|x]; simpl in H.
  - injection H as <-. reflexivity.
  - destruct (cAndArgs_conj x) as [|y ys] eqn:Ec; simpl in H; [|discriminate]. injection H as <-.
    unfold condHolds. simpl. rewrite Ec. unfold hydra.core.lib.logic.and. simpl. apply andb_true_r.
  - discriminate.
  - injection H as <-. unfold condHolds. simpl. destruct (existsFor cx (cExistsArgs_r x) (cExistsArgs_ref x)); reflexivity.
  - injection H as <-. unfold condHolds. simpl. unfold hydra.core.lib.logic.not. destruct (existsFor cx (cNoExistsArgs_r x) (cNoExistsArgs_ref x)); reflexivity.
Qed.

Definition is_refuse (u : Run) : bool := match u with Run_RDo x => match rDoArgs_eff x with Eff_ERefuse _ => true | _ => false end end.

Lemma cnd_single : forall cx k s, cndSrcs k = [s] -> cndHolds cx k = src_true cx s.
Proof. intros cx [u|c] s H; [discriminate H|]. exact (condHolds_single cx c s H). Qed.

(* a rule with no literal of its own, whose condition is of the form the check decides, holds by its condition *)
Lemma cnd_empty : forall cx k, cndSrcs k = [] -> cndCanon k = true -> cndHolds cx k = true.
Proof.
  intros cx [u|c] H Hc; [reflexivity|]. exfalso. unfold cndCanon in Hc. cbn in Hc. destruct c as [m|y|y|y|y]; simpl in H, Hc; try discriminate H; try discriminate Hc.
Qed.

(* a rule of one literal that is not a refusal is in force where that literal is true *)
Lemma rule_holds_single : forall sp h st c cx n u s, read_call sp h st c = Some cx -> on_action cx (run_act u) = true -> is_refuse u = false -> rInfo_canon (info_of cx n u) = true ->
  run_srcs (ctx_decls cx) u = [s] -> rule_holds cx u = src_true cx s.
Proof.
  intros sp h st c cx n u s Hr Ha Hn Hc Hs. pose proof (on_action_eq cx _ Ha) as Ea. simpl in Ea.
  assert (Hex : forall r, src_true cx (ex_src (ctx_decls cx) (actDecl_name (ctx_act cx)) r) = names_one cx r).
  { intros r. unfold ex_src. simpl. rewrite (names_one_ex sp h st c cx r Hr). destruct (existsFor cx r (Ref_RBare (keyOf (ctx_decls cx) (actDecl_name (ctx_act cx)) r))); reflexivity. }
  assert (Hrep : forall k r, (cndSrcs k ++ [ex_src (ctx_decls cx) (actDecl_name (ctx_act cx)) r])%list = [s] -> cndCanon k = true ->
                  (cndHolds cx k && names_one cx r)%bool = src_true cx s).
  { intros k r H1 H2. destruct (cndSrcs k) as [|s1 l] eqn:Ek; simpl in H1.
    - injection H1 as <-. rewrite (cnd_empty cx k Ek H2). simpl. symmetry. apply Hex.
    - destruct l; discriminate H1. }
  destruct u as [x]. unfold info_of, runInfo in Hc. unfold run_srcs in Hs. unfold is_refuse in Hn. unfold rule_holds. simpl in Ea.
  destruct (rDoArgs_eff x) as [w|p|y|r|w]; try discriminate Hn.
  - simpl in Hs, Hc. rewrite app_nil_r in Hs. apply cnd_single. exact Hs.
  - destruct y as [v r f sr]. destruct v as [v|v]; simpl in Hs, Hc.
    + rewrite app_nil_r in Hs. apply cnd_single. exact Hs.
    + rewrite Ea in Hs. exact (Hrep (rDoArgs_cnd x) r Hs Hc).
  - simpl in Hs, Hc. rewrite Ea in Hs. exact (Hrep (rDoArgs_cnd x) r Hs Hc).
  - simpl in Hs, Hc. rewrite app_nil_r in Hs. apply cnd_single. exact Hs.
Qed.

Lemma complement_single : forall a b, complement a b = true ->
  exists x y, a = [x] /\ b = [y] /\ exclusive a b = true.
Proof.
  intros a b H. unfold complement in H. unfold hydra.core.lib.logic.and in H. apply andb_prop in H. destruct H as [H Hx].
  apply andb_prop in H. destruct H as [Ha Hb]. rewrite eqZ_spec in Ha, Hb. apply Z.eqb_eq in Ha, Hb.
  unfold hydra.core.lib.lists.length in Ha, Hb.
  destruct a as [|x [|x' a']]; simpl in Ha; try lia. destruct b as [|y [|y' b']]; simpl in Hb; try lia.
  exists x, y. auto.
Qed.

(* THE LITERALS' OTHER HALF: of two canonical rules of the call's action, neither a refusal, whose literals are one each and each other's denial,
   one is in force *)
Theorem lits_cover : forall sp h st c cx, read_call sp h st c = Some cx ->
  forall n1 u1 n2 u2, In (Rule_PRun u1) (ctx_rules cx) -> In (Rule_PRun u2) (ctx_rules cx) ->
    on_action cx (run_act u1) = true -> on_action cx (run_act u2) = true -> is_refuse u1 = false -> is_refuse u2 = false ->
    rInfo_canon (info_of cx n1 u1) = true -> rInfo_canon (info_of cx n2 u2) = true ->
    complement (rInfo_lits (info_of cx n1 u1)) (rInfo_lits (info_of cx n2 u2)) = true ->
    rule_holds cx u1 = true \/ rule_holds cx u2 = true.
Proof.
  intros sp h st c cx Hr n1 u1 n2 u2 In1 In2 A1 A2 R1 R2 C1 C2 Cm.
  destruct (read_call_facts sp h st c cx Hr) as [Hd [Hru _]].
  unfold info_of in Cm. rewrite !info_lits in Cm.
  destruct (complement_single _ _ Cm) as [x [y [Ex [Ey Hx]]]].
  destruct (run_srcs (ctx_decls cx) u1) as [|s1 [|s1' r1]] eqn:Es1; simpl in Ex; try discriminate.
  destruct (run_srcs (ctx_decls cx) u2) as [|s2 [|s2' r2]] eqn:Es2; simpl in Ey; try discriminate.
  injection Ex as <-. injection Ey as <-.
  destruct (exclusive_find _ _ Hx) as [x [y [Hx' [Hy' [Ea Ep]]]]]. simpl in Hx', Hy'. destruct Hx' as [<-|[]]. destruct Hy' as [<-|[]].
  rewrite (rule_holds_single sp h st c cx n1 u1 s1 Hr A1 R1 C1 Es1), (rule_holds_single sp h st c cx n2 u2 s2 Hr A2 R2 C2 Es2).
  exact (src_cover cx s1 s2 Ea Ep).
Qed.
Print Assumptions lits_cover.
