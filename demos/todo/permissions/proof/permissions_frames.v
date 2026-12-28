(* Permissions' rules of the form `[Action] MUST NOT <verb>` and `The business caller MUST NOT supply <x>`: each
   statement generated from its rule's tree (permissions_frame_statements.v). Identity 4 is proved here by the shared
   proof for the caller form (caller_form, call_form.v, Task's); the other statements of the module are not proved
   yet. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.permissions grace.permissions_seam grace.permissions_service.
Require Import refusal_form call_form permissions_frame_statements.
Import ListNotations.

Theorem identity_4_holds : permissions_frame_statements.identity_4 grace.permissions_service.grant. Proof. caller_form. Qed.

Print Assumptions identity_4_holds.
