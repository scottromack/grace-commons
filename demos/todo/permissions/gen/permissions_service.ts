// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/permissions.idd by tools/grace/lower_actions.py
 */

import type * as $type_permissions from "./permissions.js";
import type * as $type_permissions_seam from "./permissions_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";
import * as $mod_core_lib_strings from "./core/overlay/typescript/lib/strings.js";

/**
 * Grant (grant): Grant concurrency 3 (as Operation 33: the call decides its write on the read it is given, the read inside the write's transaction, Execution Contract Database 2); Grant concurrency 4 (as Operation 34: the call decides its write on the read it is given, the read inside the write's transaction, Execution Contract Database 2); Execution Contract Input 3 (guard, invalid-request); Operation 4 (guard, invalid-request); Operation 5 (guard, invalid-request); String 6 (guard, invalid-request); Operation 33 (answer where it holds); Operation 3 (answer: the grant id of the record the call leaves); State 4 (effect, stamp); Operation 1 (effect, record); Operation 2 (effect, stand); Grant concurrency 1 (effect, record); answer: grant id (Grant's signature block); Operation 34 (frame: Operation 33's branch writes nothing)
 */
export function grant (rt: $type_permissions_seam.Runtime, reads: $type_permissions_seam.Read, subjectRef: string, actionScope: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (rt.isMalformed (subjectRef), rt.isMalformed (actionScope)),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isBlank (subjectRef),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        rt.isBlank (actionScope),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidRequest"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_logic.or (
            $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (subjectRef), rt.stringCap),
            $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (actionScope), rt.stringCap)),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidRequest"} as any)} as any),
          () => (() => {
            const matchedGrant = $mod_core_lib_lists.find (
              (t: any) => $mod_core_lib_logic.and (
                $mod_core_lib_logic.and (
                  $mod_core_lib_equality.equal (t.status, ({
                    tag : "active"} as any)),
                  $mod_core_lib_equality.equal (t.subjectRef, subjectRef)),
                $mod_core_lib_equality.equal (t.actionScope, actionScope)),
              reads.grants);
            return $mod_core_lib_optionals.match (
              matchedGrant,
              () => (() => {
                const newGrant = {
                  subjectRef : subjectRef,
                  actionScope : actionScope,
                  grantedAt : reads.now,
                  revokedAt : ({
                    tag : "none"} as any),
                  status : ({
                    tag : "active"} as any),
                  grantId : reads.allocatedGrantId};
                return ({
                  tag : "right",
                  value : {
                    answer : newGrant.grantId,
                    writes : [({
                      tag : "record",
                      value : newGrant} as any)]}} as any);
              }) (),
              (thatGrant: any) => ({
                tag : "right",
                value : {
                  answer : thatGrant.grantId,
                  writes : ([] as any)}} as any));
          }) ()))));
}

/**
 * Permitted (permitted): String 7 (answer: denied where it holds, before the match); Operation 16 (the answer is one of permitted, denied: its type); Operation 17 (answer: permitted, only where the match finds a grant); Operation 18 (answer: denied, where the match finds none); Operation 20 (frame: the action writes nothing); String 9 (seam: the call takes the pair as the seam leaves it, so a cap is counted there); String 10 (seam: the call never takes a value as the call carries it); answer: permitted | denied (Permitted's signature block)
 */
export function permitted (rt: $type_permissions_seam.Runtime, reads: $type_permissions_seam.Read, subjectRef: string, actionScope: string) : any {
  const matchedGrant = $mod_core_lib_lists.find (
    (t: any) => $mod_core_lib_logic.and (
      $mod_core_lib_logic.and (
        $mod_core_lib_equality.equal (t.status, ({
          tag : "active"} as any)),
        $mod_core_lib_equality.equal (t.subjectRef, subjectRef)),
      $mod_core_lib_equality.equal (t.actionScope, actionScope)),
    reads.grants);
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (
      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (subjectRef), rt.stringCap),
      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (actionScope), rt.stringCap)),
    () => ({
      tag : "right",
      value : {
        answer : "denied",
        writes : ([] as any)}} as any),
    () => $mod_core_lib_optionals.match (
      matchedGrant,
      () => ({
        tag : "right",
        value : {
          answer : "denied",
          writes : ([] as any)}} as any),
      (thatGrant: any) => ({
        tag : "right",
        value : {
          answer : "permitted",
          writes : ([] as any)}} as any)));
}

