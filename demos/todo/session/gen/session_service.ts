// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/session.idd by tools/grace/lower_actions.py
 */

import type * as $type_session from "./session.js";
import type * as $type_session_seam from "./session_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";
import * as $mod_core_lib_strings from "./core/overlay/typescript/lib/strings.js";

/**
 * Issue (issue): Identity 14 (seam: the signature takes no session id); Operation 4 (guard, invalid-request); Operation 5 (guard, invalid-request); Operation 8 (guard, invalid-request); Operation 55 (guard, invalid-request); Operation 66 (guard, invalid-request); String 7 (guard, invalid-request); Execution Contract Input 3 (guard, invalid-request); Operation 6 (binding: a blank session duration takes the default session duration); Operation 11 (frame: Operation 10 stamps expiry instant once, from the call's one reading of now); Operation 3 (answer: the session token digest and the session id of the record the call leaves); Operation 1 (effect, record); Operation 2 (effect, stand); Operation 9 (effect, stamp); Operation 10 (effect, stamp); Operation 50 (effect, give); Operation 51 (effect, give); Operation 58 (effect, give); Operation 62 (effect, give); Operation 67 (effect, give); Concurrency 4 (effect, record); answer: issued(session_token_digest, session_id) (Issue's signature block)
 */
export function issue (
  rt: $type_session_seam.Runtime,
  reads: $type_session_seam.Read,
  principalRef: string,
  credentialId: string,
  issuedByRef: string,
  sessionDuration: number) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isBlank (principalRef),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isBlank (issuedByRef),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.and (
          $mod_core_lib_logic.not (rt.isBlankInt (sessionDuration)),
          $mod_core_lib_logic.not ($mod_core_lib_ordering.gt (sessionDuration, 0))),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidRequest"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_logic.and ($mod_core_lib_logic.not (rt.isBlankInt (sessionDuration)), rt.isMalformedInt (sessionDuration)),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidRequest"} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            rt.isBlank (credentialId),
            () => ({
              tag : "left",
              value : ({
                tag : "invalidRequest"} as any)} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.or (
                $mod_core_lib_logic.or (
                  $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (principalRef), rt.maximumLength),
                  $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (credentialId), rt.maximumLength)),
                $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (issuedByRef), rt.maximumLength)),
              () => ({
                tag : "left",
                value : ({
                  tag : "invalidRequest"} as any)} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.or (
                  $mod_core_lib_logic.or (rt.isMalformed (principalRef), rt.isMalformed (credentialId)),
                  rt.isMalformed (issuedByRef)),
                () => ({
                  tag : "left",
                  value : ({
                    tag : "invalidRequest"} as any)} as any),
                () => (() => {
                  const sessionDurationTaken = $mod_core_lib_logic.ifElse (rt.isBlankInt (sessionDuration), () => rt.defaultSessionDuration, () => sessionDuration);
                  return (() => {
                    const newSession = {
                      sessionTokenDigest : reads.allocatedSessionTokenDigest,
                      sessionId : reads.allocatedSessionId,
                      principalRef : principalRef,
                      credentialId : credentialId,
                      issuedByRef : issuedByRef,
                      issuedAt : reads.now,
                      expiresAt : rt.instantPlusSeconds (reads.now, sessionDurationTaken),
                      status : ({
                        tag : "active"} as any),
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
                        answer : ({
                          tag : "issued",
                          value : {
                            sessionTokenDigest : newSession.sessionTokenDigest,
                            sessionId : newSession.sessionId}} as any),
                        writes : [({
                          tag : "record",
                          value : newSession} as any)]}} as any);
                  }) ();
                }) ())))))));
}

