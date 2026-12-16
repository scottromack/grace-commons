// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/favorite.idd by tools/grace/lower_actions.py
 */

import type * as $type_favorite from "./favorite.js";
import type * as $type_favorite_seam from "./favorite_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";
import * as $mod_core_lib_strings from "./core/overlay/typescript/lib/strings.js";

/**
 * List (list): Operation 24 (answer: an empty list where it holds, before the filter); Operation 16 (answer: every favorite standing in marked carrying the person reference the call carries); Operation 17 (answer: each one's item reference and first marked instant); Operation 25 (answer: by first marked instant, then by item reference, each rising; instants as instants); Operation 18 (answer: an empty list where no marked favorite carries the person reference, by form: the filter answers none); Operation 19 (frame: the read writes nothing); Operation 27 (frame: no unmarked favorite is answered, by form: the filter admits only marked ones); Operation 28 (frame: no favorite carrying another person reference is answered, by form: the filter admits only those carrying the call's); answer: favorites(item_reference, first_marked_instant) (List's signature block)
 */
export function list (rt: any, reads: any, personReference: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (
      $mod_core_lib_logic.or (rt.isMalformed (personReference), rt.isBlank (personReference)),
      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (personReference), rt.stringCap)),
    () => ({
      tag : "right",
      value : {
        answer : ([] as any),
        writes : ([] as any)}} as any),
    () => ({
      tag : "right",
      value : {
        answer : $mod_core_lib_lists.map (
          (t: any) => ({
            itemReference : t.itemReference,
            firstMarkedInstant : t.firstMarkedInstant}),
          $mod_core_lib_lists.sortBy (
            (o: any) => rt.instantKey (o.firstMarkedInstant),
            $mod_core_lib_lists.sortBy (
              (o: any) => o.itemReference,
              $mod_core_lib_lists.filter (
                (t: any) => $mod_core_lib_logic.and (
                  $mod_core_lib_equality.equal (t.status, ({
                    tag : "marked"} as any)),
                  $mod_core_lib_equality.equal (t.personReference, personReference)),
                reads.favorites)))),
        writes : ([] as any)}} as any));
}

/**
 * Look Up (look_up): Operation 22 (answer: unmarked where it holds, before the lookup); Operation 23 (answer: unmarked where it holds, before the lookup); Operation 13 (the answer is one of marked, unmarked: its type); Operation 26 (answer: marked where the lookup by key finds a favorite standing in marked); Operation 14 (answer: unmarked everywhere else, the other arm: marked only where one stands in marked; Term unmarked); Operation 15 (frame: the action writes nothing); answer: marked | unmarked (Look Up's signature block)
 */
export function lookUp (rt: any, reads: any, personReference: string, itemReference: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (
      $mod_core_lib_logic.or (rt.isMalformed (personReference), rt.isBlank (personReference)),
      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (personReference), rt.stringCap)),
    () => ({
      tag : "right",
      value : {
        answer : "unmarked",
        writes : ([] as any)}} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.or (
        $mod_core_lib_logic.or (rt.isMalformed (itemReference), rt.isBlank (itemReference)),
        $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (itemReference), rt.stringCap)),
      () => ({
        tag : "right",
        value : {
          answer : "unmarked",
          writes : ([] as any)}} as any),
      () => (() => {
        const lookupFavorite = $mod_core_lib_lists.find (
          (r: any) => $mod_core_lib_logic.and (
            $mod_core_lib_equality.equal (r.personReference, personReference),
            $mod_core_lib_equality.equal (r.itemReference, itemReference)),
          reads.favorites);
        return $mod_core_lib_optionals.match (
          lookupFavorite,
          () => ({
            tag : "right",
            value : {
              answer : "unmarked",
              writes : ([] as any)}} as any),
          (favorite: any) => $mod_core_lib_logic.ifElse (
            $mod_core_lib_equality.equal (favorite.status, ({
              tag : "marked"} as any)),
            () => ({
              tag : "right",
              value : {
                answer : "marked",
                writes : ([] as any)}} as any),
            () => ({
              tag : "right",
              value : {
                answer : "unmarked",
                writes : ([] as any)}} as any)));
      }) ()));
}

