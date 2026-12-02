(* Event Log's rules of the form `IF <condition> THEN [Action] MUST answer <refusal>`: each statement generated from
   its rule's tree (event_log_statements.v, by tools/grace/rocq_statements.py) and proved here against the function
   Hydra's coder printed, by the form's one proof (refusal_form.v, Task's). It rests on equality.v and on Hydra's
   library. Read's Operation 15 is stated by the query's own malformed test (isMalformedQuery), the runtime's piece for
   an input whose Term says what makes it malformed. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.optionals.
Require Import grace.event_log grace.event_log_seam grace.event_log_service.
Require Import equality event_log_statements refusal_form.

(* What equal and gt mean on the two types Event Log's rules compare, from equality.v's statements. *)
#[export] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[export] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

Theorem operation_5_holds : event_log_statements.operation_5. Proof. refusal_form. Qed.
Theorem operation_22_holds : event_log_statements.operation_22. Proof. refusal_form. Qed.
Theorem operation_25_holds : event_log_statements.operation_25. Proof. refusal_form. Qed.
Theorem operation_15_holds : event_log_statements.operation_15. Proof. refusal_form. Qed.
Theorem operation_27_holds : event_log_statements.operation_27. Proof. refusal_form. Qed.

Print Assumptions operation_5_holds.
Print Assumptions operation_22_holds.
Print Assumptions operation_25_holds.
Print Assumptions operation_15_holds.
Print Assumptions operation_27_holds.
