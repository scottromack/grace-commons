---
title: Login
id: 13
audience: common
nav_order: 13
---

# Login

<details markdown="block">
<summary>Table of contents</summary>
1. TOC
{:toc}
</details>

**Superseded** (2026-11-28): Login is dissolved and made no atom. Sign in is Credential's Verify followed by Session's Issue ([Bonds](../bonds.md), Follow-up), and the cascade is Session's credential id key need, whose on end runs in Credential's Revoke (Bonds Key 3). The audit rules wait for a forthcoming atom, *Sign-in Attempts*. This pattern stays as frozen history and is no longer a source of truth.

## Summary

Login wires together the full lifecycle of logging in: checking the presented credential, issuing a time-limited session on success, logging out, and cancelling every session that came from a credential when that credential is revoked. It combines three patterns: one that verifies credentials (Credential), one that issues and tracks time-limited sessions (Session), and the tamper-evident audit record that spans all of it (Audit Trail).

Its central guarantee is that a session can never be issued without a successful credential check first — a session is issued only after the presented credential verifies, and it is provable because every issued session is named by the audit event recorded with it, and a login whose audit record the trail refuses commits no session. Its second guarantee is cascade completeness: when a credential is revoked, every still-active session the index or the trail names for it at that moment is cancelled before the operation returns, and any the cancel could not reach is counted back to the caller.

Every login attempt (success or failure), every logout, and every cascaded revocation is recorded, so it is provable which credentials established which sessions, whether a session rested on a valid credential, and when and by whom sessions were revoked. The cascade is the load-bearing guarantee that appears only when the three patterns are combined — it belongs to none of them alone — and it is what lets higher-level patterns reliably cut off access the moment a credential is pulled.

---

## Intent

Every system that authenticates principals eventually faces the same composability problem: credential verification is a momentary check, session management is a bounded persistence concept, and audit recording is a regulated obligation — and none of the three atoms can see the other two. Credential answers *"does this material match what was registered?"* and returns immediately. Session issues a time-bounded token but makes no authentication judgment — it issues a session for whatever principal it is given, trusting entirely that the caller verified authentication first. Audit Trail records events but knows nothing about the semantics of the events it records. The question of *what should happen at the boundary where these three concepts meet* — how the transition from credential verification to session issuance should be wired, what should be recorded and when, and especially what should happen to open sessions when a credential is revoked — belongs to no single atom. It belongs to the composition.

Login is that composition. It provides three services: the login action wires `Credential.verify → Session.issue` in the correct order, with every login attempt (successful or failed) recorded in the Audit Trail before returning. The logout action wires `Session.revoke` with attribution and Audit Trail recording. And [Revoke Sessions For Credential] provides the cascade: when a Credential is revoked — whether by the credential owner, an administrator, or an automated compromise-response process — every Session derived from that Credential is revoked in the same operation, and the full cascade is recorded.

