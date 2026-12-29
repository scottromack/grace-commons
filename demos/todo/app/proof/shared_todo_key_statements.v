(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form.

(* Key check 1: read list: List's Read List, the answer at place 2 among the answers (the read list row, Bonds Key 21, Key 24); where it says the parent is absent, the step refuses not-known (Bonds Key 24, Execution Contract Refusal 3 (the row's own Read List, Bonds Key 21)); the calls after it: task Ordering's Read Order, Task's Read, Assignment's Active For, Assignment's History For, Permissions's Read, Profile's Read Profile, Permissions's Read, Profile's Read Profile, Due Date's Read, Reaction's Count, Reaction's Look Up, Profile's Read Profile, Permissions's Read, Profile's Read Profile, Calendar Time's Read, Calendar Time's Day. *)
Definition key_readList_2 : Prop :=
  key_kept grace.shared_todo_service.readList 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

(* Key check 1, call 1: task Ordering's Read Order takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_readList_2_w1 : Prop :=
  key_precedes grace.shared_todo_service.readList 2 "task Ordering"%string "Read Order"%string.

(* Key check 1, call 2: Task's Read takes the checked value, so the step makes it only with the check among the answers. *)
Definition key_readList_2_w2 : Prop :=
  key_precedes grace.shared_todo_service.readList 2 "Task"%string "Read"%string.

(* Not stated, each with why:
   read invitations: the call that takes the checked value takes it in a filter (Invitation's Read), and the key promise states the input of a call, not the field of a filter
   not printed (left to app.ts): invite; sign in with a provider; request sign up; accept and sign up; request reset; delete account; read my lists; issue agent key; App permission 10 (a deployment action); App permission 87 (a deployment action); App permission 89 (a deployment action). *)
