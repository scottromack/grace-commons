(* answers_link.v: the check gives answers.v's WfAnswers (unit `spec-first: what each rule form means, the two theorems, and List checked, in
   Rocq`, step 5, the link from the check). Where the check finds no problem of an action, no two of its answer rules both hold with a different
   answer: its points answer-twice and not-canonical leave, of each pair of answer rules, a literal of one that the other denies, and iface.v's
   Hexcl says that is two rules that do not both hold. Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
From Stdlib Require Import micromega.Lia.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data meaning_i reading answers iface.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* what the spec's lowering gives and this proof needs: nothing beyond the check itself. *)
Definition lowered_answers (sp : Spec) : bool := true.

(* ------------------------------------------------------------------------------------------------ places: the n-th rule is at n *)
Lemma range_aux_nth : forall k cur i, (i < k)%nat -> nth_error (hydra.core.lib.math.range_aux k cur) i = Some (cur + Z.of_nat i).
Proof.
  induction k as [|k IH]; intros cur i H; [lia|]. destruct i as [|i]; simpl.
  - f_equal. lia.
  - rewrite IH by lia. f_equal. lia.
Qed.

Lemma range_aux_snoc : forall k cur, hydra.core.lib.math.range_aux (S k) cur = (hydra.core.lib.math.range_aux k cur ++ [cur + Z.of_nat k])%list.
Proof.
  induction k as [|k IH]; intros cur.
  - simpl. do 2 f_equal. lia.
  - change (hydra.core.lib.math.range_aux (S (S k)) cur) with (cur :: hydra.core.lib.math.range_aux (S k) (cur + 1)).
    rewrite IH.
    change (hydra.core.lib.math.range_aux (S k) cur) with (cur :: hydra.core.lib.math.range_aux k (cur + 1)).
    simpl. do 3 f_equal. lia.
Qed.

Lemma filter_true_all : forall {A} (p : A -> bool) l, (forall x, In x l -> p x = true) -> List.filter p l = l.
Proof.
  intros A p l. induction l as [|x l IH]; intros H; simpl; [reflexivity|].
  rewrite (H x (or_introl eq_refl)). f_equal. apply IH. intros y Hy. apply H. right. exact Hy.
Qed.

Lemma indices_eq : forall n, 0 <= n -> indices n = hydra.core.lib.math.range_aux (Z.to_nat n) 1.
Proof.
  intros n Hn. unfold indices, hydra.core.lib.lists.filter, hydra.core.lib.math.range, hydra.core.lib.math.add.
  assert (E1 : n + 1 - 1 + 1 = n + 1) by lia. rewrite E1.
  assert (E2 : Z.leb (n + 1) 0 = false) by (apply Z.leb_gt; lia). rewrite E2.
  assert (E3 : Z.to_nat (n + 1) = S (Z.to_nat n)) by lia. rewrite E3, range_aux_snoc, List.filter_app.
  assert (Hl : List.filter (fun i : Z => hydra.core.lib.logic.not (gtZ i n)) [1 + Z.of_nat (Z.to_nat n)] = []).
  { cbn [List.filter]. unfold hydra.core.lib.logic.not. rewrite gtZ_spec, Z.gtb_ltb, Z2Nat.id by lia.
    assert (Z.ltb n (1 + n) = true) by (apply Z.ltb_lt; lia). rewrite H. reflexivity. }
  rewrite Hl, app_nil_r. apply filter_true_all. intros x Hx. apply range_aux_in in Hx. unfold hydra.core.lib.logic.not. rewrite gtZ_spec. rewrite Z.gtb_ltb.
  rewrite Z2Nat.id in Hx by lia. destruct (Z.ltb n x) eqn:E; [apply Z.ltb_lt in E; lia|reflexivity].
Qed.

Lemma indices_nth : forall n i, (Z.of_nat i < n) -> nth_error (indices n) i = Some (Z.of_nat i + 1).
Proof.
  intros n i H. rewrite indices_eq by lia. rewrite range_aux_nth by lia. f_equal. lia.
Qed.

(* the rule at place i is at place i + 1 among the check's rules *)
Lemma zipWith_nth : forall {A B C} (f : A -> B -> C) xs ys i x y, nth_error xs i = Some x -> nth_error ys i = Some y ->
  In (f x y) (hydra.core.lib.lists.zipWith f xs ys).
Proof.
  intros A B C f. induction xs as [|a xs IH]; intros ys i x y Hx Hy; destruct i; simpl in *; try discriminate.
  - destruct ys as [|b ys]; simpl in Hy; [discriminate|]. injection Hx as <-. injection Hy as <-. left. reflexivity.
  - destruct ys as [|b ys]; simpl in Hy; [discriminate|]. right. eapply IH; eauto.
Qed.

Lemma infos_in : forall ds rs i u, nth_error rs i = Some (Rule_PRun u) ->
  In (runInfo ds (Z.of_nat i + 1) u) (infosOf ds rs).
Proof.
  intros ds rs i u H. unfold infosOf, hydra.core.lib.lists.bind. apply in_flat_map.
  assert (Hlt : (i < List.length rs)%nat) by (apply nth_error_Some; rewrite H; discriminate).
  eexists. split.
  - eapply zipWith_nth with (i := i) (x := Z.of_nat i + 1) (y := Rule_PRun u).
    + apply indices_nth. unfold hydra.core.lib.lists.length. lia.
    + exact H.
  - simpl. left. reflexivity.
Qed.

(* ------------------------------------------------------------------------------------------------ what a check with no answer problem says of two answer rules *)
Lemma pairs_zero : forall (ans : list RInfo) (cnd : RInfo -> RInfo -> bool) (mk : RInfo -> RInfo -> Problem),
  hydra.core.lib.lists.bind ans (fun r0 => hydra.core.lib.lists.bind ans (fun r1 => hydra.core.lib.logic.ifElse (cnd r0 r1) (hydra.core.lib.lists.cons_ (mk r0 r1) []) [])) = [] ->
  forall r0 r1, In r0 ans -> In r1 ans -> cnd r0 r1 = false.
Proof.
  intros ans cnd mk H r0 r1 H0 H1. destruct (cnd r0 r1) eqn:E; [|reflexivity]. exfalso.
  assert (Hin : In (mk r0 r1) (hydra.core.lib.lists.bind ans (fun r0 => hydra.core.lib.lists.bind ans (fun r1 => hydra.core.lib.logic.ifElse (cnd r0 r1) (hydra.core.lib.lists.cons_ (mk r0 r1) []) [])))).
  { unfold hydra.core.lib.lists.bind. apply in_flat_map. exists r0. split; [exact H0|]. apply in_flat_map. exists r1. split; [exact H1|].
    unfold hydra.core.lib.logic.ifElse. rewrite E. left. reflexivity. }
  rewrite H in Hin. exact Hin.
Qed.

Lemma answerPoints_pairs : forall act infos, answerPoints act infos = [] ->
  forall r0 r1, In r0 infos -> In r1 infos -> eqStr (rInfo_action r0) act = true -> eqStr (rInfo_kind r0) "answer" = true ->
    eqStr (rInfo_action r1) act = true -> eqStr (rInfo_kind r1) "answer" = true -> rInfo_at_ r0 < rInfo_at_ r1 ->
    rInfo_canon r0 = true /\ rInfo_canon r1 = true /\ exclusive (rInfo_lits r0) (rInfo_lits r1) = true.
Proof.
  intros act infos H r0 r1 I0 I1 A0 K0 A1 K1 Hlt. unfold answerPoints in H. cbv zeta in H. unfold hydra.core.lib.lists.concat2 in H.
  repeat match type of H with (_ ++ _)%list = [] => apply app_eq_nil in H; destruct H as [? H] end.
  rename H1 into Hh1, H2 into Hh2, H3 into Hh3. rename H into Hrest.
  assert (Hin0 : In r0 (hydra.core.lib.lists.filter (fun r : RInfo => hydra.core.lib.logic.and (eqStr (rInfo_action r) act) (eqStr (rInfo_kind r) "answer")) infos)).
  { unfold hydra.core.lib.lists.filter. apply filter_In. split; [exact I0|]. unfold hydra.core.lib.logic.and. rewrite A0, K0. reflexivity. }
  assert (Hin1 : In r1 (hydra.core.lib.lists.filter (fun r : RInfo => hydra.core.lib.logic.and (eqStr (rInfo_action r) act) (eqStr (rInfo_kind r) "answer")) infos)).
  { unfold hydra.core.lib.lists.filter. apply filter_In. split; [exact I1|]. unfold hydra.core.lib.logic.and. rewrite A1, K1. reflexivity. }
  pose proof (pairs_zero _ _ _ Hh2 r0 r1 Hin0 Hin1) as P2. pose proof (pairs_zero _ _ _ Hh3 r0 r1 Hin0 Hin1) as P3. cbv beta in P2, P3.
  unfold hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not in P2, P3. rewrite gtZ_spec in P2, P3.
  assert (Hg : Z.gtb (rInfo_at_ r1) (rInfo_at_ r0) = true) by (apply Z.gtb_lt; exact Hlt).
  rewrite Hg in P2, P3. simpl in P2, P3.
  destruct (rInfo_canon r0), (rInfo_canon r1), (exclusive (rInfo_lits r0) (rInfo_lits r1)); simpl in P2, P3; try discriminate; auto.
Qed.

Lemma flat_map_nil_each : forall {A B} (f : A -> list B) l, flat_map f l = [] -> forall a, In a l -> f a = [].
Proof.
  intros A B f l H a Ha. destruct (f a) as [|x xs] eqn:E; [reflexivity|]. exfalso.
  assert (In x (flat_map f l)) by (apply in_flat_map; exists a; split; [exact Ha|rewrite E; left; reflexivity]).
  rewrite H in H0. exact H0.
Qed.

Lemma check_answerPoints : forall sp a, check sp = [] -> In a (decls_acts (declsOf sp)) ->
  answerPoints (actDecl_name a) (infosOf (declsOf sp) (spec_rules sp)) = [].
Proof.
  intros sp a H Ha. unfold check in H. cbv zeta in H. unfold hydra.core.lib.lists.concat2 in H. apply app_eq_nil in H. destruct H as [H _].
  unfold hydra.core.lib.lists.bind in H. pose proof (flat_map_nil_each _ _ H a Ha) as H'. clear H. rename H' into H. cbv beta in H.
  unfold checkAction in H. cbv zeta in H. unfold hydra.core.lib.lists.concat2 in H. apply app_eq_nil in H. destruct H as [H _]. exact H.
Qed.

(* ------------------------------------------------------------------------------------------------ two answer rules at two places *)
Definition is_ans (u : Run) : bool := match u with Run_RAnswer _ => true | Run_RAnswerIf _ => true | _ => false end.

Lemma runInfo_fields : forall ds n u, rInfo_at_ (runInfo ds n u) = n /\ rInfo_action (runInfo ds n u) = run_act u /\
  (is_ans u = true -> rInfo_kind (runInfo ds n u) = "answer").
Proof. intros ds n u. destruct u; simpl; repeat split; try reflexivity; try discriminate. Qed.

Lemma excl_pair : forall (sp : Spec) (cx : Ctx), check sp = [] -> ctx_rules cx = spec_rules sp -> ctx_decls cx = declsOf sp ->
  In (ctx_act cx) (decls_acts (declsOf sp)) -> Hexcl cx ->
  forall i j u1 u2, (i < j)%nat -> nth_error (ctx_rules cx) i = Some (Rule_PRun u1) -> nth_error (ctx_rules cx) j = Some (Rule_PRun u2) ->
    is_ans u1 = true -> is_ans u2 = true -> on_action cx (run_act u1) = true -> on_action cx (run_act u2) = true ->
    rule_holds cx u1 = false \/ rule_holds cx u2 = false.
Proof.
  intros sp cx Hc Hr Hd Ha Hx i j u1 u2 Hij H1 H2 K1 K2 O1 O2.
  pose proof (check_answerPoints sp _ Hc Ha) as Hp. rewrite <- Hd, <- Hr in Hp.
  pose proof (infos_in (ctx_decls cx) (ctx_rules cx) i u1 H1) as I1. pose proof (infos_in (ctx_decls cx) (ctx_rules cx) j u2 H2) as I2.
  destruct (runInfo_fields (ctx_decls cx) (Z.of_nat i + 1) u1) as [F1a [F1b F1c]]. destruct (runInfo_fields (ctx_decls cx) (Z.of_nat j + 1) u2) as [F2a [F2b F2c]].
  pose proof O1 as O1'. pose proof O2 as O2'. unfold on_action in O1, O2. rewrite <- eqStr_spec in O1, O2.
  assert (Hk : eqStr "answer" "answer" = true) by (rewrite eqStr_spec; apply eqb_reflx_str).
  destruct (answerPoints_pairs _ _ Hp _ _ I1 I2) as [C1 [C2 E]].
  - rewrite F1b. exact O1.
  - rewrite (F1c K1). exact Hk.
  - rewrite F2b. exact O2.
  - rewrite (F2c K2). exact Hk.
  - rewrite F1a, F2a. lia.
  - exact (Hx _ u1 _ u2 (nth_error_In _ _ H1) (nth_error_In _ _ H2) O1' O2' C1 C2 E).
Qed.

(* ------------------------------------------------------------------------------------------------ the theorem *)
Lemma flat_map_nth : forall {A B} (f : A -> list B) l x, In x (flat_map f l) -> exists i r, nth_error l i = Some r /\ In x (f r).
Proof.
  intros A B f l x. induction l as [|a l IH]; simpl; [intros []|]. intros H. apply in_app_or in H. destruct H as [H|H].
  - exists 0%nat, a. split; [reflexivity|exact H].
  - destruct (IH H) as [i [r [Hr Hx]]]. exists (S i), r. split; [exact Hr|exact Hx].
Qed.

(* an answer rule that holds, at its place *)
Lemma answer_at_place : forall cx p, In p (answer_rules cx) -> fst p = true ->
  exists i u, nth_error (ctx_rules cx) i = Some (Rule_PRun u) /\ is_ans u = true /\ on_action cx (run_act u) = true /\ rule_holds cx u = true /\
    ((exists x, u = Run_RAnswer x /\ p = (true, rAnswerArgs_pay x)) \/ (exists x, u = Run_RAnswerIf x /\ p = (condHolds cx (rAnswerIfArgs_cond x), rAnswerIfArgs_pay x))).
Proof.
  intros cx p H Hf. unfold answer_rules in H. destruct (flat_map_nth _ _ _ H) as [i [ru [Hn Hin]]].
  destruct ru as [u|u|u|u]; try (destruct Hin; fail). destruct u as [x|x|x|x|x|x|x|x|x]; try (destruct Hin; fail).
  - destruct (on_action cx (rAnswerArgs_a x)) eqn:Ha; [|destruct Hin]. destruct Hin as [Hin|[]]. exists i, (Run_RAnswer x). repeat split; try assumption.
    left. exists x. split; [reflexivity|]. symmetry. exact Hin.
  - destruct (on_action cx (rAnswerIfArgs_a x)) eqn:Ha; [|destruct Hin]. destruct Hin as [Hin|[]]. exists i, (Run_RAnswerIf x). repeat split; try assumption.
    + simpl. rewrite <- Hin in Hf. exact Hf.
    + right. exists x. split; [reflexivity|]. symmetry. exact Hin.
Qed.

Theorem answers_link : forall sp h st c cx, check sp = [] -> lowered_answers sp = true -> read_call sp h st c = Some cx -> Hexcl cx -> WfAnswers cx.
Proof.
  intros sp h st c cx Hc _ Hrc Hx. unfold read_call in Hrc.
  destruct (List.find (fun a => String.eqb (actDecl_name a) (call_action c)) (decls_acts (declsOf sp))) as [a|] eqn:Hf; [|discriminate].
  injection Hrc as <-. pose proof (List.find_some _ _ Hf) as [Ha _].
  set (cx := Build_Ctx h (declsOf sp) (spec_rules sp) a (callInputs a (call_inputs c)) st (call_allocated c)) in *.
  assert (Hr : ctx_rules cx = spec_rules sp) by reflexivity. assert (Hd : ctx_decls cx = declsOf sp) by reflexivity.
  assert (Hact : In (ctx_act cx) (decls_acts (declsOf sp))) by exact Ha.
  intros p q Hp Hq Hfp Hfq.
  destruct (answer_at_place cx p Hp Hfp) as [i [u1 [H1 [K1 [O1 [R1 Op]]]]]].
  destruct (answer_at_place cx q Hq Hfq) as [j [u2 [H2 [K2 [O2 [R2 Oq]]]]]].
  destruct (Nat.lt_trichotomy i j) as [Hij|[Hij|Hij]].
  - exfalso. destruct (excl_pair sp cx Hc Hr Hd Hact Hx i j u1 u2 Hij H1 H2 K1 K2 O1 O2) as [E|E]; congruence.
  - subst j. rewrite H1 in H2. injection H2 as <-.
    destruct Op as [[x [-> ->]]|[x [-> ->]]]; destruct Oq as [[y [Hy ->]]|[y [Hy ->]]]; try discriminate Hy.
    + injection Hy as <-. reflexivity.
    + injection Hy as <-. reflexivity.
  - exfalso. destruct (excl_pair sp cx Hc Hr Hd Hact Hx j i u2 u1 Hij H2 H1 K2 K1 O2 O1) as [E|E]; congruence.
Qed.
Print Assumptions answers_link.

Example lowered_answers_list : lowered_answers grace.spec_data.List = true.
Proof. vm_compute. reflexivity. Qed.
