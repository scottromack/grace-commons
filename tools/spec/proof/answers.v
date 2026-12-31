(* answers.v: the answer forms and the interpreter (unit `spec-first: what each rule form means, the two theorems, and List checked, in Rocq`,
   step 5, the answers half). The interpreter answers with the pay of the first answer rule that holds; meaning.v says the call is
   answered as each rule that holds says. Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
From Stdlib Require Import micromega.Lia.
Require Import grace.spec_tree grace.spec_interp meaning_i reading.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ------------------------------------------------------------------------------------------------ (1) what the interpreter reads *)
(* the pay of the first answer rule of the action that holds *)
Lemma head_answers : forall (cx : Ctx) (rs : list Rule),
  hydra.core.lib.lists.head
    (hydra.core.lib.lists.bind rs (fun r => match r with
       | Rule_PRun u => match u with
           | Run_RAnswer x => if eqStr (rAnswerArgs_a x) (actDecl_name (ctx_act cx)) then [rAnswerArgs_pay x] else []
           | Run_RAnswerIf x => if (eqStr (rAnswerIfArgs_a x) (actDecl_name (ctx_act cx))) && condHolds cx (rAnswerIfArgs_cond x) then [rAnswerIfArgs_pay x] else []
           | _ => [] end
       | _ => [] end))
  = match List.find fst
            (List.flat_map (fun ru => match ru with
                           | Rule_PRun (Run_RAnswer x) => if on_action cx (rAnswerArgs_a x) then [(true, rAnswerArgs_pay x)] else []
                           | Rule_PRun (Run_RAnswerIf x) => if on_action cx (rAnswerIfArgs_a x) then [(condHolds cx (rAnswerIfArgs_cond x), rAnswerIfArgs_pay x)] else []
                           | _ => []
                           end) rs) with Some p => Some (snd p) | None => None end.
Proof.
  intros cx. induction rs as [|r rs IH]; [reflexivity|].
  unfold hydra.core.lib.lists.bind in *. simpl List.flat_map. 
  destruct r as [u|u|u|u]; try exact IH.
  destruct u as [x|x|x|x|x|x|x|x|x]; try exact IH.
  - unfold on_action. rewrite eqStr_spec. destruct (String.eqb (rAnswerArgs_a x) (actDecl_name (ctx_act cx))); simpl; [reflexivity|exact IH].
  - unfold on_action. rewrite eqStr_spec. destruct (String.eqb (rAnswerIfArgs_a x) (actDecl_name (ctx_act cx))); simpl; [|exact IH].
    destruct (condHolds cx (rAnswerIfArgs_cond x)); simpl; [reflexivity|exact IH].
Qed.

Lemma answerPay_spec : forall cx,
  answerPay cx = match List.find fst (answer_rules cx) with Some p => Some (snd p) | None => None end.
Proof. intros cx. exact (head_answers cx (ctx_rules cx)). Qed.
Print Assumptions answerPay_spec.

(* the arm an answer rule names is found as meaning.v finds it *)
Lemma concat3_spec : forall a b c d : string, hydra.core.lib.strings.concat2 (hydra.core.lib.strings.concat [a; b; c]) d = (a ++ b ++ c ++ d)%string.
Proof.
  intros a b c d. unfold hydra.core.lib.strings.concat2, hydra.core.lib.strings.concat. simpl.
  rewrite !append_assoc_s. reflexivity.
Qed.

Lemma answerOf_spec : forall cx ws,
  answerOf cx ws = match answerPay cx with
                   | Some p => match arm_of cx p with Some arm => payAnswer cx ws arm | None => None end
                   | None => None end.
