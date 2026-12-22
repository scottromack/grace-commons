// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/invitation.idd by tools/grace/lower_actions.py
 */

import type * as $type_invitation from "./invitation.js";
import type * as $type_invitation_seam from "./invitation_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";
import * as $mod_core_lib_strings from "./core/overlay/typescript/lib/strings.js";

/**
 * Accept (accept): Operation 15 (guard, not-known: the lookup by key); Operation 16 (guard, already-resolved(stored terminal)); Operation 20 (guard, expired); Operation 23 (guard, invalid-request); Operation 50 (guard, invalid-request); Execution Contract Input 3 (guard, invalid-request); Operation 18 (frame: already-resolved carries a value of the status, and expired is none (a member of the action rejection)); Operation 61 (answer: accepted carrying the accepting identity reference the call carries, the offered scope of the record the call leaves); Operation 52 (effect, append); Operation 68 (effect, carry: the journal record holds the action's name and the invitation as the call leaves it); Operation 28 (effect, stand); Operation 29 (effect, record: accepting identity reference, acceptance instant); answer: accepted(accepting_identity_ref, offered_scope) (Accept's signature block)
 */
export function accept (
  rt: $type_invitation_seam.Runtime,
  reads: $type_invitation_seam.Read,
  invitationToken: string,
  acceptingIdentityRef: string) : any {
  const lookupInvitation = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.tokenDigest, reads.tokenDigest), reads.invitations);
  return $mod_core_lib_optionals.match (
    lookupInvitation,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (invitation: any) => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.or (
        $mod_core_lib_logic.or (
          $mod_core_lib_equality.equal (invitation.status, ({
            tag : "accepted"} as any)),
          $mod_core_lib_equality.equal (invitation.status, ({
            tag : "declined"} as any))),
        $mod_core_lib_equality.equal (invitation.status, ({
          tag : "revoked"} as any))),
      () => ({
        tag : "left",
        value : ({
          tag : "alreadyResolved",
          value : invitation.status} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.and (
          $mod_core_lib_equality.equal (invitation.status, ({
            tag : "pending"} as any)),
          $mod_core_lib_logic.not ($mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (invitation.expiresAt)))),
        () => ({
          tag : "left",
          value : ({
            tag : "expired"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          rt.isBlank (acceptingIdentityRef),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidRequest"} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.or (
              $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (invitationToken), rt.stringCap),
              $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (acceptingIdentityRef), rt.stringCap)),
            () => ({
              tag : "left",
              value : ({
                tag : "invalidRequest"} as any)} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.or (rt.isMalformed (invitationToken), rt.isMalformed (acceptingIdentityRef)),
              () => ({
                tag : "left",
                value : ({
                  tag : "invalidRequest"} as any)} as any),
              () => (() => {
                const changedInvitation = {
                  tokenDigest : invitation.tokenDigest,
                  invitationId : invitation.invitationId,
                  inviterRef : invitation.inviterRef,
                  inviteeRef : invitation.inviteeRef,
                  context : invitation.context,
                  offeredScope : invitation.offeredScope,
                  initiatedAt : invitation.initiatedAt,
                  expiresAt : invitation.expiresAt,
                  status : ({
                    tag : "accepted"} as any),
                  acceptingIdentityRef : ({
                    tag : "given",
                    value : acceptingIdentityRef} as any),
                  acceptedAt : ({
                    tag : "given",
                    value : reads.now} as any),
                  declinedAt : invitation.declinedAt,
                  revokedAt : invitation.revokedAt,
                  revokedByRef : invitation.revokedByRef,
                  revocationReason : invitation.revocationReason,
                  effectiveStatus : invitation.effectiveStatus};
                return ({
                  tag : "right",
                  value : {
                    answer : ({
                      tag : "accepted",
                      value : {
                        acceptingIdentityRef : acceptingIdentityRef,
                        offeredScope : changedInvitation.offeredScope}} as any),
                    writes : [({
                      tag : "record",
                      value : changedInvitation} as any), ({
                      tag : "append",
                      value : {
                        action : "Accept",
                        invitation : changedInvitation}} as any)]}} as any);
              }) ()))))));
}

