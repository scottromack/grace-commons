// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/credential.idd by tools/grace/lower_actions.py
 */

import type * as $type_credential from "./credential.js";
import type * as $type_credential_seam from "./credential_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";
import * as $mod_core_lib_strings from "./core/overlay/typescript/lib/strings.js";

/**
 * Read (read): Operation 51 (answer: every credential the filter matches, by Term filter); Operation 52 (answer: the effective status of each answered credential, from its Term); Operation 73 (answer: no credentials: a case Term filter cites, where its matcher holds of no credential); Operation 83 (answer: no credentials: a case Term filter cites, where its matcher holds of no credential); Operation 53 (frame: the answer's type holds no verifier); Operation 54 (frame: the read writes nothing); Operation 69 (the order: registration instant, then credential id, rising; instants as instants); answer: the matching credentials (Read's signature block)
 */
export function read (rt: $type_credential_seam.Runtime, reads: $type_credential_seam.Read, filter: $type_credential_seam.Filter) : any {
  return ({
    tag : "right",
    value : {
      answer : $mod_core_lib_lists.map (
        (t: any) => ({
          credentialId : t.credentialId,
          principalRef : t.principalRef,
          credentialType : t.credentialType,
          presentedId : t.presentedId,
          credentialName : t.credentialName,
          status : t.status,
          registeredAt : t.registeredAt,
          expiresAt : t.expiresAt,
          rotatedAt : t.rotatedAt,
          successorCredentialId : t.successorCredentialId,
          revokedAt : t.revokedAt,
          revokedByRef : t.revokedByRef,
          revocationReason : t.revocationReason,
          effectiveStatus : $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.and (
              $mod_core_lib_equality.equal (t.status, ({
                tag : "active"} as any)),
              $mod_core_lib_optionals.match (
                t.expiresAt,
                () => false,
                (e: any) => $mod_core_lib_logic.not ($mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (e))))),
            () => "expired",
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_equality.equal (t.status, ({
                tag : "active"} as any)),
              () => "active",
              () => $mod_core_lib_logic.ifElse ($mod_core_lib_equality.equal (t.status, ({
                tag : "rotated"} as any)), () => "rotated", () => "revoked")))}),
        $mod_core_lib_lists.sortBy (
          (o: any) => rt.instantKey (o.registeredAt),
          $mod_core_lib_lists.sortBy (
            (o: any) => o.credentialId,
            $mod_core_lib_lists.filter (
              (t: any) => $mod_core_lib_logic.or (
                $mod_core_lib_logic.or (
                  $mod_core_lib_logic.and ($mod_core_lib_equality.equal (t.status, ({
                    tag : "active"} as any)), rt.credentialFilterMatches (filter, t)),
                  $mod_core_lib_logic.and ($mod_core_lib_equality.equal (t.status, ({
                    tag : "rotated"} as any)), rt.credentialFilterMatches (filter, t))),
                $mod_core_lib_logic.and ($mod_core_lib_equality.equal (t.status, ({
                  tag : "revoked"} as any)), rt.credentialFilterMatches (filter, t))),
              reads.credentials)))),
      writes : ([] as any)}} as any);
}

/**
 * Register (register): Composition note 12 (the caller's: every call of Register MUST come ONLY AFTER authenticating an authorized caller); Operation 1 (guard, invalid-request); Operation 2 (guard, invalid-request); Operation 3 (guard, invalid-request); Operation 90 (guard, invalid-request); Operation 4 (guard, invalid-request); Operation 5 (guard, invalid-request); Operation 66 (guard, invalid-request); Operation 80 (guard, invalid-request); Operation 87 (guard, invalid-request); String 7 (guard, invalid-request); Execution Contract Input 3 (guard, invalid-request); Operation 6 (guard, duplicate-active-credential); Operation 17 (frame: no field of the credential carries the credential material and no effect of Register writes it; the verifier is what is kept); Operation 16 (answer: the credential id of the record the call leaves); Operation 9 (effect, assign: the credential id the host allocates at the seam); Operation 10 (effect, record: principal reference, credential type, presented id); Operation 91 (effect, record); Operation 14 (effect, record: registration instant); Operation 15 (effect, stand); Operation 85 (effect, no expiry instant where the call carries no expiry); Operation 12 (effect, the expiry instant as the call supplies it); Operation 13 (effect, the expiry instant where none is supplied: now plus the default validity); Operation 11 (effect, the verifier where its condition holds; none where it does not); answer: credential id (Register's signature block)
 */
