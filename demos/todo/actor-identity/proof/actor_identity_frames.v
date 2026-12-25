(* Actor Identity's rules of the form `[Action] MUST NOT <verb>` and `The business caller MUST NOT supply <x>`: each
   statement generated from its rule's tree (actor_identity_frame_statements.v). Identity 4, Identity 12 and
   Operation 26 are proved here by the shared proof for the caller form (caller_form, call_form.v, Task's); the other
   statements of the module are not proved yet. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.actor_identity grace.actor_identity_seam grace.actor_identity_service.
Require Import refusal_form call_form actor_identity_frame_statements.
Import ListNotations.

Theorem identity_4_holds : actor_identity_frame_statements.identity_4. Proof. caller_form. Qed.
Theorem identity_12_holds : actor_identity_frame_statements.identity_12. Proof. caller_form. Qed.
Theorem operation_26_holds : actor_identity_frame_statements.operation_26. Proof. caller_form. Qed.

Print Assumptions identity_4_holds.
Print Assumptions identity_12_holds.
Print Assumptions operation_26_holds.
