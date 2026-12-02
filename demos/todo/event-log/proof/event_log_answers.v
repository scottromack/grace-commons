(* Event Log's rules of the form `[Action] MUST answer <its answer or fields>`: each statement generated from its
   rule's tree (event_log_answer_statements.v) and proved here by the shared proof for a call (call_form.v, Task's).
   Operation 28 is stated on any landed event the condition finds, under the hypothesis Identity 5 owes (no two
   events carry one event id); Read's answer (Operation 16) is a list of events, read as membership. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.event_log grace.event_log_seam grace.event_log_service.
Require Import equality refusal_form event_log_refusals call_form event_log_answer_statements.
Import ListNotations.

Theorem operation_4_holds : event_log_answer_statements.operation_4. Proof. call_form. Qed.
Theorem operation_23_holds : event_log_answer_statements.operation_23. Proof. call_form. Qed.
Theorem operation_28_holds : event_log_answer_statements.operation_28. Proof. call_form. Qed.
Theorem operation_29_holds : event_log_answer_statements.operation_29. Proof. call_form. Qed.
Theorem operation_16_holds : event_log_answer_statements.operation_16. Proof. call_form. Qed.

Print Assumptions operation_4_holds.
Print Assumptions operation_23_holds.
Print Assumptions operation_28_holds.
Print Assumptions operation_29_holds.
Print Assumptions operation_16_holds.
