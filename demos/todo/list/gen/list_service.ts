// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/list.idd by tools/grace/lower_actions.py
 */

import type * as $type_list from "./list.js";
import type * as $type_list_seam from "./list_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";
import * as $mod_core_lib_strings from "./core/overlay/typescript/lib/strings.js";

/**
 * Delete List (delete_list): Execution Contract Input 3 (guard, invalid-request); Operation 1 (guard, invalid-id); Operation 9 (split: the lookup by key; where no list carries the list id the call answers ok and writes nothing); Operation 8 (answer: ok); List 6 (effect, take out); answer: ok (Delete List's signature block); Operation 9 (frame: Operation 9's branch writes nothing)
 */
export function deleteList (rt: $type_list_seam.Runtime, reads: $type_list_seam.Read, listId: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (rt.isMalformed (listId), $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (listId), rt.stringCap)),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isBlank (listId),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidId"} as any)} as any),
      () => (() => {
        const lookupList = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.listId, listId), reads.lists);
        return $mod_core_lib_optionals.match (
          lookupList,
          () => ({
            tag : "right",
            value : {
              answer : "ok",
              writes : ([] as any)}} as any),
          (list: any) => ({
            tag : "right",
            value : {
              answer : "ok",
              writes : [({
                tag : "takeOut",
                value : list.listId} as any)]}} as any));
      }) ()));
}

/**
 * Make List (make_list): Identity 3 (seam: the signature takes no list id); Execution Contract Input 3 (guard, invalid-request); Operation 2 (guard, invalid-name); Operation 3 (guard, invalid-author); Operation 4 (answer: the list id of the record the call leaves); List 1 (effect, give); Execution Contract Input 4 (name: the input of its name); Execution Contract Input 4 (author: the input of its name); answer: list id (Make List's signature block)
 */
export function makeList (rt: $type_list_seam.Runtime, reads: $type_list_seam.Read, name: string, author: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (rt.isMalformed (name), rt.isMalformed (author)),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.or (rt.isBlank (name), $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (name), rt.stringCap)),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidName"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.or (rt.isBlank (author), $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (author), rt.stringCap)),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidAuthor"} as any)} as any),
        () => (() => {
          const newList = {
            name : name,
            author : author,
            listId : reads.allocatedListId};
          return ({
            tag : "right",
            value : {
              answer : newList.listId,
              writes : [({
                tag : "record",
                value : newList} as any)]}} as any);
        }) ())));
}

/**
 * Read List (read_list): Operation 10 (answer: found, the record's name, author); Operation 11 (answer: none, where the lookup by key finds none); Operation 12 (frame: the action writes nothing); answer: found(name, author) | none (Read List's signature block)
 */
export function readList (rt: $type_list_seam.Runtime, reads: $type_list_seam.Read, listId: string) : any {
  const lookupList = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.listId, listId), reads.lists);
  return $mod_core_lib_optionals.match (
    lookupList,
    () => ({
      tag : "right",
      value : {
        answer : ({
          tag : "none"} as any),
        writes : ([] as any)}} as any),
    (list: any) => ({
      tag : "right",
      value : {
        answer : ({
          tag : "found",
          value : {
            name : list.name,
            author : list.author}} as any),
        writes : ([] as any)}} as any));
}

/**
 * Rename List (rename_list): Execution Contract Input 3 (guard, invalid-request); Operation 1 (guard, invalid-id); Operation 2 (guard, invalid-name); Operation 5 (guard, unknown-list: the lookup by key); Operation 7 (split: where it holds the call answers ok and writes nothing); Operation 6 (answer: ok); List 4 (effect, replace); answer: ok (Rename List's signature block); Operation 7 (frame: Operation 7's branch writes nothing)
 */
export function renameList (rt: $type_list_seam.Runtime, reads: $type_list_seam.Read, listId: string, name: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (
      $mod_core_lib_logic.or (rt.isMalformed (listId), rt.isMalformed (name)),
      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (listId), rt.stringCap)),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isBlank (listId),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidId"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.or (rt.isBlank (name), $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (name), rt.stringCap)),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidName"} as any)} as any),
        () => (() => {
          const lookupList = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.listId, listId), reads.lists);
          return $mod_core_lib_optionals.match (
            lookupList,
            () => ({
              tag : "left",
              value : ({
                tag : "unknownList"} as any)} as any),
            (list: any) => $mod_core_lib_logic.ifElse (
              $mod_core_lib_equality.equal (name, list.name),
              () => ({
                tag : "right",
                value : {
                  answer : "ok",
                  writes : ([] as any)}} as any),
              () => (() => {
                const changedList = {
                  name : name,
                  author : list.author,
                  listId : list.listId};
                return ({
                  tag : "right",
                  value : {
                    answer : "ok",
                    writes : [({
                      tag : "record",
                      value : changedList} as any)]}} as any);
              }) ()));
        }) ())));
}