export function register (
  rt: $type_credential_seam.Runtime,
  reads: $type_credential_seam.Read,
  principalRef: string,
  credentialType: string,
  presentedId: string,
  credentialMaterial: string,
  credentialName: string,
  expiresAt: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isBlank (principalRef),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.and (
        $mod_core_lib_logic.not ($mod_core_lib_equality.equal (reads.derivationFunction, ({
          tag : "noFunction"} as any))),
        rt.inEmptyMaterial (credentialMaterial)),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        rt.isBlank (credentialType),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidRequest"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          rt.isBlank (presentedId),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidRequest"} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not (reads.checkFunctionNamed),
            () => ({
              tag : "left",
              value : ({
                tag : "invalidRequest"} as any)} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.and (
                $mod_core_lib_logic.and (
                  $mod_core_lib_logic.not (rt.isBlank (expiresAt)),
                  $mod_core_lib_logic.not ($mod_core_lib_equality.equal (expiresAt, rt.noExpiry))),
                $mod_core_lib_logic.not ($mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (expiresAt)))),
              () => ({
                tag : "left",
                value : ({
                  tag : "invalidRequest"} as any)} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_equality.equal (reads.derivationFunction, ({
                  tag : "refused"} as any)),
                () => ({
                  tag : "left",
                  value : ({
                    tag : "invalidRequest"} as any)} as any),
                () => $mod_core_lib_logic.ifElse (
                  rt.isMalformed (expiresAt),
                  () => ({
                    tag : "left",
                    value : ({
                      tag : "invalidRequest"} as any)} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_logic.and (
                      rt.isBlank (expiresAt),
                      $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven (rt.defaultValidityFor (credentialType)))),
                    () => ({
                      tag : "left",
                      value : ({
                        tag : "invalidRequest"} as any)} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_logic.or (
                        $mod_core_lib_logic.or (
                          $mod_core_lib_logic.or (
                            $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (principalRef), rt.lengthBound),
                            $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (credentialType), rt.lengthBound)),
                          $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (presentedId), rt.lengthBound)),
                        $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (credentialName), rt.lengthBound)),
                      () => ({
                        tag : "left",
                        value : ({
                          tag : "invalidRequest"} as any)} as any),
                      () => $mod_core_lib_logic.ifElse (
                        $mod_core_lib_logic.or (
                          $mod_core_lib_logic.or (
                            $mod_core_lib_logic.or (
                              $mod_core_lib_logic.or (rt.isMalformed (principalRef), rt.isMalformed (credentialType)),
                              rt.isMalformed (presentedId)),
                            $mod_core_lib_logic.and ($mod_core_lib_logic.not (rt.isBlank (credentialMaterial)), rt.isMalformed (credentialMaterial))),
                          $mod_core_lib_logic.and ($mod_core_lib_logic.not (rt.isBlank (credentialName)), rt.isMalformed (credentialName))),
                        () => ({
                          tag : "left",
                          value : ({
                            tag : "invalidRequest"} as any)} as any),
                        () => $mod_core_lib_logic.ifElse (
                          $mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find (
                            (r: any) => $mod_core_lib_logic.and (
                              $mod_core_lib_equality.equal (r.presentedId, presentedId),
                              $mod_core_lib_logic.and (
                                $mod_core_lib_equality.equal (r.credentialType, credentialType),
                                $mod_core_lib_logic.and (
                                  $mod_core_lib_equality.equal (r.status, ({
                                    tag : "active"} as any)),
                                  $mod_core_lib_optionals.match (r.expiresAt, () => true, (e: any) => $mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (e)))))),
                            reads.credentials)),
                          () => ({
                            tag : "left",
                            value : ({
                              tag : "duplicateActiveCredential"} as any)} as any),
                          () => (() => {
                            const newCredential = {
                              credentialId : reads.allocatedCredentialId,
                              principalRef : principalRef,
                              credentialType : credentialType,
                              presentedId : presentedId,
                              credentialName : $mod_core_lib_logic.ifElse (
                                rt.isBlank (credentialName),
                                () => ({
                                  tag : "none"} as any),
                                () => ({
                                  tag : "given",
                                  value : credentialName} as any)),
                              verifier : $mod_core_lib_logic.ifElse (
                                $mod_core_lib_logic.not ($mod_core_lib_equality.equal (reads.derivationFunction, ({
                                  tag : "noFunction"} as any))),
                                () => ({
                                  tag : "given",
                                  value : reads.derivedVerifier} as any),
                                () => ({
                                  tag : "none"} as any)),
                              status : ({
                                tag : "active"} as any),
                              registeredAt : reads.now,
                              expiresAt : $mod_core_lib_logic.ifElse (
                                $mod_core_lib_equality.equal (expiresAt, rt.noExpiry),
                                () => ({
                                  tag : "none"} as any),
                                () => $mod_core_lib_logic.ifElse (
                                  $mod_core_lib_logic.not (rt.isBlank (expiresAt)),
                                  () => ({
                                    tag : "given",
                                    value : expiresAt} as any),
                                  () => $mod_core_lib_optionals.match (
                                    rt.defaultValidityFor (credentialType),
                                    () => ({
                                      tag : "none"} as any),
                                    (d: any) => ({
                                      tag : "given",
                                      value : rt.instantPlusSeconds (reads.now, d)} as any)))),
                              rotatedAt : ({
                                tag : "none"} as any),
                              successorCredentialId : ({
                                tag : "none"} as any),
                              revokedAt : ({
                                tag : "none"} as any),
                              revokedByRef : ({
                                tag : "none"} as any),
                              revocationReason : ({
                                tag : "none"} as any),
                              effectiveStatus : ({
                                tag : "none"} as any)};
                            return ({
                              tag : "right",
                              value : {
                                answer : newCredential.credentialId,
                                writes : [({
                                  tag : "record",
                                  value : newCredential} as any)]}} as any);
                          }) ()))))))))))));
}

