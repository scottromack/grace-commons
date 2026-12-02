(* Event Log's rules of the form `[Action] MUST <effect>`: each statement generated from its rule's tree
   (event_log_effect_statements.v) and proved here by the shared proof for a call (call_form.v, Task's).
   The instances of what equal and gt mean come from event_log_refusals.v. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.event_log grace.event_log_seam grace.event_log_service.
Require Import equality refusal_form event_log_refusals call_form event_log_effect_statements.
Import ListNotations.

Theorem state_6_holds : event_log_effect_statements.state_6. Proof. call_form. Qed.
Theorem state_10_holds : event_log_effect_statements.state_10. Proof. call_form. Qed.
Theorem operation_1_holds : event_log_effect_statements.operation_1. Proof. call_form. Qed.
Theorem operation_2_holds : event_log_effect_statements.operation_2. Proof. call_form. Qed.
Theorem operation_24_holds : event_log_effect_statements.operation_24. Proof. call_form. Qed.

Print Assumptions state_6_holds.
Print Assumptions state_10_holds.
Print Assumptions operation_1_holds.
Print Assumptions operation_2_holds.
Print Assumptions operation_24_holds.