/**
 * Decline (decline): Operation 15 (guard, not-known: the lookup by key); Operation 62 (guard, not-known); Operation 63 (guard, not-known); Operation 16 (guard, already-resolved(stored terminal)); Operation 20 (guard, expired); Operation 18 (frame: already-resolved carries a value of the status, and expired is none (a member of the action rejection)); Operation 27 (frame: the signature takes no accepting identity reference and no revoked by reference (Term acting reference)); Operation 52 (effect, append); Operation 68 (effect, carry: the journal record holds the action's name and the invitation as the call leaves it); Operation 30 (effect, stand); Operation 31 (effect, record: declination instant); answer: declined (Decline's signature block)
 */
export function decline (rt: $type_invitation_seam.Runtime, reads: $type_invitation_seam.Read, invitationToken: string) : any {
  const lookupInvitation = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.tokenDigest, reads.tokenDigest), reads.invitations);
  return $mod_core_lib_optionals.match (
    lookupInvitation,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (invitation: any) => $mod_core_lib_logic.ifElse (
      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (invitationToken), rt.stringCap),
      () => ({
        tag : "left",
        value : ({
          tag : "notKnown"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        rt.isMalformed (invitationToken),
        () => ({
          tag : "left",
          value : ({
            tag : "notKnown"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_logic.or (
            $mod_core_lib_logic.or (
              $mod_core_lib_equality.equal (invitation.status, ({
                tag : "accepted"} as any)),
              $mod_core_lib_equality.equal (invitation.status, ({
                tag : "declined"} as any))),
            $mod_core_lib_equality.equal (invitation.status, ({
              tag : "revoked"} as any))),
          () => ({
            tag : "left",
            value : ({
              tag : "alreadyResolved",
              value : invitation.status} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.and (
              $mod_core_lib_equality.equal (invitation.status, ({
                tag : "pending"} as any)),
              $mod_core_lib_logic.not ($mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (invitation.expiresAt)))),
            () => ({
              tag : "left",
              value : ({
                tag : "expired"} as any)} as any),
            () => (() => {
              const changedInvitation = {
                tokenDigest : invitation.tokenDigest,
                invitationId : invitation.invitationId,
                inviterRef : invitation.inviterRef,
                inviteeRef : invitation.inviteeRef,
                context : invitation.context,
                offeredScope : invitation.offeredScope,
                initiatedAt : invitation.initiatedAt,
                expiresAt : invitation.expiresAt,
                status : ({
                  tag : "declined"} as any),
                acceptingIdentityRef : invitation.acceptingIdentityRef,
                acceptedAt : invitation.acceptedAt,
                declinedAt : ({
                  tag : "given",
                  value : reads.now} as any),
                revokedAt : invitation.revokedAt,
                revokedByRef : invitation.revokedByRef,
                revocationReason : invitation.revocationReason,
                effectiveStatus : invitation.effectiveStatus};
              return ({
                tag : "right",
                value : {
                  answer : "declined",
                  writes : [({
                    tag : "record",
                    value : changedInvitation} as any), ({
                    tag : "append",
                    value : {
                      action : "Decline",
                      invitation : changedInvitation}} as any)]}} as any);
            }) ())))));
}

/**
 * Initiate (initiate): Operation 1 (guard, invalid-request); Operation 2 (guard, invalid-request); Operation 60 (guard, invalid-request); Operation 3 (guard, invalid-request); Operation 48 (guard, invalid-request); Operation 49 (guard, invalid-request); Execution Contract Input 3 (guard, invalid-request); Operation 4 (binding: a blank lifespan takes the default lifespan); Operation 7 (frame: the refuses line names no not-known, so the rejection type has no arm for it); Operation 14 (answer: the invitation token the seam supplies for the call, unchanged; the record carries its token digest); Operation 52 (effect, append); Operation 68 (effect, carry: the journal record holds the action's name and the invitation as the call leaves it); Operation 8 (effect, assign: the token digest the host allocates at the seam); Operation 9 (effect, record: inviter reference, context, offered scope); Operation 11 (effect, record: initiation instant); Operation 12 (effect, record: expiry instant); Operation 13 (effect, stand); Operation 65 (effect, give); Operation 10 (effect, the invitee reference where its condition holds; none where it does not); answer: invitation token (Initiate's signature block)
 */
export function initiate (
  rt: $type_invitation_seam.Runtime,
  reads: $type_invitation_seam.Read,
  inviterRef: string,
  inviteeRef: string,
  context: string,
  offeredScope: string,
  lifespan: number) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isBlank (inviterRef),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isBlank (context),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        rt.isBlank (offeredScope),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidRequest"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_logic.and ($mod_core_lib_logic.not (rt.isBlankInt (lifespan)), $mod_core_lib_logic.not (rt.inLifespanBounds (lifespan))),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidRequest"} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.and ($mod_core_lib_logic.not (rt.isBlankInt (lifespan)), rt.isMalformedInt (lifespan)),
            () => ({
              tag : "left",
              value : ({
                tag : "invalidRequest"} as any)} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.or (
                $mod_core_lib_logic.or (
                  $mod_core_lib_logic.or (
                    $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (inviterRef), rt.stringCap),
                    $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (inviteeRef), rt.stringCap)),
                  $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (context), rt.stringCap)),
                $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (offeredScope), rt.stringCap)),
              () => ({
                tag : "left",
                value : ({
                  tag : "invalidRequest"} as any)} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.or (
                  $mod_core_lib_logic.or (
                    $mod_core_lib_logic.or (
                      rt.isMalformed (inviterRef),
                      $mod_core_lib_logic.and ($mod_core_lib_logic.not (rt.isBlank (inviteeRef)), rt.isMalformed (inviteeRef))),
                    rt.isMalformed (context)),
                  rt.isMalformed (offeredScope)),
                () => ({
                  tag : "left",
                  value : ({
                    tag : "invalidRequest"} as any)} as any),
                () => (() => {
                  const lifespanTaken = $mod_core_lib_logic.ifElse (rt.isBlankInt (lifespan), () => rt.defaultLifespan, () => lifespan);
                  return (() => {
                    const newInvitation = {
                      tokenDigest : reads.allocatedTokenDigest,
                      invitationId : reads.allocatedInvitationId,
                      inviterRef : inviterRef,
                      inviteeRef : $mod_core_lib_logic.ifElse (
                        $mod_core_lib_logic.not (rt.isBlank (inviteeRef)),
                        () => ({
                          tag : "given",
                          value : inviteeRef} as any),
                        () => ({
                          tag : "none"} as any)),
                      context : context,
                      offeredScope : offeredScope,
                      initiatedAt : reads.now,
                      expiresAt : rt.instantPlusSeconds (reads.now, lifespanTaken),
                      status : ({
                        tag : "pending"} as any),
                      acceptingIdentityRef : ({
                        tag : "none"} as any),
                      acceptedAt : ({
                        tag : "none"} as any),
                      declinedAt : ({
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
                        answer : reads.allocatedInvitationToken,
                        writes : [({
                          tag : "record",
                          value : newInvitation} as any), ({
                          tag : "append",
                          value : {
                            action : "Initiate",
                            invitation : newInvitation}} as any)]}} as any);
                  }) ();
                }) ())))))));
}

