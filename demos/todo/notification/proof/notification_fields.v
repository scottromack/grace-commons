(* Notification's Execution Contract Read 8, the fields half: where a record the call writes carries the key of the record the call
   addresses, each field no rule of the action names has the addressed record's value. Each statement is generated from
   the rules' trees (notification_effect_statements.v) and proved of the printed function by the shared proof for the form
   (fields_form, invariant_form.v). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.notification grace.notification_seam grace.notification_service.
Require Import equality refusal_form call_form invariant_form notification_effect_statements.
Import ListNotations.

(* What equal means on strings, from equality.v's statement: the lookup by key finds the first record carrying the key. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.

Theorem execution_contract_read_8_fields_deliver_holds : notification_effect_statements.execution_contract_read_8_fields_deliver grace.notification_service.deliver. Proof. fields_form. Qed.
Print Assumptions execution_contract_read_8_fields_deliver_holds.
Theorem execution_contract_read_8_fields_fail_holds : notification_effect_statements.execution_contract_read_8_fields_fail grace.notification_service.fail. Proof. fields_form. Qed.
Print Assumptions execution_contract_read_8_fields_fail_holds.
Theorem execution_contract_read_8_fields_expire_holds : notification_effect_statements.execution_contract_read_8_fields_expire grace.notification_service.expire. Proof. fields_form. Qed.
Print Assumptions execution_contract_read_8_fields_expire_holds.
