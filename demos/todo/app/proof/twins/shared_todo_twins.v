(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_twins key_form key_witness shared_todo_twin_statements.
Import ListNotations. Open Scope string_scope.

Goal twin_key_invite_4_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_invite_4_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_invite_4_dropped_false : ~ twin_key_invite_4_dropped.
Proof. unfold twin_key_invite_4_dropped. refute_kept true ["valid"; "x"; "permitted"; "x"; "none"]. Qed.
Print Assumptions twin_key_invite_4_dropped_false.

Theorem twin_key_invite_4_ahead_false : ~ twin_key_invite_4_ahead.
Proof. unfold twin_key_invite_4_ahead. refute_precedes true ["valid"; "x"; "permitted"; "x"]. Qed.
Print Assumptions twin_key_invite_4_ahead_false.

Goal twin_key_invite_4_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_invite_4_value_false : ~ twin_key_invite_4_value.
Proof. unfold twin_key_invite_4_value. refute_same true ["valid"; "x"; "permitted"; "x"; "x"; "none"; "x"]. Qed.
Print Assumptions twin_key_invite_4_value_false.

Goal twin_key_invite_4_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_invite_4_read_false : ~ twin_key_invite_4_read.
Proof. unfold twin_key_invite_4_read. refute_same true ["valid"; "x"; "permitted"; "x"; "x"; "none"; "x"]. Qed.
Print Assumptions twin_key_invite_4_read_false.

Goal twin_key_acceptAndSignUp_7_dropped.
Proof. Fail (solve [key_proof]). Abort.

Goal twin_key_acceptAndSignUp_7_ahead.
Proof. Fail (solve [precedes_proof]). Abort.

Theorem twin_key_acceptAndSignUp_7_dropped_false : ~ twin_key_acceptAndSignUp_7_dropped.
Proof. unfold twin_key_acceptAndSignUp_7_dropped. refute_kept false ["x"; "x"; "x"; "x"; "x"; "x"; "x"; "none"]. Qed.
Print Assumptions twin_key_acceptAndSignUp_7_dropped_false.

Theorem twin_key_acceptAndSignUp_7_ahead_false : ~ twin_key_acceptAndSignUp_7_ahead.
Proof. unfold twin_key_acceptAndSignUp_7_ahead. refute_precedes false ["x"; "x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_acceptAndSignUp_7_ahead_false.

Goal twin_key_acceptAndSignUp_7_value.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_acceptAndSignUp_7_value_false : ~ twin_key_acceptAndSignUp_7_value.
Proof. unfold twin_key_acceptAndSignUp_7_value. refute_same false ["x"; "x"; "x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_acceptAndSignUp_7_value_false.

Goal twin_key_acceptAndSignUp_7_read.
Proof. Fail (solve [same_proof]). Abort.

Theorem twin_key_acceptAndSignUp_7_read_false : ~ twin_key_acceptAndSignUp_7_read.
Proof. unfold twin_key_acceptAndSignUp_7_read. refute_same false ["x"; "x"; "x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions twin_key_acceptAndSignUp_7_read_false.

