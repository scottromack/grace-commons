// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step: the whole table of owed calls
 */

import type * as $type_shared_todo_runner from "./shared_todo_runner.js";
import type * as $type_shared_todo_seam from "./shared_todo_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";

/**
 * the calls the bonds owe after a call answers: the table's rows by the atom's and the action's names (Bonds Term owed call; Key 3, Key 22, Follow-up 1), and nothing for any other call; an app action is named where a follow-up call is owed after the call, none (the empty text) where the call is made outside every app action
 */
export function owedAfter (
  rt: $type_shared_todo_seam.Runtime,
  atom: string,
  action: string,
  appAction: string,
  inputs: ReadonlyArray<$type_shared_todo_seam.Value>,
  answer: $type_shared_todo_seam.Value) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.and ($mod_core_lib_equality.equal (atom, "List"), $mod_core_lib_equality.equal (action, "Delete List")),
    () => owedAfterListDeleteList (rt, inputs, answer),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.and ($mod_core_lib_equality.equal (atom, "Task"), $mod_core_lib_equality.equal (action, "Delete List Tasks")),
      () => owedAfterTaskDeleteListTasks (rt, inputs, answer),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.and ($mod_core_lib_equality.equal (atom, "Credential"), $mod_core_lib_equality.equal (action, "Revoke")),
        () => owedAfterCredentialRevoke (rt, inputs, answer),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_logic.and ($mod_core_lib_equality.equal (atom, "Invitation"), $mod_core_lib_equality.equal (action, "Accept")),
          () => owedAfterInvitationAccept (rt, appAction, answer),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.and ($mod_core_lib_equality.equal (atom, "Credential"), $mod_core_lib_equality.equal (action, "Verify")),
            () => owedAfterCredentialVerify (rt, appAction, answer),
            () => ([] as any))))));
}

/**
 * the calls owed after Credential Revoke ends keys, one set for each key its input holds, in code-point order (Key 3, Key 32): Session's Revoke Sessions For Credential (Session's key need of credential id that pairs sessions, Bonds Key 3); Delegation's Revoke Delegations For Client (Delegation's key need of credential id that pairs delegations, Bonds Key 3)
 */
export function owedAfterCredentialRevoke (
  rt: $type_shared_todo_seam.Runtime,
  inputs: ReadonlyArray<$type_shared_todo_seam.Value>,
  answer: $type_shared_todo_seam.Value) : any {
  return $mod_core_lib_lists.concat ([$mod_core_lib_lists.map (
    (key: any) => ({
      tag : ({
        tag : "onEnd"} as any),
      ask : {
        atom : "Session",
        action : "Revoke Sessions For Credential",
        args : [key],
        answersRefusal : false,
        seam : rt.nothing}}),
    [$mod_core_lib_optionals.withDefault (() => rt.nothing, $mod_core_lib_lists.at (0, inputs))]), $mod_core_lib_lists.map (
    (key: any) => ({
      tag : ({
        tag : "onEnd"} as any),
      ask : {
        atom : "Delegation",
        action : "Revoke Delegations For Client",
        args : [key],
        answersRefusal : false,
        seam : rt.nothing}}),
    [$mod_core_lib_optionals.withDefault (() => rt.nothing, $mod_core_lib_lists.at (0, inputs))])]);
}

/**
 * the calls owed after Credential Verify answers, for an app action: where it answers verified, Actor Identity's Read Actor (Session's key need of actor id that pairs sessions, Bonds Key 22), Credential's Read (Session's key need of credential id that pairs sessions, Bonds Key 22) then Session's Issue (Session's follow-up need of Issue, Bonds Follow-up 1; Follow-up 1, Follow-up 2, Follow-up 8)
 */