/**
 * Read (read): Operation 37 (answer: every session the filter matches, by Term filter); Operation 38 (carry: effective status); Operation 59 (carry: principal reference, credential id, issued by reference, issuance instant, expiry instant, status); Operation 60 (carry: revocation instant, revoked by reference, revocation reason, each set only on a revoked session, so carried where it is set); Operation 63 (carry: session id); Operation 53 (answer: no sessions: a case Term filter cites, where its matcher holds of no session); Operation 61 (answer: no sessions: a case Term filter cites, where its matcher holds of no session); Operation 39 (frame: the read writes nothing); Operation 52 (frame: the answer's type holds no session token digest); Operation 64 (the order: issuance instant, then session id, rising; instants as instants); answer: the matching sessions (Read's signature block)
 */
export function read (rt: $type_session_seam.Runtime, reads: $type_session_seam.Read, filter: $type_session_seam.Filter) : any {
  return ({
    tag : "right",
    value : {
      answer : $mod_core_lib_lists.map (
        (t: any) => ({
          effectiveStatus : $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.and (
              $mod_core_lib_equality.equal (t.status, ({
                tag : "active"} as any)),
              $mod_core_lib_logic.not ($mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (t.expiresAt)))),
            () => "expired",
            () => $mod_core_lib_logic.ifElse ($mod_core_lib_equality.equal (t.status, ({
              tag : "active"} as any)), () => "active", () => "revoked")),
          principalRef : t.principalRef,
          credentialId : t.credentialId,
          issuedByRef : t.issuedByRef,
          issuedAt : t.issuedAt,
          expiresAt : t.expiresAt,
          status : t.status,
          revokedAt : t.revokedAt,
          revokedByRef : t.revokedByRef,
          revocationReason : t.revocationReason,
          sessionId : t.sessionId}),
        $mod_core_lib_lists.sortBy (
          (o: any) => rt.instantKey (o.issuedAt),
          $mod_core_lib_lists.sortBy (
            (o: any) => o.sessionId,
            $mod_core_lib_lists.filter (
              (t: any) => $mod_core_lib_logic.or (
                $mod_core_lib_logic.and ($mod_core_lib_equality.equal (t.status, ({
                  tag : "active"} as any)), rt.filterMatches (filter, t)),
                $mod_core_lib_logic.and ($mod_core_lib_equality.equal (t.status, ({
                  tag : "revoked"} as any)), rt.filterMatches (filter, t))),
              reads.sessions)))),
      writes : ([] as any)}} as any);
}

/**
 * Read Session (read_session): Operation 76 (guard, not-known: the lookup by the session id, which Invariant 7.3's form keeps to one); Operation 77 (answer: the session's session id, principal reference, credential id, issued by reference, issuance instant, expiry instant, effective status); Operation 80 (answer: the session's revocation instant, revoked by reference, revocation reason); Operation 78 (frame: the answer's type holds no session token digest); Operation 79 (frame: the action writes nothing); Term effective status (the effective status, never stored, computed from its Term at the read); answer: session (Read Session's signature block)
 */
export function readSession (rt: $type_session_seam.Runtime, reads: $type_session_seam.Read, sessionId: string) : any {
  const lookupSession = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.sessionId, sessionId), reads.sessions);
  return $mod_core_lib_optionals.match (
    lookupSession,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (session: any) => ({
      tag : "right",
      value : {
        answer : {
          sessionId : session.sessionId,
          principalRef : session.principalRef,
          credentialId : session.credentialId,
          issuedByRef : session.issuedByRef,
          issuedAt : session.issuedAt,
          expiresAt : session.expiresAt,
          effectiveStatus : $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.and (
              $mod_core_lib_equality.equal (session.status, ({
                tag : "active"} as any)),
              $mod_core_lib_logic.not ($mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (session.expiresAt)))),
            () => "expired",
            () => $mod_core_lib_logic.ifElse ($mod_core_lib_equality.equal (session.status, ({
              tag : "active"} as any)), () => "active", () => "revoked")),
          revokedAt : session.revokedAt,
          revokedByRef : session.revokedByRef,
          revocationReason : session.revocationReason},
        writes : ([] as any)}} as any));
}

