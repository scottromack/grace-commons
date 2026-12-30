(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List.
Require Import grace.shared_todo_seam grace.shared_todo_runner grace.shared_todo_owing owed_form.
Import ListNotations. Open Scope string_scope.

(* Follow-up 1: after Invitation Accept answers anything but accepted, nothing is owed *)
Definition owed_invitationAccept_other : Prop := forall rt appAction answer, runtime_tagOf rt answer <> "accepted" -> owedAfterInvitationAccept rt appAction answer = [].

(* Follow-up 1: after Invitation Accept answers accepted for accept, Permissions's Grant is owed once *)
Definition owed_invitationAccept_accept_once : Prop := forall rt answer, runtime_tagOf rt answer = "accepted" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (filter is_follow_up (owedAfterInvitationAccept rt "accept" answer)) = [("Permissions", "Grant")].

(* Key 22, Follow-up 1: for accept, the referential integrity checks are owed, and then the follow-up call, and nothing else *)
Definition owed_invitationAccept_accept_order : Prop := forall rt answer, runtime_tagOf rt answer = "accepted" -> map owed_tag (owedAfterInvitationAccept rt "accept" answer) = [(Tag_Check tt); (Tag_FollowUp tt)].

(* Key 22, Follow-up 2: for accept, each check takes the answer's own field of the place the offer's takes line names *)
Definition owed_invitationAccept_accept_checks : Prop := forall rt answer, runtime_tagOf rt answer = "accepted" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o), call_args (owed_ask o))) (filter is_check (owedAfterInvitationAccept rt "accept" answer)) = [("Actor Identity", "Read Actor", [runtime_field rt "acceptingIdentityRef" (runtime_valueOf rt answer)])].

(* Follow-up 2: for accept, the follow-up's first 2 inputs are the answer's fields acceptingIdentityRef, offeredScope, in that order *)
Definition owed_invitationAccept_accept_takes : Prop := forall rt answer, runtime_tagOf rt answer = "accepted" -> map (fun o => firstn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterInvitationAccept rt "accept" answer)) = [[runtime_field rt "acceptingIdentityRef" (runtime_valueOf rt answer); runtime_field rt "offeredScope" (runtime_valueOf rt answer)]].

(* Follow-up 8: for accept, the rest of the follow-up's inputs are the values its row of the Actions table names *)
Definition owed_invitationAccept_accept_supplies : Prop := forall rt answer, runtime_tagOf rt answer = "accepted" -> map (fun o => skipn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterInvitationAccept rt "accept" answer)) = [[]].

(* Follow-up 1: after Invitation Accept answers accepted for accept and sign up, Permissions's Grant is owed once *)
Definition owed_invitationAccept_acceptAndSignUp_once : Prop := forall rt answer, runtime_tagOf rt answer = "accepted" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (filter is_follow_up (owedAfterInvitationAccept rt "accept and sign up" answer)) = [("Permissions", "Grant")].

(* Key 22, Follow-up 1: for accept and sign up, the referential integrity checks are owed, and then the follow-up call, and nothing else *)
Definition owed_invitationAccept_acceptAndSignUp_order : Prop := forall rt answer, runtime_tagOf rt answer = "accepted" -> map owed_tag (owedAfterInvitationAccept rt "accept and sign up" answer) = [(Tag_Check tt); (Tag_FollowUp tt)].

(* Key 22, Follow-up 2: for accept and sign up, each check takes the answer's own field of the place the offer's takes line names *)
Definition owed_invitationAccept_acceptAndSignUp_checks : Prop := forall rt answer, runtime_tagOf rt answer = "accepted" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o), call_args (owed_ask o))) (filter is_check (owedAfterInvitationAccept rt "accept and sign up" answer)) = [("Actor Identity", "Read Actor", [runtime_field rt "acceptingIdentityRef" (runtime_valueOf rt answer)])].

