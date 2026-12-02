(* Event Log's rules of the form `[Action] MUST NOT <verb>`: each statement generated from its rule's tree
   (event_log_frame_statements.v) and proved here by the shared proof for every call (frame_form, call_form.v).
   Read's frame (Operation 17) is not stated: the printed read is hydra_fix of its body. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.event_log grace.event_log_seam grace.event_log_service.
Require Import equality refusal_form event_log_refusals call_form event_log_frame_statements.

Theorem operation_30_holds : event_log_frame_statements.operation_30. Proof. frame_form. Qed.

Print Assumptions operation_30_holds.
