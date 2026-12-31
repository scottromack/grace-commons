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

   OWED TO THE CHECK: "an outcome with an answer is an answer some rule that holds gives" (`meaning.keeps_answers_only`) is no line of meaning.v's: it
   follows from the check (some answer rule holds on every call) and the rules kept, and that is a lemma still to be proved (unit step 4a, bullet 4).
   Until it is, the second theorem takes it as the premise `answers_only sp h st c o`, named so that nothing else is hidden in it. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp reading answers writes.
Require meaning meaning_i bridge.
Require Import meaning_i theorems.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

Definition answers_only (sp : Spec) (h : Host) (st : list Stored) (c : Call) (o : Outcome) : Prop :=
  match meaning.read_call sp h st c with Some cx => meaning.keeps_answers_only cx o = true | None => True end.

Lemma kept_is_i : forall sp h st c o, meaning.kept sp h st c o = true -> answers_only sp h st c o -> meaning_i.kept sp h st c o = true.
Proof.
  intros sp h st c o Hk Ha. rewrite bridge.kept_is. rewrite Hk. unfold answers_only in Ha. rewrite bridge.read_call_is in Ha.
  destruct (meaning_i.read_call sp h st c) as [cx|]; [|reflexivity]. rewrite <- bridge.keeps_answers_only_is. rewrite Ha. reflexivity.
Qed.

Theorem interpreter_keeps_every_rule_in_the_contracts_words : forall sp, WfSpec sp -> meaning.keeps_every_rule sp (fun h st c => interpret sp h c st).
Proof.
  intros sp Wf h st c. pose proof (interpreter_keeps_every_rule sp Wf h st c) as H. rewrite bridge.kept_is in H.
  apply andb_prop in H. exact (proj1 H).
Qed.
Print Assumptions interpreter_keeps_every_rule_in_the_contracts_words.

Lemma call_outcome_i : forall sp, WfSpec sp -> forall h st c o, meaning_i.kept sp h st c o = true ->
  meaning_i.same_outcome sp h st c o (interpret sp h c st) = true.
Proof.
  intros sp Wf h st c o Hk. unfold same_outcome.
  destruct (read_call sp h st c) as [cx|] eqn:Er.
  - rewrite (interpret_some sp h c st cx Er). pose proof (Wf h st c cx Er) as W. destruct W as [Wr [Ww Wa]].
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

Theorem kept_outcome_is_the_interpreters : forall sp, WfSpec sp -> forall h st c o,
  meaning.kept sp h st c o = true -> answers_only sp h st c o -> meaning.same_outcome sp h st c o (interpret sp h c st) = true.
Proof.
  intros sp Wf h st c o Hk Ha. rewrite bridge.same_outcome_is. apply call_outcome_i; [exact Wf|]. apply kept_is_i; assumption.
Qed.
Print Assumptions kept_outcome_is_the_interpreters.

Theorem keeping_every_rule_gives_the_interpreters_outcome_in_the_contracts_words : forall sp, WfSpec sp -> forall (b : meaning.Build),
  meaning.keeps_every_rule sp b -> (forall h st c, answers_only sp h st c (b h st c)) ->
  forall h st c, meaning.same_outcome sp h st c (b h st c) (interpret sp h c st) = true.
Proof. intros sp Wf b Hb Ha h st c. apply kept_outcome_is_the_interpreters; [exact Wf|apply Hb|apply Ha]. Qed.
Print Assumptions keeping_every_rule_gives_the_interpreters_outcome_in_the_contracts_words.
