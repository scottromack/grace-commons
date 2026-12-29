(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_twins key_form.

Definition twin_key_readList_2_dropped : Prop :=
  key_kept grace.shared_todo_twins.readList_2_dropped 2 (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

Definition twin_key_readList_2_ahead : Prop :=
  key_precedes grace.shared_todo_twins.readList_2_ahead 2 "task Ordering"%string "Read Order"%string.

Definition twin_key_readList_2_value : Prop :=
  key_same grace.shared_todo_twins.readList_2_value 2 "List"%string "Read List"%string 0 "task Ordering"%string "Read Order"%string 0.

Definition twin_key_readList_2_read : Prop :=
  key_same grace.shared_todo_twins.readList_2_read 2 "List"%string "Read List"%string 0 "task Ordering"%string "Read Order"%string 0.

