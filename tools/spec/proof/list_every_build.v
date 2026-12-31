(* list_every_build.v: a call of List that a build answers by the rules is refused or answered, on every store a history of such builds leaves
   (unit `spec-first: what is proved of List's histories holds of every build that keeps its rules`, step 5). From list_total.v (the interpreter answers
   or refuses on every State 1 store) and the second theorem call by call (an outcome that keeps every rule is the interpreter's). Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_data meaning_i reading list_history list_total.
Require meaning bridge the_two_theorems.
Require Import wf_link.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

Theorem list_every_build_total : forall st lg, Hist st lg -> forall h c o, In (call_action c) list_actions ->
  meaning.kept lst h st c o = true -> (exists w, o = Outcome_Refused w) \/ (exists a, o = Outcome_Answered a).
Proof.
  intros st lg H h c o Hn Hk.
  pose proof (the_two_theorems.an_outcome_that_keeps_every_run_rule_is_the_interpreters lst list_passes_the_check h st c o Hk) as Hso.
  rewrite bridge.same_outcome_is in Hso. unfold meaning_i.same_outcome in Hso.
  destruct (read_exists h st c Hn) as [cx Er]. rewrite Er in Hso.
  destruct o as [w|a|u]; [left; exists w; reflexivity|right; exists a; reflexivity|exfalso].
  destruct (list_total_on_histories st lg H h c Hn) as [[w E]|[ans [ws E]]]; rewrite E in Hso; simpl in Hso; discriminate.
Qed.
Print Assumptions list_every_build_total.
