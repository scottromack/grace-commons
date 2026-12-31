(* answered_link.v: what the check gives of an answer rule's arm (unit `spec-first: every call of a spec the check passes is refused or answered`, step 3):
   points arm-missing and member-undeclared. Written by hand, once. *)
From Stdlib Require Import micromega.Lia Sorting.Sorted.
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data meaning_i reading writes iface writes_link lits answered_core.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

Definition rule_ans (ru : Rule) : option (string * string) :=
  match ru with
  | Rule_PRun (Run_RAnswer x) => Some (rAnswerArgs_a x, rAnswerArgs_pay x)
  | Rule_PRun (Run_RAnswerIf x) => Some (rAnswerIfArgs_a x, rAnswerIfArgs_pay x)
  | _ => None
  end.

Lemma pay_name : forall no k, strings.concat2 (strings.concat (lists.cons_ "pay_" (lists.cons_ no (lists.cons_ "_" [])))) k = "pay_" ++ no ++ "_" ++ k.
Proof. intros. unfold hydra.core.lib.strings.concat2, hydra.core.lib.strings.concat. simpl. rewrite ?append_nil_r, ?append_assoc_s. reflexivity. Qed.

Lemma flat_map_nil_in : forall {A B} (f : A -> list B) l, List.flat_map f l = [] -> forall x, In x l -> f x = [].
Proof.
  intros A B f l H x Hx. destruct (f x) as [|y t] eqn:E; [reflexivity|]. exfalso.
  assert (Hy : In y (List.flat_map f l)) by (apply in_flat_map; exists x; split; [exact Hx|]; rewrite E; left; reflexivity).
  rewrite H in Hy. contradiction.
Qed.

Definition arm_find (d : ActDecl) (pay : string) : option Arm :=
  optionals.match_ (lists.find (fun i : Z => eqStr (strings.concat2 (strings.concat (lists.cons_ "pay_" (lists.cons_ (actDecl_no d) (lists.cons_ "_" [])))) (literals.printInt32 i)) pay)
                                (indices (lists.length (actDecl_arms d))))
                   None (fun i : Z => lists.at_ (math.sub i 1) (actDecl_arms d)).

Definition arm_chk (ds : Decls) (act : string) (n : Z) (d : ActDecl) (pay : string) : list Problem :=
  optionals.match_ (arm_find d pay)
    (lists.cons_ {| problem_point := "arm-missing"; problem_action := act; problem_at_ := lists.cons_ n [] |} [])
    (fun m : Arm =>
     match m with
     | Arm_ArmMem v_1 =>
         logic.ifElse (lists.foldl (fun a b : bool => logic.or a b) false (lists.map (fun d2 : MemDecl => eqStr (memDecl_name d2) v_1) (decls_mems ds))) []
           (lists.cons_ {| problem_point := "member-undeclared"; problem_action := act; problem_at_ := lists.cons_ n [] |} [])
     | Arm_ArmFld _ => []
     | Arm_ArmCall v_1 =>
         logic.ifElse (lists.foldl (fun a b : bool => logic.or a b) false (lists.map (fun d2 : MemDecl => eqStr (memDecl_name d2) (armCallArgs_mem v_1)) (decls_mems ds))) []
           (lists.cons_ {| problem_point := "member-undeclared"; problem_action := act; problem_at_ := lists.cons_ n [] |} [])
     end).

Lemma decl_mem_of : forall ds m, hydra.core.lib.lists.foldl (fun a b : bool => hydra.core.lib.logic.or a b) false
    (hydra.core.lib.lists.map (fun d2 : MemDecl => eqStr (memDecl_name d2) m) (decls_mems ds)) = true -> exists md, In md (decls_mems ds) /\ memDecl_name md = m.
Proof.
  intros ds m H. change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in H.
  change (hydra.core.lib.lists.map (fun d2 : MemDecl => eqStr (memDecl_name d2) m)) with (List.map (fun d2 : MemDecl => eqStr (memDecl_name d2) m)) in H.
  rewrite any_b_map in H. apply existsb_exists in H. destruct H as [md [Hi He]]. rewrite eqStr_spec in He. apply String.eqb_eq in He. exists md. split; assumption.
