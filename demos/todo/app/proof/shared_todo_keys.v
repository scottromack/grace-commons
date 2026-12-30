(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form shared_todo_key_statements.

Theorem key_invite_4_holds : key_invite_4.
Proof. key_proof. Qed.
Print Assumptions key_invite_4_holds.

Theorem key_invite_4_w1_holds : key_invite_4_w1.
Proof. precedes_proof. Qed.
Print Assumptions key_invite_4_w1_holds.

Theorem key_invite_4_w2_holds : key_invite_4_w2.
Proof. precedes_proof. Qed.
Print Assumptions key_invite_4_w2_holds.

Theorem key_acceptAndSignUp_7_holds : key_acceptAndSignUp_7.
Proof. key_proof. Qed.
Print Assumptions key_acceptAndSignUp_7_holds.

Theorem key_acceptAndSignUp_7_w1_holds : key_acceptAndSignUp_7_w1.
Proof. precedes_proof. Qed.
Print Assumptions key_acceptAndSignUp_7_w1_holds.

