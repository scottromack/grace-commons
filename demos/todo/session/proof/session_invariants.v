(* Session's invariants: each statement generated from its invariant's rule (session_invariant_statements.v, by
   tools/grace/rocq_statements.py) and proved here by a shared proof (invariant_form.v): an invariant kept by an action that
   writes (kept_form), and Invariant 1.1, that no action changes a recorded session's own values (fields_form, which takes a
   rule of several fields). The module's other statements are not proved yet. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.session grace.session_seam grace.session_service.
Require Import equality refusal_form call_form invariant_form session_invariant_statements.
Import ListNotations.

(* What equal means on strings, from equality.v's statement: the lookup by key finds the first record carrying the key. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.

Theorem identity_5_kept_by_issue_holds : identity_5_kept_by_issue. Proof. kept_form. Qed.
Theorem identity_5_kept_by_revoke_holds : identity_5_kept_by_revoke. Proof. kept_form. Qed.
Theorem invariant_7_1_kept_by_issue_holds : invariant_7_1_kept_by_issue. Proof. kept_form. Qed.
Theorem invariant_7_1_kept_by_revoke_holds : invariant_7_1_kept_by_revoke. Proof. kept_form. Qed.
Theorem invariant_1_1_unchanging_revoke_holds : invariant_1_1_unchanging_revoke. Proof. fields_form. Qed.

Print Assumptions identity_5_kept_by_issue_holds.
Print Assumptions identity_5_kept_by_revoke_holds.
Print Assumptions invariant_7_1_kept_by_issue_holds.
Print Assumptions invariant_7_1_kept_by_revoke_holds.
Print Assumptions invariant_1_1_unchanging_revoke_holds.
