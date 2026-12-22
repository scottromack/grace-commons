// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/profile.idd by tools/grace/lower_actions.py
 */

import type * as $type_profile from "./profile.js";
import type * as $type_profile_seam from "./profile_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";
import * as $mod_core_lib_strings from "./core/overlay/typescript/lib/strings.js";

/**
 * Create (create): Execution Contract Input 3 (guard, invalid-request); Operation 1 (guard, invalid-actor); Operation 2 (guard, invalid-email); Operation 3 (guard, invalid-user-name); Operation 4 (guard, profile-exists); Operation 5 (guard, email-taken); Operation 9 (answer: ok); Profile 1 (effect, give); Profile 2 (effect, stamp); Operation 6 (effect, record); Operation 7 (effect, the user name where its condition holds; Operation 8 holds where it does not); Operation 8 (effect, the user name where its condition holds; Operation 7 holds where it does not); answer: ok (Create's signature block)
 */
export function create (rt: $type_profile_seam.Runtime, reads: $type_profile_seam.Read, actorId: string, email: string, userName: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (
      $mod_core_lib_logic.or (rt.isMalformed (actorId), rt.isMalformed (email)),
      $mod_core_lib_logic.and ($mod_core_lib_logic.not (rt.isBlank (userName)), rt.isMalformed (userName))),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isBlank (actorId),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidActor"} as any)} as any),
      () => (() => {
        const normalizedEmail = rt.normalizeEmail (email);
        return $mod_core_lib_logic.ifElse (
          $mod_core_lib_logic.or (
            $mod_core_lib_logic.not (rt.inValidEmails (normalizedEmail)),
            $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (normalizedEmail), rt.emailCap)),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidEmail"} as any)} as any),
          () => (() => {
            const trimmedUserName = rt.trim (userName);
            return $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (trimmedUserName), rt.userNameCap),
              () => ({
                tag : "left",
                value : ({
                  tag : "invalidUserName"} as any)} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.actorId, actorId), reads.profiles)),
                () => ({
                  tag : "left",
                  value : ({
                    tag : "profileExists"} as any)} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.email, normalizedEmail), reads.profiles)),
                  () => ({
                    tag : "left",
                    value : ({
                      tag : "emailTaken"} as any)} as any),
                  () => (() => {
                    const newProfile = {
                      actorId : actorId,
                      email : normalizedEmail,
                      userName : $mod_core_lib_logic.ifElse (
                        $mod_core_lib_logic.not (rt.isBlank (trimmedUserName)),
                        () => ({
                          tag : "given",
                          value : trimmedUserName} as any),
                        () => ({
                          tag : "none"} as any)),
                      creationInstant : reads.now};
                    return ({
                      tag : "right",
                      value : {
                        answer : "ok",
                        writes : [({
                          tag : "record",
                          value : newProfile} as any)]}} as any);
                  }) ())));
          }) ());
      }) ()));
}

/**
 * Destroy (destroy): Execution Contract Input 3 (guard, invalid-request); Operation 1 (guard, invalid-actor); Profile 6 (effect, erase: every version of the profile the lookup by key finds); Operation 21 (answer: destroyed, carrying the actor id, where it erases); Operation 24 (answer: none, where the lookup by key finds none); Operation 22 (frame: where the lookup by key finds none the call writes nothing); answer: destroyed(actor_id) | none (Destroy's signature block)
 */
export function destroy (rt: $type_profile_seam.Runtime, reads: $type_profile_seam.Read, actorId: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isMalformed (actorId),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isBlank (actorId),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidActor"} as any)} as any),
      () => (() => {
        const lookupProfile = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.actorId, actorId), reads.profiles);
        return $mod_core_lib_optionals.match (
          lookupProfile,
          () => ({
            tag : "right",
            value : {
              answer : ({
                tag : "none"} as any),
              writes : ([] as any)}} as any),
          (profile: any) => ({
            tag : "right",
            value : {
              answer : ({
                tag : "destroyed",
                value : {
                  actorId : actorId}} as any),
              writes : [({
                tag : "erase",
                value : profile} as any)]}} as any));
      }) ()));
}

/**
 * Find By Email (find_by_email): Operation 18 (answer: found, carrying owner, user name, display name, creation instant, where the lookup by the email finds the profile); Operation 19 (answer: none, where the lookup finds none, or where the call's value is malformed, before the lookup); Operation 20 (frame: the action writes nothing); Identity 2 (the lookup by the email, which Invariant's `MUST NOT share` keeps to one); answer: found(actor_id, user_name, display_name, creation_instant) | none (Find By Email's signature block)
 */
