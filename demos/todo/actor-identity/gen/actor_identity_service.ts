// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/actor-identity.idd by tools/grace/lower_actions.py
 */

import type * as $type_actor_identity from "./actor_identity.js";
import type * as $type_actor_identity_seam from "./actor_identity_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";
import * as $mod_core_lib_strings from "./core/overlay/typescript/lib/strings.js";

/**
 * Attest (attest): Operation 6 (guard, invalid-request); Operation 7 (guard, invalid-request); Operation 8 (guard, invalid-request); Operation 37 (guard, invalid-request); Execution Contract Input 3 (guard, invalid-request); Operation 33 (guard, registry-unavailable); Operation 40 (guard, mechanism-unavailable); Operation 9 (guard, invalid-credential); Operation 31 (guard, invalid-credential); Operation 36 (guard, invalid-credential); Operation 13 (frame: no input of Attest and no field of the Read carries the action content); Operation 4 (answer: the attestation id of the record the call leaves); Operation 1 (effect, record); Operation 2 (effect, record); Operation 3 (effect, stamp); Operation 5 (effect, consume: used at the seam, no field written from the credential); Operation 38 (effect, record); Operation 39 (effect, record); answer: attestation id (Attest's signature block)
 */
export function attest (
  rt: $type_actor_identity_seam.Runtime,
  reads: $type_actor_identity_seam.Read,
  actionRef: string,
  actorRef: string,
  credential: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isBlank (actionRef),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isBlank (actorRef),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        rt.isBlank (credential),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidRequest"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_logic.or (
            $mod_core_lib_logic.or (
              $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (actionRef), rt.stringCap),
              $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (actorRef), rt.stringCap)),
            $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (credential), rt.stringCap)),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidRequest"} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.or ($mod_core_lib_logic.or (rt.isMalformed (actionRef), rt.isMalformed (actorRef)), rt.isMalformed (credential)),
            () => ({
              tag : "left",
              value : ({
                tag : "invalidRequest"} as any)} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_equality.equal (reads.registryAnswer, ({
                tag : "unreachable"} as any)),
              () => ({
                tag : "left",
                value : ({
                  tag : "registryUnavailable"} as any)} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.and (
                  $mod_core_lib_equality.equal (reads.registryAnswer, ({
                    tag : "material"} as any)),
                  $mod_core_lib_equality.equal (reads.credentialCheck, ({
                    tag : "unavailable"} as any))),
                () => ({
                  tag : "left",
                  value : ({
                    tag : "mechanismUnavailable"} as any)} as any),
                () => $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.and (
                    $mod_core_lib_equality.equal (reads.registryAnswer, ({
                      tag : "material"} as any)),
                    $mod_core_lib_equality.equal (reads.credentialCheck, ({
                      tag : "failed"} as any))),
                  () => ({
                    tag : "left",
                    value : ({
                      tag : "invalidCredential"} as any)} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_equality.equal (reads.registryAnswer, ({
                      tag : "unknownActor"} as any)),
                    () => ({
                      tag : "left",
                      value : ({
                        tag : "invalidCredential"} as any)} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_optionals.match (
                        reads.revocationStatusRevokedFrom,
                        () => false,
                        (from_: any) => $mod_core_lib_logic.not ($mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (from_)))),
                      () => ({
                        tag : "left",
                        value : ({
                          tag : "invalidCredential"} as any)} as any),
                      () => (() => {
                        const newAttestation = {
                          actionRef : actionRef,
                          actorRef : actorRef,
                          proof : reads.proof,
                          attestedAt : reads.now,
                          attestationId : reads.allocatedAttestationId};
                        return ({
                          tag : "right",
                          value : {
                            answer : newAttestation.attestationId,
                            writes : [({
                              tag : "record",
                              value : newAttestation} as any)]}} as any);
                      }) ()))))))))));
}

/**
 * Mint Actor Id (mint_actor_id): Identity 12 (seam: the signature takes no actor id); Operation 52 (guard, invalid-request); Execution Contract Input 3 (guard, invalid-request); Operation 43 (effect: one actor written, carrying the actor id the host allocated); Operation 53 (effect: the actor type the call supplies recorded in the actor's actor type); Operation 54 (effect: a blank actor type is recorded as the default, human); Operation 44 (answer: the actor id the host allocated for the call); storage-failure (Execution Contract Read 4: the runner answers it where the commit fails); answer: actor id (Mint Actor Id's signature block)
 */
export function mintActorId (rt: $type_actor_identity_seam.Runtime, reads: $type_actor_identity_seam.Read, actorType: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.and (
      $mod_core_lib_logic.not (rt.isBlank (actorType)),
      $mod_core_lib_logic.not ($mod_core_lib_logic.or ($mod_core_lib_equality.equal (actorType, "human"), $mod_core_lib_equality.equal (actorType, "ai")))),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.and ($mod_core_lib_logic.not (rt.isBlank (actorType)), rt.isMalformed (actorType)),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => ({
        tag : "right",
        value : {
          answer : reads.allocatedActorId,
          writes : [({
            tag : "actor",
            value : {
              actorId : reads.allocatedActorId,
              actorType : $mod_core_lib_logic.ifElse (rt.isBlank (actorType), () => "human", () => actorType)}} as any)]}} as any)));
}

/**
 * Read (read): Operation 28 (answer: each record whole); Operation 29 (frame: the query writes nothing); Operation 27 (answer: admits the records it names); Execution Contract Read 5 (the order the page names: attestation instant, then attestation id); answer: every attestation (Read's signature block)
 */
