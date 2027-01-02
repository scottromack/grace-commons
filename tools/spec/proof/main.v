(* main.v: the two theorems, stated on meaning.v's words (unit `spec-first: what each rule form means, the two theorems, and List checked, in
   Rocq`, steps 4a, 4c and 5). meaning.v says each form of a run rule with its judgments said again in the contract's words (judge_inputs.v,
   judge_cond.v, judge_new.v); the proofs of theorems.v are built on meaning_i.v (the interpreter's own judgments); bridge.v shows the two kept
   exactly alike (`kept_is`). Written by hand, once.

   THE FIRST THEOREM. For a well-formed spec, the interpreter keeps every run rule of the spec, on every host, store and call:
   `interpreter_keeps_every_rule`.

   THE SECOND THEOREM, call by call. For a well-formed spec, any outcome that keeps every run rule of the spec on a call is the interpreter's outcome
   on that call (the same refusal, or the same answer and writes that leave every record as the interpreter's do): `kept_outcome_is_the_interpreters`.
   It holds of an outcome `o` of a call, not of a whole build: a build that keeps every rule on every call gives the interpreter's outcome on every call is
   its corollary `keeping_every_rule_gives_the_interpreters_outcome`.

   NO PREMISE ON THE ANSWER. "An outcome with an answer is an answer some rule that holds gives" (`meaning.keeps_answers_only`) is no line of meaning.v's:
   it follows from the answer rules kept and from the cover (some answer rule holds on every call), which the check gives (answers_cover.v). WfSpec
   carries the cover as its fourth conjunct, `WfCover`; wf_from_check.v's `cover_of_check` proves it from the check. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp reading answers writes.
Require meaning meaning_i bridge.
Require Import meaning_i theorems answers_cover.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* what the second theorem would have to be told, and now is not: that the outcome's answer is one some rule that holds gives follows from the
   rules kept and the cover (answers_cover.v, `answers_only_of_cover`) *)
Lemma answers_only_derived : forall sp h st c o cx, meaning_i.read_call sp h st c = Some cx -> WfCover cx ->
  meaning.kept sp h st c o = true -> meaning_i.keeps_answers_only cx o = true.
Proof.
  intros sp h st c o cx Er Wcv Hk. destruct o as [w|a|u]; [reflexivity| |];
  (apply answers_only_of_cover; [reflexivity| |exact Wcv]; intros ru Hin _;
   unfold meaning.kept in Hk; rewrite bridge.read_call_is, Er in Hk; apply andb_prop in Hk; destruct Hk as [Hk _];
   rewrite forallb_forall in Hk; rewrite <- bridge.keeps_rule_is; apply Hk, Hin).
Qed.

Lemma kept_is_i : forall sp h st c, WfAt sp h st c -> forall o, meaning.kept sp h st c o = true -> meaning_i.kept sp h st c o = true.
Proof.
  intros sp h st c Wf o Hk. rewrite bridge.kept_is. rewrite Hk.
  destruct (meaning_i.read_call sp h st c) as [cx|] eqn:Er; [|reflexivity]. destruct (Wf cx Er) as [_ [_ [_ [Wcv _]]]].
  rewrite (answers_only_derived sp h st c o cx Er Wcv Hk). reflexivity.
Qed.

Theorem interpreter_keeps_every_rule_in_the_contracts_words_at : forall sp h st c, WfAt sp h st c -> meaning.kept sp h st c (interpret sp h c st) = true.
Proof.
  intros sp h st c Wf. pose proof (interpreter_keeps_every_rule_at sp h st c Wf) as H. rewrite bridge.kept_is in H.
  apply andb_prop in H. exact (proj1 H).
Qed.
Print Assumptions interpreter_keeps_every_rule_in_the_contracts_words_at.

Theorem interpreter_keeps_every_rule_in_the_contracts_words : forall sp, WfSpec sp -> meaning.keeps_every_rule sp (fun h st c => interpret sp h c st).
Proof. intros sp Wf h st c. exact (interpreter_keeps_every_rule_in_the_contracts_words_at sp h st c (Wf h st c)). Qed.
Print Assumptions interpreter_keeps_every_rule_in_the_contracts_words.

Lemma call_outcome_i : forall sp h st c, WfAt sp h st c -> forall o, meaning_i.kept sp h st c o = true ->
  meaning_i.same_outcome sp h st c o (interpret sp h c st) = true.
Proof.
  intros sp h st c Wf o Hk. unfold same_outcome.
  destruct (read_call sp h st c) as [cx|] eqn:Er.
  - rewrite (interpret_some sp h c st cx Er). pose proof (Wf cx Er) as W. destruct W as [Wr [Ww [Wa [Wcv Wm]]]].
    destruct (kept_parts sp h st c _ cx Er Hk) as [Hrules Hlines]. destruct (lines_parts _ _ Hlines) as [Hrl [Hwn Hao]].
    destruct o as [w|a|u].
    + unfold run_cx. rewrite (refused_agree cx w Hrl). apply eqb_reflx_str.
    + assert (Hno : forall w, Outcome_Answered a <> Outcome_Refused w) by (intros w H; discriminate).
      pose proof (unrefused_agree cx _ Hno Hrl) as Hu. rewrite (run_cx_none cx Hu).
      pose proof (answers_complete cx (Outcome_Answered a) (Hpay_of cx Ww) eq_refl (fun ru Hin _ => Hrules ru Hin) Hao) as Hc.
      pose proof (writes_complete cx (Outcome_Answered a) Ww eq_refl Hwn) as Hw.
      unfold oI in *. destruct (answerOf cx (writesOf cx)) as [ans|]; [|discriminate Hc].
      simpl in Hc, Hw |- *. rewrite Hc, Hw. reflexivity.
    + assert (Hno : forall w, Outcome_Unreadable u <> Outcome_Refused w) by (intros w H; discriminate).
      pose proof (unrefused_agree cx _ Hno Hrl) as Hu. rewrite (run_cx_none cx Hu).
      pose proof (answers_complete cx (Outcome_Unreadable u) (Hpay_of cx Ww) eq_refl (fun ru Hin _ => Hrules ru Hin) Hao) as Hc.
      unfold oI in *. destruct (answerOf cx (writesOf cx)) as [ans|]; [discriminate Hc|reflexivity].
  - rewrite (interpret_none sp h c st Er). unfold kept in Hk. rewrite Er in Hk. rewrite Hk. reflexivity.
Qed.

Theorem kept_outcome_is_the_interpreters_at : forall sp h st c, WfAt sp h st c -> forall o,
  meaning.kept sp h st c o = true -> meaning.same_outcome sp h st c o (interpret sp h c st) = true.
Proof.
  intros sp h st c Wf o Hk. rewrite bridge.same_outcome_is. apply call_outcome_i; [exact Wf|]. apply kept_is_i; assumption.
Qed.
Print Assumptions kept_outcome_is_the_interpreters_at.

Theorem kept_outcome_is_the_interpreters : forall sp, WfSpec sp -> forall h st c o,
  meaning.kept sp h st c o = true -> meaning.same_outcome sp h st c o (interpret sp h c st) = true.
Proof. intros sp Wf h st c o Hk. exact (kept_outcome_is_the_interpreters_at sp h st c (Wf h st c) o Hk). Qed.
Print Assumptions kept_outcome_is_the_interpreters.

Theorem keeping_every_rule_gives_the_interpreters_outcome_in_the_contracts_words : forall sp, WfSpec sp -> forall (b : meaning.Build),
  meaning.keeps_every_rule sp b ->
  forall h st c, meaning.same_outcome sp h st c (b h st c) (interpret sp h c st) = true.
Proof. intros sp Wf b Hb h st c. apply kept_outcome_is_the_interpreters; [exact Wf|apply Hb]. Qed.
Print Assumptions keeping_every_rule_gives_the_interpreters_outcome_in_the_contracts_words.
