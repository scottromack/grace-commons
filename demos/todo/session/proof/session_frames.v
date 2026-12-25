(* Session's rules of the form `[Action] MUST NOT <verb>`: each statement generated from its rule's tree
   (session_frame_statements.v). Identity 14 is proved here by the shared proof for the caller form (caller_form,
   call_form.v, Task's); the other statements of the module are not proved yet. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.session grace.session_seam grace.session_service.
Require Import refusal_form call_form session_frame_statements.
Import ListNotations.

Theorem identity_14_holds : session_frame_statements.identity_14. Proof. caller_form. Qed.

Print Assumptions identity_14_holds.