Qed.

Lemma arm_chk_nil : forall ds act n d pay, arm_chk ds act n d pay = [] ->
  exists arm, arm_find d pay = Some arm /\ (forall m, In m (arm_mems arm) -> exists md, In md (decls_mems ds) /\ memDecl_name md = m).
Proof.
  intros ds act n d pay H. unfold arm_chk in H. destruct (arm_find d pay) as [arm|] eqn:E; [|discriminate H].
  exists arm. split; [reflexivity|]. intros m Hm. unfold hydra.core.lib.optionals.match_ in H.
  destruct arm as [w|x|x]; simpl in Hm.
  - destruct Hm as [<-|[]]. unfold hydra.core.lib.logic.ifElse in H. destruct (hydra.core.lib.lists.foldl _ _ _) eqn:Ef; [apply decl_mem_of; exact Ef|discriminate H].
  - contradiction.
  - destruct Hm as [<-|[]]. unfold hydra.core.lib.logic.ifElse in H. destruct (hydra.core.lib.lists.foldl _ _ _) eqn:Ef; [apply decl_mem_of; exact Ef|discriminate H].
Qed.

Lemma arm_check : forall ds act rs d n ru pay, actOf ds act = Some d -> armPoints ds act rs = [] -> In (n, ru) (ixs 1 rs) -> rule_ans ru = Some (act, pay) ->
  exists arm, arm_find d pay = Some arm /\ (forall m, In m (arm_mems arm) -> exists md, In md (decls_mems ds) /\ memDecl_name md = m).
