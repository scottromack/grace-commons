(* Assignment's invariants kept by [Assign] and [Recall], each tried once by the shared proof for the form (`kept_form`,
   invariant_form.v): Invariant 1.1 (one active assignment for a task), 6.1, 8.1 and 8.2, the statements of
   assignment_invariant_statements.v, proved of the printed functions. What `kept_form` does not close stays in
   assignment_open_statements.txt: the same four for [Recall For Task], [Release] and [Reassign] (a write of one record
   for each of many, or a call whose records the form does not take apart yet), and Invariant 2.1's unchanging field for
   [Recall] and [Reassign]. Unit `proof: an invariant about two instants takes the contract's clock rule, and four rules shown false are
   proved`, step 3. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.assignment grace.assignment_seam grace.assignment_service.
Require Import equality refusal_form call_form invariant_form assignment_value_sets assignment_answer_statements assignment_invariant_statements.
Import ListNotations.
Open Scope string_scope.

(* What equal means on strings, from equality.v's statement: the lookup by key finds the first record carrying the key. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.

Theorem invariant_1_1_kept_by_assign_holds : invariant_1_1_kept_by_assign grace.assignment_service.assign. Proof. kept_form. Qed.
Theorem invariant_1_1_kept_by_recall_holds : invariant_1_1_kept_by_recall grace.assignment_service.recall. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_assign_holds : invariant_6_1_kept_by_assign grace.assignment_service.assign. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_recall_holds : invariant_6_1_kept_by_recall grace.assignment_service.recall. Proof. kept_form. Qed.
Theorem invariant_8_1_kept_by_assign_holds : invariant_8_1_kept_by_assign grace.assignment_service.assign. Proof. kept_form. Qed.
Theorem invariant_8_1_kept_by_recall_holds : invariant_8_1_kept_by_recall grace.assignment_service.recall. Proof. kept_form. Qed.
Theorem invariant_8_2_kept_by_assign_holds : invariant_8_2_kept_by_assign grace.assignment_service.assign. Proof. kept_form. Qed.
Theorem invariant_8_2_kept_by_recall_holds : invariant_8_2_kept_by_recall grace.assignment_service.recall. Proof. kept_form. Qed.

Print Assumptions invariant_1_1_kept_by_assign_holds.
Print Assumptions invariant_1_1_kept_by_recall_holds.
Print Assumptions invariant_6_1_kept_by_assign_holds.
Print Assumptions invariant_6_1_kept_by_recall_holds.
Print Assumptions invariant_8_1_kept_by_assign_holds.
Print Assumptions invariant_8_1_kept_by_recall_holds.
Print Assumptions invariant_8_2_kept_by_assign_holds.
Print Assumptions invariant_8_2_kept_by_recall_holds.
