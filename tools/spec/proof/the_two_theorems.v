(* the_two_theorems.v: the two theorems for every spec the check passes, and for List (unit `spec-first: what each rule form means, the two
   theorems, and List checked, in Rocq`, steps 5 and 6). main.v states them for a well-formed spec, WfSpec; wf_link.v shows that the check gives
   WfSpec with no hypothesis; here the two are put together. A spec on which the check answers nothing is well-formed. The forms they speak of
   are meaning.v's, said in the contract's words. A host is any host: no theorem here leans on a rule of the host.
   Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data theorems main wf_link.
Require meaning.
Require Import meaning_i iface writes_link.
Import ListNotations.

(* what the check says of a spec: it finds nothing wrong *)
Definition passes_the_check (sp : Spec) : Prop := check sp = [].

(* FIRST: the interpreter keeps every run rule of a spec the check passes *)
Theorem the_interpreter_keeps_every_run_rule : forall sp, passes_the_check sp ->
  meaning.keeps_every_rule sp (fun h st c => interpret sp h c st).
Proof. intros sp Hc. exact (interpreter_keeps_every_rule_in_the_contracts_words sp (wf_of_check sp Hc)). Qed.
Print Assumptions the_interpreter_keeps_every_run_rule.

(* SECOND, call by call: an outcome that keeps every run rule at a call is the interpreter's at that call *)
Theorem an_outcome_that_keeps_every_run_rule_is_the_interpreters : forall sp, passes_the_check sp -> forall h st c o,
  meaning.kept sp h st c o = true -> meaning.same_outcome sp h st c o (interpret sp h c st) = true.
Proof. intros sp Hc h st c o Hk. exact (kept_outcome_is_the_interpreters sp (wf_of_check sp Hc) h st c o Hk). Qed.
Print Assumptions an_outcome_that_keeps_every_run_rule_is_the_interpreters.

(* SECOND, for a build: a build that keeps every run rule gives the interpreter's outcome on every call *)
Theorem a_build_that_keeps_every_run_rule_gives_the_interpreters_outcome : forall sp, passes_the_check sp -> forall (b : meaning.Build),
  meaning.keeps_every_rule sp b -> forall h st c, meaning.same_outcome sp h st c (b h st c) (interpret sp h c st) = true.
Proof.
  intros sp Hc b Hb h st c. apply (an_outcome_that_keeps_every_run_rule_is_the_interpreters sp Hc h st c (b h st c)). apply Hb.
Qed.
Print Assumptions a_build_that_keeps_every_run_rule_gives_the_interpreters_outcome.

(* AT ONE CALL (step 3 of `spec-first: [Revoke] of Credential has its meaning, and both theorems are said of it`): the two theorems need of a call no
   more than that the check finds no point of the call's own action. A spec on which the check finds a point of another action keeps the run rules
   of the calls of an action it finds none of, and a build that keeps them gives the interpreter's outcome there. *)
Definition the_action_of_the_call_passes_the_check (sp : Spec) (h : Host) (st : list Stored) (c : Call) : Prop :=
  forall cx, read_call sp h st c = Some cx -> ActClear sp (ctx_act cx).

Lemma the_call_of_a_spec_the_check_passes : forall sp, passes_the_check sp -> forall h st c, the_action_of_the_call_passes_the_check sp h st c.
Proof. intros sp Hc h st c cx Hr. exact (clear_of_read sp h st c cx Hc Hr). Qed.

Lemma wf_at_of_the_call : forall sp h st c, the_action_of_the_call_passes_the_check sp h st c -> WfAt sp h st c.
Proof. intros sp h st c Hc cx Hr. exact (wf_of_clear sp h st c cx (Hc cx Hr) Hr). Qed.

(* FIRST, at one call *)
Theorem the_interpreter_keeps_every_run_rule_at : forall sp h st c, the_action_of_the_call_passes_the_check sp h st c ->
  meaning.kept sp h st c (interpret sp h c st) = true.
Proof. intros sp h st c Hc. exact (interpreter_keeps_every_rule_in_the_contracts_words_at sp h st c (wf_at_of_the_call sp h st c Hc)). Qed.
Print Assumptions the_interpreter_keeps_every_run_rule_at.

(* SECOND, at one call *)
Theorem an_outcome_that_keeps_every_run_rule_is_the_interpreters_at : forall sp h st c, the_action_of_the_call_passes_the_check sp h st c -> forall o,
  meaning.kept sp h st c o = true -> meaning.same_outcome sp h st c o (interpret sp h c st) = true.
Proof. intros sp h st c Hc o Hk. exact (kept_outcome_is_the_interpreters_at sp h st c (wf_at_of_the_call sp h st c Hc) o Hk). Qed.
Print Assumptions an_outcome_that_keeps_every_run_rule_is_the_interpreters_at.

(* List *)
Theorem list_interpreter_keeps_every_run_rule : meaning.keeps_every_rule grace.spec_data.List (fun h st c => interpret grace.spec_data.List h c st).
Proof. exact (the_interpreter_keeps_every_run_rule _ list_passes_the_check). Qed.
Print Assumptions list_interpreter_keeps_every_run_rule.

Theorem list_a_build_that_keeps_every_run_rule_gives_the_interpreters_outcome : forall (b : meaning.Build),
  meaning.keeps_every_rule grace.spec_data.List b -> forall h st c,
  meaning.same_outcome grace.spec_data.List h st c (b h st c) (interpret grace.spec_data.List h c st) = true.
Proof. exact (a_build_that_keeps_every_run_rule_gives_the_interpreters_outcome _ list_passes_the_check). Qed.
Print Assumptions list_a_build_that_keeps_every_run_rule_gives_the_interpreters_outcome.
