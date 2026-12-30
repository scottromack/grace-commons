(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List.
Require Import grace.shared_todo_seam grace.shared_todo_runner grace.shared_todo_twins.
Import ListNotations. Open Scope string_scope.

(* Key 3: the table without Invitation's Revoke List Invitations, said to owe the page's on end calls after List Delete List *)
Definition twin_owed_listDeleteList_without_revokeListInvitations : Prop :=
  forall rt inputs answer, map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (grace.shared_todo_twins.owedAfterListDeleteListWithoutRevokeListInvitations rt inputs answer) = [("Task", "Delete List Tasks"); ("task Ordering", "Remove List Sequence"); ("list Ordering", "Remove Item Everywhere"); ("Invitation", "Revoke List Invitations")].

(* Key 3: the table without Due Date's Clear, said to owe the page's on end calls after Task Delete List Tasks *)
Definition twin_owed_taskDeleteListTasks_without_clear : Prop :=
  forall rt inputs answer, map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (grace.shared_todo_twins.owedAfterTaskDeleteListTasksWithoutClear rt inputs answer) = flat_map (fun c => map (fun _ => c) (runtime_ordered rt (runtime_items rt answer))) [("task Ordering", "Remove Item Everywhere"); ("Assignment", "Recall For Task"); ("Due Date", "Clear")].

(* Key 3: the table without Delegation's Revoke Delegations For Client, said to owe the page's on end calls after Credential Revoke *)
Definition twin_owed_credentialRevoke_without_revokeDelegationsForClient : Prop :=
  forall rt inputs answer, map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (grace.shared_todo_twins.owedAfterCredentialRevokeWithoutRevokeDelegationsForClient rt inputs answer) = [("Session", "Revoke Sessions For Credential"); ("Delegation", "Revoke Delegations For Client")].

