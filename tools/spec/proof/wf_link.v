(* wf_link.v: the check gives well-formedness (unit `spec-first: what each rule form means, the two theorems, and List checked, in Rocq`, step 5).
   `wf_of_check`: a spec the check passes is well-formed in the sense the two theorems of main.v and theorems.v are stated for, WfSpec: no
   hypothesis on the spec beyond the check's own answer. The pieces: hexcl (lits.v: two rules in force on one call are not both in force where
   the check finds them exclusive), answers_link.v (the answers), writes_link.v (the writes and the refusal rules' places, with the check's
   points refusal-off-line and record-undeclared) cover_of_check (wf_from_check.v) and meant_of_check (below: no rule of the call's action replaces with what the host allocates). Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data meaning_i reading answers iface lits lits_cover answers_link writes_link answers_cover wf_from_check theorems.
Import ListNotations.

(* a rule of the call's action that replaces with what the host allocates is a form without a meaning, and the check says so at the rule (newFormPoints) *)
Lemma new_form_at : forall ds act rs n x, In (n, Rule_PRun (Run_RDo x)) (ixs 1 rs) -> eqStr (rDoArgs_a x) act = true -> unmeant_eff (rDoArgs_eff x) = true ->
  In (Build_Problem "form-without-a-meaning" act [n] []) (newFormPoints ds act rs).
Proof.
  intros ds act rs n x Hn Ha Hu. unfold newFormPoints. unfold hydra.core.lib.lists.bind. unfold hydra.core.lib.lists.length. rewrite indices_seq.
  rewrite zipWith_ixs. rewrite flat_map_id_map. apply in_flat_map. exists (n, Rule_PRun (Run_RDo x)). split; [exact Hn|].
  cbn [snd]. cbn iota. unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or. rewrite Ha.
  destruct (rDoArgs_eff x) as [w|p|y|r|w]; try discriminate. destruct y as [v r f sr]. destruct v as [v|v], sr as [sr|sr]; cbn in Hu; try discriminate; cbn iota.
  rewrite Bool.orb_true_r. left. reflexivity.
Qed.

Lemma new_form_lat : forall ds act rs n l, In (n, Rule_PLat l) (ixs 1 rs) -> eqStr (pLatArgs_a l) act = true ->
  In (Build_Problem "form-without-a-meaning" act [n] []) (newFormPoints ds act rs).
Proof.
  intros ds act rs n l Hn Ha. unfold newFormPoints. unfold hydra.core.lib.lists.bind. unfold hydra.core.lib.lists.length. rewrite indices_seq.
  rewrite zipWith_ixs. rewrite flat_map_id_map. apply in_flat_map. exists (n, Rule_PLat l). split; [exact Hn|].
  cbn [snd]. cbn iota. unfold hydra.core.lib.logic.ifElse. rewrite Ha. left. reflexivity.
Qed.

Lemma meant_of_check : forall sp h st c cx, ActClear sp (ctx_act cx) -> read_call sp h st c = Some cx -> WfMeant cx.
Proof.
  intros sp h st c cx Hc Hr. destruct (read_call_ctx sp h st c cx Hr) as [Hd [Hru [Ha _]]].
  pose proof Hc as CA; unfold ActClear in CA.
  assert (Hin_check : forall n, In (Build_Problem "form-without-a-meaning" (actDecl_name (ctx_act cx)) [n] []) (newFormPoints (declsOf sp) (actDecl_name (ctx_act cx)) (spec_rules sp)) -> False).
  { intros n Hq. assert (Hq2 : In (Build_Problem "form-without-a-meaning" (actDecl_name (ctx_act cx)) [n] []) (checkAction (declsOf sp) (spec_rules sp) (ctx_act cx) (infosOf (declsOf sp) (spec_rules sp)))).
    { unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto. }
    rewrite CA in Hq2. contradiction. }
  split.
  - intros x Hin Hu. destruct (on_action cx (rDoArgs_a x)) eqn:Eo; [exfalso|reflexivity].
    destruct (ixs_of_rule cx _ Hin) as [n Hn]. rewrite Hru in Hn.
    apply (Hin_check n). apply new_form_at with (x := x); [exact Hn| |exact Hu]. rewrite eqStr_spec. exact Eo.
  - intros l Hin. destruct (on_action cx (pLatArgs_a l)) eqn:Eo; [exfalso|reflexivity].
    destruct (ixs_of_in _ _ 1 Hin) as [n Hn]. rewrite Hru in Hn.
    apply (Hin_check n). apply new_form_lat with (l := l); [exact Hn|]. rewrite eqStr_spec. exact Eo.
Qed.

Print Assumptions meant_of_check.

(* the call's own action is clear: the call is well-formed (its rules have their meanings, its answers are one, its writes and refusals are in their places) *)
Theorem wf_of_clear : forall sp h st c cx, ActClear sp (ctx_act cx) -> read_call sp h st c = Some cx -> WfCall cx.
Proof.
  intros sp h st c cx K Hr.
  pose proof (hexcl sp h st c cx Hr) as Hx.
  destruct (writes_link sp h st c cx K Hr Hx) as [Lr Ww].
  exact (conj Lr (conj Ww (conj (answers_link sp h st c cx K Hr Hx) (conj (cover_of_check sp h st c cx K Hr) (meant_of_check sp h st c cx K Hr))))).
Qed.
Print Assumptions wf_of_clear.

Theorem wf_of_check : forall sp, check sp = [] -> WfSpec sp.
Proof. intros sp Hc h st c cx Hr. exact (wf_of_clear sp h st c cx (clear_of_read sp h st c cx Hc Hr) Hr). Qed.
Print Assumptions wf_of_check.

(* List passes the check by computing, so it is well-formed *)
Lemma list_passes_the_check : check grace.spec_data.List = [].
Proof. vm_compute. reflexivity. Qed.
Print Assumptions list_passes_the_check.

Theorem list_wf : WfSpec grace.spec_data.List.
Proof. exact (wf_of_check _ list_passes_the_check). Qed.
Print Assumptions list_wf.