export function owedAfterCredentialVerify (rt: $type_shared_todo_seam.Runtime, appAction: string, answer: $type_shared_todo_seam.Value) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_equality.equal (rt.tagOf (answer), "verified"),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_equality.equal (appAction, "sign in"),
      () => [{
        tag : ({
          tag : "check"} as any),
        ask : {
          atom : "Actor Identity",
          action : "Read Actor",
          args : [rt.field ("principalRef", rt.valueOf (answer))],
          answersRefusal : false,
          seam : rt.nothing}}, {
        tag : ({
          tag : "check"} as any),
        ask : {
          atom : "Credential",
          action : "Read",
          args : [rt.record (["credentialId"], [rt.field ("credentialId", rt.valueOf (answer))])],
          answersRefusal : false,
          seam : rt.nothing}}, {
        tag : ({
          tag : "followUp"} as any),
        ask : {
          atom : "Session",
          action : "Issue",
          args : [rt.field ("principalRef", rt.valueOf (answer)), rt.field ("credentialId", rt.valueOf (answer)), rt.text ("shared todo"), rt.nothing],
          answersRefusal : false,
          seam : rt.nothing}}],
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_equality.equal (appAction, "sign in with a provider"),
        () => [{
          tag : ({
            tag : "check"} as any),
          ask : {
            atom : "Actor Identity",
            action : "Read Actor",
            args : [rt.field ("principalRef", rt.valueOf (answer))],
            answersRefusal : false,
            seam : rt.nothing}}, {
          tag : ({
            tag : "check"} as any),
          ask : {
            atom : "Credential",
            action : "Read",
            args : [rt.record (["credentialId"], [rt.field ("credentialId", rt.valueOf (answer))])],
            answersRefusal : false,
            seam : rt.nothing}}, {
          tag : ({
            tag : "followUp"} as any),
          ask : {
            atom : "Session",
            action : "Issue",
            args : [rt.field ("principalRef", rt.valueOf (answer)), rt.field ("credentialId", rt.valueOf (answer)), rt.text ("shared todo"), rt.nothing],
            answersRefusal : false,
            seam : rt.nothing}}],
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_equality.equal (appAction, "finish sign up"),
          () => [{
            tag : ({
              tag : "check"} as any),
            ask : {
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field ("principalRef", rt.valueOf (answer))],
              answersRefusal : false,
              seam : rt.nothing}}, {
            tag : ({
              tag : "check"} as any),
            ask : {
              atom : "Credential",
              action : "Read",
              args : [rt.record (["credentialId"], [rt.field ("credentialId", rt.valueOf (answer))])],
              answersRefusal : false,
              seam : rt.nothing}}, {
            tag : ({
              tag : "followUp"} as any),
            ask : {
              atom : "Session",
              action : "Issue",
              args : [rt.field ("principalRef", rt.valueOf (answer)), rt.field ("credentialId", rt.valueOf (answer)), rt.text ("shared todo"), rt.nothing],
              answersRefusal : false,
              seam : rt.nothing}}],
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_equality.equal (appAction, "accept and sign up"),
            () => [{
              tag : ({
                tag : "check"} as any),
              ask : {
                atom : "Actor Identity",
                action : "Read Actor",
                args : [rt.field ("principalRef", rt.valueOf (answer))],
                answersRefusal : false,
                seam : rt.nothing}}, {
              tag : ({
                tag : "check"} as any),
              ask : {
                atom : "Credential",
                action : "Read",
                args : [rt.record (["credentialId"], [rt.field ("credentialId", rt.valueOf (answer))])],
                answersRefusal : false,
                seam : rt.nothing}}, {
              tag : ({
                tag : "followUp"} as any),
              ask : {
                atom : "Session",
                action : "Issue",
                args : [rt.field ("principalRef", rt.valueOf (answer)), rt.field ("credentialId", rt.valueOf (answer)), rt.text ("shared todo"), rt.nothing],
                answersRefusal : false,
                seam : rt.nothing}}],
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_equality.equal (appAction, "finish reset"),
              () => [{
                tag : ({
                  tag : "check"} as any),
                ask : {
                  atom : "Actor Identity",
                  action : "Read Actor",
                  args : [rt.field ("principalRef", rt.valueOf (answer))],
                  answersRefusal : false,
                  seam : rt.nothing}}, {
                tag : ({
                  tag : "check"} as any),
                ask : {
                  atom : "Credential",
                  action : "Read",
                  args : [rt.record (["credentialId"], [rt.field ("credentialId", rt.valueOf (answer))])],
                  answersRefusal : false,
                  seam : rt.nothing}}, {
                tag : ({
                  tag : "followUp"} as any),
                ask : {
                  atom : "Session",
                  action : "Issue",
                  args : [rt.field ("principalRef", rt.valueOf (answer)), rt.field ("credentialId", rt.valueOf (answer)), rt.text ("shared todo"), rt.nothing],
                  answersRefusal : false,
                  seam : rt.nothing}}],
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_equality.equal (appAction, "change password"),
                () => [{
                  tag : ({
                    tag : "check"} as any),
                  ask : {
                    atom : "Actor Identity",
                    action : "Read Actor",
                    args : [rt.field ("principalRef", rt.valueOf (answer))],
                    answersRefusal : false,
                    seam : rt.nothing}}, {
                  tag : ({
                    tag : "check"} as any),
                  ask : {
                    atom : "Credential",
                    action : "Read",
                    args : [rt.record (["credentialId"], [rt.field ("credentialId", rt.valueOf (answer))])],
                    answersRefusal : false,
                    seam : rt.nothing}}, {
                  tag : ({
                    tag : "followUp"} as any),
                  ask : {
                    atom : "Session",
                    action : "Issue",
                    args : [rt.field ("principalRef", rt.valueOf (answer)), rt.field ("credentialId", rt.valueOf (answer)), rt.text ("shared todo"), rt.nothing],
                    answersRefusal : false,
                    seam : rt.nothing}}],
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_equality.equal (appAction, "App permission 49 (a deployment action)"),
                  () => [{
                    tag : ({
                      tag : "check"} as any),
                    ask : {
                      atom : "Actor Identity",
                      action : "Read Actor",
                      args : [rt.field ("principalRef", rt.valueOf (answer))],
                      answersRefusal : false,
                      seam : rt.nothing}}, {
                    tag : ({
                      tag : "check"} as any),
                    ask : {
                      atom : "Credential",
                      action : "Read",
                      args : [rt.record (["credentialId"], [rt.field ("credentialId", rt.valueOf (answer))])],
                      answersRefusal : false,
                      seam : rt.nothing}}, {
                    tag : ({
                      tag : "followUp"} as any),
                    ask : {
                      atom : "Session",
                      action : "Issue",
                      args : [rt.field ("principalRef", rt.valueOf (answer)), rt.field ("credentialId", rt.valueOf (answer)), rt.text ("shared todo"), rt.nothing],
                      answersRefusal : false,
                      seam : rt.nothing}}],
                  () => ([] as any)))))))),
    () => ([] as any));
}