/**
 * Revoke (revoke): Composition note 14 (the caller's: every call of Revoke MUST come ONLY AFTER authenticating an authorized caller); Composition note 15 (the caller's: every call of Revoke MUST pass the authenticated caller as revoked by reference); Operation 27 (guard, not-known: the lookup by key); Operation 29 (guard, already-terminal); Operation 32 (guard, invalid-request); Operation 33 (guard, invalid-request); String 9 (guard, invalid-request); Execution Contract Input 3 (guard, invalid-request); Operation 82 (answer: revoked); Revoke signature 1 (answer: revoked); Operation 42 (effect, stand); Operation 43 (effect, record: revoked by reference, revocation reason, revocation instant); answer: revoked (Revoke's signature block)
 */
export function revoke (
  rt: $type_credential_seam.Runtime,
  reads: $type_credential_seam.Read,
  credentialId: string,
  revokedByRef: string,
  reason: string) : any {
  const lookupCredential = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.credentialId, credentialId), reads.credentials);
  return $mod_core_lib_optionals.match (
    lookupCredential,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (credential: any) => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.not ($mod_core_lib_logic.and (
        $mod_core_lib_equality.equal (credential.status, ({
          tag : "active"} as any)),
        $mod_core_lib_optionals.match (
          credential.expiresAt,
          () => true,
          (e: any) => $mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (e))))),
      () => ({
        tag : "left",
        value : ({
          tag : "alreadyTerminal"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        rt.isBlank (revokedByRef),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidRequest"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          rt.isBlank (reason),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidRequest"} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.or (
              $mod_core_lib_logic.or (
                $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (credentialId), rt.lengthBound),
                $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (revokedByRef), rt.lengthBound)),
              $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (reason), rt.lengthBound)),
            () => ({
              tag : "left",
              value : ({
                tag : "invalidRequest"} as any)} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.or ($mod_core_lib_logic.or (rt.isMalformed (credentialId), rt.isMalformed (revokedByRef)), rt.isMalformed (reason)),
              () => ({
                tag : "left",
                value : ({
                  tag : "invalidRequest"} as any)} as any),
              () => (() => {
                const changedCredential = {
                  credentialId : credential.credentialId,
                  principalRef : credential.principalRef,
                  credentialType : credential.credentialType,
                  presentedId : credential.presentedId,
                  credentialName : credential.credentialName,
                  verifier : credential.verifier,
                  status : ({
                    tag : "revoked"} as any),
                  registeredAt : credential.registeredAt,
                  expiresAt : credential.expiresAt,
                  rotatedAt : credential.rotatedAt,
                  successorCredentialId : credential.successorCredentialId,
                  revokedAt : ({
                    tag : "given",
                    value : reads.now} as any),
                  revokedByRef : ({
                    tag : "given",
                    value : revokedByRef} as any),
                  revocationReason : ({
                    tag : "given",
                    value : reason} as any),
                  effectiveStatus : credential.effectiveStatus};
                return ({
                  tag : "right",
                  value : {
                    answer : "revoked",
                    writes : [({
                      tag : "record",
                      value : changedCredential} as any)]}} as any);
              }) ()))))));
}

