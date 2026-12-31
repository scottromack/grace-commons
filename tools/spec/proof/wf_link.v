(* wf_link.v: the check gives well-formedness (unit `spec-first: what each rule form means, the two theorems, and List checked, in Rocq`, step 5).
   `wf_of_check`: a spec the check passes is well-formed in the sense the two theorems of main.v and theorems.v are stated for, WfSpec: no
   hypothesis on the spec beyond the check's own answer. The pieces: hexcl (lits.v: two rules in force on one call are not both in force where
   the check finds them exclusive), answers_link.v (the answers), writes_link.v (the writes and the refusal rules' places, with the check's
   points refusal-off-line and record-undeclared) and cover_of_check (wf_from_check.v). Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data meaning_i reading answers iface lits lits_cover answers_link writes_link answers_cover wf_from_check theorems.
Import ListNotations.

Theorem wf_of_check : forall sp, check sp = [] -> WfSpec sp.
Proof.
  intros sp Hc h st c cx Hr.
  pose proof (hexcl sp h st c cx Hr) as Hx.
  destruct (writes_link sp h st c cx Hc Hr Hx) as [Lr Ww].
  exact (conj Lr (conj Ww (conj (answers_link sp h st c cx Hc Hr Hx) (cover_of_check sp Hc h st c cx Hr)))).
Qed.
Print Assumptions wf_of_check.

(* List passes the check by computing, so it is well-formed *)
Lemma list_passes_the_check : check grace.spec_data.List = [].
Proof. vm_compute. reflexivity. Qed.
Print Assumptions list_passes_the_check.

Theorem list_wf : WfSpec grace.spec_data.List.
Proof. exact (wf_of_check _ list_passes_the_check). Qed.
Print Assumptions list_wf.