/**
 * the calls owed after Invitation Accept answers, for an app action: where it answers accepted, Actor Identity's Read Actor (Permissions' key need of actor id that pairs grants, Bonds Key 22) then Permissions's Grant (Permissions' follow-up need of Grant, Bonds Follow-up 1; Follow-up 1, Follow-up 2, Follow-up 8)
 */
export function owedAfterInvitationAccept (rt: $type_shared_todo_seam.Runtime, appAction: string, answer: $type_shared_todo_seam.Value) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_equality.equal (rt.tagOf (answer), "accepted"),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_equality.equal (appAction, "accept"),
      () => [{
        tag : ({
          tag : "check"} as any),
        ask : {
          atom : "Actor Identity",
          action : "Read Actor",
          args : [rt.field ("acceptingIdentityRef", rt.valueOf (answer))],
          answersRefusal : false,
          seam : rt.nothing}}, {
        tag : ({
          tag : "followUp"} as any),
        ask : {
          atom : "Permissions",
          action : "Grant",
          args : [rt.field ("acceptingIdentityRef", rt.valueOf (answer)), rt.field ("offeredScope", rt.valueOf (answer))],
          answersRefusal : false,
          seam : rt.nothing}}],
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_equality.equal (appAction, "accept and sign up"),
        () => [{
          tag : ({
            tag : "check"} as any),
          ask : {
            atom : "Actor Identity",
            action : "Read Actor",
            args : [rt.field ("acceptingIdentityRef", rt.valueOf (answer))],
            answersRefusal : false,
            seam : rt.nothing}}, {
          tag : ({
            tag : "followUp"} as any),
          ask : {
            atom : "Permissions",
            action : "Grant",
            args : [rt.field ("acceptingIdentityRef", rt.valueOf (answer)), rt.field ("offeredScope", rt.valueOf (answer))],
            answersRefusal : false,
            seam : rt.nothing}}],
        () => ([] as any))),
    () => ([] as any));
}

/**
 * the calls owed after List Delete List ends keys, one set for each key its input holds, in code-point order (Key 3, Key 32): Task's Delete List Tasks (Task's key need of list id that pairs tasks, Bonds Key 3); task Ordering's Remove List Sequence (task Ordering's key need of opaque that pairs sequences, Bonds Key 3, Bond instance 6); list Ordering's Remove Item Everywhere (list Ordering's key need of item that pairs entries, Bonds Key 3, Bond instance 7); Invitation's Revoke List Invitations (Invitation's key need of list id that pairs invitations, Bonds Key 3)
 */