/**
 * Revoke (revoke): Operation 25 (guard, invalid-request, where the lookup by key finds the session); Operation 26 (guard, invalid-request, where the lookup by key finds the session); Operation 57 (guard, invalid-request, where the lookup by key finds the session); String 9 (guard, invalid-request, where the lookup by key finds the session); String 10 (guard, invalid-request, where the lookup by key finds the session); Execution Contract Input 3 (guard, invalid-request); Operation 23 (guard, already-terminal, where the lookup by key finds the session); Operation 22 (guard, not-known: the lookup by key); Operation 24 (ONLY IF: every guard answering already-terminal holds only where it does); Operation 27 (frame: no guard reads Term lapsed or what it compares, so the call admits a lapsed session as any other); Operation 36 (frame: the session token digest is the call's whole authorization; no guard reads another standing); Operation 33 (answer: revoked); Operation 28 (effect, stand); Operation 29 (effect, stamp); Operation 30 (effect, give); Operation 31 (effect, give); answer: revoked (Revoke's signature block)
 */
export function revoke (
  rt: $type_session_seam.Runtime,
  reads: $type_session_seam.Read,
  sessionTokenDigest: string,
  revokedByRef: string,
  reason: string) : any {
  const lookupSession = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.sessionTokenDigest, sessionTokenDigest), reads.sessions);
  return $mod_core_lib_logic.ifElse (
    $mod_core_lib_optionals.match (
      lookupSession,
      () => false,
      (session: any) => $mod_core_lib_logic.and ($mod_core_lib_equality.equal (session.status, ({
        tag : "active"} as any)), rt.isBlank (revokedByRef))),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      $mod_core_lib_optionals.match (
        lookupSession,
        () => false,
        (session: any) => $mod_core_lib_logic.and ($mod_core_lib_equality.equal (session.status, ({
          tag : "active"} as any)), rt.isBlank (reason))),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_optionals.match (
          lookupSession,
          () => false,
          (session: any) => $mod_core_lib_logic.and ($mod_core_lib_equality.equal (session.status, ({
            tag : "active"} as any)), rt.isMalformed (reason))),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidRequest"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_optionals.match (
            lookupSession,
            () => false,
            (session: any) => $mod_core_lib_logic.and (
              $mod_core_lib_equality.equal (session.status, ({
                tag : "active"} as any)),
              $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (revokedByRef), rt.maximumLength))),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidRequest"} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_optionals.match (
              lookupSession,
              () => false,
              (session: any) => $mod_core_lib_logic.and (
                $mod_core_lib_equality.equal (session.status, ({
                  tag : "active"} as any)),
                $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (reason), rt.maximumLength))),
            () => ({
              tag : "left",
              value : ({
                tag : "invalidRequest"} as any)} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.or (rt.isMalformed (sessionTokenDigest), rt.isMalformed (revokedByRef)),
              () => ({
                tag : "left",
                value : ({
                  tag : "invalidRequest"} as any)} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_optionals.match (
                  lookupSession,
                  () => false,
                  (session: any) => $mod_core_lib_equality.equal (session.status, ({
                    tag : "revoked"} as any))),
                () => ({
                  tag : "left",
                  value : ({
                    tag : "alreadyTerminal"} as any)} as any),
                () => $mod_core_lib_optionals.match (
                  lookupSession,
                  () => ({
                    tag : "left",
                    value : ({
                      tag : "notKnown"} as any)} as any),
                  (session: any) => (() => {
                    const changedSession = {
                      sessionTokenDigest : session.sessionTokenDigest,
                      sessionId : session.sessionId,
                      principalRef : session.principalRef,
                      credentialId : session.credentialId,
                      issuedByRef : session.issuedByRef,
                      issuedAt : session.issuedAt,
                      expiresAt : session.expiresAt,
                      status : ({
                        tag : "revoked"} as any),
                      revokedAt : ({
                        tag : "given",
                        value : reads.now} as any),
                      revokedByRef : ({
                        tag : "given",
                        value : revokedByRef} as any),
                      revocationReason : ({
                        tag : "given",
                        value : reason} as any),
                      effectiveStatus : session.effectiveStatus};
                    return ({
                      tag : "right",
                      value : {
                        answer : "revoked",
                        writes : [({
                          tag : "record",
                          value : changedSession} as any)]}} as any);
                  }) ()))))))));
}

