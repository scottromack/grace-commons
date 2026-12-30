(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List.
Require Import grace.shared_todo_seam grace.shared_todo_runner grace.shared_todo_twins gate_witness shared_todo_owed_twin_statements.
Import ListNotations. Open Scope string_scope.

Theorem twin_owed_listDeleteList_without_revokeListInvitations_false : ~ twin_owed_listDeleteList_without_revokeListInvitations.
Proof. unfold twin_owed_listDeleteList_without_revokeListInvitations. intro H. specialize (H (G false) [] "x"). cbn in H. discriminate H. Qed.
Print Assumptions twin_owed_listDeleteList_without_revokeListInvitations_false.

Theorem twin_owed_taskDeleteListTasks_without_clear_false : ~ twin_owed_taskDeleteListTasks_without_clear.
Proof. unfold twin_owed_taskDeleteListTasks_without_clear. intro H. specialize (H (G false) [] "x"). cbn in H. discriminate H. Qed.
Print Assumptions twin_owed_taskDeleteListTasks_without_clear_false.

Theorem twin_owed_credentialRevoke_without_revokeDelegationsForClient_false : ~ twin_owed_credentialRevoke_without_revokeDelegationsForClient.
Proof. unfold twin_owed_credentialRevoke_without_revokeDelegationsForClient. intro H. specialize (H (G false) [] "x"). cbn in H. discriminate H. Qed.
Print Assumptions twin_owed_credentialRevoke_without_revokeDelegationsForClient_false.