/**
 * Read (read): Operation 26 (answer: every grant the filter matches, by Term filter); Operation 26 (answer: a grant in each member of its status alike, active and revoked); Operation 41 (frame: the signature refuses nothing; every filter is answered by the match); Operation 28 (frame: the read writes nothing); Operation 27 (answer: each grant whole, the fields named its own); Operation 40 (the order: grant instant, then subject reference, then action scope, then grant id, rising; instants as instants); answer: the matching grants (Read's signature block)
 */
export function read (rt: $type_permissions_seam.Runtime, reads: $type_permissions_seam.Read, filter: $type_permissions_seam.Filter) : any {
  return ({
    tag : "right",
    value : {
      answer : $mod_core_lib_lists.map (
        (t: any) => ({
          subjectRef : t.subjectRef,
          actionScope : t.actionScope,
          grantedAt : t.grantedAt,
          revokedAt : t.revokedAt,
          status : t.status,
          grantId : t.grantId}),
        $mod_core_lib_lists.sortBy (
          (o: any) => rt.instantKey (o.grantedAt),
          $mod_core_lib_lists.sortBy (
            (o: any) => o.subjectRef,
            $mod_core_lib_lists.sortBy (
              (o: any) => o.actionScope,
              $mod_core_lib_lists.sortBy (
                (o: any) => o.grantId,
                $mod_core_lib_lists.filter (
                  (t: any) => $mod_core_lib_logic.or (
                    $mod_core_lib_logic.and ($mod_core_lib_equality.equal (t.status, ({
                      tag : "active"} as any)), rt.grantFilterMatches (filter, t)),
                    $mod_core_lib_logic.and ($mod_core_lib_equality.equal (t.status, ({
                      tag : "revoked"} as any)), rt.grantFilterMatches (filter, t))),
                  reads.grants)))))),
      writes : ([] as any)}} as any);
}

/**
 * Read Grant (read_grant): Operation 36 (answer: grant, the grant); Operation 37 (answer: none, where the lookup by key finds none; a blank or malformed grant id included, which the lookup admits to no record); Operation 38 (frame: the action writes nothing); answer: grant | none (Read Grant's signature block)
 */
export function readGrant (rt: $type_permissions_seam.Runtime, reads: $type_permissions_seam.Read, grantId: string) : any {
  const lookupGrant = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.grantId, grantId), reads.grants);
  return $mod_core_lib_optionals.match (
    lookupGrant,
    () => ({
      tag : "right",
      value : {
        answer : ({
          tag : "none"} as any),
        writes : ([] as any)}} as any),
    (grant: any) => ({
      tag : "right",
      value : {
        answer : ({
          tag : "grant",
          value : grant} as any),
        writes : ([] as any)}} as any));
}

/**
 * Revoke (revoke): Operation 9 (guard, not-known: the lookup by key); String 8 (guard, not-known); Operation 10 (guard, not-active); State 5 (effect, stamp); Operation 11 (effect, stand); Identity 8 (frame: the one grant written is the one the lookup by key binds); answer: ok (Revoke's signature block)
 */
export function revoke (rt: $type_permissions_seam.Runtime, reads: $type_permissions_seam.Read, grantId: string) : any {
  const lookupGrant = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.grantId, grantId), reads.grants);
  return $mod_core_lib_optionals.match (
    lookupGrant,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (grant: any) => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.or (rt.isMalformed (grantId), $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (grantId), rt.stringCap)),
      () => ({
        tag : "left",
        value : ({
          tag : "notKnown"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_equality.equal (grant.status, ({
          tag : "revoked"} as any)),
        () => ({
          tag : "left",
          value : ({
            tag : "notActive"} as any)} as any),
        () => (() => {
          const changedGrant = {
            subjectRef : grant.subjectRef,
            actionScope : grant.actionScope,
            grantedAt : grant.grantedAt,
            revokedAt : ({
              tag : "given",
              value : reads.now} as any),
            status : ({
              tag : "revoked"} as any),
            grantId : grant.grantId};
          return ({
            tag : "right",
            value : {
              answer : "ok",
              writes : [({
                tag : "record",
                value : changedGrant} as any)]}} as any);
        }) ())));
}