Proof.
  intros cx ws. unfold answerOf. destruct (answerPay cx) as [p|]; [|reflexivity].
  unfold hydra.core.lib.optionals.match_ at 1. unfold arm_of.
  assert (E : hydra.core.lib.lists.find (fun i => eqStr (hydra.core.lib.strings.concat2 (hydra.core.lib.strings.concat (hydra.core.lib.lists.cons_ "pay_" (hydra.core.lib.lists.cons_ (actDecl_no (ctx_act cx)) (hydra.core.lib.lists.cons_ "_" []))))
                                                                                       (hydra.core.lib.literals.printInt32 i)) p)
                (indices (hydra.core.lib.lists.length (actDecl_arms (ctx_act cx))))
            = List.find (fun k => String.eqb ("pay_" ++ actDecl_no (ctx_act cx) ++ "_" ++ hydra.core.lib.literals.printInt32 k) p)
                (indices (hydra.core.lib.lists.length (actDecl_arms (ctx_act cx))))).
  { rewrite lists_find. apply find_congr. intros i. rewrite eqStr_spec. change (hydra.core.lib.lists.cons_ "pay_" (hydra.core.lib.lists.cons_ (actDecl_no (ctx_act cx)) (hydra.core.lib.lists.cons_ "_" []))) with ["pay_"; actDecl_no (ctx_act cx); "_"]. rewrite concat3_spec. reflexivity. }
  rewrite E. unfold hydra.core.lib.optionals.match_, hydra.core.lib.math.sub.
  destruct (List.find _ _); reflexivity.
Qed.
Print Assumptions answerOf_spec.

(* ------------------------------------------------------------------------------------------------ the answers are the same where they are equal *)
Lemma combine_eq : forall (l1 l2 : list string), List.length l1 = List.length l2 ->
  forallb (fun p => String.eqb (fst p) (snd p)) (List.combine l1 l2) = true -> l1 = l2.
Proof.
  induction l1 as [|x l1 IH]; intros [|y l2] Hl H; simpl in *; try discriminate; [reflexivity|].
  apply andb_prop in H. destruct H as [H1 H2]. apply String.eqb_eq in H1. subst. f_equal. apply IH; [lia|exact H2].
Qed.

Lemma answer_same_eq : forall a b, answer_same a b = true -> a = b.
Proof.
  intros a b H. destruct a as [x|x|f], b as [y|y|g]; simpl in H; try discriminate;
    try (apply String.eqb_eq in H; subst; reflexivity).
  destruct f as [m vs], g as [n ws]. simpl in H.
  apply andb_prop in H. destruct H as [H H3]. apply andb_prop in H. destruct H as [H1 H2].
  apply String.eqb_eq in H1. apply Nat.eqb_eq in H2. subst. f_equal. f_equal. apply combine_eq; assumption.
Qed.

Lemma answer_same_refl : forall a, answer_same a a = true.
Proof.
  intros a. destruct a as [x|x|[m vs]]; simpl; try apply eqb_reflx_str.
  rewrite eqb_reflx_str, Nat.eqb_refl. simpl.
  induction vs as [|v vs IH]; simpl; [reflexivity|]. rewrite eqb_reflx_str. exact IH.
Qed.

Lemma answer_same_sym : forall a b, answer_same a b = true -> answer_same b a = true.
Proof. intros a b H. apply answer_same_eq in H. subst. apply answer_same_refl. Qed.
Lemma answer_same_trans : forall a b c, answer_same a b = true -> answer_same b c = true -> answer_same a c = true.
Proof. intros a b c H1 H2. apply answer_same_eq in H1. apply answer_same_eq in H2. subst. apply answer_same_refl. Qed.

Lemma opt_answer_eq : forall x y, opt_eqb answer_same x y = true -> x = y.
Proof.
  intros [a|] [b|] H; simpl in H; try discriminate; [|reflexivity]. apply answer_same_eq in H. subst. reflexivity.
Qed.

(* ------------------------------------------------------------------------------------------------ what the answers premise the check gives *)
(* The check's points answer-twice and answer-uncovered: of an action's answer rules, no two both hold with different answers. A rule that does
   not hold is `(false, _)`. Where more than one holds, the interpreter would answer the first, and the second would be a rule it breaks. *)
