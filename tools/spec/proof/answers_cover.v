(* answers_cover.v: the check gives an answer that holds (unit `spec-first: what each rule form means, the two theorems, and List checked, in
   Rocq`, step 4a/5). answers_link.v said two answer rules that both hold give one answer. Here: where the check finds no problem of an action,
   at least one of its answer rules holds on every call to it. The check's points leave, of the action's answer rules, one with no condition at
   all (answer-missing, answer-not-total, not-canonical), or two canonical ones that are each other's complement (answer-twice, answer-uncovered),
   and lits_cover.v says one of two complements is in force. That makes `keeps_answers_only` a lemma and not a premise (answers_complete_cover).
   Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
From Stdlib Require Import micromega.Lia Sorting.Sorted.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data meaning_i reading answers iface lits lits_cover answers_link.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ------------------------------------------------------------------------------------------------ the check's rules are in the order of their places *)
Definition at_lt (a b : RInfo) : Prop := rInfo_at_ a < rInfo_at_ b.

Definition one_at (g : Z -> Rule -> list RInfo) : Prop := forall n r, g n r = [] \/ exists i, g n r = [i] /\ rInfo_at_ i = n.

Lemma flat_zip_at : forall (g : Z -> Rule -> list RInfo), one_at g ->
  forall xs ys i, In i (flat_map (fun x => x) (hydra.core.lib.lists.zipWith g xs ys)) -> In (rInfo_at_ i) xs.
Proof.
  intros g Hg. induction xs as [|x xs IH]; intros ys i H; destruct ys as [|y ys]; simpl in H; try contradiction.
  apply in_app_or in H. destruct H as [H|H].
  - left. destruct (Hg x y) as [E|[j [E Ej]]]; rewrite E in H; simpl in H; [contradiction|]. destruct H as [<-|[]]. symmetry. exact Ej.
  - right. exact (IH _ _ H).
Qed.

Lemma flat_zip_sorted : forall (g : Z -> Rule -> list RInfo), one_at g ->
  forall xs ys, StronglySorted Z.lt xs -> StronglySorted at_lt (flat_map (fun x => x) (hydra.core.lib.lists.zipWith g xs ys)).
Proof.
  intros g Hg. induction xs as [|x xs IH]; intros ys Hs; destruct ys as [|y ys]; simpl; try constructor.
  inversion Hs as [|? ? Hs' Hf]. subst.
  destruct (Hg x y) as [E|[j [E Ej]]]; rewrite E; simpl.
  - exact (IH ys Hs').
  - constructor; [exact (IH ys Hs')|]. apply Forall_forall. intros k Hk. unfold at_lt. rewrite Ej.
    pose proof (flat_zip_at g Hg xs ys k Hk) as Hin. rewrite Forall_forall in Hf. exact (Hf _ Hin).
Qed.

Lemma infos_sorted : forall ds rs, StronglySorted at_lt (infosOf ds rs).
Proof.
  intros ds rs. unfold infosOf, hydra.core.lib.lists.bind.
  apply flat_zip_sorted; [|apply indices_sorted].
  intros n r. destruct r as [u|u|u|u|u]; try (left; reflexivity). right. exists (runInfo ds n u). split; [reflexivity|].
  exact (proj1 (runInfo_fields ds n u)).
Qed.

Lemma sorted_filter : forall {A} (R : A -> A -> Prop) (p : A -> bool) l, StronglySorted R l -> StronglySorted R (List.filter p l).
Proof.
  intros A R p l. induction l as [|a l IH]; intros H; simpl; [constructor|]. inversion H as [|? ? Hl Hf]. subst.
  destruct (p a); [|exact (IH Hl)]. constructor; [exact (IH Hl)|]. apply Forall_forall. intros b Hb. apply filter_In in Hb. rewrite Forall_forall in Hf. exact (Hf _ (proj1 Hb)).
Qed.

(* ------------------------------------------------------------------------------------------------ `exclusive` is symmetric *)
Lemma exclusive_intro : forall a b x y, In x a -> In y b -> lit_atom x = lit_atom y -> lit_positive x <> lit_positive y -> exclusive a b = true.
Proof.
  intros a b x y Hx Hy Ea Ep. unfold exclusive. unfold hydra.core.lib.lists.foldl, hydra.core.lib.lists.map. rewrite fold_or. simpl.
  apply existsb_exists. exists (hydra.core.lib.lists.foldl (fun a2 b2 : bool => hydra.core.lib.logic.or a2 b2) false
     (hydra.core.lib.lists.map (fun y0 : Lit => hydra.core.lib.logic.and (eqWords (lit_atom x) (lit_atom y0))
        (hydra.core.lib.logic.or (hydra.core.lib.logic.and (lit_positive x) (hydra.core.lib.logic.not (lit_positive y0)))
           (hydra.core.lib.logic.and (hydra.core.lib.logic.not (lit_positive x)) (lit_positive y0)))) b)).
  split; [apply in_map_iff; exists x; split; [reflexivity|exact Hx]|].
  unfold hydra.core.lib.lists.foldl, hydra.core.lib.lists.map. rewrite fold_or. simpl. apply existsb_exists.
  exists (hydra.core.lib.logic.and (eqWords (lit_atom x) (lit_atom y))
        (hydra.core.lib.logic.or (hydra.core.lib.logic.and (lit_positive x) (hydra.core.lib.logic.not (lit_positive y)))
           (hydra.core.lib.logic.and (hydra.core.lib.logic.not (lit_positive x)) (lit_positive y)))).
  split; [apply in_map_iff; exists y; split; [reflexivity|exact Hy]|].
  unfold hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not. rewrite Ea, eqWords_refl.
  destruct (lit_positive x), (lit_positive y); simpl; auto; exfalso; apply Ep; reflexivity.
Qed.

Lemma exclusive_sym : forall a b, exclusive a b = true -> exclusive b a = true.
Proof.
  intros a b H. destruct (exclusive_find _ _ H) as [x [y [Hx [Hy [Ea Ep]]]]].
  exact (exclusive_intro b a y x Hy Hx (eq_sym Ea) (fun E => Ep (eq_sym E))).
Qed.

(* ------------------------------------------------------------------------------------------------ list facts *)
Lemma sorted_tri : forall {A} (R : A -> A -> Prop) l, StronglySorted R l -> forall a b, In a l -> In b l -> a = b \/ R a b \/ R b a.
Proof.
  intros A R l. induction l as [|x l IH]; intros Hs a b Ha Hb; [destruct Ha|]. inversion Hs as [|? ? Hl Hf]. subst. rewrite Forall_forall in Hf.
  destruct Ha as [<-|Ha]; destruct Hb as [<-|Hb].
  - left. reflexivity.
  - right. left. exact (Hf _ Hb).
  - right. right. exact (Hf _ Ha).
  - exact (IH Hl a b Ha Hb).
Qed.

Lemma foldl_and_map : forall {A} (f : A -> bool) xs,
  hydra.core.lib.lists.foldl (fun a b : bool => hydra.core.lib.logic.and a b) true (hydra.core.lib.lists.map f xs) = forallb f xs.
Proof. intros A f xs. exact (all_b_map f xs). Qed.

Lemma forallb_id_map : forall {A} (f : A -> bool) ys, forallb (fun x => x) (List.map f ys) = forallb f ys.
Proof. intros A f ys. induction ys as [|y ys IH]; simpl; [reflexivity|]. rewrite IH. reflexivity. Qed.

Lemma forallb_bind : forall {A B} (g : A -> B -> bool) xs ys,
  hydra.core.lib.lists.foldl (fun a b : bool => hydra.core.lib.logic.and a b) true
    (hydra.core.lib.lists.bind xs (fun a => hydra.core.lib.lists.map (fun b => g a b) ys)) = forallb (fun a => forallb (g a) ys) xs.
Proof.
  intros A B g xs ys. change (hydra.core.lib.lists.foldl _ _ _) with (all_b (hydra.core.lib.lists.bind xs (fun a => hydra.core.lib.lists.map (fun b => g a b) ys))).
  rewrite all_b_forallb. unfold hydra.core.lib.lists.bind, hydra.core.lib.lists.map. induction xs as [|x xs IH]; simpl; [reflexivity|].
  rewrite forallb_app, IH, forallb_id_map. reflexivity.
Qed.

Lemma length_cons2 : forall {A} (a b : A) l, hydra.core.lib.lists.length (a :: b :: l) = 2 + Z.of_nat (List.length l).
Proof. intros. unfold hydra.core.lib.lists.length. cbn [List.length]. rewrite !Nat2Z.inj_succ. lia. Qed.

(* ------------------------------------------------------------------------------------------------ what a check with no answer problem says of an action's answer rules *)
Definition ans_of (act : string) (infos : list RInfo) : list RInfo :=
  hydra.core.lib.lists.filter (fun r : RInfo => hydra.core.lib.logic.and (eqStr (rInfo_action r) act) (eqStr (rInfo_kind r) "answer")) infos.

(* with the answer rules in the order of their places: there is one, and it holds without a condition; or there are two, canonical, and each the
   denial of the other *)
Lemma answers_shape : forall act infos, answerPoints act infos = [] -> StronglySorted at_lt infos ->
  (exists r, ans_of act infos = [r] /\ rInfo_canon r = true /\ rInfo_lits r = []) \/
  (exists r0 r1, ans_of act infos = [r0; r1] /\ rInfo_canon r0 = true /\ rInfo_canon r1 = true /\ complement (rInfo_lits r0) (rInfo_lits r1) = true).
Proof.
  intros act infos H Hs.
  assert (Hs' : StronglySorted at_lt (ans_of act infos)) by (unfold ans_of, hydra.core.lib.lists.filter; apply sorted_filter; exact Hs).
  unfold answerPoints in H. cbv zeta in H. fold (ans_of act infos) in H.
  revert H Hs'. generalize (ans_of act infos) as ans. intros ans H Hs'. clear Hs infos.
  unfold hydra.core.lib.lists.concat2 in H.
  apply app_eq_nil in H. destruct H as [Hm H]. apply app_eq_nil in H. destruct H as [Hhd H]. apply app_eq_nil in H. destruct H as [Htw H].
  apply app_eq_nil in H. destruct H as [Hnc Hfin].
  destruct ans as [|r0 [|r1 rest]].
  - exfalso. unfold hydra.core.lib.logic.ifElse in Hm. rewrite eqZ_spec in Hm. simpl in Hm. discriminate Hm.
  - left. exists r0. split; [reflexivity|].
    simpl in Hhd. unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.not in Hhd. cbv beta in Hhd.
    revert Hhd. destruct (rInfo_canon r0) eqn:Ec; intros Hhd; [|simpl in Hhd; unfold hydra.core.lib.lists.cons_ in Hhd; discriminate Hhd]. split; [reflexivity|].
    rewrite eqZ_spec in Hhd. revert Hhd. destruct (Z.eqb (hydra.core.lib.lists.length (rInfo_lits r0)) 0) eqn:El; intros Hhd;
      [|simpl in Hhd; unfold hydra.core.lib.lists.cons_ in Hhd; discriminate Hhd].
    apply Z.eqb_eq in El. unfold hydra.core.lib.lists.length in El. destruct (rInfo_lits r0) eqn:Elits; [reflexivity|simpl in El; lia].
  - right. set (ans := r0 :: r1 :: rest) in *.
    pose proof (pairs_zero _ _ _ Hnc) as Pnc. pose proof (pairs_zero _ _ _ Htw) as Ptw. cbv beta in Pnc, Ptw.
    unfold hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not in Pnc, Ptw.
    inversion Hs' as [|? ? Hl Hf]. subst. rewrite Forall_forall in Hf.
    (* two rules of the action, the first before the second, are both canonical *)
    assert (Hcan2 : forall a b, In a ans -> In b ans -> at_lt a b -> rInfo_canon a = true /\ rInfo_canon b = true).
    { intros a b Ha Hb Hab. specialize (Pnc a b Ha Hb). rewrite gtZ_spec in Pnc. unfold at_lt in Hab.
      assert (Hg : Z.gtb (rInfo_at_ b) (rInfo_at_ a) = true) by (apply Z.gtb_lt; exact Hab). rewrite Hg in Pnc. simpl in Pnc.
      destruct (rInfo_canon a), (rInfo_canon b); simpl in Pnc; try discriminate; auto. }
    assert (Hcan : forall x, In x ans -> rInfo_canon x = true).
    { intros x Hx. destruct Hx as [<-|Hx].
      - exact (proj1 (Hcan2 r0 r1 (or_introl eq_refl) (or_intror (or_introl eq_refl)) (Hf r1 (or_introl eq_refl)))).
      - exact (proj2 (Hcan2 r0 x (or_introl eq_refl) (or_intror Hx) (Hf x Hx))). }
    (* and one denies the other *)
    assert (Hexc2 : forall a b, In a ans -> In b ans -> at_lt a b -> exclusive (rInfo_lits a) (rInfo_lits b) = true).
    { intros a b Ha Hb Hab. specialize (Ptw a b Ha Hb). rewrite gtZ_spec in Ptw. unfold at_lt in Hab.
      assert (Hg : Z.gtb (rInfo_at_ b) (rInfo_at_ a) = true) by (apply Z.gtb_lt; exact Hab). rewrite Hg, (Hcan a Ha), (Hcan b Hb) in Ptw. simpl in Ptw.
      destruct (exclusive (rInfo_lits a) (rInfo_lits b)); [reflexivity|discriminate]. }
    assert (Hexc : forall a b, In a ans -> In b ans -> eqZ (rInfo_at_ a) (rInfo_at_ b) || exclusive (rInfo_lits a) (rInfo_lits b) = true).
    { intros a b Ha Hb. destruct (sorted_tri _ _ Hs' a b Ha Hb) as [->|[Hab|Hba]].
      - rewrite eqZ_spec, Z.eqb_refl. reflexivity.
      - rewrite (Hexc2 a b Ha Hb Hab). apply orb_true_r.
      - rewrite (exclusive_sym _ _ (Hexc2 b a Hb Ha Hba)). apply orb_true_r. }
    assert (Hlen : hydra.core.lib.lists.length ans = 2 + Z.of_nat (List.length rest)) by apply length_cons2.
    clear Pnc Ptw Hnc Htw Hm Hhd.
    unfold hydra.core.lib.logic.ifElse in Hfin.
    match type of Hfin with (if ?c then ?X else _) = _ =>
      assert (HC1 : c = true);
      [ rewrite foldl_and_map; unfold hydra.core.lib.logic.and, hydra.core.lib.logic.not; rewrite !eqZ_spec, Hlen;
        assert (E1 : Z.eqb (2 + Z.of_nat (List.length rest)) 1 = false) by (apply Z.eqb_neq; lia);
        assert (E0 : Z.eqb (2 + Z.of_nat (List.length rest)) 0 = false) by (apply Z.eqb_neq; lia);
        rewrite E1, E0; cbn [negb andb]; apply forallb_forall; exact Hcan
      | rewrite HC1 in Hfin ] end.
    cbv iota in Hfin. unfold hydra.core.lib.logic.ifElse in Hfin.
    match type of Hfin with (if ?c2 then _ else (if ?c3 then _ else _)) = _ =>
      destruct c2 eqn:HC2;
      [ idtac
      | exfalso;
        assert (HC3 : c3 = true);
        [ rewrite (forallb_bind (fun a b => hydra.core.lib.logic.or (eqZ (rInfo_at_ a) (rInfo_at_ b)) (exclusive (rInfo_lits a) (rInfo_lits b)))); apply forallb_forall;
          intros a Ha; apply forallb_forall; intros b Hb; exact (Hexc a b Ha Hb)
        | rewrite HC3 in Hfin; cbv iota in Hfin; unfold hydra.core.lib.lists.map, ans in Hfin; simpl in Hfin; discriminate Hfin ] ]
    end.
    unfold hydra.core.lib.logic.and in HC2. apply andb_prop in HC2. destruct HC2 as [H2n H2p].
    rewrite eqZ_spec in H2n. apply Z.eqb_eq in H2n. rewrite Hlen in H2n.
    destruct rest as [|r2 rest']; [|cbn [List.length] in H2n; rewrite Nat2Z.inj_succ in H2n; lia].
    rewrite (forallb_bind (fun a b => hydra.core.lib.logic.or (eqZ (rInfo_at_ a) (rInfo_at_ b)) (complement (rInfo_lits a) (rInfo_lits b)))) in H2p.
    rewrite forallb_forall in H2p. specialize (H2p r0 (or_introl eq_refl)). rewrite forallb_forall in H2p. specialize (H2p r1 (or_intror (or_introl eq_refl))).
    exists r0, r1. split; [reflexivity|]. split; [apply Hcan; left; reflexivity|]. split; [apply Hcan; right; left; reflexivity|].
    unfold hydra.core.lib.logic.or in H2p. apply orb_prop in H2p. destruct H2p as [H2e|H2c]; [|exact H2c].
    rewrite eqZ_spec in H2e. apply Z.eqb_eq in H2e. pose proof (Hf r1 (or_introl eq_refl)) as Hlt. unfold at_lt in Hlt. lia.
Qed.
Print Assumptions answers_shape.

(* ------------------------------------------------------------------------------------------------ a check's rule is a rule's *)
Lemma zip_in : forall {A B C} (f : A -> B -> C) xs ys x, In x (hydra.core.lib.lists.zipWith f xs ys) -> exists a b, In b ys /\ x = f a b.
Proof.
  intros A B C f. induction xs as [|a xs IH]; intros ys x H; destruct ys as [|b ys]; simpl in H; try contradiction.
  destruct H as [<-|H].
  - exists a, b. split; [left; reflexivity|reflexivity].
  - destruct (IH ys x H) as [a' [b' [Hb Hx]]]. exists a', b'. split; [right; exact Hb|exact Hx].
Qed.

Lemma infos_origin : forall ds rs r, In r (infosOf ds rs) -> exists n u, In (Rule_PRun u) rs /\ r = runInfo ds n u.
Proof.
  intros ds rs r H. unfold infosOf, hydra.core.lib.lists.bind in H. apply in_flat_map in H. destruct H as [l [Hl Hr]].
  destruct (zip_in _ _ _ _ Hl) as [n [ru [Hru El]]]. destruct ru as [u|u|u|u|u]; subst l; simpl in Hr; try contradiction.
  destruct Hr as [<-|[]]. exists n, u. split; [exact Hru|reflexivity].
Qed.

Lemma kind_answer : forall ds n u, rInfo_kind (runInfo ds n u) = "answer" -> is_ans u = true.
Proof.
  intros ds n [x] H. unfold runInfo in H. unfold is_ans. destruct (rDoArgs_eff x) as [w|p|y|r|w]; try reflexivity; try (simpl in H; discriminate H).
  destruct y as [v r f sr]. destruct v as [v|v], sr as [sr|sr]; simpl in H; discriminate H.
Qed.

Lemma answer_form : forall u, is_ans u = true -> exists x p, u = Run_RDo x /\ rDoArgs_eff x = Eff_EAnswer p.
Proof. intros [x] H. unfold is_ans in H. destruct (rDoArgs_eff x) as [w|p|y|r|w] eqn:Ee; try discriminate H. exists x, p. split; [reflexivity|exact Ee]. Qed.

(* the one answer rule of an action, whose literals are none and whose condition is of the form the check decides, holds on every call *)
Lemma lits_answer : forall ds n u, is_ans u = true -> rInfo_canon (runInfo ds n u) = true -> rInfo_lits (runInfo ds n u) = [] ->
  exists x p, u = Run_RDo x /\ rDoArgs_eff x = Eff_EAnswer p /\ cndSrcs (rDoArgs_cnd x) = [] /\ cndCanon (rDoArgs_cnd x) = true.
Proof.
  intros ds n u Ha Hc Hl. destruct (answer_form u Ha) as [x [p [-> Ee]]]. exists x, p. split; [reflexivity|]. split; [exact Ee|]. split.
  - rewrite info_lits in Hl. unfold run_srcs in Hl. rewrite Ee in Hl. rewrite app_nil_r in Hl. destruct (cndSrcs (rDoArgs_cnd x)) as [|s l]; [reflexivity|discriminate Hl].
  - unfold runInfo in Hc. rewrite Ee in Hc. exact Hc.
Qed.

(* an answer rule of the action, at a place, is one of the call's answer rules *)
Lemma ans_origin : forall (sp : Spec) (cx : Ctx) r, ctx_rules cx = spec_rules sp -> ctx_decls cx = declsOf sp -> In r (ans_of (actDecl_name (ctx_act cx)) (infosOf (declsOf sp) (spec_rules sp))) ->
  exists n u, In (Rule_PRun u) (ctx_rules cx) /\ r = runInfo (ctx_decls cx) n u /\ is_ans u = true /\ on_action cx (run_act u) = true.
Proof.
  intros sp cx r Hr Hd H. unfold ans_of, hydra.core.lib.lists.filter in H. apply filter_In in H. destruct H as [Hin Hf].
  unfold hydra.core.lib.logic.and in Hf. apply andb_prop in Hf. destruct Hf as [Hact Hk]. rewrite eqStr_spec in Hact, Hk. apply String.eqb_eq in Hact, Hk.
  destruct (infos_origin _ _ _ Hin) as [n [u [Hu Eu]]]. subst r. exists n, u. rewrite Hr, Hd. split; [exact Hu|]. split; [reflexivity|].
  split; [exact (kind_answer _ _ _ Hk)|]. unfold on_action. rewrite <- Hact. rewrite (proj1 (proj2 (runInfo_fields _ _ u))). apply eqb_reflx_str.
Qed.

(* ------------------------------------------------------------------------------------------------ the theorem *)
Theorem answers_cover : forall sp h st c cx, check sp = [] -> read_call sp h st c = Some cx ->
  exists q, In q (answer_rules cx) /\ fst q = true.
Proof.
  intros sp h st c cx Hc Hrc. pose proof Hrc as Hrc0. unfold read_call in Hrc.
  destruct (List.find (fun a => String.eqb (actDecl_name a) (call_action c)) (decls_acts (declsOf sp))) as [a|] eqn:Hf; [|discriminate].
  injection Hrc as <-. pose proof (List.find_some _ _ Hf) as [Ha _].
  set (cx := Build_Ctx h (declsOf sp) (spec_rules sp) a (callInputs a (call_inputs c)) st (call_allocated c)) in *.
  assert (Hr : ctx_rules cx = spec_rules sp) by reflexivity. assert (Hd : ctx_decls cx = declsOf sp) by reflexivity.
  assert (Hact : In (ctx_act cx) (decls_acts (declsOf sp))) by exact Ha.
  pose proof (check_answerPoints sp _ Hc Hact) as Hp.
  destruct (answers_shape _ _ Hp (infos_sorted _ _)) as [[r [Hans [Hcan Hl]]]|[r0 [r1 [Hans [Hc0 [Hc1 Hcomp]]]]]].
  - assert (Hin : In r (ans_of (actDecl_name (ctx_act cx)) (infosOf (declsOf sp) (spec_rules sp)))) by (rewrite Hans; left; reflexivity).
    destruct (ans_origin sp cx r Hr Hd Hin) as [n [u [Hu [Er [Hk Ho]]]]]. subst r.
    destruct (lits_answer _ _ _ Hk Hcan Hl) as [x [p [-> [Ee [Hs Hcn]]]]]. pose proof (answer_rule_in cx (Rule_PRun (Run_RDo x)) Hu) as Hq. simpl in Ho, Hq. rewrite Ee in Hq.
    exists (cndHolds cx (rDoArgs_cnd x), p). split; [exact (Hq Ho)|]. simpl. exact (cnd_empty cx _ Hs Hcn).
  - assert (Hin0 : In r0 (ans_of (actDecl_name (ctx_act cx)) (infosOf (declsOf sp) (spec_rules sp)))) by (rewrite Hans; left; reflexivity).
    assert (Hin1 : In r1 (ans_of (actDecl_name (ctx_act cx)) (infosOf (declsOf sp) (spec_rules sp)))) by (rewrite Hans; right; left; reflexivity).
    destruct (ans_origin sp cx r0 Hr Hd Hin0) as [n0 [u0 [Hu0 [Er0 [Hk0 Ho0]]]]]. destruct (ans_origin sp cx r1 Hr Hd Hin1) as [n1 [u1 [Hu1 [Er1 [Hk1 Ho1]]]]].
    subst r0 r1.
    destruct (answer_form u0 Hk0) as [x0 [p0 [-> Ee0]]]. destruct (answer_form u1 Hk1) as [x1 [p1 [-> Ee1]]].
    pose proof (answer_rule_in cx _ Hu0) as Hq0. pose proof (answer_rule_in cx _ Hu1) as Hq1. simpl in Ho0, Ho1, Hq0, Hq1. rewrite Ee0 in Hq0. rewrite Ee1 in Hq1.
    pose proof (lits_cover sp h st c cx Hrc0 n0 (Run_RDo x0) n1 (Run_RDo x1) Hu0 Hu1 Ho0 Ho1 (ltac:(unfold is_refuse; rewrite Ee0; reflexivity)) (ltac:(unfold is_refuse; rewrite Ee1; reflexivity)) Hc0 Hc1 Hcomp) as Hcv.
    unfold rule_holds in Hcv. rewrite Ee0, Ee1 in Hcv. destruct Hcv as [Hh|Hh].
    + exists (cndHolds cx (rDoArgs_cnd x0), p0). split; [exact (Hq0 Ho0)|exact Hh].
    + exists (cndHolds cx (rDoArgs_cnd x1), p1). split; [exact (Hq1 Ho1)|exact Hh].
Qed.
Print Assumptions answers_cover.

(* ------------------------------------------------------------------------------------------------ a build that keeps the answer forms, given an answer that holds *)
(* answers.v's answers_complete without its premise `keeps_answers_only`: where some answer rule holds (answers_cover), the answer rules that
   hold are enough to say what the call answers. *)
Theorem answers_complete_cover : forall cx o, Hpay cx -> admitted o = true ->
  (forall ru, In ru (ctx_rules cx) -> is_answer_rule ru = true -> keeps_rule cx ru o = true) ->
  (exists q, In q (answer_rules cx) /\ fst q = true) -> same_answer_class o (oI cx) = true.
Proof.
  intros cx o Hp Hadm Hk Hcov. destruct (first_holding cx Hcov) as [q [Hq [Hqin Hqf]]].
  assert (Hap : answerPay cx = Some (snd q)) by (rewrite answerPay_spec, Hq; reflexivity).
  rewrite (oI_some cx (snd q) Hp Hap). pose proof (says_of_rules cx o Hadm Hk q Hqin Hqf) as Hs. unfold says_answer in Hs.
  destruct o as [w|a|u]; [discriminate| |].
  - destruct (arm_says cx (snd q)) as [ans|]; [|discriminate]. simpl. apply answer_same_sym. exact Hs.
  - destruct (arm_says cx (snd q)) as [ans|]; [discriminate|reflexivity].
Qed.
Print Assumptions answers_complete_cover.

(* ------------------------------------------------------------------------------------------------ "an outcome with an answer is an answer some rule that holds gives" *)
(* planning's 4a, bullet 3: `keeps_answers_only` is no line; it follows from the answer rules kept (each one that holds says the outcome's answer) and
   one that holds (the cover). An unreadable outcome needs no cover: each rule that holds, kept, says its arm reads nothing. *)
Theorem answers_only_of_cover : forall cx o, admitted o = true ->
  (forall ru, In ru (ctx_rules cx) -> is_answer_rule ru = true -> keeps_rule cx ru o = true) ->
  (exists q, In q (answer_rules cx) /\ fst q = true) -> keeps_answers_only cx o = true.
Proof.
  intros cx o Hadm Hk [q [Hqin Hqf]]. pose proof (says_of_rules cx o Hadm Hk) as Hs. destruct o as [w|a|u]; [reflexivity| |].
  - simpl. apply existsb_exists. exists q. split; [exact Hqin|]. pose proof (Hs q Hqin Hqf) as Hq. unfold says_answer in Hq. simpl in Hq.
    destruct (arm_says cx (snd q)) as [ans|]; [|discriminate]. rewrite Hqf. simpl. exact Hq.
  - simpl. apply forallb_forall. intros p Hp. destruct (fst p) eqn:Hf; [|reflexivity]. pose proof (Hs p Hp Hf) as Hq. unfold says_answer in Hq. simpl in Hq.
    destruct (arm_says cx (snd p)) as [ans|]; [discriminate|reflexivity].
Qed.
Print Assumptions answers_only_of_cover.
