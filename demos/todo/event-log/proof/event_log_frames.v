(* Event Log's rules of the form `[Action] MUST NOT <verb>`: each statement generated from its rule's tree
   (event_log_frame_statements.v) and proved here by the shared proof for every call (frame_form, call_form.v);
   Operation 21 and Operation 26, `The business caller MUST NOT supply <x>`, by the shared proof for the caller form
   (caller_form, call_form.v, Task's). Operation 6 is proved under three laws the host owes, each a named hypothesis
   of its statement with its rule (host_laws.v): without them it is false for a runtime the seam admits (the report
   of 2026-12-02). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.event_log grace.event_log_seam grace.event_log_service.
Require Import equality refusal_form event_log_refusals call_form event_log_frame_statements.

Theorem operation_6_holds : event_log_frame_statements.operation_6. Proof. frame_form. Qed.
Theorem operation_17_holds : event_log_frame_statements.operation_17. Proof. frame_form. Qed.
Theorem operation_30_holds : event_log_frame_statements.operation_30. Proof. frame_form. Qed.
Theorem operation_21_holds : event_log_frame_statements.operation_21. Proof. caller_form. Qed.
Theorem operation_26_holds : event_log_frame_statements.operation_26. Proof. caller_form. Qed.

Print Assumptions operation_6_holds.
Print Assumptions operation_17_holds.
Print Assumptions operation_30_holds.
Print Assumptions operation_21_holds.
Print Assumptions operation_26_holds.