(* Follow-up 2: for accept and sign up, the follow-up's first 2 inputs are the answer's fields acceptingIdentityRef, offeredScope, in that order *)
Definition owed_invitationAccept_acceptAndSignUp_takes : Prop := forall rt answer, runtime_tagOf rt answer = "accepted" -> map (fun o => firstn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterInvitationAccept rt "accept and sign up" answer)) = [[runtime_field rt "acceptingIdentityRef" (runtime_valueOf rt answer); runtime_field rt "offeredScope" (runtime_valueOf rt answer)]].

(* Follow-up 8: for accept and sign up, the rest of the follow-up's inputs are the values its row of the Actions table names *)
Definition owed_invitationAccept_acceptAndSignUp_supplies : Prop := forall rt answer, runtime_tagOf rt answer = "accepted" -> map (fun o => skipn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterInvitationAccept rt "accept and sign up" answer)) = [[]].

(* Follow-up 1: after Credential Verify answers anything but verified, nothing is owed *)
Definition owed_credentialVerify_other : Prop := forall rt appAction answer, runtime_tagOf rt answer <> "verified" -> owedAfterCredentialVerify rt appAction answer = [].

(* Follow-up 1: after Credential Verify answers verified for sign in, Session's Issue is owed once *)
Definition owed_credentialVerify_signIn_once : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "sign in" answer)) = [("Session", "Issue")].

(* Key 22, Follow-up 1: for sign in, the referential integrity checks are owed, and then the follow-up call, and nothing else *)
Definition owed_credentialVerify_signIn_order : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map owed_tag (owedAfterCredentialVerify rt "sign in" answer) = [(Tag_Check tt); (Tag_Check tt); (Tag_FollowUp tt)].

(* Key 22, Follow-up 2: for sign in, each check takes the answer's own field of the place the offer's takes line names *)
Definition owed_credentialVerify_signIn_checks : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o), call_args (owed_ask o))) (filter is_check (owedAfterCredentialVerify rt "sign in" answer)) = [("Actor Identity", "Read Actor", [runtime_field rt "principalRef" (runtime_valueOf rt answer)]); ("Credential", "Read", [runtime_record rt ["credentialId"] [runtime_field rt "credentialId" (runtime_valueOf rt answer)]])].

(* Follow-up 2: for sign in, the follow-up's first 2 inputs are the answer's fields principalRef, credentialId, in that order *)
Definition owed_credentialVerify_signIn_takes : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => firstn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "sign in" answer)) = [[runtime_field rt "principalRef" (runtime_valueOf rt answer); runtime_field rt "credentialId" (runtime_valueOf rt answer)]].

(* Follow-up 8: for sign in, the rest of the follow-up's inputs are the values its row of the Actions table names *)
Definition owed_credentialVerify_signIn_supplies : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => skipn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "sign in" answer)) = [[runtime_text rt "shared todo"; runtime_nothing rt]].

(* Follow-up 1: after Credential Verify answers verified for sign in with a provider, Session's Issue is owed once *)
Definition owed_credentialVerify_signInWithAProvider_once : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "sign in with a provider" answer)) = [("Session", "Issue")].

(* Key 22, Follow-up 1: for sign in with a provider, the referential integrity checks are owed, and then the follow-up call, and nothing else *)
Definition owed_credentialVerify_signInWithAProvider_order : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map owed_tag (owedAfterCredentialVerify rt "sign in with a provider" answer) = [(Tag_Check tt); (Tag_Check tt); (Tag_FollowUp tt)].

(* Key 22, Follow-up 2: for sign in with a provider, each check takes the answer's own field of the place the offer's takes line names *)
Definition owed_credentialVerify_signInWithAProvider_checks : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o), call_args (owed_ask o))) (filter is_check (owedAfterCredentialVerify rt "sign in with a provider" answer)) = [("Actor Identity", "Read Actor", [runtime_field rt "principalRef" (runtime_valueOf rt answer)]); ("Credential", "Read", [runtime_record rt ["credentialId"] [runtime_field rt "credentialId" (runtime_valueOf rt answer)]])].

