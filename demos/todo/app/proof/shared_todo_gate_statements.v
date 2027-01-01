(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form gate_form gate_witness.
Import ListNotations. Open Scope string_scope.

(* Not stated, each with why:
   issue agent key: the need names it, and the issue agent key row: Credential's Revoke of `each effective-active one`: no value the row's words name
   not printed (left to app.ts): sign in with a provider; delete account; read my lists; issue agent key; App permission 10 (a deployment action); App permission 87 (a deployment action); App permission 89 (a deployment action). *)