/**
 * Rotate (rotate): Operation 27 (guard, not-known: the lookup by key); Operation 28 (guard, not-active); Operation 65 (guard, not-active); Operation 31 (guard, invalid-request); Operation 94 (guard, invalid-request); Operation 63 (guard, invalid-request); Operation 67 (guard, invalid-request); Operation 81 (guard, invalid-request); Operation 88 (guard, invalid-request); Execution Contract Input 3 (guard, invalid-request); Operation 64 (frame: no field of the credential carries the new credential material and no effect of Rotate writes it; the verifier is what is kept); Operation 41 (answer: the credential id of the successor the call records); Operation 35 (effect, record: a successor carrying the credential's credential type, presented id); Operation 93 (effect, record: the successor's principal reference, credential name); Operation 36 (effect, stand: the successor in active); Operation 37 (effect, stand); Operation 38 (effect, record: rotation instant); Operation 39 (effect, record: successor credential id); Operation 58 (effect, assign: the successor's credential id, the host's allocation); Operation 59 (effect, record: the successor's verifier); Operation 60 (effect, record: the successor's registration instant); Operation 86 (effect, no expiry instant where the call carries no expiry); Operation 61 (effect, the expiry instant as the call supplies it); Operation 62 (effect, the expiry instant where none is supplied: now plus the default validity); answer: new credential id (Rotate's signature block)
 */