export function findByEmail (rt: $type_profile_seam.Runtime, reads: $type_profile_seam.Read, email: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isMalformed (email),
    () => ({
      tag : "right",
      value : {
        answer : ({
          tag : "none"} as any),
        writes : ([] as any)}} as any),
    () => (() => {
      const normalizedEmail = rt.normalizeEmail (email);
      const lookupProfile = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.email, normalizedEmail), reads.profiles);
      return $mod_core_lib_optionals.match (
        lookupProfile,
        () => ({
          tag : "right",
          value : {
            answer : ({
              tag : "none"} as any),
            writes : ([] as any)}} as any),
        (profile: any) => ({
          tag : "right",
          value : {
            answer : ({
              tag : "found",
              value : {
                actorId : profile.actorId,
                userName : profile.userName,
                displayName : $mod_core_lib_optionals.match (profile.userName, () => profile.email, (x: any) => x),
                creationInstant : profile.creationInstant}} as any),
            writes : ([] as any)}} as any));
    }) ());
}

/**
 * Read Profile (read_profile): Operation 15 (answer: found, carrying email, user name, display name, creation instant, where the lookup by the owner finds the profile); Operation 16 (answer: none, where the lookup finds none); Operation 17 (frame: the action writes nothing); answer: found(email, user_name, display_name, creation_instant) | none (Read Profile's signature block)
 */
export function readProfile (rt: $type_profile_seam.Runtime, reads: $type_profile_seam.Read, actorId: string) : any {
  const lookupProfile = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.actorId, actorId), reads.profiles);
  return $mod_core_lib_optionals.match (
    lookupProfile,
    () => ({
      tag : "right",
      value : {
        answer : ({
          tag : "none"} as any),
        writes : ([] as any)}} as any),
    (profile: any) => ({
      tag : "right",
      value : {
        answer : ({
          tag : "found",
          value : {
            email : profile.email,
            userName : profile.userName,
            displayName : $mod_core_lib_optionals.match (profile.userName, () => profile.email, (x: any) => x),
            creationInstant : profile.creationInstant}} as any),
        writes : ([] as any)}} as any));
}

/**
 * Set User Name (set_user_name): Execution Contract Input 3 (guard, invalid-request); Operation 1 (guard, invalid-actor); Operation 3 (guard, invalid-user-name); Operation 10 (guard, unknown-profile: the lookup by key); Operation 14 (answer: ok); Operation 11 (effect, the user name, where its condition holds); Operation 12 (effect, the user name, where its condition holds); Operation 13 (frame: its condition excludes every effect's, and the call writes only where an effect's holds); Operation 23 (frame: its condition excludes every effect's, and the call writes only where an effect's holds); answer: ok (Set User Name's signature block)
 */
export function setUserName (rt: $type_profile_seam.Runtime, reads: $type_profile_seam.Read, actorId: string, userName: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (rt.isMalformed (actorId), rt.isMalformed (userName)),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isBlank (actorId),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidActor"} as any)} as any),
      () => (() => {
        const trimmedUserName = rt.trim (userName);
        return $mod_core_lib_logic.ifElse (
          $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (trimmedUserName), rt.userNameCap),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidUserName"} as any)} as any),
          () => (() => {
            const lookupProfile = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.actorId, actorId), reads.profiles);
            return $mod_core_lib_optionals.match (
              lookupProfile,
              () => ({
                tag : "left",
                value : ({
                  tag : "unknownProfile"} as any)} as any),
              (profile: any) => (() => {
                const changedProfile = {
                  actorId : profile.actorId,
                  email : profile.email,
                  userName : $mod_core_lib_logic.ifElse (
                    $mod_core_lib_logic.and (
                      $mod_core_lib_logic.not (rt.isBlank (trimmedUserName)),
                      $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                        ({
                          tag : "given",
                          value : trimmedUserName} as any),
                        profile.userName))),
                    () => ({
                      tag : "given",
                      value : trimmedUserName} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_logic.and (rt.isBlank (trimmedUserName), $mod_core_lib_optionals.isGiven (profile.userName)),
                      () => ({
                        tag : "none"} as any),
                      () => profile.userName)),
                  creationInstant : profile.creationInstant};
                return ({
                  tag : "right",
                  value : {
                    answer : "ok",
                    writes : $mod_core_lib_logic.ifElse (
                      $mod_core_lib_logic.or (
                        $mod_core_lib_logic.and (
                          $mod_core_lib_logic.not (rt.isBlank (trimmedUserName)),
                          $mod_core_lib_logic.not ($mod_core_lib_equality.equal (
                            ({
                              tag : "given",
                              value : trimmedUserName} as any),
                            profile.userName))),
                        $mod_core_lib_logic.and (rt.isBlank (trimmedUserName), $mod_core_lib_optionals.isGiven (profile.userName))),
                      () => [({
                        tag : "record",
                        value : changedProfile} as any)],
                      () => ([] as any))}} as any);
              }) ());
          }) ());
      }) ()));
}
