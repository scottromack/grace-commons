(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form.

(* Key check 1: invite: List's Read List, the answer at place 4 among the answers (Invitation's key need of list id that pairs invitations, Bonds Key 22); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (Invitation's key need of list id that pairs invitations, Bonds Key 22)); the calls after it: Profile's Find By Email, Actor Identity's Mint Actor Id, Invitation's Initiate, Notification's Create, list Ordering's Place Item. *)
Definition key_invite_4 : Prop :=
  key_kept grace.shared_todo_service.invite 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

(* Key check 1, call 1: Invitation's Initiate takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_invite_4_w1 : Prop :=
  key_precedes grace.shared_todo_service.invite 4 "Invitation"%string "Initiate"%string.

(* Key check 1, call 2: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_invite_4_w2 : Prop :=
  key_precedes grace.shared_todo_service.invite 4 "list Ordering"%string "Place Item"%string.

(* Key check 2: accept and sign up: List's Read List, the answer at place 7 among the answers (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7)); the calls after it: list Ordering's Place Item, Credential's Verify. *)
Definition key_acceptAndSignUp_7 : Prop :=
  key_kept grace.shared_todo_service.acceptAndSignUp 7 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (7)%Z answers)) = "none"%string).

(* Key check 2, call 1: list Ordering's Place Item takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_acceptAndSignUp_7_w1 : Prop :=
  key_precedes grace.shared_todo_service.acceptAndSignUp 7 "list Ordering"%string "Place Item"%string.

(* Not stated, each with why:
   not printed (left to app.ts): sign in with a provider; delete account; read my lists; issue agent key; App permission 10 (a deployment action); App permission 87 (a deployment action); App permission 89 (a deployment action). *)