export function rotate (
  rt: $type_credential_seam.Runtime,
  reads: $type_credential_seam.Read,
  credentialId: string,
  newCredentialMaterial: string,
  expiresAt: string) : any {
  const lookupCredential = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.credentialId, credentialId), reads.credentials);
  return $mod_core_lib_optionals.match (
    lookupCredential,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (credential: any) => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.not ($mod_core_lib_logic.and (
        $mod_core_lib_equality.equal (credential.status, ({
          tag : "active"} as any)),
        $mod_core_lib_optionals.match (
          credential.expiresAt,
          () => true,
          (e: any) => $mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (e))))),
      () => ({
        tag : "left",
        value : ({
          tag : "notActive"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find (
          (r: any) => $mod_core_lib_logic.and (
            $mod_core_lib_logic.not ($mod_core_lib_equality.equal (r.credentialId, credential.credentialId)),
            $mod_core_lib_logic.and (
              $mod_core_lib_equality.equal (r.presentedId, credential.presentedId),
              $mod_core_lib_logic.and (
                $mod_core_lib_equality.equal (r.credentialType, credential.credentialType),
                $mod_core_lib_logic.and (
                  $mod_core_lib_equality.equal (r.status, ({
                    tag : "active"} as any)),
                  $mod_core_lib_optionals.match (r.expiresAt, () => true, (e: any) => $mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (e))))))),
          reads.credentials)),
        () => ({
          tag : "left",
          value : ({
            tag : "notActive"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          rt.inEmptyMaterial (newCredentialMaterial),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidRequest"} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven (credential.verifier)),
            () => ({
              tag : "left",
              value : ({
                tag : "invalidRequest"} as any)} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.and (
                $mod_core_lib_logic.and (
                  $mod_core_lib_logic.not (rt.isBlank (expiresAt)),
                  $mod_core_lib_logic.not ($mod_core_lib_equality.equal (expiresAt, rt.noExpiry))),
                $mod_core_lib_logic.not ($mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (expiresAt)))),
              () => ({
                tag : "left",
                value : ({
                  tag : "invalidRequest"} as any)} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_equality.equal (reads.derivationFunction, ({
                  tag : "refused"} as any)),
                () => ({
                  tag : "left",
                  value : ({
                    tag : "invalidRequest"} as any)} as any),
                () => $mod_core_lib_logic.ifElse (
                  rt.isMalformed (expiresAt),
                  () => ({
                    tag : "left",
                    value : ({
                      tag : "invalidRequest"} as any)} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_logic.and (
                      rt.isBlank (expiresAt),
                      $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven (rt.defaultValidityFor (credential.credentialType)))),
                    () => ({
                      tag : "left",
                      value : ({
                        tag : "invalidRequest"} as any)} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_logic.or (rt.isMalformed (credentialId), rt.isMalformed (newCredentialMaterial)),
                      () => ({
                        tag : "left",
                        value : ({
                          tag : "invalidRequest"} as any)} as any),
                      () => (() => {
                        const changedCredential = {
                          credentialId : credential.credentialId,
                          principalRef : credential.principalRef,
                          credentialType : credential.credentialType,
                          presentedId : credential.presentedId,
                          credentialName : credential.credentialName,
                          verifier : credential.verifier,
                          status : ({
                            tag : "rotated"} as any),
                          registeredAt : credential.registeredAt,
                          expiresAt : credential.expiresAt,
                          rotatedAt : ({
                            tag : "given",
                            value : reads.now} as any),
                          successorCredentialId : ({
                            tag : "given",
                            value : reads.allocatedCredentialId} as any),
                          revokedAt : credential.revokedAt,
                          revokedByRef : credential.revokedByRef,
                          revocationReason : credential.revocationReason,
                          effectiveStatus : credential.effectiveStatus};
                        const successorCredential = {
                          credentialId : reads.allocatedCredentialId,
                          principalRef : credential.principalRef,
                          credentialType : credential.credentialType,
                          presentedId : credential.presentedId,
                          credentialName : credential.credentialName,
                          verifier : ({
                            tag : "given",
                            value : reads.derivedVerifier} as any),
                          status : ({
                            tag : "active"} as any),
                          registeredAt : reads.now,
                          expiresAt : $mod_core_lib_logic.ifElse (
                            $mod_core_lib_equality.equal (expiresAt, rt.noExpiry),
                            () => ({
                              tag : "none"} as any),
                            () => $mod_core_lib_logic.ifElse (
                              $mod_core_lib_logic.not (rt.isBlank (expiresAt)),
                              () => ({
                                tag : "given",
                                value : expiresAt} as any),
                              () => $mod_core_lib_optionals.match (
                                rt.defaultValidityFor (credential.credentialType),
                                () => ({
                                  tag : "none"} as any),
                                (d: any) => ({
                                  tag : "given",
                                  value : rt.instantPlusSeconds (reads.now, d)} as any)))),
                          rotatedAt : ({
                            tag : "none"} as any),
                          successorCredentialId : ({
                            tag : "none"} as any),
                          revokedAt : ({
                            tag : "none"} as any),
                          revokedByRef : ({
                            tag : "none"} as any),
                          revocationReason : ({
                            tag : "none"} as any),
                          effectiveStatus : ({
                            tag : "none"} as any)};
                        return ({
                          tag : "right",
                          value : {
                            answer : successorCredential.credentialId,
                            writes : [({
                              tag : "record",
                              value : changedCredential} as any), ({
                              tag : "record",
                              value : successorCredential} as any)]}} as any);
                      }) ()))))))))));
}

/**
 * Verify (verify): String 11 (answer: failed-verification(no-active-credential) where it holds, ahead of the choice); Operation 70 (the choice: the effective-active credentials for the pair, the latest registration instant, the least credential id on a tie); Operation 18 (answer: failed-verification(no-active-credential) where the choice finds none); Operation 19 (frame: every reason the pair has no effective-active credential answers the one member no-active-credential, Operation 18 and String 11); Operation 20 (frame: the check function is applied only to the credential the window reading chose, inside the match on that choice); Operation 25 (frame: no field of the credential carries the presented material and no effect of Verify writes it); Operation 92 (writes: only the verifier, only where the check function answers a match and the renewal test answers outdated); Operation 89 (writes: the verifier the derivation function derives from the presented material, asked for only where the renewal test answers outdated, where it takes the presented material; the chosen credential with that one field changed); Operation 26 (frame: no write changes a field beside the verifier: the changed record copies every other field); Operation 22 (answer: failed-verification(material-mismatch) where the check function answers no match); Operation 68 (answer: failed-verification(material-mismatch) where it refuses the presented material); Operation 23 (answer: verified where it answers match, its third answer); ['Operation 21', 'Operation 95'] (effect, check: the seam's check function on the chosen credential's verifier); Operation 84 (the verified arm carries the principal reference, the credential id of the credential Operation 70 checks against); answer: verified(principal_ref, credential_id) | failed-verification(credential failure) (Verify's signature block)
 */
