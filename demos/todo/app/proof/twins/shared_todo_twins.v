(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_twins key_form key_witness shared_todo_twin_statements.
Import ListNotations. Open Scope string_scope.

Goal twin_key_readList_2_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_readList_2_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_readList_2_dropped_false : ~ twin_key_readList_2_dropped.
Proof. unfold twin_key_readList_2_dropped. refute_kept false ["valid"; "permitted"; "none"]. Qed.
Print Assumptions twin_key_readList_2_dropped_false.

Theorem twin_key_readList_2_ahead_false : ~ twin_key_readList_2_ahead.
Proof. unfold twin_key_readList_2_ahead. refute_precedes false ["valid"; "permitted"]. Qed.
Print Assumptions twin_key_readList_2_ahead_false.

Goal twin_key_readList_2_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_readList_2_value_false : ~ twin_key_readList_2_value.
Proof. unfold twin_key_readList_2_value. refute_same false ["valid"; "permitted"; "x"]. Qed.
Print Assumptions twin_key_readList_2_value_false.

Goal twin_key_readList_2_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_readList_2_read_false : ~ twin_key_readList_2_read.
Proof. unfold twin_key_readList_2_read. refute_same false ["valid"; "permitted"; "x"]. Qed.
Print Assumptions twin_key_readList_2_read_false.

