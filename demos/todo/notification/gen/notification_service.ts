// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/notification.idd by tools/grace/lower_actions.py
 */

import type * as $type_notification from "./notification.js";
import type * as $type_notification_seam from "./notification_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";
import * as $mod_core_lib_strings from "./core/overlay/typescript/lib/strings.js";

/**
 * Create (create): Operation 4 (guard, invalid-request); Operation 31 (guard, invalid-request); String 6 (guard, invalid-request); Identity 4 (frame: the signature takes no notification id; the host allocates it at the seam); Operation 5 (frame: no guard of Create compares the payload or measures it, the seam's type test aside, so an empty one is admitted); Operation 7 (runner: Execution Contract Read 4, the runner answers storage-failure where the commit fails); Operation 3 (answer: the notification id of the record the call leaves); State 7 (effect, stamp); Operation 1 (effect, record); Operation 2 (effect, stand); Execution Contract Input 4 (recipient reference: the input of its name, recipient_ref); Execution Contract Input 4 (payload: the input of its name); answer: notification id (Create's signature block)
 */
export function create (rt: $type_notification_seam.Runtime, reads: $type_notification_seam.Read, recipientRef: string, payload: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isBlank (recipientRef),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isMalformed (recipientRef),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (recipientRef), rt.stringCap),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidRequest"} as any)} as any),
        () => (() => {
          const newNotification = {
            notificationId : reads.allocatedNotificationId,
            recipientRef : recipientRef,
            payload : payload,
            createdAt : reads.now,
            status : ({
              tag : "pending"} as any),
            deliveredAt : ({
              tag : "none"} as any),
            failedAt : ({
              tag : "none"} as any),
            expiredAt : ({
              tag : "none"} as any)};
          return ({
            tag : "right",
            value : {
              answer : newNotification.notificationId,
              writes : [({
                tag : "record",
                value : newNotification} as any)]}} as any);
        }) ())));
}

/**
 * Deliver (deliver): Operation 8 (guard, not-known: the lookup by key); Operation 32 (guard, not-known); Operation 9 (guard, not-pending); Operation 15 (runner: Execution Contract Read 4, the runner answers storage-failure where the commit fails); State 8 (effect, stamp); Operation 10 (effect, stand); answer: ok (Deliver's signature block)
 */
