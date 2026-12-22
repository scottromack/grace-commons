// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/due-date.idd by tools/grace/lower_actions.py
 */

import type * as $type_due_date from "./due_date.js";
import type * as $type_due_date_seam from "./due_date_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_math from "./core/overlay/typescript/lib/math.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";
import * as $mod_core_lib_strings from "./core/overlay/typescript/lib/strings.js";

/**
 * Clear (clear): Operation 11 (answer: ok whatever the condition, the unconditional answer's member); Operation 10 (split: the lookup by key; where no due date carries the item reference the call answers ok and writes nothing); Operation 12 (answer: ok); Operation 9 (effect, take out); answer: ok (Clear's signature block); Operation 10 (frame: Operation 10's branch writes nothing)
 */
export function clear (rt: $type_due_date_seam.Runtime, reads: $type_due_date_seam.Read, itemReference: string) : any {
  const lookupDueDate = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.itemReference, itemReference), reads.dueDates);
  return $mod_core_lib_optionals.match (
    lookupDueDate,
    () => ({
      tag : "right",
      value : {
        answer : "ok",
        writes : ([] as any)}} as any),
    (dueDate: any) => ({
      tag : "right",
      value : {
        answer : "ok",
        writes : [({
          tag : "takeOut",
          value : dueDate} as any)]}} as any));
}

/**
 * Term date range: whether a calendar date lies in it, from 0001-01-01 through 9999-12-31; Term calendar date (a month from 1 through 12, a day from 1 through the month's length); Term month length by Term calendar, the Gregorian calendar of ISO 8601 run back (February 29 days in a year divisible by 4 and not by 100 unless by 400, else 28; April, June, September, November 30; every other month 31)
 */
export function inDateRange (date: $type_due_date_seam.CalendarDate) : boolean {
  return $mod_core_lib_logic.and (
    $mod_core_lib_logic.and (
      $mod_core_lib_logic.and (
        $mod_core_lib_logic.and (
          $mod_core_lib_logic.and ($mod_core_lib_ordering.gte (date.month, 1), $mod_core_lib_ordering.lte (date.month, 12)),
          $mod_core_lib_ordering.gte (date.day, 1)),
        $mod_core_lib_ordering.lte (
          date.day,
          $mod_core_lib_logic.ifElse (
            $mod_core_lib_equality.equal (date.month, 2),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.or (
                $mod_core_lib_logic.and (
                  $mod_core_lib_equality.equal (
                    $mod_core_lib_math.mod (date.year, 4),
                    ({
                      tag : "given",
                      value : 0} as any)),
                  $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                    $mod_core_lib_math.mod (date.year, 100),
                    ({
                      tag : "given",
                      value : 0} as any)))),
                $mod_core_lib_equality.equal (
                  $mod_core_lib_math.mod (date.year, 400),
                  ({
                    tag : "given",
                    value : 0} as any))),
              () => 29,
              () => 28),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.or (
                $mod_core_lib_logic.or (
                  $mod_core_lib_logic.or ($mod_core_lib_equality.equal (date.month, 4), $mod_core_lib_equality.equal (date.month, 6)),
                  $mod_core_lib_equality.equal (date.month, 9)),
                $mod_core_lib_equality.equal (date.month, 11)),
              () => 30,
              () => 31)))),
      $mod_core_lib_logic.or (
        $mod_core_lib_logic.or (
          $mod_core_lib_ordering.gt (date.year, 1),
          $mod_core_lib_logic.and ($mod_core_lib_equality.equal (date.year, 1), $mod_core_lib_ordering.gt (date.month, 1))),
        $mod_core_lib_logic.and (
          $mod_core_lib_logic.and ($mod_core_lib_equality.equal (date.year, 1), $mod_core_lib_equality.equal (date.month, 1)),
          $mod_core_lib_ordering.gte (date.day, 1)))),
    $mod_core_lib_logic.or (
      $mod_core_lib_logic.or (
        $mod_core_lib_ordering.lt (date.year, 9999),
        $mod_core_lib_logic.and ($mod_core_lib_equality.equal (date.year, 9999), $mod_core_lib_ordering.lt (date.month, 12))),
      $mod_core_lib_logic.and (
        $mod_core_lib_logic.and ($mod_core_lib_equality.equal (date.year, 9999), $mod_core_lib_equality.equal (date.month, 12)),
        $mod_core_lib_ordering.lte (date.day, 31))));
}

