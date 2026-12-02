(* Task's rules of the form `[Action] MUST answer <its answer or fields>`: each statement generated from its
   rule's tree (task_answer_statements.v) and proved here. All five close by the shared proof for a call
   (call_form.v), the one the effect form takes, unchanged. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.task grace.task_seam grace.task_service.
Require Import task_equality refusal_form task_refusals call_form task_answer_statements.
Import ListNotations.

Theorem operation_10_holds : task_answer_statements.operation_10. Proof. call_form. Qed.
Theorem operation_51_holds : task_answer_statements.operation_51. Proof. call_form. Qed.
Theorem operation_59_holds : task_answer_statements.operation_59. Proof. call_form. Qed.
Theorem operation_55_holds : task_answer_statements.operation_55. Proof. call_form. Qed.
Theorem operation_57_holds : task_answer_statements.operation_57. Proof. call_form. Qed.

Print Assumptions operation_10_holds.
Print Assumptions operation_51_holds.
Print Assumptions operation_59_holds.
Print Assumptions operation_55_holds.
Print Assumptions operation_57_holds.