Definition WfAnswers (cx : Ctx) : Prop :=
  forall p q, In p (answer_rules cx) -> In q (answer_rules cx) -> fst p = true -> fst q = true -> snd p = snd q.

(* the writes fork's interface: what the interpreter reads from the records its own writes leave is what the arm says of the records the
   rules' writes leave (answer_same, which is equality: answer_same_eq) *)
Definition Hpay (cx : Ctx) : Prop :=
  forall pay, opt_eqb answer_same (match arm_of cx pay with Some arm => payAnswer cx (writesOf cx) arm | None => None end) (arm_says cx pay) = true.

(* the interpreter's outcome of a call it does not refuse *)
Definition oI (cx : Ctx) : Outcome :=
  match answerOf cx (writesOf cx) with
  | Some ans => Outcome_Answered (Build_Answered ans (writesOf cx))
  | None => Outcome_Unreadable tt
  end.

Definition is_answer_rule (ru : Rule) : bool :=
  match ru with Rule_PRun (Run_RAnswer _) => true | Rule_PRun (Run_RAnswerIf _) => true | _ => false end.

Lemma oI_none : forall cx, answerPay cx = None -> oI cx = Outcome_Unreadable tt.
Proof. intros cx H. unfold oI. rewrite answerOf_spec, H. reflexivity. Qed.

Lemma oI_some : forall cx p, Hpay cx -> answerPay cx = Some p ->
  oI cx = match arm_says cx p with Some ans => Outcome_Answered (Build_Answered ans (writesOf cx)) | None => Outcome_Unreadable tt end.
Proof.
  intros cx p Hp H. unfold oI. rewrite answerOf_spec, H. specialize (Hp p). apply opt_answer_eq in Hp. rewrite Hp. reflexivity.
Qed.

(* the first answer rule that holds *)
Lemma first_holding : forall cx, 
  (exists p, In p (answer_rules cx) /\ fst p = true) -> exists q, List.find fst (answer_rules cx) = Some q /\ In q (answer_rules cx) /\ fst q = true.
Proof.
  intros cx [p [Hin Hp]]. destruct (List.find fst (answer_rules cx)) as [q|] eqn:E.
  - exists q. split; [reflexivity|]. apply List.find_some in E. exact E.
  - exfalso. pose proof (find_none_all _ _ E p Hin). rewrite Hp in H. discriminate.
Qed.

(* a rule that holds is in the list of the rules that hold *)
Lemma answer_rule_in : forall cx ru, In ru (ctx_rules cx) ->
  match ru with
  | Rule_PRun (Run_RAnswer x) => on_action cx (rAnswerArgs_a x) = true -> In (true, rAnswerArgs_pay x) (answer_rules cx)
  | Rule_PRun (Run_RAnswerIf x) => on_action cx (rAnswerIfArgs_a x) = true -> In (condHolds cx (rAnswerIfArgs_cond x), rAnswerIfArgs_pay x) (answer_rules cx)
  | _ => True end.
Proof.
  intros cx ru H. unfold answer_rules. destruct ru as [u|u|u|u]; try exact I. destruct u as [x|x|x|x|x|x|x|x|x]; try exact I.
  - intros Ha. apply in_flat_map. exists (Rule_PRun (Run_RAnswer x)). split; [exact H|]. rewrite Ha. left. reflexivity.
  - intros Ha. apply in_flat_map. exists (Rule_PRun (Run_RAnswerIf x)). split; [exact H|]. rewrite Ha. left. reflexivity.
Qed.

(* and a rule that holds in that list is a rule's *)
Lemma answer_rule_origin : forall cx q, In q (answer_rules cx) ->
  exists ru, In ru (ctx_rules cx) /\
    ((exists x, ru = Rule_PRun (Run_RAnswer x) /\ on_action cx (rAnswerArgs_a x) = true /\ q = (true, rAnswerArgs_pay x)) \/
     (exists x, ru = Rule_PRun (Run_RAnswerIf x) /\ on_action cx (rAnswerIfArgs_a x) = true /\ q = (condHolds cx (rAnswerIfArgs_cond x), rAnswerIfArgs_pay x))).
Proof.
  intros cx q H. unfold answer_rules in H. apply in_flat_map in H. destruct H as [ru [Hru H]]. exists ru. split; [exact Hru|].
  destruct ru as [u|u|u|u]; try (destruct H; fail). destruct u as [x|x|x|x|x|x|x|x|x]; try (destruct H; fail).
  - destruct (on_action cx (rAnswerArgs_a x)) eqn:Ha; [|destruct H]. destruct H as [H|[]]. left. exists x. split; [reflexivity|]. split; [exact Ha|]. symmetry. exact H.
  - destruct (on_action cx (rAnswerIfArgs_a x)) eqn:Ha; [|destruct H]. destruct H as [H|[]]. right. exists x. split; [reflexivity|]. split; [exact Ha|]. symmetry. exact H.
Qed.

(* ------------------------------------------------------------------------------------------------ (2) the interpreter keeps the answer forms *)
Lemma interp_admitted : forall cx, admitted (oI cx) = true.
Proof. intros cx. unfold oI. destruct (answerOf cx (writesOf cx)); reflexivity. Qed.

Lemma keeps_answer_I : forall cx a c pay, Hpay cx -> WfAnswers cx ->
  (on_action cx a = true -> c = true -> In (true, pay) (answer_rules cx)) -> keeps_answer cx a c pay (oI cx) = true.
Proof.
  intros cx a c pay Hp Hw Hin. unfold keeps_answer. rewrite interp_admitted, andb_true_r.
  destruct (on_action cx a) eqn:Ha; [|reflexivity]. destruct c; [|reflexivity]. simpl.
  specialize (Hin eq_refl eq_refl).
  destruct (first_holding cx (ex_intro _ (true, pay) (conj Hin eq_refl))) as [q [Hq [Hqin Hqf]]].
  assert (Hsnd : snd q = pay) by exact (Hw q (true, pay) Hqin Hin Hqf eq_refl).
  assert (Hap : answerPay cx = Some pay) by (rewrite answerPay_spec, Hq, Hsnd; reflexivity).
  rewrite (oI_some cx pay Hp Hap). unfold says_answer. destruct (arm_says cx pay); [simpl; apply answer_same_refl|reflexivity].
Qed.

Theorem answers_kept : forall cx, Hpay cx -> WfAnswers cx -> forall ru, In ru (ctx_rules cx) -> is_answer_rule ru = true -> keeps_rule cx ru (oI cx) = true.
Proof.
  intros cx Hp Hw ru Hru Ha. pose proof (answer_rule_in cx ru Hru) as Hin.
  destruct ru as [u|u|u|u]; try discriminate. destruct u as [x|x|x|x|x|x|x|x|x]; try discriminate; simpl.
  - apply keeps_answer_I; [exact Hp|exact Hw|]. intros H _. exact (Hin H).
  - apply keeps_answer_I; [exact Hp|exact Hw|]. intros H Hc. rewrite <- Hc. exact (Hin H).
Qed.
Print Assumptions answers_kept.

Theorem answers_only_kept : forall cx, Hpay cx -> WfAnswers cx -> keeps_answers_only cx (oI cx) = true.
Proof.
  intros cx Hp Hw. destruct (List.find fst (answer_rules cx)) as [q|] eqn:Hq.
  - assert (Hqs := Hq). apply List.find_some in Hqs. destruct Hqs as [Hqin Hqf].
    assert (Hap : answerPay cx = Some (snd q)) by (rewrite answerPay_spec, Hq; reflexivity).
    rewrite (oI_some cx (snd q) Hp Hap). destruct (arm_says cx (snd q)) as [ans|] eqn:Hs.
    + simpl. apply existsb_exists. exists q. split; [exact Hqin|]. rewrite Hqf, Hs. simpl. apply answer_same_refl.
    + simpl. apply forallb_forall. intros p Hpin. destruct (fst p) eqn:Hf; [|reflexivity]. simpl.
      rewrite (Hw p q Hpin Hqin Hf Hqf), Hs. reflexivity.
  - assert (Hap : answerPay cx = None) by (rewrite answerPay_spec, Hq; reflexivity).
    rewrite (oI_none cx Hap). simpl. apply forallb_forall. intros p Hpin. rewrite (find_none_all _ _ Hq p Hpin). reflexivity.
Qed.
Print Assumptions answers_only_kept.

(* ------------------------------------------------------------------------------------------------ (3) a build that keeps the answer forms answers as the interpreter does *)
(* the same class of answer: both without an outcome, or both answering one answer (the writes are compared by writes.v) *)
Definition same_answer_class (o p : Outcome) : bool :=
  match o, p with
  | Outcome_Unreadable _, Outcome_Unreadable _ => true
  | Outcome_Answered a, Outcome_Answered b => answer_same (answered_answer a) (answered_answer b)
  | _, _ => false
  end.

Lemma says_of_rules : forall cx o, admitted o = true ->
  (forall ru, In ru (ctx_rules cx) -> is_answer_rule ru = true -> keeps_rule cx ru o = true) ->
  forall q, In q (answer_rules cx) -> fst q = true -> says_answer cx (snd q) o = true.
Proof.
  intros cx o Hadm Hk q Hq Hf. destruct (answer_rule_origin cx q Hq) as [ru [Hru [[x [Hx [Ha Hqe]]]|[x [Hx [Ha Hqe]]]]]]; subst ru; subst q;
    specialize (Hk _ Hru eq_refl); simpl in Hk, Hf |- *; unfold keeps_answer in Hk; rewrite Ha, Hadm in Hk; simpl in Hk.
  - exact Hk.
  - rewrite Hf in Hk. simpl in Hk. exact Hk.
Qed.

Theorem answers_complete : forall cx o, Hpay cx -> admitted o = true ->
  (forall ru, In ru (ctx_rules cx) -> is_answer_rule ru = true -> keeps_rule cx ru o = true) ->
  keeps_answers_only cx o = true -> same_answer_class o (oI cx) = true.
Proof.
  intros cx o Hp Hadm Hk Hon. destruct (List.find fst (answer_rules cx)) as [q|] eqn:Hq.
  - assert (Hqs := Hq). apply List.find_some in Hqs. destruct Hqs as [Hqin Hqf].
    assert (Hap : answerPay cx = Some (snd q)) by (rewrite answerPay_spec, Hq; reflexivity).
    rewrite (oI_some cx (snd q) Hp Hap). pose proof (says_of_rules cx o Hadm Hk q Hqin Hqf) as Hs. unfold says_answer in Hs.
    destruct o as [w|a|u]; [discriminate| |].
    + destruct (arm_says cx (snd q)) as [ans|]; [|discriminate]. simpl. apply answer_same_sym. exact Hs.
    + destruct (arm_says cx (snd q)) as [ans|]; [discriminate|reflexivity].
  - assert (Hap : answerPay cx = None) by (rewrite answerPay_spec, Hq; reflexivity).
    rewrite (oI_none cx Hap). destruct o as [w|a|u]; [discriminate| |reflexivity].
    unfold keeps_answers_only in Hon. apply existsb_exists in Hon. destruct Hon as [p [Hpin Hp2]].
    apply andb_prop in Hp2. destruct Hp2 as [Hpf _]. rewrite (find_none_all _ _ Hq p Hpin) in Hpf. discriminate.
Qed.
Print Assumptions answers_complete.

(* a whole `kept` gives the premise *)
Lemma kept_rules : forall cx o, forallb (fun ru => keeps_rule cx ru o) (ctx_rules cx) = true ->
  forall ru, In ru (ctx_rules cx) -> keeps_rule cx ru o = true.
Proof. intros cx o H ru Hru. rewrite forallb_forall in H. exact (H ru Hru). Qed.