/**
 * Mark (mark): Operation 1 (guard, invalid-person-reference); Operation 20 (guard, invalid-person-reference); Operation 2 (guard, invalid-item-reference); Operation 21 (guard, invalid-item-reference); Operation 3 (effect, record: where the lookup by key finds none, one new favorite carrying the person reference and the item reference of the call); Operation 4 (effect, stamp: the new favorite's first marked instant); Operation 5 (effect, stand: the new favorite in marked); Operation 7 (frame: where the favorite stands in marked, the call writes nothing); Operation 6 (effect, stand: where the favorite stands in unmarked, it stands in marked, every other field as it stands); Operation 8 (answer: ok, in every branch); answer: ok (Mark's signature block)
 */
export function mark (rt: any, reads: any, personReference: string, itemReference: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (
      rt.isBlank (personReference),
      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (personReference), rt.stringCap)),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidPersonReference"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isMalformed (personReference),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidPersonReference"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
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
          () => (() => {
            const lookupFavorite = $mod_core_lib_lists.find (
              (r: any) => $mod_core_lib_logic.and (
                $mod_core_lib_equality.equal (r.personReference, personReference),
                $mod_core_lib_equality.equal (r.itemReference, itemReference)),
              reads.favorites);
            return $mod_core_lib_optionals.match (
              lookupFavorite,
              () => (() => {
                const newFavorite = {
                  personReference : personReference,
                  itemReference : itemReference,
                  firstMarkedInstant : reads.now,
                  status : ({
                    tag : "marked"} as any)};
                return ({
                  tag : "right",
                  value : {
                    answer : "ok",
                    writes : [({
                      tag : "record",
                      value : newFavorite} as any)]}} as any);
              }) (),
              (favorite: any) => $mod_core_lib_logic.ifElse (
                $mod_core_lib_equality.equal (favorite.status, ({
                  tag : "marked"} as any)),
                () => ({
                  tag : "right",
                  value : {
                    answer : "ok",
                    writes : ([] as any)}} as any),
                () => (() => {
                  const changedFavorite = {
                    personReference : favorite.personReference,
                    itemReference : favorite.itemReference,
                    firstMarkedInstant : favorite.firstMarkedInstant,
                    status : ({
                      tag : "marked"} as any)};
                  return ({
                    tag : "right",
                    value : {
                      answer : "ok",
                      writes : [({
                        tag : "record",
                        value : changedFavorite} as any)]}} as any);
                }) ()));
          }) ()))));
}

/**
 * Unmark (unmark): Operation 1 (guard, invalid-person-reference); Operation 20 (guard, invalid-person-reference); Operation 2 (guard, invalid-item-reference); Operation 21 (guard, invalid-item-reference); Operation 11 (frame: where the lookup by key finds no favorite, the call writes nothing); Operation 9 (effect, stand: where the favorite stands in marked, it stands in unmarked, every other field as it stands); Operation 10 (frame: where the favorite stands in unmarked, the call writes nothing); Operation 12 (answer: ok, in every branch); answer: ok (Unmark's signature block)
 */
export function unmark (rt: any, reads: any, personReference: string, itemReference: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (
      rt.isBlank (personReference),
      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (personReference), rt.stringCap)),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidPersonReference"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isMalformed (personReference),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidPersonReference"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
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
          () => (() => {
            const lookupFavorite = $mod_core_lib_lists.find (
              (r: any) => $mod_core_lib_logic.and (
                $mod_core_lib_equality.equal (r.personReference, personReference),
                $mod_core_lib_equality.equal (r.itemReference, itemReference)),
              reads.favorites);
            return $mod_core_lib_optionals.match (
              lookupFavorite,
              () => ({
                tag : "right",
                value : {
                  answer : "ok",
                  writes : ([] as any)}} as any),
              (favorite: any) => $mod_core_lib_logic.ifElse (
                $mod_core_lib_equality.equal (favorite.status, ({
                  tag : "marked"} as any)),
                () => (() => {
                  const changedFavorite = {
                    personReference : favorite.personReference,
                    itemReference : favorite.itemReference,
                    firstMarkedInstant : favorite.firstMarkedInstant,
                    status : ({
                      tag : "unmarked"} as any)};
                  return ({
                    tag : "right",
                    value : {
                      answer : "ok",
                      writes : [({
                        tag : "record",
                        value : changedFavorite} as any)]}} as any);
                }) (),
                () => ({
                  tag : "right",
                  value : {
                    answer : "ok",
                    writes : ([] as any)}} as any)));
          }) ()))));
}
