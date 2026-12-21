// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/ordering.idd by tools/grace/lower_actions.py
 */

import type * as $type_ordering from "./ordering.js";
import type * as $type_ordering_seam from "./ordering_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_math from "./core/overlay/typescript/lib/math.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";

/**
 * Move Item (move_item): Execution Contract Input 3 (guard, invalid-request); Operation 1 (guard, invalid-id); Operation 3 (guard, unknown-item: the lookup by key); Operation 4 (guard, invalid-place); Operation 12 (split: where it holds the call answers place and writes nothing); Operation 10 (answer: the place of the entry the call leaves); Ordering 3 (effect, replace); Ordering 1 (the run: Ordering 3 carries the entry to the place, the others keep their order); answer: place (Move Item's signature block); Operation 12 (frame: Operation 12's branch writes nothing)
 */
export function moveItem (
  rt: $type_ordering_seam.Runtime,
  reads: $type_ordering_seam.Read,
  sequenceKey: string,
  itemId: string,
  destination: number) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (
      $mod_core_lib_logic.or (rt.isMalformed (sequenceKey), rt.isMalformed (itemId)),
      $mod_core_lib_logic.and ($mod_core_lib_logic.not (rt.isBlankInt (destination)), rt.isMalformedInt (destination))),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.or (rt.isBlank (sequenceKey), rt.isBlank (itemId)),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidId"} as any)} as any),
      () => (() => {
        const lookupEntry = $mod_core_lib_lists.find (
          (r: any) => $mod_core_lib_logic.and ($mod_core_lib_equality.equal (r.sequenceKey, sequenceKey), $mod_core_lib_equality.equal (r.itemId, itemId)),
          reads.entries);
        return $mod_core_lib_optionals.match (
          lookupEntry,
          () => ({
            tag : "left",
            value : ({
              tag : "unknownItem"} as any)} as any),
          (entry: any) => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_logic.and (
              $mod_core_lib_ordering.gte (destination, 1),
              $mod_core_lib_ordering.lte (
                destination,
                $mod_core_lib_lists.length ($mod_core_lib_lists.sortBy (
                  (r: any) => r.place,
                  $mod_core_lib_lists.filter ((r: any) => $mod_core_lib_equality.equal (r.sequenceKey, sequenceKey), reads.entries)))))),
            () => ({
              tag : "left",
              value : ({
                tag : "invalidPlace"} as any)} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_equality.equal (destination, entry.place),
              () => ({
                tag : "right",
                value : {
                  answer : entry.place,
                  writes : ([] as any)}} as any),
              () => (() => {
                const changedEntry = {
                  itemId : entry.itemId,
                  place : destination,
                  sequenceKey : entry.sequenceKey};
                return ({
                  tag : "right",
                  value : {
                    answer : changedEntry.place,
                    writes : $mod_core_lib_lists.concat2 (
                      ([] as any),
                      (() => {
                        const others = $mod_core_lib_lists.sortBy (
                          (r: any) => r.place,
                          $mod_core_lib_lists.filter (
                            (r: any) => $mod_core_lib_logic.and (
                              $mod_core_lib_equality.equal (r.sequenceKey, entry.sequenceKey),
                              $mod_core_lib_logic.not ($mod_core_lib_logic.and (
                                $mod_core_lib_equality.equal (r.sequenceKey, entry.sequenceKey),
                                $mod_core_lib_equality.equal (r.itemId, entry.itemId)))),
                            reads.entries));
                        return (() => {
                          const moved = $mod_core_lib_lists.concat2 (
                            $mod_core_lib_lists.concat2 ($mod_core_lib_lists.take ($mod_core_lib_math.sub (destination, 1), others), [entry]),
                            $mod_core_lib_lists.drop ($mod_core_lib_math.sub (destination, 1), others));
                          return $mod_core_lib_lists.concat ($mod_core_lib_lists.zipWith (
                            (r: any, n: any) => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_equality.equal (r.place, n),
                              () => ([] as any),
                              () => [({
                                tag : "record",
                                value : {
                                  itemId : r.itemId,
                                  place : n,
                                  sequenceKey : r.sequenceKey}} as any)]),
                            moved,
                            $mod_core_lib_math.range (1, $mod_core_lib_math.add (1, $mod_core_lib_lists.length (moved)))));
                        }) ();
                      }) ())}} as any);
              }) ())));
      }) ()));
}

/**
 * Place Item (place_item): Execution Contract Input 3 (guard, invalid-request); Operation 1 (guard, invalid-id); Operation 9 (split: the lookup by key; where an entry carries the sequence key and item id the call answers it as it stands and writes nothing); Operation 2 (answer: the place of the entry the call addresses or records); Ordering 2 (effect, record); Execution Contract Input 4 (item id: the input of its name); Execution Contract Input 4 (sequence key: the input of its name); Ordering 1 (the run: a new entry at Ordering 2's place, after every other); answer: place (Place Item's signature block); Operation 9 (frame: Operation 9's branch writes nothing)
 */
