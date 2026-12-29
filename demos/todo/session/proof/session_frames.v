(* Session's rules of the form `[Action] MUST NOT <verb>`: each statement generated from its rule's tree
   (session_frame_statements.v). Identity 14 is proved here by the shared proof for the caller form (caller_form,
   call_form.v, Task's), and Operation 20 and 39 by the one for the frame form (frame_form, the same file); Operation 74
   is not proved yet. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.session grace.session_seam grace.session_service.
Require Import equality refusal_form call_form session_frame_statements.
Import ListNotations.

(* What equal means on strings, from equality.v's statement: the lookup by key finds the first record carrying the key. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.

Theorem identity_14_holds : session_frame_statements.identity_14. Proof. caller_form. Qed.
Theorem operation_20_holds : session_frame_statements.operation_20. Proof. frame_form. Qed.
Theorem operation_39_holds : session_frame_statements.operation_39. Proof. frame_form. Qed.

Print Assumptions identity_14_holds.
Print Assumptions operation_20_holds.
Print Assumptions operation_39_holds.