/**
 * Read (read): Operation 13 (answer: found, carrying due day, where the lookup by the item reference finds the due date); Operation 14 (answer: none, where the lookup finds none); Operation 15 (answer: none, where the call's value is malformed, blank or over the cap, before the lookup); Operation 16 (frame: the action writes nothing); answer: found(due_day) | none (Read's signature block)
 */
export function read (rt: $type_due_date_seam.Runtime, reads: $type_due_date_seam.Read, itemReference: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (
      $mod_core_lib_logic.or (rt.isMalformed (itemReference), rt.isBlank (itemReference)),
      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (itemReference), rt.stringCap)),
    () => ({
      tag : "right",
      value : {
        answer : ({
          tag : "none"} as any),
        writes : ([] as any)}} as any),
    () => (() => {
      const lookupDueDate = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.itemReference, itemReference), reads.dueDates);
      return $mod_core_lib_optionals.match (
        lookupDueDate,
        () => ({
          tag : "right",
          value : {
            answer : ({
              tag : "none"} as any),
            writes : ([] as any)}} as any),
        (dueDate: any) => ({
          tag : "right",
          value : {
            answer : ({
              tag : "found",
              value : {
                dueDay : dueDate.dueDay}} as any),
            writes : ([] as any)}} as any));
    }) ());
}

/**
 * Set (set): Operation 1 (guard, invalid-item-reference); Operation 2 (guard, invalid-item-reference); Operation 3 (guard, invalid-date); Operation 4 (guard, invalid-date); Operation 5 (effect, record: where the lookup by key finds none, one new due date carrying the item reference and the due day of the call); Operation 7 (frame: where the due date holds the call's due day, the call writes nothing); Operation 6 (effect, replace: where the due date holds another due day, the call's, every other field as it stands); Operation 8 (answer: ok, in every branch); answer: ok (Set's signature block)
 */
export function set_ (rt: $type_due_date_seam.Runtime, reads: $type_due_date_seam.Read, itemReference: string, dueDay: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (rt.isBlank (itemReference), $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (itemReference), rt.stringCap)),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidItemReference"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isMalformed (itemReference),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidItemReference"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.or (rt.isBlank (dueDay), $mod_core_lib_logic.not (inDateRange (rt.readDate (dueDay)))),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidDate"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          rt.isMalformed (dueDay),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidDate"} as any)} as any),
          () => (() => {
            const lookupDueDate = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.itemReference, itemReference), reads.dueDates);
            return $mod_core_lib_optionals.match (
              lookupDueDate,
              () => (() => {
                const newDueDate = {
                  itemReference : itemReference,
                  dueDay : dueDay};
                return ({
                  tag : "right",
                  value : {
                    answer : "ok",
                    writes : [({
                      tag : "record",
                      value : newDueDate} as any)]}} as any);
              }) (),
              (dueDate: any) => $mod_core_lib_logic.ifElse (
                $mod_core_lib_equality.equal (dueDate.dueDay, dueDay),
                () => ({
                  tag : "right",
                  value : {
                    answer : "ok",
                    writes : ([] as any)}} as any),
                () => (() => {
                  const changedDueDate = {
                    itemReference : dueDate.itemReference,
                    dueDay : dueDay};
                  return ({
                    tag : "right",
                    value : {
                      answer : "ok",
                      writes : [({
                        tag : "record",
                        value : changedDueDate} as any)]}} as any);
                }) ()));
          }) ()))));
}
