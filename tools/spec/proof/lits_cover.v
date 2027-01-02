(* lits_cover.v: the other half of lits.v (unit `spec-first: what each rule form means, the two theorems, and List checked, in Rocq`, step 4a/5).
   lits.v says that two literals of one atom with opposite signs are not both true. Here: they are not both false (src_cover), and what a rule of one
   literal, or of a condition whose literals are all true, says of a call. answers_cases.v builds on them: where an action's answer rules cover every way
   of giving their atoms yes or no, one of them is in force. (Until the unit `spec-first: an action with three answers or more is shown covered, case by
   case` this file held `lits_cover`, the rule for two answer rules that are each other's denial; the cover by cases takes it in.) Written by hand, once. *)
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
  destruct s1 as [m|r ref p|n p]; destruct s2 as [m'|r' ref' p'|n' p''].
  - destruct m as [[v op v2]|y]; destruct m' as [[w op' w2]|y'].
    + cbn [src_lit] in A, P. destruct (cmp_atom_inj cx _ _ _ _ _ _ A) as [Hn [E3 E4]].
      rewrite !litOfCmp_cmp in P. cbn [lit_positive] in P. cbn [src_true cmpHolds cmpOfArgs_val cmpOfArgs_op cmpOfArgs_val2].
      destruct op as [u|u|u|u|u|u]; destruct op' as [u'|u'|u'|u'|u'|u']; simpl in Hn, P; try (exfalso; apply P; reflexivity); try discriminate Hn;
        (rewrite E3, E4; unfold hydra.core.lib.logic.not;
         match goal with |- context [sameOp ?a ?b ?d] => destruct (sameOp a b d) | |- context [exceedsOp ?a ?b ?d] => destruct (exceedsOp a b d) | |- context [precedesOp ?a ?b ?d] => destruct (precedesOp a b d) end; simpl; auto).
    (* a comparison no run gives a meaning yet has the sign true, so of two literals of one atom and opposite signs neither is one of them *)
    + cbn [src_lit lit_atom lit_positive] in A, P. rewrite litOfCmp_cmp, ?litOfCmp_lat in A, P. cbn [lit_atom lit_positive] in A, P.
      destruct op; simpl in A, P; first [exfalso; apply P; reflexivity | discriminate A].
    + cbn [src_lit lit_atom lit_positive] in A, P. rewrite litOfCmp_cmp, ?litOfCmp_lat in A, P. cbn [lit_atom lit_positive] in A, P.
      destruct op'; simpl in A, P; first [exfalso; apply P; reflexivity | discriminate A | symmetry in A; discriminate A].
    + cbn [src_lit lit_positive] in P. rewrite ?litOfCmp_lat in P. cbn [lit_positive] in P. exfalso. apply P. reflexivity.
  - destruct m as [[v op v2]|y]; [| cbn [src_lit lit_atom] in A; rewrite litOfCmp_lat in A; cbn [lit_atom] in A; discriminate A].
    cbn [src_lit lit_atom] in A. rewrite litOfCmp_cmp in A. cbn [lit_atom] in A. destruct op; simpl in A; discriminate A.
  - destruct m as [[v op v2]|y]; [| cbn [src_lit lit_atom] in A; rewrite litOfCmp_lat in A; cbn [lit_atom] in A; discriminate A].
    cbn [src_lit lit_atom] in A. rewrite litOfCmp_cmp in A. cbn [lit_atom] in A. destruct op; simpl in A; discriminate A.
  - destruct m' as [[v op v2]|y]; [| cbn [src_lit lit_atom] in A; rewrite litOfCmp_lat in A; cbn [lit_atom] in A; discriminate A].
    cbn [src_lit lit_atom] in A. rewrite litOfCmp_cmp in A. cbn [lit_atom] in A. destruct op; simpl in A; discriminate A.
  - cbn [src_lit lit_atom lit_positive] in A, P. injection A as E1 E2. subst r'.
    assert (Ee : existsFor cx r ref = existsFor cx r ref').
    { unfold existsFor, refOperand. rewrite E2. reflexivity. }
    simpl. rewrite <- Ee. destruct (existsFor cx r ref), p, p'; simpl in P |- *; auto; exfalso; apply P; reflexivity.
  - cbn [src_lit lit_atom] in A. discriminate A.
  - destruct m' as [[v op v2]|y]; [| cbn [src_lit lit_atom] in A; rewrite litOfCmp_lat in A; cbn [lit_atom] in A; discriminate A].
    cbn [src_lit lit_atom] in A. rewrite litOfCmp_cmp in A. cbn [lit_atom] in A. destruct op; simpl in A; discriminate A.
  - cbn [src_lit lit_atom] in A. discriminate A.
  - cbn [src_lit lit_atom lit_positive] in A, P. injection A as E1. subst n'.
    simpl. destruct (nameHolds cx n), p, p''; simpl in P |- *; auto; exfalso; apply P; reflexivity.
Qed.

(* a condition of one literal holds where its literal is true *)
Lemma condHolds_single : forall cx c s, condSrcs c = [s] -> condHolds cx c = src_true cx s.
Proof.
  intros cx c s H. destruct c as [p|x|x]; unfold condSrcs in H; cbv beta iota in H.
  - rewrite condParts_one in H. simpl in H. injection H as <-. exact (partHolds_src cx p).
  - rewrite condParts_and in H. destruct (cAndArgs_prta x) as [|y ys] eqn:Ec; simpl in H; [|discriminate H]. injection H as <-.
    unfold condHolds. cbv beta iota. unfold hydra.core.lib.lists.map. rewrite condParts_and, Ec. simpl. unfold hydra.core.lib.lists.foldl. simpl.
    unfold hydra.core.lib.logic.and. exact (partHolds_src cx _).
  - discriminate.
Qed.

Definition is_refuse (u : Run) : bool := match u with Run_RDo x => match rDoArgs_eff x with Eff_ERefuse _ => true | _ => false end end.

Lemma cnd_single : forall cx k s, cndSrcs k = [s] -> cndHolds cx k = src_true cx s.
Proof. intros cx [u|c] s H; [discriminate H|]. exact (condHolds_single cx c s H). Qed.

(* a rule with no literal of its own, whose condition is of the form the check decides, holds by its condition *)
Lemma cnd_empty : forall cx k, cndSrcs k = [] -> cndCanon k = true -> cndHolds cx k = true.
Proof.
  intros cx [u|c] H Hc; [reflexivity|]. exfalso. unfold cndCanon in Hc. cbn in Hc. destruct c as [p|y|y]; simpl in Hc; try discriminate Hc.
  - unfold cndSrcs, condSrcs in H. cbv beta iota in H. rewrite condParts_one in H. discriminate H.
  - unfold cndSrcs, condSrcs in H. cbv beta iota in H. rewrite condParts_and in H. discriminate H.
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