/**
 * Read (read): Term matching invitation (answer: every invitation the filter matches, by Term filter); Operation 67 (carry: invitation id, a field of the invitation, which the answer holds whole); Operation 42 (answer: the effective status of each answered invitation, from its Term); Operation 43 (frame: the read writes nothing); Operation 44 (frame: the signature refuses nothing; every filter is answered by the match); Operation 66 (the order: initiation instant, then invitation id, rising; instants as instants); answer: the matching invitations (Read's signature block)
 */
export function read (rt: $type_invitation_seam.Runtime, reads: $type_invitation_seam.Read, filter: $type_invitation_seam.Filter) : any {
  return ({
    tag : "right",
    value : {
      answer : $mod_core_lib_lists.map (
        (t: any) => ({
          tokenDigest : t.tokenDigest,
          invitationId : t.invitationId,
          inviterRef : t.inviterRef,
          inviteeRef : t.inviteeRef,
          context : t.context,
          offeredScope : t.offeredScope,
          initiatedAt : t.initiatedAt,
          expiresAt : t.expiresAt,
          status : t.status,
          acceptingIdentityRef : t.acceptingIdentityRef,
          acceptedAt : t.acceptedAt,
          declinedAt : t.declinedAt,
          revokedAt : t.revokedAt,
          revokedByRef : t.revokedByRef,
          revocationReason : t.revocationReason,
          effectiveStatus : $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.and (
              $mod_core_lib_equality.equal (t.status, ({
                tag : "pending"} as any)),
              $mod_core_lib_logic.not ($mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (t.expiresAt)))),
            () => "expired",
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_equality.equal (t.status, ({
                tag : "pending"} as any)),
              () => "pending",
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_equality.equal (t.status, ({
                  tag : "accepted"} as any)),
                () => "accepted",
                () => $mod_core_lib_logic.ifElse ($mod_core_lib_equality.equal (t.status, ({
                  tag : "declined"} as any)), () => "declined", () => "revoked"))))}),
        $mod_core_lib_lists.sortBy (
          (o: any) => rt.instantKey (o.initiatedAt),
          $mod_core_lib_lists.sortBy (
            (o: any) => o.invitationId,
            $mod_core_lib_lists.filter (
              (t: any) => $mod_core_lib_logic.or (
                $mod_core_lib_logic.or (
                  $mod_core_lib_logic.or (
                    $mod_core_lib_logic.and ($mod_core_lib_equality.equal (t.status, ({
                      tag : "pending"} as any)), rt.invitationFilterMatches (filter, t)),
                    $mod_core_lib_logic.and ($mod_core_lib_equality.equal (t.status, ({
                      tag : "accepted"} as any)), rt.invitationFilterMatches (filter, t))),
                  $mod_core_lib_logic.and ($mod_core_lib_equality.equal (t.status, ({
                    tag : "declined"} as any)), rt.invitationFilterMatches (filter, t))),
                $mod_core_lib_logic.and ($mod_core_lib_equality.equal (t.status, ({
                  tag : "revoked"} as any)), rt.invitationFilterMatches (filter, t))),
              reads.invitations)))),
      writes : ([] as any)}} as any);
}

