(* Task's invariants kept by every action that writes: each statement generated from its invariant's rule
   (task_invariant_statements.v, by tools/grace/rocq_statements.py) and proved here against the function Hydra's coder
   printed. Every one closes by the shared proof for the form (invariant_form.v): Invariant 7.1 by [Edit] and 7.2 and 7.3
   by [Complete] under the clock's law (host_laws.v, 5: Execution Contract Logic confinement 24, which Term now cites),
   since the call stamps its own reading beside an instant the read holds, and 7.3 by [Edit] where State 14 holds of the
   read, which every action keeps. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.task grace.task_seam grace.task_service.
Require Import task_equality refusal_form task_refusals call_form invariant_form task_answer_statements task_invariant_statements.
Import ListNotations.

(* By the shared proof for the form. *)
Theorem identity_5_kept_by_add_holds : identity_5_kept_by_add. Proof. kept_form. Qed.
Theorem identity_5_kept_by_edit_holds : identity_5_kept_by_edit. Proof. kept_form. Qed.
Theorem identity_5_kept_by_complete_holds : identity_5_kept_by_complete. Proof. kept_form. Qed.
Theorem identity_5_kept_by_reopen_holds : identity_5_kept_by_reopen. Proof. kept_form. Qed.
Theorem identity_5_kept_by_delete_holds : identity_5_kept_by_delete. Proof. kept_form. Qed.
Theorem identity_5_kept_by_delete_list_tasks_holds : identity_5_kept_by_delete_list_tasks. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_add_holds : invariant_6_1_kept_by_add. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_edit_holds : invariant_6_1_kept_by_edit. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_complete_holds : invariant_6_1_kept_by_complete. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_reopen_holds : invariant_6_1_kept_by_reopen. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_delete_holds : invariant_6_1_kept_by_delete. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_delete_list_tasks_holds : invariant_6_1_kept_by_delete_list_tasks. Proof. kept_form. Qed.
Theorem invariant_7_1_kept_by_add_holds : invariant_7_1_kept_by_add. Proof. kept_form. Qed.
Theorem invariant_7_1_kept_by_complete_holds : invariant_7_1_kept_by_complete. Proof. kept_form. Qed.
Theorem invariant_7_1_kept_by_reopen_holds : invariant_7_1_kept_by_reopen. Proof. kept_form. Qed.
Theorem invariant_7_1_kept_by_delete_holds : invariant_7_1_kept_by_delete. Proof. kept_form. Qed.
Theorem invariant_7_1_kept_by_delete_list_tasks_holds : invariant_7_1_kept_by_delete_list_tasks. Proof. kept_form. Qed.
Theorem invariant_7_2_kept_by_add_holds : invariant_7_2_kept_by_add. Proof. kept_form. Qed.
Theorem invariant_7_2_kept_by_edit_holds : invariant_7_2_kept_by_edit. Proof. kept_form. Qed.
Theorem invariant_7_2_kept_by_reopen_holds : invariant_7_2_kept_by_reopen. Proof. kept_form. Qed.
Theorem invariant_7_2_kept_by_delete_holds : invariant_7_2_kept_by_delete. Proof. kept_form. Qed.
Theorem invariant_7_2_kept_by_delete_list_tasks_holds : invariant_7_2_kept_by_delete_list_tasks. Proof. kept_form. Qed.
Theorem invariant_7_3_kept_by_add_holds : invariant_7_3_kept_by_add. Proof. kept_form. Qed.
Theorem invariant_7_3_kept_by_reopen_holds : invariant_7_3_kept_by_reopen. Proof. kept_form. Qed.
Theorem invariant_7_3_kept_by_delete_holds : invariant_7_3_kept_by_delete. Proof. kept_form. Qed.
Theorem invariant_7_3_kept_by_delete_list_tasks_holds : invariant_7_3_kept_by_delete_list_tasks. Proof. kept_form. Qed.
Theorem identity_5_kept_by_restore_holds : identity_5_kept_by_restore. Proof. kept_form. Qed.
Theorem invariant_6_1_kept_by_restore_holds : invariant_6_1_kept_by_restore. Proof. kept_form. Qed.
Theorem invariant_7_1_kept_by_restore_holds : invariant_7_1_kept_by_restore. Proof. kept_form. Qed.
Theorem invariant_7_2_kept_by_restore_holds : invariant_7_2_kept_by_restore. Proof. kept_form. Qed.
Theorem invariant_7_3_kept_by_restore_holds : invariant_7_3_kept_by_restore. Proof. kept_form. Qed.

(* Those the clock's law carries, and State 14. *)
Theorem invariant_7_1_kept_by_edit_holds : invariant_7_1_kept_by_edit. Proof. kept_form. Qed.
Theorem invariant_7_2_kept_by_complete_holds : invariant_7_2_kept_by_complete. Proof. kept_form. Qed.
Theorem invariant_7_3_kept_by_complete_holds : invariant_7_3_kept_by_complete. Proof. kept_form. Qed.

Theorem invariant_7_3_kept_by_edit_holds : invariant_7_3_kept_by_edit. Proof. kept_form. Qed.

(* State 14, which [Edit]'s takes: a task carrying a completion instant stands in done. *)
Theorem state_14_kept_by_add_holds : state_14_kept_by_add. Proof. kept_form. Qed.
Theorem state_14_kept_by_edit_holds : state_14_kept_by_edit. Proof. kept_form. Qed.
Theorem state_14_kept_by_complete_holds : state_14_kept_by_complete. Proof. kept_form. Qed.
Theorem state_14_kept_by_reopen_holds : state_14_kept_by_reopen. Proof. kept_form. Qed.
Theorem state_14_kept_by_delete_holds : state_14_kept_by_delete. Proof. kept_form. Qed.
Theorem state_14_kept_by_restore_holds : state_14_kept_by_restore. Proof. kept_form. Qed.
Theorem state_14_kept_by_move_holds : state_14_kept_by_move. Proof. kept_form. Qed.
Theorem state_14_kept_by_delete_list_tasks_holds : state_14_kept_by_delete_list_tasks. Proof. kept_form. Qed.

Theorem invariant_8_2_unchanging_edit_holds : invariant_8_2_unchanging_edit. Proof. unchanging_form. Qed.
Theorem invariant_8_2_unchanging_complete_holds : invariant_8_2_unchanging_complete. Proof. unchanging_form. Qed.
Theorem invariant_8_2_unchanging_reopen_holds : invariant_8_2_unchanging_reopen. Proof. unchanging_form. Qed.
Theorem invariant_8_2_unchanging_delete_holds : invariant_8_2_unchanging_delete. Proof. unchanging_form. Qed.
Theorem invariant_8_2_unchanging_restore_holds : invariant_8_2_unchanging_restore. Proof. unchanging_form. Qed.
Theorem invariant_8_2_unchanging_move_holds : invariant_8_2_unchanging_move. Proof. unchanging_form. Qed.

Print Assumptions identity_5_kept_by_restore_holds.
Print Assumptions invariant_6_1_kept_by_restore_holds.
Print Assumptions invariant_7_1_kept_by_restore_holds.
Print Assumptions invariant_7_2_kept_by_restore_holds.
Print Assumptions invariant_7_3_kept_by_restore_holds.
Print Assumptions invariant_8_2_unchanging_edit_holds.
Print Assumptions invariant_8_2_unchanging_complete_holds.
Print Assumptions invariant_8_2_unchanging_reopen_holds.
Print Assumptions invariant_8_2_unchanging_delete_holds.
Print Assumptions invariant_8_2_unchanging_restore_holds.
Print Assumptions invariant_8_2_unchanging_move_holds.