export function read (rt: $type_actor_identity_seam.Runtime, reads: $type_actor_identity_seam.Read) : any {
  return ({
    tag : "right",
    value : {
      answer : $mod_core_lib_lists.sortBy (
        (o: any) => rt.instantKey (o.attestedAt),
        $mod_core_lib_lists.sortBy ((o: any) => o.attestationId, $mod_core_lib_lists.filter ((t: any) => true, reads.attestations))),
      writes : ([] as any)}} as any);
}

/**
 * Read Actor (read_actor): Operation 46 (guard, not-known: the lookup by the actor id in the actors); Operation 47 (answer: the actor found, every field it carries); Operation 48 (frame: the action writes nothing); answer: actor (Read Actor's signature block)
 */
export function readActor (rt: $type_actor_identity_seam.Runtime, reads: $type_actor_identity_seam.Read, actorId: string) : any {
  return $mod_core_lib_optionals.match (
    $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.actorId, actorId), reads.actors),
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (actor: any) => ({
      tag : "right",
      value : {
        answer : actor,
        writes : ([] as any)}} as any));
}

/**
 * Read Attestation (read_attestation): Operation 49 (answer: attestation, the attestation); Operation 50 (answer: none, where the lookup by key finds none; a blank or malformed attestation id included, which the lookup admits to no record); Operation 51 (frame: the action writes nothing); answer: attestation | none (Read Attestation's signature block)
 */
export function readAttestation (rt: $type_actor_identity_seam.Runtime, reads: $type_actor_identity_seam.Read, attestationId: string) : any {
  const lookupAttestation = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.attestationId, attestationId), reads.attestations);
  return $mod_core_lib_optionals.match (
    lookupAttestation,
    () => ({
      tag : "right",
      value : {
        answer : ({
          tag : "none"} as any),
        writes : ([] as any)}} as any),
    (attestation: any) => ({
      tag : "right",
      value : {
        answer : ({
          tag : "attestation",
          value : attestation} as any),
        writes : ([] as any)}} as any));
}

/**
 * Verify (verify): Operation 15 (answer: not-known, where the lookup by key finds none); Operation 14 (the answer type: exactly the arms verified, failed-verification, not-known); Verification caching 5 (no call: the build keeps no verification result, which Verification caching 1 lets it keep or not, so none EXISTS); Operation 32 (ONLY IF: Operation 19, every rule answering verified, carries it; no verification result is cached, so its IF holds of every call); Operation 16 (answer: failed-verification(actor-unknown-in-registry) where it holds on the found attestation, in page order); Operation 17 (answer: failed-verification(registry-unavailable) where it holds on the found attestation, in page order); Operation 18 (answer: failed-verification(proof-invalid) where it holds on the found attestation, in page order; its clause on a cached result holds of every call); Operation 19 (answer: verified where it holds on the found attestation, in page order; its clause on a cached result holds of every call); Operation 41 (answer: failed-verification(mechanism-unavailable) where it holds on the found attestation, in page order; its clause on a cached result holds of every call; the last, standing where no earlier rule holds, every combination of proof check and registry answer answered); Operation 21 (seam: the host reads it in the proof check it injects, Term proof check); Operation 42 (seam: the host reads it in the proof check it injects, Term proof check); Operation 20 (frame: the action writes nothing); answer: verified | failed-verification(verification failure) | not-known (Verify's signature block)
 */
export function verify (rt: $type_actor_identity_seam.Runtime, reads: $type_actor_identity_seam.Read, attestationId: string) : any {
  const lookupAttestation = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.attestationId, attestationId), reads.attestations);
  return $mod_core_lib_optionals.match (
    lookupAttestation,
    () => ({
      tag : "right",
      value : {
        answer : ({
          tag : "notKnown"} as any),
        writes : ([] as any)}} as any),
    (attestation: any) => $mod_core_lib_logic.ifElse (
      $mod_core_lib_equality.equal (reads.registryAnswer, ({
        tag : "unknownActor"} as any)),
      () => ({
        tag : "right",
        value : {
          answer : ({
            tag : "failedVerification",
            value : ({
              tag : "actorUnknownInRegistry"} as any)} as any),
          writes : ([] as any)}} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_equality.equal (reads.registryAnswer, ({
          tag : "unreachable"} as any)),
        () => ({
          tag : "right",
          value : {
            answer : ({
              tag : "failedVerification",
              value : ({
                tag : "registryUnavailable"} as any)} as any),
            writes : ([] as any)}} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_logic.and (
            $mod_core_lib_equality.equal (reads.registryAnswer, ({
              tag : "material"} as any)),
            $mod_core_lib_equality.equal (reads.proofCheck, ({
              tag : "failed"} as any))),
          () => ({
            tag : "right",
            value : {
              answer : ({
                tag : "failedVerification",
                value : ({
                  tag : "proofInvalid"} as any)} as any),
              writes : ([] as any)}} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.and (
              $mod_core_lib_equality.equal (reads.registryAnswer, ({
                tag : "material"} as any)),
              $mod_core_lib_equality.equal (reads.proofCheck, ({
                tag : "held"} as any))),
            () => ({
              tag : "right",
              value : {
                answer : ({
                  tag : "verified"} as any),
                writes : ([] as any)}} as any),
            () => ({
              tag : "right",
              value : {
                answer : ({
                  tag : "failedVerification",
                  value : ({
                    tag : "mechanismUnavailable"} as any)} as any),
                writes : ([] as any)}} as any))))));
}
