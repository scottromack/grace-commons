(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List.
Require Import grace.shared_todo_seam grace.shared_todo_runner grace.shared_todo_owed owed_form.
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

