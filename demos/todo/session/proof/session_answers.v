(* Session's answers: each statement generated from its rule's tree (session_answer_statements.v) and proved here by the
   shared proof for the form (call_form.v). The module's other statements are not proved yet. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.session grace.session_seam grace.session_service.
Require Import equality refusal_form call_form session_answer_statements.
Import ListNotations.

(* What equal means on strings, from equality.v's statement: the lookup by key finds the first record carrying the key. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.

Theorem operation_14_holds : operation_14. Proof. call_form. Qed.
Theorem operation_73_holds : operation_73. Proof. call_form. Qed.

Print Assumptions operation_14_holds.
Print Assumptions operation_73_holds.
