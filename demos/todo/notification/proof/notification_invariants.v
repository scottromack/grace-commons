(* Notification's invariants kept by its four writers, each tried once by the shared proof for the form (`kept_form`,
   invariant_form.v): the statements of notification_invariant_statements.v that close, proved of the printed functions.
   What `kept_form` does not close stays in notification_open_statements.txt: Invariant 3.1 by [Deliver], [Fail] and
   [Expire]; Invariant 4.2 by [Fail] and [Expire]; Invariant 4.4 by [Deliver] and [Expire]; Invariant 4.6 by [Deliver] and
   [Fail] (a record the call writes in another state than the invariant's, whose optional fields the form does not take
   apart yet). Invariant 8.1 by [Deliver], 8.2 by [Fail] and 8.3 by [Expire] take the contract's clock rule (Execution
   Contract Logic confinement 24, law 5 of host_laws.v) as the host owes it. Unit `atom: Notification cites the
   contract's clock rule, and its folder is printed again`, step 3. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.notification grace.notification_seam grace.notification_service.
Require Import equality refusal_form call_form invariant_form notification_value_sets notification_invariant_statements.
Import ListNotations.
Open Scope string_scope.

(* What equal and gt mean on the two types the rules compare, from equality.v's statements. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

Theorem identity_5_kept_by_create_holds : identity_5_kept_by_create grace.notification_service.create. Proof. kept_form. Qed.
Theorem identity_5_kept_by_deliver_holds : identity_5_kept_by_deliver grace.notification_service.deliver. Proof. kept_form. Qed.
Theorem identity_5_kept_by_fail_holds : identity_5_kept_by_fail grace.notification_service.fail. Proof. kept_form. Qed.
Theorem identity_5_kept_by_expire_holds : identity_5_kept_by_expire grace.notification_service.expire. Proof. kept_form. Qed.
Theorem invariant_3_1_kept_by_create_holds : invariant_3_1_kept_by_create grace.notification_service.create. Proof. kept_form. Qed.
Theorem invariant_4_2_kept_by_create_holds : invariant_4_2_kept_by_create grace.notification_service.create. Proof. kept_form. Qed.
Theorem invariant_4_2_kept_by_deliver_holds : invariant_4_2_kept_by_deliver grace.notification_service.deliver. Proof. kept_form. Qed.
Theorem invariant_4_4_kept_by_create_holds : invariant_4_4_kept_by_create grace.notification_service.create. Proof. kept_form. Qed.
Theorem invariant_4_4_kept_by_fail_holds : invariant_4_4_kept_by_fail grace.notification_service.fail. Proof. kept_form. Qed.
Theorem invariant_4_6_kept_by_create_holds : invariant_4_6_kept_by_create grace.notification_service.create. Proof. kept_form. Qed.
Theorem invariant_4_6_kept_by_expire_holds : invariant_4_6_kept_by_expire grace.notification_service.expire. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_create_holds : invariant_6_1_kept_by_create grace.notification_service.create. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_deliver_holds : invariant_6_1_kept_by_deliver grace.notification_service.deliver. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_fail_holds : invariant_6_1_kept_by_fail grace.notification_service.fail. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_expire_holds : invariant_6_1_kept_by_expire grace.notification_service.expire. Proof. kept_form. Qed.
Theorem invariant_8_1_kept_by_create_holds : invariant_8_1_kept_by_create grace.notification_service.create. Proof. kept_form. Qed.
Theorem invariant_8_1_kept_by_deliver_holds : invariant_8_1_kept_by_deliver grace.notification_service.deliver. Proof. kept_form. Qed.
Theorem invariant_8_1_kept_by_fail_holds : invariant_8_1_kept_by_fail grace.notification_service.fail. Proof. kept_form. Qed.
Theorem invariant_8_1_kept_by_expire_holds : invariant_8_1_kept_by_expire grace.notification_service.expire. Proof. kept_form. Qed.
Theorem invariant_8_2_kept_by_create_holds : invariant_8_2_kept_by_create grace.notification_service.create. Proof. kept_form. Qed.
Theorem invariant_8_2_kept_by_deliver_holds : invariant_8_2_kept_by_deliver grace.notification_service.deliver. Proof. kept_form. Qed.
Theorem invariant_8_2_kept_by_fail_holds : invariant_8_2_kept_by_fail grace.notification_service.fail. Proof. kept_form. Qed.
Theorem invariant_8_2_kept_by_expire_holds : invariant_8_2_kept_by_expire grace.notification_service.expire. Proof. kept_form. Qed.
Theorem invariant_8_3_kept_by_create_holds : invariant_8_3_kept_by_create grace.notification_service.create. Proof. kept_form. Qed.
Theorem invariant_8_3_kept_by_deliver_holds : invariant_8_3_kept_by_deliver grace.notification_service.deliver. Proof. kept_form. Qed.
Theorem invariant_8_3_kept_by_fail_holds : invariant_8_3_kept_by_fail grace.notification_service.fail. Proof. kept_form. Qed.
Theorem invariant_8_3_kept_by_expire_holds : invariant_8_3_kept_by_expire grace.notification_service.expire. Proof. kept_form. Qed.

Print Assumptions identity_5_kept_by_create_holds.
Print Assumptions identity_5_kept_by_deliver_holds.
Print Assumptions identity_5_kept_by_fail_holds.
Print Assumptions identity_5_kept_by_expire_holds.
Print Assumptions invariant_3_1_kept_by_create_holds.
Print Assumptions invariant_4_2_kept_by_create_holds.
Print Assumptions invariant_4_2_kept_by_deliver_holds.
Print Assumptions invariant_4_4_kept_by_create_holds.
Print Assumptions invariant_4_4_kept_by_fail_holds.
Print Assumptions invariant_4_6_kept_by_create_holds.
Print Assumptions invariant_4_6_kept_by_expire_holds.
Print Assumptions invariant_6_1_kept_by_create_holds.
Print Assumptions invariant_6_1_kept_by_deliver_holds.
Print Assumptions invariant_6_1_kept_by_fail_holds.
Print Assumptions invariant_6_1_kept_by_expire_holds.
Print Assumptions invariant_8_1_kept_by_create_holds.
Print Assumptions invariant_8_1_kept_by_deliver_holds.
Print Assumptions invariant_8_1_kept_by_fail_holds.
Print Assumptions invariant_8_1_kept_by_expire_holds.
Print Assumptions invariant_8_2_kept_by_create_holds.
Print Assumptions invariant_8_2_kept_by_deliver_holds.
Print Assumptions invariant_8_2_kept_by_fail_holds.
Print Assumptions invariant_8_2_kept_by_expire_holds.
Print Assumptions invariant_8_3_kept_by_create_holds.
Print Assumptions invariant_8_3_kept_by_deliver_holds.
Print Assumptions invariant_8_3_kept_by_fail_holds.
Print Assumptions invariant_8_3_kept_by_expire_holds.
