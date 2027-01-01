// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step
 */

import type * as $type_shared_todo_runner from "./shared_todo_runner.js";
import type * as $type_shared_todo_seam from "./shared_todo_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_math from "./core/overlay/typescript/lib/math.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";

/**
 * accept and sign up: refuse (App answer 10); refuse (App answer 10); refuse (App answer 10); refuse (App answer 22); call Invitation's Read (the accept and sign up row); call Actor Identity's Mint Actor Id (the accept and sign up row); call Actor Identity's Read Actor (Invitation's key need of actor id that pairs inviters and accepters, Bonds Key 22); call Invitation's Accept (the accept and sign up row); followed Permissions's Grant (Permissions' follow-up need of Grant, Bonds Follow-up 1); call Profile's Create (the accept and sign up row); call Credential's Register (the accept and sign up row); call List's Read List (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7); refuse (Bonds Key 24, Execution Contract Refusal 3 (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7)); call list Ordering's Place Item (the accept and sign up row); call Credential's Verify (the accept and sign up row); refuse (App answer 11); followed Session's Issue (Session's follow-up need of Issue, Bonds Follow-up 1); answer (the accept and sign up row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function acceptAndSignUpOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.not (rt.isText (rt.field ("invitation token", input))),
    () => ({
      tag : "refuse",
      value : {
        code : "invalidRequest",
        carries : ({
          tag : "none"} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.not (rt.isText (rt.field ("password", input))),
      () => ({
        tag : "refuse",
        value : {
          code : "invalidRequest",
          carries : ({
            tag : "none"} as any)}} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.and (
          $mod_core_lib_logic.not (rt.isAbsent (rt.field ("user name", input))),
          $mod_core_lib_logic.not (rt.isText (rt.field ("user name", input)))),
        () => ({
          tag : "refuse",
          value : {
            code : "invalidRequest",
            carries : ({
              tag : "none"} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          rt.shorterThan (rt.field ("password", input), 15),
          () => ({
            tag : "refuse",
            value : {
              code : "passwordTooShort",
              carries : ({
                tag : "none"} as any)}} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_equality.equal (
                            rt.tagOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (6, entries)).own))),
                            "none"),
                          () => ({
                            tag : "refuse",
                            value : {
                              code : "notKnown",
                              carries : ({
                                tag : "none"} as any)}} as any),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_equality.equal (
                                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (8, entries)).own))),
                                  "failedVerification"),
                                () => ({
                                  tag : "refuse",
                                  value : {
                                    code : "failedVerification",
                                    carries : ({
                                      tag : "given",
                                      value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (8, entries)).own)))} as any)}} as any),
                                () => ({
                                  tag : "answer",
                                  value : $mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (8, entries)).kept))} as any)),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "Credential",
                                  action : "Verify",
                                  args : [rt.text ("password"), $mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (1, entries)).own)), rt.field ("password", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "list Ordering",
                                action : "Place Item",
                                args : [$mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (1, entries)).own)), rt.dropSuffix (
                                  ":member",
                                  rt.field (
                                    "offeredScope",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (3, entries)).own)))))],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any))),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "List",
                            action : "Read List",
                            args : [rt.dropSuffix (
                              ":member",
                              rt.field (
                                "offeredScope",
                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (3, entries)).own)))))],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Credential",
                          action : "Register",
                          args : [$mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (1, entries)).own)), rt.text ("password"), $mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (1, entries)).own)), rt.field ("password", input), rt.text (""), rt.noExpiry],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any)),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "Profile",
                        action : "Create",
                        args : [$mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (1, entries)).own)), rt.valueOf (rt.field (
                          "inviteeRef",
                          $mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              rt.items ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (0, entries)).own))))))), rt.omitted ("user name", input)],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Invitation",
                      action : "Accept",
                      args : [rt.field ("invitation token", input), $mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (1, entries)).own))],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any)),
                () => ({
                  tag : "make",
                  value : [{
                    atom : "Actor Identity",
                    action : "Read Actor",
                    args : [$mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (1, entries)).own))],
                    answersRefusal : false,
                    seam : rt.nothing}]} as any)),
              () => ({
                tag : "make",
                value : [{
                  atom : "Actor Identity",
                  action : "Mint Actor Id",
                  args : [rt.nothing],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any)),
            () => ({
              tag : "make",
              value : [{
                atom : "Invitation",
                action : "Read",
                args : [rt.filter (["invitationToken"], [rt.field ("invitation token", input)])],
                answersRefusal : false,
                seam : rt.nothing}]} as any))))));
}

/**
 * accept: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); refuse (App answer 10); call Actor Identity's Read Actor (Invitation's key need of actor id that pairs inviters and accepters, Bonds Key 22); call Invitation's Accept (the accept row); followed Permissions's Grant (Permissions' follow-up need of Grant, Bonds Follow-up 1); call List's Read List (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7); refuse (Bonds Key 24, Execution Contract Refusal 3 (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7)); call list Ordering's Place Item (the accept row); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function acceptOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("invitation token", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_equality.equal (
                        rt.tagOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (4, entries)).own))),
                        "none"),
                      () => ({
                        tag : "refuse",
                        value : {
                          code : "notKnown",
                          carries : ({
                            tag : "none"} as any)}} as any),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                        () => ({
                          tag : "answer",
                          value : $mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (3, entries)).own))} as any),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "list Ordering",
                            action : "Place Item",
                            args : [rt.field (
                              "acceptingIdentityRef",
                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (3, entries)).own)))), rt.dropSuffix (
                              ":member",
                              rt.field (
                                "offeredScope",
                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (3, entries)).own)))))],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any))),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "List",
                        action : "Read List",
                        args : [rt.dropSuffix (
                          ":member",
                          rt.field (
                            "offeredScope",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (3, entries)).own)))))],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Invitation",
                      action : "Accept",
                      args : [rt.field ("invitation token", input), rt.field (
                        "principalRef",
                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (0, entries)).own))))],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any)),
                () => ({
                  tag : "make",
                  value : [{
                    atom : "Actor Identity",
                    action : "Read Actor",
                    args : [rt.field (
                      "principalRef",
                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (0, entries)).own))))],
                    answersRefusal : false,
                    seam : rt.nothing}]} as any)))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * add agent: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 10); call Actor Identity's Read Actor (Permissions' key need of actor id that pairs grants, Bonds Key 22); call List's Read List (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7); refuse (Bonds Key 24, Execution Contract Refusal 3 (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Permissions's Grant (the add agent row); call list Ordering's Place Item (the add agent row, Bond instance 7); call list Ordering's Place Item (the add agent row, Bond instance 7); answer (the add agent row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function addAgentOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (2, entries)).own))),
                  "permitted")),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "denied",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (3, entries)).own))),
                      "permitted")),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "denied",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
                      () => ({
                        tag : "refuse",
                        value : {
                          code : "invalidRequest",
                          carries : ({
                            tag : "none"} as any)}} as any),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_logic.not (rt.isText (rt.field ("agent", input))),
                        () => ({
                          tag : "refuse",
                          value : {
                            code : "invalidRequest",
                            carries : ({
                              tag : "none"} as any)}} as any),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_equality.equal (
                                rt.tagOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (5, entries)).own))),
                                "none"),
                              () => ({
                                tag : "refuse",
                                value : {
                                  code : "notKnown",
                                  carries : ({
                                    tag : "none"} as any)}} as any),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                                () => $mod_core_lib_logic.ifElse (
                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                                  () => $mod_core_lib_logic.ifElse (
                                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                    () => $mod_core_lib_logic.ifElse (
                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 9),
                                      () => ({
                                        tag : "answer",
                                        value : rt.arm ("ok")} as any),
                                      () => ({
                                        tag : "make",
                                        value : [{
                                          atom : "list Ordering",
                                          action : "Place Item",
                                          args : [rt.field (
                                            "principalRef",
                                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_optionals.withDefault (
                                                  () => ({
                                                    own : ([] as any),
                                                    kept : ([] as any)}),
                                                  $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                          answersRefusal : false,
                                          seam : rt.nothing}]} as any)),
                                    () => ({
                                      tag : "make",
                                      value : [{
                                        atom : "list Ordering",
                                        action : "Place Item",
                                        args : [rt.field ("agent", input), rt.field ("list id", input)],
                                        answersRefusal : false,
                                        seam : rt.nothing}]} as any)),
                                  () => ({
                                    tag : "make",
                                    value : [{
                                      atom : "Permissions",
                                      action : "Grant",
                                      args : [rt.field ("agent", input), rt.join ([rt.field ("list id", input), rt.text (":member")])],
                                      answersRefusal : false,
                                      seam : rt.nothing}]} as any)),
                                () => ({
                                  tag : "make",
                                  value : [{
                                    atom : "Actor Identity",
                                    action : "Read Actor",
                                    args : [rt.field (
                                      "principalRef",
                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (0, entries)).own))))],
                                    answersRefusal : false,
                                    seam : rt.nothing}]} as any))),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "List",
                                action : "Read List",
                                args : [rt.field ("list id", input)],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any)),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Actor Identity",
                              action : "Read Actor",
                              args : [rt.field ("agent", input)],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any))))),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Permissions",
                      action : "Permitted",
                      args : [rt.field (
                        "principalRef",
                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("agent", input), rt.text (":keeper")])],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))),
              () => ({
                tag : "make",
                value : [{
                  atom : "Permissions",
                  action : "Permitted",
                  args : [rt.field (
                    "principalRef",
                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * add task: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 9); refuse (App answer 9); refuse (App answer 9); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Task's Add (the add task row); call Task's Read Task (task Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 5); call task Ordering's Place Item (the add task row, Bond instance 6); call list Ordering's Place Item (the add task row, Bond instance 7); answer (the add task row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function addTaskOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidListId",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("description", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidDescription",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.and (
                    $mod_core_lib_logic.not (rt.isAbsent (rt.field ("note", input))),
                    $mod_core_lib_logic.not (rt.isText (rt.field ("note", input)))),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "invalidNote",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_equality.equal (
                        rt.tagOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (2, entries)).own))),
                        "none"),
                      () => ({
                        tag : "refuse",
                        value : {
                          code : "notKnown",
                          carries : ({
                            tag : "none"} as any)}} as any),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                                () => ({
                                  tag : "answer",
                                  value : $mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (4, entries)).own))} as any),
                                () => ({
                                  tag : "make",
                                  value : [{
                                    atom : "list Ordering",
                                    action : "Place Item",
                                    args : [rt.field (
                                      "principalRef",
                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                    answersRefusal : false,
                                    seam : rt.nothing}]} as any)),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "task Ordering",
                                  action : "Place Item",
                                  args : [rt.field ("list id", input), $mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (4, entries)).own))],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Task",
                                action : "Read Task",
                                args : [$mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (4, entries)).own))],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any)),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Task",
                              action : "Add",
                              args : [rt.field ("list id", input), rt.field ("description", input), rt.omitted ("note", input)],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any)),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Actor Identity",
                            action : "Read Actor",
                            args : [rt.field (
                              "principalRef",
                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (0, entries)).own))))],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any))),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "List",
                        action : "Read List",
                        args : [rt.field ("list id", input)],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":member")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * App permission 49 (a deployment action): call Credential's Verify (App permission 49); refuse (App permission 54); followed Session's Issue (Session's follow-up need of Issue, Bonds Follow-up 1); answer (App permission 49), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function appPermission49OverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_equality.equal (
        rt.tagOf ($mod_core_lib_optionals.withDefault (
          () => rt.nothing,
          $mod_core_lib_lists.at (
            0,
            $mod_core_lib_optionals.withDefault (
              () => ({
                own : ([] as any),
                kept : ([] as any)}),
              $mod_core_lib_lists.at (0, entries)).own))),
        "failedVerification"),
      () => ({
        tag : "refuse",
        value : {
          code : "failedVerification",
          carries : ({
            tag : "given",
            value : rt.valueOf ($mod_core_lib_optionals.withDefault (
              () => rt.nothing,
              $mod_core_lib_lists.at (
                0,
                $mod_core_lib_optionals.withDefault (
                  () => ({
                    own : ([] as any),
                    kept : ([] as any)}),
                  $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
      () => ({
        tag : "answer",
        value : $mod_core_lib_optionals.withDefault (
          () => rt.nothing,
          $mod_core_lib_lists.at (
            0,
            $mod_core_lib_optionals.withDefault (
              () => ({
                own : ([] as any),
                kept : ([] as any)}),
              $mod_core_lib_lists.at (0, entries)).kept))} as any)),
    () => ({
      tag : "make",
      value : [{
        atom : "Credential",
        action : "Verify",
        args : [rt.text ("agent key"), rt.beforeLast (".", rt.field ("bearer key", input)), rt.afterLast (".", rt.field ("bearer key", input))],
        answersRefusal : false,
        seam : rt.nothing}]} as any));
}

/**
 * cancel invitation: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 10); call Invitation's Read (the cancel invitation row); refuse (Bonds Key 33, Key 34); call Invitation's Revoke (the cancel invitation row); answer (the cancel invitation row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function cancelInvitationOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (2, entries)).own))),
                  "permitted")),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "denied",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "invalidRequest",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_logic.not (rt.isText (rt.field ("invitation id", input))),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "invalidRequest",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_logic.or (
                          rt.isAbsent (rt.find (
                            "invitationId",
                            $mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (3, entries)).own)),
                            rt.field ("invitation id", input))),
                          $mod_core_lib_logic.not (rt.same (
                            rt.field (
                              "context",
                              rt.find (
                                "invitationId",
                                $mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (3, entries)).own)),
                                rt.field ("invitation id", input))),
                            rt.field ("list id", input)))),
                        () => ({
                          tag : "refuse",
                          value : {
                            code : "notKnown",
                            carries : ({
                              tag : "none"} as any)}} as any),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                          () => ({
                            tag : "answer",
                            value : rt.arm ("ok")} as any),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Invitation",
                              action : "Revoke",
                              args : [rt.field ("invitation id", input), rt.field (
                                "principalRef",
                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (0, entries)).own)))), rt.text ("invitation cancelled")],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any))),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Invitation",
                          action : "Read",
                          args : [rt.filter (["invitationId"], [rt.field ("invitation id", input)])],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any))))),
              () => ({
                tag : "make",
                value : [{
                  atom : "Permissions",
                  action : "Permitted",
                  args : [rt.field (
                    "principalRef",
                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * change password: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); refuse (App answer 10); refuse (App answer 10); refuse (App answer 22); call Credential's Verify (the change password row); refuse (App answer 11); followed Session's Issue (Session's follow-up need of Issue, Bonds Follow-up 1); call Credential's Rotate (the change password row); call Credential's Read (the change password row, Term ending a person's sessions); call Session's Revoke Sessions For Credential (the change password row, Term ending a person's sessions); call Credential's Verify (the change password row); refuse (App answer 11); followed Session's Issue (Session's follow-up need of Issue, Bonds Follow-up 1); answer (the change password row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function changePasswordOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("current password", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("new password", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidRequest",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  rt.shorterThan (rt.field ("new password", input), 15),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "passwordTooShort",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_equality.equal (
                        rt.tagOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (2, entries)).own))),
                        "failedVerification"),
                      () => ({
                        tag : "refuse",
                        value : {
                          code : "failedVerification",
                          carries : ({
                            tag : "given",
                            value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (2, entries)).own)))} as any)}} as any),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_equality.equal (
                                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (6, entries)).own))),
                                  "failedVerification"),
                                () => ({
                                  tag : "refuse",
                                  value : {
                                    code : "failedVerification",
                                    carries : ({
                                      tag : "given",
                                      value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (6, entries)).own)))} as any)}} as any),
                                () => ({
                                  tag : "answer",
                                  value : $mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (6, entries)).kept))} as any)),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "Credential",
                                  action : "Verify",
                                  args : [rt.text ("password"), rt.field (
                                    "principalRef",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("new password", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : $mod_core_lib_lists.map (
                                (item: any) => ({
                                  atom : "Session",
                                  action : "Revoke Sessions For Credential",
                                  args : [rt.field ("credentialId", item)],
                                  answersRefusal : false,
                                  seam : rt.nothing}),
                                rt.items ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (4, entries)).own))))} as any)),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Credential",
                              action : "Read",
                              args : [rt.filter (
                                ["principalRef"],
                                [rt.field (
                                  "principalRef",
                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (0, entries)).own))))])],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any)),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Credential",
                            action : "Rotate",
                            args : [rt.field (
                              "credentialId",
                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (2, entries)).own)))), rt.field ("new password", input), rt.noExpiry],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any))),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "Credential",
                        action : "Verify",
                        args : [rt.text ("password"), rt.field (
                          "principalRef",
                          rt.valueOf ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("current password", input)],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * clear any reaction: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 9); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Task's Read (the clear any reaction row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Reaction's Clear (the clear any reaction row, Bond instance 10); call list Ordering's Place Item (the clear any reaction row, Bond instance 7); answer (the clear any reaction row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function clearAnyReactionOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidItemReference",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (2, entries)).own))),
                      "none"),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "notKnown",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                        () => $mod_core_lib_logic.ifElse (
                          rt.isAbsent (rt.find (
                            "taskId",
                            $mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (4, entries)).own)),
                            rt.field ("task id", input))),
                          () => ({
                            tag : "refuse",
                            value : {
                              code : "notKnown",
                              carries : ({
                                tag : "none"} as any)}} as any),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                              () => ({
                                tag : "answer",
                                value : rt.arm ("ok")} as any),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "list Ordering",
                                  action : "Place Item",
                                  args : [rt.field (
                                    "principalRef",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Reaction",
                                action : "Clear",
                                args : [rt.field ("task id", input)],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any))),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Task",
                            action : "Read",
                            args : [rt.field ("list id", input), rt.seconds (604800)],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Actor Identity",
                          action : "Read Actor",
                          args : [rt.field (
                            "principalRef",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (0, entries)).own))))],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any))),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "List",
                      action : "Read List",
                      args : [rt.field ("list id", input)],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * clear due date: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 10); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Task's Read Active (the clear due date row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Due Date's Clear (the clear due date row, Bond instance 9); call list Ordering's Place Item (the clear due date row, Bond instance 7); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function clearDueDateOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidRequest",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (2, entries)).own))),
                      "none"),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "notKnown",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                        () => $mod_core_lib_logic.ifElse (
                          rt.isAbsent (rt.find (
                            "taskId",
                            $mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (4, entries)).own)),
                            rt.field ("task id", input))),
                          () => ({
                            tag : "refuse",
                            value : {
                              code : "notKnown",
                              carries : ({
                                tag : "none"} as any)}} as any),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                              () => ({
                                tag : "answer",
                                value : $mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (5, entries)).own))} as any),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "list Ordering",
                                  action : "Place Item",
                                  args : [rt.field (
                                    "principalRef",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Due Date",
                                action : "Clear",
                                args : [rt.field ("task id", input)],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any))),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Task",
                            action : "Read Active",
                            args : [rt.field ("list id", input)],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Actor Identity",
                          action : "Read Actor",
                          args : [rt.field (
                            "principalRef",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (0, entries)).own))))],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any))),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "List",
                      action : "Read List",
                      args : [rt.field ("list id", input)],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * clear reaction: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 9); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Task's Read (the clear reaction row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Reaction's Look Up (the clear reaction row, Bond instance 10); call Reaction's Withdraw (the clear reaction row, Bond instance 10); call list Ordering's Place Item (the clear reaction row, Bond instance 7); answer (the clear reaction row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function clearReactionOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidItemReference",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (2, entries)).own))),
                      "none"),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "notKnown",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                        () => $mod_core_lib_logic.ifElse (
                          rt.isAbsent (rt.find (
                            "taskId",
                            $mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (4, entries)).own)),
                            rt.field ("task id", input))),
                          () => ({
                            tag : "refuse",
                            value : {
                              code : "notKnown",
                              carries : ({
                                tag : "none"} as any)}} as any),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt (
                                $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (5, entries)).own)))),
                                0),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                                () => $mod_core_lib_logic.ifElse (
                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                                  () => ({
                                    tag : "answer",
                                    value : rt.arm ("ok")} as any),
                                  () => ({
                                    tag : "make",
                                    value : [{
                                      atom : "list Ordering",
                                      action : "Place Item",
                                      args : [rt.field (
                                        "principalRef",
                                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            $mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                      answersRefusal : false,
                                      seam : rt.nothing}]} as any)),
                                () => ({
                                  tag : "make",
                                  value : [{
                                    atom : "Reaction",
                                    action : "Withdraw",
                                    args : [rt.field (
                                      "principalRef",
                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("task id", input), $mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        rt.items ($mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            $mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (5, entries)).own)))))],
                                    answersRefusal : false,
                                    seam : rt.nothing}]} as any)),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                                () => ({
                                  tag : "answer",
                                  value : rt.arm ("ok")} as any),
                                () => ({
                                  tag : "make",
                                  value : [{
                                    atom : "list Ordering",
                                    action : "Place Item",
                                    args : [rt.field (
                                      "principalRef",
                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                    answersRefusal : false,
                                    seam : rt.nothing}]} as any))),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Reaction",
                                action : "Look Up",
                                args : [rt.field (
                                  "principalRef",
                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("task id", input)],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any))),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Task",
                            action : "Read",
                            args : [rt.field ("list id", input), rt.seconds (604800)],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Actor Identity",
                          action : "Read Actor",
                          args : [rt.field (
                            "principalRef",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (0, entries)).own))))],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any))),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "List",
                      action : "Read List",
                      args : [rt.field ("list id", input)],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":member")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * complete: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 9); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (Task's key need of actor id that pairs completers, Bonds Key 22); call Task's Read (the complete row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Task's Complete (the complete row); call list Ordering's Place Item (the complete row, Bond instance 7); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function completeOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "notKnown",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (2, entries)).own))),
                      "none"),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "notKnown",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                        () => $mod_core_lib_logic.ifElse (
                          rt.isAbsent (rt.find (
                            "taskId",
                            $mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (4, entries)).own)),
                            rt.field ("task id", input))),
                          () => ({
                            tag : "refuse",
                            value : {
                              code : "notKnown",
                              carries : ({
                                tag : "none"} as any)}} as any),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                              () => ({
                                tag : "answer",
                                value : $mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (5, entries)).own))} as any),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "list Ordering",
                                  action : "Place Item",
                                  args : [rt.field (
                                    "principalRef",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Task",
                                action : "Complete",
                                args : [rt.field ("task id", input), rt.field (
                                  "principalRef",
                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (0, entries)).own))))],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any))),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Task",
                            action : "Read",
                            args : [rt.field ("list id", input), rt.seconds (604800)],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Actor Identity",
                          action : "Read Actor",
                          args : [rt.field (
                            "principalRef",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (0, entries)).own))))],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any))),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "List",
                      action : "Read List",
                      args : [rt.field ("list id", input)],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":member")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * decline: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); refuse (App answer 9); call Invitation's Decline (the decline row); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function declineOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("invitation token", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "notKnown",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                () => ({
                  tag : "answer",
                  value : $mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (2, entries)).own))} as any),
                () => ({
                  tag : "make",
                  value : [{
                    atom : "Invitation",
                    action : "Decline",
                    args : [rt.field ("invitation token", input)],
                    answersRefusal : false,
                    seam : rt.nothing}]} as any)))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * delete list: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); call List's Delete List (the delete list row); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function deleteListOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                () => ({
                  tag : "answer",
                  value : $mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (2, entries)).own))} as any),
                () => ({
                  tag : "make",
                  value : [{
                    atom : "List",
                    action : "Delete List",
                    args : [rt.field ("list id", input)],
                    answersRefusal : false,
                    seam : rt.nothing}]} as any)))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * delete task: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 9); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Task's Read (the delete task row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Task's Delete (the delete task row); call list Ordering's Place Item (the delete task row, Bond instance 7); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function deleteTaskOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "notKnown",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (2, entries)).own))),
                      "none"),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "notKnown",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                        () => $mod_core_lib_logic.ifElse (
                          rt.isAbsent (rt.find (
                            "taskId",
                            $mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (4, entries)).own)),
                            rt.field ("task id", input))),
                          () => ({
                            tag : "refuse",
                            value : {
                              code : "notKnown",
                              carries : ({
                                tag : "none"} as any)}} as any),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                              () => ({
                                tag : "answer",
                                value : $mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (5, entries)).own))} as any),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "list Ordering",
                                  action : "Place Item",
                                  args : [rt.field (
                                    "principalRef",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Task",
                                action : "Delete",
                                args : [rt.field ("task id", input)],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any))),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Task",
                            action : "Read",
                            args : [rt.field ("list id", input), rt.seconds (604800)],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Actor Identity",
                          action : "Read Actor",
                          args : [rt.field (
                            "principalRef",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (0, entries)).own))))],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any))),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "List",
                      action : "Read List",
                      args : [rt.field ("list id", input)],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":member")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * drop: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 10); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (Assignment's key need of actor id that pairs assignees, Bonds Key 22); call Task's Read Active (the drop row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Assignment's Release (the drop row, Bond instance 11); call list Ordering's Place Item (the drop row, Bond instance 7); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function dropOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidRequest",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (2, entries)).own))),
                      "none"),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "notKnown",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                        () => $mod_core_lib_logic.ifElse (
                          rt.isAbsent (rt.find (
                            "taskId",
                            $mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (4, entries)).own)),
                            rt.field ("task id", input))),
                          () => ({
                            tag : "refuse",
                            value : {
                              code : "notKnown",
                              carries : ({
                                tag : "none"} as any)}} as any),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                              () => ({
                                tag : "answer",
                                value : $mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (5, entries)).own))} as any),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "list Ordering",
                                  action : "Place Item",
                                  args : [rt.field (
                                    "principalRef",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Assignment",
                                action : "Release",
                                args : [rt.field ("task id", input), rt.field (
                                  "principalRef",
                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (0, entries)).own))))],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any))),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Task",
                            action : "Read Active",
                            args : [rt.field ("list id", input)],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Actor Identity",
                          action : "Read Actor",
                          args : [rt.field (
                            "principalRef",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (0, entries)).own))))],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any))),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "List",
                      action : "Read List",
                      args : [rt.field ("list id", input)],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":member")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * edit task: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 9); refuse (App answer 9); refuse (App answer 9); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Task's Read (the edit task row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Task's Edit (the edit task row); call list Ordering's Place Item (the edit task row, Bond instance 7); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function editTaskOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "notKnown",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.not (rt.isText (rt.field ("new description", input))),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "invalidDescription",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_logic.and (
                      $mod_core_lib_logic.not (rt.isAbsent (rt.field ("new note", input))),
                      $mod_core_lib_logic.not (rt.isText (rt.field ("new note", input)))),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "invalidNote",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_equality.equal (
                          rt.tagOf ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (2, entries)).own))),
                          "none"),
                        () => ({
                          tag : "refuse",
                          value : {
                            code : "notKnown",
                            carries : ({
                              tag : "none"} as any)}} as any),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                            () => $mod_core_lib_logic.ifElse (
                              rt.isAbsent (rt.find (
                                "taskId",
                                $mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (4, entries)).own)),
                                rt.field ("task id", input))),
                              () => ({
                                tag : "refuse",
                                value : {
                                  code : "notKnown",
                                  carries : ({
                                    tag : "none"} as any)}} as any),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                                () => $mod_core_lib_logic.ifElse (
                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                                  () => ({
                                    tag : "answer",
                                    value : $mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (5, entries)).own))} as any),
                                  () => ({
                                    tag : "make",
                                    value : [{
                                      atom : "list Ordering",
                                      action : "Place Item",
                                      args : [rt.field (
                                        "principalRef",
                                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            $mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                      answersRefusal : false,
                                      seam : rt.nothing}]} as any)),
                                () => ({
                                  tag : "make",
                                  value : [{
                                    atom : "Task",
                                    action : "Edit",
                                    args : [rt.field ("task id", input), rt.field ("new description", input), rt.omitted ("new note", input)],
                                    answersRefusal : false,
                                    seam : rt.nothing}]} as any))),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Task",
                                action : "Read",
                                args : [rt.field ("list id", input), rt.seconds (604800)],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any)),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Actor Identity",
                              action : "Read Actor",
                              args : [rt.field (
                                "principalRef",
                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (0, entries)).own))))],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any))),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "List",
                          action : "Read List",
                          args : [rt.field ("list id", input)],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any))))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * finish reset: refuse (App answer 10); refuse (App answer 10); refuse (App answer 10); refuse (App answer 22); call Capability's Redeem (the finish reset row); refuse (App answer 7); refuse (App answer 37); call Credential's Read (the finish reset row); call Credential's Rotate (the finish reset row); call Actor Identity's Read Actor (Credential's key need of actor id that pairs credentials, Bonds Key 22); call Credential's Register (the finish reset row); call Credential's Read (the finish reset row, Term ending a person's sessions); call Session's Revoke Sessions For Credential (the finish reset row, Term ending a person's sessions); answer (the finish reset row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function finishResetOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.not (rt.isText (rt.field ("link token", input))),
    () => ({
      tag : "refuse",
      value : {
        code : "invalidRequest",
        carries : ({
          tag : "none"} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.not (rt.isText (rt.field ("email", input))),
      () => ({
        tag : "refuse",
        value : {
          code : "invalidRequest",
          carries : ({
            tag : "none"} as any)}} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not (rt.isText (rt.field ("new password", input))),
        () => ({
          tag : "refuse",
          value : {
            code : "invalidRequest",
            carries : ({
              tag : "none"} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          rt.shorterThan (rt.field ("new password", input), 15),
          () => ({
            tag : "refuse",
            value : {
              code : "passwordTooShort",
              carries : ({
                tag : "none"} as any)}} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_equality.equal (
                rt.tagOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))),
                "invalid"),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalid",
                  carries : ({
                    tag : "given",
                    value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.same (
                  rt.field (
                    "scope",
                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own)))),
                  rt.text ("reset link"))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalid",
                    carries : ({
                      tag : "given",
                      value : rt.arm ("notKnown")} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_logic.not (rt.isAbsent ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_lists.filter (
                          (item: any) => $mod_core_lib_equality.equal (rt.tagOf (rt.field ("effectiveStatus", item)), "active"),
                          rt.items ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (1, entries)).own)))))))),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                        () => $mod_core_lib_logic.ifElse (
                          rt.isAbsent ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_lists.filter (
                                (item: any) => $mod_core_lib_equality.equal (rt.tagOf (rt.field ("effectiveStatus", item)), "active"),
                                rt.items ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (1, entries)).own))))))),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                                () => ({
                                  tag : "answer",
                                  value : rt.arm ("ok")} as any),
                                () => ({
                                  tag : "make",
                                  value : $mod_core_lib_lists.map (
                                    (item: any) => ({
                                      atom : "Session",
                                      action : "Revoke Sessions For Credential",
                                      args : [rt.field ("credentialId", item)],
                                      answersRefusal : false,
                                      seam : rt.nothing}),
                                    rt.items ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (5, entries)).own))))} as any)),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "Credential",
                                  action : "Read",
                                  args : [rt.filter (
                                    ["principalRef"],
                                    [rt.field (
                                      "allocatorRef",
                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (0, entries)).own))))])],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Credential",
                                action : "Register",
                                args : [rt.field (
                                  "allocatorRef",
                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (0, entries)).own)))), rt.text ("password"), rt.field (
                                  "allocatorRef",
                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("new password", input), rt.text (""), rt.noExpiry],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any)),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                              () => ({
                                tag : "answer",
                                value : rt.arm ("ok")} as any),
                              () => ({
                                tag : "make",
                                value : $mod_core_lib_lists.map (
                                  (item: any) => ({
                                    atom : "Session",
                                    action : "Revoke Sessions For Credential",
                                    args : [rt.field ("credentialId", item)],
                                    answersRefusal : false,
                                    seam : rt.nothing}),
                                  rt.items ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (4, entries)).own))))} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Credential",
                                action : "Read",
                                args : [rt.filter (
                                  ["principalRef"],
                                  [rt.field (
                                    "allocatorRef",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (0, entries)).own))))])],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any))),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Actor Identity",
                            action : "Read Actor",
                            args : [rt.field (
                              "allocatorRef",
                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (0, entries)).own))))],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Credential",
                          action : "Rotate",
                          args : [rt.field (
                            "credentialId",
                            $mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_lists.filter (
                                  (item: any) => $mod_core_lib_equality.equal (rt.tagOf (rt.field ("effectiveStatus", item)), "active"),
                                  rt.items ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (1, entries)).own))))))), rt.field ("new password", input), rt.noExpiry],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any)),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                      () => $mod_core_lib_logic.ifElse (
                        rt.isAbsent ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_lists.filter (
                              (item: any) => $mod_core_lib_equality.equal (rt.tagOf (rt.field ("effectiveStatus", item)), "active"),
                              rt.items ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (1, entries)).own))))))),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                              () => ({
                                tag : "answer",
                                value : rt.arm ("ok")} as any),
                              () => ({
                                tag : "make",
                                value : $mod_core_lib_lists.map (
                                  (item: any) => ({
                                    atom : "Session",
                                    action : "Revoke Sessions For Credential",
                                    args : [rt.field ("credentialId", item)],
                                    answersRefusal : false,
                                    seam : rt.nothing}),
                                  rt.items ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (4, entries)).own))))} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Credential",
                                action : "Read",
                                args : [rt.filter (
                                  ["principalRef"],
                                  [rt.field (
                                    "allocatorRef",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (0, entries)).own))))])],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any)),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Credential",
                              action : "Register",
                              args : [rt.field (
                                "allocatorRef",
                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (0, entries)).own)))), rt.text ("password"), rt.field (
                                "allocatorRef",
                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("new password", input), rt.text (""), rt.noExpiry],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any)),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                            () => ({
                              tag : "answer",
                              value : rt.arm ("ok")} as any),
                            () => ({
                              tag : "make",
                              value : $mod_core_lib_lists.map (
                                (item: any) => ({
                                  atom : "Session",
                                  action : "Revoke Sessions For Credential",
                                  args : [rt.field ("credentialId", item)],
                                  answersRefusal : false,
                                  seam : rt.nothing}),
                                rt.items ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (3, entries)).own))))} as any)),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Credential",
                              action : "Read",
                              args : [rt.filter (
                                ["principalRef"],
                                [rt.field (
                                  "allocatorRef",
                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (0, entries)).own))))])],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any))),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Actor Identity",
                          action : "Read Actor",
                          args : [rt.field (
                            "allocatorRef",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (0, entries)).own))))],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any))),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Credential",
                      action : "Read",
                      args : [rt.filter (
                        ["principalRef", "credentialType"],
                        [rt.field (
                          "allocatorRef",
                          rt.valueOf ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (0, entries)).own)))), rt.text ("password")])],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any)))),
            () => ({
              tag : "make",
              value : [{
                atom : "Capability",
                action : "Redeem",
                args : [rt.join ([rt.field ("link token", input), rt.text ("\n"), rt.normalizedEmail (rt.field ("email", input))])],
                answersRefusal : false,
                seam : rt.nothing}]} as any))))));
}

/**
 * finish sign up: refuse (App answer 10); refuse (App answer 10); refuse (App answer 10); refuse (App answer 10); refuse (App answer 22); call Capability's Redeem (the finish sign up row); refuse (App answer 7); refuse (App answer 36); call Actor Identity's Read Actor (Profile's key need of actor id that pairs profiles, Bonds Key 22); call Profile's Create (the finish sign up row); call Credential's Register (the finish sign up row); call Credential's Verify (the finish sign up row); refuse (App answer 11); followed Session's Issue (Session's follow-up need of Issue, Bonds Follow-up 1); answer (the finish sign up row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function finishSignUpOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.not (rt.isText (rt.field ("link token", input))),
    () => ({
      tag : "refuse",
      value : {
        code : "invalidRequest",
        carries : ({
          tag : "none"} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.not (rt.isText (rt.field ("email", input))),
      () => ({
        tag : "refuse",
        value : {
          code : "invalidRequest",
          carries : ({
            tag : "none"} as any)}} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not (rt.isText (rt.field ("password", input))),
        () => ({
          tag : "refuse",
          value : {
            code : "invalidRequest",
            carries : ({
              tag : "none"} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_logic.and (
            $mod_core_lib_logic.not (rt.isAbsent (rt.field ("user name", input))),
            $mod_core_lib_logic.not (rt.isText (rt.field ("user name", input)))),
          () => ({
            tag : "refuse",
            value : {
              code : "invalidRequest",
              carries : ({
                tag : "none"} as any)}} as any),
          () => $mod_core_lib_logic.ifElse (
            rt.shorterThan (rt.field ("password", input), 15),
            () => ({
              tag : "refuse",
              value : {
                code : "passwordTooShort",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_equality.equal (
                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (0, entries)).own))),
                  "invalid"),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalid",
                    carries : ({
                      tag : "given",
                      value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.not (rt.same (
                    rt.field (
                      "scope",
                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (0, entries)).own)))),
                    rt.text ("sign-up link"))),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "invalid",
                      carries : ({
                        tag : "given",
                        value : rt.arm ("notKnown")} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_equality.equal (
                              rt.tagOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (4, entries)).own))),
                              "failedVerification"),
                            () => ({
                              tag : "refuse",
                              value : {
                                code : "failedVerification",
                                carries : ({
                                  tag : "given",
                                  value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (4, entries)).own)))} as any)}} as any),
                            () => ({
                              tag : "answer",
                              value : $mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (4, entries)).kept))} as any)),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Credential",
                              action : "Verify",
                              args : [rt.text ("password"), rt.field (
                                "allocatorRef",
                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("password", input)],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any)),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Credential",
                            action : "Register",
                            args : [rt.field (
                              "allocatorRef",
                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (0, entries)).own)))), rt.text ("password"), rt.field (
                              "allocatorRef",
                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("password", input), rt.text (""), rt.noExpiry],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Profile",
                          action : "Create",
                          args : [rt.field (
                            "allocatorRef",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("email", input), rt.omitted ("user name", input)],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any)),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "Actor Identity",
                        action : "Read Actor",
                        args : [rt.field (
                          "allocatorRef",
                          rt.valueOf ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (0, entries)).own))))],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)))),
              () => ({
                tag : "make",
                value : [{
                  atom : "Capability",
                  action : "Redeem",
                  args : [rt.join ([rt.field ("link token", input), rt.text ("\n"), rt.normalizedEmail (rt.field ("email", input))])],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any)))))));
}

/**
 * invite: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 10); refuse (App answer 8); refuse (App answer 31); call Actor Identity's Read Actor (Invitation's key need of actor id that pairs inviters and accepters, Bonds Key 22); call List's Read List (Invitation's key need of list id that pairs invitations, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Invitation's key need of list id that pairs invitations, Bonds Key 22)); call Profile's Find By Email (the invite row); call Actor Identity's Mint Actor Id (the invite row); call Invitation's Initiate (the invite row); call Notification's Create (the invite row); call list Ordering's Place Item (the invite row, Bond instance 7); answer (the invite row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function inviteOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (2, entries)).own))),
                  "permitted")),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "denied",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "invalidRequest",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_logic.not (rt.isText (rt.field ("email", input))),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "invalidRequest",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_logic.or (
                        $mod_core_lib_logic.or (
                          rt.isBlank (rt.normalizedEmail (rt.field ("email", input))),
                          $mod_core_lib_logic.not (rt.inValidEmails (rt.normalizedEmail (rt.field ("email", input))))),
                        rt.longerThan (rt.normalizedEmail (rt.field ("email", input)), 254)),
                      () => ({
                        tag : "refuse",
                        value : {
                          code : "invalidEmail",
                          carries : ({
                            tag : "none"} as any)}} as any),
                      () => $mod_core_lib_logic.ifElse (
                        rt.same (rt.domainOf (rt.normalizedEmail (rt.field ("email", input))), rt.text ("agent.invalid")),
                        () => ({
                          tag : "refuse",
                          value : {
                            code : "invalidEmail",
                            carries : ({
                              tag : "none"} as any)}} as any),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_equality.equal (
                                rt.tagOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (4, entries)).own))),
                                "none"),
                              () => ({
                                tag : "refuse",
                                value : {
                                  code : "notKnown",
                                  carries : ({
                                    tag : "none"} as any)}} as any),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                                () => $mod_core_lib_logic.ifElse (
                                  $mod_core_lib_equality.equal (
                                    rt.tagOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (5, entries)).own))),
                                    "none"),
                                  () => $mod_core_lib_logic.ifElse (
                                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                                    () => $mod_core_lib_logic.ifElse (
                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                                      () => $mod_core_lib_logic.ifElse (
                                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                        () => $mod_core_lib_logic.ifElse (
                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 9),
                                          () => ({
                                            tag : "answer",
                                            value : rt.arm ("ok")} as any),
                                          () => ({
                                            tag : "make",
                                            value : [{
                                              atom : "list Ordering",
                                              action : "Place Item",
                                              args : [rt.field (
                                                "principalRef",
                                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                  () => rt.nothing,
                                                  $mod_core_lib_lists.at (
                                                    0,
                                                    $mod_core_lib_optionals.withDefault (
                                                      () => ({
                                                        own : ([] as any),
                                                        kept : ([] as any)}),
                                                      $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                              answersRefusal : false,
                                              seam : rt.nothing}]} as any)),
                                        () => ({
                                          tag : "make",
                                          value : [{
                                            atom : "Notification",
                                            action : "Create",
                                            args : [$mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_optionals.withDefault (
                                                  () => ({
                                                    own : ([] as any),
                                                    kept : ([] as any)}),
                                                  $mod_core_lib_lists.at (6, entries)).own)), rt.text ("list invitation")],
                                            answersRefusal : false,
                                            seam : rt.nothing}]} as any)),
                                      () => ({
                                        tag : "make",
                                        value : [{
                                          atom : "Invitation",
                                          action : "Initiate",
                                          args : [rt.field (
                                            "principalRef",
                                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_optionals.withDefault (
                                                  () => ({
                                                    own : ([] as any),
                                                    kept : ([] as any)}),
                                                  $mod_core_lib_lists.at (0, entries)).own)))), rt.normalizedEmail (rt.field ("email", input)), rt.field ("list id", input), rt.join ([rt.field ("list id", input), rt.text (":member")]), rt.nothing],
                                          answersRefusal : false,
                                          seam : rt.record (["allocatedInvitationToken"], [rt.field ("invitation token", injected)])}]} as any)),
                                    () => ({
                                      tag : "make",
                                      value : [{
                                        atom : "Actor Identity",
                                        action : "Mint Actor Id",
                                        args : [rt.nothing],
                                        answersRefusal : false,
                                        seam : rt.nothing}]} as any)),
                                  () => $mod_core_lib_logic.ifElse (
                                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                                    () => $mod_core_lib_logic.ifElse (
                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                                      () => $mod_core_lib_logic.ifElse (
                                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                        () => ({
                                          tag : "answer",
                                          value : rt.arm ("ok")} as any),
                                        () => ({
                                          tag : "make",
                                          value : [{
                                            atom : "list Ordering",
                                            action : "Place Item",
                                            args : [rt.field (
                                              "principalRef",
                                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                () => rt.nothing,
                                                $mod_core_lib_lists.at (
                                                  0,
                                                  $mod_core_lib_optionals.withDefault (
                                                    () => ({
                                                      own : ([] as any),
                                                      kept : ([] as any)}),
                                                    $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                            answersRefusal : false,
                                            seam : rt.nothing}]} as any)),
                                      () => ({
                                        tag : "make",
                                        value : [{
                                          atom : "Notification",
                                          action : "Create",
                                          args : [rt.field (
                                            "actorId",
                                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_optionals.withDefault (
                                                  () => ({
                                                    own : ([] as any),
                                                    kept : ([] as any)}),
                                                  $mod_core_lib_lists.at (5, entries)).own)))), rt.text ("list invitation")],
                                          answersRefusal : false,
                                          seam : rt.nothing}]} as any)),
                                    () => ({
                                      tag : "make",
                                      value : [{
                                        atom : "Invitation",
                                        action : "Initiate",
                                        args : [rt.field (
                                          "principalRef",
                                          rt.valueOf ($mod_core_lib_optionals.withDefault (
                                            () => rt.nothing,
                                            $mod_core_lib_lists.at (
                                              0,
                                              $mod_core_lib_optionals.withDefault (
                                                () => ({
                                                  own : ([] as any),
                                                  kept : ([] as any)}),
                                                $mod_core_lib_lists.at (0, entries)).own)))), rt.normalizedEmail (rt.field ("email", input)), rt.field ("list id", input), rt.join ([rt.field ("list id", input), rt.text (":member")]), rt.nothing],
                                        answersRefusal : false,
                                        seam : rt.record (["allocatedInvitationToken"], [rt.field ("invitation token", injected)])}]} as any))),
                                () => ({
                                  tag : "make",
                                  value : [{
                                    atom : "Profile",
                                    action : "Find By Email",
                                    args : [rt.field ("email", input)],
                                    answersRefusal : false,
                                    seam : rt.nothing}]} as any))),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "List",
                                action : "Read List",
                                args : [rt.field ("list id", input)],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any)),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Actor Identity",
                              action : "Read Actor",
                              args : [rt.field (
                                "principalRef",
                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (0, entries)).own))))],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any))))))),
              () => ({
                tag : "make",
                value : [{
                  atom : "Permissions",
                  action : "Permitted",
                  args : [rt.field (
                    "principalRef",
                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * leave list: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); call Actor Identity's Read Actor (Permissions' key need of actor id that pairs grants, Bonds Key 22); call List's Read List (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6); refuse (Bonds Key 24, Execution Contract Refusal 3 (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6)); call Permissions's Permitted (the leave list row); refuse (App check 81); call Permissions's Read (the leave list row); call Permissions's Revoke (the leave list row); call task Ordering's Read Order (the leave list row, Bond instance 6); call Task's Read Task (the leave list row); call Assignment's Active For (the leave list row); call Assignment's Recall (the leave list row); call list Ordering's Remove Item (the leave list row, Bond instance 7); answer (the leave list row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function leaveListOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (3, entries)).own))),
                      "none"),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "notKnown",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_equality.equal (
                          rt.tagOf ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (4, entries)).own))),
                          "permitted"),
                        () => ({
                          tag : "refuse",
                          value : {
                            code : "denied",
                            carries : ({
                              tag : "none"} as any)}} as any),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                () => $mod_core_lib_logic.ifElse (
                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 9),
                                  () => $mod_core_lib_logic.ifElse (
                                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 10),
                                    () => $mod_core_lib_logic.ifElse (
                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 11),
                                      () => ({
                                        tag : "answer",
                                        value : rt.arm ("ok")} as any),
                                      () => ({
                                        tag : "make",
                                        value : [{
                                          atom : "list Ordering",
                                          action : "Remove Item",
                                          args : [rt.field (
                                            "principalRef",
                                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_optionals.withDefault (
                                                  () => ({
                                                    own : ([] as any),
                                                    kept : ([] as any)}),
                                                  $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                          answersRefusal : false,
                                          seam : rt.nothing}]} as any)),
                                    () => ({
                                      tag : "make",
                                      value : $mod_core_lib_lists.map (
                                        (item: any) => ({
                                          atom : "Assignment",
                                          action : "Recall",
                                          args : [rt.field ("assignmentId", rt.valueOf (rt.field ("p0", item)))],
                                          answersRefusal : false,
                                          seam : rt.nothing}),
                                        $mod_core_lib_lists.filter (
                                          (item: any) => $mod_core_lib_logic.and (
                                            $mod_core_lib_logic.and (
                                              $mod_core_lib_logic.and (
                                                $mod_core_lib_equality.equal (rt.tagOf (rt.field ("p0", item)), "assignment"),
                                                rt.same (
                                                  rt.field ("assigneeRef", rt.valueOf (rt.field ("p0", item))),
                                                  rt.field (
                                                    "principalRef",
                                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                      () => rt.nothing,
                                                      $mod_core_lib_lists.at (
                                                        0,
                                                        $mod_core_lib_optionals.withDefault (
                                                          () => ({
                                                            own : ([] as any),
                                                            kept : ([] as any)}),
                                                          $mod_core_lib_lists.at (0, entries)).own)))))),
                                              rt.same (rt.field ("listId", rt.field ("p1", item)), rt.field ("list id", input))),
                                            rt.isBlank (rt.field ("completedAt", rt.field ("p1", item)))),
                                          $mod_core_lib_lists.zipWith (
                                            (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                            rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (9, entries)).own)),
                                            rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (8, entries)).own)))))} as any)),
                                  () => ({
                                    tag : "make",
                                    value : $mod_core_lib_lists.map (
                                      (item: any) => ({
                                        atom : "Assignment",
                                        action : "Active For",
                                        args : [item],
                                        answersRefusal : false,
                                        seam : rt.nothing}),
                                      rt.items ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (7, entries)).own))))} as any)),
                                () => ({
                                  tag : "make",
                                  value : $mod_core_lib_lists.map (
                                    (item: any) => ({
                                      atom : "Task",
                                      action : "Read Task",
                                      args : [item],
                                      answersRefusal : false,
                                      seam : rt.nothing}),
                                    rt.items ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (7, entries)).own))))} as any)),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "task Ordering",
                                  action : "Read Order",
                                  args : [rt.field ("list id", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Permissions",
                                action : "Revoke",
                                args : [rt.field (
                                  "grantId",
                                  $mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_lists.filter (
                                        (item: any) => $mod_core_lib_logic.and (
                                          $mod_core_lib_logic.and (
                                            $mod_core_lib_equality.equal (rt.tagOf (rt.field ("status", item)), "active"),
                                            rt.same (
                                              rt.field ("subjectRef", item),
                                              rt.field (
                                                "principalRef",
                                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                  () => rt.nothing,
                                                  $mod_core_lib_lists.at (
                                                    0,
                                                    $mod_core_lib_optionals.withDefault (
                                                      () => ({
                                                        own : ([] as any),
                                                        kept : ([] as any)}),
                                                      $mod_core_lib_lists.at (0, entries)).own)))))),
                                          rt.same (rt.field ("actionScope", item), rt.join ([rt.field ("list id", input), rt.text (":member")]))),
                                        rt.items ($mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            $mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (5, entries)).own)))))))],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any)),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Permissions",
                              action : "Read",
                              args : [rt.filter (
                                ["subjectRef", "actionScope", "status"],
                                [rt.field (
                                  "principalRef",
                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":member")]), rt.text ("active")])],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any))),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Permissions",
                          action : "Permitted",
                          args : [rt.field (
                            "principalRef",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any))),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "List",
                      action : "Read List",
                      args : [rt.field ("list id", input)],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any)),
                () => ({
                  tag : "make",
                  value : [{
                    atom : "Actor Identity",
                    action : "Read Actor",
                    args : [rt.field (
                      "principalRef",
                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (0, entries)).own))))],
                    answersRefusal : false,
                    seam : rt.nothing}]} as any)))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":member")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * make agent: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); refuse (App answer 10); refuse (App answer 30); call Actor Identity's Read Actor (Permissions' key need of actor id that pairs grants, Bonds Key 22); call Actor Identity's Mint Actor Id (the make agent row); call Actor Identity's Read Actor (Profile's key need of actor id that pairs profiles, Bonds Key 22); call Profile's Create (the make agent row); call Permissions's Grant (the make agent row); answer (the make agent row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function makeAgentOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("user name", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                rt.isBlank (rt.trimmed (rt.field ("user name", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidUserName",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                          () => ({
                            tag : "answer",
                            value : $mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (3, entries)).own))} as any),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Permissions",
                              action : "Grant",
                              args : [rt.field (
                                "principalRef",
                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([$mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (3, entries)).own)), rt.text (":keeper")])],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any)),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Profile",
                            action : "Create",
                            args : [$mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (3, entries)).own)), rt.join ([$mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (3, entries)).own)), rt.text ("@"), rt.text ("agent.invalid")]), rt.field ("user name", input)],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Actor Identity",
                          action : "Read Actor",
                          args : [$mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (3, entries)).own))],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any)),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "Actor Identity",
                        action : "Mint Actor Id",
                        args : [rt.text ("ai")],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Actor Identity",
                      action : "Read Actor",
                      args : [rt.field (
                        "principalRef",
                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (0, entries)).own))))],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * make list: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); refuse (App answer 10); call List's Make List (the make list row); call Actor Identity's Read Actor (the make list row); call Permissions's Read (the make list row); call Permissions's Grant (the make list row); call Permissions's Grant (the make list row); call Actor Identity's Read Actor (Permissions' key need of actor id that pairs grants, Bonds Key 22); call Permissions's Grant (the make list row, App check 74); call Permissions's Grant (the make list row, App check 74); call List's Read List (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7); refuse (Bonds Key 24, Execution Contract Refusal 3 (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7)); call list Ordering's Place Item (the make list row); call list Ordering's Place Item (the make list row); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function makeListOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_logic.not (rt.isText (rt.field ("name", input))),
          () => ({
            tag : "refuse",
            value : {
              code : "invalidRequest",
              carries : ({
                tag : "none"} as any)}} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
              () => $mod_core_lib_logic.ifElse (
                rt.same (
                  rt.field (
                    "actorType",
                    $mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (2, entries)).own))),
                  rt.text ("ai")),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt (
                          $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (3, entries)).own)))),
                          0),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt (
                              $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (3, entries)).own)))),
                              0),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt (
                                  $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (3, entries)).own)))),
                                  0),
                                () => $mod_core_lib_logic.ifElse (
                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                  () => $mod_core_lib_logic.ifElse (
                                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 9),
                                    () => $mod_core_lib_logic.ifElse (
                                      $mod_core_lib_equality.equal (
                                        rt.tagOf ($mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            $mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (9, entries)).own))),
                                        "none"),
                                      () => ({
                                        tag : "refuse",
                                        value : {
                                          code : "notKnown",
                                          carries : ({
                                            tag : "none"} as any)}} as any),
                                      () => $mod_core_lib_logic.ifElse (
                                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 10),
                                        () => $mod_core_lib_logic.ifElse (
                                          $mod_core_lib_ordering.gt (
                                            $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_optionals.withDefault (
                                                  () => ({
                                                    own : ([] as any),
                                                    kept : ([] as any)}),
                                                  $mod_core_lib_lists.at (3, entries)).own)))),
                                            0),
                                          () => $mod_core_lib_logic.ifElse (
                                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 11),
                                            () => ({
                                              tag : "answer",
                                              value : $mod_core_lib_optionals.withDefault (
                                                () => rt.nothing,
                                                $mod_core_lib_lists.at (
                                                  0,
                                                  $mod_core_lib_optionals.withDefault (
                                                    () => ({
                                                      own : ([] as any),
                                                      kept : ([] as any)}),
                                                    $mod_core_lib_lists.at (1, entries)).own))} as any),
                                            () => ({
                                              tag : "make",
                                              value : [{
                                                atom : "list Ordering",
                                                action : "Place Item",
                                                args : [rt.field (
                                                  "subjectRef",
                                                  $mod_core_lib_optionals.withDefault (
                                                    () => rt.nothing,
                                                    $mod_core_lib_lists.at (
                                                      0,
                                                      rt.items ($mod_core_lib_optionals.withDefault (
                                                        () => rt.nothing,
                                                        $mod_core_lib_lists.at (
                                                          0,
                                                          $mod_core_lib_optionals.withDefault (
                                                            () => ({
                                                              own : ([] as any),
                                                              kept : ([] as any)}),
                                                            $mod_core_lib_lists.at (3, entries)).own)))))), $mod_core_lib_optionals.withDefault (
                                                  () => rt.nothing,
                                                  $mod_core_lib_lists.at (
                                                    0,
                                                    $mod_core_lib_optionals.withDefault (
                                                      () => ({
                                                        own : ([] as any),
                                                        kept : ([] as any)}),
                                                      $mod_core_lib_lists.at (1, entries)).own))],
                                                answersRefusal : false,
                                                seam : rt.nothing}]} as any)),
                                          () => ({
                                            tag : "answer",
                                            value : $mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_optionals.withDefault (
                                                  () => ({
                                                    own : ([] as any),
                                                    kept : ([] as any)}),
                                                  $mod_core_lib_lists.at (1, entries)).own))} as any)),
                                        () => ({
                                          tag : "make",
                                          value : [{
                                            atom : "list Ordering",
                                            action : "Place Item",
                                            args : [rt.field (
                                              "principalRef",
                                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                () => rt.nothing,
                                                $mod_core_lib_lists.at (
                                                  0,
                                                  $mod_core_lib_optionals.withDefault (
                                                    () => ({
                                                      own : ([] as any),
                                                      kept : ([] as any)}),
                                                    $mod_core_lib_lists.at (0, entries)).own)))), $mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_optionals.withDefault (
                                                  () => ({
                                                    own : ([] as any),
                                                    kept : ([] as any)}),
                                                  $mod_core_lib_lists.at (1, entries)).own))],
                                            answersRefusal : false,
                                            seam : rt.nothing}]} as any))),
                                    () => ({
                                      tag : "make",
                                      value : [{
                                        atom : "List",
                                        action : "Read List",
                                        args : [$mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            $mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (1, entries)).own))],
                                        answersRefusal : false,
                                        seam : rt.nothing}]} as any)),
                                  () => ({
                                    tag : "make",
                                    value : [{
                                      atom : "Permissions",
                                      action : "Grant",
                                      args : [rt.field (
                                        "subjectRef",
                                        $mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            rt.items ($mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_optionals.withDefault (
                                                  () => ({
                                                    own : ([] as any),
                                                    kept : ([] as any)}),
                                                  $mod_core_lib_lists.at (3, entries)).own)))))), rt.join ([$mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (1, entries)).own)), rt.text (":member")])],
                                      answersRefusal : false,
                                      seam : rt.nothing}]} as any)),
                                () => $mod_core_lib_logic.ifElse (
                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                  () => $mod_core_lib_logic.ifElse (
                                    $mod_core_lib_equality.equal (
                                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (8, entries)).own))),
                                      "none"),
                                    () => ({
                                      tag : "refuse",
                                      value : {
                                        code : "notKnown",
                                        carries : ({
                                          tag : "none"} as any)}} as any),
                                    () => $mod_core_lib_logic.ifElse (
                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 9),
                                      () => ({
                                        tag : "answer",
                                        value : $mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            $mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (1, entries)).own))} as any),
                                      () => ({
                                        tag : "make",
                                        value : [{
                                          atom : "list Ordering",
                                          action : "Place Item",
                                          args : [rt.field (
                                            "principalRef",
                                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_optionals.withDefault (
                                                  () => ({
                                                    own : ([] as any),
                                                    kept : ([] as any)}),
                                                  $mod_core_lib_lists.at (0, entries)).own)))), $mod_core_lib_optionals.withDefault (
                                            () => rt.nothing,
                                            $mod_core_lib_lists.at (
                                              0,
                                              $mod_core_lib_optionals.withDefault (
                                                () => ({
                                                  own : ([] as any),
                                                  kept : ([] as any)}),
                                                $mod_core_lib_lists.at (1, entries)).own))],
                                          answersRefusal : false,
                                          seam : rt.nothing}]} as any))),
                                  () => ({
                                    tag : "make",
                                    value : [{
                                      atom : "List",
                                      action : "Read List",
                                      args : [$mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (1, entries)).own))],
                                      answersRefusal : false,
                                      seam : rt.nothing}]} as any))),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "Permissions",
                                  action : "Grant",
                                  args : [rt.field (
                                    "subjectRef",
                                    $mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        rt.items ($mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            $mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (3, entries)).own)))))), rt.join ([$mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (1, entries)).own)), rt.text (":author")])],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_equality.equal (
                                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (7, entries)).own))),
                                  "none"),
                                () => ({
                                  tag : "refuse",
                                  value : {
                                    code : "notKnown",
                                    carries : ({
                                      tag : "none"} as any)}} as any),
                                () => $mod_core_lib_logic.ifElse (
                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                  () => ({
                                    tag : "answer",
                                    value : $mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (1, entries)).own))} as any),
                                  () => ({
                                    tag : "make",
                                    value : [{
                                      atom : "list Ordering",
                                      action : "Place Item",
                                      args : [rt.field (
                                        "principalRef",
                                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            $mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (0, entries)).own)))), $mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (1, entries)).own))],
                                      answersRefusal : false,
                                      seam : rt.nothing}]} as any))),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "List",
                                  action : "Read List",
                                  args : [$mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (1, entries)).own))],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any))),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Actor Identity",
                              action : "Read Actor",
                              args : [rt.field (
                                "subjectRef",
                                $mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    rt.items ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (3, entries)).own))))))],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any)),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_equality.equal (
                              rt.tagOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (6, entries)).own))),
                              "none"),
                            () => ({
                              tag : "refuse",
                              value : {
                                code : "notKnown",
                                carries : ({
                                  tag : "none"} as any)}} as any),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                              () => ({
                                tag : "answer",
                                value : $mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (1, entries)).own))} as any),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "list Ordering",
                                  action : "Place Item",
                                  args : [rt.field (
                                    "principalRef",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (0, entries)).own)))), $mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (1, entries)).own))],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any))),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "List",
                              action : "Read List",
                              args : [$mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (1, entries)).own))],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any))),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Permissions",
                          action : "Grant",
                          args : [rt.field (
                            "principalRef",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([$mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (1, entries)).own)), rt.text (":member")])],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any)),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "Permissions",
                        action : "Grant",
                        args : [rt.field (
                          "principalRef",
                          rt.valueOf ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([$mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (1, entries)).own)), rt.text (":author")])],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Permissions",
                      action : "Read",
                      args : [rt.filter (
                        ["actionScope"],
                        [rt.join ([rt.field (
                          "principalRef",
                          rt.valueOf ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (0, entries)).own)))), rt.text (":keeper")])])],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any)),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_equality.equal (
                          rt.tagOf ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (5, entries)).own))),
                          "none"),
                        () => ({
                          tag : "refuse",
                          value : {
                            code : "notKnown",
                            carries : ({
                              tag : "none"} as any)}} as any),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                          () => ({
                            tag : "answer",
                            value : $mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (1, entries)).own))} as any),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "list Ordering",
                              action : "Place Item",
                              args : [rt.field (
                                "principalRef",
                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (0, entries)).own)))), $mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (1, entries)).own))],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any))),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "List",
                          action : "Read List",
                          args : [$mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (1, entries)).own))],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any)),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "Permissions",
                        action : "Grant",
                        args : [rt.field (
                          "principalRef",
                          rt.valueOf ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([$mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (1, entries)).own)), rt.text (":member")])],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Permissions",
                      action : "Grant",
                      args : [rt.field (
                        "principalRef",
                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([$mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (1, entries)).own)), rt.text (":author")])],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))),
              () => ({
                tag : "make",
                value : [{
                  atom : "Actor Identity",
                  action : "Read Actor",
                  args : [rt.field (
                    "principalRef",
                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own))))],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any)),
            () => ({
              tag : "make",
              value : [{
                atom : "List",
                action : "Make List",
                args : [rt.field ("name", input), rt.field (
                  "principalRef",
                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (0, entries)).own))))],
                answersRefusal : false,
                seam : rt.nothing}]} as any)))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * move task: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 10); refuse (App answer 9); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Task's Read Active (the move task row); refuse (App check 1, Bonds Key 24 (the Actions section)); call task Ordering's Move Item (the move task row, Bond instance 5, Bond instance 6); call list Ordering's Place Item (the move task row, Bond instance 7); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function moveTaskOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidRequest",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.and (
                    $mod_core_lib_logic.not (rt.isAbsent (rt.field ("place", input))),
                    $mod_core_lib_logic.not (rt.isWhole (rt.field ("place", input)))),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "invalidPlace",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_equality.equal (
                        rt.tagOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (2, entries)).own))),
                        "none"),
                      () => ({
                        tag : "refuse",
                        value : {
                          code : "notKnown",
                          carries : ({
                            tag : "none"} as any)}} as any),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                          () => $mod_core_lib_logic.ifElse (
                            rt.isAbsent (rt.find (
                              "taskId",
                              $mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (4, entries)).own)),
                              rt.field ("task id", input))),
                            () => ({
                              tag : "refuse",
                              value : {
                                code : "notKnown",
                                carries : ({
                                  tag : "none"} as any)}} as any),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                                () => ({
                                  tag : "answer",
                                  value : $mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (5, entries)).own))} as any),
                                () => ({
                                  tag : "make",
                                  value : [{
                                    atom : "list Ordering",
                                    action : "Place Item",
                                    args : [rt.field (
                                      "principalRef",
                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                    answersRefusal : false,
                                    seam : rt.nothing}]} as any)),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "task Ordering",
                                  action : "Move Item",
                                  args : [rt.field ("list id", input), rt.field ("task id", input), rt.field ("place", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any))),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Task",
                              action : "Read Active",
                              args : [rt.field ("list id", input)],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any)),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Actor Identity",
                            action : "Read Actor",
                            args : [rt.field (
                              "principalRef",
                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (0, entries)).own))))],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any))),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "List",
                        action : "Read List",
                        args : [rt.field ("list id", input)],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * move to list: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 9); refuse (App answer 9); refuse (App answer 27); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Task's Read Active (the move to list row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Task's Move (the move to list row); call task Ordering's Remove Item (the move to list row, Bond instance 5, Bond instance 6); call task Ordering's Place Item (the move to list row, Bond instance 5); call Assignment's Active For (the move to list row, Bond instance 11); call Actor Identity's Read Actor (Permissions' key need of actor id that pairs grants, Bonds Key 22); call Permissions's Permitted (the move to list row); call Assignment's Recall For Task (the move to list row, Bond instance 11, App check 42); call Reaction's Count (the move to list row, Bond instance 10); call Permissions's Read (the move to list row); call Reaction's Look Up (the move to list row, Bond instance 10); call Actor Identity's Read Actor (Permissions' key need of actor id that pairs grants, Bonds Key 22); call Permissions's Permitted (the move to list row); call Reaction's Clear (the move to list row, Bond instance 10, App check 73); call list Ordering's Place Item (the move to list row); answer (the move to list row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function moveToListOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (2, entries)).own))),
                  "permitted")),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "denied",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "invalidRequest",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "notKnown",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_logic.not (rt.isText (rt.field ("new list id", input))),
                      () => ({
                        tag : "refuse",
                        value : {
                          code : "invalidListId",
                          carries : ({
                            tag : "none"} as any)}} as any),
                      () => $mod_core_lib_logic.ifElse (
                        rt.same (rt.field ("new list id", input), rt.field ("list id", input)),
                        () => ({
                          tag : "refuse",
                          value : {
                            code : "invalidRequest",
                            carries : ({
                              tag : "none"} as any)}} as any),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_equality.equal (
                              rt.tagOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (3, entries)).own))),
                              "none"),
                            () => ({
                              tag : "refuse",
                              value : {
                                code : "notKnown",
                                carries : ({
                                  tag : "none"} as any)}} as any),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_equality.equal (
                                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (4, entries)).own))),
                                  "none"),
                                () => ({
                                  tag : "refuse",
                                  value : {
                                    code : "notKnown",
                                    carries : ({
                                      tag : "none"} as any)}} as any),
                                () => $mod_core_lib_logic.ifElse (
                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                                  () => $mod_core_lib_logic.ifElse (
                                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                                    () => $mod_core_lib_logic.ifElse (
                                      rt.isAbsent (rt.find (
                                        "taskId",
                                        $mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            $mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (6, entries)).own)),
                                        rt.field ("task id", input))),
                                      () => ({
                                        tag : "refuse",
                                        value : {
                                          code : "notKnown",
                                          carries : ({
                                            tag : "none"} as any)}} as any),
                                      () => $mod_core_lib_logic.ifElse (
                                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                                        () => $mod_core_lib_logic.ifElse (
                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                          () => $mod_core_lib_logic.ifElse (
                                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 9),
                                            () => $mod_core_lib_logic.ifElse (
                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 10),
                                              () => $mod_core_lib_logic.ifElse (
                                                $mod_core_lib_equality.equal (
                                                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                                                    () => rt.nothing,
                                                    $mod_core_lib_lists.at (
                                                      0,
                                                      $mod_core_lib_optionals.withDefault (
                                                        () => ({
                                                          own : ([] as any),
                                                          kept : ([] as any)}),
                                                        $mod_core_lib_lists.at (10, entries)).own))),
                                                  "assignment"),
                                                () => $mod_core_lib_logic.ifElse (
                                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 11),
                                                  () => $mod_core_lib_logic.ifElse (
                                                    $mod_core_lib_equality.equal (
                                                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                                                        () => rt.nothing,
                                                        $mod_core_lib_lists.at (
                                                          0,
                                                          $mod_core_lib_optionals.withDefault (
                                                            () => ({
                                                              own : ([] as any),
                                                              kept : ([] as any)}),
                                                            $mod_core_lib_lists.at (10, entries)).own))),
                                                      "assignment"),
                                                    () => $mod_core_lib_logic.ifElse (
                                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 12),
                                                      () => $mod_core_lib_logic.ifElse (
                                                        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                                                          rt.tagOf ($mod_core_lib_optionals.withDefault (
                                                            () => rt.nothing,
                                                            $mod_core_lib_lists.at (
                                                              0,
                                                              $mod_core_lib_optionals.withDefault (
                                                                () => ({
                                                                  own : ([] as any),
                                                                  kept : ([] as any)}),
                                                                $mod_core_lib_lists.at (12, entries)).own))),
                                                          "permitted")),
                                                        () => $mod_core_lib_logic.ifElse (
                                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 13),
                                                          () => $mod_core_lib_logic.ifElse (
                                                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 14),
                                                            () => $mod_core_lib_logic.ifElse (
                                                              $mod_core_lib_ordering.gt (
                                                                $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                                  () => rt.nothing,
                                                                  $mod_core_lib_lists.at (
                                                                    0,
                                                                    $mod_core_lib_optionals.withDefault (
                                                                      () => ({
                                                                        own : ([] as any),
                                                                        kept : ([] as any)}),
                                                                      $mod_core_lib_lists.at (14, entries)).own)))),
                                                                0),
                                                              () => $mod_core_lib_logic.ifElse (
                                                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 15),
                                                                () => $mod_core_lib_logic.ifElse (
                                                                  $mod_core_lib_ordering.gt (
                                                                    $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                                      () => rt.nothing,
                                                                      $mod_core_lib_lists.at (
                                                                        0,
                                                                        $mod_core_lib_optionals.withDefault (
                                                                          () => ({
                                                                            own : ([] as any),
                                                                            kept : ([] as any)}),
                                                                          $mod_core_lib_lists.at (14, entries)).own)))),
                                                                    0),
                                                                  () => $mod_core_lib_logic.ifElse (
                                                                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 16),
                                                                    () => $mod_core_lib_logic.ifElse (
                                                                      $mod_core_lib_ordering.gt (
                                                                        $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                                          () => rt.nothing,
                                                                          $mod_core_lib_lists.at (
                                                                            0,
                                                                            $mod_core_lib_optionals.withDefault (
                                                                              () => ({
                                                                                own : ([] as any),
                                                                                kept : ([] as any)}),
                                                                              $mod_core_lib_lists.at (14, entries)).own)))),
                                                                        0),
                                                                      () => $mod_core_lib_logic.ifElse (
                                                                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 17),
                                                                        () => $mod_core_lib_logic.ifElse (
                                                                          $mod_core_lib_ordering.gt (
                                                                            $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                                              () => rt.nothing,
                                                                              $mod_core_lib_lists.at (
                                                                                0,
                                                                                $mod_core_lib_optionals.withDefault (
                                                                                  () => ({
                                                                                    own : ([] as any),
                                                                                    kept : ([] as any)}),
                                                                                  $mod_core_lib_lists.at (14, entries)).own)))),
                                                                            0),
                                                                          () => $mod_core_lib_logic.ifElse (
                                                                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 18),
                                                                            () => $mod_core_lib_logic.ifElse (
                                                                              $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                                                                                rt.tagOf ($mod_core_lib_optionals.withDefault (
                                                                                  () => rt.nothing,
                                                                                  $mod_core_lib_lists.at (
                                                                                    0,
                                                                                    $mod_core_lib_optionals.withDefault (
                                                                                      () => ({
                                                                                        own : ([] as any),
                                                                                        kept : ([] as any)}),
                                                                                      $mod_core_lib_lists.at (18, entries)).own))),
                                                                                "permitted")),
                                                                              () => $mod_core_lib_logic.ifElse (
                                                                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 19),
                                                                                () => $mod_core_lib_logic.ifElse (
                                                                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 20),
                                                                                  () => ({
                                                                                    tag : "answer",
                                                                                    value : $mod_core_lib_optionals.withDefault (
                                                                                      () => rt.nothing,
                                                                                      $mod_core_lib_lists.at (
                                                                                        0,
                                                                                        $mod_core_lib_optionals.withDefault (
                                                                                          () => ({
                                                                                            own : ([] as any),
                                                                                            kept : ([] as any)}),
                                                                                          $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                                  () => ({
                                                                                    tag : "make",
                                                                                    value : $mod_core_lib_lists.map (
                                                                                      (item: any) => ({
                                                                                        atom : "list Ordering",
                                                                                        action : "Place Item",
                                                                                        args : [rt.field (
                                                                                          "principalRef",
                                                                                          rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                            () => rt.nothing,
                                                                                            $mod_core_lib_lists.at (
                                                                                              0,
                                                                                              $mod_core_lib_optionals.withDefault (
                                                                                                () => ({
                                                                                                  own : ([] as any),
                                                                                                  kept : ([] as any)}),
                                                                                                $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                                        answersRefusal : false,
                                                                                        seam : rt.nothing}),
                                                                                      [rt.field ("list id", input), rt.field ("new list id", input)])} as any)),
                                                                                () => ({
                                                                                  tag : "make",
                                                                                  value : [{
                                                                                    atom : "Reaction",
                                                                                    action : "Clear",
                                                                                    args : [rt.field ("task id", input)],
                                                                                    answersRefusal : false,
                                                                                    seam : rt.nothing}]} as any)),
                                                                              () => $mod_core_lib_logic.ifElse (
                                                                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 19),
                                                                                () => ({
                                                                                  tag : "answer",
                                                                                  value : $mod_core_lib_optionals.withDefault (
                                                                                    () => rt.nothing,
                                                                                    $mod_core_lib_lists.at (
                                                                                      0,
                                                                                      $mod_core_lib_optionals.withDefault (
                                                                                        () => ({
                                                                                          own : ([] as any),
                                                                                          kept : ([] as any)}),
                                                                                        $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                                () => ({
                                                                                  tag : "make",
                                                                                  value : $mod_core_lib_lists.map (
                                                                                    (item: any) => ({
                                                                                      atom : "list Ordering",
                                                                                      action : "Place Item",
                                                                                      args : [rt.field (
                                                                                        "principalRef",
                                                                                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                          () => rt.nothing,
                                                                                          $mod_core_lib_lists.at (
                                                                                            0,
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => ({
                                                                                                own : ([] as any),
                                                                                                kept : ([] as any)}),
                                                                                              $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                                      answersRefusal : false,
                                                                                      seam : rt.nothing}),
                                                                                    [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                                            () => ({
                                                                              tag : "make",
                                                                              value : [{
                                                                                atom : "Permissions",
                                                                                action : "Permitted",
                                                                                args : [rt.field (
                                                                                  "subjectRef",
                                                                                  rt.field (
                                                                                    "p0",
                                                                                    $mod_core_lib_optionals.withDefault (
                                                                                      () => rt.nothing,
                                                                                      $mod_core_lib_lists.at (
                                                                                        0,
                                                                                        $mod_core_lib_lists.filter (
                                                                                          (item: any) => $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (rt.items (rt.field ("p1", item))), 0),
                                                                                          $mod_core_lib_lists.zipWith (
                                                                                            (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                            rt.items ($mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                $mod_core_lib_optionals.withDefault (
                                                                                                  () => ({
                                                                                                    own : ([] as any),
                                                                                                    kept : ([] as any)}),
                                                                                                  $mod_core_lib_lists.at (15, entries)).own))),
                                                                                            rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                              () => ({
                                                                                                own : ([] as any),
                                                                                                kept : ([] as any)}),
                                                                                              $mod_core_lib_lists.at (16, entries)).own)))))))), rt.join ([rt.field ("new list id", input), rt.text (":member")])],
                                                                                answersRefusal : false,
                                                                                seam : rt.nothing}]} as any)),
                                                                          () => $mod_core_lib_logic.ifElse (
                                                                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 18),
                                                                            () => ({
                                                                              tag : "answer",
                                                                              value : $mod_core_lib_optionals.withDefault (
                                                                                () => rt.nothing,
                                                                                $mod_core_lib_lists.at (
                                                                                  0,
                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                    () => ({
                                                                                      own : ([] as any),
                                                                                      kept : ([] as any)}),
                                                                                    $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                            () => ({
                                                                              tag : "make",
                                                                              value : $mod_core_lib_lists.map (
                                                                                (item: any) => ({
                                                                                  atom : "list Ordering",
                                                                                  action : "Place Item",
                                                                                  args : [rt.field (
                                                                                    "principalRef",
                                                                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                      () => rt.nothing,
                                                                                      $mod_core_lib_lists.at (
                                                                                        0,
                                                                                        $mod_core_lib_optionals.withDefault (
                                                                                          () => ({
                                                                                            own : ([] as any),
                                                                                            kept : ([] as any)}),
                                                                                          $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                                  answersRefusal : false,
                                                                                  seam : rt.nothing}),
                                                                                [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                                        () => ({
                                                                          tag : "make",
                                                                          value : [{
                                                                            atom : "Actor Identity",
                                                                            action : "Read Actor",
                                                                            args : [rt.field (
                                                                              "subjectRef",
                                                                              rt.field (
                                                                                "p0",
                                                                                $mod_core_lib_optionals.withDefault (
                                                                                  () => rt.nothing,
                                                                                  $mod_core_lib_lists.at (
                                                                                    0,
                                                                                    $mod_core_lib_lists.filter (
                                                                                      (item: any) => $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (rt.items (rt.field ("p1", item))), 0),
                                                                                      $mod_core_lib_lists.zipWith (
                                                                                        (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                        rt.items ($mod_core_lib_optionals.withDefault (
                                                                                          () => rt.nothing,
                                                                                          $mod_core_lib_lists.at (
                                                                                            0,
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => ({
                                                                                                own : ([] as any),
                                                                                                kept : ([] as any)}),
                                                                                              $mod_core_lib_lists.at (15, entries)).own))),
                                                                                        rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                          () => ({
                                                                                            own : ([] as any),
                                                                                            kept : ([] as any)}),
                                                                                          $mod_core_lib_lists.at (16, entries)).own))))))))],
                                                                            answersRefusal : false,
                                                                            seam : rt.nothing}]} as any)),
                                                                      () => $mod_core_lib_logic.ifElse (
                                                                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 17),
                                                                        () => ({
                                                                          tag : "answer",
                                                                          value : $mod_core_lib_optionals.withDefault (
                                                                            () => rt.nothing,
                                                                            $mod_core_lib_lists.at (
                                                                              0,
                                                                              $mod_core_lib_optionals.withDefault (
                                                                                () => ({
                                                                                  own : ([] as any),
                                                                                  kept : ([] as any)}),
                                                                                $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                        () => ({
                                                                          tag : "make",
                                                                          value : $mod_core_lib_lists.map (
                                                                            (item: any) => ({
                                                                              atom : "list Ordering",
                                                                              action : "Place Item",
                                                                              args : [rt.field (
                                                                                "principalRef",
                                                                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                  () => rt.nothing,
                                                                                  $mod_core_lib_lists.at (
                                                                                    0,
                                                                                    $mod_core_lib_optionals.withDefault (
                                                                                      () => ({
                                                                                        own : ([] as any),
                                                                                        kept : ([] as any)}),
                                                                                      $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                              answersRefusal : false,
                                                                              seam : rt.nothing}),
                                                                            [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                                    () => ({
                                                                      tag : "make",
                                                                      value : $mod_core_lib_lists.map (
                                                                        (item: any) => ({
                                                                          atom : "Reaction",
                                                                          action : "Look Up",
                                                                          args : [rt.field ("subjectRef", item), rt.field ("task id", input)],
                                                                          answersRefusal : false,
                                                                          seam : rt.nothing}),
                                                                        rt.items ($mod_core_lib_optionals.withDefault (
                                                                          () => rt.nothing,
                                                                          $mod_core_lib_lists.at (
                                                                            0,
                                                                            $mod_core_lib_optionals.withDefault (
                                                                              () => ({
                                                                                own : ([] as any),
                                                                                kept : ([] as any)}),
                                                                              $mod_core_lib_lists.at (15, entries)).own))))} as any)),
                                                                  () => $mod_core_lib_logic.ifElse (
                                                                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 16),
                                                                    () => ({
                                                                      tag : "answer",
                                                                      value : $mod_core_lib_optionals.withDefault (
                                                                        () => rt.nothing,
                                                                        $mod_core_lib_lists.at (
                                                                          0,
                                                                          $mod_core_lib_optionals.withDefault (
                                                                            () => ({
                                                                              own : ([] as any),
                                                                              kept : ([] as any)}),
                                                                            $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                    () => ({
                                                                      tag : "make",
                                                                      value : $mod_core_lib_lists.map (
                                                                        (item: any) => ({
                                                                          atom : "list Ordering",
                                                                          action : "Place Item",
                                                                          args : [rt.field (
                                                                            "principalRef",
                                                                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                              () => rt.nothing,
                                                                              $mod_core_lib_lists.at (
                                                                                0,
                                                                                $mod_core_lib_optionals.withDefault (
                                                                                  () => ({
                                                                                    own : ([] as any),
                                                                                    kept : ([] as any)}),
                                                                                  $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                          answersRefusal : false,
                                                                          seam : rt.nothing}),
                                                                        [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                                () => ({
                                                                  tag : "make",
                                                                  value : [{
                                                                    atom : "Permissions",
                                                                    action : "Read",
                                                                    args : [rt.filter (["actionScope"], [rt.join ([rt.field ("list id", input), rt.text (":member")])])],
                                                                    answersRefusal : false,
                                                                    seam : rt.nothing}]} as any)),
                                                              () => $mod_core_lib_logic.ifElse (
                                                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 15),
                                                                () => ({
                                                                  tag : "answer",
                                                                  value : $mod_core_lib_optionals.withDefault (
                                                                    () => rt.nothing,
                                                                    $mod_core_lib_lists.at (
                                                                      0,
                                                                      $mod_core_lib_optionals.withDefault (
                                                                        () => ({
                                                                          own : ([] as any),
                                                                          kept : ([] as any)}),
                                                                        $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                () => ({
                                                                  tag : "make",
                                                                  value : $mod_core_lib_lists.map (
                                                                    (item: any) => ({
                                                                      atom : "list Ordering",
                                                                      action : "Place Item",
                                                                      args : [rt.field (
                                                                        "principalRef",
                                                                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                          () => rt.nothing,
                                                                          $mod_core_lib_lists.at (
                                                                            0,
                                                                            $mod_core_lib_optionals.withDefault (
                                                                              () => ({
                                                                                own : ([] as any),
                                                                                kept : ([] as any)}),
                                                                              $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                      answersRefusal : false,
                                                                      seam : rt.nothing}),
                                                                    [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                            () => ({
                                                              tag : "make",
                                                              value : [{
                                                                atom : "Reaction",
                                                                action : "Count",
                                                                args : [rt.field ("task id", input)],
                                                                answersRefusal : false,
                                                                seam : rt.nothing}]} as any)),
                                                          () => ({
                                                            tag : "make",
                                                            value : [{
                                                              atom : "Assignment",
                                                              action : "Recall For Task",
                                                              args : [rt.field ("task id", input)],
                                                              answersRefusal : false,
                                                              seam : rt.nothing}]} as any)),
                                                        () => $mod_core_lib_logic.ifElse (
                                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 13),
                                                          () => $mod_core_lib_logic.ifElse (
                                                            $mod_core_lib_ordering.gt (
                                                              $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                                () => rt.nothing,
                                                                $mod_core_lib_lists.at (
                                                                  0,
                                                                  $mod_core_lib_optionals.withDefault (
                                                                    () => ({
                                                                      own : ([] as any),
                                                                      kept : ([] as any)}),
                                                                    $mod_core_lib_lists.at (13, entries)).own)))),
                                                              0),
                                                            () => $mod_core_lib_logic.ifElse (
                                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 14),
                                                              () => $mod_core_lib_logic.ifElse (
                                                                $mod_core_lib_ordering.gt (
                                                                  $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                                    () => rt.nothing,
                                                                    $mod_core_lib_lists.at (
                                                                      0,
                                                                      $mod_core_lib_optionals.withDefault (
                                                                        () => ({
                                                                          own : ([] as any),
                                                                          kept : ([] as any)}),
                                                                        $mod_core_lib_lists.at (13, entries)).own)))),
                                                                  0),
                                                                () => $mod_core_lib_logic.ifElse (
                                                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 15),
                                                                  () => $mod_core_lib_logic.ifElse (
                                                                    $mod_core_lib_ordering.gt (
                                                                      $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                                        () => rt.nothing,
                                                                        $mod_core_lib_lists.at (
                                                                          0,
                                                                          $mod_core_lib_optionals.withDefault (
                                                                            () => ({
                                                                              own : ([] as any),
                                                                              kept : ([] as any)}),
                                                                            $mod_core_lib_lists.at (13, entries)).own)))),
                                                                      0),
                                                                    () => $mod_core_lib_logic.ifElse (
                                                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 16),
                                                                      () => $mod_core_lib_logic.ifElse (
                                                                        $mod_core_lib_ordering.gt (
                                                                          $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                                            () => rt.nothing,
                                                                            $mod_core_lib_lists.at (
                                                                              0,
                                                                              $mod_core_lib_optionals.withDefault (
                                                                                () => ({
                                                                                  own : ([] as any),
                                                                                  kept : ([] as any)}),
                                                                                $mod_core_lib_lists.at (13, entries)).own)))),
                                                                          0),
                                                                        () => $mod_core_lib_logic.ifElse (
                                                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 17),
                                                                          () => $mod_core_lib_logic.ifElse (
                                                                            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                                                                              rt.tagOf ($mod_core_lib_optionals.withDefault (
                                                                                () => rt.nothing,
                                                                                $mod_core_lib_lists.at (
                                                                                  0,
                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                    () => ({
                                                                                      own : ([] as any),
                                                                                      kept : ([] as any)}),
                                                                                    $mod_core_lib_lists.at (17, entries)).own))),
                                                                              "permitted")),
                                                                            () => $mod_core_lib_logic.ifElse (
                                                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 18),
                                                                              () => $mod_core_lib_logic.ifElse (
                                                                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 19),
                                                                                () => ({
                                                                                  tag : "answer",
                                                                                  value : $mod_core_lib_optionals.withDefault (
                                                                                    () => rt.nothing,
                                                                                    $mod_core_lib_lists.at (
                                                                                      0,
                                                                                      $mod_core_lib_optionals.withDefault (
                                                                                        () => ({
                                                                                          own : ([] as any),
                                                                                          kept : ([] as any)}),
                                                                                        $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                                () => ({
                                                                                  tag : "make",
                                                                                  value : $mod_core_lib_lists.map (
                                                                                    (item: any) => ({
                                                                                      atom : "list Ordering",
                                                                                      action : "Place Item",
                                                                                      args : [rt.field (
                                                                                        "principalRef",
                                                                                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                          () => rt.nothing,
                                                                                          $mod_core_lib_lists.at (
                                                                                            0,
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => ({
                                                                                                own : ([] as any),
                                                                                                kept : ([] as any)}),
                                                                                              $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                                      answersRefusal : false,
                                                                                      seam : rt.nothing}),
                                                                                    [rt.field ("list id", input), rt.field ("new list id", input)])} as any)),
                                                                              () => ({
                                                                                tag : "make",
                                                                                value : [{
                                                                                  atom : "Reaction",
                                                                                  action : "Clear",
                                                                                  args : [rt.field ("task id", input)],
                                                                                  answersRefusal : false,
                                                                                  seam : rt.nothing}]} as any)),
                                                                            () => $mod_core_lib_logic.ifElse (
                                                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 18),
                                                                              () => ({
                                                                                tag : "answer",
                                                                                value : $mod_core_lib_optionals.withDefault (
                                                                                  () => rt.nothing,
                                                                                  $mod_core_lib_lists.at (
                                                                                    0,
                                                                                    $mod_core_lib_optionals.withDefault (
                                                                                      () => ({
                                                                                        own : ([] as any),
                                                                                        kept : ([] as any)}),
                                                                                      $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                              () => ({
                                                                                tag : "make",
                                                                                value : $mod_core_lib_lists.map (
                                                                                  (item: any) => ({
                                                                                    atom : "list Ordering",
                                                                                    action : "Place Item",
                                                                                    args : [rt.field (
                                                                                      "principalRef",
                                                                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                        () => rt.nothing,
                                                                                        $mod_core_lib_lists.at (
                                                                                          0,
                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                            () => ({
                                                                                              own : ([] as any),
                                                                                              kept : ([] as any)}),
                                                                                            $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                                    answersRefusal : false,
                                                                                    seam : rt.nothing}),
                                                                                  [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                                          () => ({
                                                                            tag : "make",
                                                                            value : [{
                                                                              atom : "Permissions",
                                                                              action : "Permitted",
                                                                              args : [rt.field (
                                                                                "subjectRef",
                                                                                rt.field (
                                                                                  "p0",
                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                    () => rt.nothing,
                                                                                    $mod_core_lib_lists.at (
                                                                                      0,
                                                                                      $mod_core_lib_lists.filter (
                                                                                        (item: any) => $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (rt.items (rt.field ("p1", item))), 0),
                                                                                        $mod_core_lib_lists.zipWith (
                                                                                          (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                          rt.items ($mod_core_lib_optionals.withDefault (
                                                                                            () => rt.nothing,
                                                                                            $mod_core_lib_lists.at (
                                                                                              0,
                                                                                              $mod_core_lib_optionals.withDefault (
                                                                                                () => ({
                                                                                                  own : ([] as any),
                                                                                                  kept : ([] as any)}),
                                                                                                $mod_core_lib_lists.at (14, entries)).own))),
                                                                                          rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                            () => ({
                                                                                              own : ([] as any),
                                                                                              kept : ([] as any)}),
                                                                                            $mod_core_lib_lists.at (15, entries)).own)))))))), rt.join ([rt.field ("new list id", input), rt.text (":member")])],
                                                                              answersRefusal : false,
                                                                              seam : rt.nothing}]} as any)),
                                                                        () => $mod_core_lib_logic.ifElse (
                                                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 17),
                                                                          () => ({
                                                                            tag : "answer",
                                                                            value : $mod_core_lib_optionals.withDefault (
                                                                              () => rt.nothing,
                                                                              $mod_core_lib_lists.at (
                                                                                0,
                                                                                $mod_core_lib_optionals.withDefault (
                                                                                  () => ({
                                                                                    own : ([] as any),
                                                                                    kept : ([] as any)}),
                                                                                  $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                          () => ({
                                                                            tag : "make",
                                                                            value : $mod_core_lib_lists.map (
                                                                              (item: any) => ({
                                                                                atom : "list Ordering",
                                                                                action : "Place Item",
                                                                                args : [rt.field (
                                                                                  "principalRef",
                                                                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                    () => rt.nothing,
                                                                                    $mod_core_lib_lists.at (
                                                                                      0,
                                                                                      $mod_core_lib_optionals.withDefault (
                                                                                        () => ({
                                                                                          own : ([] as any),
                                                                                          kept : ([] as any)}),
                                                                                        $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                                answersRefusal : false,
                                                                                seam : rt.nothing}),
                                                                              [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                                      () => ({
                                                                        tag : "make",
                                                                        value : [{
                                                                          atom : "Actor Identity",
                                                                          action : "Read Actor",
                                                                          args : [rt.field (
                                                                            "subjectRef",
                                                                            rt.field (
                                                                              "p0",
                                                                              $mod_core_lib_optionals.withDefault (
                                                                                () => rt.nothing,
                                                                                $mod_core_lib_lists.at (
                                                                                  0,
                                                                                  $mod_core_lib_lists.filter (
                                                                                    (item: any) => $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (rt.items (rt.field ("p1", item))), 0),
                                                                                    $mod_core_lib_lists.zipWith (
                                                                                      (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                      rt.items ($mod_core_lib_optionals.withDefault (
                                                                                        () => rt.nothing,
                                                                                        $mod_core_lib_lists.at (
                                                                                          0,
                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                            () => ({
                                                                                              own : ([] as any),
                                                                                              kept : ([] as any)}),
                                                                                            $mod_core_lib_lists.at (14, entries)).own))),
                                                                                      rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                        () => ({
                                                                                          own : ([] as any),
                                                                                          kept : ([] as any)}),
                                                                                        $mod_core_lib_lists.at (15, entries)).own))))))))],
                                                                          answersRefusal : false,
                                                                          seam : rt.nothing}]} as any)),
                                                                    () => $mod_core_lib_logic.ifElse (
                                                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 16),
                                                                      () => ({
                                                                        tag : "answer",
                                                                        value : $mod_core_lib_optionals.withDefault (
                                                                          () => rt.nothing,
                                                                          $mod_core_lib_lists.at (
                                                                            0,
                                                                            $mod_core_lib_optionals.withDefault (
                                                                              () => ({
                                                                                own : ([] as any),
                                                                                kept : ([] as any)}),
                                                                              $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                      () => ({
                                                                        tag : "make",
                                                                        value : $mod_core_lib_lists.map (
                                                                          (item: any) => ({
                                                                            atom : "list Ordering",
                                                                            action : "Place Item",
                                                                            args : [rt.field (
                                                                              "principalRef",
                                                                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                () => rt.nothing,
                                                                                $mod_core_lib_lists.at (
                                                                                  0,
                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                    () => ({
                                                                                      own : ([] as any),
                                                                                      kept : ([] as any)}),
                                                                                    $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                            answersRefusal : false,
                                                                            seam : rt.nothing}),
                                                                          [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                                  () => ({
                                                                    tag : "make",
                                                                    value : $mod_core_lib_lists.map (
                                                                      (item: any) => ({
                                                                        atom : "Reaction",
                                                                        action : "Look Up",
                                                                        args : [rt.field ("subjectRef", item), rt.field ("task id", input)],
                                                                        answersRefusal : false,
                                                                        seam : rt.nothing}),
                                                                      rt.items ($mod_core_lib_optionals.withDefault (
                                                                        () => rt.nothing,
                                                                        $mod_core_lib_lists.at (
                                                                          0,
                                                                          $mod_core_lib_optionals.withDefault (
                                                                            () => ({
                                                                              own : ([] as any),
                                                                              kept : ([] as any)}),
                                                                            $mod_core_lib_lists.at (14, entries)).own))))} as any)),
                                                                () => $mod_core_lib_logic.ifElse (
                                                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 15),
                                                                  () => ({
                                                                    tag : "answer",
                                                                    value : $mod_core_lib_optionals.withDefault (
                                                                      () => rt.nothing,
                                                                      $mod_core_lib_lists.at (
                                                                        0,
                                                                        $mod_core_lib_optionals.withDefault (
                                                                          () => ({
                                                                            own : ([] as any),
                                                                            kept : ([] as any)}),
                                                                          $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                  () => ({
                                                                    tag : "make",
                                                                    value : $mod_core_lib_lists.map (
                                                                      (item: any) => ({
                                                                        atom : "list Ordering",
                                                                        action : "Place Item",
                                                                        args : [rt.field (
                                                                          "principalRef",
                                                                          rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                            () => rt.nothing,
                                                                            $mod_core_lib_lists.at (
                                                                              0,
                                                                              $mod_core_lib_optionals.withDefault (
                                                                                () => ({
                                                                                  own : ([] as any),
                                                                                  kept : ([] as any)}),
                                                                                $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                        answersRefusal : false,
                                                                        seam : rt.nothing}),
                                                                      [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                              () => ({
                                                                tag : "make",
                                                                value : [{
                                                                  atom : "Permissions",
                                                                  action : "Read",
                                                                  args : [rt.filter (["actionScope"], [rt.join ([rt.field ("list id", input), rt.text (":member")])])],
                                                                  answersRefusal : false,
                                                                  seam : rt.nothing}]} as any)),
                                                            () => $mod_core_lib_logic.ifElse (
                                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 14),
                                                              () => ({
                                                                tag : "answer",
                                                                value : $mod_core_lib_optionals.withDefault (
                                                                  () => rt.nothing,
                                                                  $mod_core_lib_lists.at (
                                                                    0,
                                                                    $mod_core_lib_optionals.withDefault (
                                                                      () => ({
                                                                        own : ([] as any),
                                                                        kept : ([] as any)}),
                                                                      $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                              () => ({
                                                                tag : "make",
                                                                value : $mod_core_lib_lists.map (
                                                                  (item: any) => ({
                                                                    atom : "list Ordering",
                                                                    action : "Place Item",
                                                                    args : [rt.field (
                                                                      "principalRef",
                                                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                        () => rt.nothing,
                                                                        $mod_core_lib_lists.at (
                                                                          0,
                                                                          $mod_core_lib_optionals.withDefault (
                                                                            () => ({
                                                                              own : ([] as any),
                                                                              kept : ([] as any)}),
                                                                            $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                    answersRefusal : false,
                                                                    seam : rt.nothing}),
                                                                  [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                          () => ({
                                                            tag : "make",
                                                            value : [{
                                                              atom : "Reaction",
                                                              action : "Count",
                                                              args : [rt.field ("task id", input)],
                                                              answersRefusal : false,
                                                              seam : rt.nothing}]} as any))),
                                                      () => ({
                                                        tag : "make",
                                                        value : [{
                                                          atom : "Permissions",
                                                          action : "Permitted",
                                                          args : [rt.field (
                                                            "assigneeRef",
                                                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                              () => rt.nothing,
                                                              $mod_core_lib_lists.at (
                                                                0,
                                                                $mod_core_lib_optionals.withDefault (
                                                                  () => ({
                                                                    own : ([] as any),
                                                                    kept : ([] as any)}),
                                                                  $mod_core_lib_lists.at (10, entries)).own)))), rt.join ([rt.field ("new list id", input), rt.text (":member")])],
                                                          answersRefusal : false,
                                                          seam : rt.nothing}]} as any)),
                                                    () => $mod_core_lib_logic.ifElse (
                                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 12),
                                                      () => $mod_core_lib_logic.ifElse (
                                                        $mod_core_lib_ordering.gt (
                                                          $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                            () => rt.nothing,
                                                            $mod_core_lib_lists.at (
                                                              0,
                                                              $mod_core_lib_optionals.withDefault (
                                                                () => ({
                                                                  own : ([] as any),
                                                                  kept : ([] as any)}),
                                                                $mod_core_lib_lists.at (12, entries)).own)))),
                                                          0),
                                                        () => $mod_core_lib_logic.ifElse (
                                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 13),
                                                          () => $mod_core_lib_logic.ifElse (
                                                            $mod_core_lib_ordering.gt (
                                                              $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                                () => rt.nothing,
                                                                $mod_core_lib_lists.at (
                                                                  0,
                                                                  $mod_core_lib_optionals.withDefault (
                                                                    () => ({
                                                                      own : ([] as any),
                                                                      kept : ([] as any)}),
                                                                    $mod_core_lib_lists.at (12, entries)).own)))),
                                                              0),
                                                            () => $mod_core_lib_logic.ifElse (
                                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 14),
                                                              () => $mod_core_lib_logic.ifElse (
                                                                $mod_core_lib_ordering.gt (
                                                                  $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                                    () => rt.nothing,
                                                                    $mod_core_lib_lists.at (
                                                                      0,
                                                                      $mod_core_lib_optionals.withDefault (
                                                                        () => ({
                                                                          own : ([] as any),
                                                                          kept : ([] as any)}),
                                                                        $mod_core_lib_lists.at (12, entries)).own)))),
                                                                  0),
                                                                () => $mod_core_lib_logic.ifElse (
                                                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 15),
                                                                  () => $mod_core_lib_logic.ifElse (
                                                                    $mod_core_lib_ordering.gt (
                                                                      $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                                        () => rt.nothing,
                                                                        $mod_core_lib_lists.at (
                                                                          0,
                                                                          $mod_core_lib_optionals.withDefault (
                                                                            () => ({
                                                                              own : ([] as any),
                                                                              kept : ([] as any)}),
                                                                            $mod_core_lib_lists.at (12, entries)).own)))),
                                                                      0),
                                                                    () => $mod_core_lib_logic.ifElse (
                                                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 16),
                                                                      () => $mod_core_lib_logic.ifElse (
                                                                        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                                                                          rt.tagOf ($mod_core_lib_optionals.withDefault (
                                                                            () => rt.nothing,
                                                                            $mod_core_lib_lists.at (
                                                                              0,
                                                                              $mod_core_lib_optionals.withDefault (
                                                                                () => ({
                                                                                  own : ([] as any),
                                                                                  kept : ([] as any)}),
                                                                                $mod_core_lib_lists.at (16, entries)).own))),
                                                                          "permitted")),
                                                                        () => $mod_core_lib_logic.ifElse (
                                                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 17),
                                                                          () => $mod_core_lib_logic.ifElse (
                                                                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 18),
                                                                            () => ({
                                                                              tag : "answer",
                                                                              value : $mod_core_lib_optionals.withDefault (
                                                                                () => rt.nothing,
                                                                                $mod_core_lib_lists.at (
                                                                                  0,
                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                    () => ({
                                                                                      own : ([] as any),
                                                                                      kept : ([] as any)}),
                                                                                    $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                            () => ({
                                                                              tag : "make",
                                                                              value : $mod_core_lib_lists.map (
                                                                                (item: any) => ({
                                                                                  atom : "list Ordering",
                                                                                  action : "Place Item",
                                                                                  args : [rt.field (
                                                                                    "principalRef",
                                                                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                      () => rt.nothing,
                                                                                      $mod_core_lib_lists.at (
                                                                                        0,
                                                                                        $mod_core_lib_optionals.withDefault (
                                                                                          () => ({
                                                                                            own : ([] as any),
                                                                                            kept : ([] as any)}),
                                                                                          $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                                  answersRefusal : false,
                                                                                  seam : rt.nothing}),
                                                                                [rt.field ("list id", input), rt.field ("new list id", input)])} as any)),
                                                                          () => ({
                                                                            tag : "make",
                                                                            value : [{
                                                                              atom : "Reaction",
                                                                              action : "Clear",
                                                                              args : [rt.field ("task id", input)],
                                                                              answersRefusal : false,
                                                                              seam : rt.nothing}]} as any)),
                                                                        () => $mod_core_lib_logic.ifElse (
                                                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 17),
                                                                          () => ({
                                                                            tag : "answer",
                                                                            value : $mod_core_lib_optionals.withDefault (
                                                                              () => rt.nothing,
                                                                              $mod_core_lib_lists.at (
                                                                                0,
                                                                                $mod_core_lib_optionals.withDefault (
                                                                                  () => ({
                                                                                    own : ([] as any),
                                                                                    kept : ([] as any)}),
                                                                                  $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                          () => ({
                                                                            tag : "make",
                                                                            value : $mod_core_lib_lists.map (
                                                                              (item: any) => ({
                                                                                atom : "list Ordering",
                                                                                action : "Place Item",
                                                                                args : [rt.field (
                                                                                  "principalRef",
                                                                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                    () => rt.nothing,
                                                                                    $mod_core_lib_lists.at (
                                                                                      0,
                                                                                      $mod_core_lib_optionals.withDefault (
                                                                                        () => ({
                                                                                          own : ([] as any),
                                                                                          kept : ([] as any)}),
                                                                                        $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                                answersRefusal : false,
                                                                                seam : rt.nothing}),
                                                                              [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                                      () => ({
                                                                        tag : "make",
                                                                        value : [{
                                                                          atom : "Permissions",
                                                                          action : "Permitted",
                                                                          args : [rt.field (
                                                                            "subjectRef",
                                                                            rt.field (
                                                                              "p0",
                                                                              $mod_core_lib_optionals.withDefault (
                                                                                () => rt.nothing,
                                                                                $mod_core_lib_lists.at (
                                                                                  0,
                                                                                  $mod_core_lib_lists.filter (
                                                                                    (item: any) => $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (rt.items (rt.field ("p1", item))), 0),
                                                                                    $mod_core_lib_lists.zipWith (
                                                                                      (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                      rt.items ($mod_core_lib_optionals.withDefault (
                                                                                        () => rt.nothing,
                                                                                        $mod_core_lib_lists.at (
                                                                                          0,
                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                            () => ({
                                                                                              own : ([] as any),
                                                                                              kept : ([] as any)}),
                                                                                            $mod_core_lib_lists.at (13, entries)).own))),
                                                                                      rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                        () => ({
                                                                                          own : ([] as any),
                                                                                          kept : ([] as any)}),
                                                                                        $mod_core_lib_lists.at (14, entries)).own)))))))), rt.join ([rt.field ("new list id", input), rt.text (":member")])],
                                                                          answersRefusal : false,
                                                                          seam : rt.nothing}]} as any)),
                                                                    () => $mod_core_lib_logic.ifElse (
                                                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 16),
                                                                      () => ({
                                                                        tag : "answer",
                                                                        value : $mod_core_lib_optionals.withDefault (
                                                                          () => rt.nothing,
                                                                          $mod_core_lib_lists.at (
                                                                            0,
                                                                            $mod_core_lib_optionals.withDefault (
                                                                              () => ({
                                                                                own : ([] as any),
                                                                                kept : ([] as any)}),
                                                                              $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                      () => ({
                                                                        tag : "make",
                                                                        value : $mod_core_lib_lists.map (
                                                                          (item: any) => ({
                                                                            atom : "list Ordering",
                                                                            action : "Place Item",
                                                                            args : [rt.field (
                                                                              "principalRef",
                                                                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                () => rt.nothing,
                                                                                $mod_core_lib_lists.at (
                                                                                  0,
                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                    () => ({
                                                                                      own : ([] as any),
                                                                                      kept : ([] as any)}),
                                                                                    $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                            answersRefusal : false,
                                                                            seam : rt.nothing}),
                                                                          [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                                  () => ({
                                                                    tag : "make",
                                                                    value : [{
                                                                      atom : "Actor Identity",
                                                                      action : "Read Actor",
                                                                      args : [rt.field (
                                                                        "subjectRef",
                                                                        rt.field (
                                                                          "p0",
                                                                          $mod_core_lib_optionals.withDefault (
                                                                            () => rt.nothing,
                                                                            $mod_core_lib_lists.at (
                                                                              0,
                                                                              $mod_core_lib_lists.filter (
                                                                                (item: any) => $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (rt.items (rt.field ("p1", item))), 0),
                                                                                $mod_core_lib_lists.zipWith (
                                                                                  (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                  rt.items ($mod_core_lib_optionals.withDefault (
                                                                                    () => rt.nothing,
                                                                                    $mod_core_lib_lists.at (
                                                                                      0,
                                                                                      $mod_core_lib_optionals.withDefault (
                                                                                        () => ({
                                                                                          own : ([] as any),
                                                                                          kept : ([] as any)}),
                                                                                        $mod_core_lib_lists.at (13, entries)).own))),
                                                                                  rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                    () => ({
                                                                                      own : ([] as any),
                                                                                      kept : ([] as any)}),
                                                                                    $mod_core_lib_lists.at (14, entries)).own))))))))],
                                                                      answersRefusal : false,
                                                                      seam : rt.nothing}]} as any)),
                                                                () => $mod_core_lib_logic.ifElse (
                                                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 15),
                                                                  () => ({
                                                                    tag : "answer",
                                                                    value : $mod_core_lib_optionals.withDefault (
                                                                      () => rt.nothing,
                                                                      $mod_core_lib_lists.at (
                                                                        0,
                                                                        $mod_core_lib_optionals.withDefault (
                                                                          () => ({
                                                                            own : ([] as any),
                                                                            kept : ([] as any)}),
                                                                          $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                  () => ({
                                                                    tag : "make",
                                                                    value : $mod_core_lib_lists.map (
                                                                      (item: any) => ({
                                                                        atom : "list Ordering",
                                                                        action : "Place Item",
                                                                        args : [rt.field (
                                                                          "principalRef",
                                                                          rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                            () => rt.nothing,
                                                                            $mod_core_lib_lists.at (
                                                                              0,
                                                                              $mod_core_lib_optionals.withDefault (
                                                                                () => ({
                                                                                  own : ([] as any),
                                                                                  kept : ([] as any)}),
                                                                                $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                        answersRefusal : false,
                                                                        seam : rt.nothing}),
                                                                      [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                              () => ({
                                                                tag : "make",
                                                                value : $mod_core_lib_lists.map (
                                                                  (item: any) => ({
                                                                    atom : "Reaction",
                                                                    action : "Look Up",
                                                                    args : [rt.field ("subjectRef", item), rt.field ("task id", input)],
                                                                    answersRefusal : false,
                                                                    seam : rt.nothing}),
                                                                  rt.items ($mod_core_lib_optionals.withDefault (
                                                                    () => rt.nothing,
                                                                    $mod_core_lib_lists.at (
                                                                      0,
                                                                      $mod_core_lib_optionals.withDefault (
                                                                        () => ({
                                                                          own : ([] as any),
                                                                          kept : ([] as any)}),
                                                                        $mod_core_lib_lists.at (13, entries)).own))))} as any)),
                                                            () => $mod_core_lib_logic.ifElse (
                                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 14),
                                                              () => ({
                                                                tag : "answer",
                                                                value : $mod_core_lib_optionals.withDefault (
                                                                  () => rt.nothing,
                                                                  $mod_core_lib_lists.at (
                                                                    0,
                                                                    $mod_core_lib_optionals.withDefault (
                                                                      () => ({
                                                                        own : ([] as any),
                                                                        kept : ([] as any)}),
                                                                      $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                              () => ({
                                                                tag : "make",
                                                                value : $mod_core_lib_lists.map (
                                                                  (item: any) => ({
                                                                    atom : "list Ordering",
                                                                    action : "Place Item",
                                                                    args : [rt.field (
                                                                      "principalRef",
                                                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                        () => rt.nothing,
                                                                        $mod_core_lib_lists.at (
                                                                          0,
                                                                          $mod_core_lib_optionals.withDefault (
                                                                            () => ({
                                                                              own : ([] as any),
                                                                              kept : ([] as any)}),
                                                                            $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                    answersRefusal : false,
                                                                    seam : rt.nothing}),
                                                                  [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                          () => ({
                                                            tag : "make",
                                                            value : [{
                                                              atom : "Permissions",
                                                              action : "Read",
                                                              args : [rt.filter (["actionScope"], [rt.join ([rt.field ("list id", input), rt.text (":member")])])],
                                                              answersRefusal : false,
                                                              seam : rt.nothing}]} as any)),
                                                        () => $mod_core_lib_logic.ifElse (
                                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 13),
                                                          () => ({
                                                            tag : "answer",
                                                            value : $mod_core_lib_optionals.withDefault (
                                                              () => rt.nothing,
                                                              $mod_core_lib_lists.at (
                                                                0,
                                                                $mod_core_lib_optionals.withDefault (
                                                                  () => ({
                                                                    own : ([] as any),
                                                                    kept : ([] as any)}),
                                                                  $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                          () => ({
                                                            tag : "make",
                                                            value : $mod_core_lib_lists.map (
                                                              (item: any) => ({
                                                                atom : "list Ordering",
                                                                action : "Place Item",
                                                                args : [rt.field (
                                                                  "principalRef",
                                                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                    () => rt.nothing,
                                                                    $mod_core_lib_lists.at (
                                                                      0,
                                                                      $mod_core_lib_optionals.withDefault (
                                                                        () => ({
                                                                          own : ([] as any),
                                                                          kept : ([] as any)}),
                                                                        $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                answersRefusal : false,
                                                                seam : rt.nothing}),
                                                              [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                      () => ({
                                                        tag : "make",
                                                        value : [{
                                                          atom : "Reaction",
                                                          action : "Count",
                                                          args : [rt.field ("task id", input)],
                                                          answersRefusal : false,
                                                          seam : rt.nothing}]} as any))),
                                                  () => ({
                                                    tag : "make",
                                                    value : [{
                                                      atom : "Actor Identity",
                                                      action : "Read Actor",
                                                      args : [rt.field (
                                                        "assigneeRef",
                                                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                          () => rt.nothing,
                                                          $mod_core_lib_lists.at (
                                                            0,
                                                            $mod_core_lib_optionals.withDefault (
                                                              () => ({
                                                                own : ([] as any),
                                                                kept : ([] as any)}),
                                                              $mod_core_lib_lists.at (10, entries)).own))))],
                                                      answersRefusal : false,
                                                      seam : rt.nothing}]} as any)),
                                                () => $mod_core_lib_logic.ifElse (
                                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 11),
                                                  () => $mod_core_lib_logic.ifElse (
                                                    $mod_core_lib_ordering.gt (
                                                      $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                        () => rt.nothing,
                                                        $mod_core_lib_lists.at (
                                                          0,
                                                          $mod_core_lib_optionals.withDefault (
                                                            () => ({
                                                              own : ([] as any),
                                                              kept : ([] as any)}),
                                                            $mod_core_lib_lists.at (11, entries)).own)))),
                                                      0),
                                                    () => $mod_core_lib_logic.ifElse (
                                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 12),
                                                      () => $mod_core_lib_logic.ifElse (
                                                        $mod_core_lib_ordering.gt (
                                                          $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                            () => rt.nothing,
                                                            $mod_core_lib_lists.at (
                                                              0,
                                                              $mod_core_lib_optionals.withDefault (
                                                                () => ({
                                                                  own : ([] as any),
                                                                  kept : ([] as any)}),
                                                                $mod_core_lib_lists.at (11, entries)).own)))),
                                                          0),
                                                        () => $mod_core_lib_logic.ifElse (
                                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 13),
                                                          () => $mod_core_lib_logic.ifElse (
                                                            $mod_core_lib_ordering.gt (
                                                              $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                                () => rt.nothing,
                                                                $mod_core_lib_lists.at (
                                                                  0,
                                                                  $mod_core_lib_optionals.withDefault (
                                                                    () => ({
                                                                      own : ([] as any),
                                                                      kept : ([] as any)}),
                                                                    $mod_core_lib_lists.at (11, entries)).own)))),
                                                              0),
                                                            () => $mod_core_lib_logic.ifElse (
                                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 14),
                                                              () => $mod_core_lib_logic.ifElse (
                                                                $mod_core_lib_ordering.gt (
                                                                  $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                                    () => rt.nothing,
                                                                    $mod_core_lib_lists.at (
                                                                      0,
                                                                      $mod_core_lib_optionals.withDefault (
                                                                        () => ({
                                                                          own : ([] as any),
                                                                          kept : ([] as any)}),
                                                                        $mod_core_lib_lists.at (11, entries)).own)))),
                                                                  0),
                                                                () => $mod_core_lib_logic.ifElse (
                                                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 15),
                                                                  () => $mod_core_lib_logic.ifElse (
                                                                    $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                                                                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                                                                        () => rt.nothing,
                                                                        $mod_core_lib_lists.at (
                                                                          0,
                                                                          $mod_core_lib_optionals.withDefault (
                                                                            () => ({
                                                                              own : ([] as any),
                                                                              kept : ([] as any)}),
                                                                            $mod_core_lib_lists.at (15, entries)).own))),
                                                                      "permitted")),
                                                                    () => $mod_core_lib_logic.ifElse (
                                                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 16),
                                                                      () => $mod_core_lib_logic.ifElse (
                                                                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 17),
                                                                        () => ({
                                                                          tag : "answer",
                                                                          value : $mod_core_lib_optionals.withDefault (
                                                                            () => rt.nothing,
                                                                            $mod_core_lib_lists.at (
                                                                              0,
                                                                              $mod_core_lib_optionals.withDefault (
                                                                                () => ({
                                                                                  own : ([] as any),
                                                                                  kept : ([] as any)}),
                                                                                $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                        () => ({
                                                                          tag : "make",
                                                                          value : $mod_core_lib_lists.map (
                                                                            (item: any) => ({
                                                                              atom : "list Ordering",
                                                                              action : "Place Item",
                                                                              args : [rt.field (
                                                                                "principalRef",
                                                                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                  () => rt.nothing,
                                                                                  $mod_core_lib_lists.at (
                                                                                    0,
                                                                                    $mod_core_lib_optionals.withDefault (
                                                                                      () => ({
                                                                                        own : ([] as any),
                                                                                        kept : ([] as any)}),
                                                                                      $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                              answersRefusal : false,
                                                                              seam : rt.nothing}),
                                                                            [rt.field ("list id", input), rt.field ("new list id", input)])} as any)),
                                                                      () => ({
                                                                        tag : "make",
                                                                        value : [{
                                                                          atom : "Reaction",
                                                                          action : "Clear",
                                                                          args : [rt.field ("task id", input)],
                                                                          answersRefusal : false,
                                                                          seam : rt.nothing}]} as any)),
                                                                    () => $mod_core_lib_logic.ifElse (
                                                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 16),
                                                                      () => ({
                                                                        tag : "answer",
                                                                        value : $mod_core_lib_optionals.withDefault (
                                                                          () => rt.nothing,
                                                                          $mod_core_lib_lists.at (
                                                                            0,
                                                                            $mod_core_lib_optionals.withDefault (
                                                                              () => ({
                                                                                own : ([] as any),
                                                                                kept : ([] as any)}),
                                                                              $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                      () => ({
                                                                        tag : "make",
                                                                        value : $mod_core_lib_lists.map (
                                                                          (item: any) => ({
                                                                            atom : "list Ordering",
                                                                            action : "Place Item",
                                                                            args : [rt.field (
                                                                              "principalRef",
                                                                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                () => rt.nothing,
                                                                                $mod_core_lib_lists.at (
                                                                                  0,
                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                    () => ({
                                                                                      own : ([] as any),
                                                                                      kept : ([] as any)}),
                                                                                    $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                            answersRefusal : false,
                                                                            seam : rt.nothing}),
                                                                          [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                                  () => ({
                                                                    tag : "make",
                                                                    value : [{
                                                                      atom : "Permissions",
                                                                      action : "Permitted",
                                                                      args : [rt.field (
                                                                        "subjectRef",
                                                                        rt.field (
                                                                          "p0",
                                                                          $mod_core_lib_optionals.withDefault (
                                                                            () => rt.nothing,
                                                                            $mod_core_lib_lists.at (
                                                                              0,
                                                                              $mod_core_lib_lists.filter (
                                                                                (item: any) => $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (rt.items (rt.field ("p1", item))), 0),
                                                                                $mod_core_lib_lists.zipWith (
                                                                                  (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                  rt.items ($mod_core_lib_optionals.withDefault (
                                                                                    () => rt.nothing,
                                                                                    $mod_core_lib_lists.at (
                                                                                      0,
                                                                                      $mod_core_lib_optionals.withDefault (
                                                                                        () => ({
                                                                                          own : ([] as any),
                                                                                          kept : ([] as any)}),
                                                                                        $mod_core_lib_lists.at (12, entries)).own))),
                                                                                  rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                    () => ({
                                                                                      own : ([] as any),
                                                                                      kept : ([] as any)}),
                                                                                    $mod_core_lib_lists.at (13, entries)).own)))))))), rt.join ([rt.field ("new list id", input), rt.text (":member")])],
                                                                      answersRefusal : false,
                                                                      seam : rt.nothing}]} as any)),
                                                                () => $mod_core_lib_logic.ifElse (
                                                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 15),
                                                                  () => ({
                                                                    tag : "answer",
                                                                    value : $mod_core_lib_optionals.withDefault (
                                                                      () => rt.nothing,
                                                                      $mod_core_lib_lists.at (
                                                                        0,
                                                                        $mod_core_lib_optionals.withDefault (
                                                                          () => ({
                                                                            own : ([] as any),
                                                                            kept : ([] as any)}),
                                                                          $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                                  () => ({
                                                                    tag : "make",
                                                                    value : $mod_core_lib_lists.map (
                                                                      (item: any) => ({
                                                                        atom : "list Ordering",
                                                                        action : "Place Item",
                                                                        args : [rt.field (
                                                                          "principalRef",
                                                                          rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                            () => rt.nothing,
                                                                            $mod_core_lib_lists.at (
                                                                              0,
                                                                              $mod_core_lib_optionals.withDefault (
                                                                                () => ({
                                                                                  own : ([] as any),
                                                                                  kept : ([] as any)}),
                                                                                $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                        answersRefusal : false,
                                                                        seam : rt.nothing}),
                                                                      [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                              () => ({
                                                                tag : "make",
                                                                value : [{
                                                                  atom : "Actor Identity",
                                                                  action : "Read Actor",
                                                                  args : [rt.field (
                                                                    "subjectRef",
                                                                    rt.field (
                                                                      "p0",
                                                                      $mod_core_lib_optionals.withDefault (
                                                                        () => rt.nothing,
                                                                        $mod_core_lib_lists.at (
                                                                          0,
                                                                          $mod_core_lib_lists.filter (
                                                                            (item: any) => $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (rt.items (rt.field ("p1", item))), 0),
                                                                            $mod_core_lib_lists.zipWith (
                                                                              (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                              rt.items ($mod_core_lib_optionals.withDefault (
                                                                                () => rt.nothing,
                                                                                $mod_core_lib_lists.at (
                                                                                  0,
                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                    () => ({
                                                                                      own : ([] as any),
                                                                                      kept : ([] as any)}),
                                                                                    $mod_core_lib_lists.at (12, entries)).own))),
                                                                              rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                () => ({
                                                                                  own : ([] as any),
                                                                                  kept : ([] as any)}),
                                                                                $mod_core_lib_lists.at (13, entries)).own))))))))],
                                                                  answersRefusal : false,
                                                                  seam : rt.nothing}]} as any)),
                                                            () => $mod_core_lib_logic.ifElse (
                                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 14),
                                                              () => ({
                                                                tag : "answer",
                                                                value : $mod_core_lib_optionals.withDefault (
                                                                  () => rt.nothing,
                                                                  $mod_core_lib_lists.at (
                                                                    0,
                                                                    $mod_core_lib_optionals.withDefault (
                                                                      () => ({
                                                                        own : ([] as any),
                                                                        kept : ([] as any)}),
                                                                      $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                              () => ({
                                                                tag : "make",
                                                                value : $mod_core_lib_lists.map (
                                                                  (item: any) => ({
                                                                    atom : "list Ordering",
                                                                    action : "Place Item",
                                                                    args : [rt.field (
                                                                      "principalRef",
                                                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                        () => rt.nothing,
                                                                        $mod_core_lib_lists.at (
                                                                          0,
                                                                          $mod_core_lib_optionals.withDefault (
                                                                            () => ({
                                                                              own : ([] as any),
                                                                              kept : ([] as any)}),
                                                                            $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                    answersRefusal : false,
                                                                    seam : rt.nothing}),
                                                                  [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                          () => ({
                                                            tag : "make",
                                                            value : $mod_core_lib_lists.map (
                                                              (item: any) => ({
                                                                atom : "Reaction",
                                                                action : "Look Up",
                                                                args : [rt.field ("subjectRef", item), rt.field ("task id", input)],
                                                                answersRefusal : false,
                                                                seam : rt.nothing}),
                                                              rt.items ($mod_core_lib_optionals.withDefault (
                                                                () => rt.nothing,
                                                                $mod_core_lib_lists.at (
                                                                  0,
                                                                  $mod_core_lib_optionals.withDefault (
                                                                    () => ({
                                                                      own : ([] as any),
                                                                      kept : ([] as any)}),
                                                                    $mod_core_lib_lists.at (12, entries)).own))))} as any)),
                                                        () => $mod_core_lib_logic.ifElse (
                                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 13),
                                                          () => ({
                                                            tag : "answer",
                                                            value : $mod_core_lib_optionals.withDefault (
                                                              () => rt.nothing,
                                                              $mod_core_lib_lists.at (
                                                                0,
                                                                $mod_core_lib_optionals.withDefault (
                                                                  () => ({
                                                                    own : ([] as any),
                                                                    kept : ([] as any)}),
                                                                  $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                          () => ({
                                                            tag : "make",
                                                            value : $mod_core_lib_lists.map (
                                                              (item: any) => ({
                                                                atom : "list Ordering",
                                                                action : "Place Item",
                                                                args : [rt.field (
                                                                  "principalRef",
                                                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                    () => rt.nothing,
                                                                    $mod_core_lib_lists.at (
                                                                      0,
                                                                      $mod_core_lib_optionals.withDefault (
                                                                        () => ({
                                                                          own : ([] as any),
                                                                          kept : ([] as any)}),
                                                                        $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                                answersRefusal : false,
                                                                seam : rt.nothing}),
                                                              [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                      () => ({
                                                        tag : "make",
                                                        value : [{
                                                          atom : "Permissions",
                                                          action : "Read",
                                                          args : [rt.filter (["actionScope"], [rt.join ([rt.field ("list id", input), rt.text (":member")])])],
                                                          answersRefusal : false,
                                                          seam : rt.nothing}]} as any)),
                                                    () => $mod_core_lib_logic.ifElse (
                                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 12),
                                                      () => ({
                                                        tag : "answer",
                                                        value : $mod_core_lib_optionals.withDefault (
                                                          () => rt.nothing,
                                                          $mod_core_lib_lists.at (
                                                            0,
                                                            $mod_core_lib_optionals.withDefault (
                                                              () => ({
                                                                own : ([] as any),
                                                                kept : ([] as any)}),
                                                              $mod_core_lib_lists.at (7, entries)).own))} as any),
                                                      () => ({
                                                        tag : "make",
                                                        value : $mod_core_lib_lists.map (
                                                          (item: any) => ({
                                                            atom : "list Ordering",
                                                            action : "Place Item",
                                                            args : [rt.field (
                                                              "principalRef",
                                                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                () => rt.nothing,
                                                                $mod_core_lib_lists.at (
                                                                  0,
                                                                  $mod_core_lib_optionals.withDefault (
                                                                    () => ({
                                                                      own : ([] as any),
                                                                      kept : ([] as any)}),
                                                                    $mod_core_lib_lists.at (0, entries)).own)))), item],
                                                            answersRefusal : false,
                                                            seam : rt.nothing}),
                                                          [rt.field ("list id", input), rt.field ("new list id", input)])} as any))),
                                                  () => ({
                                                    tag : "make",
                                                    value : [{
                                                      atom : "Reaction",
                                                      action : "Count",
                                                      args : [rt.field ("task id", input)],
                                                      answersRefusal : false,
                                                      seam : rt.nothing}]} as any))),
                                              () => ({
                                                tag : "make",
                                                value : [{
                                                  atom : "Assignment",
                                                  action : "Active For",
                                                  args : [rt.field ("task id", input)],
                                                  answersRefusal : false,
                                                  seam : rt.nothing}]} as any)),
                                            () => ({
                                              tag : "make",
                                              value : [{
                                                atom : "task Ordering",
                                                action : "Place Item",
                                                args : [rt.field ("new list id", input), rt.field ("task id", input)],
                                                answersRefusal : false,
                                                seam : rt.nothing}]} as any)),
                                          () => ({
                                            tag : "make",
                                            value : [{
                                              atom : "task Ordering",
                                              action : "Remove Item",
                                              args : [rt.field ("list id", input), rt.field ("task id", input)],
                                              answersRefusal : false,
                                              seam : rt.nothing}]} as any)),
                                        () => ({
                                          tag : "make",
                                          value : [{
                                            atom : "Task",
                                            action : "Move",
                                            args : [rt.field ("task id", input), rt.field ("new list id", input)],
                                            answersRefusal : false,
                                            seam : rt.nothing}]} as any))),
                                    () => ({
                                      tag : "make",
                                      value : [{
                                        atom : "Task",
                                        action : "Read Active",
                                        args : [rt.field ("list id", input)],
                                        answersRefusal : false,
                                        seam : rt.nothing}]} as any)),
                                  () => ({
                                    tag : "make",
                                    value : [{
                                      atom : "Actor Identity",
                                      action : "Read Actor",
                                      args : [rt.field (
                                        "principalRef",
                                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            $mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (0, entries)).own))))],
                                      answersRefusal : false,
                                      seam : rt.nothing}]} as any))),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "List",
                                  action : "Read List",
                                  args : [rt.field ("new list id", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any))),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "List",
                              action : "Read List",
                              args : [rt.field ("list id", input)],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any))))))),
              () => ({
                tag : "make",
                value : [{
                  atom : "Permissions",
                  action : "Permitted",
                  args : [rt.field (
                    "principalRef",
                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("new list id", input), rt.text (":author")])],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * read invitations: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); call List's Read List (Invitation's key need of list id that pairs invitations, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Invitation's key need of list id that pairs invitations, Bonds Key 22)); call Invitation's Read (the read invitations row); call Permissions's Read (the read invitations row); call Profile's Read Profile (the read invitations row); answer (the read invitations row, App check 62, Term pending invitation), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function readInvitationsOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_equality.equal (
                    rt.tagOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (2, entries)).own))),
                    "none"),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "notKnown",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                        () => ({
                          tag : "answer",
                          value : rt.listOf ($mod_core_lib_lists.map (
                            (item: any) => rt.record (["invitedEmail", "invitationId"], [rt.valueOf (rt.field ("inviteeRef", item)), rt.field ("invitationId", item)]),
                            $mod_core_lib_lists.filter (
                              (item: any) => $mod_core_lib_logic.and (
                                $mod_core_lib_equality.equal (rt.tagOf (rt.field ("effectiveStatus", item)), "pending"),
                                $mod_core_lib_logic.not ($mod_core_lib_ordering.gt (
                                  $mod_core_lib_lists.length ($mod_core_lib_lists.filter (
                                    (held: any) => rt.same (rt.valueOf (rt.field ("inviteeRef", item)), held),
                                    $mod_core_lib_lists.map (
                                      (held: any) => rt.field ("email", rt.valueOf (held)),
                                      $mod_core_lib_lists.filter (
                                        (held: any) => $mod_core_lib_equality.equal (rt.tagOf (held), "found"),
                                        rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (5, entries)).own)))))),
                                  0))),
                              rt.items ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (3, entries)).own))))))} as any),
                        () => ({
                          tag : "make",
                          value : $mod_core_lib_lists.map (
                            (item: any) => ({
                              atom : "Profile",
                              action : "Read Profile",
                              args : [rt.field ("subjectRef", item)],
                              answersRefusal : false,
                              seam : rt.nothing}),
                            rt.items ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (4, entries)).own))))} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Permissions",
                          action : "Read",
                          args : [rt.filter (["actionScope", "status"], [rt.join ([rt.field ("list id", input), rt.text (":member")]), rt.text ("active")])],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any)),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "Invitation",
                        action : "Read",
                        args : [rt.filter (["context", "status"], [rt.field ("list id", input), rt.text ("pending")])],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any))),
                () => ({
                  tag : "make",
                  value : [{
                    atom : "List",
                    action : "Read List",
                    args : [rt.field ("list id", input)],
                    answersRefusal : false,
                    seam : rt.nothing}]} as any)))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * read list: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); call List's Read List (the read list row, Bonds Key 21, Key 24); refuse (Bonds Key 24, Execution Contract Refusal 3 (the row's own Read List, Bonds Key 21)); call task Ordering's Read Order (the read list row); call Task's Read (the read list row); let (the read list row); let (the read list row); call Assignment's Active For (the read list row); call Assignment's History For (the read list row); call Permissions's Read (the read list row); let (the read list row); let (the read list row); let (the read list row); call Profile's Read Profile (the read list row); call Permissions's Read (the read list row); let (the read list row); call Profile's Read Profile (the read list row); call Due Date's Read (the read list row); call Reaction's Count (the read list row); let (the read list row); let (the read list row); call Reaction's Look Up (the read list row); let (the read list row); let (the read list row); call Profile's Read Profile (the read list row); call Permissions's Read (the read list row); let (the read list row); call Profile's Read Profile (the read list row); call Calendar Time's Read (the read list row); let (the read list row); call Calendar Time's Day (the read list row); let (the read list row); let (the read list row, Term shown name); let (the read list row, Term shown name); answer (the read list row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function readListOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_equality.equal (
                    rt.tagOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (2, entries)).own))),
                    "none"),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "notKnown",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                      () => (() => {
                        const tasks = rt.items ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (4, entries)).own)));
                        return (() => {
                          const taskIds = $mod_core_lib_lists.map ((t: any) => rt.field ("taskId", t), tasks);
                          return $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                                () => (() => {
                                  const people = $mod_core_lib_lists.map (
                                    (g: any) => rt.field ("subjectRef", g),
                                    $mod_core_lib_lists.filter (
                                      (g: any) => $mod_core_lib_equality.equal (rt.tagOf (rt.field ("status", g)), "active"),
                                      rt.items ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (7, entries)).own)))));
                                  return (() => {
                                    const subjects = rt.once ($mod_core_lib_lists.concat ([$mod_core_lib_lists.map (
                                      (g: any) => rt.field ("subjectRef", g),
                                      rt.items ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (7, entries)).own))))]));
                                    return (() => {
                                      const actors = rt.once ($mod_core_lib_lists.concat ([$mod_core_lib_lists.map ((t: any) => rt.valueOf (rt.field ("completedBy", t)), tasks), $mod_core_lib_lists.map (
                                        (x: any) => rt.field ("assigneeRef", rt.valueOf (x)),
                                        rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (5, entries)).own))), $mod_core_lib_lists.bind (
                                        rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (6, entries)).own)),
                                        (h: any) => $mod_core_lib_lists.map ((x: any) => rt.field ("assigneeRef", x), rt.items (h))), people, [rt.field (
                                        "author",
                                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            $mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (2, entries)).own))))]]));
                                      return $mod_core_lib_logic.ifElse (
                                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                        () => $mod_core_lib_logic.ifElse (
                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 9),
                                          () => (() => {
                                            const keepers = rt.once ($mod_core_lib_lists.concat ([$mod_core_lib_lists.bind (
                                              rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                () => ({
                                                  own : ([] as any),
                                                  kept : ([] as any)}),
                                                $mod_core_lib_lists.at (9, entries)).own)),
                                              (k: any) => [rt.field ("subjectRef", $mod_core_lib_optionals.withDefault (() => rt.nothing, $mod_core_lib_lists.at (0, rt.items (k))))])]));
                                            return $mod_core_lib_logic.ifElse (
                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 10),
                                              () => $mod_core_lib_logic.ifElse (
                                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 11),
                                                () => $mod_core_lib_logic.ifElse (
                                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 12),
                                                  () => (() => {
                                                    const counted = $mod_core_lib_lists.map (
                                                      (r: any) => rt.field ("p0", r),
                                                      $mod_core_lib_lists.filter (
                                                        (r: any) => $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (rt.items (rt.field ("p1", r))), 0),
                                                        $mod_core_lib_lists.zipWith (
                                                          (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                          taskIds,
                                                          rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                            () => ({
                                                              own : ([] as any),
                                                              kept : ([] as any)}),
                                                            $mod_core_lib_lists.at (12, entries)).own)))));
                                                    return (() => {
                                                      const asked = $mod_core_lib_lists.concat ($mod_core_lib_lists.map ((a: any) => $mod_core_lib_lists.map ((b: any) => rt.record (["p0", "p1"], [a, b]), subjects), counted));
                                                      return $mod_core_lib_logic.ifElse (
                                                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 13),
                                                        () => (() => {
                                                          const held = $mod_core_lib_lists.filter (
                                                            (r: any) => $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (rt.items (rt.field ("p1", r))), 0),
                                                            $mod_core_lib_lists.zipWith (
                                                              (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                              asked,
                                                              rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                () => ({
                                                                  own : ([] as any),
                                                                  kept : ([] as any)}),
                                                                $mod_core_lib_lists.at (13, entries)).own))));
                                                          return (() => {
                                                            const setters = rt.once ($mod_core_lib_lists.concat ([$mod_core_lib_lists.map ((h: any) => rt.field ("p1", rt.field ("p0", h)), held)]));
                                                            return $mod_core_lib_logic.ifElse (
                                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 14),
                                                              () => $mod_core_lib_logic.ifElse (
                                                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 15),
                                                                () => (() => {
                                                                  const setterKeepers = rt.once ($mod_core_lib_lists.concat ([$mod_core_lib_lists.bind (
                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                      () => ({
                                                                        own : ([] as any),
                                                                        kept : ([] as any)}),
                                                                      $mod_core_lib_lists.at (15, entries)).own)),
                                                                    (k: any) => [rt.field ("subjectRef", $mod_core_lib_optionals.withDefault (() => rt.nothing, $mod_core_lib_lists.at (0, rt.items (k))))])]));
                                                                  return $mod_core_lib_logic.ifElse (
                                                                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 16),
                                                                    () => $mod_core_lib_logic.ifElse (
                                                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 17),
                                                                      () => (() => {
                                                                        const dated = $mod_core_lib_lists.filter (
                                                                          (r: any) => $mod_core_lib_logic.and (
                                                                            $mod_core_lib_equality.equal (rt.tagOf (rt.field ("p1", r)), "found"),
                                                                            $mod_core_lib_equality.equal (rt.tagOf (rt.field ("state", rt.field ("p0", r))), "pending")),
                                                                          $mod_core_lib_lists.zipWith (
                                                                            (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                            tasks,
                                                                            rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                              () => ({
                                                                                own : ([] as any),
                                                                                kept : ([] as any)}),
                                                                              $mod_core_lib_lists.at (11, entries)).own))));
                                                                        return $mod_core_lib_logic.ifElse (
                                                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 18),
                                                                          () => (() => {
                                                                            const datedIds = $mod_core_lib_lists.map ((r: any) => rt.field ("taskId", rt.field ("p0", r)), dated);
                                                                            return (() => {
                                                                              function shown (a: $type_shared_todo_seam.Value) : any {
                                                                                return $mod_core_lib_logic.ifElse (
                                                                                  rt.isBlank (a),
                                                                                  () => rt.nothing,
                                                                                  () => $mod_core_lib_logic.ifElse (
                                                                                    rt.isAbsent (rt.field (
                                                                                      "subjectRef",
                                                                                      $mod_core_lib_optionals.withDefault (
                                                                                        () => rt.nothing,
                                                                                        $mod_core_lib_lists.at (
                                                                                          0,
                                                                                          rt.items (rt.field (
                                                                                            "p1",
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                $mod_core_lib_lists.filter (
                                                                                                  (k: any) => rt.same (rt.field ("p0", k), a),
                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                    (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                    actors,
                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                      () => ({
                                                                                                        own : ([] as any),
                                                                                                        kept : ([] as any)}),
                                                                                                      $mod_core_lib_lists.at (9, entries)).own)))))))))))),
                                                                                    () => $mod_core_lib_logic.ifElse (
                                                                                      $mod_core_lib_equality.equal (
                                                                                        rt.tagOf (rt.field (
                                                                                          "p1",
                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                            () => rt.nothing,
                                                                                            $mod_core_lib_lists.at (
                                                                                              0,
                                                                                              $mod_core_lib_lists.filter (
                                                                                                (k: any) => rt.same (rt.field ("p0", k), a),
                                                                                                $mod_core_lib_lists.zipWith (
                                                                                                  (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                  actors,
                                                                                                  rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                    () => ({
                                                                                                      own : ([] as any),
                                                                                                      kept : ([] as any)}),
                                                                                                    $mod_core_lib_lists.at (8, entries)).own)))))))),
                                                                                        "found"),
                                                                                      () => rt.field (
                                                                                        "displayName",
                                                                                        rt.valueOf (rt.field (
                                                                                          "p1",
                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                            () => rt.nothing,
                                                                                            $mod_core_lib_lists.at (
                                                                                              0,
                                                                                              $mod_core_lib_lists.filter (
                                                                                                (k: any) => rt.same (rt.field ("p0", k), a),
                                                                                                $mod_core_lib_lists.zipWith (
                                                                                                  (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                  actors,
                                                                                                  rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                    () => ({
                                                                                                      own : ([] as any),
                                                                                                      kept : ([] as any)}),
                                                                                                    $mod_core_lib_lists.at (8, entries)).own))))))))),
                                                                                      () => rt.text ("a former member")),
                                                                                    () => rt.join ([$mod_core_lib_logic.ifElse (
                                                                                      $mod_core_lib_equality.equal (
                                                                                        rt.tagOf (rt.field (
                                                                                          "p1",
                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                            () => rt.nothing,
                                                                                            $mod_core_lib_lists.at (
                                                                                              0,
                                                                                              $mod_core_lib_lists.filter (
                                                                                                (k: any) => rt.same (rt.field ("p0", k), a),
                                                                                                $mod_core_lib_lists.zipWith (
                                                                                                  (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                  actors,
                                                                                                  rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                    () => ({
                                                                                                      own : ([] as any),
                                                                                                      kept : ([] as any)}),
                                                                                                    $mod_core_lib_lists.at (8, entries)).own)))))))),
                                                                                        "found"),
                                                                                      () => rt.field (
                                                                                        "displayName",
                                                                                        rt.valueOf (rt.field (
                                                                                          "p1",
                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                            () => rt.nothing,
                                                                                            $mod_core_lib_lists.at (
                                                                                              0,
                                                                                              $mod_core_lib_lists.filter (
                                                                                                (k: any) => rt.same (rt.field ("p0", k), a),
                                                                                                $mod_core_lib_lists.zipWith (
                                                                                                  (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                  actors,
                                                                                                  rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                    () => ({
                                                                                                      own : ([] as any),
                                                                                                      kept : ([] as any)}),
                                                                                                    $mod_core_lib_lists.at (8, entries)).own))))))))),
                                                                                      () => rt.text ("a former member")), rt.text (", for "), $mod_core_lib_logic.ifElse (
                                                                                      $mod_core_lib_equality.equal (
                                                                                        rt.tagOf (rt.field (
                                                                                          "p1",
                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                            () => rt.nothing,
                                                                                            $mod_core_lib_lists.at (
                                                                                              0,
                                                                                              $mod_core_lib_lists.filter (
                                                                                                (k: any) => rt.same (
                                                                                                  rt.field ("p0", k),
                                                                                                  rt.field (
                                                                                                    "subjectRef",
                                                                                                    $mod_core_lib_optionals.withDefault (
                                                                                                      () => rt.nothing,
                                                                                                      $mod_core_lib_lists.at (
                                                                                                        0,
                                                                                                        rt.items (rt.field (
                                                                                                          "p1",
                                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                                            () => rt.nothing,
                                                                                                            $mod_core_lib_lists.at (
                                                                                                              0,
                                                                                                              $mod_core_lib_lists.filter (
                                                                                                                (k2: any) => rt.same (rt.field ("p0", k2), a),
                                                                                                                $mod_core_lib_lists.zipWith (
                                                                                                                  (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                                  actors,
                                                                                                                  rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                                    () => ({
                                                                                                                      own : ([] as any),
                                                                                                                      kept : ([] as any)}),
                                                                                                                    $mod_core_lib_lists.at (9, entries)).own)))))))))))),
                                                                                                $mod_core_lib_lists.zipWith (
                                                                                                  (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                  keepers,
                                                                                                  rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                    () => ({
                                                                                                      own : ([] as any),
                                                                                                      kept : ([] as any)}),
                                                                                                    $mod_core_lib_lists.at (10, entries)).own)))))))),
                                                                                        "found"),
                                                                                      () => rt.field (
                                                                                        "displayName",
                                                                                        rt.valueOf (rt.field (
                                                                                          "p1",
                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                            () => rt.nothing,
                                                                                            $mod_core_lib_lists.at (
                                                                                              0,
                                                                                              $mod_core_lib_lists.filter (
                                                                                                (k: any) => rt.same (
                                                                                                  rt.field ("p0", k),
                                                                                                  rt.field (
                                                                                                    "subjectRef",
                                                                                                    $mod_core_lib_optionals.withDefault (
                                                                                                      () => rt.nothing,
                                                                                                      $mod_core_lib_lists.at (
                                                                                                        0,
                                                                                                        rt.items (rt.field (
                                                                                                          "p1",
                                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                                            () => rt.nothing,
                                                                                                            $mod_core_lib_lists.at (
                                                                                                              0,
                                                                                                              $mod_core_lib_lists.filter (
                                                                                                                (k2: any) => rt.same (rt.field ("p0", k2), a),
                                                                                                                $mod_core_lib_lists.zipWith (
                                                                                                                  (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                                  actors,
                                                                                                                  rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                                    () => ({
                                                                                                                      own : ([] as any),
                                                                                                                      kept : ([] as any)}),
                                                                                                                    $mod_core_lib_lists.at (9, entries)).own)))))))))))),
                                                                                                $mod_core_lib_lists.zipWith (
                                                                                                  (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                  keepers,
                                                                                                  rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                    () => ({
                                                                                                      own : ([] as any),
                                                                                                      kept : ([] as any)}),
                                                                                                    $mod_core_lib_lists.at (10, entries)).own))))))))),
                                                                                      () => rt.text ("a former member"))])));
                                                                              }
                                                                              return (() => {
                                                                                function setterShown (a: $type_shared_todo_seam.Value) : any {
                                                                                  return $mod_core_lib_logic.ifElse (
                                                                                    rt.isBlank (a),
                                                                                    () => rt.nothing,
                                                                                    () => $mod_core_lib_logic.ifElse (
                                                                                      rt.isAbsent (rt.field (
                                                                                        "subjectRef",
                                                                                        $mod_core_lib_optionals.withDefault (
                                                                                          () => rt.nothing,
                                                                                          $mod_core_lib_lists.at (
                                                                                            0,
                                                                                            rt.items (rt.field (
                                                                                              "p1",
                                                                                              $mod_core_lib_optionals.withDefault (
                                                                                                () => rt.nothing,
                                                                                                $mod_core_lib_lists.at (
                                                                                                  0,
                                                                                                  $mod_core_lib_lists.filter (
                                                                                                    (k: any) => rt.same (rt.field ("p0", k), a),
                                                                                                    $mod_core_lib_lists.zipWith (
                                                                                                      (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                      setters,
                                                                                                      rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                        () => ({
                                                                                                          own : ([] as any),
                                                                                                          kept : ([] as any)}),
                                                                                                        $mod_core_lib_lists.at (15, entries)).own)))))))))))),
                                                                                      () => $mod_core_lib_logic.ifElse (
                                                                                        $mod_core_lib_equality.equal (
                                                                                          rt.tagOf (rt.field (
                                                                                            "p1",
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                $mod_core_lib_lists.filter (
                                                                                                  (k: any) => rt.same (rt.field ("p0", k), a),
                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                    (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                    setters,
                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                      () => ({
                                                                                                        own : ([] as any),
                                                                                                        kept : ([] as any)}),
                                                                                                      $mod_core_lib_lists.at (14, entries)).own)))))))),
                                                                                          "found"),
                                                                                        () => rt.field (
                                                                                          "displayName",
                                                                                          rt.valueOf (rt.field (
                                                                                            "p1",
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                $mod_core_lib_lists.filter (
                                                                                                  (k: any) => rt.same (rt.field ("p0", k), a),
                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                    (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                    setters,
                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                      () => ({
                                                                                                        own : ([] as any),
                                                                                                        kept : ([] as any)}),
                                                                                                      $mod_core_lib_lists.at (14, entries)).own))))))))),
                                                                                        () => rt.text ("a former member")),
                                                                                      () => rt.join ([$mod_core_lib_logic.ifElse (
                                                                                        $mod_core_lib_equality.equal (
                                                                                          rt.tagOf (rt.field (
                                                                                            "p1",
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                $mod_core_lib_lists.filter (
                                                                                                  (k: any) => rt.same (rt.field ("p0", k), a),
                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                    (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                    setters,
                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                      () => ({
                                                                                                        own : ([] as any),
                                                                                                        kept : ([] as any)}),
                                                                                                      $mod_core_lib_lists.at (14, entries)).own)))))))),
                                                                                          "found"),
                                                                                        () => rt.field (
                                                                                          "displayName",
                                                                                          rt.valueOf (rt.field (
                                                                                            "p1",
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                $mod_core_lib_lists.filter (
                                                                                                  (k: any) => rt.same (rt.field ("p0", k), a),
                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                    (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                    setters,
                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                      () => ({
                                                                                                        own : ([] as any),
                                                                                                        kept : ([] as any)}),
                                                                                                      $mod_core_lib_lists.at (14, entries)).own))))))))),
                                                                                        () => rt.text ("a former member")), rt.text (", for "), $mod_core_lib_logic.ifElse (
                                                                                        $mod_core_lib_equality.equal (
                                                                                          rt.tagOf (rt.field (
                                                                                            "p1",
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                $mod_core_lib_lists.filter (
                                                                                                  (k: any) => rt.same (
                                                                                                    rt.field ("p0", k),
                                                                                                    rt.field (
                                                                                                      "subjectRef",
                                                                                                      $mod_core_lib_optionals.withDefault (
                                                                                                        () => rt.nothing,
                                                                                                        $mod_core_lib_lists.at (
                                                                                                          0,
                                                                                                          rt.items (rt.field (
                                                                                                            "p1",
                                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                                              () => rt.nothing,
                                                                                                              $mod_core_lib_lists.at (
                                                                                                                0,
                                                                                                                $mod_core_lib_lists.filter (
                                                                                                                  (k2: any) => rt.same (rt.field ("p0", k2), a),
                                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                                    (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                                    setters,
                                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                                      () => ({
                                                                                                                        own : ([] as any),
                                                                                                                        kept : ([] as any)}),
                                                                                                                      $mod_core_lib_lists.at (15, entries)).own)))))))))))),
                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                    (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                    setterKeepers,
                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                      () => ({
                                                                                                        own : ([] as any),
                                                                                                        kept : ([] as any)}),
                                                                                                      $mod_core_lib_lists.at (16, entries)).own)))))))),
                                                                                          "found"),
                                                                                        () => rt.field (
                                                                                          "displayName",
                                                                                          rt.valueOf (rt.field (
                                                                                            "p1",
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                $mod_core_lib_lists.filter (
                                                                                                  (k: any) => rt.same (
                                                                                                    rt.field ("p0", k),
                                                                                                    rt.field (
                                                                                                      "subjectRef",
                                                                                                      $mod_core_lib_optionals.withDefault (
                                                                                                        () => rt.nothing,
                                                                                                        $mod_core_lib_lists.at (
                                                                                                          0,
                                                                                                          rt.items (rt.field (
                                                                                                            "p1",
                                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                                              () => rt.nothing,
                                                                                                              $mod_core_lib_lists.at (
                                                                                                                0,
                                                                                                                $mod_core_lib_lists.filter (
                                                                                                                  (k2: any) => rt.same (rt.field ("p0", k2), a),
                                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                                    (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                                    setters,
                                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                                      () => ({
                                                                                                                        own : ([] as any),
                                                                                                                        kept : ([] as any)}),
                                                                                                                      $mod_core_lib_lists.at (15, entries)).own)))))))))))),
                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                    (a2: any, b: any) => rt.record (["p0", "p1"], [a2, b]),
                                                                                                    setterKeepers,
                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                      () => ({
                                                                                                        own : ([] as any),
                                                                                                        kept : ([] as any)}),
                                                                                                      $mod_core_lib_lists.at (16, entries)).own))))))))),
                                                                                        () => rt.text ("a former member"))])));
                                                                                }
                                                                                return ({
                                                                                  tag : "answer",
                                                                                  value : rt.record (
                                                                                    $mod_core_lib_lists.concat ([["tasks", "persons", "author", "authorShownName"], $mod_core_lib_logic.ifElse (
                                                                                      $mod_core_lib_logic.not (rt.isAbsent (rt.field (
                                                                                        "subjectRef",
                                                                                        $mod_core_lib_optionals.withDefault (
                                                                                          () => rt.nothing,
                                                                                          $mod_core_lib_lists.at (
                                                                                            0,
                                                                                            rt.items (rt.field (
                                                                                              "p1",
                                                                                              $mod_core_lib_optionals.withDefault (
                                                                                                () => rt.nothing,
                                                                                                $mod_core_lib_lists.at (
                                                                                                  0,
                                                                                                  $mod_core_lib_lists.filter (
                                                                                                    (k: any) => rt.same (
                                                                                                      rt.field ("p0", k),
                                                                                                      rt.field (
                                                                                                        "author",
                                                                                                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                                          () => rt.nothing,
                                                                                                          $mod_core_lib_lists.at (
                                                                                                            0,
                                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                                              () => ({
                                                                                                                own : ([] as any),
                                                                                                                kept : ([] as any)}),
                                                                                                              $mod_core_lib_lists.at (2, entries)).own))))),
                                                                                                    $mod_core_lib_lists.zipWith (
                                                                                                      (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                      actors,
                                                                                                      rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                        () => ({
                                                                                                          own : ([] as any),
                                                                                                          kept : ([] as any)}),
                                                                                                        $mod_core_lib_lists.at (9, entries)).own))))))))))))),
                                                                                      () => ["authorAgentName", "authorKeeperShownName"],
                                                                                      () => ([] as any))]),
                                                                                    $mod_core_lib_lists.concat ([[rt.listOf ($mod_core_lib_lists.map (
                                                                                      (r: any) => (() => {
                                                                                        const task = rt.field (
                                                                                          "p1",
                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                            () => rt.nothing,
                                                                                            $mod_core_lib_lists.at (
                                                                                              0,
                                                                                              $mod_core_lib_lists.filter (
                                                                                                (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                $mod_core_lib_lists.zipWith ((a: any, b: any) => rt.record (["p0", "p1"], [a, b]), taskIds, tasks)))));
                                                                                        return rt.record (
                                                                                          $mod_core_lib_lists.concat ([["description", "note", "addedAt", "lastEditedAt", "completedAt", "completedBy", "removedAt", "taskId", "listId", "state", "place", "assignment", "history", "dueDay", "reaction"], $mod_core_lib_logic.ifElse (
                                                                                            $mod_core_lib_logic.not (rt.isBlank (rt.valueOf (rt.field ("completedBy", task)))),
                                                                                            () => ["completedByShownName"],
                                                                                            () => ([] as any)), $mod_core_lib_logic.ifElse (
                                                                                            $mod_core_lib_logic.not (rt.isAbsent (rt.field (
                                                                                              "p1",
                                                                                              $mod_core_lib_optionals.withDefault (
                                                                                                () => rt.nothing,
                                                                                                $mod_core_lib_lists.at (
                                                                                                  0,
                                                                                                  $mod_core_lib_lists.filter (
                                                                                                    (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                    $mod_core_lib_lists.zipWith (
                                                                                                      (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                      datedIds,
                                                                                                      rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                        () => ({
                                                                                                          own : ([] as any),
                                                                                                          kept : ([] as any)}),
                                                                                                        $mod_core_lib_lists.at (18, entries)).own))))))))),
                                                                                            () => ["overdue", "dueToday"],
                                                                                            () => ([] as any))]),
                                                                                          $mod_core_lib_lists.concat ([[rt.field ("description", task), rt.field ("note", task), rt.field ("addedAt", task), rt.field ("lastEditedAt", task), rt.field ("completedAt", task), rt.field ("completedBy", task), rt.field ("removedAt", task), rt.field ("taskId", task), rt.field ("listId", task), rt.field ("state", task), rt.field ("p1", r), $mod_core_lib_logic.ifElse (
                                                                                            $mod_core_lib_equality.equal (
                                                                                              rt.tagOf (rt.field (
                                                                                                "p1",
                                                                                                $mod_core_lib_optionals.withDefault (
                                                                                                  () => rt.nothing,
                                                                                                  $mod_core_lib_lists.at (
                                                                                                    0,
                                                                                                    $mod_core_lib_lists.filter (
                                                                                                      (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                      $mod_core_lib_lists.zipWith (
                                                                                                        (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                        taskIds,
                                                                                                        rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                          () => ({
                                                                                                            own : ([] as any),
                                                                                                            kept : ([] as any)}),
                                                                                                          $mod_core_lib_lists.at (5, entries)).own)))))))),
                                                                                              "assignment"),
                                                                                            () => rt.record (
                                                                                              ["taskRef", "assigneeRef", "assignedAt", "recalledAt", "transferredAt", "status", "assignmentId", "assigneeShownName"],
                                                                                              [rt.field (
                                                                                                "taskRef",
                                                                                                rt.valueOf (rt.field (
                                                                                                  "p1",
                                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                                    () => rt.nothing,
                                                                                                    $mod_core_lib_lists.at (
                                                                                                      0,
                                                                                                      $mod_core_lib_lists.filter (
                                                                                                        (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                        $mod_core_lib_lists.zipWith (
                                                                                                          (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                          taskIds,
                                                                                                          rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                            () => ({
                                                                                                              own : ([] as any),
                                                                                                              kept : ([] as any)}),
                                                                                                            $mod_core_lib_lists.at (5, entries)).own))))))))), rt.field (
                                                                                                "assigneeRef",
                                                                                                rt.valueOf (rt.field (
                                                                                                  "p1",
                                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                                    () => rt.nothing,
                                                                                                    $mod_core_lib_lists.at (
                                                                                                      0,
                                                                                                      $mod_core_lib_lists.filter (
                                                                                                        (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                        $mod_core_lib_lists.zipWith (
                                                                                                          (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                          taskIds,
                                                                                                          rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                            () => ({
                                                                                                              own : ([] as any),
                                                                                                              kept : ([] as any)}),
                                                                                                            $mod_core_lib_lists.at (5, entries)).own))))))))), rt.field (
                                                                                                "assignedAt",
                                                                                                rt.valueOf (rt.field (
                                                                                                  "p1",
                                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                                    () => rt.nothing,
                                                                                                    $mod_core_lib_lists.at (
                                                                                                      0,
                                                                                                      $mod_core_lib_lists.filter (
                                                                                                        (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                        $mod_core_lib_lists.zipWith (
                                                                                                          (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                          taskIds,
                                                                                                          rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                            () => ({
                                                                                                              own : ([] as any),
                                                                                                              kept : ([] as any)}),
                                                                                                            $mod_core_lib_lists.at (5, entries)).own))))))))), rt.field (
                                                                                                "recalledAt",
                                                                                                rt.valueOf (rt.field (
                                                                                                  "p1",
                                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                                    () => rt.nothing,
                                                                                                    $mod_core_lib_lists.at (
                                                                                                      0,
                                                                                                      $mod_core_lib_lists.filter (
                                                                                                        (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                        $mod_core_lib_lists.zipWith (
                                                                                                          (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                          taskIds,
                                                                                                          rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                            () => ({
                                                                                                              own : ([] as any),
                                                                                                              kept : ([] as any)}),
                                                                                                            $mod_core_lib_lists.at (5, entries)).own))))))))), rt.field (
                                                                                                "transferredAt",
                                                                                                rt.valueOf (rt.field (
                                                                                                  "p1",
                                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                                    () => rt.nothing,
                                                                                                    $mod_core_lib_lists.at (
                                                                                                      0,
                                                                                                      $mod_core_lib_lists.filter (
                                                                                                        (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                        $mod_core_lib_lists.zipWith (
                                                                                                          (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                          taskIds,
                                                                                                          rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                            () => ({
                                                                                                              own : ([] as any),
                                                                                                              kept : ([] as any)}),
                                                                                                            $mod_core_lib_lists.at (5, entries)).own))))))))), rt.field (
                                                                                                "status",
                                                                                                rt.valueOf (rt.field (
                                                                                                  "p1",
                                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                                    () => rt.nothing,
                                                                                                    $mod_core_lib_lists.at (
                                                                                                      0,
                                                                                                      $mod_core_lib_lists.filter (
                                                                                                        (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                        $mod_core_lib_lists.zipWith (
                                                                                                          (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                          taskIds,
                                                                                                          rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                            () => ({
                                                                                                              own : ([] as any),
                                                                                                              kept : ([] as any)}),
                                                                                                            $mod_core_lib_lists.at (5, entries)).own))))))))), rt.field (
                                                                                                "assignmentId",
                                                                                                rt.valueOf (rt.field (
                                                                                                  "p1",
                                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                                    () => rt.nothing,
                                                                                                    $mod_core_lib_lists.at (
                                                                                                      0,
                                                                                                      $mod_core_lib_lists.filter (
                                                                                                        (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                        $mod_core_lib_lists.zipWith (
                                                                                                          (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                          taskIds,
                                                                                                          rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                            () => ({
                                                                                                              own : ([] as any),
                                                                                                              kept : ([] as any)}),
                                                                                                            $mod_core_lib_lists.at (5, entries)).own))))))))), shown (rt.field (
                                                                                                "assigneeRef",
                                                                                                rt.valueOf (rt.field (
                                                                                                  "p1",
                                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                                    () => rt.nothing,
                                                                                                    $mod_core_lib_lists.at (
                                                                                                      0,
                                                                                                      $mod_core_lib_lists.filter (
                                                                                                        (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                        $mod_core_lib_lists.zipWith (
                                                                                                          (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                          taskIds,
                                                                                                          rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                            () => ({
                                                                                                              own : ([] as any),
                                                                                                              kept : ([] as any)}),
                                                                                                            $mod_core_lib_lists.at (5, entries)).own))))))))))]),
                                                                                            () => rt.blank), rt.listOf ($mod_core_lib_lists.map (
                                                                                            (x: any) => rt.record (
                                                                                              ["taskRef", "assigneeRef", "assignedAt", "recalledAt", "transferredAt", "status", "assignmentId", "assigneeShownName"],
                                                                                              [rt.field ("taskRef", x), rt.field ("assigneeRef", x), rt.field ("assignedAt", x), rt.field ("recalledAt", x), rt.field ("transferredAt", x), rt.field ("status", x), rt.field ("assignmentId", x), shown (rt.field ("assigneeRef", x))]),
                                                                                            rt.items (rt.field (
                                                                                              "p1",
                                                                                              $mod_core_lib_optionals.withDefault (
                                                                                                () => rt.nothing,
                                                                                                $mod_core_lib_lists.at (
                                                                                                  0,
                                                                                                  $mod_core_lib_lists.filter (
                                                                                                    (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                    $mod_core_lib_lists.zipWith (
                                                                                                      (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                      taskIds,
                                                                                                      rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                        () => ({
                                                                                                          own : ([] as any),
                                                                                                          kept : ([] as any)}),
                                                                                                        $mod_core_lib_lists.at (6, entries)).own)))))))))), $mod_core_lib_logic.ifElse (
                                                                                            $mod_core_lib_equality.equal (
                                                                                              rt.tagOf (rt.field (
                                                                                                "p1",
                                                                                                $mod_core_lib_optionals.withDefault (
                                                                                                  () => rt.nothing,
                                                                                                  $mod_core_lib_lists.at (
                                                                                                    0,
                                                                                                    $mod_core_lib_lists.filter (
                                                                                                      (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                      $mod_core_lib_lists.zipWith (
                                                                                                        (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                        taskIds,
                                                                                                        rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                          () => ({
                                                                                                            own : ([] as any),
                                                                                                            kept : ([] as any)}),
                                                                                                          $mod_core_lib_lists.at (11, entries)).own)))))))),
                                                                                              "found"),
                                                                                            () => rt.field (
                                                                                              "dueDay",
                                                                                              rt.valueOf (rt.field (
                                                                                                "p1",
                                                                                                $mod_core_lib_optionals.withDefault (
                                                                                                  () => rt.nothing,
                                                                                                  $mod_core_lib_lists.at (
                                                                                                    0,
                                                                                                    $mod_core_lib_lists.filter (
                                                                                                      (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                      $mod_core_lib_lists.zipWith (
                                                                                                        (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                        taskIds,
                                                                                                        rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                          () => ({
                                                                                                            own : ([] as any),
                                                                                                            kept : ([] as any)}),
                                                                                                          $mod_core_lib_lists.at (11, entries)).own))))))))),
                                                                                            () => rt.blank), $mod_core_lib_logic.ifElse (
                                                                                            rt.isAbsent ($mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                $mod_core_lib_lists.filter ((h: any) => rt.same (rt.field ("p0", rt.field ("p0", h)), rt.field ("p0", r)), held)))),
                                                                                            () => rt.blank,
                                                                                            () => rt.record (
                                                                                              ["reactionName", "setter", "setterShownName"],
                                                                                              [$mod_core_lib_optionals.withDefault (
                                                                                                () => rt.nothing,
                                                                                                $mod_core_lib_lists.at (
                                                                                                  0,
                                                                                                  rt.items (rt.field (
                                                                                                    "p1",
                                                                                                    $mod_core_lib_optionals.withDefault (
                                                                                                      () => rt.nothing,
                                                                                                      $mod_core_lib_lists.at (
                                                                                                        0,
                                                                                                        $mod_core_lib_lists.filter ((h: any) => rt.same (rt.field ("p0", rt.field ("p0", h)), rt.field ("p0", r)), held))))))), rt.field (
                                                                                                "p1",
                                                                                                rt.field (
                                                                                                  "p0",
                                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                                    () => rt.nothing,
                                                                                                    $mod_core_lib_lists.at (
                                                                                                      0,
                                                                                                      $mod_core_lib_lists.filter ((h: any) => rt.same (rt.field ("p0", rt.field ("p0", h)), rt.field ("p0", r)), held))))), setterShown (rt.field (
                                                                                                "p1",
                                                                                                rt.field (
                                                                                                  "p0",
                                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                                    () => rt.nothing,
                                                                                                    $mod_core_lib_lists.at (
                                                                                                      0,
                                                                                                      $mod_core_lib_lists.filter ((h: any) => rt.same (rt.field ("p0", rt.field ("p0", h)), rt.field ("p0", r)), held))))))]))], $mod_core_lib_logic.ifElse (
                                                                                            $mod_core_lib_logic.not (rt.isBlank (rt.valueOf (rt.field ("completedBy", task)))),
                                                                                            () => [shown (rt.valueOf (rt.field ("completedBy", task)))],
                                                                                            () => ([] as any)), $mod_core_lib_logic.ifElse (
                                                                                            $mod_core_lib_logic.not (rt.isAbsent (rt.field (
                                                                                              "p1",
                                                                                              $mod_core_lib_optionals.withDefault (
                                                                                                () => rt.nothing,
                                                                                                $mod_core_lib_lists.at (
                                                                                                  0,
                                                                                                  $mod_core_lib_lists.filter (
                                                                                                    (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                    $mod_core_lib_lists.zipWith (
                                                                                                      (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                      datedIds,
                                                                                                      rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                        () => ({
                                                                                                          own : ([] as any),
                                                                                                          kept : ([] as any)}),
                                                                                                        $mod_core_lib_lists.at (18, entries)).own))))))))),
                                                                                            () => [rt.truth ($mod_core_lib_logic.not (rt.precedes (
                                                                                              rt.field ("now", injected),
                                                                                              rt.field (
                                                                                                "dayEnd",
                                                                                                rt.field (
                                                                                                  "p1",
                                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                                    () => rt.nothing,
                                                                                                    $mod_core_lib_lists.at (
                                                                                                      0,
                                                                                                      $mod_core_lib_lists.filter (
                                                                                                        (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                        $mod_core_lib_lists.zipWith (
                                                                                                          (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                          datedIds,
                                                                                                          rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                            () => ({
                                                                                                              own : ([] as any),
                                                                                                              kept : ([] as any)}),
                                                                                                            $mod_core_lib_lists.at (18, entries)).own))))))))))), rt.truth ($mod_core_lib_logic.and (
                                                                                              $mod_core_lib_logic.not (rt.precedes (
                                                                                                rt.field ("now", injected),
                                                                                                rt.field (
                                                                                                  "dayStart",
                                                                                                  rt.field (
                                                                                                    "p1",
                                                                                                    $mod_core_lib_optionals.withDefault (
                                                                                                      () => rt.nothing,
                                                                                                      $mod_core_lib_lists.at (
                                                                                                        0,
                                                                                                        $mod_core_lib_lists.filter (
                                                                                                          (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                          $mod_core_lib_lists.zipWith (
                                                                                                            (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                            datedIds,
                                                                                                            rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                              () => ({
                                                                                                                own : ([] as any),
                                                                                                                kept : ([] as any)}),
                                                                                                              $mod_core_lib_lists.at (18, entries)).own)))))))))),
                                                                                              rt.precedes (
                                                                                                rt.field ("now", injected),
                                                                                                rt.field (
                                                                                                  "dayEnd",
                                                                                                  rt.field (
                                                                                                    "p1",
                                                                                                    $mod_core_lib_optionals.withDefault (
                                                                                                      () => rt.nothing,
                                                                                                      $mod_core_lib_lists.at (
                                                                                                        0,
                                                                                                        $mod_core_lib_lists.filter (
                                                                                                          (k: any) => rt.same (rt.field ("p0", k), rt.field ("p0", r)),
                                                                                                          $mod_core_lib_lists.zipWith (
                                                                                                            (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                            datedIds,
                                                                                                            rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                              () => ({
                                                                                                                own : ([] as any),
                                                                                                                kept : ([] as any)}),
                                                                                                              $mod_core_lib_lists.at (18, entries)).own)))))))))))],
                                                                                            () => ([] as any))]));
                                                                                      }) (),
                                                                                      $mod_core_lib_lists.filter (
                                                                                        (r: any) => $mod_core_lib_ordering.gt ($mod_core_lib_lists.length ($mod_core_lib_lists.filter ((k: any) => rt.same (k, rt.field ("p0", r)), taskIds)), 0),
                                                                                        $mod_core_lib_lists.zipWith (
                                                                                          (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                          rt.items ($mod_core_lib_optionals.withDefault (
                                                                                            () => rt.nothing,
                                                                                            $mod_core_lib_lists.at (
                                                                                              0,
                                                                                              $mod_core_lib_optionals.withDefault (
                                                                                                () => ({
                                                                                                  own : ([] as any),
                                                                                                  kept : ([] as any)}),
                                                                                                $mod_core_lib_lists.at (3, entries)).own))),
                                                                                          $mod_core_lib_lists.map (
                                                                                            (n: any) => rt.number (n),
                                                                                            $mod_core_lib_math.range (
                                                                                              1,
                                                                                              $mod_core_lib_math.add (
                                                                                                $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                                                                                                  () => rt.nothing,
                                                                                                  $mod_core_lib_lists.at (
                                                                                                    0,
                                                                                                    $mod_core_lib_optionals.withDefault (
                                                                                                      () => ({
                                                                                                        own : ([] as any),
                                                                                                        kept : ([] as any)}),
                                                                                                      $mod_core_lib_lists.at (3, entries)).own)))),
                                                                                                1))))))), rt.listOf ($mod_core_lib_lists.map (
                                                                                      (p: any) => rt.record (
                                                                                        $mod_core_lib_lists.concat ([["actorId", "shownName"], $mod_core_lib_logic.ifElse (
                                                                                          $mod_core_lib_logic.not (rt.isAbsent (rt.field (
                                                                                            "subjectRef",
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                rt.items (rt.field (
                                                                                                  "p1",
                                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                                    () => rt.nothing,
                                                                                                    $mod_core_lib_lists.at (
                                                                                                      0,
                                                                                                      $mod_core_lib_lists.filter (
                                                                                                        (k: any) => rt.same (rt.field ("p0", k), p),
                                                                                                        $mod_core_lib_lists.zipWith (
                                                                                                          (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                          actors,
                                                                                                          rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                            () => ({
                                                                                                              own : ([] as any),
                                                                                                              kept : ([] as any)}),
                                                                                                            $mod_core_lib_lists.at (9, entries)).own))))))))))))),
                                                                                          () => ["agentName", "keeperShownName"],
                                                                                          () => ([] as any))]),
                                                                                        $mod_core_lib_lists.concat ([[p, shown (p)], $mod_core_lib_logic.ifElse (
                                                                                          $mod_core_lib_logic.not (rt.isAbsent (rt.field (
                                                                                            "subjectRef",
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                rt.items (rt.field (
                                                                                                  "p1",
                                                                                                  $mod_core_lib_optionals.withDefault (
                                                                                                    () => rt.nothing,
                                                                                                    $mod_core_lib_lists.at (
                                                                                                      0,
                                                                                                      $mod_core_lib_lists.filter (
                                                                                                        (k: any) => rt.same (rt.field ("p0", k), p),
                                                                                                        $mod_core_lib_lists.zipWith (
                                                                                                          (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                          actors,
                                                                                                          rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                            () => ({
                                                                                                              own : ([] as any),
                                                                                                              kept : ([] as any)}),
                                                                                                            $mod_core_lib_lists.at (9, entries)).own))))))))))))),
                                                                                          () => [$mod_core_lib_logic.ifElse (
                                                                                            $mod_core_lib_equality.equal (
                                                                                              rt.tagOf (rt.field (
                                                                                                "p1",
                                                                                                $mod_core_lib_optionals.withDefault (
                                                                                                  () => rt.nothing,
                                                                                                  $mod_core_lib_lists.at (
                                                                                                    0,
                                                                                                    $mod_core_lib_lists.filter (
                                                                                                      (k: any) => rt.same (rt.field ("p0", k), p),
                                                                                                      $mod_core_lib_lists.zipWith (
                                                                                                        (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                        actors,
                                                                                                        rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                          () => ({
                                                                                                            own : ([] as any),
                                                                                                            kept : ([] as any)}),
                                                                                                          $mod_core_lib_lists.at (8, entries)).own)))))))),
                                                                                              "found"),
                                                                                            () => rt.field (
                                                                                              "displayName",
                                                                                              rt.valueOf (rt.field (
                                                                                                "p1",
                                                                                                $mod_core_lib_optionals.withDefault (
                                                                                                  () => rt.nothing,
                                                                                                  $mod_core_lib_lists.at (
                                                                                                    0,
                                                                                                    $mod_core_lib_lists.filter (
                                                                                                      (k: any) => rt.same (rt.field ("p0", k), p),
                                                                                                      $mod_core_lib_lists.zipWith (
                                                                                                        (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                        actors,
                                                                                                        rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                          () => ({
                                                                                                            own : ([] as any),
                                                                                                            kept : ([] as any)}),
                                                                                                          $mod_core_lib_lists.at (8, entries)).own))))))))),
                                                                                            () => rt.text ("a former member")), $mod_core_lib_logic.ifElse (
                                                                                            $mod_core_lib_equality.equal (
                                                                                              rt.tagOf (rt.field (
                                                                                                "p1",
                                                                                                $mod_core_lib_optionals.withDefault (
                                                                                                  () => rt.nothing,
                                                                                                  $mod_core_lib_lists.at (
                                                                                                    0,
                                                                                                    $mod_core_lib_lists.filter (
                                                                                                      (k: any) => rt.same (
                                                                                                        rt.field ("p0", k),
                                                                                                        rt.field (
                                                                                                          "subjectRef",
                                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                                            () => rt.nothing,
                                                                                                            $mod_core_lib_lists.at (
                                                                                                              0,
                                                                                                              rt.items (rt.field (
                                                                                                                "p1",
                                                                                                                $mod_core_lib_optionals.withDefault (
                                                                                                                  () => rt.nothing,
                                                                                                                  $mod_core_lib_lists.at (
                                                                                                                    0,
                                                                                                                    $mod_core_lib_lists.filter (
                                                                                                                      (k2: any) => rt.same (rt.field ("p0", k2), p),
                                                                                                                      $mod_core_lib_lists.zipWith (
                                                                                                                        (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                                        actors,
                                                                                                                        rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                                          () => ({
                                                                                                                            own : ([] as any),
                                                                                                                            kept : ([] as any)}),
                                                                                                                          $mod_core_lib_lists.at (9, entries)).own)))))))))))),
                                                                                                      $mod_core_lib_lists.zipWith (
                                                                                                        (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                        keepers,
                                                                                                        rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                          () => ({
                                                                                                            own : ([] as any),
                                                                                                            kept : ([] as any)}),
                                                                                                          $mod_core_lib_lists.at (10, entries)).own)))))))),
                                                                                              "found"),
                                                                                            () => rt.field (
                                                                                              "displayName",
                                                                                              rt.valueOf (rt.field (
                                                                                                "p1",
                                                                                                $mod_core_lib_optionals.withDefault (
                                                                                                  () => rt.nothing,
                                                                                                  $mod_core_lib_lists.at (
                                                                                                    0,
                                                                                                    $mod_core_lib_lists.filter (
                                                                                                      (k: any) => rt.same (
                                                                                                        rt.field ("p0", k),
                                                                                                        rt.field (
                                                                                                          "subjectRef",
                                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                                            () => rt.nothing,
                                                                                                            $mod_core_lib_lists.at (
                                                                                                              0,
                                                                                                              rt.items (rt.field (
                                                                                                                "p1",
                                                                                                                $mod_core_lib_optionals.withDefault (
                                                                                                                  () => rt.nothing,
                                                                                                                  $mod_core_lib_lists.at (
                                                                                                                    0,
                                                                                                                    $mod_core_lib_lists.filter (
                                                                                                                      (k2: any) => rt.same (rt.field ("p0", k2), p),
                                                                                                                      $mod_core_lib_lists.zipWith (
                                                                                                                        (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                                        actors,
                                                                                                                        rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                                          () => ({
                                                                                                                            own : ([] as any),
                                                                                                                            kept : ([] as any)}),
                                                                                                                          $mod_core_lib_lists.at (9, entries)).own)))))))))))),
                                                                                                      $mod_core_lib_lists.zipWith (
                                                                                                        (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                        keepers,
                                                                                                        rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                          () => ({
                                                                                                            own : ([] as any),
                                                                                                            kept : ([] as any)}),
                                                                                                          $mod_core_lib_lists.at (10, entries)).own))))))))),
                                                                                            () => rt.text ("a former member"))],
                                                                                          () => ([] as any))])),
                                                                                      rt.once ($mod_core_lib_lists.concat ([people])))), rt.field (
                                                                                      "author",
                                                                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                        () => rt.nothing,
                                                                                        $mod_core_lib_lists.at (
                                                                                          0,
                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                            () => ({
                                                                                              own : ([] as any),
                                                                                              kept : ([] as any)}),
                                                                                            $mod_core_lib_lists.at (2, entries)).own)))), shown (rt.field (
                                                                                      "author",
                                                                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                        () => rt.nothing,
                                                                                        $mod_core_lib_lists.at (
                                                                                          0,
                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                            () => ({
                                                                                              own : ([] as any),
                                                                                              kept : ([] as any)}),
                                                                                            $mod_core_lib_lists.at (2, entries)).own)))))], $mod_core_lib_logic.ifElse (
                                                                                      $mod_core_lib_logic.not (rt.isAbsent (rt.field (
                                                                                        "subjectRef",
                                                                                        $mod_core_lib_optionals.withDefault (
                                                                                          () => rt.nothing,
                                                                                          $mod_core_lib_lists.at (
                                                                                            0,
                                                                                            rt.items (rt.field (
                                                                                              "p1",
                                                                                              $mod_core_lib_optionals.withDefault (
                                                                                                () => rt.nothing,
                                                                                                $mod_core_lib_lists.at (
                                                                                                  0,
                                                                                                  $mod_core_lib_lists.filter (
                                                                                                    (k: any) => rt.same (
                                                                                                      rt.field ("p0", k),
                                                                                                      rt.field (
                                                                                                        "author",
                                                                                                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                                          () => rt.nothing,
                                                                                                          $mod_core_lib_lists.at (
                                                                                                            0,
                                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                                              () => ({
                                                                                                                own : ([] as any),
                                                                                                                kept : ([] as any)}),
                                                                                                              $mod_core_lib_lists.at (2, entries)).own))))),
                                                                                                    $mod_core_lib_lists.zipWith (
                                                                                                      (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                      actors,
                                                                                                      rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                        () => ({
                                                                                                          own : ([] as any),
                                                                                                          kept : ([] as any)}),
                                                                                                        $mod_core_lib_lists.at (9, entries)).own))))))))))))),
                                                                                      () => [$mod_core_lib_logic.ifElse (
                                                                                        $mod_core_lib_equality.equal (
                                                                                          rt.tagOf (rt.field (
                                                                                            "p1",
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                $mod_core_lib_lists.filter (
                                                                                                  (k: any) => rt.same (
                                                                                                    rt.field ("p0", k),
                                                                                                    rt.field (
                                                                                                      "author",
                                                                                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                                        () => rt.nothing,
                                                                                                        $mod_core_lib_lists.at (
                                                                                                          0,
                                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                                            () => ({
                                                                                                              own : ([] as any),
                                                                                                              kept : ([] as any)}),
                                                                                                            $mod_core_lib_lists.at (2, entries)).own))))),
                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                    (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                    actors,
                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                      () => ({
                                                                                                        own : ([] as any),
                                                                                                        kept : ([] as any)}),
                                                                                                      $mod_core_lib_lists.at (8, entries)).own)))))))),
                                                                                          "found"),
                                                                                        () => rt.field (
                                                                                          "displayName",
                                                                                          rt.valueOf (rt.field (
                                                                                            "p1",
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                $mod_core_lib_lists.filter (
                                                                                                  (k: any) => rt.same (
                                                                                                    rt.field ("p0", k),
                                                                                                    rt.field (
                                                                                                      "author",
                                                                                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                                        () => rt.nothing,
                                                                                                        $mod_core_lib_lists.at (
                                                                                                          0,
                                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                                            () => ({
                                                                                                              own : ([] as any),
                                                                                                              kept : ([] as any)}),
                                                                                                            $mod_core_lib_lists.at (2, entries)).own))))),
                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                    (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                    actors,
                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                      () => ({
                                                                                                        own : ([] as any),
                                                                                                        kept : ([] as any)}),
                                                                                                      $mod_core_lib_lists.at (8, entries)).own))))))))),
                                                                                        () => rt.text ("a former member")), $mod_core_lib_logic.ifElse (
                                                                                        $mod_core_lib_equality.equal (
                                                                                          rt.tagOf (rt.field (
                                                                                            "p1",
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                $mod_core_lib_lists.filter (
                                                                                                  (k: any) => rt.same (
                                                                                                    rt.field ("p0", k),
                                                                                                    rt.field (
                                                                                                      "subjectRef",
                                                                                                      $mod_core_lib_optionals.withDefault (
                                                                                                        () => rt.nothing,
                                                                                                        $mod_core_lib_lists.at (
                                                                                                          0,
                                                                                                          rt.items (rt.field (
                                                                                                            "p1",
                                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                                              () => rt.nothing,
                                                                                                              $mod_core_lib_lists.at (
                                                                                                                0,
                                                                                                                $mod_core_lib_lists.filter (
                                                                                                                  (k2: any) => rt.same (
                                                                                                                    rt.field ("p0", k2),
                                                                                                                    rt.field (
                                                                                                                      "author",
                                                                                                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                                                        () => rt.nothing,
                                                                                                                        $mod_core_lib_lists.at (
                                                                                                                          0,
                                                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                                                            () => ({
                                                                                                                              own : ([] as any),
                                                                                                                              kept : ([] as any)}),
                                                                                                                            $mod_core_lib_lists.at (2, entries)).own))))),
                                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                                    (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                                    actors,
                                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                                      () => ({
                                                                                                                        own : ([] as any),
                                                                                                                        kept : ([] as any)}),
                                                                                                                      $mod_core_lib_lists.at (9, entries)).own)))))))))))),
                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                    (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                    keepers,
                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                      () => ({
                                                                                                        own : ([] as any),
                                                                                                        kept : ([] as any)}),
                                                                                                      $mod_core_lib_lists.at (10, entries)).own)))))))),
                                                                                          "found"),
                                                                                        () => rt.field (
                                                                                          "displayName",
                                                                                          rt.valueOf (rt.field (
                                                                                            "p1",
                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                              () => rt.nothing,
                                                                                              $mod_core_lib_lists.at (
                                                                                                0,
                                                                                                $mod_core_lib_lists.filter (
                                                                                                  (k: any) => rt.same (
                                                                                                    rt.field ("p0", k),
                                                                                                    rt.field (
                                                                                                      "subjectRef",
                                                                                                      $mod_core_lib_optionals.withDefault (
                                                                                                        () => rt.nothing,
                                                                                                        $mod_core_lib_lists.at (
                                                                                                          0,
                                                                                                          rt.items (rt.field (
                                                                                                            "p1",
                                                                                                            $mod_core_lib_optionals.withDefault (
                                                                                                              () => rt.nothing,
                                                                                                              $mod_core_lib_lists.at (
                                                                                                                0,
                                                                                                                $mod_core_lib_lists.filter (
                                                                                                                  (k2: any) => rt.same (
                                                                                                                    rt.field ("p0", k2),
                                                                                                                    rt.field (
                                                                                                                      "author",
                                                                                                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                                                        () => rt.nothing,
                                                                                                                        $mod_core_lib_lists.at (
                                                                                                                          0,
                                                                                                                          $mod_core_lib_optionals.withDefault (
                                                                                                                            () => ({
                                                                                                                              own : ([] as any),
                                                                                                                              kept : ([] as any)}),
                                                                                                                            $mod_core_lib_lists.at (2, entries)).own))))),
                                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                                    (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                                    actors,
                                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                                      () => ({
                                                                                                                        own : ([] as any),
                                                                                                                        kept : ([] as any)}),
                                                                                                                      $mod_core_lib_lists.at (9, entries)).own)))))))))))),
                                                                                                  $mod_core_lib_lists.zipWith (
                                                                                                    (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                                                                    keepers,
                                                                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                                                                      () => ({
                                                                                                        own : ([] as any),
                                                                                                        kept : ([] as any)}),
                                                                                                      $mod_core_lib_lists.at (10, entries)).own))))))))),
                                                                                        () => rt.text ("a former member"))],
                                                                                      () => ([] as any))]))} as any);
                                                                              }) ();
                                                                            }) ();
                                                                          }) (),
                                                                          () => ({
                                                                            tag : "make",
                                                                            value : $mod_core_lib_lists.map (
                                                                              (item: any) => ({
                                                                                atom : "Calendar Time",
                                                                                action : "Day",
                                                                                args : [rt.field (
                                                                                  "principalRef",
                                                                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                                    () => rt.nothing,
                                                                                    $mod_core_lib_lists.at (
                                                                                      0,
                                                                                      $mod_core_lib_optionals.withDefault (
                                                                                        () => ({
                                                                                          own : ([] as any),
                                                                                          kept : ([] as any)}),
                                                                                        $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("dueDay", rt.valueOf (rt.field ("p1", item)))],
                                                                                answersRefusal : false,
                                                                                seam : rt.nothing}),
                                                                              dated)} as any));
                                                                      }) (),
                                                                      () => ({
                                                                        tag : "make",
                                                                        value : [{
                                                                          atom : "Calendar Time",
                                                                          action : "Read",
                                                                          args : [rt.field (
                                                                            "principalRef",
                                                                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                                              () => rt.nothing,
                                                                              $mod_core_lib_lists.at (
                                                                                0,
                                                                                $mod_core_lib_optionals.withDefault (
                                                                                  () => ({
                                                                                    own : ([] as any),
                                                                                    kept : ([] as any)}),
                                                                                  $mod_core_lib_lists.at (0, entries)).own))))],
                                                                          answersRefusal : false,
                                                                          seam : rt.nothing}]} as any)),
                                                                    () => ({
                                                                      tag : "make",
                                                                      value : $mod_core_lib_lists.map (
                                                                        (item: any) => ({
                                                                          atom : "Profile",
                                                                          action : "Read Profile",
                                                                          args : [item],
                                                                          answersRefusal : false,
                                                                          seam : rt.nothing}),
                                                                        setterKeepers)} as any));
                                                                }) (),
                                                                () => ({
                                                                  tag : "make",
                                                                  value : $mod_core_lib_lists.map (
                                                                    (item: any) => ({
                                                                      atom : "Permissions",
                                                                      action : "Read",
                                                                      args : [rt.filter (["actionScope"], [rt.join ([item, rt.text (":keeper")])])],
                                                                      answersRefusal : false,
                                                                      seam : rt.nothing}),
                                                                    setters)} as any)),
                                                              () => ({
                                                                tag : "make",
                                                                value : $mod_core_lib_lists.map (
                                                                  (item: any) => ({
                                                                    atom : "Profile",
                                                                    action : "Read Profile",
                                                                    args : [item],
                                                                    answersRefusal : false,
                                                                    seam : rt.nothing}),
                                                                  setters)} as any));
                                                          }) ();
                                                        }) (),
                                                        () => ({
                                                          tag : "make",
                                                          value : $mod_core_lib_lists.map (
                                                            (item: any) => ({
                                                              atom : "Reaction",
                                                              action : "Look Up",
                                                              args : [rt.field ("p1", item), rt.field ("p0", item)],
                                                              answersRefusal : false,
                                                              seam : rt.nothing}),
                                                            asked)} as any));
                                                    }) ();
                                                  }) (),
                                                  () => ({
                                                    tag : "make",
                                                    value : $mod_core_lib_lists.map (
                                                      (item: any) => ({
                                                        atom : "Reaction",
                                                        action : "Count",
                                                        args : [item],
                                                        answersRefusal : false,
                                                        seam : rt.nothing}),
                                                      taskIds)} as any)),
                                                () => ({
                                                  tag : "make",
                                                  value : $mod_core_lib_lists.map (
                                                    (item: any) => ({
                                                      atom : "Due Date",
                                                      action : "Read",
                                                      args : [item],
                                                      answersRefusal : false,
                                                      seam : rt.nothing}),
                                                    taskIds)} as any)),
                                              () => ({
                                                tag : "make",
                                                value : $mod_core_lib_lists.map (
                                                  (item: any) => ({
                                                    atom : "Profile",
                                                    action : "Read Profile",
                                                    args : [item],
                                                    answersRefusal : false,
                                                    seam : rt.nothing}),
                                                  keepers)} as any));
                                          }) (),
                                          () => ({
                                            tag : "make",
                                            value : $mod_core_lib_lists.map (
                                              (item: any) => ({
                                                atom : "Permissions",
                                                action : "Read",
                                                args : [rt.filter (["actionScope"], [rt.join ([item, rt.text (":keeper")])])],
                                                answersRefusal : false,
                                                seam : rt.nothing}),
                                              actors)} as any)),
                                        () => ({
                                          tag : "make",
                                          value : $mod_core_lib_lists.map (
                                            (item: any) => ({
                                              atom : "Profile",
                                              action : "Read Profile",
                                              args : [item],
                                              answersRefusal : false,
                                              seam : rt.nothing}),
                                            actors)} as any));
                                    }) ();
                                  }) ();
                                }) (),
                                () => ({
                                  tag : "make",
                                  value : [{
                                    atom : "Permissions",
                                    action : "Read",
                                    args : [rt.filter (["actionScope"], [rt.join ([rt.field ("list id", input), rt.text (":member")])])],
                                    answersRefusal : false,
                                    seam : rt.nothing}]} as any)),
                              () => ({
                                tag : "make",
                                value : $mod_core_lib_lists.map (
                                  (item: any) => ({
                                    atom : "Assignment",
                                    action : "History For",
                                    args : [item],
                                    answersRefusal : false,
                                    seam : rt.nothing}),
                                  taskIds)} as any)),
                            () => ({
                              tag : "make",
                              value : $mod_core_lib_lists.map (
                                (item: any) => ({
                                  atom : "Assignment",
                                  action : "Active For",
                                  args : [item],
                                  answersRefusal : false,
                                  seam : rt.nothing}),
                                taskIds)} as any));
                        }) ();
                      }) (),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Task",
                          action : "Read",
                          args : [rt.field ("list id", input), rt.seconds (604800)],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any)),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "task Ordering",
                        action : "Read Order",
                        args : [rt.field ("list id", input)],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any))),
                () => ({
                  tag : "make",
                  value : [{
                    atom : "List",
                    action : "Read List",
                    args : [rt.field ("list id", input)],
                    answersRefusal : false,
                    seam : rt.nothing}]} as any)))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":member")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * read my email: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); call Actor Identity's Read Actor (Profile's key need of actor id that pairs profiles, Bonds Key 22); call Profile's Read Profile (the read my email row); answer if (the read my email row); answer (the read my email row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function readMyEmailOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_equality.equal (
                    rt.tagOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (3, entries)).own))),
                    "none"),
                  () => ({
                    tag : "answer",
                    value : rt.arm ("none")} as any),
                  () => ({
                    tag : "answer",
                    value : rt.field (
                      "email",
                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (3, entries)).own))))} as any)),
                () => ({
                  tag : "make",
                  value : [{
                    atom : "Profile",
                    action : "Read Profile",
                    args : [rt.field (
                      "principalRef",
                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (0, entries)).own))))],
                    answersRefusal : false,
                    seam : rt.nothing}]} as any)),
              () => ({
                tag : "make",
                value : [{
                  atom : "Actor Identity",
                  action : "Read Actor",
                  args : [rt.field (
                    "principalRef",
                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own))))],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * reassign: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 10); refuse (App answer 10); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (Permissions' key need of actor id that pairs grants, Bonds Key 22); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Task's Read Active (the reassign row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Permissions's Permitted (the reassign row); refuse (App check 22); call Assignment's Active For (the reassign row, Bond instance 11); call Assignment's Reassign For Task (the reassign row, Bond instance 11); call Assignment's Assign (the reassign row, Bond instance 11); call list Ordering's Place Item (the reassign row, Bond instance 7); answer (the reassign row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function reassignOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidRequest",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.not (rt.isText (rt.field ("new assignee", input))),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "invalidRequest",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_equality.equal (
                        rt.tagOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (2, entries)).own))),
                        "none"),
                      () => ({
                        tag : "refuse",
                        value : {
                          code : "notKnown",
                          carries : ({
                            tag : "none"} as any)}} as any),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              rt.isAbsent (rt.find (
                                "taskId",
                                $mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (5, entries)).own)),
                                rt.field ("task id", input))),
                              () => ({
                                tag : "refuse",
                                value : {
                                  code : "notKnown",
                                  carries : ({
                                    tag : "none"} as any)}} as any),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                                () => $mod_core_lib_logic.ifElse (
                                  $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                                    rt.tagOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (6, entries)).own))),
                                    "permitted")),
                                  () => ({
                                    tag : "refuse",
                                    value : {
                                      code : "denied",
                                      carries : ({
                                        tag : "none"} as any)}} as any),
                                  () => $mod_core_lib_logic.ifElse (
                                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                                    () => $mod_core_lib_logic.ifElse (
                                      $mod_core_lib_equality.equal (
                                        rt.tagOf ($mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            $mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (7, entries)).own))),
                                        "assignment"),
                                      () => $mod_core_lib_logic.ifElse (
                                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                        () => $mod_core_lib_logic.ifElse (
                                          $mod_core_lib_equality.equal (
                                            rt.tagOf ($mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_optionals.withDefault (
                                                  () => ({
                                                    own : ([] as any),
                                                    kept : ([] as any)}),
                                                  $mod_core_lib_lists.at (7, entries)).own))),
                                            "none"),
                                          () => $mod_core_lib_logic.ifElse (
                                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 9),
                                            () => $mod_core_lib_logic.ifElse (
                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 10),
                                              () => ({
                                                tag : "answer",
                                                value : rt.arm ("ok")} as any),
                                              () => ({
                                                tag : "make",
                                                value : [{
                                                  atom : "list Ordering",
                                                  action : "Place Item",
                                                  args : [rt.field (
                                                    "principalRef",
                                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                      () => rt.nothing,
                                                      $mod_core_lib_lists.at (
                                                        0,
                                                        $mod_core_lib_optionals.withDefault (
                                                          () => ({
                                                            own : ([] as any),
                                                            kept : ([] as any)}),
                                                          $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                                  answersRefusal : false,
                                                  seam : rt.nothing}]} as any)),
                                            () => ({
                                              tag : "make",
                                              value : [{
                                                atom : "Assignment",
                                                action : "Assign",
                                                args : [rt.field ("task id", input), rt.field ("new assignee", input)],
                                                answersRefusal : false,
                                                seam : rt.nothing}]} as any)),
                                          () => $mod_core_lib_logic.ifElse (
                                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 9),
                                            () => ({
                                              tag : "answer",
                                              value : rt.arm ("ok")} as any),
                                            () => ({
                                              tag : "make",
                                              value : [{
                                                atom : "list Ordering",
                                                action : "Place Item",
                                                args : [rt.field (
                                                  "principalRef",
                                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                    () => rt.nothing,
                                                    $mod_core_lib_lists.at (
                                                      0,
                                                      $mod_core_lib_optionals.withDefault (
                                                        () => ({
                                                          own : ([] as any),
                                                          kept : ([] as any)}),
                                                        $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                                answersRefusal : false,
                                                seam : rt.nothing}]} as any))),
                                        () => ({
                                          tag : "make",
                                          value : [{
                                            atom : "Assignment",
                                            action : "Reassign For Task",
                                            args : [rt.field ("task id", input), rt.field ("new assignee", input)],
                                            answersRefusal : false,
                                            seam : rt.nothing}]} as any)),
                                      () => $mod_core_lib_logic.ifElse (
                                        $mod_core_lib_equality.equal (
                                          rt.tagOf ($mod_core_lib_optionals.withDefault (
                                            () => rt.nothing,
                                            $mod_core_lib_lists.at (
                                              0,
                                              $mod_core_lib_optionals.withDefault (
                                                () => ({
                                                  own : ([] as any),
                                                  kept : ([] as any)}),
                                                $mod_core_lib_lists.at (7, entries)).own))),
                                          "none"),
                                        () => $mod_core_lib_logic.ifElse (
                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                          () => $mod_core_lib_logic.ifElse (
                                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 9),
                                            () => ({
                                              tag : "answer",
                                              value : rt.arm ("ok")} as any),
                                            () => ({
                                              tag : "make",
                                              value : [{
                                                atom : "list Ordering",
                                                action : "Place Item",
                                                args : [rt.field (
                                                  "principalRef",
                                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                    () => rt.nothing,
                                                    $mod_core_lib_lists.at (
                                                      0,
                                                      $mod_core_lib_optionals.withDefault (
                                                        () => ({
                                                          own : ([] as any),
                                                          kept : ([] as any)}),
                                                        $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                                answersRefusal : false,
                                                seam : rt.nothing}]} as any)),
                                          () => ({
                                            tag : "make",
                                            value : [{
                                              atom : "Assignment",
                                              action : "Assign",
                                              args : [rt.field ("task id", input), rt.field ("new assignee", input)],
                                              answersRefusal : false,
                                              seam : rt.nothing}]} as any)),
                                        () => $mod_core_lib_logic.ifElse (
                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                          () => ({
                                            tag : "answer",
                                            value : rt.arm ("ok")} as any),
                                          () => ({
                                            tag : "make",
                                            value : [{
                                              atom : "list Ordering",
                                              action : "Place Item",
                                              args : [rt.field (
                                                "principalRef",
                                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                  () => rt.nothing,
                                                  $mod_core_lib_lists.at (
                                                    0,
                                                    $mod_core_lib_optionals.withDefault (
                                                      () => ({
                                                        own : ([] as any),
                                                        kept : ([] as any)}),
                                                      $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                              answersRefusal : false,
                                              seam : rt.nothing}]} as any)))),
                                    () => ({
                                      tag : "make",
                                      value : [{
                                        atom : "Assignment",
                                        action : "Active For",
                                        args : [rt.field ("task id", input)],
                                        answersRefusal : false,
                                        seam : rt.nothing}]} as any))),
                                () => ({
                                  tag : "make",
                                  value : [{
                                    atom : "Permissions",
                                    action : "Permitted",
                                    args : [rt.field ("new assignee", input), rt.join ([rt.field ("list id", input), rt.text (":member")])],
                                    answersRefusal : false,
                                    seam : rt.nothing}]} as any))),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Task",
                                action : "Read Active",
                                args : [rt.field ("list id", input)],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any)),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Actor Identity",
                              action : "Read Actor",
                              args : [rt.field (
                                "principalRef",
                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (0, entries)).own))))],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any)),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Actor Identity",
                            action : "Read Actor",
                            args : [rt.field ("new assignee", input)],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any))),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "List",
                        action : "Read List",
                        args : [rt.field ("list id", input)],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * remove agent: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 10); call List's Read List (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6); refuse (Bonds Key 24, Execution Contract Refusal 3 (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Permissions's Read (the remove agent row); call Permissions's Revoke (the remove agent row); call task Ordering's Read Order (the remove agent row, Bond instance 6); call Task's Read Task (the remove agent row); call Assignment's Active For (the remove agent row); call Assignment's Recall (the remove agent row); call list Ordering's Remove Item (the remove agent row, Bond instance 7); call list Ordering's Place Item (the remove agent row, Bond instance 7); answer (the remove agent row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function removeAgentOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (2, entries)).own))),
                  "permitted")),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "denied",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (3, entries)).own))),
                      "permitted")),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "denied",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
                      () => ({
                        tag : "refuse",
                        value : {
                          code : "invalidRequest",
                          carries : ({
                            tag : "none"} as any)}} as any),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_logic.not (rt.isText (rt.field ("agent", input))),
                        () => ({
                          tag : "refuse",
                          value : {
                            code : "invalidRequest",
                            carries : ({
                              tag : "none"} as any)}} as any),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_equality.equal (
                              rt.tagOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (4, entries)).own))),
                              "none"),
                            () => ({
                              tag : "refuse",
                              value : {
                                code : "notKnown",
                                carries : ({
                                  tag : "none"} as any)}} as any),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                                () => $mod_core_lib_logic.ifElse (
                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                                  () => $mod_core_lib_logic.ifElse (
                                    $mod_core_lib_logic.not (rt.isAbsent ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_lists.filter (
                                          (item: any) => $mod_core_lib_logic.and (
                                            $mod_core_lib_logic.and (
                                              $mod_core_lib_equality.equal (rt.tagOf (rt.field ("status", item)), "active"),
                                              rt.same (rt.field ("subjectRef", item), rt.field ("agent", input))),
                                            rt.same (rt.field ("actionScope", item), rt.join ([rt.field ("list id", input), rt.text (":member")]))),
                                          rt.items ($mod_core_lib_optionals.withDefault (
                                            () => rt.nothing,
                                            $mod_core_lib_lists.at (
                                              0,
                                              $mod_core_lib_optionals.withDefault (
                                                () => ({
                                                  own : ([] as any),
                                                  kept : ([] as any)}),
                                                $mod_core_lib_lists.at (7, entries)).own)))))))),
                                    () => $mod_core_lib_logic.ifElse (
                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                      () => $mod_core_lib_logic.ifElse (
                                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 9),
                                        () => $mod_core_lib_logic.ifElse (
                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 10),
                                          () => $mod_core_lib_logic.ifElse (
                                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 11),
                                            () => $mod_core_lib_logic.ifElse (
                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 12),
                                              () => $mod_core_lib_logic.ifElse (
                                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 13),
                                                () => $mod_core_lib_logic.ifElse (
                                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 14),
                                                  () => ({
                                                    tag : "answer",
                                                    value : rt.arm ("ok")} as any),
                                                  () => ({
                                                    tag : "make",
                                                    value : [{
                                                      atom : "list Ordering",
                                                      action : "Place Item",
                                                      args : [rt.field (
                                                        "principalRef",
                                                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                          () => rt.nothing,
                                                          $mod_core_lib_lists.at (
                                                            0,
                                                            $mod_core_lib_optionals.withDefault (
                                                              () => ({
                                                                own : ([] as any),
                                                                kept : ([] as any)}),
                                                              $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                                      answersRefusal : false,
                                                      seam : rt.nothing}]} as any)),
                                                () => ({
                                                  tag : "make",
                                                  value : [{
                                                    atom : "list Ordering",
                                                    action : "Remove Item",
                                                    args : [rt.field ("agent", input), rt.field ("list id", input)],
                                                    answersRefusal : false,
                                                    seam : rt.nothing}]} as any)),
                                              () => ({
                                                tag : "make",
                                                value : $mod_core_lib_lists.map (
                                                  (item: any) => ({
                                                    atom : "Assignment",
                                                    action : "Recall",
                                                    args : [rt.field ("assignmentId", rt.valueOf (rt.field ("p0", item)))],
                                                    answersRefusal : false,
                                                    seam : rt.nothing}),
                                                  $mod_core_lib_lists.filter (
                                                    (item: any) => $mod_core_lib_logic.and (
                                                      $mod_core_lib_logic.and (
                                                        $mod_core_lib_logic.and (
                                                          $mod_core_lib_equality.equal (rt.tagOf (rt.field ("p0", item)), "assignment"),
                                                          rt.same (rt.field ("assigneeRef", rt.valueOf (rt.field ("p0", item))), rt.field ("agent", input))),
                                                        rt.same (rt.field ("listId", rt.field ("p1", item)), rt.field ("list id", input))),
                                                      rt.isBlank (rt.field ("completedAt", rt.field ("p1", item)))),
                                                    $mod_core_lib_lists.zipWith (
                                                      (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                      rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                        () => ({
                                                          own : ([] as any),
                                                          kept : ([] as any)}),
                                                        $mod_core_lib_lists.at (11, entries)).own)),
                                                      rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                        () => ({
                                                          own : ([] as any),
                                                          kept : ([] as any)}),
                                                        $mod_core_lib_lists.at (10, entries)).own)))))} as any)),
                                            () => ({
                                              tag : "make",
                                              value : $mod_core_lib_lists.map (
                                                (item: any) => ({
                                                  atom : "Assignment",
                                                  action : "Active For",
                                                  args : [item],
                                                  answersRefusal : false,
                                                  seam : rt.nothing}),
                                                rt.items ($mod_core_lib_optionals.withDefault (
                                                  () => rt.nothing,
                                                  $mod_core_lib_lists.at (
                                                    0,
                                                    $mod_core_lib_optionals.withDefault (
                                                      () => ({
                                                        own : ([] as any),
                                                        kept : ([] as any)}),
                                                      $mod_core_lib_lists.at (9, entries)).own))))} as any)),
                                          () => ({
                                            tag : "make",
                                            value : $mod_core_lib_lists.map (
                                              (item: any) => ({
                                                atom : "Task",
                                                action : "Read Task",
                                                args : [item],
                                                answersRefusal : false,
                                                seam : rt.nothing}),
                                              rt.items ($mod_core_lib_optionals.withDefault (
                                                () => rt.nothing,
                                                $mod_core_lib_lists.at (
                                                  0,
                                                  $mod_core_lib_optionals.withDefault (
                                                    () => ({
                                                      own : ([] as any),
                                                      kept : ([] as any)}),
                                                    $mod_core_lib_lists.at (9, entries)).own))))} as any)),
                                        () => ({
                                          tag : "make",
                                          value : [{
                                            atom : "task Ordering",
                                            action : "Read Order",
                                            args : [rt.field ("list id", input)],
                                            answersRefusal : false,
                                            seam : rt.nothing}]} as any)),
                                      () => ({
                                        tag : "make",
                                        value : [{
                                          atom : "Permissions",
                                          action : "Revoke",
                                          args : [rt.field (
                                            "grantId",
                                            $mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_lists.filter (
                                                  (item: any) => $mod_core_lib_logic.and (
                                                    $mod_core_lib_logic.and (
                                                      $mod_core_lib_equality.equal (rt.tagOf (rt.field ("status", item)), "active"),
                                                      rt.same (rt.field ("subjectRef", item), rt.field ("agent", input))),
                                                    rt.same (rt.field ("actionScope", item), rt.join ([rt.field ("list id", input), rt.text (":member")]))),
                                                  rt.items ($mod_core_lib_optionals.withDefault (
                                                    () => rt.nothing,
                                                    $mod_core_lib_lists.at (
                                                      0,
                                                      $mod_core_lib_optionals.withDefault (
                                                        () => ({
                                                          own : ([] as any),
                                                          kept : ([] as any)}),
                                                        $mod_core_lib_lists.at (7, entries)).own)))))))],
                                          answersRefusal : false,
                                          seam : rt.nothing}]} as any)),
                                    () => $mod_core_lib_logic.ifElse (
                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                      () => $mod_core_lib_logic.ifElse (
                                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 9),
                                        () => $mod_core_lib_logic.ifElse (
                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 10),
                                          () => $mod_core_lib_logic.ifElse (
                                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 11),
                                            () => $mod_core_lib_logic.ifElse (
                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 12),
                                              () => $mod_core_lib_logic.ifElse (
                                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 13),
                                                () => ({
                                                  tag : "answer",
                                                  value : rt.arm ("ok")} as any),
                                                () => ({
                                                  tag : "make",
                                                  value : [{
                                                    atom : "list Ordering",
                                                    action : "Place Item",
                                                    args : [rt.field (
                                                      "principalRef",
                                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                        () => rt.nothing,
                                                        $mod_core_lib_lists.at (
                                                          0,
                                                          $mod_core_lib_optionals.withDefault (
                                                            () => ({
                                                              own : ([] as any),
                                                              kept : ([] as any)}),
                                                            $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                                    answersRefusal : false,
                                                    seam : rt.nothing}]} as any)),
                                              () => ({
                                                tag : "make",
                                                value : [{
                                                  atom : "list Ordering",
                                                  action : "Remove Item",
                                                  args : [rt.field ("agent", input), rt.field ("list id", input)],
                                                  answersRefusal : false,
                                                  seam : rt.nothing}]} as any)),
                                            () => ({
                                              tag : "make",
                                              value : $mod_core_lib_lists.map (
                                                (item: any) => ({
                                                  atom : "Assignment",
                                                  action : "Recall",
                                                  args : [rt.field ("assignmentId", rt.valueOf (rt.field ("p0", item)))],
                                                  answersRefusal : false,
                                                  seam : rt.nothing}),
                                                $mod_core_lib_lists.filter (
                                                  (item: any) => $mod_core_lib_logic.and (
                                                    $mod_core_lib_logic.and (
                                                      $mod_core_lib_logic.and (
                                                        $mod_core_lib_equality.equal (rt.tagOf (rt.field ("p0", item)), "assignment"),
                                                        rt.same (rt.field ("assigneeRef", rt.valueOf (rt.field ("p0", item))), rt.field ("agent", input))),
                                                      rt.same (rt.field ("listId", rt.field ("p1", item)), rt.field ("list id", input))),
                                                    rt.isBlank (rt.field ("completedAt", rt.field ("p1", item)))),
                                                  $mod_core_lib_lists.zipWith (
                                                    (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                      () => ({
                                                        own : ([] as any),
                                                        kept : ([] as any)}),
                                                      $mod_core_lib_lists.at (10, entries)).own)),
                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                      () => ({
                                                        own : ([] as any),
                                                        kept : ([] as any)}),
                                                      $mod_core_lib_lists.at (9, entries)).own)))))} as any)),
                                          () => ({
                                            tag : "make",
                                            value : $mod_core_lib_lists.map (
                                              (item: any) => ({
                                                atom : "Assignment",
                                                action : "Active For",
                                                args : [item],
                                                answersRefusal : false,
                                                seam : rt.nothing}),
                                              rt.items ($mod_core_lib_optionals.withDefault (
                                                () => rt.nothing,
                                                $mod_core_lib_lists.at (
                                                  0,
                                                  $mod_core_lib_optionals.withDefault (
                                                    () => ({
                                                      own : ([] as any),
                                                      kept : ([] as any)}),
                                                    $mod_core_lib_lists.at (8, entries)).own))))} as any)),
                                        () => ({
                                          tag : "make",
                                          value : $mod_core_lib_lists.map (
                                            (item: any) => ({
                                              atom : "Task",
                                              action : "Read Task",
                                              args : [item],
                                              answersRefusal : false,
                                              seam : rt.nothing}),
                                            rt.items ($mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_optionals.withDefault (
                                                  () => ({
                                                    own : ([] as any),
                                                    kept : ([] as any)}),
                                                  $mod_core_lib_lists.at (8, entries)).own))))} as any)),
                                      () => ({
                                        tag : "make",
                                        value : [{
                                          atom : "task Ordering",
                                          action : "Read Order",
                                          args : [rt.field ("list id", input)],
                                          answersRefusal : false,
                                          seam : rt.nothing}]} as any))),
                                  () => ({
                                    tag : "make",
                                    value : [{
                                      atom : "Permissions",
                                      action : "Read",
                                      args : [rt.filter (
                                        ["subjectRef", "actionScope", "status"],
                                        [rt.field ("agent", input), rt.join ([rt.field ("list id", input), rt.text (":member")]), rt.text ("active")])],
                                      answersRefusal : false,
                                      seam : rt.nothing}]} as any)),
                                () => ({
                                  tag : "make",
                                  value : [{
                                    atom : "Actor Identity",
                                    action : "Read Actor",
                                    args : [rt.field (
                                      "principalRef",
                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (0, entries)).own))))],
                                    answersRefusal : false,
                                    seam : rt.nothing}]} as any)),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "Actor Identity",
                                  action : "Read Actor",
                                  args : [rt.field ("agent", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any))),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "List",
                              action : "Read List",
                              args : [rt.field ("list id", input)],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any))))),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Permissions",
                      action : "Permitted",
                      args : [rt.field (
                        "principalRef",
                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("agent", input), rt.text (":keeper")])],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))),
              () => ({
                tag : "make",
                value : [{
                  atom : "Permissions",
                  action : "Permitted",
                  args : [rt.field (
                    "principalRef",
                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * remove person: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 10); call Actor Identity's Read Actor (Permissions' key need of actor id that pairs grants, Bonds Key 22); call List's Read List (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6); refuse (Bonds Key 24, Execution Contract Refusal 3 (task Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 6)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Permissions's Permitted (the remove person row); refuse (App check 84); call Permissions's Read (the remove person row); call Permissions's Revoke (the remove person row); call task Ordering's Read Order (the remove person row, Bond instance 6); call Task's Read Task (the remove person row); call Assignment's Active For (the remove person row); call Assignment's Recall (the remove person row); call list Ordering's Remove Item (the remove person row, Bond instance 7); call list Ordering's Place Item (the remove person row, Bond instance 7); answer (the remove person row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function removePersonOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (2, entries)).own))),
                  "permitted")),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "denied",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "invalidRequest",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_logic.not (rt.isText (rt.field ("person", input))),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "invalidRequest",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_equality.equal (
                            rt.tagOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (4, entries)).own))),
                            "none"),
                          () => ({
                            tag : "refuse",
                            value : {
                              code : "notKnown",
                              carries : ({
                                tag : "none"} as any)}} as any),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_equality.equal (
                                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (6, entries)).own))),
                                  "permitted"),
                                () => ({
                                  tag : "refuse",
                                  value : {
                                    code : "denied",
                                    carries : ({
                                      tag : "none"} as any)}} as any),
                                () => $mod_core_lib_logic.ifElse (
                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                                  () => $mod_core_lib_logic.ifElse (
                                    $mod_core_lib_logic.not (rt.isAbsent ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_lists.filter (
                                          (item: any) => $mod_core_lib_logic.and (
                                            $mod_core_lib_logic.and (
                                              $mod_core_lib_equality.equal (rt.tagOf (rt.field ("status", item)), "active"),
                                              rt.same (rt.field ("subjectRef", item), rt.field ("person", input))),
                                            rt.same (rt.field ("actionScope", item), rt.join ([rt.field ("list id", input), rt.text (":member")]))),
                                          rt.items ($mod_core_lib_optionals.withDefault (
                                            () => rt.nothing,
                                            $mod_core_lib_lists.at (
                                              0,
                                              $mod_core_lib_optionals.withDefault (
                                                () => ({
                                                  own : ([] as any),
                                                  kept : ([] as any)}),
                                                $mod_core_lib_lists.at (7, entries)).own)))))))),
                                    () => $mod_core_lib_logic.ifElse (
                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                      () => $mod_core_lib_logic.ifElse (
                                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 9),
                                        () => $mod_core_lib_logic.ifElse (
                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 10),
                                          () => $mod_core_lib_logic.ifElse (
                                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 11),
                                            () => $mod_core_lib_logic.ifElse (
                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 12),
                                              () => $mod_core_lib_logic.ifElse (
                                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 13),
                                                () => $mod_core_lib_logic.ifElse (
                                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 14),
                                                  () => ({
                                                    tag : "answer",
                                                    value : rt.arm ("ok")} as any),
                                                  () => ({
                                                    tag : "make",
                                                    value : [{
                                                      atom : "list Ordering",
                                                      action : "Place Item",
                                                      args : [rt.field (
                                                        "principalRef",
                                                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                          () => rt.nothing,
                                                          $mod_core_lib_lists.at (
                                                            0,
                                                            $mod_core_lib_optionals.withDefault (
                                                              () => ({
                                                                own : ([] as any),
                                                                kept : ([] as any)}),
                                                              $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                                      answersRefusal : false,
                                                      seam : rt.nothing}]} as any)),
                                                () => ({
                                                  tag : "make",
                                                  value : [{
                                                    atom : "list Ordering",
                                                    action : "Remove Item",
                                                    args : [rt.field ("person", input), rt.field ("list id", input)],
                                                    answersRefusal : false,
                                                    seam : rt.nothing}]} as any)),
                                              () => ({
                                                tag : "make",
                                                value : $mod_core_lib_lists.map (
                                                  (item: any) => ({
                                                    atom : "Assignment",
                                                    action : "Recall",
                                                    args : [rt.field ("assignmentId", rt.valueOf (rt.field ("p0", item)))],
                                                    answersRefusal : false,
                                                    seam : rt.nothing}),
                                                  $mod_core_lib_lists.filter (
                                                    (item: any) => $mod_core_lib_logic.and (
                                                      $mod_core_lib_logic.and (
                                                        $mod_core_lib_logic.and (
                                                          $mod_core_lib_equality.equal (rt.tagOf (rt.field ("p0", item)), "assignment"),
                                                          rt.same (rt.field ("assigneeRef", rt.valueOf (rt.field ("p0", item))), rt.field ("person", input))),
                                                        rt.same (rt.field ("listId", rt.field ("p1", item)), rt.field ("list id", input))),
                                                      rt.isBlank (rt.field ("completedAt", rt.field ("p1", item)))),
                                                    $mod_core_lib_lists.zipWith (
                                                      (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                      rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                        () => ({
                                                          own : ([] as any),
                                                          kept : ([] as any)}),
                                                        $mod_core_lib_lists.at (11, entries)).own)),
                                                      rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                        () => ({
                                                          own : ([] as any),
                                                          kept : ([] as any)}),
                                                        $mod_core_lib_lists.at (10, entries)).own)))))} as any)),
                                            () => ({
                                              tag : "make",
                                              value : $mod_core_lib_lists.map (
                                                (item: any) => ({
                                                  atom : "Assignment",
                                                  action : "Active For",
                                                  args : [item],
                                                  answersRefusal : false,
                                                  seam : rt.nothing}),
                                                rt.items ($mod_core_lib_optionals.withDefault (
                                                  () => rt.nothing,
                                                  $mod_core_lib_lists.at (
                                                    0,
                                                    $mod_core_lib_optionals.withDefault (
                                                      () => ({
                                                        own : ([] as any),
                                                        kept : ([] as any)}),
                                                      $mod_core_lib_lists.at (9, entries)).own))))} as any)),
                                          () => ({
                                            tag : "make",
                                            value : $mod_core_lib_lists.map (
                                              (item: any) => ({
                                                atom : "Task",
                                                action : "Read Task",
                                                args : [item],
                                                answersRefusal : false,
                                                seam : rt.nothing}),
                                              rt.items ($mod_core_lib_optionals.withDefault (
                                                () => rt.nothing,
                                                $mod_core_lib_lists.at (
                                                  0,
                                                  $mod_core_lib_optionals.withDefault (
                                                    () => ({
                                                      own : ([] as any),
                                                      kept : ([] as any)}),
                                                    $mod_core_lib_lists.at (9, entries)).own))))} as any)),
                                        () => ({
                                          tag : "make",
                                          value : [{
                                            atom : "task Ordering",
                                            action : "Read Order",
                                            args : [rt.field ("list id", input)],
                                            answersRefusal : false,
                                            seam : rt.nothing}]} as any)),
                                      () => ({
                                        tag : "make",
                                        value : [{
                                          atom : "Permissions",
                                          action : "Revoke",
                                          args : [rt.field (
                                            "grantId",
                                            $mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_lists.filter (
                                                  (item: any) => $mod_core_lib_logic.and (
                                                    $mod_core_lib_logic.and (
                                                      $mod_core_lib_equality.equal (rt.tagOf (rt.field ("status", item)), "active"),
                                                      rt.same (rt.field ("subjectRef", item), rt.field ("person", input))),
                                                    rt.same (rt.field ("actionScope", item), rt.join ([rt.field ("list id", input), rt.text (":member")]))),
                                                  rt.items ($mod_core_lib_optionals.withDefault (
                                                    () => rt.nothing,
                                                    $mod_core_lib_lists.at (
                                                      0,
                                                      $mod_core_lib_optionals.withDefault (
                                                        () => ({
                                                          own : ([] as any),
                                                          kept : ([] as any)}),
                                                        $mod_core_lib_lists.at (7, entries)).own)))))))],
                                          answersRefusal : false,
                                          seam : rt.nothing}]} as any)),
                                    () => $mod_core_lib_logic.ifElse (
                                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 8),
                                      () => $mod_core_lib_logic.ifElse (
                                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 9),
                                        () => $mod_core_lib_logic.ifElse (
                                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 10),
                                          () => $mod_core_lib_logic.ifElse (
                                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 11),
                                            () => $mod_core_lib_logic.ifElse (
                                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 12),
                                              () => $mod_core_lib_logic.ifElse (
                                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 13),
                                                () => ({
                                                  tag : "answer",
                                                  value : rt.arm ("ok")} as any),
                                                () => ({
                                                  tag : "make",
                                                  value : [{
                                                    atom : "list Ordering",
                                                    action : "Place Item",
                                                    args : [rt.field (
                                                      "principalRef",
                                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                                        () => rt.nothing,
                                                        $mod_core_lib_lists.at (
                                                          0,
                                                          $mod_core_lib_optionals.withDefault (
                                                            () => ({
                                                              own : ([] as any),
                                                              kept : ([] as any)}),
                                                            $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                                    answersRefusal : false,
                                                    seam : rt.nothing}]} as any)),
                                              () => ({
                                                tag : "make",
                                                value : [{
                                                  atom : "list Ordering",
                                                  action : "Remove Item",
                                                  args : [rt.field ("person", input), rt.field ("list id", input)],
                                                  answersRefusal : false,
                                                  seam : rt.nothing}]} as any)),
                                            () => ({
                                              tag : "make",
                                              value : $mod_core_lib_lists.map (
                                                (item: any) => ({
                                                  atom : "Assignment",
                                                  action : "Recall",
                                                  args : [rt.field ("assignmentId", rt.valueOf (rt.field ("p0", item)))],
                                                  answersRefusal : false,
                                                  seam : rt.nothing}),
                                                $mod_core_lib_lists.filter (
                                                  (item: any) => $mod_core_lib_logic.and (
                                                    $mod_core_lib_logic.and (
                                                      $mod_core_lib_logic.and (
                                                        $mod_core_lib_equality.equal (rt.tagOf (rt.field ("p0", item)), "assignment"),
                                                        rt.same (rt.field ("assigneeRef", rt.valueOf (rt.field ("p0", item))), rt.field ("person", input))),
                                                      rt.same (rt.field ("listId", rt.field ("p1", item)), rt.field ("list id", input))),
                                                    rt.isBlank (rt.field ("completedAt", rt.field ("p1", item)))),
                                                  $mod_core_lib_lists.zipWith (
                                                    (a: any, b: any) => rt.record (["p0", "p1"], [a, b]),
                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                      () => ({
                                                        own : ([] as any),
                                                        kept : ([] as any)}),
                                                      $mod_core_lib_lists.at (10, entries)).own)),
                                                    rt.items (rt.listOf ($mod_core_lib_optionals.withDefault (
                                                      () => ({
                                                        own : ([] as any),
                                                        kept : ([] as any)}),
                                                      $mod_core_lib_lists.at (9, entries)).own)))))} as any)),
                                          () => ({
                                            tag : "make",
                                            value : $mod_core_lib_lists.map (
                                              (item: any) => ({
                                                atom : "Assignment",
                                                action : "Active For",
                                                args : [item],
                                                answersRefusal : false,
                                                seam : rt.nothing}),
                                              rt.items ($mod_core_lib_optionals.withDefault (
                                                () => rt.nothing,
                                                $mod_core_lib_lists.at (
                                                  0,
                                                  $mod_core_lib_optionals.withDefault (
                                                    () => ({
                                                      own : ([] as any),
                                                      kept : ([] as any)}),
                                                    $mod_core_lib_lists.at (8, entries)).own))))} as any)),
                                        () => ({
                                          tag : "make",
                                          value : $mod_core_lib_lists.map (
                                            (item: any) => ({
                                              atom : "Task",
                                              action : "Read Task",
                                              args : [item],
                                              answersRefusal : false,
                                              seam : rt.nothing}),
                                            rt.items ($mod_core_lib_optionals.withDefault (
                                              () => rt.nothing,
                                              $mod_core_lib_lists.at (
                                                0,
                                                $mod_core_lib_optionals.withDefault (
                                                  () => ({
                                                    own : ([] as any),
                                                    kept : ([] as any)}),
                                                  $mod_core_lib_lists.at (8, entries)).own))))} as any)),
                                      () => ({
                                        tag : "make",
                                        value : [{
                                          atom : "task Ordering",
                                          action : "Read Order",
                                          args : [rt.field ("list id", input)],
                                          answersRefusal : false,
                                          seam : rt.nothing}]} as any))),
                                  () => ({
                                    tag : "make",
                                    value : [{
                                      atom : "Permissions",
                                      action : "Read",
                                      args : [rt.filter (
                                        ["subjectRef", "actionScope", "status"],
                                        [rt.field ("person", input), rt.join ([rt.field ("list id", input), rt.text (":member")]), rt.text ("active")])],
                                      answersRefusal : false,
                                      seam : rt.nothing}]} as any))),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "Permissions",
                                  action : "Permitted",
                                  args : [rt.field ("person", input), rt.join ([rt.field ("list id", input), rt.text (":author")])],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Actor Identity",
                                action : "Read Actor",
                                args : [rt.field (
                                  "principalRef",
                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (0, entries)).own))))],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any))),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "List",
                            action : "Read List",
                            args : [rt.field ("list id", input)],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Actor Identity",
                          action : "Read Actor",
                          args : [rt.field ("person", input)],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any))))),
              () => ({
                tag : "make",
                value : [{
                  atom : "Permissions",
                  action : "Permitted",
                  args : [rt.field (
                    "principalRef",
                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * rename list: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 10); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call List's Read List (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7); refuse (Bonds Key 24, Execution Contract Refusal 3 (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7)); call List's Rename List (the rename list row); call list Ordering's Place Item (the rename list row, Bond instance 7); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function renameListOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("name", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidRequest",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_equality.equal (
                        rt.tagOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (3, entries)).own))),
                        "none"),
                      () => ({
                        tag : "refuse",
                        value : {
                          code : "notKnown",
                          carries : ({
                            tag : "none"} as any)}} as any),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                          () => ({
                            tag : "answer",
                            value : $mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (4, entries)).own))} as any),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "list Ordering",
                              action : "Place Item",
                              args : [rt.field (
                                "principalRef",
                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any)),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "List",
                            action : "Rename List",
                            args : [rt.field ("list id", input), rt.field ("name", input)],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any))),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "List",
                        action : "Read List",
                        args : [rt.field ("list id", input)],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Actor Identity",
                      action : "Read Actor",
                      args : [rt.field (
                        "principalRef",
                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (0, entries)).own))))],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * reopen task: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 9); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Task's Read (the reopen task row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Task's Reopen (the reopen task row); call list Ordering's Place Item (the reopen task row, Bond instance 7); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function reopenTaskOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "notKnown",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (2, entries)).own))),
                      "none"),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "notKnown",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                        () => $mod_core_lib_logic.ifElse (
                          rt.isAbsent (rt.find (
                            "taskId",
                            $mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (4, entries)).own)),
                            rt.field ("task id", input))),
                          () => ({
                            tag : "refuse",
                            value : {
                              code : "notKnown",
                              carries : ({
                                tag : "none"} as any)}} as any),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                              () => ({
                                tag : "answer",
                                value : $mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (5, entries)).own))} as any),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "list Ordering",
                                  action : "Place Item",
                                  args : [rt.field (
                                    "principalRef",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Task",
                                action : "Reopen",
                                args : [rt.field ("task id", input)],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any))),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Task",
                            action : "Read",
                            args : [rt.field ("list id", input), rt.seconds (604800)],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Actor Identity",
                          action : "Read Actor",
                          args : [rt.field (
                            "principalRef",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (0, entries)).own))))],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any))),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "List",
                      action : "Read List",
                      args : [rt.field ("list id", input)],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":member")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * replace reaction: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 9); refuse (App answer 9); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Task's Read (the replace reaction row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Reaction's Clear (the replace reaction row, Bond instance 10); call Reaction's React (the replace reaction row, Bond instance 10); call list Ordering's Place Item (the replace reaction row, Bond instance 7); answer (the replace reaction row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function replaceReactionOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidItemReference",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.not (rt.isText (rt.field ("reaction name", input))),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "invalidReactionName",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_equality.equal (
                        rt.tagOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (2, entries)).own))),
                        "none"),
                      () => ({
                        tag : "refuse",
                        value : {
                          code : "notKnown",
                          carries : ({
                            tag : "none"} as any)}} as any),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                          () => $mod_core_lib_logic.ifElse (
                            rt.isAbsent (rt.find (
                              "taskId",
                              $mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (4, entries)).own)),
                              rt.field ("task id", input))),
                            () => ({
                              tag : "refuse",
                              value : {
                                code : "notKnown",
                                carries : ({
                                  tag : "none"} as any)}} as any),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                                () => $mod_core_lib_logic.ifElse (
                                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 7),
                                  () => ({
                                    tag : "answer",
                                    value : $mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (6, entries)).own))} as any),
                                  () => ({
                                    tag : "make",
                                    value : [{
                                      atom : "list Ordering",
                                      action : "Place Item",
                                      args : [rt.field (
                                        "principalRef",
                                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                                          () => rt.nothing,
                                          $mod_core_lib_lists.at (
                                            0,
                                            $mod_core_lib_optionals.withDefault (
                                              () => ({
                                                own : ([] as any),
                                                kept : ([] as any)}),
                                              $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                      answersRefusal : false,
                                      seam : rt.nothing}]} as any)),
                                () => ({
                                  tag : "make",
                                  value : [{
                                    atom : "Reaction",
                                    action : "React",
                                    args : [rt.field (
                                      "principalRef",
                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("task id", input), rt.field ("reaction name", input)],
                                    answersRefusal : false,
                                    seam : rt.nothing}]} as any)),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "Reaction",
                                  action : "Clear",
                                  args : [rt.field ("task id", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any))),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Task",
                              action : "Read",
                              args : [rt.field ("list id", input), rt.seconds (604800)],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any)),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Actor Identity",
                            action : "Read Actor",
                            args : [rt.field (
                              "principalRef",
                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (0, entries)).own))))],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any))),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "List",
                        action : "Read List",
                        args : [rt.field ("list id", input)],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * request reset: refuse (App answer 10); refuse (App answer 38); refuse (App answer 31); call Profile's Find By Email (the request reset row); call Capability's Revoke Capabilities For Scope (the request reset row); call Capability's Allocate (the request reset row); call Notification's Create (the request reset row); answer (the request reset row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function requestResetOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.not (rt.isText (rt.field ("email", input))),
    () => ({
      tag : "refuse",
      value : {
        code : "invalidRequest",
        carries : ({
          tag : "none"} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.longerThan (rt.normalizedEmail (rt.field ("email", input)), 254),
      () => ({
        tag : "refuse",
        value : {
          code : "invalidRequest",
          carries : ({
            tag : "none"} as any)}} as any),
      () => $mod_core_lib_logic.ifElse (
        rt.same (rt.domainOf (rt.normalizedEmail (rt.field ("email", input))), rt.text ("agent.invalid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalidEmail",
            carries : ({
              tag : "none"} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own))),
              "found"),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_equality.equal (
                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (0, entries)).own))),
                  "found"),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (0, entries)).own))),
                      "found"),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                      () => ({
                        tag : "answer",
                        value : rt.arm ("ok")} as any),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Notification",
                          action : "Create",
                          args : [rt.field (
                            "actorId",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (0, entries)).own)))), rt.text ("reset link")],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any)),
                    () => ({
                      tag : "answer",
                      value : rt.arm ("ok")} as any)),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Capability",
                      action : "Allocate",
                      args : [rt.field (
                        "actorId",
                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (0, entries)).own)))), rt.text ("reset link"), rt.nothing, rt.wholeSeconds (3600)],
                      answersRefusal : false,
                      seam : rt.record (
                        ["allocatedCapabilityToken"],
                        [rt.join ([rt.field ("link token", injected), rt.text ("\n"), rt.normalizedEmail (rt.field ("email", input))])])}]} as any)),
                () => ({
                  tag : "answer",
                  value : rt.arm ("ok")} as any)),
              () => ({
                tag : "make",
                value : [{
                  atom : "Capability",
                  action : "Revoke Capabilities For Scope",
                  args : [rt.field (
                    "actorId",
                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own)))), rt.text ("reset link"), rt.text ("shared todo"), rt.text ("replaced")],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any)),
            () => ({
              tag : "answer",
              value : rt.arm ("ok")} as any)),
          () => ({
            tag : "make",
            value : [{
              atom : "Profile",
              action : "Find By Email",
              args : [rt.field ("email", input)],
              answersRefusal : false,
              seam : rt.nothing}]} as any)))));
}

/**
 * request sign up: refuse (App answer 10); refuse (App answer 8); refuse (App answer 31); call Profile's Find By Email (the request sign up row); call Actor Identity's Mint Actor Id (the request sign up row); call Capability's Allocate (the request sign up row); call Notification's Create (the request sign up row); answer (the request sign up row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function requestSignUpOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.not (rt.isText (rt.field ("email", input))),
    () => ({
      tag : "refuse",
      value : {
        code : "invalidRequest",
        carries : ({
          tag : "none"} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.or (
        $mod_core_lib_logic.or (
          rt.isBlank (rt.normalizedEmail (rt.field ("email", input))),
          $mod_core_lib_logic.not (rt.inValidEmails (rt.normalizedEmail (rt.field ("email", input))))),
        rt.longerThan (rt.normalizedEmail (rt.field ("email", input)), 254)),
      () => ({
        tag : "refuse",
        value : {
          code : "invalidEmail",
          carries : ({
            tag : "none"} as any)}} as any),
      () => $mod_core_lib_logic.ifElse (
        rt.same (rt.domainOf (rt.normalizedEmail (rt.field ("email", input))), rt.text ("agent.invalid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalidEmail",
            carries : ({
              tag : "none"} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own))),
              "none"),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_equality.equal (
                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (0, entries)).own))),
                  "none"),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (0, entries)).own))),
                      "none"),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                      () => ({
                        tag : "answer",
                        value : rt.arm ("ok")} as any),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Notification",
                          action : "Create",
                          args : [$mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (1, entries)).own)), rt.text ("sign-up link")],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any)),
                    () => ({
                      tag : "answer",
                      value : rt.arm ("ok")} as any)),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Capability",
                      action : "Allocate",
                      args : [$mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (1, entries)).own)), rt.text ("sign-up link"), rt.nothing, rt.wholeSeconds (604800)],
                      answersRefusal : false,
                      seam : rt.record (
                        ["allocatedCapabilityToken"],
                        [rt.join ([rt.field ("link token", injected), rt.text ("\n"), rt.normalizedEmail (rt.field ("email", input))])])}]} as any)),
                () => ({
                  tag : "answer",
                  value : rt.arm ("ok")} as any)),
              () => ({
                tag : "make",
                value : [{
                  atom : "Actor Identity",
                  action : "Mint Actor Id",
                  args : [rt.nothing],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any)),
            () => ({
              tag : "answer",
              value : rt.arm ("ok")} as any)),
          () => ({
            tag : "make",
            value : [{
              atom : "Profile",
              action : "Find By Email",
              args : [rt.field ("email", input)],
              answersRefusal : false,
              seam : rt.nothing}]} as any)))));
}

/**
 * restore task: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 9); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call List's Read List (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7); refuse (Bonds Key 24, Execution Contract Refusal 3 (list Ordering's key need of item that pairs entries, Bonds Key 22, Bond instance 7)); call Task's Read Task (Bonds Key 33, Key 22); refuse (Bonds Key 33, Key 34); call Task's Restore (the restore task row); call list Ordering's Place Item (the restore task row, Bond instance 7); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function restoreTaskOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "notKnown",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_equality.equal (
                        rt.tagOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (3, entries)).own))),
                        "none"),
                      () => ({
                        tag : "refuse",
                        value : {
                          code : "notKnown",
                          carries : ({
                            tag : "none"} as any)}} as any),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_logic.not (rt.same (
                            rt.field (
                              "listId",
                              $mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (4, entries)).own))),
                            rt.field ("list id", input))),
                          () => ({
                            tag : "refuse",
                            value : {
                              code : "notKnown",
                              carries : ({
                                tag : "none"} as any)}} as any),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                              () => ({
                                tag : "answer",
                                value : $mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (5, entries)).own))} as any),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "list Ordering",
                                  action : "Place Item",
                                  args : [rt.field (
                                    "principalRef",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Task",
                                action : "Restore",
                                args : [rt.field ("task id", input)],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any))),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Task",
                            action : "Read Task",
                            args : [rt.field ("task id", input)],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any))),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "List",
                        action : "Read List",
                        args : [rt.field ("list id", input)],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Actor Identity",
                      action : "Read Actor",
                      args : [rt.field (
                        "principalRef",
                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (0, entries)).own))))],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":member")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * revoke agent key: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); call Credential's Read (the revoke agent key row); call Credential's Revoke (the revoke agent key row); answer (the revoke agent key row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function revokeAgentKeyOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (2, entries)).own))),
                  "permitted")),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "denied",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.not (rt.isText (rt.field ("agent", input))),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "invalidRequest",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                      () => ({
                        tag : "answer",
                        value : rt.arm ("ok")} as any),
                      () => ({
                        tag : "make",
                        value : $mod_core_lib_lists.map (
                          (item: any) => ({
                            atom : "Credential",
                            action : "Revoke",
                            args : [rt.field ("credentialId", item), rt.field (
                              "principalRef",
                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (0, entries)).own)))), rt.text ("key revoked")],
                            answersRefusal : false,
                            seam : rt.nothing}),
                          $mod_core_lib_lists.filter (
                            (item: any) => $mod_core_lib_equality.equal (rt.tagOf (rt.field ("effectiveStatus", item)), "active"),
                            rt.items ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (3, entries)).own)))))} as any)),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "Credential",
                        action : "Read",
                        args : [rt.filter (["principalRef", "credentialType"], [rt.field ("agent", input), rt.text ("agent key")])],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)))),
              () => ({
                tag : "make",
                value : [{
                  atom : "Permissions",
                  action : "Permitted",
                  args : [rt.field (
                    "principalRef",
                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("agent", input), rt.text (":keeper")])],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * set due date: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 9); refuse (App answer 9); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Task's Read Active (the set due date row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Due Date's Set (the set due date row, Bond instance 9); call list Ordering's Place Item (the set due date row, Bond instance 7); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function setDueDateOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidItemReference",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.not (rt.isText (rt.field ("due day", input))),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "invalidDate",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_equality.equal (
                        rt.tagOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (2, entries)).own))),
                        "none"),
                      () => ({
                        tag : "refuse",
                        value : {
                          code : "notKnown",
                          carries : ({
                            tag : "none"} as any)}} as any),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                          () => $mod_core_lib_logic.ifElse (
                            rt.isAbsent (rt.find (
                              "taskId",
                              $mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (4, entries)).own)),
                              rt.field ("task id", input))),
                            () => ({
                              tag : "refuse",
                              value : {
                                code : "notKnown",
                                carries : ({
                                  tag : "none"} as any)}} as any),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                                () => ({
                                  tag : "answer",
                                  value : $mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (5, entries)).own))} as any),
                                () => ({
                                  tag : "make",
                                  value : [{
                                    atom : "list Ordering",
                                    action : "Place Item",
                                    args : [rt.field (
                                      "principalRef",
                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                    answersRefusal : false,
                                    seam : rt.nothing}]} as any)),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "Due Date",
                                  action : "Set",
                                  args : [rt.field ("task id", input), rt.field ("due day", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any))),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Task",
                              action : "Read Active",
                              args : [rt.field ("list id", input)],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any)),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Actor Identity",
                            action : "Read Actor",
                            args : [rt.field (
                              "principalRef",
                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (0, entries)).own))))],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any))),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "List",
                        action : "Read List",
                        args : [rt.field ("list id", input)],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * set my place: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); refuse (App answer 9); refuse (App answer 9); call Calendar Time's Change (the set my place row); refuse (the set my place row, Execution Contract Partial failure 1); call Calendar Time's Open (the set my place row); answer (the set my place row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function setMyPlaceOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("time zone", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "unknownTimeZone",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("week start", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidWeekStart",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_logic.and (
                      $mod_core_lib_equality.equal (
                        rt.tagOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (2, entries)).own))),
                        "refused"),
                      $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                        rt.tagOf (rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (2, entries)).own)))),
                        "notKnown"))),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : rt.tagOf (rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (2, entries)).own)))),
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_logic.and (
                        $mod_core_lib_equality.equal (
                          rt.tagOf ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (2, entries)).own))),
                          "refused"),
                        $mod_core_lib_equality.equal (
                          rt.tagOf (rt.valueOf ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (2, entries)).own)))),
                          "notKnown")),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                        () => ({
                          tag : "answer",
                          value : rt.arm ("ok")} as any),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Calendar Time",
                            action : "Open",
                            args : [rt.field ("time zone", input), rt.field ("week start", input)],
                            answersRefusal : false,
                            seam : rt.record (
                              ["allocatedPlaceId"],
                              [rt.field (
                                "principalRef",
                                rt.valueOf ($mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (0, entries)).own))))])}]} as any)),
                      () => ({
                        tag : "answer",
                        value : rt.arm ("ok")} as any))),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Calendar Time",
                      action : "Change",
                      args : [rt.field (
                        "principalRef",
                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("time zone", input), rt.field ("week start", input)],
                      answersRefusal : true,
                      seam : rt.nothing}]} as any))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * set reaction: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 9); refuse (App answer 9); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Task's Read (the set reaction row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Reaction's React (the set reaction row, Bond instance 10); call list Ordering's Place Item (the set reaction row, Bond instance 7); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function setReactionOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidItemReference",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.not (rt.isText (rt.field ("reaction name", input))),
                  () => ({
                    tag : "refuse",
                    value : {
                      code : "invalidReactionName",
                      carries : ({
                        tag : "none"} as any)}} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_equality.equal (
                        rt.tagOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (2, entries)).own))),
                        "none"),
                      () => ({
                        tag : "refuse",
                        value : {
                          code : "notKnown",
                          carries : ({
                            tag : "none"} as any)}} as any),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                          () => $mod_core_lib_logic.ifElse (
                            rt.isAbsent (rt.find (
                              "taskId",
                              $mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (4, entries)).own)),
                              rt.field ("task id", input))),
                            () => ({
                              tag : "refuse",
                              value : {
                                code : "notKnown",
                                carries : ({
                                  tag : "none"} as any)}} as any),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                                () => ({
                                  tag : "answer",
                                  value : $mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (5, entries)).own))} as any),
                                () => ({
                                  tag : "make",
                                  value : [{
                                    atom : "list Ordering",
                                    action : "Place Item",
                                    args : [rt.field (
                                      "principalRef",
                                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                                        () => rt.nothing,
                                        $mod_core_lib_lists.at (
                                          0,
                                          $mod_core_lib_optionals.withDefault (
                                            () => ({
                                              own : ([] as any),
                                              kept : ([] as any)}),
                                            $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                    answersRefusal : false,
                                    seam : rt.nothing}]} as any)),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "Reaction",
                                  action : "React",
                                  args : [rt.field (
                                    "principalRef",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("task id", input), rt.field ("reaction name", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any))),
                          () => ({
                            tag : "make",
                            value : [{
                              atom : "Task",
                              action : "Read",
                              args : [rt.field ("list id", input), rt.seconds (604800)],
                              answersRefusal : false,
                              seam : rt.nothing}]} as any)),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Actor Identity",
                            action : "Read Actor",
                            args : [rt.field (
                              "principalRef",
                              rt.valueOf ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (0, entries)).own))))],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any))),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "List",
                        action : "Read List",
                        args : [rt.field ("list id", input)],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":member")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * set user name: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); refuse (App answer 10); call Actor Identity's Read Actor (Profile's key need of actor id that pairs profiles, Bonds Key 22); call Profile's Set User Name (the set user name row); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function setUserNameOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("user name", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                  () => ({
                    tag : "answer",
                    value : $mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (3, entries)).own))} as any),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Profile",
                      action : "Set User Name",
                      args : [rt.field (
                        "principalRef",
                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("user name", input)],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any)),
                () => ({
                  tag : "make",
                  value : [{
                    atom : "Actor Identity",
                    action : "Read Actor",
                    args : [rt.field (
                      "principalRef",
                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (0, entries)).own))))],
                    answersRefusal : false,
                    seam : rt.nothing}]} as any)))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * sign in: refuse (App answer 10); refuse (App answer 10); refuse (App answer 38); call Profile's Find By Email (the sign in row); refuse (App answer 2); call Credential's Verify (the sign in row); refuse (App answer 2); followed Session's Issue (Session's follow-up need of Issue, Bonds Follow-up 1); answer (the sign in row), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function signInOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.not (rt.isText (rt.field ("email", input))),
    () => ({
      tag : "refuse",
      value : {
        code : "invalidRequest",
        carries : ({
          tag : "none"} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.not (rt.isText (rt.field ("password", input))),
      () => ({
        tag : "refuse",
        value : {
          code : "invalidRequest",
          carries : ({
            tag : "none"} as any)}} as any),
      () => $mod_core_lib_logic.ifElse (
        rt.longerThan (rt.normalizedEmail (rt.field ("email", input)), 254),
        () => ({
          tag : "refuse",
          value : {
            code : "invalidRequest",
            carries : ({
              tag : "none"} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own))),
              "none"),
            () => ({
              tag : "refuse",
              value : {
                code : "failedVerification",
                carries : ({
                  tag : "given",
                  value : rt.arm ("materialMismatch")} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_equality.equal (
                  rt.tagOf ($mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (1, entries)).own))),
                  "failedVerification"),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "failedVerification",
                    carries : ({
                      tag : "given",
                      value : rt.arm ("materialMismatch")} as any)}} as any),
                () => ({
                  tag : "answer",
                  value : $mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (1, entries)).kept))} as any)),
              () => ({
                tag : "make",
                value : [{
                  atom : "Credential",
                  action : "Verify",
                  args : [rt.text ("password"), rt.field (
                    "actorId",
                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("password", input)],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any))),
          () => ({
            tag : "make",
            value : [{
              atom : "Profile",
              action : "Find By Email",
              args : [rt.field ("email", input)],
              answersRefusal : false,
              seam : rt.nothing}]} as any)))));
}

/**
 * sign out: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); call Session's Revoke (the sign out row); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function signOutOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
              () => ({
                tag : "answer",
                value : $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (2, entries)).own))} as any),
              () => ({
                tag : "make",
                value : [{
                  atom : "Session",
                  action : "Revoke",
                  args : [session, rt.field (
                    "principalRef",
                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own)))), rt.text ("signed out")],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * take: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 10); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (Assignment's key need of actor id that pairs assignees, Bonds Key 22); call Task's Read Active (the take row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Assignment's Assign (the take row, Bond instance 11); call list Ordering's Place Item (the take row, Bond instance 7); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function takeOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidRequest",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (2, entries)).own))),
                      "none"),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "notKnown",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                        () => $mod_core_lib_logic.ifElse (
                          rt.isAbsent (rt.find (
                            "taskId",
                            $mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (4, entries)).own)),
                            rt.field ("task id", input))),
                          () => ({
                            tag : "refuse",
                            value : {
                              code : "notKnown",
                              carries : ({
                                tag : "none"} as any)}} as any),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                              () => ({
                                tag : "answer",
                                value : $mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (5, entries)).own))} as any),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "list Ordering",
                                  action : "Place Item",
                                  args : [rt.field (
                                    "principalRef",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Assignment",
                                action : "Assign",
                                args : [rt.field ("task id", input), rt.field (
                                  "principalRef",
                                  rt.valueOf ($mod_core_lib_optionals.withDefault (
                                    () => rt.nothing,
                                    $mod_core_lib_lists.at (
                                      0,
                                      $mod_core_lib_optionals.withDefault (
                                        () => ({
                                          own : ([] as any),
                                          kept : ([] as any)}),
                                        $mod_core_lib_lists.at (0, entries)).own))))],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any))),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Task",
                            action : "Read Active",
                            args : [rt.field ("list id", input)],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Actor Identity",
                          action : "Read Actor",
                          args : [rt.field (
                            "principalRef",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (0, entries)).own))))],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any))),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "List",
                      action : "Read List",
                      args : [rt.field ("list id", input)],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":member")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * unassign: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Permissions's Permitted (Term need permission); refuse (Term need permission, App answer 33); refuse (App answer 10); refuse (App answer 10); call List's Read List (Task's key need of list id that pairs tasks, Bonds Key 22); refuse (Bonds Key 24, Execution Contract Refusal 3 (Task's key need of list id that pairs tasks, Bonds Key 22)); call Actor Identity's Read Actor (list Ordering's key need of opaque that pairs sequences, Bonds Key 22, Bond instance 8); call Task's Read Active (the unassign row); refuse (App check 1, Bonds Key 24 (the Actions section)); call Assignment's Recall For Task (the unassign row, Bond instance 11); call list Ordering's Place Item (the unassign row, Bond instance 7); answer (App answer 3), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function unassignOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
              rt.tagOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (1, entries)).own))),
              "permitted")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.isText (rt.field ("list id", input))),
              () => ({
                tag : "refuse",
                value : {
                  code : "invalidRequest",
                  carries : ({
                    tag : "none"} as any)}} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.not (rt.isText (rt.field ("task id", input))),
                () => ({
                  tag : "refuse",
                  value : {
                    code : "invalidRequest",
                    carries : ({
                      tag : "none"} as any)}} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (2, entries)).own))),
                      "none"),
                    () => ({
                      tag : "refuse",
                      value : {
                        code : "notKnown",
                        carries : ({
                          tag : "none"} as any)}} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                        () => $mod_core_lib_logic.ifElse (
                          rt.isAbsent (rt.find (
                            "taskId",
                            $mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (4, entries)).own)),
                            rt.field ("task id", input))),
                          () => ({
                            tag : "refuse",
                            value : {
                              code : "notKnown",
                              carries : ({
                                tag : "none"} as any)}} as any),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 5),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 6),
                              () => ({
                                tag : "answer",
                                value : $mod_core_lib_optionals.withDefault (
                                  () => rt.nothing,
                                  $mod_core_lib_lists.at (
                                    0,
                                    $mod_core_lib_optionals.withDefault (
                                      () => ({
                                        own : ([] as any),
                                        kept : ([] as any)}),
                                      $mod_core_lib_lists.at (5, entries)).own))} as any),
                              () => ({
                                tag : "make",
                                value : [{
                                  atom : "list Ordering",
                                  action : "Place Item",
                                  args : [rt.field (
                                    "principalRef",
                                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                                      () => rt.nothing,
                                      $mod_core_lib_lists.at (
                                        0,
                                        $mod_core_lib_optionals.withDefault (
                                          () => ({
                                            own : ([] as any),
                                            kept : ([] as any)}),
                                          $mod_core_lib_lists.at (0, entries)).own)))), rt.field ("list id", input)],
                                  answersRefusal : false,
                                  seam : rt.nothing}]} as any)),
                            () => ({
                              tag : "make",
                              value : [{
                                atom : "Assignment",
                                action : "Recall For Task",
                                args : [rt.field ("task id", input)],
                                answersRefusal : false,
                                seam : rt.nothing}]} as any))),
                        () => ({
                          tag : "make",
                          value : [{
                            atom : "Task",
                            action : "Read Active",
                            args : [rt.field ("list id", input)],
                            answersRefusal : false,
                            seam : rt.nothing}]} as any)),
                      () => ({
                        tag : "make",
                        value : [{
                          atom : "Actor Identity",
                          action : "Read Actor",
                          args : [rt.field (
                            "principalRef",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (0, entries)).own))))],
                          answersRefusal : false,
                          seam : rt.nothing}]} as any))),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "List",
                      action : "Read List",
                      args : [rt.field ("list id", input)],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))))),
          () => ({
            tag : "make",
            value : [{
              atom : "Permissions",
              action : "Permitted",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own)))), rt.join ([rt.field ("list id", input), rt.text (":author")])],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * who am I: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 43); refuse (App check 43); call Actor Identity's Read Actor (Profile's key need of actor id that pairs profiles, Bonds Key 22); call Profile's Read Profile (the who am I row); answer if (the who am I row, Term shown name); answer (the who am I row, Term shown name), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function whoAmIOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("ai")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_equality.equal (
                    rt.tagOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (3, entries)).own))),
                    "none"),
                  () => ({
                    tag : "answer",
                    value : rt.arm ("none")} as any),
                  () => ({
                    tag : "answer",
                    value : rt.record (
                      ["actorId", "shownName", "email"],
                      [rt.field (
                        "principalRef",
                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (0, entries)).own)))), rt.field (
                        "displayName",
                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (3, entries)).own)))), rt.field (
                        "email",
                        rt.valueOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (3, entries)).own))))])} as any)),
                () => ({
                  tag : "make",
                  value : [{
                    atom : "Profile",
                    action : "Read Profile",
                    args : [rt.field (
                      "principalRef",
                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (0, entries)).own))))],
                    answersRefusal : false,
                    seam : rt.nothing}]} as any)),
              () => ({
                tag : "make",
                value : [{
                  atom : "Actor Identity",
                  action : "Read Actor",
                  args : [rt.field (
                    "principalRef",
                    rt.valueOf ($mod_core_lib_optionals.withDefault (
                      () => rt.nothing,
                      $mod_core_lib_lists.at (
                        0,
                        $mod_core_lib_optionals.withDefault (
                          () => ({
                            own : ([] as any),
                            kept : ([] as any)}),
                          $mod_core_lib_lists.at (0, entries)).own))))],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}

/**
 * who I act for: no session (App answer 34); call Session's Validate (App answer 1); refuse (App answer 1, App answer 12); call Actor Identity's Read Actor (App check 83); refuse (App check 83); call Permissions's Read (the who I act for row); call Actor Identity's Read Actor (Profile's key need of actor id that pairs profiles, Bonds Key 22); call Profile's Read Profile (the who I act for row); answer if (the who I act for row, Term shown name); answer (the who I act for row, Term shown name), asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows
 */
