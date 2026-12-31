(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_twins key_form.

Definition twin_key_invite_4_dropped : Prop :=
  key_kept grace.shared_todo_twins.invite_4_dropped 4 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

Definition twin_key_invite_4_ahead : Prop :=
  key_precedes grace.shared_todo_twins.invite_4_ahead 4 "Invitation"%string "Initiate"%string.

Definition twin_key_invite_4_value : Prop :=
  key_same grace.shared_todo_twins.invite_4_value 4 "List"%string "Read List"%string 0 "Invitation"%string "Initiate"%string 2.

Definition twin_key_invite_4_read : Prop :=
  key_same grace.shared_todo_twins.invite_4_read 4 "List"%string "Read List"%string 0 "Invitation"%string "Initiate"%string 2.

Definition twin_key_acceptAndSignUp_7_dropped : Prop :=
  key_kept grace.shared_todo_twins.acceptAndSignUp_7_dropped 7 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (7)%Z answers)) = "none"%string).

Definition twin_key_acceptAndSignUp_7_ahead : Prop :=
  key_precedes grace.shared_todo_twins.acceptAndSignUp_7_ahead 7 "list Ordering"%string "Place Item"%string.

Definition twin_key_acceptAndSignUp_7_value : Prop :=
  key_same grace.shared_todo_twins.acceptAndSignUp_7_value 7 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

Definition twin_key_acceptAndSignUp_7_read : Prop :=
  key_same grace.shared_todo_twins.acceptAndSignUp_7_read 7 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