(* Follow-up 2: for sign in with a provider, the follow-up's first 2 inputs are the answer's fields principalRef, credentialId, in that order *)
Definition owed_credentialVerify_signInWithAProvider_takes : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => firstn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "sign in with a provider" answer)) = [[runtime_field rt "principalRef" (runtime_valueOf rt answer); runtime_field rt "credentialId" (runtime_valueOf rt answer)]].

(* Follow-up 8: for sign in with a provider, the rest of the follow-up's inputs are the values its row of the Actions table names *)
Definition owed_credentialVerify_signInWithAProvider_supplies : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => skipn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "sign in with a provider" answer)) = [[runtime_text rt "shared todo"; runtime_nothing rt]].

(* Follow-up 1: after Credential Verify answers verified for finish sign up, Session's Issue is owed once *)
Definition owed_credentialVerify_finishSignUp_once : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "finish sign up" answer)) = [("Session", "Issue")].

(* Key 22, Follow-up 1: for finish sign up, the referential integrity checks are owed, and then the follow-up call, and nothing else *)
Definition owed_credentialVerify_finishSignUp_order : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map owed_tag (owedAfterCredentialVerify rt "finish sign up" answer) = [(Tag_Check tt); (Tag_Check tt); (Tag_FollowUp tt)].

(* Key 22, Follow-up 2: for finish sign up, each check takes the answer's own field of the place the offer's takes line names *)
Definition owed_credentialVerify_finishSignUp_checks : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o), call_args (owed_ask o))) (filter is_check (owedAfterCredentialVerify rt "finish sign up" answer)) = [("Actor Identity", "Read Actor", [runtime_field rt "principalRef" (runtime_valueOf rt answer)]); ("Credential", "Read", [runtime_record rt ["credentialId"] [runtime_field rt "credentialId" (runtime_valueOf rt answer)]])].

(* Follow-up 2: for finish sign up, the follow-up's first 2 inputs are the answer's fields principalRef, credentialId, in that order *)
Definition owed_credentialVerify_finishSignUp_takes : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => firstn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "finish sign up" answer)) = [[runtime_field rt "principalRef" (runtime_valueOf rt answer); runtime_field rt "credentialId" (runtime_valueOf rt answer)]].

(* Follow-up 8: for finish sign up, the rest of the follow-up's inputs are the values its row of the Actions table names *)
Definition owed_credentialVerify_finishSignUp_supplies : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => skipn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "finish sign up" answer)) = [[runtime_text rt "shared todo"; runtime_nothing rt]].

(* Follow-up 1: after Credential Verify answers verified for accept and sign up, Session's Issue is owed once *)
Definition owed_credentialVerify_acceptAndSignUp_once : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "accept and sign up" answer)) = [("Session", "Issue")].

(* Key 22, Follow-up 1: for accept and sign up, the referential integrity checks are owed, and then the follow-up call, and nothing else *)
Definition owed_credentialVerify_acceptAndSignUp_order : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map owed_tag (owedAfterCredentialVerify rt "accept and sign up" answer) = [(Tag_Check tt); (Tag_Check tt); (Tag_FollowUp tt)].

(* Key 22, Follow-up 2: for accept and sign up, each check takes the answer's own field of the place the offer's takes line names *)
Definition owed_credentialVerify_acceptAndSignUp_checks : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o), call_args (owed_ask o))) (filter is_check (owedAfterCredentialVerify rt "accept and sign up" answer)) = [("Actor Identity", "Read Actor", [runtime_field rt "principalRef" (runtime_valueOf rt answer)]); ("Credential", "Read", [runtime_record rt ["credentialId"] [runtime_field rt "credentialId" (runtime_valueOf rt answer)]])].

(* Follow-up 2: for accept and sign up, the follow-up's first 2 inputs are the answer's fields principalRef, credentialId, in that order *)
Definition owed_credentialVerify_acceptAndSignUp_takes : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => firstn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "accept and sign up" answer)) = [[runtime_field rt "principalRef" (runtime_valueOf rt answer); runtime_field rt "credentialId" (runtime_valueOf rt answer)]].

