(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form key_witness.

(* Key check 1, call 1: List's Read List is asked about the very value task Ordering's Read Order takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_readList_2_w1 : Prop :=
  key_same grace.shared_todo_service.readList 2 "List"%string "Read List"%string 0 "task Ordering"%string "Read Order"%string 0.

(* read list makes task Ordering's Read Order on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_readList_task_Ordering_Read_Order : Prop :=
  reached grace.shared_todo_service.readList "task Ordering"%string "Read Order"%string.

(* Key check 1, call 2: List's Read List is asked about the very value Task's Read takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_readList_2_w2 : Prop :=
  key_same grace.shared_todo_service.readList 2 "List"%string "Read List"%string 0 "Task"%string "Read"%string 0.

(* read list makes Task's Read on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_readList_Task_Read : Prop :=
  reached grace.shared_todo_service.readList "Task"%string "Read"%string.

(* read list's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_readList_2 : Prop :=
  says_absent grace.shared_todo_service.readList 2 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (2)%Z answers)) = "none"%string).

