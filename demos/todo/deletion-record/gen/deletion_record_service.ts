// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/deletion-record.idd by tools/grace/lower_actions.py
 */

import type * as $type_deletion_record from "./deletion_record.js";
import type * as $type_deletion_record_seam from "./deletion_record_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";
import * as $mod_core_lib_strings from "./core/overlay/typescript/lib/strings.js";

/**
 * List Destroyed (list_destroyed): Operation 15 (answer: every matching deletion record by Term matching deletion record: of the destroyed pattern, its destruction instant in the half-open window, after the continuation key where one is given; the first page size of them); Operation 18 (guard, invalid-request); Operation 19 (guard, invalid-request); Operation 25 (guard, invalid-request); Operation 26 (guard, invalid-request); Operation 27 (guard, invalid-request); Execution Contract Input 3 (guard, invalid-request); Operation 21 (frame: the action writes nothing); Operation 24 (frame: the answer is the matching deletion records alone, by the filter); Operation 16 (the order: destruction instant, then destroyed id, rising; instants as instants, ids by code point); answer: the matching deletion records (List Destroyed's signature block)
 */
export function listDestroyed (
  rt: $type_deletion_record_seam.Runtime,
  reads: $type_deletion_record_seam.Read,
  destroyedPattern: string,
  windowStart: string,
  windowEnd: string,
  continuationKey: $type_deletion_record_seam.ContinuationKey) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (
      $mod_core_lib_logic.or (
        rt.isBlank (destroyedPattern),
        $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (destroyedPattern), rt.patternNameCap)),
      rt.isMalformed (destroyedPattern)),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.or (rt.isBlank (windowStart), rt.isBlank (windowEnd)),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.and (
          $mod_core_lib_logic.not (rt.isBlankContinuationKey (continuationKey)),
          rt.isMalformedContinuationKey (continuationKey)),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidRequest"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_logic.or (rt.isMalformedInstant (windowStart), rt.isMalformedInstant (windowEnd)),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidRequest"} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            rt.isMalformed (destroyedPattern),
            () => ({
              tag : "left",
              value : ({
                tag : "invalidRequest"} as any)} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.lt (rt.instantKey (windowEnd), rt.instantKey (windowStart)),
              () => ({
                tag : "left",
                value : ({
                  tag : "invalidRequest"} as any)} as any),
              () => ({
                tag : "right",
                value : {
                  answer : $mod_core_lib_lists.take (
                    rt.pageSize,
                    $mod_core_lib_lists.sortBy (
                      (o: any) => rt.instantKey (o.destructionInstant),
                      $mod_core_lib_lists.sortBy (
                        (o: any) => o.destroyedId,
                        $mod_core_lib_lists.filter (
                          (t: any) => $mod_core_lib_logic.and (
                            $mod_core_lib_logic.and (
                              $mod_core_lib_equality.equal (t.destroyedPattern, destroyedPattern),
                              $mod_core_lib_logic.and (
                                $mod_core_lib_logic.not ($mod_core_lib_ordering.lt (rt.instantKey (t.destructionInstant), rt.instantKey (windowStart))),
                                $mod_core_lib_ordering.lt (rt.instantKey (t.destructionInstant), rt.instantKey (windowEnd)))),
                            $mod_core_lib_logic.ifElse (
                              rt.isBlankContinuationKey (continuationKey),
                              () => true,
                              () => rt.listingKeyAfter (continuationKey, t.destructionInstant, t.destroyedId))),
                          reads.deletionRecords)))),
                  writes : ([] as any)}} as any)))))));
}

/**
 * Read Deletion Record (read_deletion_record): Execution Contract Input 3 (guard, invalid-request); Operation 14 (guard, invalid-request); Operation 12 (answer: the deletion record the lookup by the key finds); Operation 13 (answer: none, where the lookup by the key finds none); Operation 20 (frame: the action writes nothing); answer: the deletion record | none (Read Deletion Record's signature block)
 */
export function readDeletionRecord (
  rt: $type_deletion_record_seam.Runtime,
  reads: $type_deletion_record_seam.Read,
  destroyedPattern: string,
  destroyedId: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (rt.isMalformed (destroyedPattern), rt.isMalformed (destroyedId)),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.or (
        $mod_core_lib_logic.or (
          $mod_core_lib_logic.or (
            $mod_core_lib_logic.or (rt.isBlank (destroyedPattern), rt.isBlank (destroyedId)),
            $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (destroyedPattern), rt.patternNameCap)),
          $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (destroyedId), rt.referenceCap)),
        $mod_core_lib_logic.or (rt.isMalformed (destroyedPattern), rt.isMalformed (destroyedId))),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => (() => {
        const lookupDeletionRecord = $mod_core_lib_lists.find (
          (r: any) => $mod_core_lib_logic.and (
            $mod_core_lib_equality.equal (r.destroyedPattern, destroyedPattern),
            $mod_core_lib_equality.equal (r.destroyedId, destroyedId)),
          reads.deletionRecords);
        return $mod_core_lib_optionals.match (
          lookupDeletionRecord,
          () => ({
            tag : "right",
            value : {
              answer : ({
                tag : "none"} as any),
              writes : ([] as any)}} as any),
          (deletionRecord: any) => ({
            tag : "right",
            value : {
              answer : ({
                tag : "deletionRecord",
                value : deletionRecord} as any),
              writes : ([] as any)}} as any));
      }) ()));
}

