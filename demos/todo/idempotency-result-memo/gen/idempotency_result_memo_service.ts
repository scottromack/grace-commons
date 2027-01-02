// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/idempotency-result-memo.idd by tools/grace/lower_actions.py
 */

import type * as $type_idempotency_result_memo from "./idempotency_result_memo.js";
import type * as $type_idempotency_result_memo_seam from "./idempotency_result_memo_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";
import * as $mod_core_lib_strings from "./core/overlay/typescript/lib/strings.js";

/**
 * Keep Result (keep_result): Operation 1 (guard, invalid-request); Operation 2 (guard, invalid-request); Identity 2 (the lookup by the key, which Invariant's `MUST NOT share` keeps to one); Operation 3 (effect, record: where the lookup by the key finds none, one new memo carrying each value the rule names); Operation 4 (effect, set: where the memo found has its window passed, the fields the rule names, every other as it stands); Operation 12 (guard, already-settled: where the memo found has its window yet to pass, no write); Operation 6 (answer: the memo id of the memo recorded or re-kept); answer: memo id (Keep Result's signature block)
 */
export function keepResult (
  rt: $type_idempotency_result_memo_seam.Runtime,
  reads: $type_idempotency_result_memo_seam.Read,
  key: string,
  requestDigest: string,
  result: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (
      $mod_core_lib_logic.or (
        $mod_core_lib_logic.or (
          rt.isBlank (key),
          $mod_core_lib_logic.ifElse (
            rt.isMalformed (key),
            () => true,
            () => $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (key), rt.stringCap))),
        rt.isBlank (requestDigest)),
      $mod_core_lib_logic.ifElse (
        rt.isMalformed (requestDigest),
        () => true,
        () => $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (requestDigest), rt.stringCap))),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.or (
        rt.isBlank (result),
        $mod_core_lib_logic.ifElse (
          rt.isMalformed (result),
          () => true,
          () => $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (result), rt.stringCap))),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => $mod_core_lib_optionals.match (
        $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.idempotencyKey, key), reads.memos),
        () => (() => {
          const newMemo = {
            memoId : reads.allocatedMemoId,
            idempotencyKey : key,
            requestDigest : requestDigest,
            result : result,
            keptAt : reads.now,
            memoEnd : rt.instantPlusSeconds (reads.now, rt.memoWindow)};
          return ({
            tag : "right",
            value : {
              answer : newMemo.memoId,
              writes : [({
                tag : "record",
                value : newMemo} as any)]}} as any);
        }) (),
        (memo: any) => $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (memo.memoEnd)),
          () => ({
            tag : "left",
            value : ({
              tag : "alreadySettled"} as any)} as any),
          () => (() => {
            const changedMemo = {
              memoId : memo.memoId,
              idempotencyKey : memo.idempotencyKey,
              requestDigest : requestDigest,
              result : result,
              keptAt : reads.now,
              memoEnd : rt.instantPlusSeconds (reads.now, rt.memoWindow)};
            return ({
              tag : "right",
              value : {
                answer : memo.memoId,
                writes : [({
                  tag : "record",
                  value : changedMemo} as any)]}} as any);
          }) ()))));
}

/**
 * Read Memo (read_memo): Operation 13 (answer: found, carrying , where the lookup by the memo id finds the memo); Operation 14 (answer: none, where the lookup finds none); Operation 15 (frame: the action writes nothing); answer: found | none (Read Memo's signature block)
 */
export function readMemo (rt: $type_idempotency_result_memo_seam.Runtime, reads: $type_idempotency_result_memo_seam.Read, memoId: string) : any {
  const lookupMemo = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.memoId, memoId), reads.memos);
  return $mod_core_lib_optionals.match (
    lookupMemo,
    () => ({
      tag : "right",
      value : {
        answer : ({
          tag : "none"} as any),
        writes : ([] as any)}} as any),
    (memo: any) => ({
      tag : "right",
      value : {
        answer : ({
          tag : "found"} as any),
        writes : ([] as any)}} as any));
}

/**
 * Read Result (read_result): Identity 2 (the lookup by the key, which Invariant's `MUST NOT share` keeps to one); Operation 1 (guard, invalid-request); Operation 11 (frame: the action writes nothing); Operation 8 (answer: none, where its condition holds of the memo found: each call meets one); Operation 9 (answer: mismatch, where its condition holds of the memo found: each call meets one); Operation 10 (answer: kept, where its condition holds of the memo found: each call meets one); Operation 7 (answer: none, where the lookup by the key finds none); answer: kept(result) | mismatch | none (Read Result's signature block)
 */
export function readResult (
  rt: $type_idempotency_result_memo_seam.Runtime,
  reads: $type_idempotency_result_memo_seam.Read,
  key: string,
  requestDigest: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (
      $mod_core_lib_logic.or (
        $mod_core_lib_logic.or (
          rt.isBlank (key),
          $mod_core_lib_logic.ifElse (
            rt.isMalformed (key),
            () => true,
            () => $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (key), rt.stringCap))),
        rt.isBlank (requestDigest)),
      $mod_core_lib_logic.ifElse (
        rt.isMalformed (requestDigest),
        () => true,
        () => $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (requestDigest), rt.stringCap))),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_optionals.match (
      $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.idempotencyKey, key), reads.memos),
      () => ({
        tag : "right",
        value : {
          answer : ({
            tag : "none"} as any),
          writes : ([] as any)}} as any),
      (memo: any) => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (memo.memoEnd))),
        () => ({
          tag : "right",
          value : {
            answer : ({
              tag : "none"} as any),
            writes : ([] as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_logic.and (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (memo.requestDigest, requestDigest)),
            $mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (memo.memoEnd))),
          () => ({
            tag : "right",
            value : {
              answer : ({
                tag : "mismatch"} as any),
              writes : ([] as any)}} as any),
          () => ({
            tag : "right",
            value : {
              answer : ({
                tag : "kept",
                value : {
                  result : memo.result}} as any),
              writes : ([] as any)}} as any)))));
}