/**
 * Revoke Sessions For Credential (revoke_sessions_for_credential): Operation 68 (effect: every active session carrying the credential id stands in revoked); Operation 69 (effect: each session of the set stamps revocation instant from the call's reading of now); Operation 70 (frame: no effect sets revoked by reference; each record keeps its own); Operation 71 (frame: no effect sets revocation reason; each record keeps its own); Operation 72 (frame: the writes are the set's records alone); Operation 74 (frame: an empty set gives no write); Operation 73 (answer: ok); answer: ok (Revoke Sessions For Credential's signature block)
 */
export function revokeSessionsForCredential (rt: $type_session_seam.Runtime, reads: $type_session_seam.Read, credentialId: string) : any {
  const stood = $mod_core_lib_lists.filter (
    (r: any) => $mod_core_lib_equality.equal (r.status, ({
      tag : "active"} as any)),
    $mod_core_lib_lists.filter ((r: any) => $mod_core_lib_equality.equal (r.credentialId, credentialId), reads.sessions));
  return ({
    tag : "right",
    value : {
      answer : "ok",
      writes : $mod_core_lib_lists.map (
        (r: any) => ({
          tag : "record",
          value : {
            sessionTokenDigest : r.sessionTokenDigest,
            sessionId : r.sessionId,
            principalRef : r.principalRef,
            credentialId : r.credentialId,
            issuedByRef : r.issuedByRef,
            issuedAt : r.issuedAt,
            expiresAt : r.expiresAt,
            status : ({
              tag : "revoked"} as any),
            revokedAt : ({
              tag : "given",
              value : reads.now} as any),
            revokedByRef : r.revokedByRef,
            revocationReason : r.revocationReason,
            effectiveStatus : r.effectiveStatus}} as any),
        stood)}} as any);
}

/**
 * Validate (validate): Operation 14 (answer: invalid(not-known), where the lookup by key finds none); Operation 15 (answer: invalid(revoked) where it holds, in page order); Operation 16 (answer: invalid(expired) where it holds, in page order); Operation 18 (answer: valid, where no earlier rule holds: by Term effective status and the status's members, exactly its condition); Operation 19 (the valid arm carries principal reference, expiry instant: its type); Operation 17 (ONLY IF: Operation 16, the one rule answering expired, reads Term lapsed, which holds only where the status EQUALS active); Operation 20 (frame: the action writes nothing); answer: valid(principal_ref, expires_at) | invalid(validation failure) (Validate's signature block)
 */
export function validate (rt: $type_session_seam.Runtime, reads: $type_session_seam.Read, sessionTokenDigest: string) : any {
  const lookupSession = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.sessionTokenDigest, sessionTokenDigest), reads.sessions);
  return $mod_core_lib_optionals.match (
    lookupSession,
    () => ({
      tag : "right",
      value : {
        answer : ({
          tag : "invalid",
          value : ({
            tag : "notKnown"} as any)} as any),
        writes : ([] as any)}} as any),
    (session: any) => $mod_core_lib_logic.ifElse (
      $mod_core_lib_equality.equal (session.status, ({
        tag : "revoked"} as any)),
      () => ({
        tag : "right",
        value : {
          answer : ({
            tag : "invalid",
            value : ({
              tag : "revoked"} as any)} as any),
          writes : ([] as any)}} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.and (
          $mod_core_lib_equality.equal (session.status, ({
            tag : "active"} as any)),
          $mod_core_lib_logic.not ($mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (session.expiresAt)))),
        () => ({
          tag : "right",
          value : {
            answer : ({
              tag : "invalid",
              value : ({
                tag : "expired"} as any)} as any),
            writes : ([] as any)}} as any),
        () => ({
          tag : "right",
          value : {
            answer : ({
              tag : "valid",
              value : {
                principalRef : session.principalRef,
                expiresAt : session.expiresAt}} as any),
            writes : ([] as any)}} as any))));
}
