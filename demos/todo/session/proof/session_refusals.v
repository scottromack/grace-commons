(* Session's refusals: each statement generated from its rule's tree (session_statements.v) and proved here by the
   shared proof for the refusal form (refusal_form.v). The module's other statements are not proved yet: most compare a
   session's status, and what equal means on it is printed with the atom's one outcome. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.session grace.session_seam grace.session_service.
Require Import equality refusal_form session_statements.
Import ListNotations.

(* What equal means on strings, from equality.v's statement: the lookup by key finds the first record carrying the key. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.

Theorem operation_4_holds : operation_4. Proof. refusal_form. Qed.
Theorem operation_5_holds : operation_5. Proof. refusal_form. Qed.
Theorem operation_22_holds : operation_22. Proof. refusal_form. Qed.
Theorem operation_66_holds : operation_66. Proof. refusal_form. Qed.

Print Assumptions operation_4_holds.
Print Assumptions operation_5_holds.
Print Assumptions operation_22_holds.
Print Assumptions operation_66_holds.
