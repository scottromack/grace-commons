(* wf_from_check.v: the parts of `WfSpec` that the check gives, as they are proved. Written by hand, once.
   Here: the cover, WfCover (answers_cover.v). *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data meaning_i reading answers iface lits lits_cover answers_link answers_cover theorems.

Import ListNotations.
Theorem cover_of_check : forall sp h st c cx, ActClear sp (ctx_act cx) ->
  read_call sp h st c = Some cx -> WfCover cx.
Proof.
  intros sp h st c cx Hc Er. exact (answers_cover sp h st c cx Hc Er).
Qed.
Print Assumptions cover_of_check.