Proof.
  intros ds act rs d n ru pay Hd Hp Hin Hr.
  unfold armPoints in Hp. rewrite Hd in Hp. cbv beta iota in Hp. unfold hydra.core.lib.optionals.match_ at 1 in Hp. cbv iota in Hp.
  unfold hydra.core.lib.lists.bind in Hp.
  change (hydra.core.lib.lists.length rs) with (Z.of_nat (List.length rs)) in Hp. rewrite (indices_seq (List.length rs)) in Hp.
  rewrite zipWith_ixs in Hp. rewrite flat_map_id_map in Hp.
  specialize (flat_map_nil_in _ _ Hp _ Hin) as Hp'. clear Hp. cbv beta iota in Hp'.
  destruct ru as [u|c|c|c]; try discriminate Hr. destruct u; try discriminate Hr; injection Hr as Ha Hpay; subst.
  - change (hydra.core.lib.logic.ifElse (eqStr (rAnswerArgs_a r) (rAnswerArgs_a r)) (arm_chk ds (rAnswerArgs_a r) n d (rAnswerArgs_pay r)) [] = []) in Hp'.
    unfold hydra.core.lib.logic.ifElse in Hp'. rewrite eqStr_spec, eqb_reflx_str in Hp'. exact (arm_chk_nil _ _ _ _ _ Hp').
  - change (hydra.core.lib.logic.ifElse (eqStr (rAnswerIfArgs_a r) (rAnswerIfArgs_a r)) (arm_chk ds (rAnswerIfArgs_a r) n d (rAnswerIfArgs_pay r)) [] = []) in Hp'.
    unfold hydra.core.lib.logic.ifElse in Hp'. rewrite eqStr_spec, eqb_reflx_str in Hp'. exact (arm_chk_nil _ _ _ _ _ Hp').
Qed.

(* ------------------------------------------------------------------------------------------------ the check's points of the call's action *)
Lemma ca_of_check : forall sp h st c cx, check sp = [] -> read_call sp h st c = Some cx ->
  checkAction (ctx_decls cx) (ctx_rules cx) (ctx_act cx) (infosOf (ctx_decls cx) (ctx_rules cx)) = [].
Proof.
  intros sp h st c cx Hc Hr. destruct (read_call_ctx sp h st c cx Hr) as [Hd [Hru [Ha _]]].
  rewrite Hd, Hru. exact (check_action sp _ Hc Ha).
Qed.

Lemma arm_of_find : forall cx pay, arm_of cx pay = arm_find (ctx_act cx) pay.
Proof.
  intros cx pay. unfold arm_of, arm_find. unfold hydra.core.lib.optionals.match_. rewrite lists_find.
  assert (E : List.find (fun k => String.eqb ("pay_" ++ actDecl_no (ctx_act cx) ++ "_" ++ hydra.core.lib.literals.printInt32 k) pay) (indices (hydra.core.lib.lists.length (actDecl_arms (ctx_act cx)))) =
              List.find (fun i : Z => eqStr (strings.concat2 (strings.concat (lists.cons_ "pay_" (lists.cons_ (actDecl_no (ctx_act cx)) (lists.cons_ "_" [])))) (literals.printInt32 i)) pay)
                        (indices (lists.length (actDecl_arms (ctx_act cx))))).
  { apply find_congr. intros k. rewrite eqStr_spec. rewrite pay_name. reflexivity. }
  rewrite E. reflexivity.
Qed.

Lemma memWord_of : forall cx m, (exists md, In md (decls_mems (ctx_decls cx)) /\ memDecl_name md = m) -> exists w, memWord cx m = Some w.
Proof.
  intros cx m [md [Hi Hn]]. unfold memWord. unfold hydra.core.lib.optionals.match_. rewrite lists_find.
  destruct (List.find (fun d => eqStr (memDecl_name d) m) (decls_mems (ctx_decls cx))) as [d|] eqn:E; [eexists; reflexivity|].
  exfalso. pose proof (find_none_all _ _ E md Hi) as H. cbv beta in H. rewrite eqStr_spec, Hn, eqb_reflx_str in H. discriminate.
Qed.

Lemma answer_rule_in : forall cx q, In q (answer_rules cx) -> exists n ru, In (n, ru) (ixs 1 (ctx_rules cx)) /\ rule_ans ru = Some (actDecl_name (ctx_act cx), snd q).
Proof.
  intros cx q H. unfold answer_rules in H. apply in_flat_map in H. destruct H as [ru [Hru Hq]].
  destruct (ixs_of_in (ctx_rules cx) ru 1 Hru) as [n Hn]. exists n, ru. split; [exact Hn|].
  destruct ru as [u|c|c|c]; try (simpl in Hq; contradiction). destruct u; try (simpl in Hq; contradiction).
  - simpl in Hq. destruct (on_action cx (rAnswerArgs_a r)) eqn:E; [|contradiction]. destruct Hq as [<-|[]]. simpl. apply on_action_eq in E. rewrite E. reflexivity.
  - simpl in Hq. destruct (on_action cx (rAnswerIfArgs_a r)) eqn:E; [|contradiction]. destruct Hq as [<-|[]]. simpl. apply on_action_eq in E. rewrite E. reflexivity.
Qed.

Lemma arm_of_check : forall sp h st c cx, check sp = [] -> read_call sp h st c = Some cx ->
  forall q, In q (answer_rules cx) -> exists arm, arm_of cx (snd q) = Some arm /\ (forall m, In m (arm_mems arm) -> exists w, memWord cx m = Some w).
Proof.
  intros sp h st c cx Hc Hr q Hq. pose proof (ca_of_check sp h st c cx Hc Hr) as CA.
  destruct (read_call_facts sp h st c cx Hr) as [Hd [Hru [Hf _]]]. pose proof (actOf_ctx cx Hf) as Ha.
  destruct (answer_rule_in cx q Hq) as [n [ru [Hin Hra]]].
  assert (Hp : armPoints (ctx_decls cx) (actDecl_name (ctx_act cx)) (ctx_rules cx) = []).
  { eapply nil_sub; [exact CA|]. intros x Hx. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto. }
  destruct (arm_check _ _ _ _ _ _ _ Ha Hp Hin Hra) as [arm [Hf2 Hm]]. exists arm. rewrite arm_of_find. split; [exact Hf2|].
  intros m Hmm. apply memWord_of. exact (Hm m Hmm).
Qed.