/**
 * Revoke (revoke): Operation 69 (guard, not-known: the lookup by key); Operation 16 (guard, already-resolved(stored terminal)); Operation 20 (guard, expired); Operation 24 (guard, invalid-request); Operation 25 (guard, invalid-request); Operation 51 (guard, invalid-request); Execution Contract Input 3 (guard, invalid-request); Operation 18 (frame: already-resolved carries a value of the status, and expired is none (a member of the action rejection)); Operation 52 (effect, append); Operation 68 (effect, carry: the journal record holds the action's name and the invitation as the call leaves it); Operation 32 (effect, stand); Operation 33 (effect, record: revoked by reference, revocation reason, revocation instant); answer: revoked (Revoke's signature block)
 */
export function revoke (
  rt: $type_invitation_seam.Runtime,
  reads: $type_invitation_seam.Read,
  invitationId: string,
  revokedByRef: string,
  reason: string) : any {
  const lookupInvitation = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.invitationId, invitationId), reads.invitations);
  return $mod_core_lib_optionals.match (
    lookupInvitation,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (invitation: any) => $mod_core_lib_logic.ifElse (
      $mod_core_lib_logic.or (
        $mod_core_lib_logic.or (
          $mod_core_lib_equality.equal (invitation.status, ({
            tag : "accepted"} as any)),
          $mod_core_lib_equality.equal (invitation.status, ({
            tag : "declined"} as any))),
        $mod_core_lib_equality.equal (invitation.status, ({
          tag : "revoked"} as any))),
      () => ({
        tag : "left",
        value : ({
          tag : "alreadyResolved",
          value : invitation.status} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.and (
          $mod_core_lib_equality.equal (invitation.status, ({
            tag : "pending"} as any)),
          $mod_core_lib_logic.not ($mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (invitation.expiresAt)))),
        () => ({
          tag : "left",
          value : ({
            tag : "expired"} as any)} as any),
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
                $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (revokedByRef), rt.stringCap),
                $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (reason), rt.stringCap)),
              () => ({
                tag : "left",
                value : ({
                  tag : "invalidRequest"} as any)} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.or ($mod_core_lib_logic.or (rt.isMalformed (invitationId), rt.isMalformed (revokedByRef)), rt.isMalformed (reason)),
                () => ({
                  tag : "left",
                  value : ({
                    tag : "invalidRequest"} as any)} as any),
                () => (() => {
                  const changedInvitation = {
                    tokenDigest : invitation.tokenDigest,
                    invitationId : invitation.invitationId,
                    inviterRef : invitation.inviterRef,
                    inviteeRef : invitation.inviteeRef,
                    context : invitation.context,
                    offeredScope : invitation.offeredScope,
                    initiatedAt : invitation.initiatedAt,
                    expiresAt : invitation.expiresAt,
                    status : ({
                      tag : "revoked"} as any),
                    acceptingIdentityRef : invitation.acceptingIdentityRef,
                    acceptedAt : invitation.acceptedAt,
                    declinedAt : invitation.declinedAt,
                    revokedAt : ({
                      tag : "given",
                      value : reads.now} as any),
                    revokedByRef : ({
                      tag : "given",
                      value : revokedByRef} as any),
                    revocationReason : ({
                      tag : "given",
                      value : reason} as any),
                    effectiveStatus : invitation.effectiveStatus};
                  return ({
                    tag : "right",
                    value : {
                      answer : "revoked",
                      writes : [({
                        tag : "record",
                        value : changedInvitation} as any), ({
                        tag : "append",
                        value : {
                          action : "Revoke",
                          invitation : changedInvitation}} as any)]}} as any);
                }) ())))))));
}