export function placeItem (rt: $type_ordering_seam.Runtime, reads: $type_ordering_seam.Read, sequenceKey: string, itemId: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (rt.isMalformed (sequenceKey), rt.isMalformed (itemId)),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.or (rt.isBlank (sequenceKey), rt.isBlank (itemId)),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidId"} as any)} as any),
      () => (() => {
        const lookupEntry = $mod_core_lib_lists.find (
          (r: any) => $mod_core_lib_logic.and ($mod_core_lib_equality.equal (r.sequenceKey, sequenceKey), $mod_core_lib_equality.equal (r.itemId, itemId)),
          reads.entries);
        return $mod_core_lib_optionals.match (
          lookupEntry,
          () => (() => {
            const newEntry = {
              itemId : itemId,
              place : $mod_core_lib_math.add (
                $mod_core_lib_lists.length ($mod_core_lib_lists.sortBy (
                  (r: any) => r.place,
                  $mod_core_lib_lists.filter ((r: any) => $mod_core_lib_equality.equal (r.sequenceKey, sequenceKey), reads.entries))),
                1),
              sequenceKey : sequenceKey};
            return ({
              tag : "right",
              value : {
                answer : newEntry.place,
                writes : [({
                  tag : "record",
                  value : newEntry} as any)]}} as any);
          }) (),
          (entry: any) => ({
            tag : "right",
            value : {
              answer : entry.place,
              writes : ([] as any)}} as any));
      }) ()));
}

/**
 * Read Order (read_order): Operation 13 (scope: the entries carrying the sequence key the call carries); Operation 6 (answer: every entry's item id, by place, rising); Operation 7 (answer: an empty list where no entry carries the sequence key, by form: the scope's filter answers none); Operation 8 (frame: the read writes nothing); answer: items(item_id) (Read Order's signature block)
 */
export function readOrder (rt: $type_ordering_seam.Runtime, reads: $type_ordering_seam.Read, sequenceKey: string) : any {
  return ({
    tag : "right",
    value : {
      answer : $mod_core_lib_lists.map (
        (t: any) => t.itemId,
        $mod_core_lib_lists.sortBy (
          (o: any) => o.place,
          $mod_core_lib_lists.filter ((t: any) => $mod_core_lib_equality.equal (t.sequenceKey, sequenceKey), reads.entries))),
      writes : ([] as any)}} as any);
}

/**
 * Remove Item (remove_item): Execution Contract Input 3 (guard, invalid-request); Operation 1 (guard, invalid-id); Operation 11 (split: the lookup by key; where no entry carries the sequence key and item id the call answers ok and writes nothing); Operation 5 (answer: ok); Ordering 4 (effect, take out); Ordering 1 (the run: the sequence closes, the others keep their order); answer: ok (Remove Item's signature block); Operation 11 (frame: Operation 11's branch writes nothing)
 */
export function removeItem (rt: $type_ordering_seam.Runtime, reads: $type_ordering_seam.Read, sequenceKey: string, itemId: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (rt.isMalformed (sequenceKey), rt.isMalformed (itemId)),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.or (rt.isBlank (sequenceKey), rt.isBlank (itemId)),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidId"} as any)} as any),
      () => (() => {
        const lookupEntry = $mod_core_lib_lists.find (
          (r: any) => $mod_core_lib_logic.and ($mod_core_lib_equality.equal (r.sequenceKey, sequenceKey), $mod_core_lib_equality.equal (r.itemId, itemId)),
          reads.entries);
        return $mod_core_lib_optionals.match (
          lookupEntry,
          () => ({
            tag : "right",
            value : {
              answer : "ok",
              writes : ([] as any)}} as any),
          (entry: any) => ({
            tag : "right",
            value : {
              answer : "ok",
              writes : $mod_core_lib_lists.concat2 (
                [({
                  tag : "takeOut",
                  value : entry} as any)],
                (() => {
                  const closed = $mod_core_lib_lists.sortBy (
                    (r: any) => r.place,
                    $mod_core_lib_lists.filter (
                      (r: any) => $mod_core_lib_logic.and (
                        $mod_core_lib_equality.equal (r.sequenceKey, entry.sequenceKey),
                        $mod_core_lib_logic.not ($mod_core_lib_logic.and (
                          $mod_core_lib_equality.equal (r.sequenceKey, entry.sequenceKey),
                          $mod_core_lib_equality.equal (r.itemId, entry.itemId)))),
                      reads.entries));
                  return $mod_core_lib_lists.concat ($mod_core_lib_lists.zipWith (
                    (r: any, n: any) => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_equality.equal (r.place, n),
                      () => ([] as any),
                      () => [({
                        tag : "record",
                        value : {
                          itemId : r.itemId,
                          place : n,
                          sequenceKey : r.sequenceKey}} as any)]),
                    closed,
                    $mod_core_lib_math.range (1, $mod_core_lib_math.add (1, $mod_core_lib_lists.length (closed)))));
                }) ())}} as any));
      }) ()));
}

