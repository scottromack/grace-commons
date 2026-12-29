(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form.

(* Not stated, each with why:
   read invitations: the call that takes the checked value takes it in a filter (Invitation's Read), and the key promise states the input of a call, not the field of a filter
   not printed (left to app.ts): invite; sign in with a provider; request sign up; accept and sign up; request reset; delete account; read my lists; issue agent key; App permission 10 (a deployment action); App permission 87 (a deployment action); App permission 89 (a deployment action). *)