The cascade is load-bearing for downstream compositions. Privileged Access Provisioning's `exercise_access` action depends on Session validity as its first guard: a session invalidated by credential revocation will block all subsequent `exercise_access` calls for any Capability issued to that principal's sessions. The cascade path is: `Credential.revoke` (outside this composition's surface) → caller invokes [Revoke Sessions For Credential] → Login reads the cascade set — the map's entry and the pairs the trail carries → `Session.revoke` for each Active session → Audit Trail records each revocation → Privileged Access Provisioning's session check thereafter returns `session-invalid`. The Login composition is the mechanism that makes this arc visible and provable.

This composition does not implement multi-factor authentication (MFA — requiring two or more independent proofs of identity), account lockout, rate limiting, or session renewal. It implements the minimal correct wiring of three atoms for the common authenticated-session case — a pattern authentication-adjacent compositions call or depend on.

---

## Composes

- **[Credential](../atoms/credential.idd)** — the verification surface.
- **[Session](../atoms/session.idd)** — the time-bounded session record.
- **[Audit Trail](./audit-trail.md)** — the regulated-audit substrate.

```
Composes 1: EXACTLY ONE Credential instance MUST serve the composition.
Composes 2: EXACTLY ONE Session instance MUST serve the composition.
Composes 3: EXACTLY ONE Audit Trail instance MUST serve the composition.
Composes 4: The composition MUST NOT change a constituent's spec.
Composes 5: The composition MUST inherit a constituent's invariants PER Execution Contract Conformance 8.
Composes 6: The composition MUST read Audit Trail as a substrate PER the section titled Substrate composition invocation in `execution-contract.md`.
Composes 7: The composition MUST NOT hold an instance of a constituent OF Audit Trail.
Composes 8: The composition MUST NOT call Credential's register.
Composes 9: The composition MUST NOT call Credential's rotate.
Composes 10: The composition MUST NOT call Credential's revoke.
Composes 11: The composition MUST NOT offer Session's validate on the composition's surface.
Composes 12: The composition MUST attest EVERY audit event under the composition's own service identity.
Composes 13: The composition MUST carry the party the call names in an audit event's data.
Composes 14: The composition MUST NOT attest an audit event under a caller's credential.
Composes 15: The composition MUST read the substrate's events through the Event Log instance Audit Trail carries, by an open-ended sequence range.
Composes 16: The composition MUST select an event in the composition's own code.
Composes 17: The composition MUST NOT query the substrate by a payload predicate.
Composes 18: The composition MUST read the substrate's events from sequence one.
```

Term composition: this pattern's wiring of [Credential](../atoms/credential.idd), [Session](../atoms/session.idd) and the [Audit Trail](./audit-trail.md) substrate — the issuance gate, the revocation cascade and the two maps.

Term constituents: [Credential](../atoms/credential.idd), [Session](../atoms/session.idd), [Audit Trail](./audit-trail.md).

Term service identity: the composition's own registered actor and credential — a service identity; the attested emitter of every audit event this composition writes.

---

## Composition logic

### Composition state

```
Composition state 1: The composition MUST store a credential-to-sessions map.
Composition state 2: The composition MUST store the strict inverse of the credential-to-sessions map.
Composition state 3: The composition MUST write both maps under one transaction.
Composition state 4: The composition MUST NOT remove a session token digest from the credential-to-sessions map.
Composition state 5: The composition MUST NOT change a session-to-credential entry.
Composition state 6: The composition MUST key the credential-to-sessions map by credential id.
Composition state 7: The composition MUST rebuild a map's lost entry from the substrate's login succeeded events.
Composition state 8: The composition MUST NOT rest a session's validity on a map write.
Composition state 9: The composition MUST store a login event log.
Composition state 10: The composition MUST append a login event log entry per login call answering the login result or invalid-credential.
Composition state 13: EVERY session MUST rest on EXACTLY ONE credential.
Composition state 14: A credential MAY carry a session beside another session.
Composition state 15: A credential MAY carry no session.
Composition state 16: A login event log entry MUST carry the entry id.
```

Term credential-to-sessions map: the composition's own map from a credential id to the session token digests issued under it — a credential to sessions map; the cascade's root index.

Term login event log: the composition's own append-only record of every login call answering the login result or invalid-credential — a login event log.

Term entry id: the id the host supplies at the seam for one login call's login event log entry — the key between the entry and the entry's mirrored event.

Term login-family events: the substrate's login_succeeded and login_failed events.

Term login succeeded event: a login_succeeded event the substrate carries attested under the service identity.

Term login event: the login-family event an admitted login records — login_failed where the call answers invalid-credential, login_succeeded where the call answers the login result, and none where the call answers a refusal (Execution Contract Read 4).

**Contract classification: two derived indexes and one extraction-pending element** (the section titled Composition state in [`execution-contract.md`](../execution-contract.md)).

- The two **maps** are a *derived index*, and the pairing fact lives in a constituent: every issued session's `(credential_id, session_token_digest)` pair is immutable audit content, written into the login_succeeded event's data, which commits with the session. *Rebuild procedure:* enumerate the substrate through the declared read, select the login succeeded events, build the credential-to-sessions map by grouping each data's session token digest by its credential id, and build the session-to-credential map by grouping each data's credential id by its session token digest. **Bound on the rebuild's totality, stated rather than assumed:** the traversal reads event payloads the substrate destroys at its retention horizon, so the rebuild is total only within that horizon — and the readers need it total for one session lifetime, not for the life of the credential (Primitive policy 18). A map write that fails leaves its pair on the login_succeeded event, so the rebuild (Composition state 7) and the sweep's backfill (Reconciliation 20) restore the entry in each map, and until they do the event-derived set keeps the session in the cascade set (Action wiring 18, Invariant 2.4) — rebuild-on-miss is the remediation path.
- The **login event log** is *extraction-pending, against [Event Log](../atoms/event-log.idd)*. The Contract's record-coordination rule says a composition that must record that its own calls occurred composes Event Log rather than growing bespoke records, and that is the extraction pending here: a second Event Log instance for the login-attempt journal, at which point the entries become that instance's events and the classification question dissolves.

### Capability requirement

```
Capability requirement 1: The deployment MUST supply now at the seam.
Capability requirement 4: The composition MUST NOT mint an id.
Capability requirement 5: The composition MUST NOT generate cryptographic material.
Capability requirement 6: A deployment MUST set the default session duration.
Capability requirement 7: A deployment MUST configure the substrate instance with a retention policy.
Capability requirement 8: A deployment MUST provision the service identity as a registered actor.
Capability requirement 9: A deployment MUST rotate the service identity's credential.
Capability requirement 10: A deployment MUST declare the issuer references.
Capability requirement 11: A deployment MUST set the reconciliation window.
Capability requirement 12: A deployment MUST set the reconciliation cadence.
Capability requirement 13: The reconciliation cadence MUST NOT EXCEED the reconciliation window.
Capability requirement 16: The host MUST supply one entry id at the seam PER login call PER Execution Contract Logic confinement 16, distinct from every entry id supplied for a login call of any other instance of the composition.
Capability requirement 17: A deployment MUST NOT revoke a session under the issuer references outside the composition.
Capability requirement 18: The deployment MUST supply the database PER Execution Contract Database 1 through 4.
Capability requirement 20: A deployment MUST supply the surface the sweep escalates to.
Capability requirement 21: A deployment MAY start an instance ONLY IF the retention period the substrate gives a login succeeded event EXCEEDS the escalation reach.
Capability requirement 22: The deployment MUST supply the clock allowance at the seam PER Execution Contract Logic confinement 18.
Capability requirement 23: A deployment MUST provision the service identity distinct from the service identity of every other instance of the composition that records or has recorded into the same substrate.
Capability requirement 25: IF the deployment sets Audit Trail's payload cap THEN the serialized envelope of a login event carrying a principal reference of Credential's length bound MUST NOT EXCEED the payload cap (Audit Trail payload cap 2).
Capability requirement 26: The host MUST supply at the seam the session token digest of the session token a logout call names (Execution Contract Logic confinement 8, Execution Contract Logic confinement 21).
```

Term seam: the composition's I/O boundary as the section titled Logic Confinement Principle in `execution-contract.md` declares it; the host injects one clock reading, the clock allowance and, for a login call, one entry id and, for a logout call, the session token digest of the session token the call names here.
Term now: the deployment's clock reading at the call, as Execution Contract Logic confinement 11 declares it.
Term clock allowance: the most two of the deployment's clocks may differ, as Execution Contract Logic confinement 18 declares it.
Term age: the reader's own clock reading — the auditor's for a check, the sweep's now for the sweep — less a stamp from another clock (Execution Contract Logic confinement 18): the stamp the substrate gave a login succeeded event; the sweep's now is one reading taken once per run. The age of a discrepancy is the age of the record it rests on.
Term escalation edge: the reconciliation window added to the clock allowance — the age past which a discrepancy the sweep could not close is escalated and an auditor finds a missing map entry (Reconciliation 13, Check 2.3).
Term escalation reach: the escalation edge added to the clock allowance and the reconciliation cadence — the oldest age at which a sweep that ran at every cadence still examines a discrepancy it escalates (Reconciliation 13, 14; Capability requirement 21).

Term transition: the composition's evaluation of one call against the constituents, as the section titled Logic Confinement Principle in `execution-contract.md` declares it.

Term issuer references: the issued by reference values the deployment's calling layers pass into login — the scope of every sweep comparison against the session records.

### Primitive policy

```
Primitive policy 1: The composition MUST answer invalid-request for a blank principal reference.
Primitive policy 2: The composition MUST answer invalid-request for a blank credential type.
Primitive policy 3: The composition MUST answer invalid-request for a blank presented material.
Primitive policy 4: The composition MUST answer invalid-request for a blank session token.
Primitive policy 5: The composition MUST answer invalid-request for a session duration the deployment did not set AND the caller did not supply.
Primitive policy 6: The composition MUST compare an opaque input byte-exact.
Primitive policy 7: The composition MUST NOT normalize an opaque input.
Primitive policy 8: The composition MUST NOT persist a presented material.
Primitive policy 9: The composition MUST NOT answer a presented material.
Primitive policy 10: IF a principal reference EXCEEDS Credential's length bound THEN the composition MUST answer invalid-request.
Primitive policy 11: IF a credential type EXCEEDS Credential's length bound THEN the composition MUST answer invalid-request.
Primitive policy 12: The composition MUST answer invalid-request for an issued by reference outside the issuer references.
Primitive policy 13: The composition MUST answer invalid-request for a logout reason beginning with the cascade reason's prefix.
Primitive policy 15: The composition MUST answer invalid-request for a blank credential id.
Primitive policy 16: The composition MUST answer invalid-request for a blank revoked by reference on a cascade.
Primitive policy 17: The composition MUST answer invalid-request for a blank reason on a cascade.
Primitive policy 18: IF the session duration the call supplies, or the default session duration where the call supplies none, EXCEEDS the retention period the substrate gives a login succeeded event THEN the composition MUST answer invalid-request.
Primitive policy 19: IF the session duration the call supplies DOES NOT EXCEED Session's zero duration OR is malformed THEN the composition MUST answer invalid-request (Session Operation 8, Session Operation 55, Execution Contract Input 1).
Primitive policy 20: IF a principal reference EXCEEDS Session's maximum length of a principal reference THEN the composition MUST answer invalid-request (Session String 7, Execution Contract Input 2).
```


Term opaque input: principal reference | credential type | session token | credential id.

### Audit arm

```
Audit arm 2: The composition MUST NOT retry a landed record.
Audit arm 4: The composition MUST read an invalid-credential answer from Audit Trail's record_action as a deployment fault.
Audit arm 5: The composition MUST alert on an invalid-credential answer from Audit Trail's record_action, and MUST NOT alert on the login answer invalid-credential (Action wiring 2).
Audit arm 6: The composition MUST read an invalid-request answer as a deployment fault.
Audit arm 7: The composition MUST NOT read an invalid-request answer as unreachable.
Audit arm 8: The composition MUST NOT retry an invalid-request answer in a loop.
Audit arm 12: The composition MUST NOT retry an invalid-request(step-3) or invalid-request(step-4) answer.
Audit arm 13: IF Audit Trail answers invalid-credential, invalid-request OR recording-failure at a login event, a logout event OR a cascade event THEN the action MUST answer storage-failure, naming the login-event-record stage at a login (Execution Contract Constituent failure 1, Execution Contract Constituent failure 4).
```

### Action wiring

```
login(principal_ref, credential_type, presented_material, issued_by_ref, optional session_duration)
  answers login result | invalid-credential
  refuses invalid-request | storage-failure(stage)

logout(session_token, revoked_by_ref, reason)
  answers ok
  refuses invalid-request | not-known | already-terminal | storage-failure

revoke_sessions_for_credential(credential_id, revoked_by_ref, reason)
  answers revocation tally
  refuses invalid-request | storage-failure
```

Term login result: the session token the host allocated for Session's issue call, which the host delivers as login's answer (Session Capability requirement 13), never the session token digest Session's issue answers — what login answers once Credential's verify answers verified; a failed verification makes login answer invalid-credential beside it, an answer and not a refusal, so the call is admitted and its writes commit (Execution Contract Read 4).

Term session token digest: the digest of a session token the host computes at the seam, as Session's Session Token Digest entry declares it (Execution Contract Logic confinement 8, Execution Contract Logic confinement 21).

Term revocation tally: revoked, skipped, failed and not-found — the four counts revoke_sessions_for_credential answers.

```
Action wiring 1: An admitted login MUST call Credential's verify with the principal reference, the credential type AND the presented material, inside the login transaction (Execution Contract Database 2).
Action wiring 2: IF Credential's verify answers failed-verification THEN an admitted login MUST answer invalid-credential.
Action wiring 3: An admitted login MUST NOT answer Credential's verify reason to the caller.
Action wiring 4: An admitted login MUST call Session's issue ONLY AFTER Credential's verify answers verified.
Action wiring 5: An admitted login MUST read the credential id of the credential carrying the latest registration instant among the pair's credentials effective-active at now, inside the login transaction (Credential Operation 70, Execution Contract Database 2).
Action wiring 8: An admitted login MUST call Session's issue with the principal reference, the issued by reference AND the session duration.
Action wiring 9: An admitted login MUST write both maps ONLY AFTER the login transaction commits.
Action wiring 10: IF the map write fails THEN an admitted login MUST answer the login result.
Action wiring 12: An admitted login MUST append a login event log entry.
Action wiring 13: An admitted login MUST record a login event under the service identity.
Action wiring 14: IF the session-to-credential map, rebuilt as Composition state 7 says, carries an entry for the session token digest of the session token THEN an admitted logout MUST call Session's revoke with that session token digest, the revoked by reference AND the reason.
Action wiring 15: IF Session's revoke answers not-known THEN an admitted logout MUST answer not-known.
Action wiring 16: IF Session's revoke answers revoked THEN an admitted logout MUST record a logout event under the service identity, carrying the session token digest, the revoked by reference, the reason AND now.
Action wiring 17: An admitted cascade MUST read the cascade set ONLY AFTER recording a cascade initiation event.
Action wiring 18: An admitted cascade MUST read the cascade set as the union of the credential-to-sessions map's entry AND the event-derived set.
Action wiring 19: An admitted cascade MUST call Session's validate for EVERY session token digest the cascade set carries.
Action wiring 20: An admitted cascade MUST call Session's revoke for EVERY session token digest Session's validate answers valid for.
Action wiring 21: An admitted cascade MUST NOT call Session's revoke for a session token digest Session's validate answers invalid for.
Action wiring 22: IF Session's validate answers expired OR revoked THEN an admitted cascade MUST count the session token digest as skipped.
Action wiring 23: An admitted cascade MUST record a session revoked event per session token digest the cascade revoked, carrying the session token digest, the revoked by reference, the cascade reason AND now.
Action wiring 24: An admitted cascade MUST NOT change the credential-to-sessions map.
Action wiring 25: An admitted cascade MUST record a cascade completion event carrying the initiation event's id AND the four counts.
Action wiring 26: An admitted cascade MUST answer the revocation tally.
Action wiring 27: IF Session's revoke answers already-terminal THEN an admitted logout MUST answer already-terminal.
Action wiring 29: IF Session's revoke answers invalid-request THEN an admitted logout MUST answer invalid-request.
Action wiring 30: IF the credential id read finds no effective-active credential THEN an admitted login MUST answer storage-failure naming the credential-id-lookup stage.
Action wiring 31: IF Session's issue answers storage-failure THEN an admitted login MUST answer storage-failure naming the session-issue stage (Execution Contract Constituent failure 1).
Action wiring 32: A cascade initiation event MUST carry the credential id, the revoked by reference AND the reason.
Action wiring 34: IF Session's validate answers valid for a session token digest the cascade set carries THEN an admitted cascade MUST call Session's revoke with the cascade reason.
Action wiring 35: IF Session's validate answers not-known THEN an admitted cascade MUST count the session token digest as not-found AND record a session not found event.
Action wiring 36: IF Session's revoke answers invalid-request THEN an admitted cascade MUST count the session token digest as failed AND record a revoke failure event.
Action wiring 37: An admitted login MUST record the login event ONLY AFTER the login event log entry lands in the login transaction.
Action wiring 38: IF the login event log append fails THEN an admitted login MUST answer storage-failure naming the login-event-log stage.
Action wiring 39: A login event MUST carry the login event log entry's entry id.
Action wiring 40: IF Session's issue answers invalid-request THEN an admitted login MUST answer invalid-request.
Action wiring 41: IF Session's revoke answers already-terminal THEN an admitted cascade MUST count the session token digest as skipped.
Action wiring 42: IF Session's revoke answers not-known THEN an admitted cascade MUST count the session token digest as not-found AND record a session not found event.
Action wiring 43: IF the session-to-credential map, rebuilt as Composition state 7 says, carries no entry for the session token digest of the session token THEN an admitted logout MUST answer not-known.
Action wiring 45: An admitted login MUST write the login event log entry AND the login event in one transaction (Execution Contract Database 1).
Action wiring 46: IF Credential's verify answers verified THEN an admitted login MUST write the session record in the transaction of Action wiring 45.
Action wiring 47: A login succeeded event MUST carry the principal reference the call named, the credential id the credential id read answered AND the session token digest Session's issue answered.
```

NOTE: watch the attempt a refusal erases (Action wiring 2, Term login result).

Term admitted login: a login call whose inputs cleared the boundary predicate.

Term login transaction: the one transaction of Action wiring 45 and 46 — the commit holding the login event log entry, the login event and, where Credential's verify answered verified, the session record; the two maps are written after it, in a transaction of their own (Composition state 3).

Term admitted logout: a logout call whose inputs cleared the boundary predicate.

Term admitted cascade: a [Revoke Sessions For Credential] call whose inputs cleared the boundary predicate.

Term cascade reason: "credential-revocation-cascade:" and the cascade initiation event's id, then ": " and the caller's reason — the join key the revoked Session record keeps, matched whole and never split back into its parts, since an event id is opaque, and what a cascade passes Session's revoke as its reason.
Term stage: credential-id-lookup | session-issue | login-event-log | login-event-record — the stage storage-failure(stage) names (Action wiring 30, 31, 38, Audit arm 13).
Term cascade reason prefix: "credential-revocation-cascade:" — the leading text of a cascade reason (Primitive policy 13), compared character for character: case-sensitive, nothing trimmed, nothing normalized.
Term session revoked event: session_revoked_by_cascade — the cascade's per-session event (Action wiring 23, Invariant 5.2, Check 4.2).
Term cascade events: credential_revocation_cascade_initiated, session_revoked_by_cascade, session_revoke_failure_during_cascade, session_not_found_during_cascade and credential_revocation_cascade_completed — the substrate's events a cascade records.
Term event-derived set: the session token digests the substrate's login succeeded events carry for a credential id — never the session token digests a cascade's own events name.
Term cascade set: the union of the credential-to-sessions map's entry for a credential id and the event-derived set for it.

#### Closure table

Every input an action takes and every answer a call of the three actions can meet — Credential's verify and read, Session's issue, validate and revoke, and Audit Trail's record_action — with where the call lands it and the rule that owns the landing. A constituent call meets the answers its signature declares and the state-unavailable a failed read of the database gives every action (Execution Contract Read 1, Execution Contract Constituent failure 3); a call that never answers is the lost answer of Execution Contract Error model 1, written no answer here. Each action is one transaction (Execution Contract Database 1), the state its guards decide on read inside it (Execution Contract Database 2). A login answering invalid-credential lands an answer, not a refusal, so the call is admitted and its log entry and event commit with it; a refusal writes nothing (Execution Contract Read 4).

**Inputs.**

| Action | Input | Lands | Owner |
|---|---|---|---|
| login | a blank principal reference, credential type or presented material | invalid-request, nothing written | Primitive policy 1, 2, 3 |
| login | a principal reference or credential type over Credential's length bound | invalid-request, nothing written | Primitive policy 10, 11 |
| login | an issued by reference outside the issuer references | invalid-request, nothing written | Primitive policy 12 |
| login | no session duration supplied and none set by the deployment | invalid-request, nothing written | Primitive policy 5 |
| login | a session duration over the retention period the substrate gives a login succeeded event | invalid-request, nothing written | Primitive policy 18 |
| login | a session duration of no length or less, or malformed, or a principal reference over Session's maximum length | invalid-request, nothing written | Primitive policy 19, 20 |
| logout | a blank session token | invalid-request, nothing written | Primitive policy 4 |
| logout | a reason beginning with the cascade reason prefix | invalid-request, nothing written | Primitive policy 13 |
| revoke_sessions_for_credential | a blank credential id, revoked by reference or reason | invalid-request, nothing written | Primitive policy 15, 16, 17 |
| every action | an opaque input | compared byte-exact, never normalized | Primitive policy 6, 7 |

**Credential's verify**, at login.

| Answer | Lands | Owner |
|---|---|---|
| verified | the credential id read, then Session's issue | Action wiring 1, 4, 5 |
| failed-verification | invalid-credential answered, the login event log entry and the login failed event committed together, no session issued | Action wiring 2, 3, 12, 13, 37, 45 |
| state-unavailable | state-unavailable, nothing written | Execution Contract Constituent failure 3 |

**The credential id read**, at login once verify answers verified.

| Answer | Lands | Owner |
|---|---|---|
| the credential carrying the latest registration instant among the effective-active credentials | its credential id, kept for the map write | Action wiring 5 |
| no effective-active credential | storage-failure naming credential-id-lookup, nothing written | Action wiring 30 |
| state-unavailable | state-unavailable, nothing written | Execution Contract Constituent failure 3 |

**Session's issue**, at login.

| Answer | Lands | Owner |
|---|---|---|
| a session token digest | the session, the login event log entry and the login succeeded event committed together, then the maps written; the login result answered | Action wiring 8, 9, 12, 13, 37, 45, 46 |
| invalid-request | invalid-request, nothing written | Action wiring 40 |
| storage-failure | storage-failure naming session-issue, nothing written | Action wiring 31, Execution Contract Constituent failure 1 |
| state-unavailable | state-unavailable, nothing written | Execution Contract Constituent failure 3 |

**The map write and the log append**, at login.

| Outcome | Lands | Owner |
|---|---|---|
| the map write fails | the login result answered; the pair stays on the login succeeded event for the rebuild and the sweep's backfill | Action wiring 10, Reconciliation 20 |
| the login event log append fails | storage-failure naming login-event-log, nothing written, the session included | Action wiring 38, 45, 46 |

**Session's revoke**, at logout, after the map read.

| Answer | Lands | Owner |
|---|---|---|
| the session token digest no entry of the rebuilt map carries | not-known, Session's revoke not called | Action wiring 43 |
| revoked | the logout event recorded, ok answered | Action wiring 14, 16 |
| already-terminal | already-terminal | Action wiring 27 |
| not-known | not-known | Action wiring 15 |
| invalid-request | invalid-request | Action wiring 29 |
| storage-failure | storage-failure, nothing written | Execution Contract Constituent failure 1 |
| state-unavailable | state-unavailable, nothing written | Execution Contract Constituent failure 3 |

**Session's validate**, at the cascade, for every session token digest the cascade set carries.

| Answer | Lands | Owner |
|---|---|---|
| valid | Session's revoke with the cascade reason | Action wiring 19, 20, 34 |
| invalid(expired) or invalid(revoked) | counted skipped, Session's revoke not called | Action wiring 21, 22 |
| invalid(not-known) | counted not-found, a session not found event | Action wiring 35 |
| state-unavailable | state-unavailable, nothing written | Execution Contract Constituent failure 3 |

**Session's revoke**, at the cascade.

| Answer | Lands | Owner |
|---|---|---|
| revoked | counted revoked, a session revoked event | Action wiring 23 |
| already-terminal | counted skipped | Action wiring 41 |
| not-known | counted not-found, a session not found event | Action wiring 42 |
| invalid-request | counted failed, a revoke failure event | Action wiring 36 |
| storage-failure | storage-failure, nothing written | Execution Contract Constituent failure 1 |
| state-unavailable | state-unavailable, nothing written | Execution Contract Constituent failure 3 |

**Audit Trail's record_action**, at a login event, a logout event and each cascade event (the initiation, a session revoked, a session not found, a revoke failure and the completion).

| Answer | Lands | Owner |
|---|---|---|
| an event id | the action goes on to its next write; the cascade reads its set only after the initiation lands | Action wiring 17, 37 |
| invalid-credential, invalid-request or recording-failure | storage-failure, naming login-event-record at a login, nothing written of the action's own; the deployment reads Audit Trail's invalid-credential as a fault and alerts | Audit arm 4, 5, 13, Execution Contract Constituent failure 1, Execution Contract Constituent failure 4 |
| state-unavailable | state-unavailable, nothing written | Execution Contract Constituent failure 3 |

### Wiring decision

```
Wiring decision 1: The composition MUST gate a session's issuance on Credential's verify answering verified.
Wiring decision 2: The composition MUST cascade a credential's revocation to the credential's sessions.
Wiring decision 3: The composition MUST NOT revoke a credential.
```

### Reconciliation

```
Reconciliation 2: The sweep MUST run every reconciliation cadence.
Reconciliation 3: The sweep MUST NOT store a record of the sweep's own.
Reconciliation 4: The sweep MUST close a discrepancy through an ordinary record_action.
Reconciliation 5: The sweep MUST re-emit an owed record the login event log carries.
Reconciliation 7: The sweep MUST NOT examine a session issued outside the issuer references.
Reconciliation 20: IF both maps lack the pair a login succeeded event carries THEN the sweep MUST write the pair into both maps.
Reconciliation 13: The sweep MUST escalate a discrepancy whose age EXCEEDS the escalation edge to the surface Capability requirement 20 supplies.
Reconciliation 14: The sweep MUST NOT examine an event whose age EXCEEDS the retention period the substrate gives that event less the clock allowance.
Reconciliation 21: The sweep MUST match a login event log entry to the entry's mirrored event by the entry id.
Reconciliation 24: The sweep MUST NOT escalate a discrepancy whose age DOES NOT EXCEED the escalation edge.
```

Term logout event: logout_succeeded — the event an admitted logout records where Session's revoke answers revoked (Action wiring 16); a logout answering already-terminal, not-known or invalid-request records none.

---

## Composition-level invariants

Each emerges from the composition; none belongs to one constituent.

- **Invariant 1 — Credential gates issuance.**
  ```
  Invariant 1.1: EVERY session token digest the session-to-credential map carries MUST follow Credential's verify answering verified.
  Invariant 1.2: The composition MUST NOT call Session's issue for a login Credential's verify refused.
  ```
  *Rests on:* Action wiring 1, 2, 4 and 40; Wiring decision 1; Credential's verify answering verified.
- **Invariant 2 — Cascade completeness.**
  ```
  Invariant 2.1: EVERY session the cascade set carried AND Session's validate answered valid for AND the cascade did not count failed MUST stand terminal at the cascade's return.
  Invariant 2.2: The composition MUST NOT read a cascade as covering a session the cascade set did not carry.
  Invariant 2.4: A lost map entry MUST NOT shrink the cascade set by a session whose login succeeded event the substrate holds.
  ```
  *Rests on:* Action wiring 17 through 20, 34, 41 and 42; Wiring decision 2; Reconciliation 20; Session's validate and revoke.
- **Invariant 3 — Session-credential traceability.**
  ```
  Invariant 3.1: EVERY session-to-credential entry's credential id MUST equal the credential id the login's credential id read answered (Action wiring 5).
  ```
  *Rests on:* Action wiring 5 and 9; Composition state 5; Credential's read.
- **Invariant 5 — Audit trail completeness.**
  ```
  Invariant 5.1: EVERY login succeeded event MUST name a session token digest the rebuilt session-to-credential map carries.
  Invariant 5.2: EVERY session revoked event MUST name a session token digest the cascade found valid.
  ```
  *Rests on:* Action wiring 13, 23 and 25; Composition state 7; Primitive policy 18.
- **Invariant 6 — Map inverse consistency.**
  ```
  Invariant 6.1: The credential-to-sessions map AND the session-to-credential map MUST agree.
  ```
  *Rests on:* Composition state 2 through 5; Action wiring 9 and 24.

---

## Examples

### Successful login and session use

A user enters their password in a financial system. The host system calls `login(principal_ref: user_u91, credential_type: "password", presented_material: <raw-password>, issued_by_ref: login_svc_l01)`.

Step 2: `Credential.verify(user_u91, "password", <raw-password>) → verified`. Step 3: a query of the credential records returns `credential_id: cred_c01`. Step 4: `Session.issue(user_u91, login_svc_l01, 3600) → session_token_digest: dig_abc123`. Steps 5–6: `login_event_log` entry and Audit Trail login_succeeded event recorded, committing with the session. Step 7: `credential_to_sessions[cred_c01]` = `{dig_abc123}`; `session_to_credential[dig_abc123]` = `cred_c01`. Return: `tok_abc123`, the token the host delivers, whose digest is `dig_abc123`.

The host system sets a session cookie. On the next request, the host system (or Privileged Access Provisioning) calls `Session.validate(dig_abc123) → valid(principal_ref: user_u91, expires_at: 2026-09-01T11:00:00Z)`, `dig_abc123` being the digest of the presented `tok_abc123`.

### Failed login — wrong password

The user enters an incorrect password. `login(user_u91, "password", <wrong-password>, login_svc_l01)`. Step 2: `Credential.verify → failed-verification(material-mismatch)`. Step 2 path: `login_event_log` entry with `outcome: failed-verification(material-mismatch)`; Audit Trail login_failed event. Return: invalid-credential. No session is issued; no entry appears in `credential_to_sessions` or `session_to_credential`.

### Logout

The user clicks "Log out." The host system calls `logout(session_token: tok_abc123, revoked_by_ref: user_u91, reason: "user-initiated-logout")`. Step 2: `Session.revoke(dig_abc123, user_u91, "user-initiated-logout") → revoked`. Step 3: Audit Trail logout_succeeded (composition-attributed; `requested_by: user_u91` in the data). Return: ok. Subsequent `Session.validate(dig_abc123) → invalid(revoked)`.

### Cascading revocation — compromise response

An incident-response team determines that `cred_c01` (user_u91's password credential) was likely compromised. The identity-management surface calls `Credential.revoke(cred_c01, revoked_by_ref: security_team_s01, reason: "suspected-compromise-2026-09-12")`. The response team then calls `revoke_sessions_for_credential(credential_id: cred_c01, revoked_by_ref: security_team_s01, reason: "suspected-compromise-2026-09-12")`.

The composition first records `credential_revocation_cascade_initiated` event `ev_c01` for `cred_c01`, carrying the revoking reference and the reason, and only then reads the cascade set: `credential_to_sessions[cred_c01]` = `{dig_abc123, dig_def456}` (two sessions were issued over the credential's lifetime), and the trail names no other. For `dig_abc123`: `Session.validate → valid(...)` → `Session.revoke(dig_abc123, security_team_s01, "credential-revocation-cascade:ev_c01: suspected-compromise-2026-09-12") → revoked`; Audit Trail session_revoked_by_cascade. For `dig_def456`: `Session.validate → invalid(expired)` → skipped (lapsed; no revocation write needed). Audit Trail `credential_revocation_cascade_completed` naming `ev_c01` with the four counts. Return: `{revoked: 1, skipped: 1, failed: 0, not_found: 0}`.

Any subsequent Privileged Access Provisioning `exercise_access` call under `tok_abc123` will return `session-invalid` at step 1, before the Capability is presented.

### Regulated adversarial scenarios

Three scenarios the composition must survive in regulated contexts:

**Regulator audit.** A SOX (Sarbanes-Oxley Act) auditor asks *"was the session used to exercise access to the quarter-end journal approval control at 09:14 on 2026-10-15 established under a valid, non-revoked credential?"* The auditor reads the Privileged Access Provisioning `session_access_log` to find `session_token: tok_abc123` was used at that time. The auditor queries `session_to_credential[dig_abc123]` → `credential_id: cred_c01`. The auditor reads the Credential records: `cred_c01` was `Active` at `09:14` (it was revoked at `11:40` on the same day, after the access). The Audit Trail's login_succeeded event for `dig_abc123` shows `attempted_at: 2026-10-15T08:52:00Z`, `credential_id: cred_c01`, `principal_ref: user_u91` in its data. Invariant 1 (credential gates issuance) is the structural guarantee that the session could not exist without a prior verified credential. The auditor's answer is provable.

**Disputed login event.** A user claims *"I did not log in from that location at 03:00 AM on 2026-11-20."* The investigator queries the `login_event_log` for `principal_ref: user_u91` on that date. The entry shows `attempted_at: 2026-11-20T03:00:12Z`, `outcome: success`, `credential_id: cred_c01`, `session_token_digest: dig_xyz789`. The Audit Trail's login_succeeded event corroborates the timestamp and credential used. Credential's Invariant 3 (sole-holder verification) means the presented material matched the verifier registered for user_u91's password credential — the login succeeded because someone presented the correct password. Whether that was the legitimate user or an attacker with the compromised password is a separate investigation; Login's records bound the forensic window: the session was issued at `03:00:12Z` after a successful credential check.

**Breach investigation — cascade completeness.** A security team is investigating a credential compromise. They ask *"how many active sessions were revoked when we cascaded the revocation of cred_c01, and is there any evidence that any session slipped through?"* The Audit Trail shows `credential_revocation_cascade_initiated` event `ev_d07` at `2026-12-03T14:22:00Z` for `cred_c01`, five session_revoked_by_cascade events each naming a distinct session token digest, and `credential_revocation_cascade_completed` naming `ev_d07` with `{revoked: 5, skipped: 0, failed: 0, not_found: 0}`. The completion event is what `Check 4.1` reads first; without it the initiation owes an abandoned event. The trail's login_succeeded events for `cred_c01` name the same five sessions `credential_to_sessions[cred_c01]` carries, so the cascade set was those five, each now `Session.validate → invalid(revoked)`. Invariant 2 is the structural guarantee behind the count: every session the set carried and validate found live stands terminal, and a zero failed count leaves none for a second cascade.

---

## Generation acceptance

An implementation is acceptable when the checks below are provable to an external auditor given the credential records, the session records, the substrate's trail, the two maps and the login event log.

### Conformance checks

```
Check 1.1: An auditor MUST find EVERY login succeeded event naming a session token digest the rebuilt session-to-credential map carries (Invariant 5.1).
Check 1.2: IF a stored session-to-credential entry's login succeeded event EXISTS THEN an auditor MUST find the entry naming the credential id the event carries, the credential id of a credential the credential records carry (Invariant 3.1, Action wiring 47).
Check 2.1: An auditor MUST find the credential-to-sessions map AND the session-to-credential map agreeing (Invariant 6.1).
Check 2.2: An auditor MUST rebuild both maps from the substrate's login succeeded events (Composition state 7).
Check 2.3: IF a login succeeded event's age EXCEEDS the escalation edge THEN an auditor MUST find the event's session token digest in the credential-to-sessions map's entry for the event's credential id AND the session-to-credential map's entry for the session token digest naming that credential id, both maps the deployment stores (Reconciliation 20).
Check 3.1: An auditor MUST find EVERY login call answering the login result or invalid-credential carrying one login event log entry (Composition state 10).
Check 3.2: IF a login event log entry's mirrored event EXISTS THEN an auditor MUST find the entry's outcome matching the mirrored event's action reference (Composition state 10).
Check 3.3: An auditor MUST rebuild the set of login calls answering the login result for a principal reference from the login event log (Composition state 10).
Check 4.1: An auditor MUST find EVERY cascade initiation event carrying a completion event (Action wiring 25).
Check 4.2: An auditor MUST find EVERY session revoked event naming a session the cascade set carried (Invariant 5.2).
Check 6.1: An auditor MUST find EVERY audit event of the composition attested under the service identity (Composes 12).
```

NOTE: EVERY check names the rule the check tests.

NOTE: watch the check over a derived index — Check 1.1 reads the rebuilt map Invariant 5.1 names, and Check 2.3 waits out the reconciliation window the backfill runs in (Reconciliation 20), so a deployment whose map write failed passes both.

### External checks

```
External check 2: An auditor needing the issuer references confirmed MUST read the deployment's own declaration (Capability requirement 10).
External check 4: An auditor needing the service identity's provisioning confirmed MUST read the substrate's actor registry (Capability requirement 8).
External check 5: An auditor needing a constituent's own guarantee confirmed MUST read the constituent's own acceptance (Composes 5).
External check 6: An auditor needing the substrate's own guarantee confirmed MUST read Audit Trail's own acceptance (Composes 6).
```

---

## Non-goals

```
Non-goal 1: The composition MUST NOT register a credential.
Non-goal 2: The composition MUST NOT rotate a credential.
Non-goal 4: The composition MUST NOT offer Session's validate.
Non-goal 5: The composition MUST NOT authorize an action.
Non-goal 6: A deployment needing an authorized action MUST compose Permissions.
Non-goal 7: The composition MUST NOT bound a principal reference's concurrent sessions.
Non-goal 8: The composition MUST NOT renew a session.
Non-goal 9: The composition MUST NOT bind a session to a device.
Non-goal 10: The composition MUST NOT limit a login's rate.
Non-goal 11: The composition MUST NOT hold a second factor.
Non-goal 12: The composition MUST NOT adopt a session issued outside the issuer references.
Non-goal 13: The composition MUST NOT revoke a session issued outside the issuer references.
```

NOTE: the owners — [Session](../atoms/session.idd), whose validate callers call directly (Non-goal 4); the surface that issued a session outside the issuer references (Non-goal 12, Non-goal 13).

---

## Composition notes

```
Composition note 1: A deployment MUST declare which composing patterns the deployment wired in.
Composition note 2: A deployment MUST own a credential's registration, rotation AND revocation.
Composition note 3: A deployment MUST call [Revoke Sessions For Credential] when the deployment revokes a credential, ONLY AFTER Credential's revoke answers revoked.
Composition note 4: A deployment MUST own a login's rate limit.
Composition note 5: A deployment MUST own a second factor.
Composition note 6: A deployment MUST act on the sweep's escalation.
```

---

## Terms

The canonical concepts this spec refers to. Each `term` marker in the prose above links to its term entry here. A term entry states what the concept *is*, in plain English, plus its **Kind** — one of five: **Type** (a thing or category), **Operation** (a behavior), **Member** (a value of an enumerated Type), or, for a named datum, **Field** (a datum a Type carries — *what does it carry?*) or **Parameter** (a value an Operation needs — *what does it need?*). A term entry also names the Type it is a **Member of** / **Field of**, the Operation it is a **Parameter of**, and its **Role** where the domain assigns one. A term entry carries one **Projection** line — the concept's single canonical lowering token, the one place the concrete name stays visible on the pattern — for every Field, Parameter, and pinned/wire Member. Everything else about casing (each target's snake / camel / pascal / const / wire form) is **derived** from that one token by [`tools/harness/term-adapter.mjs`](https://github.com/scottromack/grace-commons/blob/main/tools/harness/term-adapter.mjs), never hand-written. This is a composition, so its own concepts are the emergent cascade action it exposes ([Revoke Sessions For Credential]) — the load-bearing surface neither constituent provides — its own login rejection ([Invalid Credential]), the distinctive `login_event_log` classification it records ([Outcome]), and the cascade result's integrity-gap counter ([Not Known]). The two eponymous thin-wrapper actions — login (verify → issue) and logout (revoke) — are left backticked (their names would also collide with the pattern's heading and the *Logout* example anchor). Its emergent state — the cascade maps (`credential_to_sessions`, `session_to_credential`) and the `login_event_log` — is a composition-introduced surface no constituent provides, left as backticked record tokens. References to the constituent atoms and their operations — Credential's `verify` / `register` / `revoke`, Session's `issue` / `revoke` / `validate`, Audit Trail's `record_action` — the relayed tokens (principal reference, credential id, session token, credential type), the constituent states (`Active` / `Revoked`, and the derived `Expired` effective status), the Audit Trail event types (login_succeeded, session_revoked_by_cascade, …), and the inherited rejections (invalid-request, not-known, already-terminal, storage-failure) remain qualified/backticked, not carded here. *(annotation.md Terms registry; representational only — it changes no guarantee, invariant, or behavior of the composition above.)*

### Vocabulary

Term qualifiers: migrated — rewritten in GRACE lang v0.40 (2026-09-14).

Term terms: composition, constituents, service identity, age, escalation edge, escalation reach, credential-to-sessions map, login event log, login-family events, login event, logout event, seam, transition, issuer references, blank, opaque input, admitted login, admitted logout, admitted cascade, cascade set, login result, session token digest, revocation tally.

Term record verbs: call, answer, read, write, append, store, key, hold, remove, change, rest, rebuild, record, retry, re-emit, close, escalate, examine, revoke, issue, gate, cascade, verify, attest, carry, select, query, offer, serve, compose, inherit, declare, set, configure, provision, rotate, own, act, adopt, bound, renew, bind, authorize, register, count, stand, follow, name, equal, agree, match, find, persist, generate, mint, normalize, compare, skip, union, supply, take, alert, run, limit, shrink, start.

Term actors: the composition; the constituents; the substrate; the host; the transition; a deployment; an auditor; a caller; a principal; the sweep; a session; a credential; an event.

Term cited: Execution Contract Conformance 8 — recursive conformance and the inherited guarantee. The section titled Composition state in `execution-contract.md` — the derived-index and extraction-pending classifications. The section titled Substrate composition invocation in `execution-contract.md` — what naming a composition as a constituent means at runtime. The section titled Logic Confinement Principle in `execution-contract.md` — the seam and the transition. record_action, action reference: Audit Trail.

#### Revoke Sessions For Credential

The composition's load-bearing emergent action: given a credential id, it reads the cascade set — the map's entry and the pairs the trail carries — and revokes every still-`Active` derived session through `Session.revoke`, recording an initiation event, one event per session it acted on (already-terminal sessions are counted, not recorded), and a completion event carrying the counters. Returns `{revoked, skipped, failed, not_found}` (the snapshot accounting), or an inherited rejection. Called *after* an external `Credential.revoke`; it never revokes the credential itself. Neither constituent carries this cascade.

Kind: Operation

#### Invalid Credential

The login answer returned when `Credential.verify` fails (`failed-verification(reason)`): the credential check did not pass, so no session is issued and a failed-login event is recorded. An answer and not a refusal, so the call is admitted and its log entry and event commit with it (Execution Contract Read 4). The observable form of the credential-gates-issuance boundary (Invariant 1).

Kind:       Member
Member of:  the login answer
Role:       Outcome
Projection: invalid-credential

#### Outcome

The `login_event_log` entry's classification of a login call: `success` or `failed-verification(reason)`. Every login call answering the login result or invalid-credential appends exactly one entry (Composition state 10), giving the composition a provable query surface alongside the tamper-evident Audit Trail; a login that answers storage-failure commits nothing, its entry included (Execution Contract Database 1).

Kind:       Field
Field of:   the login-event-log entry
Role:       the login-attempt classification
Projection: outcome

#### Not Known

The [Revoke Sessions For Credential] counter for a data-integrity gap: a session token present in `credential_to_sessions` but absent from the Session records (`Session.validate → invalid(not-known)`, or `Session.revoke` refusing not-known). Session removes no session (Session State 11), so the counter is defensive: it stands for a gap a lost write or a foreign token would leave, never an operating state. Distinct from skipped (sessions already lapsed or revoked); each increment writes a `session_not_found_during_cascade` event for investigation.

Kind:       Field
Field of:   the cascade result
Role:       the integrity-gap count
Projection: not_found

<!-- Term registry — shortcut-reference definitions. These produce no visible
     output; each resolves a term marker to its term entry heading above (kramdown
     auto-generates the heading anchors on GitHub Pages). Standard CommonMark /
     kramdown; no plugin required. -->

[Revoke Sessions For Credential]: #revoke-sessions-for-credential
[Invalid Credential]: #invalid-credential
[Outcome]: #outcome
[Not Known]: #not-known

---

## Standards references

- **NIST (National Institute of Standards and Technology — US federal standards body) SP 800-63B section 7 (Session Management)** — the primary standard for session lifecycle in authenticated systems. The composition's `login → Session.issue` wiring implements the session binding requirement; `logout → Session.revoke` implements the session termination requirement. The [Revoke Sessions For Credential] cascade implements the reauthentication-on-credential-change requirement: when a credential is revoked, all dependent sessions must be terminated.
- **NIST SP 800-53 AC-12 (Session Termination)** — requires that sessions terminate after a defined condition. The composition's logout and [Revoke Sessions For Credential] actions are the two termination surfaces; the expiry instant immutability of Session is the time-bounded termination mechanism.
- **OWASP ASVS V3.1 (Authentication) and V3.3 (Session Termination)** — the OWASP (Open Worldwide Application Security Project) Application Security Verification Standard; the login action's sequencing (verify then issue, with failed attempts recorded) and logout's full revocation (not just cookie deletion) correspond to ASVS requirements for authentication event logging and session invalidation on logout.
- **GDPR (EU General Data Protection Regulation — the European Union's data-privacy law) Article 32 (Security of Processing)** — the `login_event_log` and Audit Trail recording of all authentication events, including failures, contribute to the "appropriate technical measures" Article 32 requires. The [Revoke Sessions For Credential] cascade is a breach-response mechanism that reduces the blast radius of a compromised credential.
- **HIPAA (US Health Insurance Portability and Accountability Act) section 164.312(d) (Person or Entity Authentication)** — the composition's `Credential.verify → Session.issue` wiring is the structural implementation of this requirement: a session is issued only after the principal's identity is confirmed. The Audit Trail records the authentication event for post-incident investigation.
- **PCI DSS (Payment Card Industry Data Security Standard — the card networks' mandatory security rules for cardholder data) Requirement 8.2 (User Identification and Authentication)** and **Requirement 8.6 (Session Management)** — authentication event logging (all login attempts, successful and failed), session termination on logout, and revocation on credential change correspond to PCI DSS structural requirements. The `login_event_log` is the composition-layer record; the Audit Trail is the tamper-evident external-auditor record.
- **SOX section 302 / section 404 (Internal Controls)** — the `credential_to_sessions` map and its cascade action are the structural mechanism for ensuring that a compromised credential's access window can be closed completely and auditedly. Cascade completeness is provable from the Audit Trail records.
- **OpenID Connect Core 1.0** — the composition is the Grace Commons expression of the OIDC (OpenID Connect — an identity layer built on OAuth (Open Authorization) 2.0) login flow: authorization code exchange (credential verification), session establishment (session issuance), and session revocation on logout or token revocation. The atoms' principal reference maps to the OIDC `sub` claim.

Inherited from:

- **Daniel Jackson, *The Essence of Software*** — the freestanding-atom posture that makes the cascade an emergent property of the composition rather than a feature bolted onto either Credential or Session.
- **NIST 800-63B section 4 (Authenticator and Verifier Requirements)** — the upstream standard for Credential's verifier-not-material storage discipline, which this composition inherits transitively.

---

## Status

`done — 2026-11-21` — see the Ledger. Superseded on 2026-11-28 by the unit `composition: Login dissolved, the first dissolve` (Scott, 2026-11-27 6:43 PM Central, "agree"): no Login atom; [Credential](../atoms/credential.idd) offers its credential id as a key that Revoke ends and its Verify as a follow-up, and [Session](../atoms/session.idd) needs both, so its own state (the credential-to-sessions maps, their rebuild and sweep) has no successor; frozen history, no longer a source of truth.

<details markdown="block">
<summary>
    <h2 id="ledger" style="display: inline-block; margin-left: 1.5rem;">Ledger</h2>
</summary>

```
status: done — 2026-11-21
formal: verified — login.tla + 7 twins; login.als + 11 twins (the static data model, 2026-11-12: Invariant 1.1, 1.2, 2.1, 2.2, 2.3, 2.4, 3.1, 5.1, 5.2 and 6.1, with Composition state 13 and Check 3.2 and 4.1, checked on every state of the credential and session records, the login event log with each entry's login event, the two maps (each login's map write a commit of its own, which may fail, and the sweep's backfill), the logouts and the cascades with their sets, answers, counts and events; nothing testable in Alloy for Composition state 4 and 5 (two states compared), Action wiring 17 and 37 (an order inside one transaction) and Check 2.3 (the reconciliation window, a clock); the model found that no state the page's rules reach holds a cascade initiation without its completion, since the cascade is one transaction and its every failure arm commits nothing (Audit arm 13, Execution Contract Constituent failure 1), so Reconciliation 12, 17 and 19 and Check 4.1's abandoned arm were retired to Database 1 on 2026-11-18, the model re-derived the same day with Check 4.1 reading a completion event alone, as Reconciliation 5 has no state for a login's entry, since Audit arm 9 through 11 were deleted); coverage 2026-11-10 (unit formal: more coverage for the yes votes), 2026-11-12: no owed rows, 2026-11-12, 2026-11-18
last gate: 2026-11-29 — Final Critique 26, a delta round (diff base d0b2d011, 12 labels of this page: Composes 5, Capability requirement 16, 22, 25 and 26, Primitive policy 10, 11, 19 and 20, Audit arm 13, Action wiring 5 and 31, and the reached rules of Audit Trail, an ungrounded constituent, with the declared surfaces of Credential and Session), one reader (Linus opencode/minimax-m3; GRID and EOS not run; the Claude reader off), frozen at b346b99c — foundational count 0 after the blind second triage, clean, one sample (Linus's one foundational, that the dissolution note of 2026-11-28 contradicts the rules the diff reaches, so one build hosts Login and one composes Credential and Session, was refuted: the note says Login is dissolved, made no atom, kept as frozen history and no longer a source of truth, which names the one conforming reading, and the finder's cure, which makes the page a wiring specification and binds it to Sign-in Attempts, reverses that ruling (Scott, 2026-11-27 6:43 PM Central, A to F of the Login dissolve); the blind second triage placed it refining at most, Kind C, not foundational; the three refining lines were false (Audit Trail answers invalid-credential, and its payload cap 2 stands, both outside the delta set because unchanged; the session-to-credential map has its rows and the login event log is extraction-pending) or rhetorical; the checker's two code-entry hits, Login answers login result and Revoke Sessions For Credential answers revocation, are cosmetic and left on a page kept as history, and its other five hits placed none; no cure); 2026-11-21 — Final Critique 25, frozen at d0b2d011 — delta, foundational count 0, clean, no sample; Linus's one report, read on Zen's minimax-m3 as the round's one pass, brought two findings and both triages refuted both: a logout whose event recording fails leaves no revoked session without an event, since Audit arm 13 lands the failure as storage-failure by Execution Contract Constituent failure 1 and Database 1 rolls the whole logout back, Session's revoke included (the closure table's row reads nothing written), so the retry revokes and records; and Audit arm 13 names the login-event-record stage only at a login, as the signatures of logout and revoke_sessions_for_credential (a bare storage-failure) and Term stage say; no rule changed, the page is done; 2026-11-21 — Final Critique 24 — delta, frozen at ee66a847 — foundational count 1, not clean, no sample; Linus's one report, read on Zen's minimax-m3 as the round's one pass: it found Action wiring 16 recording a logout event for every admitted logout while the closure table and the model record one only where Session's revoke answered revoked, so an already-terminal, not-known or invalid-request logout left an event whose existence two builds decided differently, cured (Action wiring 16 is conditioned on Session's revoke answering revoked, Term logout event says so); its stated gap, that no rule owns the caller's answer for those three outcomes, was refuted against Action wiring 15, 27 and 29 and the closure table's rows, and its three added rules were not made, since Action wiring 29 answers invalid-request where its third rule answered revoke-failure, so the page stays doing and takes a delta round on the cure; 2026-11-21 — Final Critique 23 — full, frozen at 69152133 — foundational count 2, not clean, three passes of which the EOS pass lapsed (it read freeze.md) and was triaged but not counted; the foundational findings: Login's answer named "the session token Session's issue answers" while Session now answers the digest of the token (EOS, placed refining by its finder and foundational by the second triage), so two builds answered the caller different values, and logout took a session token and called Session's revoke and the maps with it while Session's revoke takes the digest, which Login never declared the host computes (found by no reader, placed by the second triage) (cured: the login result is the token the host delivers as login's answer, Session Capability requirement 13; the maps, the events and the cascade's calls hold and pass the session token digest; logout's digest is supplied at the seam, new Capability requirement 26 and Term session token digest; the examples carry digests); Grid's two foundational reports were refuted (the cited Session rules Operation 8, Operation 55 and String 7 exist in Session, and the reader's old text for Primitive policy 19 is not the page's; Composes 7 holds today, the extraction-pending note being declared debt), as was Linus's one (Execution Contract's Atomicity layers lets the composing layer enclose every recoverable write, Session's issue included, in one transaction, Database 1 and Constituent failure 1); 2026-11-21 — Final Critique 22 — delta, frozen at c84a30d — foundational count 3, not clean, no sample; Linus's three foundational reports: the escalation edge's bound allowed equality, so a deployment that obeyed it left the sweep no age at which to escalate (Capability requirement 21, Reconciliation 13 and 14), cured (a deployment starts an instance only if the retention period exceeds the escalation reach, the edge added to the allowance and the cadence); Check 3.2 and Check 1.2 read an event the substrate had purged as a mismatch, cured (each tests an event that exists); and the session token's live value in the login succeeded and logout events against Execution Contract Logic confinement 21 (Action wiring 47 and 16, Check 2.3), the question Scott ruled on 2026-11-21 02:09Z (Session keyed by a digest the host computes at the seam, Login's maps and events carrying the digest), whose cure waits on Session's revision and the delta round after it; the refining items cured (Check 3.3 names the login calls answering the login result, the sweep's cadence bound with Capability requirement 21) or refuted against Primitive policy 10 and 20 (the reference bounds) and Credential Operation 70 (the registration-instant tie), so the page stays doing and takes a delta round on the cures; 2026-11-21 — Final Critique 21 — full, frozen at f97bef2 — foundational count 7, not clean, no sample; three counted passes (GRID, EOS, Linus): the principal reference left out of the login succeeded event (Action wiring 47), the revoked-session leg of the sweep (Reconciliation 15, 22, 23, Check 5.1, Capability requirement 24, the revocation horizon) that no declared read of Session could feed and Database 1 already closed, retired to Execution Contract Database 1, the credential id read naming no one of two effective-active credentials (Action wiring 5, Check 1.2), a session duration or a principal reference Session refuses that login never checked (Primitive policy 19, 20), a payload cap no rule sized to Credential's length bound (Capability requirement 25) and the sweep's horizon with no owner (Reconciliation 14), all cured, and the session token's live value in the records (Execution Contract Logic confinement 21) owned by the Needs Scott line of 2026-11-20; GRID's audit-failure-after-issue finding refuted against Action wiring 46, Action wiring 38 and Execution Contract Database 1, the Recoverable Invocation finding refuted against the ruling of 2026-11-18 (the cascade is one transaction, the window stays for the backfill), and the refining items cured or refuted, so the page stays doing and takes a delta round on the cures; 2026-11-18 — Final Critique 20 — delta, frozen at 89cb072 — foundational count 0 after the blind second triage, clean, no sample; Linus's one report held no foundational finding, and both triages placed its eight refining items and three rhetorical ones alike: Capability requirement 23's scope cured (the instances that record, or have recorded, into the same substrate), the Contract classification's repair sentence re-pointed to the event-derived set (Action wiring 18, Invariant 2.4), the rest refuted against Composition state 4 and 5, Term login succeeded event, Primitive policy 18, the Contract's Database 2 and Derived index 1, and left as written, so the page is done; 2026-11-18 — Final Critique 19 — delta, frozen at 002a252 — foundational count 1, not clean, no sample; Linus's two foundational reports placed by both triages: the instance of the composition that shares a service identity with another reads that instance's login succeeded events into its cascade set (Term login succeeded event selects by the service identity, and no rule said two instances may not share one), cured (Capability requirement 23: the service identity is distinct across instances recording into one substrate), and Check 4.2's two scopes refuted against Check 1.1 and 4.1's form and Invariant 5.2; the credential-id namespace cure refuted to Credential, which owns its credential ids, the refining items cured (the Contract classification sentence names both maps) or refuted (Term age, Term login event), so the page stays doing and takes a delta round on the cure; 2026-11-18 — Final Critique 18 — delta, frozen at 86a32da — foundational count 1, not clean, no sample; Linus's five foundational reports placed by both triages: Check 2.3 compared the auditor's reading with the event's stamp and spent no clock allowance (Logic confinement 18), cured (Capability requirement 22, Term clock allowance, Term age, the check's age past the window added to the allowance), and four refuted against Primitive policy 18, Term cascade set with Composition state 4 and Action wiring 24, Execution Contract Database 1 with Audit arm 13, and Reconciliation 20; the refining and rhetorical items cured (both maps in the rebuild procedure, the credential in Check 2.3, Term event-derived set) or refuted, so the page stays doing and takes a delta round on the cure; 2026-11-17 — Final Critique 17 — delta, frozen at 5013eb4 — foundational count 0, clean, no sample; Linus's five foundational reports placed by both triages, all refuted against rules of the page and the Execution Contract the delta set did not hold or read past (Composition state 3 and Database 1 for the maps, Constituent failure 1 and Database 1 for the revocation and the cascade-set read, Capability requirement 13 for the cadence, Reconciliation 20 with Capability requirement 21 for Check 4.2), and the refining and rhetorical items cured in wording (Wiring decision 4 deleted to Invariant 2.2, Check 2.3 names the stored maps, the cascade set's map named) or refuted, so the page grounds; 2026-11-17 — Final Critique 16 — full, frozen at 376d0c3 — foundational count 3, not clean, no sample; the revocation instant out of Reconciliation 22's match (a constituent's stamp and the composition's event are two clock readings), the rebuild scoped to a lost entry (Composition state 7, Invariant 2.4) and the login succeeded event scoped to the service identity's own events, all cured, and the refining items cured or refuted against the Execution Contract; 2026-11-15 — Final Critique 15 — delta, frozen at 5ff50de — foundational count 0, clean, no sample; Linus's three foundational reports placed by both triages: one refuted against Action wiring 10, one refining (Action wiring 23) and one rhetorical (Term login transaction), both cured in wording, and the five refining items cured or left as written, so the page grounds; 2026-11-06 — Final Critique 14 — delta, frozen at efa2db9 — foundational count 0, clean, no sample; Linus's one finding (Capability requirement 16, no cross-instance id source) refuted against Logic confinement 16 by both triages, and the Final Critique 13 cure (Audit arm 9 through 11) was read whole with no finding, so the page grounds; 2026-11-05 — Final Critique 13 — delta, frozen at 82d4603 — foundational count 0, clean, no sample; the settle cured Ledger open line 2026-10-29-b, a foundational line no reader had read (Scott's ruling of 2026-11-03 21:53Z), so the page is not grounded and owes a delta round; 2026-11-04 — Final Critique 12 — delta, foundational count 1, not clean, no sample

retired labels: 44, listed in [the history](login.hist.md)
open: none
```

</details>

<details markdown="block">
<summary>
    <h2 id="decisions" style="display: inline-block; margin-left: 1.5rem;">Decisions</h2>
</summary>

Decisions are kept in [the pattern's history](./login.hist.md#decisions), one dated entry for each turn the pattern took; everything smaller lives in the commit that made it: `git log -- compositions/login.md`.

</details>

NOTE: End of Login.