export function owedAfterListDeleteList (
  rt: $type_shared_todo_seam.Runtime,
  inputs: ReadonlyArray<$type_shared_todo_seam.Value>,
  answer: $type_shared_todo_seam.Value) : any {
  return $mod_core_lib_lists.concat ([$mod_core_lib_lists.map (
    (key: any) => ({
      tag : ({
        tag : "onEnd"} as any),
      ask : {
        atom : "Task",
        action : "Delete List Tasks",
        args : [key],
        answersRefusal : false,
        seam : rt.nothing}}),
    [$mod_core_lib_optionals.withDefault (() => rt.nothing, $mod_core_lib_lists.at (0, inputs))]), $mod_core_lib_lists.map (
    (key: any) => ({
      tag : ({
        tag : "onEnd"} as any),
      ask : {
        atom : "task Ordering",
        action : "Remove List Sequence",
        args : [key],
        answersRefusal : false,
        seam : rt.nothing}}),
    [$mod_core_lib_optionals.withDefault (() => rt.nothing, $mod_core_lib_lists.at (0, inputs))]), $mod_core_lib_lists.map (
    (key: any) => ({
      tag : ({
        tag : "onEnd"} as any),
      ask : {
        atom : "list Ordering",
        action : "Remove Item Everywhere",
        args : [key],
        answersRefusal : false,
        seam : rt.nothing}}),
    [$mod_core_lib_optionals.withDefault (() => rt.nothing, $mod_core_lib_lists.at (0, inputs))]), $mod_core_lib_lists.map (
    (key: any) => ({
      tag : ({
        tag : "onEnd"} as any),
      ask : {
        atom : "Invitation",
        action : "Revoke List Invitations",
        args : [key],
        answersRefusal : false,
        seam : rt.nothing}}),
    [$mod_core_lib_optionals.withDefault (() => rt.nothing, $mod_core_lib_lists.at (0, inputs))])]);
}

/**
 * the calls owed after Task Delete List Tasks ends keys, one set for each key its answer holds, in code-point order (Key 3, Key 32): task Ordering's Remove Item Everywhere (task Ordering's key need of item that pairs entries, Bonds Key 3, Bond instance 5); Assignment's Recall For Task (Assignment's key need of item that pairs assignments, Bonds Key 3, Bond instance 11); Due Date's Clear (Due Date's key need of item that pairs due dates, Bonds Key 3, Bond instance 9)
 */
export function owedAfterTaskDeleteListTasks (
  rt: $type_shared_todo_seam.Runtime,
  inputs: ReadonlyArray<$type_shared_todo_seam.Value>,
  answer: $type_shared_todo_seam.Value) : any {
  return $mod_core_lib_lists.concat ([$mod_core_lib_lists.map (
    (key: any) => ({
      tag : ({
        tag : "onEnd"} as any),
      ask : {
        atom : "task Ordering",
        action : "Remove Item Everywhere",
        args : [key],
        answersRefusal : false,
        seam : rt.nothing}}),
    rt.ordered (rt.items (answer))), $mod_core_lib_lists.map (
    (key: any) => ({
      tag : ({
        tag : "onEnd"} as any),
      ask : {
        atom : "Assignment",
        action : "Recall For Task",
        args : [key],
        answersRefusal : false,
        seam : rt.nothing}}),
    rt.ordered (rt.items (answer))), $mod_core_lib_lists.map (
    (key: any) => ({
      tag : ({
        tag : "onEnd"} as any),
      ask : {
        atom : "Due Date",
        action : "Clear",
        args : [key],
        answersRefusal : false,
        seam : rt.nothing}}),
    rt.ordered (rt.items (answer)))]);
}

/**
 * the call answers what a follow-up offer names and the app action is one its row of the Actions table names no value of the follow-up call for (Bonds Follow-up 8): the follow-up call is owed nothing by owedAfter, and the caller stops
 */
export function owedUnnamed (
  rt: $type_shared_todo_seam.Runtime,
  atom: string,
  action: string,
  appAction: string,
  answer: $type_shared_todo_seam.Value) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.and ($mod_core_lib_equality.equal (atom, "Invitation"), $mod_core_lib_equality.equal (action, "Accept")),
    () => $mod_core_lib_logic.and (
      $mod_core_lib_equality.equal (rt.tagOf (answer), "accepted"),
      $mod_core_lib_logic.not ($mod_core_lib_logic.or ($mod_core_lib_equality.equal (appAction, "accept and sign up"), $mod_core_lib_equality.equal (appAction, "accept")))),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.and ($mod_core_lib_equality.equal (atom, "Credential"), $mod_core_lib_equality.equal (action, "Verify")),
      () => $mod_core_lib_logic.and (
        $mod_core_lib_equality.equal (rt.tagOf (answer), "verified"),
        $mod_core_lib_logic.not ($mod_core_lib_logic.or (
          $mod_core_lib_equality.equal (appAction, "App permission 49 (a deployment action)"),
          $mod_core_lib_logic.or (
            $mod_core_lib_equality.equal (appAction, "change password"),
            $mod_core_lib_logic.or (
              $mod_core_lib_equality.equal (appAction, "finish reset"),
              $mod_core_lib_logic.or (
                $mod_core_lib_equality.equal (appAction, "accept and sign up"),
                $mod_core_lib_logic.or (
                  $mod_core_lib_equality.equal (appAction, "finish sign up"),
                  $mod_core_lib_logic.or (
                    $mod_core_lib_equality.equal (appAction, "sign in with a provider"),
                    $mod_core_lib_equality.equal (appAction, "sign in"))))))))),
      () => false));
}
