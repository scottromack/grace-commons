(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form gate_form gate_witness grace.shared_todo_twins shared_todo_gate_twin_statements.
Import ListNotations. Open Scope string_scope.

Theorem twin_gate_readList_1_unread_false : ~ twin_gate_readList_1_unread.
Proof. unfold twin_gate_readList_1_unread. refute_ends false ["valid"; "denied"]. Qed.
Print Assumptions twin_gate_readList_1_unread_false.

Theorem twin_gate_readList_1_dropped_false : ~ twin_gate_readList_1_dropped.
Proof. unfold twin_gate_readList_1_dropped. refute_asks false ["valid"]. Qed.
Print Assumptions twin_gate_readList_1_dropped_false.

Theorem twin_gate_readList_1_ahead_false : ~ twin_gate_readList_1_ahead.
Proof. unfold twin_gate_readList_1_ahead. refute_first false ["valid"]. Qed.
Print Assumptions twin_gate_readList_1_ahead_false.

Theorem twin_gate_readList_1_subject_false : ~ twin_gate_readList_1_subject.
Proof. unfold twin_gate_readList_1_subject. refute_asks false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_readList_1_subject_false.

Theorem twin_gate_readList_1_scope_false : ~ twin_gate_readList_1_scope.
Proof. unfold twin_gate_readList_1_scope. refute_asks false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_readList_1_scope_false.

Theorem twin_gate_readInvitations_1_unread_false : ~ twin_gate_readInvitations_1_unread.
Proof. unfold twin_gate_readInvitations_1_unread. refute_ends false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_readInvitations_1_unread_false.

Theorem twin_gate_readInvitations_1_dropped_false : ~ twin_gate_readInvitations_1_dropped.
Proof. unfold twin_gate_readInvitations_1_dropped. refute_ends false ["valid"; "permitted"]. Qed.
Print Assumptions twin_gate_readInvitations_1_dropped_false.

Theorem twin_gate_readInvitations_1_ahead_false : ~ twin_gate_readInvitations_1_ahead.
Proof. unfold twin_gate_readInvitations_1_ahead. refute_first false ["valid"]. Qed.
Print Assumptions twin_gate_readInvitations_1_ahead_false.

Theorem twin_gate_readInvitations_2_unread_false : ~ twin_gate_readInvitations_2_unread.
Proof. unfold twin_gate_readInvitations_2_unread. refute_ends false ["valid"; "x"; "denied"]. Qed.
Print Assumptions twin_gate_readInvitations_2_unread_false.

Theorem twin_gate_readInvitations_2_dropped_false : ~ twin_gate_readInvitations_2_dropped.
Proof. unfold twin_gate_readInvitations_2_dropped. refute_asks false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_readInvitations_2_dropped_false.

Theorem twin_gate_readInvitations_2_ahead_false : ~ twin_gate_readInvitations_2_ahead.
Proof. unfold twin_gate_readInvitations_2_ahead. refute_first false ["valid"; "x"]. Qed.
Print Assumptions twin_gate_readInvitations_2_ahead_false.

Theorem twin_gate_readInvitations_2_subject_false : ~ twin_gate_readInvitations_2_subject.
Proof. unfold twin_gate_readInvitations_2_subject. refute_asks false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_readInvitations_2_subject_false.

Theorem twin_gate_readInvitations_2_scope_false : ~ twin_gate_readInvitations_2_scope.
Proof. unfold twin_gate_readInvitations_2_scope. refute_asks false ["valid"; "x"; "permitted"]. Qed.
Print Assumptions twin_gate_readInvitations_2_scope_false.