export function verify (
  rt: $type_credential_seam.Runtime,
  reads: $type_credential_seam.Read,
  credentialType: string,
  presentedId: string,
  presentedMaterial: string) : any {
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_logic.or (
      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (credentialType), rt.lengthBound),
      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (presentedId), rt.lengthBound)),
    () => ({
      tag : "right",
      value : {
        answer : ({
          tag : "failedVerification",
          value : ({
            tag : "noActiveCredential"} as any)} as any),
        writes : ([] as any)}} as any),
    () => $mod_core_lib_optionals.match (
      $mod_core_lib_lists.find (
        (o: any) => true,
        $mod_core_lib_lists.reverse ($mod_core_lib_lists.sortBy (
          (o: any) => rt.instantKey (o.registeredAt),
          $mod_core_lib_lists.reverse ($mod_core_lib_lists.sortBy (
            (o: any) => o.credentialId,
            $mod_core_lib_lists.filter (
              (r: any) => $mod_core_lib_logic.and (
                $mod_core_lib_equality.equal (r.presentedId, presentedId),
                $mod_core_lib_logic.and (
                  $mod_core_lib_equality.equal (r.credentialType, credentialType),
                  $mod_core_lib_logic.and (
                    $mod_core_lib_equality.equal (r.status, ({
                      tag : "active"} as any)),
                    $mod_core_lib_optionals.match (r.expiresAt, () => true, (e: any) => $mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (e)))))),
              reads.credentials)))))),
      () => ({
        tag : "right",
        value : {
          answer : ({
            tag : "failedVerification",
            value : ({
              tag : "noActiveCredential"} as any)} as any),
          writes : ([] as any)}} as any),
      (c: any) => (() => {
        const checkAnswer = reads.checkFunction (c.verifier);
        return $mod_core_lib_logic.ifElse (
          $mod_core_lib_equality.equal (checkAnswer, ({
            tag : "noMatch"} as any)),
          () => ({
            tag : "right",
            value : {
              answer : ({
                tag : "failedVerification",
                value : ({
                  tag : "materialMismatch"} as any)} as any),
              writes : ([] as any)}} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_equality.equal (checkAnswer, ({
              tag : "refused"} as any)),
            () => ({
              tag : "right",
              value : {
                answer : ({
                  tag : "failedVerification",
                  value : ({
                    tag : "materialMismatch"} as any)} as any),
                writes : ([] as any)}} as any),
            () => $mod_core_lib_logic.ifElse (
              reads.renewalTest (c.verifier),
              () => $mod_core_lib_optionals.match (
                reads.derivedVerifierFromPresentedMaterial (presentedMaterial),
                () => ({
                  tag : "right",
                  value : {
                    answer : ({
                      tag : "verified",
                      value : {
                        principalRef : c.principalRef,
                        credentialId : c.credentialId}} as any),
                    writes : ([] as any)}} as any),
                (d: any) => ({
                  tag : "right",
                  value : {
                    answer : ({
                      tag : "verified",
                      value : {
                        principalRef : c.principalRef,
                        credentialId : c.credentialId}} as any),
                    writes : [({
                      tag : "record",
                      value : {
                        credentialId : c.credentialId,
                        principalRef : c.principalRef,
                        credentialType : c.credentialType,
                        presentedId : c.presentedId,
                        credentialName : c.credentialName,
                        verifier : ({
                          tag : "given",
                          value : d} as any),
                        status : c.status,
                        registeredAt : c.registeredAt,
                        expiresAt : c.expiresAt,
                        rotatedAt : c.rotatedAt,
                        successorCredentialId : c.successorCredentialId,
                        revokedAt : c.revokedAt,
                        revokedByRef : c.revokedByRef,
                        revocationReason : c.revocationReason,
                        effectiveStatus : c.effectiveStatus}} as any)]}} as any)),
              () => ({
                tag : "right",
                value : {
                  answer : ({
                    tag : "verified",
                    value : {
                      principalRef : c.principalRef,
                      credentialId : c.credentialId}} as any),
                  writes : ([] as any)}} as any))));
      }) ()));
}