(* Follow-up 8: for accept and sign up, the rest of the follow-up's inputs are the values its row of the Actions table names *)
Definition owed_credentialVerify_acceptAndSignUp_supplies : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => skipn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "accept and sign up" answer)) = [[runtime_text rt "shared todo"; runtime_nothing rt]].

(* Follow-up 1: after Credential Verify answers verified for finish reset, Session's Issue is owed once *)
Definition owed_credentialVerify_finishReset_once : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "finish reset" answer)) = [("Session", "Issue")].

(* Key 22, Follow-up 1: for finish reset, the referential integrity checks are owed, and then the follow-up call, and nothing else *)
Definition owed_credentialVerify_finishReset_order : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map owed_tag (owedAfterCredentialVerify rt "finish reset" answer) = [(Tag_Check tt); (Tag_Check tt); (Tag_FollowUp tt)].

(* Key 22, Follow-up 2: for finish reset, each check takes the answer's own field of the place the offer's takes line names *)
Definition owed_credentialVerify_finishReset_checks : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o), call_args (owed_ask o))) (filter is_check (owedAfterCredentialVerify rt "finish reset" answer)) = [("Actor Identity", "Read Actor", [runtime_field rt "principalRef" (runtime_valueOf rt answer)]); ("Credential", "Read", [runtime_record rt ["credentialId"] [runtime_field rt "credentialId" (runtime_valueOf rt answer)]])].

(* Follow-up 2: for finish reset, the follow-up's first 2 inputs are the answer's fields principalRef, credentialId, in that order *)
Definition owed_credentialVerify_finishReset_takes : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => firstn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "finish reset" answer)) = [[runtime_field rt "principalRef" (runtime_valueOf rt answer); runtime_field rt "credentialId" (runtime_valueOf rt answer)]].

(* Follow-up 8: for finish reset, the rest of the follow-up's inputs are the values its row of the Actions table names *)
Definition owed_credentialVerify_finishReset_supplies : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => skipn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "finish reset" answer)) = [[runtime_text rt "shared todo"; runtime_nothing rt]].

(* Follow-up 1: after Credential Verify answers verified for change password, Session's Issue is owed once *)
Definition owed_credentialVerify_changePassword_once : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "change password" answer)) = [("Session", "Issue")].

(* Key 22, Follow-up 1: for change password, the referential integrity checks are owed, and then the follow-up call, and nothing else *)
Definition owed_credentialVerify_changePassword_order : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map owed_tag (owedAfterCredentialVerify rt "change password" answer) = [(Tag_Check tt); (Tag_Check tt); (Tag_FollowUp tt)].

(* Key 22, Follow-up 2: for change password, each check takes the answer's own field of the place the offer's takes line names *)
Definition owed_credentialVerify_changePassword_checks : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o), call_args (owed_ask o))) (filter is_check (owedAfterCredentialVerify rt "change password" answer)) = [("Actor Identity", "Read Actor", [runtime_field rt "principalRef" (runtime_valueOf rt answer)]); ("Credential", "Read", [runtime_record rt ["credentialId"] [runtime_field rt "credentialId" (runtime_valueOf rt answer)]])].

(* Follow-up 2: for change password, the follow-up's first 2 inputs are the answer's fields principalRef, credentialId, in that order *)
Definition owed_credentialVerify_changePassword_takes : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => firstn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "change password" answer)) = [[runtime_field rt "principalRef" (runtime_valueOf rt answer); runtime_field rt "credentialId" (runtime_valueOf rt answer)]].

(* Follow-up 8: for change password, the rest of the follow-up's inputs are the values its row of the Actions table names *)
Definition owed_credentialVerify_changePassword_supplies : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => skipn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "change password" answer)) = [[runtime_text rt "shared todo"; runtime_nothing rt]].

(* Follow-up 1: after Credential Verify answers verified for App permission 49 (a deployment action), Session's Issue is owed once *)
Definition owed_credentialVerify_appPermission49_once : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "App permission 49 (a deployment action)" answer)) = [("Session", "Issue")].

