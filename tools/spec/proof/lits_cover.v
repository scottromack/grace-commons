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
Lemma src_cover : forall cx s1 s2, src_ok s1 = true -> src_ok s2 = true ->
  lit_atom (src_lit s1) = lit_atom (src_lit s2) -> lit_positive (src_lit s1) <> lit_positive (src_lit s2) ->
  src_true cx s1 = true \/ src_true cx s2 = true.
Proof.
  intros cx s1 s2 O1 O2 A P.
  destruct s1 as [m|r ref p]; destruct s2 as [m'|r' ref' p'].
  - destruct m as [[v op v2]]; destruct m' as [[w op' w2]]. simpl in O1, O2. apply andb_prop in O1, O2. destruct O1 as [O1a O1b], O2 as [O2a O2b].
    pose proof O1a as N1. pose proof O2a as N2. unfold val_ok in N1, N2. apply andb_prop in N1, N2. destruct N1 as [N1 _], N2 as [N2 _].
    cbn [src_lit] in A, P. rewrite !litOfCmp_cmp in A, P. cbn [lit_atom lit_positive] in A, P. cbn [src_true cmpHolds cmpOfArgs_val cmpOfArgs_op cmpOfArgs_val2].
    destruct op as [u|u|u|u]; destruct op' as [u'|u'|u'|u']; simpl in A, P; try (exfalso; apply P; reflexivity); try discriminate A;
      (peel A; destruct (split_space _ _ _ _ N1 N2 A) as [E1 E2];
       assert (E3 : operandOf cx v = operandOf cx w) by (apply showVal_operand; auto);
       assert (E4 : operandOf cx v2 = operandOf cx w2) by (apply showVal_operand; auto; apply app_cancel in E2; rewrite E2; reflexivity);
       rewrite E3, E4; unfold hydra.core.lib.logic.not;
       match goal with |- context [sameOp ?a ?b ?d] => destruct (sameOp a b d) | |- context [exceedsOp ?a ?b ?d] => destruct (exceedsOp a b d) end; simpl; auto).
  - destruct m as [[v op v2]]. cbn [src_lit lit_atom] in A. rewrite litOfCmp_cmp in A. cbn [lit_atom] in A. unfold hydra.core.lib.lists.cons_ in A. rewrite concat4 in A. destruct op; simpl in A; discriminate A.
  - destruct m' as [[v op v2]]. cbn [src_lit lit_atom] in A. rewrite litOfCmp_cmp in A. cbn [lit_atom] in A. unfold hydra.core.lib.lists.cons_ in A. rewrite concat4 in A. destruct op; simpl in A; discriminate A.
  - cbn [src_lit lit_atom lit_positive] in A, P. unfold hydra.core.lib.lists.cons_ in A. rewrite !concat4 in A. simpl in O1, O2.
    apply app_cancel in A. destruct (split_space _ _ _ _ O1 O2 A) as [E1 E2]. subst r'.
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

Definition is_refuse (u : Run) : bool := match u with Run_RRefuse _ => true | _ => false end.

(* a rule of one literal that is not a refusal is in force where that literal is true *)
Lemma rule_holds_single : forall sp h st c cx n u s, read_call sp h st c = Some cx -> on_action cx (run_act u) = true -> is_refuse u = false -> rInfo_canon (info_of cx n u) = true ->
  run_srcs (ctx_decls cx) u = [s] -> rule_holds cx u = src_true cx s.
Proof.
  intros sp h st c cx n u s Hr Ha Hn Hc Hs. pose proof (on_action_eq cx _ Ha) as Ea. simpl in Ea.
  assert (Hex : forall r, src_true cx (ex_src (ctx_decls cx) (actDecl_name (ctx_act cx)) r) = names_one cx r).
  { intros r. unfold ex_src. simpl. rewrite (names_one_ex sp h st c cx r Hr). destruct (existsFor cx r (Ref_RBare (keyOf (ctx_decls cx) (actDecl_name (ctx_act cx)) r))); reflexivity. }
  destruct u as [x|x|x|x|x|x|x|a|x]; unfold info_of in Hc; simpl in Hs, Ea, Hc; try discriminate Hn; try discriminate Hs.
  - simpl. apply condHolds_single. exact Hs.
  - injection Hs as <-. rewrite Ea. simpl. symmetry. apply Hex.
  - destruct (rReplaceIfArgs_cond x) as [m|y|y|y|y]; simpl in Hs, Hc; try discriminate Hc; try discriminate Hs.
    destruct (cAndArgs_conj y); discriminate.
  - injection Hs as <-. rewrite Ea. simpl. symmetry. apply Hex.
  - simpl. apply condHolds_single. exact Hs.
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
Theorem lits_cover : forall sp h st c cx, lowered_lits sp = true -> read_call sp h st c = Some cx ->
  forall n1 u1 n2 u2, In (Rule_PRun u1) (ctx_rules cx) -> In (Rule_PRun u2) (ctx_rules cx) ->
    on_action cx (run_act u1) = true -> on_action cx (run_act u2) = true -> is_refuse u1 = false -> is_refuse u2 = false ->
    rInfo_canon (info_of cx n1 u1) = true -> rInfo_canon (info_of cx n2 u2) = true ->
    complement (rInfo_lits (info_of cx n1 u1)) (rInfo_lits (info_of cx n2 u2)) = true ->
    rule_holds cx u1 = true \/ rule_holds cx u2 = true.
Proof.
  intros sp h st c cx Low Hr n1 u1 n2 u2 In1 In2 A1 A2 R1 R2 C1 C2 Cm.
  destruct (read_call_facts sp h st c cx Hr) as [Hd [Hru _]].
  unfold info_of in Cm. rewrite !info_lits in Cm.
  destruct (complement_single _ _ Cm) as [x [y [Ex [Ey Hx]]]].
  destruct (run_srcs (ctx_decls cx) u1) as [|s1 [|s1' r1]] eqn:Es1; simpl in Ex; try discriminate.
  destruct (run_srcs (ctx_decls cx) u2) as [|s2 [|s2' r2]] eqn:Es2; simpl in Ey; try discriminate.
  injection Ex as <-. injection Ey as <-.
  destruct (exclusive_find _ _ Hx) as [x [y [Hx' [Hy' [Ea Ep]]]]]. simpl in Hx', Hy'. destruct Hx' as [<-|[]]. destruct Hy' as [<-|[]].
  unfold lowered_lits in Low. rewrite Hru in In1, In2. rewrite forallb_forall in Low.
  assert (O1 : src_ok s1 = true) by (pose proof (Low _ In1) as L; rewrite <- Hd, Es1 in L; simpl in L; rewrite andb_true_r in L; exact L).
  assert (O2 : src_ok s2 = true) by (pose proof (Low _ In2) as L; rewrite <- Hd, Es2 in L; simpl in L; rewrite andb_true_r in L; exact L).
  rewrite (rule_holds_single sp h st c cx n1 u1 s1 Hr A1 R1 C1 Es1), (rule_holds_single sp h st c cx n2 u2 s2 Hr A2 R2 C2 Es2).
  exact (src_cover cx s1 s2 O1 O2 Ea Ep).
Qed.
Print Assumptions lits_cover.