export function deliver (rt: $type_notification_seam.Runtime, reads: $type_notification_seam.Read, notificationId: string) : any {
  const lookupNotification = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.notificationId, notificationId), reads.notifications);
  return $mod_core_lib_optionals.match (
    lookupNotification,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (notification: any) => $mod_core_lib_logic.ifElse (
      rt.isMalformed (notificationId),
      () => ({
        tag : "left",
        value : ({
          tag : "notKnown"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (notification.status, ({
          tag : "pending"} as any))),
        () => ({
          tag : "left",
          value : ({
            tag : "notPending"} as any)} as any),
        () => (() => {
          const changedNotification = {
            notificationId : notification.notificationId,
            recipientRef : notification.recipientRef,
            payload : notification.payload,
            createdAt : notification.createdAt,
            status : ({
              tag : "delivered"} as any),
            deliveredAt : ({
              tag : "given",
              value : reads.now} as any),
            failedAt : notification.failedAt,
            expiredAt : notification.expiredAt};
          return ({
            tag : "right",
            value : {
              answer : "ok",
              writes : [({
                tag : "record",
                value : changedNotification} as any)]}} as any);
        }) ())));
}

/**
 * Expire (expire): Operation 8 (guard, not-known: the lookup by key); Operation 32 (guard, not-known); Operation 9 (guard, not-pending); Operation 15 (runner: Execution Contract Read 4, the runner answers storage-failure where the commit fails); Operation 13 (frame: no input of Expire, no field and no guard carries a delivery attempt, the composing pattern's own, Term delivery outcome); State 8 (effect, stamp); Operation 12 (effect, stand); answer: ok (Expire's signature block)
 */
export function expire (rt: $type_notification_seam.Runtime, reads: $type_notification_seam.Read, notificationId: string) : any {
  const lookupNotification = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.notificationId, notificationId), reads.notifications);
  return $mod_core_lib_optionals.match (
    lookupNotification,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (notification: any) => $mod_core_lib_logic.ifElse (
      rt.isMalformed (notificationId),
      () => ({
        tag : "left",
        value : ({
          tag : "notKnown"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (notification.status, ({
          tag : "pending"} as any))),
        () => ({
          tag : "left",
          value : ({
            tag : "notPending"} as any)} as any),
        () => (() => {
          const changedNotification = {
            notificationId : notification.notificationId,
            recipientRef : notification.recipientRef,
            payload : notification.payload,
            createdAt : notification.createdAt,
            status : ({
              tag : "expired"} as any),
            deliveredAt : notification.deliveredAt,
            failedAt : notification.failedAt,
            expiredAt : ({
              tag : "given",
              value : reads.now} as any)};
          return ({
            tag : "right",
            value : {
              answer : "ok",
              writes : [({
                tag : "record",
                value : changedNotification} as any)]}} as any);
        }) ())));
}

/**
 * Fail (fail): Operation 8 (guard, not-known: the lookup by key); Operation 32 (guard, not-known); Operation 9 (guard, not-pending); Operation 15 (runner: Execution Contract Read 4, the runner answers storage-failure where the commit fails); State 8 (effect, stamp); Operation 11 (effect, stand); answer: ok (Fail's signature block)
 */
export function fail (rt: $type_notification_seam.Runtime, reads: $type_notification_seam.Read, notificationId: string) : any {
  const lookupNotification = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.notificationId, notificationId), reads.notifications);
  return $mod_core_lib_optionals.match (
    lookupNotification,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (notification: any) => $mod_core_lib_logic.ifElse (
      rt.isMalformed (notificationId),
      () => ({
        tag : "left",
        value : ({
          tag : "notKnown"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (notification.status, ({
          tag : "pending"} as any))),
        () => ({
          tag : "left",
          value : ({
            tag : "notPending"} as any)} as any),
        () => (() => {
          const changedNotification = {
            notificationId : notification.notificationId,
            recipientRef : notification.recipientRef,
            payload : notification.payload,
            createdAt : notification.createdAt,
            status : ({
              tag : "failed"} as any),
            deliveredAt : notification.deliveredAt,
            failedAt : ({
              tag : "given",
              value : reads.now} as any),
            expiredAt : notification.expiredAt};
          return ({
            tag : "right",
            value : {
              answer : "ok",
              writes : [({
                tag : "record",
                value : changedNotification} as any)]}} as any);
        }) ())));
}

/**
 * Pending For (pending_for): Operation 23 (frame: the query writes nothing); Operation 20 (frame: no delivered or failed or expired notification is admitted; every admitting rule puts the record in another state, by form); Operation 19 (answer: admits the records it names); Execution Contract Read 5 (the order the page names: creation instant, then notification id); String 9 (answer: no notifications where it holds); String 8 (answer: no notifications where it holds); Operation 33 (answer: no notifications where it holds); answer: notification ids (Pending For's signature block)
 */
export function pendingFor (rt: $type_notification_seam.Runtime, reads: $type_notification_seam.Read, recipientRef: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isMalformed (recipientRef),
    () => ({
      tag : "right",
      value : {
        answer : ([] as any),
        writes : ([] as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (recipientRef), rt.stringCap),
      () => ({
        tag : "right",
        value : {
          answer : ([] as any),
          writes : ([] as any)}} as any),
      () => $mod_core_lib_logic.ifElse (
        rt.isBlank (recipientRef),
        () => ({
          tag : "right",
          value : {
            answer : ([] as any),
            writes : ([] as any)}} as any),
        () => ({
          tag : "right",
          value : {
            answer : $mod_core_lib_lists.map (
              (o: any) => o.notificationId,
              $mod_core_lib_lists.sortBy (
                (o: any) => rt.instantKey (o.createdAt),
                $mod_core_lib_lists.sortBy (
                  (o: any) => o.notificationId,
                  $mod_core_lib_lists.filter (
                    (t: any) => $mod_core_lib_logic.and (
                      $mod_core_lib_equality.equal (t.status, ({
                        tag : "pending"} as any)),
                      $mod_core_lib_equality.equal (t.recipientRef, recipientRef)),
                    reads.notifications)))),
            writes : ([] as any)}} as any))));
}

/**
 * Status Of (status_of): Operation 18 (guard, not-known: the lookup by key); Operation 18b (guard, not-known); Operation 22 (frame: the action writes nothing); Operation 17 (answer: the record's stored fields, every one); answer: notification (Status Of's signature block)
 */
export function statusOf (rt: $type_notification_seam.Runtime, reads: $type_notification_seam.Read, notificationId: string) : any {
  const lookupNotification = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.notificationId, notificationId), reads.notifications);
  return $mod_core_lib_optionals.match (
    lookupNotification,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (notification: any) => $mod_core_lib_logic.ifElse (
      rt.isMalformed (notificationId),
      () => ({
        tag : "left",
        value : ({
          tag : "notKnown"} as any)} as any),
      () => ({
        tag : "right",
        value : {
          answer : notification,
          writes : ([] as any)}} as any)));
}