(* Key 22, Follow-up 1: for App permission 49 (a deployment action), the referential integrity checks are owed, and then the follow-up call, and nothing else *)
Definition owed_credentialVerify_appPermission49_order : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map owed_tag (owedAfterCredentialVerify rt "App permission 49 (a deployment action)" answer) = [(Tag_Check tt); (Tag_Check tt); (Tag_FollowUp tt)].

(* Key 22, Follow-up 2: for App permission 49 (a deployment action), each check takes the answer's own field of the place the offer's takes line names *)
Definition owed_credentialVerify_appPermission49_checks : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => (call_atom (owed_ask o), call_action (owed_ask o), call_args (owed_ask o))) (filter is_check (owedAfterCredentialVerify rt "App permission 49 (a deployment action)" answer)) = [("Actor Identity", "Read Actor", [runtime_field rt "principalRef" (runtime_valueOf rt answer)]); ("Credential", "Read", [runtime_record rt ["credentialId"] [runtime_field rt "credentialId" (runtime_valueOf rt answer)]])].

(* Follow-up 2: for App permission 49 (a deployment action), the follow-up's first 2 inputs are the answer's fields principalRef, credentialId, in that order *)
Definition owed_credentialVerify_appPermission49_takes : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => firstn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "App permission 49 (a deployment action)" answer)) = [[runtime_field rt "principalRef" (runtime_valueOf rt answer); runtime_field rt "credentialId" (runtime_valueOf rt answer)]].