/**
 * Record Destruction (record_destruction): Operation 4 (guard, duplicate); Execution Contract Input 3 (guard, invalid-request); Operation 33 (guard, invalid-request); Operation 5 (guard, invalid-request); Operation 6 (guard, invalid-request); Operation 7 (guard, invalid-request); Operation 8 (guard, invalid-request); Operation 9 (guard, invalid-request); Operation 28 (guard, invalid-request); Operation 29 (guard, invalid-request); Operation 30 (guard, invalid-request); Operation 31 (guard, invalid-request); Operation 32 (guard, invalid-request); Operation 10 (runner: Execution Contract Read 4, the runner answers storage-failure where the commit fails); Operation 11 (frame: the Read carries only the deletion records; no record of the destroyed pattern reaches the call); Clock dependence 2 (frame: the signature takes no destruction instant); Operation 3 (answer: recorded); Operation 1 (effect, record); Operation 2 (effect, stamp); answer: recorded (Record Destruction's signature block)
 */
export function recordDestruction (
  rt: $type_deletion_record_seam.Runtime,
  reads: $type_deletion_record_seam.Read,
  destroyedPattern: string,
  destroyedId: string,
  authorityKind: string,
  authorityRef: string,
  actorRef: string,
  keyValues: ReadonlyArray<$type_deletion_record.KeyValue>) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find (
      (r: any) => $mod_core_lib_logic.and (
        $mod_core_lib_equality.equal (r.destroyedPattern, destroyedPattern),
        $mod_core_lib_equality.equal (r.destroyedId, destroyedId)),
      reads.deletionRecords)),
    () => ({
      tag : "left",
      value : ({
        tag : "duplicate"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.or (
        $mod_core_lib_logic.or (
          $mod_core_lib_logic.or (
            $mod_core_lib_logic.or (rt.isMalformed (destroyedPattern), rt.isMalformed (destroyedId)),
            rt.isMalformed (authorityKind)),
          rt.isMalformed (authorityRef)),
        rt.isMalformed (actorRef)),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        rt.isMalformedKeyValues (keyValues),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidRequest"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_logic.or (rt.isBlank (destroyedPattern), rt.isBlank (destroyedId)),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidRequest"} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.or (rt.isBlank (authorityRef), rt.isBlank (actorRef)),
            () => ({
              tag : "left",
              value : ({
                tag : "invalidRequest"} as any)} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.not (rt.inRecognizedKinds (authorityKind)),
              () => ({
                tag : "left",
                value : ({
                  tag : "invalidRequest"} as any)} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (destroyedPattern), rt.patternNameCap),
                () => ({
                  tag : "left",
                  value : ({
                    tag : "invalidRequest"} as any)} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.or (
                    $mod_core_lib_logic.or (
                      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (destroyedId), rt.referenceCap),
                      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (authorityRef), rt.referenceCap)),
                    $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (actorRef), rt.referenceCap)),
                  () => ({
                    tag : "left",
                    value : ({
                      tag : "invalidRequest"} as any)} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_logic.or (
                      $mod_core_lib_logic.or (
                        $mod_core_lib_logic.or (
                          $mod_core_lib_logic.or (
                            $mod_core_lib_logic.or (rt.isMalformed (destroyedPattern), rt.isMalformed (destroyedId)),
                            rt.isMalformed (authorityRef)),
                          rt.isMalformed (actorRef)),
                        $mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find ((p: any) => rt.isMalformed (p.keyWord), keyValues))),
                      $mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find ((p: any) => rt.isMalformed (p.value), keyValues))),
                    () => ({
                      tag : "left",
                      value : ({
                        tag : "invalidRequest"} as any)} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_logic.or (
                        $mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find ((p: any) => rt.isBlank (p.keyWord), keyValues)),
                        $mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find ((p: any) => rt.isBlank (p.value), keyValues))),
                      () => ({
                        tag : "left",
                        value : ({
                          tag : "invalidRequest"} as any)} as any),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_logic.or (
                          $mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find ((p: any) => $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (p.keyWord), rt.referenceCap), keyValues)),
                          $mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find ((p: any) => $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (p.value), rt.referenceCap), keyValues))),
                        () => ({
                          tag : "left",
                          value : ({
                            tag : "invalidRequest"} as any)} as any),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find (
                            (p: any) => $mod_core_lib_ordering.gt (
                              $mod_core_lib_lists.length ($mod_core_lib_lists.filter ((q: any) => $mod_core_lib_equality.equal (q.keyWord, p.keyWord), keyValues)),
                              1),
                            keyValues)),
                          () => ({
                            tag : "left",
                            value : ({
                              tag : "invalidRequest"} as any)} as any),
                          () => $mod_core_lib_logic.ifElse (
                            $mod_core_lib_ordering.gt ($mod_core_lib_lists.length (keyValues), rt.keyValueCap),
                            () => ({
                              tag : "left",
                              value : ({
                                tag : "invalidRequest"} as any)} as any),
                            () => (() => {
                              const newDeletionRecord = {
                                destroyedId : destroyedId,
                                destroyedPattern : destroyedPattern,
                                destructionInstant : reads.now,
                                authorityKind : authorityKind,
                                authorityRef : authorityRef,
                                actorRef : actorRef,
                                keyValues : keyValues};
                              return ({
                                tag : "right",
                                value : {
                                  answer : "recorded",
                                  writes : [({
                                    tag : "record",
                                    value : newDeletionRecord} as any)]}} as any);
                            }) ())))))))))))));
}