/**
 * Revoke List Invitations (revoke_list_invitations): Operation 53 (effect: every pending invitation carrying the context that reads live stands in revoked); Operation 68 (effect, carry: each journal record holds the action's name and the invitation as the call leaves it); Operation 54 (effect: each invitation of the set records the call's reading of now as revocation instant); Operation 59 (effect: one journal record for each invitation the call stands in revoked, holding the record as the call leaves it); Operation 55 (frame: no effect sets accepting identity reference, acceptance instant, declination instant, revoked by reference, revocation reason; each record keeps its own); Operation 56 (frame: the writes are the set's records alone); Operation 58 (frame: an empty set gives no write); Operation 57 (answer: ok); Operation 64 (answer: ok, the one answer, whatever the condition); answer: ok (Revoke List Invitations's signature block)
 */
export function revokeListInvitations (rt: $type_invitation_seam.Runtime, reads: $type_invitation_seam.Read, context: string) : any {
  const stood = $mod_core_lib_lists.filter (
    (r: any) => $mod_core_lib_logic.and (
      $mod_core_lib_equality.equal (r.status, ({
        tag : "pending"} as any)),
      $mod_core_lib_ordering.lt (rt.instantKey (reads.now), rt.instantKey (r.expiresAt))),
    $mod_core_lib_lists.filter (
      (r: any) => $mod_core_lib_equality.equal (r.status, ({
        tag : "pending"} as any)),
      $mod_core_lib_lists.filter ((r: any) => $mod_core_lib_equality.equal (r.context, context), reads.invitations)));
  return ({
    tag : "right",
    value : {
      answer : "ok",
      writes : $mod_core_lib_lists.concat ($mod_core_lib_lists.map (
        (r: any) => (() => {
          const invitation = {
            tokenDigest : r.tokenDigest,
            invitationId : r.invitationId,
            inviterRef : r.inviterRef,
            inviteeRef : r.inviteeRef,
            context : r.context,
            offeredScope : r.offeredScope,
            initiatedAt : r.initiatedAt,
            expiresAt : r.expiresAt,
            status : ({
              tag : "revoked"} as any),
            acceptingIdentityRef : r.acceptingIdentityRef,
            acceptedAt : r.acceptedAt,
            declinedAt : r.declinedAt,
            revokedAt : ({
              tag : "given",
              value : reads.now} as any),
            revokedByRef : r.revokedByRef,
            revocationReason : r.revocationReason,
            effectiveStatus : r.effectiveStatus};
          return [({
            tag : "record",
            value : invitation} as any), ({
            tag : "append",
            value : {
              action : "Revoke List Invitations",
              invitation : invitation}} as any)];
        }) (),
        stood))}} as any);
}