(* Follow-up 8: for App permission 49 (a deployment action), the rest of the follow-up's inputs are the values its row of the Actions table names *)
Definition owed_credentialVerify_appPermission49_supplies : Prop := forall rt answer, runtime_tagOf rt answer = "verified" -> map (fun o => skipn 2 (call_args (owed_ask o))) (filter is_follow_up (owedAfterCredentialVerify rt "App permission 49 (a deployment action)" answer)) = [[runtime_text rt "shared todo"; runtime_nothing rt]].

(* Key 3: after List Delete List, each on end call the page names is owed once, in the page's order, and no other: Task's Delete List Tasks, task Ordering's Remove List Sequence, list Ordering's Remove Item Everywhere, Invitation's Revoke List Invitations *)
Definition owed_listDeleteList_calls : Prop := forall rt inputs answer, map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (owedAfterListDeleteList rt inputs answer) = [("Task", "Delete List Tasks"); ("task Ordering", "Remove List Sequence"); ("list Ordering", "Remove Item Everywhere"); ("Invitation", "Revoke List Invitations")].

(* Key 3: each carries the ended key, the call's input at place 0, as its one input *)
Definition owed_listDeleteList_key : Prop := forall rt inputs answer, map (fun o => call_args (owed_ask o)) (owedAfterListDeleteList rt inputs answer) = repeat [match nth_error inputs 0 with Some v => v | None => runtime_nothing rt end] 4.

(* Key 3: every call owed after List Delete List is an on end call *)
Definition owed_listDeleteList_on_end : Prop := forall rt inputs answer, forallb is_on_end (owedAfterListDeleteList rt inputs answer) = true.

(* Key 3: after Task Delete List Tasks answers the keys it ends, each on end call the page names is owed once for each of them, instance by instance in the page's order, and no other: task Ordering's Remove Item Everywhere, Assignment's Recall For Task, Due Date's Clear *)
Definition owed_taskDeleteListTasks_calls : Prop := forall rt inputs answer, map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (owedAfterTaskDeleteListTasks rt inputs answer) = flat_map (fun c => map (fun _ => c) (runtime_ordered rt (runtime_items rt answer))) [("task Ordering", "Remove Item Everywhere"); ("Assignment", "Recall For Task"); ("Due Date", "Clear")].

(* Key 3, Key 32: after Task Delete List Tasks, each call carries one ended key as its one input, the keys in code-point order *)
Definition owed_taskDeleteListTasks_keys : Prop := forall rt inputs answer, map (fun o => call_args (owed_ask o)) (owedAfterTaskDeleteListTasks rt inputs answer) = flat_map (fun _ => map (fun k => [k]) (runtime_ordered rt (runtime_items rt answer))) [("task Ordering", "Remove Item Everywhere"); ("Assignment", "Recall For Task"); ("Due Date", "Clear")].

(* Key 3: after Task Delete List Tasks answers no key (the keys, in code-point order, are none), nothing is owed *)
Definition owed_taskDeleteListTasks_none : Prop := forall rt inputs answer, runtime_ordered rt (runtime_items rt answer) = [] -> owedAfterTaskDeleteListTasks rt inputs answer = [].

(* Key 3: every call owed after Task Delete List Tasks is an on end call *)
Definition owed_taskDeleteListTasks_on_end : Prop := forall rt inputs answer, forallb is_on_end (owedAfterTaskDeleteListTasks rt inputs answer) = true.

(* Key 3: after Credential Revoke, each on end call the page names is owed once, in the page's order, and no other: Session's Revoke Sessions For Credential, Delegation's Revoke Delegations For Client *)
Definition owed_credentialRevoke_calls : Prop := forall rt inputs answer, map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (owedAfterCredentialRevoke rt inputs answer) = [("Session", "Revoke Sessions For Credential"); ("Delegation", "Revoke Delegations For Client")].

(* Key 3: each carries the ended key, the call's input at place 0, as its one input *)
Definition owed_credentialRevoke_key : Prop := forall rt inputs answer, map (fun o => call_args (owed_ask o)) (owedAfterCredentialRevoke rt inputs answer) = repeat [match nth_error inputs 0 with Some v => v | None => runtime_nothing rt end] 2.

(* Key 3: every call owed after Credential Revoke is an on end call *)
Definition owed_credentialRevoke_on_end : Prop := forall rt inputs answer, forallb is_on_end (owedAfterCredentialRevoke rt inputs answer) = true.

(* the table: after List's Delete List answers, what is owed is what its row owes (owedAfterListDeleteList) *)
Definition owed_after_listDeleteList : Prop := forall rt appAction inputs answer, owedAfter rt "List" "Delete List" appAction inputs answer = owedAfterListDeleteList rt inputs answer.

(* the table: after Task's Delete List Tasks answers, what is owed is what its row owes (owedAfterTaskDeleteListTasks) *)
Definition owed_after_taskDeleteListTasks : Prop := forall rt appAction inputs answer, owedAfter rt "Task" "Delete List Tasks" appAction inputs answer = owedAfterTaskDeleteListTasks rt inputs answer.

(* the table: after Credential's Revoke answers, what is owed is what its row owes (owedAfterCredentialRevoke) *)
Definition owed_after_credentialRevoke : Prop := forall rt appAction inputs answer, owedAfter rt "Credential" "Revoke" appAction inputs answer = owedAfterCredentialRevoke rt inputs answer.

(* the table: after Invitation's Accept answers, what is owed is what its row owes (owedAfterInvitationAccept) *)
Definition owed_after_invitationAccept : Prop := forall rt appAction inputs answer, owedAfter rt "Invitation" "Accept" appAction inputs answer = owedAfterInvitationAccept rt appAction answer.

(* the table: after Credential's Verify answers, what is owed is what its row owes (owedAfterCredentialVerify) *)
Definition owed_after_credentialVerify : Prop := forall rt appAction inputs answer, owedAfter rt "Credential" "Verify" appAction inputs answer = owedAfterCredentialVerify rt appAction answer.

(* the table: any call it does not name owes nothing *)
Definition owed_after_other : Prop := forall rt atom action appAction inputs answer, ~ In (atom, action) [("List", "Delete List"); ("Task", "Delete List Tasks"); ("Credential", "Revoke"); ("Invitation", "Accept"); ("Credential", "Verify")] -> owedAfter rt atom action appAction inputs answer = [].

(* Follow-up 8: after Invitation Accept, the app action accept is one its row names the values for: not unnamed *)
Definition owed_unnamed_invitationAccept_accept : Prop := forall rt answer, owedUnnamed rt "Invitation" "Accept" "accept" answer = false.

(* Follow-up 8: after Invitation Accept, the app action accept and sign up is one its row names the values for: not unnamed *)
Definition owed_unnamed_invitationAccept_acceptAndSignUp : Prop := forall rt answer, owedUnnamed rt "Invitation" "Accept" "accept and sign up" answer = false.

(* Follow-up 8: after Invitation Accept answers accepted, an app action no row names a value for is unnamed *)
Definition owed_unnamed_invitationAccept_unnamed : Prop := forall rt appAction answer, runtime_tagOf rt answer = "accepted" -> appAction <> "accept" -> appAction <> "accept and sign up" -> owedUnnamed rt "Invitation" "Accept" appAction answer = true.

(* Follow-up 1: after Invitation Accept answers anything but accepted, there is nothing to name *)
Definition owed_unnamed_invitationAccept_other_arm : Prop := forall rt appAction answer, runtime_tagOf rt answer <> "accepted" -> owedUnnamed rt "Invitation" "Accept" appAction answer = false.

(* Follow-up 8: after Credential Verify, the app action sign in is one its row names the values for: not unnamed *)
Definition owed_unnamed_credentialVerify_signIn : Prop := forall rt answer, owedUnnamed rt "Credential" "Verify" "sign in" answer = false.

(* Follow-up 8: after Credential Verify, the app action sign in with a provider is one its row names the values for: not unnamed *)
Definition owed_unnamed_credentialVerify_signInWithAProvider : Prop := forall rt answer, owedUnnamed rt "Credential" "Verify" "sign in with a provider" answer = false.

(* Follow-up 8: after Credential Verify, the app action finish sign up is one its row names the values for: not unnamed *)
Definition owed_unnamed_credentialVerify_finishSignUp : Prop := forall rt answer, owedUnnamed rt "Credential" "Verify" "finish sign up" answer = false.

(* Follow-up 8: after Credential Verify, the app action accept and sign up is one its row names the values for: not unnamed *)
Definition owed_unnamed_credentialVerify_acceptAndSignUp : Prop := forall rt answer, owedUnnamed rt "Credential" "Verify" "accept and sign up" answer = false.

(* Follow-up 8: after Credential Verify, the app action finish reset is one its row names the values for: not unnamed *)
Definition owed_unnamed_credentialVerify_finishReset : Prop := forall rt answer, owedUnnamed rt "Credential" "Verify" "finish reset" answer = false.

(* Follow-up 8: after Credential Verify, the app action change password is one its row names the values for: not unnamed *)
Definition owed_unnamed_credentialVerify_changePassword : Prop := forall rt answer, owedUnnamed rt "Credential" "Verify" "change password" answer = false.

(* Follow-up 8: after Credential Verify, the app action App permission 49 (a deployment action) is one its row names the values for: not unnamed *)
Definition owed_unnamed_credentialVerify_appPermission49 : Prop := forall rt answer, owedUnnamed rt "Credential" "Verify" "App permission 49 (a deployment action)" answer = false.

(* Follow-up 8: after Credential Verify answers verified, an app action no row names a value for is unnamed *)
Definition owed_unnamed_credentialVerify_unnamed : Prop := forall rt appAction answer, runtime_tagOf rt answer = "verified" -> appAction <> "sign in" -> appAction <> "sign in with a provider" -> appAction <> "finish sign up" -> appAction <> "accept and sign up" -> appAction <> "finish reset" -> appAction <> "change password" -> appAction <> "App permission 49 (a deployment action)" -> owedUnnamed rt "Credential" "Verify" appAction answer = true.

(* Follow-up 1: after Credential Verify answers anything but verified, there is nothing to name *)
Definition owed_unnamed_credentialVerify_other_arm : Prop := forall rt appAction answer, runtime_tagOf rt answer <> "verified" -> owedUnnamed rt "Credential" "Verify" appAction answer = false.

(* Follow-up 8: a call no follow-up offer names has no app action to name *)
Definition owed_unnamed_other : Prop := forall rt atom action appAction answer, ~ In (atom, action) [("Invitation", "Accept"); ("Credential", "Verify")] -> owedUnnamed rt atom action appAction answer = false.