/**
 * Remove Item Everywhere (remove_item_everywhere): Execution Contract Input 3 (guard, invalid-request); Operation 1 (guard, invalid-id); Operation 16 (frame: every write is one of a entry of Operation 14's set, so none where the set is empty); Operation 15 (answer: ok); Operation 14 (effect, take out: every entry carrying the item id, every state); Ordering 1 (the run: each sequence a taken entry stood in closes, the others keep their order); answer: ok (Remove Item Everywhere's signature block)
 */
export function removeItemEverywhere (rt: $type_ordering_seam.Runtime, reads: $type_ordering_seam.Read, itemId: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isMalformed (itemId),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isBlank (itemId),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidId"} as any)} as any),
      () => (() => {
        const takenEntries = $mod_core_lib_lists.filter ((r: any) => $mod_core_lib_equality.equal (r.itemId, itemId), reads.entries);
        return ({
          tag : "right",
          value : {
            answer : "ok",
            writes : $mod_core_lib_lists.concat2 (
              $mod_core_lib_lists.concat ($mod_core_lib_lists.map (
                (taken: any) => [({
                  tag : "takeOut",
                  value : taken} as any)],
                takenEntries)),
              $mod_core_lib_lists.concat ($mod_core_lib_lists.map (
                (taken: any) => (() => {
                  const closed = $mod_core_lib_lists.sortBy (
                    (r: any) => r.place,
                    $mod_core_lib_lists.filter (
                      (r: any) => $mod_core_lib_logic.and (
                        $mod_core_lib_equality.equal (r.sequenceKey, taken.sequenceKey),
                        $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find (
                          (x: any) => $mod_core_lib_logic.and ($mod_core_lib_equality.equal (r.sequenceKey, x.sequenceKey), $mod_core_lib_equality.equal (r.itemId, x.itemId)),
                          takenEntries)))),
                      reads.entries));
                  return $mod_core_lib_lists.concat ($mod_core_lib_lists.zipWith (
                    (r: any, n: any) => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_equality.equal (r.place, n),
                      () => ([] as any),
                      () => [({
                        tag : "record",
                        value : {
                          itemId : r.itemId,
                          place : n,
                          sequenceKey : r.sequenceKey}} as any)]),
                    closed,
                    $mod_core_lib_math.range (1, $mod_core_lib_math.add (1, $mod_core_lib_lists.length (closed)))));
                }) (),
                takenEntries)))}} as any);
      }) ()));
}

/**
 * Remove List Sequence (remove_list_sequence): Execution Contract Input 3 (guard, invalid-request); Operation 1 (guard, invalid-id); Operation 19 (frame: every write is one of a entry of Operation 17's set, so none where the set is empty); Operation 18 (answer: ok); Operation 17 (effect, take out: every entry carrying the sequence key, every state); Ordering 1 (the run: each sequence a taken entry stood in closes, the others keep their order); answer: ok (Remove List Sequence's signature block)
 */
export function removeListSequence (rt: $type_ordering_seam.Runtime, reads: $type_ordering_seam.Read, sequenceKey: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isMalformed (sequenceKey),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isBlank (sequenceKey),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidId"} as any)} as any),
      () => (() => {
        const takenEntries = $mod_core_lib_lists.filter ((r: any) => $mod_core_lib_equality.equal (r.sequenceKey, sequenceKey), reads.entries);
        return ({
          tag : "right",
          value : {
            answer : "ok",
            writes : $mod_core_lib_lists.concat2 (
              $mod_core_lib_lists.concat ($mod_core_lib_lists.map (
                (taken: any) => [({
                  tag : "takeOut",
                  value : taken} as any)],
                takenEntries)),
              $mod_core_lib_lists.concat ($mod_core_lib_lists.map (
                (taken: any) => (() => {
                  const closed = $mod_core_lib_lists.sortBy (
                    (r: any) => r.place,
                    $mod_core_lib_lists.filter (
                      (r: any) => $mod_core_lib_logic.and (
                        $mod_core_lib_equality.equal (r.sequenceKey, taken.sequenceKey),
                        $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find (
                          (x: any) => $mod_core_lib_logic.and ($mod_core_lib_equality.equal (r.sequenceKey, x.sequenceKey), $mod_core_lib_equality.equal (r.itemId, x.itemId)),
                          takenEntries)))),
                      reads.entries));
                  return $mod_core_lib_lists.concat ($mod_core_lib_lists.zipWith (
                    (r: any, n: any) => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_equality.equal (r.place, n),
                      () => ([] as any),
                      () => [({
                        tag : "record",
                        value : {
                          itemId : r.itemId,
                          place : n,
                          sequenceKey : r.sequenceKey}} as any)]),
                    closed,
                    $mod_core_lib_math.range (1, $mod_core_lib_math.add (1, $mod_core_lib_lists.length (closed)))));
                }) (),
                takenEntries)))}} as any);
      }) ()));
}