export function whoIActForOverEntries (
  rt: $type_shared_todo_seam.Runtime,
  input: $type_shared_todo_seam.Value,
  session: $type_shared_todo_seam.Value,
  injected: $type_shared_todo_seam.Value,
  entries: ReadonlyArray<$type_shared_todo_runner.Entry>) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isAbsent (session),
    () => ({
      tag : "refuse",
      value : {
        code : "invalid",
        carries : ({
          tag : "given",
          value : rt.arm ("notKnown")} as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 0),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
          rt.tagOf ($mod_core_lib_optionals.withDefault (
            () => rt.nothing,
            $mod_core_lib_lists.at (
              0,
              $mod_core_lib_optionals.withDefault (
                () => ({
                  own : ([] as any),
                  kept : ([] as any)}),
                $mod_core_lib_lists.at (0, entries)).own))),
          "valid")),
        () => ({
          tag : "refuse",
          value : {
            code : "invalid",
            carries : ({
              tag : "given",
              value : rt.valueOf ($mod_core_lib_optionals.withDefault (
                () => rt.nothing,
                $mod_core_lib_lists.at (
                  0,
                  $mod_core_lib_optionals.withDefault (
                    () => ({
                      own : ([] as any),
                      kept : ([] as any)}),
                    $mod_core_lib_lists.at (0, entries)).own)))} as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 1),
          () => $mod_core_lib_logic.ifElse (
            rt.same (
              rt.field (
                "actorType",
                $mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (1, entries)).own))),
              rt.text ("human")),
            () => ({
              tag : "refuse",
              value : {
                code : "denied",
                carries : ({
                  tag : "none"} as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 2),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_ordering.gt (
                  $mod_core_lib_lists.length (rt.items ($mod_core_lib_optionals.withDefault (
                    () => rt.nothing,
                    $mod_core_lib_lists.at (
                      0,
                      $mod_core_lib_optionals.withDefault (
                        () => ({
                          own : ([] as any),
                          kept : ([] as any)}),
                        $mod_core_lib_lists.at (2, entries)).own)))),
                  0),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 4),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_equality.equal (
                        rt.tagOf ($mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            $mod_core_lib_optionals.withDefault (
                              () => ({
                                own : ([] as any),
                                kept : ([] as any)}),
                              $mod_core_lib_lists.at (4, entries)).own))),
                        "none"),
                      () => ({
                        tag : "answer",
                        value : rt.arm ("none")} as any),
                      () => ({
                        tag : "answer",
                        value : rt.record (
                          ["shownName", "email"],
                          [rt.field (
                            "displayName",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (4, entries)).own)))), rt.field (
                            "email",
                            rt.valueOf ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (4, entries)).own))))])} as any)),
                    () => ({
                      tag : "make",
                      value : [{
                        atom : "Profile",
                        action : "Read Profile",
                        args : [rt.field (
                          "subjectRef",
                          $mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              rt.items ($mod_core_lib_optionals.withDefault (
                                () => rt.nothing,
                                $mod_core_lib_lists.at (
                                  0,
                                  $mod_core_lib_optionals.withDefault (
                                    () => ({
                                      own : ([] as any),
                                      kept : ([] as any)}),
                                    $mod_core_lib_lists.at (2, entries)).own))))))],
                        answersRefusal : false,
                        seam : rt.nothing}]} as any)),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Actor Identity",
                      action : "Read Actor",
                      args : [rt.field (
                        "subjectRef",
                        $mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            rt.items ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (2, entries)).own))))))],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any)),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (entries), 3),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_equality.equal (
                      rt.tagOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (3, entries)).own))),
                      "none"),
                    () => ({
                      tag : "answer",
                      value : rt.arm ("none")} as any),
                    () => ({
                      tag : "answer",
                      value : rt.record (
                        ["shownName", "email"],
                        [rt.field (
                          "displayName",
                          rt.valueOf ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (3, entries)).own)))), rt.field (
                          "email",
                          rt.valueOf ($mod_core_lib_optionals.withDefault (
                            () => rt.nothing,
                            $mod_core_lib_lists.at (
                              0,
                              $mod_core_lib_optionals.withDefault (
                                () => ({
                                  own : ([] as any),
                                  kept : ([] as any)}),
                                $mod_core_lib_lists.at (3, entries)).own))))])} as any)),
                  () => ({
                    tag : "make",
                    value : [{
                      atom : "Profile",
                      action : "Read Profile",
                      args : [rt.field (
                        "subjectRef",
                        $mod_core_lib_optionals.withDefault (
                          () => rt.nothing,
                          $mod_core_lib_lists.at (
                            0,
                            rt.items ($mod_core_lib_optionals.withDefault (
                              () => rt.nothing,
                              $mod_core_lib_lists.at (
                                0,
                                $mod_core_lib_optionals.withDefault (
                                  () => ({
                                    own : ([] as any),
                                    kept : ([] as any)}),
                                  $mod_core_lib_lists.at (2, entries)).own))))))],
                      answersRefusal : false,
                      seam : rt.nothing}]} as any))),
              () => ({
                tag : "make",
                value : [{
                  atom : "Permissions",
                  action : "Read",
                  args : [rt.filter (
                    ["actionScope"],
                    [rt.join ([rt.field (
                      "principalRef",
                      rt.valueOf ($mod_core_lib_optionals.withDefault (
                        () => rt.nothing,
                        $mod_core_lib_lists.at (
                          0,
                          $mod_core_lib_optionals.withDefault (
                            () => ({
                              own : ([] as any),
                              kept : ([] as any)}),
                            $mod_core_lib_lists.at (0, entries)).own)))), rt.text (":keeper")])])],
                  answersRefusal : false,
                  seam : rt.nothing}]} as any))),
          () => ({
            tag : "make",
            value : [{
              atom : "Actor Identity",
              action : "Read Actor",
              args : [rt.field (
                "principalRef",
                rt.valueOf ($mod_core_lib_optionals.withDefault (
                  () => rt.nothing,
                  $mod_core_lib_lists.at (
                    0,
                    $mod_core_lib_optionals.withDefault (
                      () => ({
                        own : ([] as any),
                        kept : ([] as any)}),
                      $mod_core_lib_lists.at (0, entries)).own))))],
              answersRefusal : false,
              seam : rt.nothing}]} as any))),
      () => ({
        tag : "make",
        value : [{
          atom : "Session",
          action : "Validate",
          args : [session],
          answersRefusal : true,
          seam : rt.nothing}]} as any)));
}
