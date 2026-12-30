(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form key_witness.

(* Key check 1, call 1: List's Read List is asked about the very value Invitation's Initiate takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_invite_4_w1 : Prop :=
  key_same grace.shared_todo_service.invite 4 "List"%string "Read List"%string 0 "Invitation"%string "Initiate"%string 2.

(* invite makes Invitation's Initiate on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_invite_Invitation_Initiate : Prop :=
  reached grace.shared_todo_service.invite "Invitation"%string "Initiate"%string.

(* Key check 1, call 2: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_invite_4_w2 : Prop :=
  key_same grace.shared_todo_service.invite 4 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* invite makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_invite_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.invite "list Ordering"%string "Place Item"%string.

(* invite's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_invite_4 : Prop :=
  says_absent grace.shared_todo_service.invite 4 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (4)%Z answers)) = "none"%string).

(* Key check 2, call 1: List's Read List is asked about the very value list Ordering's Place Item takes (its own argument 0, read from the bond lines and the signatures, and the same as the moves). *)
Definition value_key_acceptAndSignUp_7_w1 : Prop :=
  key_same grace.shared_todo_service.acceptAndSignUp 7 "List"%string "Read List"%string 0 "list Ordering"%string "Place Item"%string 1.

(* accept and sign up makes list Ordering's Place Item on some inputs and answers: the promise is not true of a call never made. *)
Definition reach_acceptAndSignUp_list_Ordering_Place_Item : Prop :=
  reached grace.shared_todo_service.acceptAndSignUp "list Ordering"%string "Place Item"%string.

(* accept and sign up's check (List's Read List) can say the parent is absent: the promise is not true of a check that never does. *)
Definition absent_key_acceptAndSignUp_7 : Prop :=
  says_absent grace.shared_todo_service.acceptAndSignUp 7 "List"%string "Read List"%string
    (fun rt input session injected answers => grace.shared_todo_seam.runtime_tagOf rt (hydra.core.lib.optionals.withDefault (grace.shared_todo_seam.runtime_nothing rt) (hydra.core.lib.lists.at_ (7)%Z answers)) = "none"%string).

