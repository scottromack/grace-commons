---
title: Audit Trail as an app
audience: common
nav_exclude: true
---

# Audit Trail as an app

<details markdown="block">
<summary>Table of contents</summary>
1. TOC
{:toc}
</details>

## What it is

Audit Trail is an app with no screen. It answers, all at once, the four questions a regulator or investigator asks about any consequential action: what happened, who authorized it, has the record been altered, and was it kept long enough? Its one write, record action, attests the actor, appends the event to the audit log and places the event under retention in one transaction, so a step that is refused leaves nothing behind; the event is then sealed on the schedule the organization running it sets, and the same sealing run seals the invocation journal, so a changed intent or closing record shows as a changed event does; and, while its records can be read, a question about any event it recorded gets a definite answer that tells a lawfully destroyed record from a missing one. It is built from ten atoms, each one freestanding idea of the library with its own records and actions, Event Log and Tamper Evidence among them in two instances each, wired by their own need and offer lines (what each atom asks of another and what it gives), three bond instances (the connections between atoms this page writes itself) and no line of glue (a line no atom or bond carries yet). It replaces the composition [Audit Trail](../../compositions/audit-trail.md), which stays as history: every rule still standing there stands here under its own label, so a page that cites one cites the same rule, and the labels of the rules that went are listed in [the history](index.hist.md).

None of the four record-keeping atoms, as this app wires them, ever deletes a record of its own, which is what makes them trustworthy, so the end of a record's life is not a deletion: when the retention period has lawfully ended, the app ends the retention record and records the event's destruction, which marks on the seal that covers the event exactly which of the records the seal protects were destroyed, and keeps the proof of what was destroyed, while the destruction of the stored content, and the decision to ask for it, are [Defensible Retention](../../compositions/defensible-retention.md)'s, which hands that destruction to the method of destruction the organization running it has declared. What survives is the proof that the record existed and was destroyed lawfully, which is what the regulator asks for.

Audit requirements for financial controls, healthcare access, cardholder data and broker-dealers rest on this structure, and other patterns in the library build on it for their own audit records.

<details markdown="block">
<summary>WHY</summary>

Every regulated system carries the same obligation: when the auditor arrives, the system must answer four questions about any action of consequence — what happened, who authorized it, has the record been altered, and was the retention obligation honored — for any record, on demand, over the regulatory horizon. Each question maps onto one of four atoms. Event Log records the fact and does not bind it to an actor; Actor Identity binds the actor and does not commit to the record's integrity; Retention Window bounds the lifetime and does not detect rewriting; Tamper Evidence detects rewriting and does not name the actor. Stacked, they answer in one structure: an [Audit Record]. The four atoms are unchanged; the app is the wiring — one consolidated audit surface rather than four record sets the auditor correlates by hand. The construction is signed events appended to an immutable log, sealed on a cadence against a tamper-evident structure, and governed by a retention policy whose no-early-purge guarantee is a precondition of Retention Window's own purge (Retention Window Invariant 7).

The app is what was left of the composition once it dissolved into atoms and bonds (the dissolve plan, Scott's design review of 2026-12-06), on Scott's answers of 2026-12-09 1:39 PM Central ("yes to all"): record action is one transaction, its partial-state rules retired; the attestation id travels inside the payload the app builds, so what an attestation attests is unchanged and no invariant moves; everything still standing on the composition moved here under its own label; and the verify outcome words went to [the shared vocabulary](../../shared-vocabulary.md).

</details>

**Walkthrough.** A regulated bank deploys the app as the canonical audit trail for its core ledger: `retention_policy = sox_7_year` (SOX, the Sarbanes-Oxley Act: seven years, then a max purge delay of 60 days); `seal_cadence = every 1000 events or 60 seconds, whichever first`; `slice_cap = 5000 events`; `seal_mechanism = SHA-256 hash chain, newest link anchored synchronously at seal time to an RFC 3161 (Request for Comments 3161) time-stamp authority`, linked across seals (SHA-256: Secure Hash Algorithm, 256-bit — a standard cryptographic hash function); `record_action_completion_bound = 30 seconds`; `purge_completion_bound = 5 minutes`; `seal_completion_bound = 2 minutes`; `call_pause_bound = 2 seconds`; `payload_cap = 64 kilobytes`, matching the wired Event Log instance; the sweep at its defaults, a 5-minute cadence and a one-hour closure window, under `reconciliation_operator = svc_audit_ops`. Instance start 25 holds because 4 seconds is below every completion bound.

1. **A wire-transfer authorization arrives.** `record_action(wire_w91, supervisor_s12, supervisor_credential, {amount: 50000, counterparty: ...})`. Actor Identity → `attestation_a44`; the audit log → `event_e9301`; Retention Window, following the Append → `retention_r9301` with `retention_until = 2033-05-10`, the three committed in one transaction; the event lands in the unsealed tail. Returns `event_e9301`.
2. **The cadence fires.** The thousand-event arm trips first: [Seal Now] runs over the slice `[8302 .. 9301]`, whose last member is `e9301`. The chain's newest link is anchored to the time-stamp authority synchronously, within the seal call — which is what entitles the record to carry anchoring instant at all; batched anchoring after the fact is a separate External Anchoring pattern — and `evidence_s127` is recorded with `anchored_at = 2026-05-10T14:33:00Z`. The seal's record set reference names `[8302 .. 9301]`, its coverage; sealed through, read from the seal records, is now 9301. In the same firing [Seal Journal] seals the invocation journal's records past journal sealed through under its own lock, by the journal seal.
3. **Six years later, a SOX section 404 audit.** *Show me the supervisor authorization on wire w91, and prove it hasn't been altered.* `read_record(e9301)` returns the [Audit Record] in one shot: action `wire_w91`, actor `supervisor_s12`, attestation `a44`, retention `r9301` in *retained*, and coverage `s127` over `[8302 .. 9301]` — the instruction for the next call. This deployment runs interval cadence, so the auditor pulls all thousand payloads for that range — through Event Log's range read where the log is online, from the archive otherwise — and calls `verify_record(e9301, payloads_8302_through_9301)`. Retention reads *retained* (no purged short-circuit), the event is present, the attestation verifies against `s12`'s public material, `s127` is the covering seal, the presented range passes through to Tamper Evidence's Verify, and its thousandth payload, `e9301`'s, matches the stored event byte for byte. Returns `verified`. Under a per-event cadence the same call would carry `e9301`'s single payload; the argument is the same argument, only its extent moves.
4. **Seven years and one month later.** Defensible Retention's `purge_event(e9301)` finds `e9301` on its nightly list of events whose retention has elapsed, reads the event with `read_record(e9301)`, and finds `s127` covering it (`9301 ≤ sealed_through`), so it asks for no seal. It calls `record_destruction(e9301)`: Retention Window's Purge of `r9301` moves the retention to *purged* with `purged_at = 2033-06-14`; `9301` joins `s127`'s purged events — just that one number, since the other 999 members are under their own retentions — and the same transaction captures the pair `(e9301, a44)` before anything is destroyed. Destruction of Event Log's data field for `e9301` and of `a44`'s proof is the cascade's, delegated to the erasure mechanism the deployment wired under Defensible Retention (here per-event content-key shredding at the storage layer), which shreds both and reports destroyed. The Event Log entry's and the attestation's stored fields are byte-for-byte what they were; the key is gone, so the payload and the proof no longer read, while `a44`'s action reference, actor reference and attestation instant still do. `verify_record(e9301, ...)` now returns `failed-verification(purged)`, read off `r9301` before any call of Actor Identity's Verify. No re-seal follows: `s127` stays the one seal over `[8302 .. 9301]`, and its 999 survivors answer `unverifiable(partially-purged-coverage)` for the rest of their retained lifetimes — unknown, not bad. A bank that could not accept that composes Seal Lifecycle *(forthcoming)*, at the cost of a mechanism round-trip per purge and a pattern to wire.
5. **A subsequent regulator inquiry.** *What happened to wire w91?* The retention records hold `r9301` in *purged* with purge instant inside the lawful window; the seal records retain `s127` indefinitely, now carrying `9301` in purged events and still the cover for its other members; the attestation records retain `a44` with its surviving fields readable. `read_record(e9301)` sees *purged*, takes `(e9301, a44)` out of the destruction record, and reads the *who / what / when* off `a44` — so the answer is not merely *something was destroyed* but *the authorization `a44` records, `supervisor_s12`'s of `wire_w91` attested at that moment, was destroyed lawfully on 2033-06-14*: the fields read as recorded, no longer verifiable, since [Verify Record] answers `failed-verification(purged)` once the proof is destroyed.

**Walkthrough — rejection paths.**

**Attest succeeds, append is refused.** `record_action(wire_w92, supervisor_s12, supervisor_credential, {amount: 75000, ...})`.

1. Step 1 passes: both references are far inside the 1-kilobyte cap and the full constructed payload is about 2 kilobytes against the 64-kilobyte cap. Nothing is recorded yet.
2. Step 2: Actor Identity's Attest answers `attestation_a45`, inside the action's one transaction.
3. Step 3: the audit log's Append of the full constructed payload — the wired Event Log instance was reconfigured to a 1-kilobyte cap and refuses invalid-payload, payload cap and the instance's cap disagreeing (payload cap 4). `event_e9302` does not exist and never will.
4. The app answers `invalid-request` carrying step-3, a deployment fault, and the action commits nothing: `a45` was attested inside the transaction the refusal ends, so no attestation is left without its event (record action step 7.10; Execution Contract Database 1). No owed record is written and nothing waits for the sweep.
5. The deployment restores the cap, and the caller may call again: a second call attests afresh and records the event once.

Had data been 80 kilobytes, the rejection would have arrived at step 1 as `invalid-request` carrying step-1, before Actor Identity is called — that is why the size check sits where it does.

**Selected rejection and outcome runs.** Selected, not exhaustive; each makes a distinction the app is built on legible.

**`unverifiable(attestation-registry-unavailable)`.** During the same audit, `verify_record(e9308, payloads_9302_through_10301)`: retention *retained*, log entry present, Actor Identity's Verify of `a51` — and the registry is unreachable behind a network partition. Step 3 does not prefix registry-unavailable; it routes it to step 6, which returns `unverifiable(attestation-registry-unavailable)`. Steps 4 and 5 do not run, so no integrity claim is made either way. The auditor records the outage, not a finding, and retries when the registry returns.

**A lenient-mode verify in the unsealed tail.** A second deployment — an internal operations trail over write-once storage, `seal_cadence = every 6 hours`, `unsealed_tail_mode = lenient` — records `e440` at 09:12 and verifies it at 09:20. `read_record(e440)` reports *unsealed tail* (`440 > sealed_through = 431`). `verify_record(e440, e440_payload)`: retention *retained*, log entry present, attestation verifies; step 4 finds no covering seal and, under lenient, treats coverage as satisfied, skips step 5, finds no availability failure at step 6, and returns `verified` at step 7. The same call against the bank's strict instance returns `failed-verification(unsealed)` — same records, different declared posture, visible in unsealed tail mode.

**invalid-credential — rejected before anything is written.** A terminated supervisor's smart card: `record_action(wire_w95, supervisor_s12, revoked_credential, {...})`. Step 1 passes; step 2's attest refuses invalid-credential; the app propagates it and stops. No attestation, no event, no retention, no seal attempt, no orphan. The log carries no trace of the attempt — the scope line of Failed attribution 1; a deployment that must audit the attempt composes a Failed-Attempt Log *(forthcoming)*.

**Regulated deployments.**

*Banking — SOX section 404.* Every action against the general ledger is recorded with the controller's attested approval, retained 7 years per SOX section 802, sealed in a hash-chained log anchored to a qualified time-stamp authority; the external auditor walks the trail without privileged database access, and [Verify Record] over each in-scope action is what *adequate internal controls* operationally means.

*Healthcare — HIPAA (US Health Insurance Portability and Accountability Act) section 164.312(b).* Every read, write or amendment of protected health information is recorded with the clinician's attestation, retained for the longer of HIPAA's 6-year baseline or state law, sealed in a per-patient Merkle tree (a hash tree whose one root hash commits to every record beneath it); a section 164.524 access request and a breach investigation walk the same trail.

*Payments — PCI DSS (Payment Card Industry Data Security Standard) Requirement 10.* Every access to cardholder data, every export, every key-management operation is recorded with the operator's attestation, retained per Requirement 3.1, chained by HMAC (Hash-based Message Authentication Code) per 10.5; the annual assessment by a Qualified Security Assessor (an auditor the card industry certifies) runs [Verify Record] over the year's high-risk actions.

*Pharmaceutical — 21 CFR (Code of Federal Regulations — the codification of US federal agency rules) Part 11.* Every change to an electronic batch record is recorded with the operator's qualified electronic signature, retained per the predicate rule, sealed in a hash chain; an inspection by the US Food and Drug Administration produces the verified history of any batch, and the properties of a record that is attributable, legible, contemporaneous, original and accurate are the app's emergent property.

*Communications — US Securities and Exchange Commission Rule 17a-4.* Every business communication at a registered broker-dealer is recorded with the originator's attestation, retained 3–7 years with the first two immediately accessible (composing a Storage Tier *(forthcoming)*), Merkle-tree sealed; a FINRA (Financial Industry Regulatory Authority) examination and a litigation discovery walk the same trail. Write-once storage is one mechanism the app can be realized over; the app names the structural form.

**Regulated adversarial scenarios.**

**Regulator audit — "show me the complete, verifiable history of action X over the retention horizon."** *Every event referencing action X* is a query by payload field, so the enumeration is a composed Reverse Index *(forthcoming)*, not a passthrough (Action wiring 3, Action wiring 4); a sequence-number or wall-time window would pass straight through. From there the app answers per event: `verified` for each retained event, the *purged* retention record for each destroyed one. Invariants 1, 2, 3 and 8 make the answer provable.

**Disputed action — "I didn't do that."** The investigator retrieves the event and calls [Verify Record]. If `verified`, the attestation binds the named actor to the named action at attestation instant (Actor Identity's non-repudiation contract, through Invariant 5); the actor cannot plausibly deny it without claiming credential compromise, which Compromise Disclosure *(forthcoming)* handles by new records, never by mutating the trail.

**Breach forensics — "when was the trail compromised?"** The responder walks every seal in sealing instant order — one seal per range, never a replacement — running [Verify Record] against representative events in each range. The most recent seal that returns `verified` end-to-end and the next that returns `failed-verification(seal-proof-invalid)` bound the forensic window, provided the mechanism is chained across seals (seal mechanism 2); under independent per-range seals a failed seal narrows the tampering only to its own range, and the responder gets a set of compromised ranges rather than a window — which of the two the mechanism is, the deployment declares, since mechanism opacity hides it (Tamper Evidence Invariant 8). An `unverifiable(...)` result bounds nothing: under the availability reasons the responder retries; under partially-purged-coverage the responder steps over the seal to the nearest presentable one, which widens the window rather than falsifying it. Where seals carry anchoring instant from a time-stamp authority outside the adversary's reach, the upper bound on the time of tampering is independently established.

**Standards references.** The app is the structural form of what every major audit regime requires: SOX section 404 (internal control over financial reporting) and section 802 (records retention); HIPAA section 164.312(b) (audit controls) and section 164.530(j) (documentation retention); PCI DSS Requirement 10 — 10.2, 10.3, 10.5, 10.7; 21 CFR Part 11 (records that are attributable, legible, contemporaneous, original and accurate, and complete, consistent, enduring and available besides); Securities and Exchange Commission Rule 17a-4 and FINRA Rule 4511 (composing with Storage Tier); ISO/IEC 27001 (the information-security standard of the International Organization for Standardization and the International Electrotechnical Commission) clause A.12.4.1–4 (the clock-synchronization control via Trusted Timestamping); GDPR (General Data Protection Regulation — the European Union's data-protection law) Articles 30 and 32; eIDAS (the European Union's Regulation 910/2014 on electronic identification, authentication and trust services) qualified preservation, with anchoring instant from a qualified time-stamp authority as the time anchor, what that time proves belonging to Trusted Timestamping *(forthcoming)* (Tamper Evidence Non-goal 9); DoD 5015.02-STD (the US Department of Defense's design criteria for electronic records management software); NIST SP 800-92 (Special Publication 800-92 of the National Institute of Standards and Technology — the US federal standards body); Basel III BCBS 239 (the Basel Committee on Banking Supervision's principles for risk data aggregation and reporting). A GDPR Article 17 erasure request that collides with a retention obligation is a composed Erasure Coordination pattern's decision, not this app's (Non-goal 6). The four atoms carry their own standards inheritance. It inherits from Daniel Jackson, *The Essence of Software* — a composition is the wiring of freestanding concepts, not a new primitive; from the audit-grade systems literature — the internal-control framework of the Committee of Sponsoring Organizations of the Treadway Commission, Control Objectives for Information and Related Technologies and SOC 2 (Service Organization Control 2 — an audit standard for service-provider security controls) name attribution, integrity, retention and event recording as the four pillars the frameworks assume but never specify; and from Schneier and Kelsey 1999, *Secure Audit Logs to Support Computer Forensics*, the original formal framing of cryptographically protected audit logs.

## Jobs

An app with no screen has jobs all the same: each has one acceptance check, the test that says the app does it.

1. **Record an action of consequence.** Check: record action answers an event id whose event carries a committed attestation id inside its own payload and exactly one retention, committed in the one transaction; a refused record action commits nothing (Invariant 1.3, Invariant 2.1, record action step 7.10).
2. **Answer for one event.** Check: where every read of the atoms answers and the event's data reads, read record answers exactly one of the audit record and not-known (Invariant 6.1).
3. **Prove a record unaltered.** Check: verify record answers verified only where the attestation verifies and either the covering seal verifies the presented record set and the presented member matches the stored event byte for byte, or the event has no covering seal and the unsealed tail mode is lenient (verify record step 3.8, 4.5a, 4.5b, 5.5, 5.6, 7.1); and verify journal record answers verified only where the journal covering seal verifies the presented record set and the presented journal member matches the stored journal record byte for byte (verify journal record step 3.5, 3.6, 4.1).
4. **Seal on schedule.** Check: every event whose sequence number does not exceed sealed through is covered by exactly one seal, and every record of the journal stream whose sequence number does not exceed journal sealed through by exactly one journal seal (Invariant 3.1, Invariant 3.3).
5. **End a record's life lawfully.** Check: record destruction commits the purge of the event's retention only with the event's deletion record, and verify record then answers failed-verification carrying purged for the event (Invariant 4.2, verify record step 1.2).

## Atoms

Ten, each used as it stands, Event Log and Tamper Evidence each in two instances (Term audit log, Term journal instance; Term audit seal, Term journal seal):

- **[audit Event Log](../../atoms/event-log.idd)** — the audit log: the append-only, totally ordered events the *what happened* answer is read from; record action alone appends to it (Composes 10a).
- **[journal Event Log](../../atoms/event-log.idd)** — the invocation journal: the intents and closing records Durable Intent and the sweep append, kept off the audit log (Composes 22).
- **[Actor Identity](../../atoms/actor-identity.idd)** — the verifiable attribution the *who authorized it* answer is read from; its instance keeps the attestation records.
- **[Retention Window](../../atoms/retention-window.idd)** — the policy-bounded lifetime the *was the retention honored* answer is read from; its instance, configured with the host's regulatory policy or a policy selector, keeps the retention records.
- **[audit Tamper Evidence](../../atoms/tamper-evidence.idd)** — the audit seal: the integrity proof the *has the record been altered* answer is read from; its instance keeps the seal records, sealing ranges of the audit log on the seal cadence (Composes 4).
- **[journal Tamper Evidence](../../atoms/tamper-evidence.idd)** — the journal seal: its instance keeps the journal seal records, sealing ranges of the invocation journal on the seal cadence, so a change to an intent or a closing record shows (Composes 4d; Bonds journal 11).
- **[Deletion Record](../../atoms/deletion-record.idd)** — the permanent record that an event was lawfully destroyed, and under which retention; its instance keeps the deletion records record destruction records, each carrying the event's attestation id, from which a purged event's attribution and a seal's purged events are read.
- **[Lease](../../atoms/lease.idd)** — the guard: the sealing lock the sealing leg takes (Term need guard), and the critical sections Durable Intent and the sweep take, one holder at a time over each key.
- **[Owed Record](../../atoms/owed-record.idd)** — the durable record that a write is owed; its instance keeps the cascade obligations Defensible Retention's cascade records (Composes 18).
- **[Sweep](../../atoms/sweep.idd)** — the run that closes an overdue owed record as it closes an intent: it probes, writes only what it reads back, and escalates what it cannot settle to a person.
- **[Durable Intent](../../atoms/durable-intent.idd)** — the intent written before Defensible Retention's re-drive of a cascade and the outcome after it, which the sweep finishes where the leg dies between them.
- **[Condition Register](../../atoms/condition-register.idd)** — what a run of the sweep saw: a sighting once per subject, a standing condition once per span.

Owed Record, Sweep, Durable Intent and Condition Register serve Defensible Retention's cascade alone since record action became one transaction: a refused record action leaves nothing owed, so the owed records, the sweep's runs and the intents are the cascade's, whose re-drive is still needed, the destruction of an event's content being handed to the erasure mechanism outside the transaction (Defensible Retention Re-drive 1 through 11). Not in the app: Legal Hold, the erasure mechanism and the business records' Retention Window, which are Defensible Retention's; and Seal Lifecycle, Reverse Index and the other composing patterns the vocabulary names, each *(forthcoming)* or a deployment's.

```
Composes 1: EXACTLY ONE Event Log instance MUST serve the app as the audit log.
Composes 2: EXACTLY ONE Actor Identity instance MUST serve the app.
Composes 3: EXACTLY ONE Retention Window instance MUST serve the app.
Composes 4: EXACTLY ONE Tamper Evidence instance MUST serve the app as the audit seal.
Composes 4a: EVERY instance Composes 1 through 4 names MUST serve this app alone, so that no record another composition or a direct caller wrote enters an enumeration the app reads.
Composes 4b: EXACTLY ONE Deletion Record instance MUST serve the app, and this app alone.
Composes 4c: EXACTLY ONE Event Log instance MUST serve the app as the journal instance, and this app alone.
Composes 4d: EXACTLY ONE Tamper Evidence instance MUST serve the app as the journal seal, and this app alone.
Composes 5: The app MUST call Actor Identity's Attest at [Record Action] step 2 alone.
Composes 6: The app MUST call Actor Identity's Verify at [Verify Record] step 3 alone.
Composes 7: The app MUST read an attestation's surviving fields through Actor Identity's declared read.
Composes 9: The app MUST call Retention Window's Place Under Retention at [Record Action] step 4 alone.
Composes 9a: The app MUST NOT place a retention over an event a retention already stands over.
Composes 10: The app MUST call Retention Window's Purge at [Record Destruction] step 1 alone.
Composes 10b: The app MUST call Deletion Record's Record Destruction at [Record Destruction] step 2 alone.
Composes 10a: The app MUST call the audit log's Append at [Record Action] step 3 alone.
Composes 13: The app MUST call the audit seal's Seal from [Seal Now] alone.
Composes 13a: The app MUST call the journal seal's Seal from [Seal Journal] alone.
Composes 14: The app MUST call the audit seal's Verify at [Verify Record] step 5 alone.
Composes 14a: The app MUST call the journal seal's Verify at [Verify Journal Record] step 3 alone.
Composes 18: IF a Defensible Retention cascade runs over the audit log THEN EXACTLY ONE Owed Record instance MUST serve the cascade.
Composes 19: IF a Defensible Retention cascade runs over the audit log THEN EXACTLY ONE Sweep instance MUST serve the cascade.
Composes 20: IF a Defensible Retention cascade runs over the audit log THEN EXACTLY ONE Durable Intent instance MUST serve the cascade's re-drive leg.
Composes 21: IF a Defensible Retention cascade runs over the audit log THEN EXACTLY ONE Condition Register instance MUST serve the app.
Composes 22: The Durable Intent instance and the Sweep instance MUST NOT append to the audit log (Composes 10a).
```

Owning the retention records' purge (Capability requirement 9), the app owns joint enforcement as well (Retention Window Simultaneous retention 6a), and Composes 4a and 9a leave it nothing to serialize: no record reference of the instance carries two retentions, since record action places one retention over the event id its own Append mints, in the Append's transaction (Composes 9, Composes 10a; Bond instance 1).

Term audit log: the app's audit Event Log, the one Event Log instance that serves the app as the audit log (Composes 1).

Term journal instance: the app's journal Event Log, which keeps the invocation journal Durable Intent and the sweep append to (Bond instance 2, Bond instance 3), and never an event of the audit log (Composes 22).

Term audit stream: the one stream of the audit log, the bytes of the string `audit events` in the encoding Execution Contract Logic confinement 10 names (Event Log Term supplied stream, Operation 24).

Term attestation records: the records of the app's Actor Identity instance.

Term retention records: the records of the app's Retention Window instance.

Term audit seal: the app's audit Tamper Evidence, the one Tamper Evidence instance that seals the audit log (Composes 4).

Term journal seal: the app's journal Tamper Evidence, the one Tamper Evidence instance that seals the journal stream (Composes 4d).

Term journal stream: the one stream of the journal instance, the bytes of the string `invocation journal` in the encoding Execution Contract Logic confinement 10 names (Event Log Term supplied stream, Operation 24), the invocation journal that Durable Intent's journal need and Sweep's journal need each name (Durable Intent Term need journal, Sweep Term need journal; Bonds journal 8).

Term seal records: the records of the audit seal.

Term journal seal records: the records of the journal seal.

Term deletion records: the records of the app's Deletion Record instance.

Term owed records: the records of the app's Owed Record instance.

Term surviving fields: an attestation's attestation id, action reference, actor reference and attestation instant — Actor Identity's five-field record less the proof.

## Bonds

Bond kinds are [the bonds page](../../bonds.md)'s, one source; this app writes the three bond instances below and defines no kind.

The [connector diagram](./connections.md) draws these bonds, generated from the atoms' need and offer lines and never drawn by hand.

Every need of the ten atoms, each instance's needs its own, meets the offers of the ten as follows. Durable Intent's guard need and Sweep's guard need meet Lease's guard offer alone, and so does the app's own guard need on the sealing lock (Term need guard), so the one Lease serves the three with nothing written, each over its own key (Bonds Bond 8, Bond 9). Sweep's key need of invocation id meets Durable Intent's key offer alone, and its key need of owed id meets Owed Record's alone, so each bond forms with nothing written (Bond 8). Durable Intent's journal need and Sweep's journal need each meet the journal offer of both Event Log instances, since an offer of an atom the app lists twice is each instance's offer (Bonds Term atom instance): both are ambiguous needs, and by Bond instance 2 and Bond instance 3 the journal Event Log serves them, so no intent and no closing record reaches the audit log (Composes 22). Durable Intent's journal need names the tamper sealed and the journal Event Log's journal offer names the type opaque under tamper, so the app shows a change to every record the need appends (Bonds journal 11): the journal seal seals the journal stream on the seal cadence ([Seal Journal]), and [Verify Journal Record] answers whether a sealed record has changed. Retention Window's follow-up need meets the follow-up offer of both Event Log instances, an ambiguous need too: by Bond instance 1 the audit log's offer serves it, so every Append of the audit log that answers appended is followed, in the Append's transaction, by Retention Window's Place Under Retention of the event id the answer carries as the record reference, the app supplying the resolved policy as the policy reference (Bonds Follow-up 1, Follow-up 2, Follow-up 8; record action step 4.3), and a refused placement leaves the Append uncommitted too (Follow-up 5). No Append of the journal Event Log is followed. Actor Identity, Tamper Evidence, Deletion Record, Owed Record and Condition Register offer keys that no need of the ten meets, and need nothing. Durable Intent's commit and Sweep's act probe are contract needs and no bond needs: the leg that runs them, Defensible Retention's re-drive, meets them at the edge (Contracts, Contract 5; Defensible Retention Re-drive 5, Re-drive 6).

```
Bond instance 1: audit Event Log's follow-up offer MUST serve Retention Window's follow-up need (Bonds Bond 7).
Bond instance 2: journal Event Log's journal offer MUST serve Durable Intent's journal need (Bonds Bond 7).
Bond instance 3: journal Event Log's journal offer MUST serve Sweep's journal need (Bonds Bond 7).
```

<details markdown="block">
<summary>WHY</summary>

Record action's Append follows Actor Identity's Attest in the app's own flow, and not by a follow-up bond: the app calls Append in record action's one transaction with the full constructed payload it builds, the attestation id Attest answers inside it (the section titled What the app does in [`execution-contract.md`](../../execution-contract.md); Execution Contract Database 1). A follow-up need on Append fills Append's first input, its data, from the followed answer (Bonds Follow-up 2), so one that took the attestation id would append the attestation id alone; and one that took nothing would meet every follow-up offer of an app's atoms (Bonds Bond 3), Credential's Verify in the to-do apps among them. Place Under Retention follows Append by the bond, since the event id Append answers is the record reference the placement takes first.

</details>

The sealing lock is the guard the app needs, met by [Lease](../../atoms/lease.idd)'s guard offer: one holder at a time over the sealing lock key (Bonds Term guard), so the read-seal-advance sequence is serialized per instance across every run of the sealing leg and every process serving the instance (seal now 17, 31), and the seal records are written only under it (Bonds guard 1).

Term need guard: key opaque; holder opaque; span duration; calls take, remaining, release; arms expires_at, unavailable, remaining_term, none, released, not-held, no answer; writes seal records, journal seal records.

The need is the sealing leg's and the app's, met by Lease's guard offer: its key is the sealing lock key, or for [Seal Journal] the journal sealing lock key, and its holder the seal holder. Its span is seal completion bound plus the time resolution (Per-act critical section 1e, 15c), and a take waits no longer than Lease's arrival term (Lease Operation 3).

Term sealing lock: the guard Lease grants on the sealing lock key to a take of the guard need, which serializes the read-seal-advance sequence per instance.

Term sealing lock key: opaque — the one key of the instance's sealing lock, the same on every node serving the instance.

Term journal sealing lock: the guard Lease grants on the journal sealing lock key to a take of the guard need, which serializes [Seal Journal]'s read-seal-advance sequence per instance.

Term journal sealing lock key: opaque — the one key of the instance's journal sealing lock, the same on every node serving the instance, apart from the sealing lock key.

Term seal holder: opaque — the value naming one take of the sealing lock or of the journal sealing lock, minted fresh for every [Seal Now] attempt and every [Seal Journal] attempt, so that no two takes carry one value.
NOTE: watch the fresh holder value (Term seal holder).

### The app's checks and answers

The app's own rules stand here under the labels the composition gave them, so a page that cites one cites the same rule: the reads it makes of its atoms, its settings, its input checks, each action's steps, its legs, its invariants and its checks. A label missing from a family is a rule that went; [the history](index.hist.md) lists each, with what owns it now.

#### Reads of the atoms

No element: the app keeps nothing beside its atoms' records. A refused [Record Action] leaves nothing owed, since its writes commit together or not at all (record action step 7.10); what Defensible Retention's cascade leaves owed is [Owed Record](../../atoms/owed-record.idd)'s, and what a run of the sweep sees is [Condition Register](../../atoms/condition-register.idd)'s (*Reconciliation*, below); erasure outcomes, the cascade's element, are [Defensible Retention](../../compositions/defensible-retention.md)'s. The app keeps no index of its own: the event, its retention, its attestation id and a seal's range are read where a constituent keeps them (*Read from the constituents*, below). The destruction record is no element of its own: it is the event's deletion record, a constituent's record, from which the purged events and the pair are read.

Retention state is Retention Window's, cited and not redeclared (GRACE-lang Closed vocabulary 17), with its two members, retained and purged: an event's retention state is that of the retention whose record reference is the event's event id, and an event no retention covers has none.

Term live event: an event whose retention state DOES NOT EQUAL purged, an event no retention covers included.

Term purged: said of an event whose retention state EQUALS purged, Retention Window's member, cited and not redeclared (GRACE-lang Closed vocabulary 15).

**Read from the constituents.** What the app once kept beside the constituents' records as indexes, it reads where a constituent keeps it (the section titled App state in [`execution-contract.md`](../../execution-contract.md): a fact a constituent's own read gives is no element).
```
Composition state 8: [Read Record], [Verify Record] and [Record Destruction] MUST read the event from the audit log by the event id the caller supplies (Event Log Operation 28, Operation 29).
Composition state 9: The app MUST read an event's retention from the retention records by the event's event id as the record reference (Retention Window Operation 29, Operation 39).
Composition state 10: The app MUST read the attestation id of an event no destruction record names from the event's payload (Invariant 1.3).
Composition state 11: The app MUST read the attestation id of an event a destruction record names from that destruction record, the key value under the key word attestation id (Action wiring 18).
Composition state 12: The app MUST read a seal's range from the record set reference the seal record carries (Tamper Evidence State 3, Operation 27, Operation 28).
```

Term seal coverage: for each evidence the seal records hold, the contiguous sequence-number range its record set reference names, read by Composition state 12 and kept nowhere else, with the seal's purged events; what tells the verifier which record set to present.

Term slice reference: slice_ref — the record set reference [Seal Now] passes to the seal: the host's encoding of the slice's first and last sequence number and of the count of events the slice holds (Tamper Evidence Term record set reference).

Term purged events: the sequence numbers, within one seal's range, of the events a destruction record names — read, for each event the audit log's Read of that range returns, by Deletion Record's Read Deletion Record of the event's event id, and kept nowhere else; each deletion record is recorded before the destruction of the event's content is delegated (Defensible Retention purge event step 2.4).

Term covering seal: the evidence whose seal coverage range contains the event's sequence number.

Term sealed through: the maximum sequence number over every seal coverage range, read from the seal records at each read and never from a process-local cache (seal now 17, 18); zero for empty seal records.

Term unsealed tail: the events whose sequence number EXCEEDS sealed through.

#### Settings

```
Capability requirement 2: The deployment MUST alert on invalid-query from an app-built query as a deployment fault.
Capability requirement 3: The app MUST NOT surface invalid-query from an app-built query as an outcome of any action.
Capability requirement 3a: The app MUST land an invalid-query from an app-built query where a failed read of that query lands.
Capability requirement 5: The deployment MUST supply record set match at Tamper Evidence's seam from the presented record set and the evidence's record set reference.
Capability requirement 6: The deployment MUST judge record set match against the record set reference the seal committed to.
Capability requirement 6a: IF the presented record set's count of events DOES NOT EQUAL the count the slice reference carries THEN the deployment MUST answer record set match no.
Capability requirement 6b: The deployment MUST NOT answer record set match no on a ground other than the grounds of Capability requirement 6a and Capability requirement 6c.
Capability requirement 6c: IF the presented record set's count of events DOES NOT EQUAL the count the journal slice reference carries THEN the deployment MUST answer record set match no at the journal seal's seam.
Capability requirement 8: The deployment MUST supply content readable at the seam of the audit log's Read and Read Event and of Actor Identity's Read, for EVERY event and EVERY attestation the read answers.
Capability requirement 9: The deployment MUST wire a Retention Window instance whose purge is the state transition alone, the destruction of the content being Defensible Retention's (Defensible Retention Boundary one 2, Retention Window Record divergence 4).
Capability requirement 10: The deployment MUST supply, at Tamper Evidence's Verify's seam, the cryptographic material of the mechanism that cut the seal.
Capability requirement 10a: The deployment MUST record, for EVERY evidence id, the mechanism that cut the seal, for the life of the seal record.
Capability requirement 12: The deployment MUST supply the alerting surface on which EVERY compliance alert and EVERY deployment fault is surfaced.
Capability requirement 14: The deployment MUST supply [Record Destruction] to Defensible Retention's cascade alone (Invariant 3.2).
```

Term open-upper-bound read: the audit log's Read over a sequence-number range beginning at a given sequence number with no upper bound.

Record set match is Tamper Evidence's, cited and not redeclared (GRACE-lang Closed vocabulary 17): the host's answer at that atom's seam, which the atom cannot judge (its Capability requirement 5, Operation 22b). Tamper Evidence leaves what a record set is to the host (its Term record set reference), and this host knows a record set by the count of events the slice reference carries (Capability requirement 6a, 6b): a presentation carries no sequence number (Term verify-time presentation), and the app passes no record set it read itself (Invariant 7.3). So a presentation of that count is the record set the reference names, whatever events its payloads came from, and answers yes, its content for Tamper Evidence's Verify to judge, as Tamper Evidence's Term record set match has the named record set answer yes even where its content differs; a presentation of another count is a different record set and answers no. A presentation of that count that breaks Primitive policy 26 answers `failed-verification(seal-proof-invalid)` as altered content would, the caller's error read as the record's, which the app cannot tell apart without the payload's identity. A no surfaces as `failed-verification(seal-record-set-mismatch)` (verify record step 5.2).

Term content readable: yes | no — the host's answer, at the seam of Event Log's Read and Read Event and of Actor Identity's Read, to whether a returned event's data field, or a returned attestation's proof, can be read; neither atom's read declares it (Event Log State 2, Actor Identity Operation 28), and a conforming erasure mechanism is the one thing that turns it to no (Defensible Retention erasure mechanism 6a, 6b, 6c).

Term unreadable: a data field or a proof for which content readable EQUALS no.

Term non-repudiation: the property that the party who cut a seal cannot deny cutting it, which a credential bound to that party supplies.

Term app-built query: the open-upper-bound read, the slice read and the journal slice read — queries the app builds from sealed through, from journal sealed through and from an event id a constituent already knows, which no unvalidated caller input reaches.

<details markdown="block">
<summary>WHY</summary>

Fifteen knobs and three instance capability requirements: the per-act critical section, here, the sealing lock and the journal sealing lock (Term need guard); the knobs of the audit cascade, the erasure mechanism and Legal Hold among them, are Defensible Retention's (Defensible Retention Capability requirement 69 through 72); the seal's starter, for an interval-based cadence and for a per-event cadence's retry (seal cadence 4, seal cadence 6), is the deployment's by Execution Contract Scheduled leg 1; the sweep's settings — its cadence, closure window, closure latency, run bound, settling period and clock allowance — are [Sweep](../../atoms/sweep.idd)'s, each with its default. Each knob carries a type, a default and a setting rule; every default of *none* is deployment-required, and an instance does not start while a required setting is blank (Execution Contract Logic confinement 15), the section titled *Instance start* holding what else it refuses to start without. A constituent's own capability requirements bind the deployment that wires its instance, and a requirement above restates one only where it adds to it, as Capability requirement 5 and 10 do at Tamper Evidence's seam (Execution Contract Conformance 8).

</details>

- **retention policy**
  Term retention policy: a Retention Window policy reference, or a policy selector `(action_ref, actor_ref, data) → policy_ref`, which answers a policy reference for every input, for content-derived rules. *Default:* none.
  ```
  retention policy 1: The deployment MUST set retention policy to the reconciled policy for the record class.
  retention policy 2: [Record Action] step 4 MUST place the retention under the resolved policy.
  retention policy 3: EXACTLY ONE retention record MUST govern an audit event and the event's attestation.
  retention policy 4: The app MUST NOT hold a retention policy for an attestation apart from the retention policy of the attestation's event.
  retention policy 5: The app MUST NOT end the retention of a seal.
retention policy 8: The app MUST NOT bind the destruction of an event to the destruction of a second event, an intent to an outcome and a co-tenant event of the instance included.
  ```
  A purged event's fact an auditor needs is read from its destruction record, so no order of destruction is owed (Composition state 11).

  Term reconciled policy: the longest applicable retention across every regulation in force, the strictest data-minimization posture, and any conflicting destruction rules reconciled — produced by Policy Reconciliation *(forthcoming)*.

  Term resolved policy: retention policy where the knob is a policy reference; the policy reference the selector returns where the knob is a selector.

- **seal cadence**
  Term seal cadence: `per-event` | interval-based | on-demand; an interval-based cadence carries a time arm (every T seconds), with an events arm (every N events) beside it or without. *Default:* none.
  ```
  seal cadence 1: The deployment MUST set seal cadence from the forensic window the deployment's regime tolerates.
  seal cadence 1a: IF seal cadence EQUALS interval-based THEN seal cadence MUST carry the time arm, since the events arm counts the audit log's tail alone and the time arm is what bounds the unsealed depth and age of the journal stream (Bonds journal 11).
  seal cadence 2: A deployment whose auditor requires a bounded per-event tampering window MUST set per-event.
  seal cadence 3: A per-event seal that failed at step 6 MUST stand as the alert of record action step 6.5 until a later [Record Action] or [Seal Now], or a cascade of Defensible Retention's, advances sealed through to or past the event's sequence number.
  seal cadence 4: IF seal cadence EQUALS interval-based THEN [Seal Now] MUST run on EVERY arm the cadence carries (Execution Contract Scheduled leg 1).
  seal cadence 4a: IF seal cadence EQUALS interval-based THEN [Seal Journal] MUST run on EVERY arm the cadence carries, in the firing that runs [Seal Now] (Execution Contract Scheduled leg 1).
  seal cadence 5: The events arm MUST count the log tail less sealed through.
seal cadence 5a: The starter MUST count the events arm by the open-upper-bound read beginning at sealed through plus one, sealed through read from the seal records.
seal cadence 5b: The starter's count MUST NOT stand for the slice: [Seal Now] reads sealed through again under the sealing lock (seal now 17).
seal cadence 5c: IF the count of the events arm EQUALS the events arm's N THEN [Seal Now] MUST run.
seal cadence 5d: IF the count of the events arm EXCEEDS the events arm's N THEN [Seal Now] MUST run.
  seal cadence 6: IF seal cadence EQUALS per-event THEN [Seal Now] MUST run PER sweep cadence (Execution Contract Scheduled leg 1).
  seal cadence 6a: IF seal cadence EQUALS per-event THEN [Seal Journal] MUST run PER sweep cadence, in the firing that runs [Seal Now] (Execution Contract Scheduled leg 1).
  ```
  Under per-event cadence an event stays in the unsealed tail past its own [Record Action] only where its step-6 seal failed, so the run of seal cadence 6 is the retry that ends the alert of seal cadence 3 on a log that has gone quiet, and on an empty tail it answers [Nothing To Seal]. It runs as a leg of its own, apart from the sweep's runs; it borrows the sweep's cadence alone (Sweep Term sweep cadence), a per-event cadence carrying no time arm.
  Term time arm: the every-T-seconds arm of an interval-based seal cadence.

  Term forensic window: the interval a detected tampering is bounded to, from the latest seal that verifies to the first seal that fails, read on the seal stamps (Check 4.1).

- **seal mechanism**
  Term seal mechanism: a Tamper Evidence mechanism reference: hash chain, Merkle tree, RFC 3161-anchored timestamp (RFC 3161, Request for Comments 3161: the Internet Engineering Task Force's Time-Stamp Protocol). *Default:* none.
  ```
  seal mechanism 1: The deployment MUST select a mechanism sound for EVERY seal's audit horizon.
  seal mechanism 2: A deployment requiring the forensic-window bound of Check 4 MUST select a chained mechanism.
  seal mechanism 3: The deployment MUST set seal mechanism to the mechanism EVERY wired Tamper Evidence instance runs.
  seal mechanism 4: The deployment MUST alert on a disagreement between seal mechanism and the wired instance's mechanism as a deployment fault.
  seal mechanism 5: The mechanism's seal-time rendering MUST match the verify-time presentation.
  seal mechanism 6: The deployment MUST declare the agreement of seal mechanism 5.
  ```
  Term audit horizon: of a set of events, the span through which any of them is a live event: to the latest of their purge deadlines, or later while a hold keeps one of them retained (Defensible Retention purge event 5b); a seal's audit horizon is that of the events the seal covers, and the instance's that of EVERY event the app recorded.

  Term chained mechanism: a mechanism under which each seal commits to its predecessor.

  Term verify-time presentation: the payloads of every event in the covering seal's range, byte-exact, in ascending sequence number order — no re-serialization, key reordering or encoding fixup.

- **mechanism credential**
  Mechanism credential is Tamper Evidence's, cited and not redeclared (GRACE-lang Closed vocabulary 17): here the deployment's setting for the material passed to Tamper Evidence's Seal on every seal, whatever the cadence — a signing key for a keyed mechanism, a client credential of a time-stamp authority (a trusted third party that signs proofs of when data existed) for an anchored one. *Default:* empty (unkeyed).
  ```
  mechanism credential 1: The app MUST pass mechanism credential to Tamper Evidence's Seal on every seal.
  mechanism credential 2: The app MUST pass mechanism credential through unchanged.
  mechanism credential 3: The app MUST NOT inspect mechanism credential.
  mechanism credential 4: The app MUST NOT log mechanism credential.
  mechanism credential 5: IF mechanism class DOES NOT EQUAL unkeyed THEN the deployment MUST set mechanism credential.
  mechanism credential 6: IF mechanism class EQUALS unkeyed THEN the deployment MUST NOT set mechanism credential.
  mechanism credential 7: A deployment requiring non-repudiation of the seal MUST set a credential whose nature supplies non-repudiation.
  mechanism credential 8: IF mechanism credential EQUALS blank THEN the app MUST pass an empty credential.
  ```
  Term mechanism class: unkeyed | keyed | anchored: the class of the mechanism seal mechanism names, by the material it consumes at a seal: keyed where it consumes keying material, anchored where it consumes a client credential of the authority it anchors to and no keying material, unkeyed where it consumes neither.

- **unsealed tail mode**
  Term unsealed tail mode: strict | lenient: what [Verify Record] returns for an event in the unsealed tail. *Default:* strict.
  ```
  unsealed tail mode 1: A deployment MAY set lenient ONLY IF independently trusted substrate EXISTS AND standing false negative EXISTS.
  unsealed tail mode 2: A regulated deployment MUST NOT set lenient.
  NOTE: watch applicability — the source's setting rules read *where X, do Y*; the applicability is carried in the subject here (unsealed tail mode 2, seal mechanism 2, reference length cap 3, mechanism credential 7).
  unsealed tail mode 3: IF unsealed tail mode EQUALS blank THEN the instance MUST take strict.
  ```
  Term independently trusted substrate: a log substrate trusted apart from this app's seals — write-once storage, written once and read many times, an external replica.

  Term standing false negative: the strict unsealed tail mode answering `failed-verification(unsealed)` for an event in the unsealed tail, for as long as the seal cadence leaves it there.

  Term Event Log's data field: the whole constructed object `{action_ref, actor_ref, attestation_id, data}` [Record Action] step 3 appends; the caller-supplied data is one member inside it.

- **reconciliation operator**
  Term reconciliation operator: an actor reference: the deployment's maintenance actor authorized to record under the reserved `audit.*` namespace; the discriminator [Record Action] step 1's namespace gate turns on, the actor reference of every deletion record [Record Destruction] records (Action wiring 17), and the service identity the sweep writes under for Defensible Retention's cascade (Defensible Retention Re-drive 4). *Default:* none.
  ```
  reconciliation operator 1: The deployment MUST provision reconciliation operator as an actor in the actor registry the wired Actor Identity instance reads, with usable credential material.
  reconciliation operator 2: [Record Action] step 1 MUST decide the reconciliation path by actor reference EQUALS reconciliation operator, byte-identity.
reconciliation operator 3: The deployment MUST keep, for EVERY reconciliation operator the deployment has set, the instants from which and until which the operator held the role, for the life of the audit log.
  ```
- **reconciliation operator credential**
  Term reconciliation operator credential: opaque credential material for the actor reconciliation operator names. *Default:* none.
  ```
  reconciliation operator credential 2: The app MUST NOT inspect reconciliation operator credential.
  ```
- **payload cap**
  Term payload cap: the byte ceiling [Record Action] step 1 checks the full constructed payload against. *Default:* none.
  ```
  payload cap 1: The deployment MUST set payload cap to the wired Event Log instance's own configured cap.
  payload cap 2: [Record Action] step 1 MUST measure the serialized envelope against payload cap.
  payload cap 3: [Record Action] step 1 MUST NOT measure the sum of the members' own lengths.
  payload cap 4: The deployment MUST alert on invalid-payload at [Record Action] step 3 as a deployment fault.
  ```
  Term serialized envelope: the byte length of Event Log's data field exactly as handed to the audit log's Append, in the encoding the wired instance sizes it in, framing and field names included.

- **reference length cap**
  Term reference length cap: a byte length, applied independently to action reference and actor reference at [Record Action] step 1. *Default:* 1 kilobyte each.
  ```
  reference length cap 1: [Record Action] step 1 MUST apply reference length cap to action reference and to actor reference independently.
  reference length cap 2: reference length cap MUST NOT EXCEED reference headroom.
  reference length cap 3: A deployment MAY raise reference length cap above 1 kilobyte ONLY IF a genuine reference scheme EXCEEDS 1 kilobyte.
  reference length cap 4: IF reference length cap EQUALS blank THEN the instance MUST take 1 kilobyte.
  ```
  Term reference headroom: `((((payload_cap - envelope_framing) - attestation_id_width) - largest_intended_data) / 2)`, rounded down to a whole byte — each of the two references' share of what the serialized envelope leaves.

  Term envelope framing: the most bytes the wired Event Log instance's encoding adds to the four members of the full constructed payload, field names, separators and escaping included.

  Term largest intended data: the byte length of the largest data the deployment intends to accept, which the deployment declares when it sets reference length cap.

- **attestation id width**
  Term attestation id width: the width of the attestation id the configured Actor Identity instance allocates. *Default:* none.
  ```
  attestation id width 1: The deployment MUST set attestation id width to the maximum width the wired Actor Identity instance allocates.
  attestation id width 2: [Record Action] step 1 MUST size the payload with attestation id width.
  ```
- **record action completion bound**
  Term record action completion bound: the longest a [Record Action] may take between its first write (step 2's attestation, stamped attestation instant at Actor Identity's seam) and its last (step 4's placement). *Default:* none.
  ```
  record action completion bound 1: The deployment MUST set record action completion bound from the observed worst-case latency of [Record Action] steps 2 through 4 with headroom, constituent round-trips included.
  record action completion bound 2: The deployment MUST include in record action completion bound twice the call pause bound (Lease Sizing 4).
  ```
- **purge completion bound**
  Term purge completion bound: the longest a cascade, Defensible Retention's purge event, may take between taking the per-act critical section and step 3's outcome record, step 0 included. *Default:* none.
  ```
  purge completion bound 1: The deployment MUST set purge completion bound from the observed worst-case latency of a cascade's steps 0 through 3 with headroom, the erasure mechanism's round-trip included.
  purge completion bound 2: The deployment MUST include in purge completion bound twice the call pause bound (Lease Sizing 4).
purge completion bound 3: The instance MUST carry purge completion bound whether or not a Defensible Retention cascade runs over the instance.
purge completion bound 4: A deployment with no cascade MUST set purge completion bound to the longest [Record Destruction] may take (Capability requirement 14).
  ```
- **seal completion bound**
  Term seal completion bound: the longest a [Seal Now] or a [Seal Journal] may take between taking its lock and its seal call's answer (seal now 4, seal journal 4), the mechanism's round-trip included. *Default:* none.
  ```
  seal completion bound 1: The deployment MUST set seal completion bound from the observed worst-case latency of a [Seal Now] or a [Seal Journal] over a slice of slice cap events, from taking the leg's lock to the answer of the leg's seal call, with headroom, the read of sealed through or of journal sealed through included.
  seal completion bound 2: The deployment MUST include in seal completion bound twice the call pause bound (Lease Sizing 4).
  ```
- **slice cap**
  Term slice cap: a positive count, the most events one seal covers. *Default:* none.
  ```
  slice cap 1: The deployment MUST set slice cap to a positive count of events one [Seal Now] or one [Seal Journal] seals inside seal completion bound.
  slice cap 2: The count of events one slice holds MUST NOT EXCEED slice cap.
  ```
- **call pause bound**
  Term call pause bound: this app's value of [Lease](../../atoms/lease.idd)'s call pause bound: the longest time from a holder's decision to issue one call — a lease take, a lease check, a write to a constituent, a delegation to the erasure mechanism, never a whole [Record Action] and never a read that enumerates (Term no answer) — to the moment the call has taken effect or failed. *Default:* none.
  ```
  call pause bound 1: The deployment MUST set call pause bound from the observed worst-case latency of a host or constituent call with headroom, a read that enumerates excepted.
  call pause bound 2: The deployment MUST declare EVERY completion bound as exceeding twice call pause bound.
  ```
- **Per-act critical section** — an instance capability requirement, not a knob: a per-key mutual exclusion the host supplies, keyed by an act's id, the event id for a cascade. *Default:* none.
  ```
  Per-act critical section 1: The host MUST supply the per-key critical section as a Lease keyed by the act's id.
  Per-act critical section 1a: The host MUST namespace a critical section's key by the act's kind.
  Per-act critical section 1b: The host MUST share the critical section across EVERY process serving the instance.
  Per-act critical section 1c: A holder MUST present a holder value minted fresh for EVERY attempt.
  NOTE: watch the fresh holder value (Per-act critical section 1c).
  Per-act critical section 1d: The app MUST bind Lease Sizing 1 through 9, with call pause bound as Lease's call pause bound and EVERY completion bound as Lease's work bounds.
Per-act critical section 1e: The host MUST set a critical section's lease, the sealing lock's lease and the journal sealing lock's lease above the work's bound by at least the time resolution (Lease Sizing 4a).
Per-act critical section 1f: The app MUST keep EVERY holder value to the holder the take that minted the value names, a critical section's, the sealing lock's and the journal sealing lock's alike (Lease Term holder, Lease Composition note 5a).
  Per-act critical section 2: The host MAY release the critical section ONLY IF the holder releases the critical section OR the lease EQUALS expired.
  Per-act critical section 2b: IF the holder abandoned no call THEN the holder MUST release the critical section on return.
  Per-act critical section 3: The host MUST NOT release the critical section on a belief that the holder has died.
  Per-act critical section 4: IF the holder has not returned THEN the host MUST end the critical section at the lease's instant.
Per-act critical section 15c: The app MUST declare purge completion bound plus the time resolution as the longest duration of a take on a per-act critical section AND seal completion bound plus the time resolution as the longest on the sealing lock and on the journal sealing lock (Per-act critical section 1e; Lease Composition note 5d).
Per-act critical section 16: IF a `take`, `try_take`, `remaining` or `release` on the per-act critical section, on the sealing lock or on the journal sealing lock answers no answer THEN the holder MUST treat the lease as expired for the rest of the grant (Lease Sizing 7).
Per-act critical section 17: A holder MUST NOT re-issue, within the holder's lease, a call that answered no answer (Lease Sizing 8).
  ```
  Term act's kind: a cascade, or a hold placement over a cascade's event — the kind Per-act critical section 1a namespaces a key by. A cascade's key is the event id, taken by Defensible Retention's purge event (Defensible Retention purge event step 0.6) and by a hold placement (Defensible Retention Capability requirement 69a).

  Term lease: live or expired as [Lease](../../atoms/lease.idd) Sizing 2 reads it, a remaining that answers none or no answer included.

  Term no answer: as [Lease](../../atoms/lease.idd) declares it: a call with neither answer nor refusal inside call pause bound, or, for a blocking take, inside the longest duration declared for the key and call pause bound (Per-act critical section 15c); for a read that enumerates, inside the read's own bound and call pause bound — seal completion bound for the read of the seal records that gives sealed through (seal now 17), for the slice read (Term slice read), for the read of the journal seal records that gives journal sealed through (seal journal 10), for the journal slice read (Term journal slice read), for the read of the seal records that locates a covering seal and the audit log's read of that seal's range ([Read Record] step 4.3; [Verify Record] step 4), for the read of the journal seal records that locates the journal covering seal ([Verify Journal Record] step 2) and for the starter's count of the events arm (seal cadence 5a) — a read inside its own bound is answered however long it runs against call pause bound; the lost answer of Execution Contract Error model 1, whose caller cannot tell whether the call landed. A read over content lost (Term content lost) withholds its answer by its own rule (read record step 4.4h, 4.7, 5.3; verify record step 2.6), which is no lost call and no write the database never answered, so a retry of the read meets content lost again.

  Term holder: the party the critical section is held by; a cascade, a hold placement, a [Seal Now] or a [Seal Journal].

  Term held critical section: the act's critical section with the invocation as holder.

  Term truth-bearing write: a write to a constituent's records — steps 2–4 of a record action, steps 1–3 of a cascade.

  Term pre-check: the read a writer makes under the critical section before writing — the event's retention, the destruction record, or a destroyed outcome in erasure outcomes.

#### Input checks

The app takes four caller-supplied inputs at [Record Action], one at each id-addressed surface, and one more at [Verify Record]. Each is validated at this layer or by a named constituent; nothing is normalized anywhere. That the credential, the caller's and reconciliation operator credential alike, is never stored, logged or written into a record is Actor Identity's, cited and not restated (Actor Identity State 4, State 4a, State 4b).

```
Primitive policy 1: action reference MUST NOT stand blank.
Primitive policy 2: actor reference MUST NOT stand blank.
Primitive policy 3: [Record Action] step 1 MUST validate action reference and actor reference at this layer.
Primitive policy 4: [Record Action] MUST NOT call a constituent BEFORE step 1 completes.
Primitive policy 5: [Record Action] step 1 MUST land invalid-request carrying step-1 for a malformed reference, with nothing recorded.
Primitive policy 6: The app MUST NOT normalize any input.
Primitive policy 7: The app MUST compare references by byte-identity.
Primitive policy 8: [Record Action] step 1 MUST land invalid-request carrying step-1 for an action reference whose bytes begin with the prefix `audit.` from a caller whose actor reference DOES NOT EQUAL reconciliation operator, with nothing recorded.
Primitive policy 9: The reconciliation path MAY record under the reserved namespace ONLY IF the action reference EQUALS `audit.compensation` OR the action reference EQUALS `audit.reconciliation`.
Primitive policy 9a: [Record Action] step 1 MUST land invalid-request carrying step-1 for an action reference in the reserved namespace that DOES NOT EQUAL `audit.compensation` AND DOES NOT EQUAL `audit.reconciliation`, with nothing recorded.
Primitive policy 10: The app MUST consume credential through Actor Identity's Attest alone.
Primitive policy 11: The app MUST NOT inspect credential.
Primitive policy 15: The app MUST NOT apply a length cap to credential.
Primitive policy 16: The app MUST NOT read inside a caller's data.
Primitive policy 17: A policy selector MAY inspect data at [Record Action] step 4's policy resolution.
Primitive policy 17a: A policy selector's inspection under Primitive policy 17 MUST NOT count as the app's reading inside a caller's data (Primitive policy 16, Primitive policy 20).
Primitive policy 18: The app MUST NOT retain what the selector reads.
Primitive policy 19: The app MUST NOT log what the selector reads.
Primitive policy 20: The app MAY read inside a payload's data member ONLY IF the payload's action reference EQUALS `audit.compensation` OR the payload's action reference EQUALS `audit.reconciliation`.
Primitive policy 21: [Record Action] step 1 MUST measure the serialized envelope of the full constructed payload against payload cap, sized with attestation id width.
Primitive policy 22: [Record Action] step 1 MUST land invalid-request carrying step-1 for an oversize payload, with nothing recorded.
Primitive policy 23: An empty data MUST count as valid.
Primitive policy 24: An unknown event id MUST yield not-known from the addressed action.
Primitive policy 25: The app MUST pass original event payload through to Tamper Evidence's Verify unchanged.
Primitive policy 26: original event payload MUST match the verify-time presentation.
Primitive policy 27: The caller MUST present a non-empty original event payload.
Primitive policy 28: The app MUST NOT canonicalize original event payload.
Primitive policy 29: A blank event id MUST yield not-known from the addressed action with no call of a constituent (Execution Contract Refusal 2).
```

Term malformed reference: an action reference or actor reference that EQUALS blank OR whose length EXCEEDS reference length cap.

Term full constructed payload: Event Log's data field — `{action_ref, actor_ref, attestation_id, data}` — the exact object [Record Action] step 3 hands to the audit log's Append.

Term reserved namespace: every action reference whose bytes begin with `audit.`; `Audit.` is a different reference and is not reserved.

Term reconciliation path: the writes recorded under the reserved namespace, identified by actor reference EQUALS reconciliation operator; since the scan and the compensating leg went, the app records none there of its own, and the namespace stays reserved, so that no other caller records an action reference that reads as the reconciliation operator's (Primitive policy 8, 9a).

Term original event payload: original_event_payload — the record set [Verify Record] re-presents to Tamper Evidence: the verify-time presentation of the covering seal's range as [Read Record] reported it, which is the event's own payload as appended where the range is the one event, and never the event's payload alone where the range is wider (Primitive policy 26).

#### Action wiring

One *record* action wraps all four constituents; *seal*, *read*, *verify* and *purge* actions run over the composed surface, and [Read Events] passes Event Log's read through; the consolidated per-event join is [Read Record]. Each step names every rejection its constituent call declares and where the rejection lands at this app's boundary; the enumeration is exhaustive, because silent rejection-code drift is a Pass 1 reference-graph finding. A constituent's state-unavailable, which a failed read of the database answers on no signature, passes through unchanged wherever no rule here lands it (Execution Contract Read 1 through 3). A call that never answers is the lost answer of Execution Contract Error model 1; the closure table below names where each call's answers, its lost answer among them, land.

```
Action wiring 1: [Read Events] MUST pass a query by sequence-number range through to the audit log's Read unchanged.
Action wiring 2: [Read Events] MUST pass a query by wall-time range through to the audit log's Read unchanged.
Action wiring 3: [Read Events] MUST NOT serve a query by payload field.
Action wiring 4: A deployment needing a query by payload field MUST compose Reverse Index over the audit log and join the results through [Read Record] one event id at a time.
Action wiring 5: [Read Events] MUST pass through unchanged the answer and the refusal of the audit log's Read, invalid-query included.
Action wiring 6: [Read Events] MUST return EVERY payload the audit log's Read answers byte-exact as appended, the data field unreadable where destroyed (Defensible Retention erasure mechanism 6a).
Action wiring 25: The app MUST supply the audit stream at the audit log's seam on EVERY Append, Read and Read Event of the audit log.
Action wiring 26: The app MUST supply the journal stream at the journal instance's seam on EVERY Append, Read and Read Event of the journal instance.
```

#### Closure table

Every input an action takes, and every answer a call of the eight actions can meet — a constituent's action or read, a read or write of this app's own records, a lease, an action of this app called inside another — with where the call lands it and the rule that owns the landing. A constituent call meets the answers its signature declares and the state-unavailable a failed read of the database gives every action (Execution Contract Read 1); a call that never answers is the lost answer of Execution Contract Error model 1, written no answer here (Term no answer). The enumeration is exhaustive: an answer a constituent adds is a row this table lacks, and a cell no rule owns is a finding against the pattern. The invalid-stream that either Event Log instance's Append and Read declare is unreachable, the app supplying the audit stream and the journal stream, neither of them malformed (Action wiring 25, Action wiring 26; Event Log Operation 25, Operation 27).

**Inputs.** [Seal Now] and [Seal Journal] take none.

| Action | Input | Lands | Owner |
|---|---|---|---|
| [Record Action] | an action reference or actor reference that is blank or longer than reference length cap | invalid-request(step-1), nothing recorded | Primitive policy 1, 2, 5; record action step 1.1, 1.3; reference length cap 1 |
| [Record Action] | an action reference in the reserved namespace from an actor reference other than reconciliation operator | invalid-request(step-1), nothing recorded | Primitive policy 8 |
| [Record Action] | an action reference in the reserved namespace other than audit.compensation and audit.reconciliation | invalid-request(step-1), nothing recorded | Primitive policy 9a |
| [Record Action] | a full constructed payload whose serialized envelope exceeds payload cap | invalid-request(step-1), nothing recorded | Primitive policy 21, 22 |
| [Record Action] | from reconciliation operator, an audit.compensation or audit.reconciliation payload with no subject-kind discriminator or no id for the subject | invalid-request(step-1), nothing recorded | record action step 1.4a, 1.4b |
| [Record Action] | empty data, or a payload of any shape outside the reserved namespace | admitted, nothing inside it read but by a policy selector | Primitive policy 16, 17, 23; record action step 1.5 |
| [Record Action] | credential | consumed by Actor Identity's Attest alone, never inspected, capped, stored, written into a payload or logged | Primitive policy 10, 11, 15; Actor Identity State 4, State 4a, State 4b |
| [Read Record], [Verify Record], [Record Destruction] | an event id no constituent knows, a blank one among them | not-known, a blank one with no call of a constituent | Primitive policy 24, 29; read record step 3.1; verify record step 2.2; Action wiring 7 |
| [Verify Record] | an original event payload whose count of events differs from the count the slice reference carries: an empty one, or the event's own payload where the range is wider | failed-verification(seal-record-set-mismatch), where step 5 runs | Primitive policy 26, 27; Capability requirement 6a; verify record step 5.2 |
| [Verify Record] | an original event payload the seal verifies whose presented member differs, byte for byte, from the stored event | failed-verification(seal-proof-invalid) | verify record step 5.5, 5.6 |
| [Read Events] | a query by sequence-number range or by wall-time range | passed through to the audit log's Read unchanged, its answer and its refusal back unchanged, invalid-query included | Action wiring 1, 2, 5 |
| [Read Events] | a query by payload field | not served here; a deployment composes Reverse Index | Action wiring 3, 4 |
| [Verify Journal Record] | an event id no record of the journal stream carries, a blank one among them | not-known | verify journal record step 1.2 |
| [Verify Journal Record] | an original journal payload whose count of events differs from the count the journal slice reference carries | failed-verification(seal-record-set-mismatch), carrying the journal covering seal's range | Capability requirement 6c; verify journal record step 2.3, 3.2 |
| [Verify Journal Record] | an original journal payload the journal seal verifies whose presented journal member differs, byte for byte, from the stored journal record | failed-verification(seal-proof-invalid) | verify journal record step 3.5, 3.6 |

**[Record Action]: steps 2 to 4.** The writes of these steps commit together (Execution Contract Database 1): Append is the app's call in the flow and Place Under Retention follows it by the bond (Bond instance 1), and a call that is refused or gives no answer commits nothing of the three (record action step 7.10; Bonds Follow-up 5, Follow-up 10), and a [Record Action] whose own commit gives no answer has none to give, its caller unable to tell whether the call landed (Execution Contract Error model 1).

| Answer | Actor Identity's Attest, step 2 | the audit log's Append, step 3 | Retention Window's Place Under Retention, step 4 |
|---|---|---|---|
| its id | the append (record action step 2.1) | the placement (record action step 3.1) | step 6 (record action step 4.3, 6.1) |
| invalid-credential | passed through unchanged, nothing recorded (record action step 2.2, 2.5; Failed attribution 2) | — | — |
| mechanism-unavailable | passed through unchanged, nothing recorded (record action step 2.15, 7.10) | — | — |
| invalid-request | invalid-request(step-2), nothing recorded (record action step 2.3, 2.5, 7.10) | — | invalid-request(step-4), nothing committed (record action step 4.5, 7.10) |
| invalid-payload | — | invalid-request(step-3), nothing committed, a deployment fault (record action step 3.4, 7.10; payload cap 4) | — |
| invalid-policy, policy-not-found | — | — | invalid-request(step-4), nothing committed, a deployment fault (record action step 4.6, 4.7, 7.10) |
| registry-unavailable | recording-failure(step-2), nothing committed (record action step 2.14) | — | recording-failure(step-4), nothing committed (record action step 4.10) |
| storage-failure | recording-failure(step-2), nothing committed (record action step 2.4, 7.14) | recording-failure(step-3), nothing committed (record action step 3.3) | recording-failure(step-4), nothing committed (record action step 4.8) |
| state-unavailable | passed through unchanged, nothing written (Execution Contract Read 1 through 3) | the same | the same |
| no answer | recording-failure(step-2), nothing committed (record action step 2.13) | recording-failure(step-3), nothing committed (record action step 3.7) | state-unavailable, nothing committed (record action step 4.9; Bonds Follow-up 10) |

Every recording-failure and every invalid-request carries its step (record action 1, record action step 7.9). A refusal leaves nothing to read back or to finish: a caller that calls again once the cause is put right records the event once.

**[Record Action]: step 6.**

| Call | Answer | Lands | Owner |
|---|---|---|---|
| [Seal Now], under per-event cadence | evidence id | the event id returned | record action step 6.1, 7.1 |
| [Seal Now] | [Nothing To Seal] | the event id returned, no alert | record action step 6.4, 6.5 |
| [Seal Now] | any other answer | the event id returned; an alert carrying the cause, standing until a later action seals the event; the next firing retries, under per-event cadence the run of seal cadence 6 | record action step 6.4 through 6.6; seal cadence 3, 6 |

**[Seal Now].** [Seal Now] answers every call it makes, so its callers (the seal cadence's starter, [Record Action] step 6 and Defensible Retention's cascade at its step 0) always meet an answer; after a rejection the next firing cuts the slice again (seal now 11).

| Call | Answer | Lands | Owner |
|---|---|---|---|
| the take of the sealing lock | its answers | the lease tables below | Term need guard; Lease Operation 3 |
| the read of sealed through | Tamper Evidence's Read: every evidence | sealed through, the maximum of the seals' ranges, never read from a process cache; the slice read from the next sequence number | seal now 1, 17, 18; Composition state 12 |
| the slice read | events | the slice: at most slice cap events, through the tail position | seal now 1, 1a; Term slice; Term slice read; Term tail position |
| | no event | [Nothing To Seal] | seal now 3 |
| Tamper Evidence's Seal | evidence id | the evidence id returned: the seal's record set reference is its coverage, and sealed through advances with it | seal now 4; Composition state 12 |
| | mechanism-failure(reason) | [Mechanism Failure] carrying the reason | seal now 6 |
| | invalid-request | passed through unchanged | seal now 7 |
| | storage-failure | [Recording Failure], before-seal | seal now 8, 29 |
| | state-unavailable | passed through unchanged | Execution Contract Read 1 through 3 |
| | no answer | [Recording Failure], seal-no-answer, so a seal that landed is found by the next taker's read of sealed through | seal now 17, 29, 30 |
| a read before the seal call | a failed read | state-unavailable, no seal cut | Execution Contract Read 1 through 3 |
| | an invalid-query, at the slice read | the same, a deployment fault | Capability requirement 2, 3, 3a |
| a call before the seal call | no answer, where no row above names its arm | [Recording Failure], before-seal, no further write | seal now 28, 29 |

After every rejection but one whose seal call gave no answer, sealed through does not move (seal now 9, 30); once its seal call has answered an evidence id, [Seal Now] answers that evidence id though its lease expires (seal now 20).

**[Seal Journal].** The seal cadence's starter is its one caller, in the firing that runs [Seal Now] (seal cadence 4a, 6a), or a caller under on-demand cadence; after a rejection the next firing cuts the journal slice again (seal journal 9).

| Call | Answer | Lands | Owner |
|---|---|---|---|
| the take of the journal sealing lock | its answers | the lease tables below | Term need guard; Lease Operation 3 |
| the read of journal sealed through | the journal seal's Read: every evidence | journal sealed through, the maximum of the journal seals' ranges, never read from a process cache; the journal slice read from the next sequence number | seal journal 1, 10, 11; Term journal seal coverage |
| the journal slice read | events | the journal slice: at most slice cap events, through the journal tail position | seal journal 1, 2; Term journal slice; Term journal slice read; Term journal tail position |
| | no event | [Nothing To Seal] | seal journal 3 |
| the journal seal's Seal | evidence id | the evidence id returned: the seal's record set reference is its coverage, and journal sealed through advances with it | seal journal 4; Term journal seal coverage |
| | mechanism-failure(reason) | [Mechanism Failure] carrying the reason | seal journal 5 |
| | invalid-request | passed through unchanged | seal journal 6 |
| | storage-failure | [Recording Failure], before-seal | seal journal 7, 16 |
| | state-unavailable | passed through unchanged | Execution Contract Read 1 through 3 |
| | no answer | [Recording Failure], seal-no-answer, so a seal that landed is found by the next taker's read of journal sealed through | seal journal 10, 14, 16 |
| a read before the seal call | a failed read | state-unavailable, no seal cut | Execution Contract Read 1 through 3 |
| | an invalid-query, at the journal slice read | the same, a deployment fault | Capability requirement 2, 3, 3a |
| a call before the seal call | no answer, where no row above names its arm | [Recording Failure], before-seal, no further write | seal journal 15, 16 |

After every rejection but one whose seal call gave no answer, journal sealed through does not move (seal journal 8, 14); once its seal call has answered an evidence id, [Seal Journal] answers that evidence id though its lease expires (seal journal 13).

**[Read Record] and [Verify Record]: what the reads answer.**

| Action | What the reads answer | Lands | Owner |
|---|---|---|---|
| [Read Record] | no retention record and no log entry | not-known | read record step 3.1 |
| [Read Record] | a log entry and no retention record over readable data | the audit record, retention status unresolved (compensation window), no retention fabricated | read record step 5.1, 5.2 |
| [Read Record] | a log entry and no retention record over unreadable data | no answer: content lost | read record step 5.3 |
| [Read Record] | a retained retention over readable data | the audit record, with its coverage status and, where a covering seal exists, the covering seal's full range | read record step 4.1 through 4.3 |
| [Read Record] | a retained retention over unreadable data | the retention read again: purged, answered as a purged event; still retained, no answer: content lost | read record step 4.5 through 4.7 |
| [Read Record] | a purged retention, a destruction record and no attestation under the pair | unreachable: an attestation is never deleted | Invariant 1.7a; Actor Identity Invariant 9 |
| [Read Record] | a purged retention and a destruction record | the audit record: the who, the what and the when through the pair from the attestation records, its coverage status, and no data | read record step 4.4a, 4.4b, 4.4c, 4.4i, 4.4j |
| [Read Record] | a purged retention and no destruction record over readable data | unreachable: step 1's transition commits only with step 2's destruction record; where a deployment fault leaves one, the same through the attestation id the event's payload carries | Invariant 4.2; read record step 4.4c, 4.4g, 4.4i, 4.4j |
| [Read Record] | a purged retention and no destruction record over unreadable data | unreachable the same way; where a deployment fault leaves one, no answer: content lost | Invariant 4.2; read record step 4.4h |
| [Read Record], [Verify Record], [Record Destruction] | a retention record and no log entry | unreachable: a retention is placed only over an appended event, in the append's transaction or after it; where a deployment fault leaves one, the deployment alerts | Composes 4a, 9; Execution Contract Database 1; read record step 3.3 |
| [Record Destruction] | a log entry and no retention record | unreachable: the cascade, which alone calls this action, stops ahead of it, with retention-unresolved over a readable event and a cascade failure over an unreadable one | Capability requirement 14; Defensible Retention purge event step 0½.2, step 0.11 |
| [Verify Record] | a purged retention | failed-verification(purged), with no attestation call | verify record step 1.2, 1.3 |
| [Verify Record] | no retention record and no log entry | not-known, without the qualifier | verify record step 2.2; verify record 4 |
| [Verify Record] | a log entry and no retention record over readable data | step 3, the outcome carrying the qualifier | verify record step 2.3, 7.2 |
| [Verify Record] | a log entry over unreadable data, its retention retained or absent at step 1 | the retention read again: purged, failed-verification(purged); otherwise no answer: content lost, with no attestation call | verify record step 2.4 through 2.7 |
| [Verify Record] | partly-purged coverage | unverifiable(partially-purged-coverage), with no seal call | verify record step 4.2, 4.3 |
| [Verify Record] | no covering seal, unsealed tail mode strict | failed-verification(unsealed) | verify record step 4.4 |
| [Verify Record] | no covering seal, unsealed tail mode lenient | coverage satisfied, with no seal call | verify record step 4.5a, 4.5b |
| [Verify Record] | a purged retention at the re-read before a failed-verification or an unverifiable returns | failed-verification(purged) | verify record 5, 6 |
| [Verify Journal Record] | no record of the journal stream carries the event id | not-known | verify journal record step 1.2 |
| [Verify Journal Record] | no journal covering seal | failed-verification(unsealed), with no seal call | verify journal record step 2.2 |

**[Verify Record]: the two verifications.** Record set match no, the host's answer at Tamper Evidence's seam, comes back as Tamper Evidence's record-set-mismatch (Capability requirement 5, 6, 6a, 6b).

| Answer | Actor Identity's Verify, step 3 | Tamper Evidence's Verify, step 5 |
|---|---|---|
| verified | step 4 (verify record step 3.8) | the presented member compared with the stored event: a member mismatch, failed-verification(seal-proof-invalid) (verify record step 5.5, 5.6); otherwise step 6, then verified where no finding stands (verify record step 7.1) |
| failed-verification carrying registry-unavailable | step 6: unverifiable(attestation-registry-unavailable), steps 4 and 5 not run (verify record step 3.3, 3.7, 6.1) | — |
| failed-verification carrying mechanism-verification-unavailable | — | step 6: unverifiable(seal-mechanism-verification-unavailable) (verify record step 5.3, 6.2) |
| failed-verification carrying any other reason | failed-verification with the reason prefixed attestation-, steps 4 to 6 not run (verify record step 3.2, 3.5, 3.6) | failed-verification with the reason prefixed seal- (verify record step 5.2) |
| not-known | failed-verification(attestation-not-known) (verify record step 3.4) | failed-verification(seal-not-known) (verify record step 5.4) |
| state-unavailable | passed through unchanged (Execution Contract Read 1 through 3) | the same |
| no answer | no answer to give, never not-known or unverifiable (Execution Contract Error model 1) | the same |

**[Verify Journal Record]: the one verification.** Record set match no, the host's answer at the journal seal's seam, comes back as Tamper Evidence's record-set-mismatch (Capability requirement 5, 6, 6b, 6c).

| Answer | the journal seal's Verify, step 3 |
|---|---|
| verified | the presented journal member compared with the stored journal record: a journal member mismatch, failed-verification(seal-proof-invalid) (verify journal record step 3.5, 3.6); otherwise verified (verify journal record step 4.1) |
| failed-verification carrying mechanism-verification-unavailable | unverifiable(seal-mechanism-verification-unavailable) (verify journal record step 3.3) |
| failed-verification carrying any other reason | failed-verification with the reason prefixed seal- (verify journal record step 3.2) |
| not-known | failed-verification(seal-not-known) (verify journal record step 3.4) |
| state-unavailable | passed through unchanged (Execution Contract Read 1 through 3) |
| no answer | no answer to give, never not-known or unverifiable (Execution Contract Error model 1) |

**The read surfaces: a read that fails or never answers.**

| Action | A failed read | An invalid-query | No answer |
|---|---|---|---|
| [Read Record] | state-unavailable, never not-known (Execution Contract Read 1 through 3) | the same, a deployment fault (Capability requirement 2, 3a) | no answer to give, never not-known (Execution Contract Error model 1) |
| [Verify Record] | state-unavailable (Execution Contract Read 1 through 3) | the same, a deployment fault (Capability requirement 2, 3a) | no answer to give, never not-known or unverifiable (Execution Contract Error model 1) |
| [Verify Journal Record] | state-unavailable (Execution Contract Read 1 through 3) | the same, a deployment fault (Capability requirement 2, 3a) | no answer to give, never not-known or unverifiable (Execution Contract Error model 1) |
| [Read Events] | state-unavailable, never an empty answer (Execution Contract Read 1 through 3) | passed through to the caller, no deployment fault: a caller's query is no app-built query (Action wiring 5; Term app-built query) | no answer to give (Execution Contract Error model 1) |

**[Record Destruction].**

| Call | Answer | Lands | Owner |
|---|---|---|---|
| the reads of the event and its retention | no retention record and no log entry | not-known | Action wiring 7; Composition state 8, 9 |
| | a failed read or an invalid-query | state-unavailable, nothing written | Execution Contract Read 1 through 3; Capability requirement 3a |
| Retention Window's Purge, step 1 | ok | step 2 | Action wiring 9, 15 |
| | not-retained | step 2, the destruction resumed | Action wiring 12 |
| | retention-period-not-elapsed | passed through unchanged, nothing else written | Action wiring 10; retention policy 5 |
| | not-known | passed through unchanged | Action wiring 11 |
| | storage-failure | destruction-failure(step-1), the retention as found | Action wiring 13; Execution Contract Read 4 |
| | state-unavailable | passed through unchanged, nothing written | Execution Contract Read 1 through 3 |
| | no answer | destruction-failure(step-1), nothing committed: the purge commits only with step 2's deletion record | Action wiring 14; Execution Contract Read 4; Invariant 4.2 |
| the read of the attestation id, step 2 | a destruction record exists, the event's data readable or not | the attestation id the destruction record carries, passed as the deletion record's key value under the key word attestation id | Action wiring 18; Composition state 11 |
| | no destruction record, and the event's data readable | the attestation id the payload carries, passed the same way | Action wiring 18; Composition state 10 |
| | the event's data unreadable, and no destruction record | destruction-failure(step-2), nothing committed, the retention as found | Action wiring 20; Execution Contract Read 4 |
| Deletion Record's Record Destruction, step 2 | recorded | ok | Action wiring 16 through 18, 21 |
| | duplicate | the deletion record already recorded adopted as landed: ok | Action wiring 22; Deletion Record Operation 4 |
| | invalid-request, storage-failure or state-unavailable | destruction-failure(step-2), nothing committed, the retention as found | Action wiring 23; Execution Contract Read 4 |
| | no answer | destruction-failure(step-2); a write that landed commits step 1's purge with it, an open entry the caller re-drives | Action wiring 24; Execution Contract Error model 1 |
| a read at step 2 | a failed read or an invalid-query | the step's destruction-failure, its write not issued | Action wiring 23; Capability requirement 3a |
| | no answer | destruction-failure(step-2), no further write | Action wiring 24 |

**Leases: the take.** The cascade of Defensible Retention's takes its own section (Defensible Retention, Closure table), and the sweep and Defensible Retention's re-drive leg take theirs through the guard needs of Sweep and Durable Intent.

| take answers | [Seal Now]: take, the sealing lock | [Seal Journal]: take, the journal sealing lock |
|---|---|---|
| expires_at | the read of sealed through (seal now 17) | the read of journal sealed through (seal journal 10) |
| unavailable | [Recording Failure], before-seal (seal now 20, 29) | [Recording Failure], before-seal (seal journal 13, 16) |
| no answer | the lease expired for the grant: [Recording Failure], before-seal, no write (Per-act critical section 16; seal now 19, 20, 29) | the same (Per-act critical section 16; seal journal 12, 13, 16) |

**Leases: the remaining reading** behind a write.

| remaining answers | [Seal Now] | [Seal Journal] |
|---|---|---|
| live | the write (seal now 19) | the write (seal journal 12) |
| expired, none, or no answer (Term lease; Per-act critical section 16) | no further write and [Recording Failure] carrying the seal position where the lease stood expired (seal now 29), or, once the seal call has answered an evidence id, that evidence id; a deployment fault and the bound declared anew (seal now 9, 19, 20, 25 through 27) | the same, by seal journal 8, 12, 13, 16 and 18 |

**Leases: the release.** Every release leaves the holder's answer as it stands: no rule here refuses on a release's answer (Execution Contract Refusal 1), and once its seal call has answered an evidence id [Seal Now] has no rejection open (seal now 9, 20), nor [Seal Journal] (seal journal 8, 13). A release that gives no answer reads the grant expired and is not issued again (Per-act critical section 16, 17). A holder releases on return (Per-act critical section 2b; seal now 21; seal journal 17), save Defensible Retention's cascade, or its first half re-driving one, whose delegation gave no answer: it keeps the lease to its instant (Defensible Retention Cascade critical section 1); a sealing leg one of whose calls under the grant gave no answer keeps it so too (seal now 21a; seal journal 17a; Lease Composition note 5c).

#### Record Action contract

```
record_action(action_ref, actor_ref, credential, data)
  answers event_id
  refuses invalid-credential | invalid-request(step) | mechanism-unavailable | recording-failure(step)
```

Validates the caller's primitives; then, in one transaction, attests the actor, appends the event in the app's flow, and places the retention by the follow-up of the Append (Bond instance 1); once the three commit, under per-event cadence, fires a seal. A refusal at any step commits nothing (record action step 7.10).

```
record action 1: The recording-failure arm MUST carry the step that refused.
```

Steps:

1. **Validate the primitives at this layer, before any constituent is called.**
   ```
   record action step 1.1: [Record Action] step 1 MUST validate action reference and actor reference per Primitive policy 1 through 5, Primitive policy 8 and Primitive policy 9a.
   record action step 1.2: [Record Action] step 1 MUST size the full constructed payload per Primitive policy 21 and Primitive policy 22.
   record action step 1.3: A step-1 refusal MUST record nothing.
   record action step 1.4: WHEN actor reference EQUALS reconciliation operator:
       record action step 1.4a: [Record Action] step 1 MUST land invalid-request carrying step-1 for a payload written in the reserved namespace carrying no subject-kind discriminator.
       record action step 1.4b: [Record Action] step 1 MUST land invalid-request carrying step-1 for a payload written in the reserved namespace carrying no id for the subject.
   record action step 1.5: [Record Action] step 1 MUST NOT validate the shape of a payload written outside the reserved namespace.
   ```
   Term subject-kind discriminator: the payload field subject = attestation | event, naming what a payload written in the reserved namespace is about: an attestation by its attestation id, an event by its event id.

2. **Attest.**
   ```
   record action step 2.1: [Record Action] step 2 MUST call Actor Identity's Attest of action reference, actor reference and credential, answering attestation id.
   record action step 2.2: [Record Action] step 2 MUST pass invalid-credential through unchanged.
   record action step 2.3: [Record Action] step 2 MUST land invalid-request as invalid-request carrying step-2.
   record action step 2.4: [Record Action] step 2 MUST land storage-failure as [Recording Failure].
   record action step 2.5: A step-2 refusal MUST record nothing further.
   record action step 2.13: IF the attest call answers no answer THEN [Record Action] MUST land recording-failure carrying step-2.
   record action step 2.14: [Record Action] step 2 MUST land registry-unavailable as [Recording Failure] (Execution Contract Constituent failure 2).
   record action step 2.15: [Record Action] step 2 MUST pass mechanism-unavailable through unchanged (Execution Contract Constituent failure 2).
   ```
3. **Append.**
   ```
   record action step 3.1: [Record Action] step 3 MUST call the audit log's Append with the full constructed payload, answering event id.
   record action step 3.2: The app MUST NOT supply recording instant.
   record action step 3.3: [Record Action] step 3 MUST land storage-failure as [Recording Failure].
   record action step 3.4: [Record Action] step 3 MUST land invalid-payload as invalid-request carrying step-3.
   record action step 3.7: IF the append answers no answer THEN [Record Action] step 3 MUST land recording-failure carrying step-3.
   ```
4. **Place under retention.**
   ```
   record action step 4.3: [Record Action] step 4 MUST place the event under retention by the follow-up of step 3's Append, Retention Window's Place Under Retention taking the event id as the record reference and the resolved policy as the policy reference (Bonds Follow-up 1, Follow-up 8; Bond instance 1).
   record action step 4.5: [Record Action] step 4 MUST land invalid-request as invalid-request carrying step-4.
   record action step 4.6: [Record Action] step 4 MUST land invalid-policy and policy-not-found as invalid-request carrying step-4.
   record action step 4.7: The deployment MUST alert on invalid-policy and policy-not-found as a deployment fault.
   record action step 4.8: [Record Action] step 4 MUST land storage-failure as [Recording Failure].
   record action step 4.9: IF the placement answers no answer THEN [Record Action] MUST answer state-unavailable (Bonds Follow-up 10).
   record action step 4.10: [Record Action] step 4 MUST land registry-unavailable as [Recording Failure] (Execution Contract Constituent failure 2).
   ```
5. **No index.** The app records nothing beside the constituents here: a later action reads the event by its event id, its retention by its record reference and its attestation id from its payload (Composition state 8 through 10).

6. **Seal under per-event cadence, once steps 2 through 4 commit.**
   ```
   record action step 6.1: IF seal cadence EQUALS per-event THEN [Record Action] step 6 MUST seal through [Seal Now] ONLY AFTER steps 2 through 4 commit.
   record action step 6.2: IF seal cadence DOES NOT EQUAL per-event THEN [Record Action] step 6 MUST defer sealing to the next cadence firing.
   record action step 6.3: A cadence firing MUST seal the slice.
   record action step 6.4: A seal failure at step 6 MUST NOT reject [Record Action].
   record action step 6.5: The deployment MUST alert on a step-6 seal failure other than [Nothing To Seal] with the cause: the reason of a [Mechanism Failure], the seal position of a [Recording Failure].
   record action step 6.6: The next cadence firing MUST retry the seal.
   ```
7. **Return.**
   ```
   record action step 7.1: [Record Action] step 7 MUST return event id.
   record action step 7.5: [Record Action] MUST NOT land a non-storage refusal of steps 3 through 4 as [Recording Failure].
   record action step 7.9: An invalid-request refusal MUST carry the step that landed the refusal: step-1, step-2, step-3 or step-4.
   record action step 7.10: A refusal of [Record Action] MUST leave nothing committed (Execution Contract Database 1; Bonds Follow-up 5).
   record action step 7.14: IF [Record Action] step 2 lands storage-failure THEN [Record Action] MUST return recording-failure carrying step-2 (Execution Contract Constituent failure 1).
   ```
   Term non-storage refusal: invalid-payload at step 3; invalid-request, invalid-policy or policy-not-found at step 4 — the refusals record action step 7.5 keeps apart from [Recording Failure]; registry-unavailable, an outage, is none (record action step 2.14, 4.10).

#### Seal Now contract

```
seal_now()
  answers evidence_id
  refuses nothing-to-seal | mechanism-failure(reason) | invalid-request | recording-failure(position)
```

The app's sealing leg, a scheduled leg (Execution Contract Scheduled leg 1): it seals the current unsealed tail under the guard the app needs on the sealing lock (Term need guard, under Concurrency). The seal cadence's starter starts it on every arm of an interval-based cadence (seal cadence 4) and, under per-event cadence, on the sweep cadence (seal cadence 6), the retry of a failed step-6 seal; under on-demand cadence a caller starts it; [Record Action] step 6 under per-event cadence and Defensible Retention's cascade at its step 0 run the same leg (seal now 31). Its settings are the app's: seal cadence, slice cap, seal completion bound and unsealed tail mode schedule the sealing of one journal, and Tamper Evidence leaves that schedule to the pattern that seals on a cadence (Tamper Evidence Non-goal 14), so no atom holds them.

```
seal now 1: [Seal Now] MUST read the tail position by the slice read.
seal now 1a: The count of events [Seal Now] takes from the read MUST NOT EXCEED slice cap.
seal now 2: [Seal Now] MUST NOT read next sequence number.
seal now 3: IF the slice read returns no event THEN [Seal Now] MUST land [Nothing To Seal].
seal now 4: [Seal Now] MUST call the audit seal's Seal of slice reference and mechanism credential over the slice.
seal now 6: [Seal Now] MUST land the audit seal's mechanism-failure as [Mechanism Failure] carrying the reason unchanged.
seal now 7: [Seal Now] MUST pass invalid-request through unchanged.
seal now 8: [Seal Now] MUST land storage-failure as [Recording Failure].
seal now 9: IF [Seal Now] rejects THEN sealed through MUST NOT advance, a [Seal Now] whose seal call gave no answer excepted (seal now 30; Execution Contract Error model 1).
seal now 11: IF [Seal Now] rejects THEN the next cadence firing MUST recompute the slice and seal what is not covered.
seal now 12: The app MUST NOT expose a re-sealing surface.
seal now 17: [Seal Now] MUST read sealed through from the seal records under the sealing lock.
seal now 18: [Seal Now] MUST NOT read sealed through from a process-local cache.
seal now 19: IF the sealing lock's lease EQUALS expired THEN [Seal Now] MUST NOT issue a further write.
seal now 20: IF the sealing lock's lease EQUALS expired OR the take answers unavailable THEN [Seal Now] MUST land [Recording Failure], a [Seal Now] whose seal call of seal now 4 has answered an evidence id excepted (seal now 9).
seal now 21: IF no call [Seal Now] issued under the grant, the seal call included, answered no answer THEN [Seal Now] MUST release the sealing lock on return.
seal now 21a: IF a call [Seal Now] issued under the grant answered no answer THEN [Seal Now] MUST NOT release the sealing lock, the lease ending at the lease's instant (Lease Composition note 5c).
seal now 25: A [Seal Now] stopped by an expired lease under seal now 19 MUST surface a compliance alert as a deployment fault.
seal now 26: IF a [Seal Now] is stopped under seal now 19 THEN the deployment MUST declare seal completion bound anew.
seal now 27: IF seal completion bound is declared anew THEN the instance MUST run Instance start 23 and Instance start 25 against the new bound.
seal now 28: IF a call that [Seal Now] issues ahead of the seal call of seal now 4 answers no answer AND no rule above names the arm THEN [Seal Now] MUST land [Recording Failure] with no further write.
seal now 29: A [Recording Failure] from [Seal Now] MUST carry the seal position of the failure.
seal now 30: IF the seal call of seal now 4 answers no answer THEN [Seal Now] MUST land [Recording Failure].
seal now 31: An action other than [Seal Now] MUST NOT take the guard on the sealing lock key.
```

Term seal position: before-seal | seal-no-answer — where a failure of [Seal Now] or of [Seal Journal] stands against the seal's commit, the one thing a caller needs of it: before-seal where the seal call was not issued or was refused with no evidence written, so no seal stands and the next firing cuts the slice again; seal-no-answer where the seal call answered nothing (seal now 30), so a seal may stand and the next taker's read of sealed through, or of journal sealed through, finds it (seal now 17, seal journal 10). The cause of the failure, a database refusal or lock contention, changes nothing the caller does.

Term slice: the sequence-number range from `(sealed_through + 1)` to the tail position, inclusive.

Term slice read: the audit log's Read over the sequence-number range from `(sealed_through + 1)` through `(sealed_through + slice_cap)`.

Term tail position: the highest sequence number the slice read returns; an empty result of that read means the unsealed tail is empty (Event Log State 5, State 6; Execution Contract Database 1).

#### Seal Journal contract

```
seal_journal()
  answers evidence_id
  refuses nothing-to-seal | mechanism-failure(reason) | invalid-request | recording-failure(position)
```

The app's journal sealing leg, a scheduled leg (Execution Contract Scheduled leg 1): it seals the records of the journal stream past journal sealed through by the journal seal, under the guard the app needs on the journal sealing lock (Term need guard), so the intents and closing records Durable Intent and the sweep append show a change as the audit log's events do (Bonds journal 11). The seal cadence's starter starts it in the firing that runs [Seal Now] (seal cadence 4a, 6a), so one sealing run seals both logs; under on-demand cadence a caller starts it as it starts [Seal Now]. [Record Action] step 6 and Defensible Retention's cascade do not run it: each needs the audit log's coverage alone. It answers in [Seal Now]'s words, and slice cap and seal completion bound bound it as they bound [Seal Now].

```
seal journal 1: [Seal Journal] MUST read the journal tail position by the journal slice read.
seal journal 2: The count of events [Seal Journal] takes from the read MUST NOT EXCEED slice cap.
seal journal 3: IF the journal slice read returns no event THEN [Seal Journal] MUST land [Nothing To Seal].
seal journal 4: [Seal Journal] MUST call the journal seal's Seal of journal slice reference and mechanism credential over the journal slice.
seal journal 5: [Seal Journal] MUST land the journal seal's mechanism-failure as [Mechanism Failure] carrying the reason unchanged.
seal journal 6: [Seal Journal] MUST pass invalid-request through unchanged.
seal journal 7: [Seal Journal] MUST land storage-failure as [Recording Failure].
seal journal 8: IF [Seal Journal] rejects THEN journal sealed through MUST NOT advance, a [Seal Journal] whose seal call gave no answer excepted (seal journal 14; Execution Contract Error model 1).
seal journal 9: IF [Seal Journal] rejects THEN the next cadence firing MUST recompute the journal slice and seal what is not covered.
seal journal 10: [Seal Journal] MUST read journal sealed through from the journal seal records under the journal sealing lock.
seal journal 11: [Seal Journal] MUST NOT read journal sealed through from a process-local cache.
seal journal 12: IF the journal sealing lock's lease EQUALS expired THEN [Seal Journal] MUST NOT issue a further write.
seal journal 13: IF the journal sealing lock's lease EQUALS expired OR the take answers unavailable THEN [Seal Journal] MUST land [Recording Failure], a [Seal Journal] whose seal call of seal journal 4 has answered an evidence id excepted (seal journal 8).
seal journal 14: IF the seal call of seal journal 4 answers no answer THEN [Seal Journal] MUST land [Recording Failure].
seal journal 15: IF a call that [Seal Journal] issues ahead of the seal call of seal journal 4 answers no answer AND no rule above names the arm THEN [Seal Journal] MUST land [Recording Failure] with no further write.
seal journal 16: A [Recording Failure] from [Seal Journal] MUST carry the seal position of the failure.
seal journal 17: IF no call [Seal Journal] issued under the grant, the seal call included, answered no answer THEN [Seal Journal] MUST release the journal sealing lock on return.
seal journal 17a: IF a call [Seal Journal] issued under the grant answered no answer THEN [Seal Journal] MUST NOT release the journal sealing lock, the lease ending at the lease's instant (Lease Composition note 5c).
seal journal 18: A [Seal Journal] stopped by an expired lease under seal journal 12 MUST surface a compliance alert as a deployment fault.
seal journal 19: IF a [Seal Journal] is stopped under seal journal 12 THEN the deployment MUST declare seal completion bound anew.
seal journal 20: An action other than [Seal Journal] MUST NOT take the guard on the journal sealing lock key.
```

Term journal slice: the sequence-number range of the journal stream from `(journal_sealed_through + 1)` to the journal tail position, inclusive.

Term journal slice read: the journal instance's Read of the journal stream over the sequence-number range from `(journal_sealed_through + 1)` through `(journal_sealed_through + slice_cap)`.

Term journal tail position: the highest sequence number the journal slice read returns; an empty result of that read means no record of the journal stream lies past journal sealed through.

Term journal slice reference: the record set reference [Seal Journal] passes to the seal: the host's encoding of the journal slice's first and last sequence number and of the count of events the journal slice holds (Tamper Evidence Term record set reference).

Term journal seal coverage: for each evidence the journal seal records hold, the contiguous sequence-number range of the journal stream its record set reference names, read from the record set reference the seal record carries and kept nowhere else (Tamper Evidence State 3).

Term journal sealed through: the maximum sequence number over every journal seal coverage range, read from the journal seal records at each read and never from a process-local cache (seal journal 10, 11); zero for empty journal seal records.

Term journal covering seal: the evidence of the journal seal whose journal seal coverage range contains the sequence number of the record of the journal stream that a call names.

#### Read Events contract

```
read_events(range)
  answers events
  refuses invalid-query
```

The passthrough read: a composing layer's read of the audit log by sequence-number range or by wall-time range, passed to Event Log's read and answered as Event Log answers it, a destroyed event's data field unreadable (Action wiring 1 through 6). It changes no state and joins nothing; [Read Record] is the join.

Term read range: what [Read Events] takes: a sequence-number range or a wall-time range, the two ranges the audit log's Read takes; the open-upper-bound read is a sequence-number range with no upper bound.

#### Read Record contract

```
read_record(event_id)
  answers audit_record | not-known
```

The consolidated read surface: a pure projection, the surface Invariant 6 rests on and the one [Audit Record] is produced by.

```
read record 1: [Read Record] MUST NOT change state.
read record 2: [Read Record] MUST NOT produce an audit event.
read record 3: [Read Record] MUST NOT carry a permissions layer at this app.
read record 4: [Read Record] MUST NOT verify.
```

Steps:

1. **Read the retention record.**
   ```
   read record step 1.1: [Read Record] step 1 MUST read the retention record per Composition state 9.
   ```
2. **Read the event.**
   ```
   read record step 2.1: [Read Record] step 2 MUST read the event per Composition state 8.
   ```
3. **Decide not-known.**
   ```
   read record step 3.1: IF no retention record EXISTS AND no log entry EXISTS THEN [Read Record] step 3 MUST land not-known.
   read record step 3.2: [Read Record] MUST NOT land not-known for an event id with a log entry.
   read record step 3.3: The deployment MUST alert on a retention record whose event id resolves to no log entry as a deployment fault.
   ```
4. **Assemble the [Audit Record].**
   ```
   read record step 4.1: IF retention state EQUALS retained AND content readable EQUALS yes for the event's data THEN [Read Record] step 4 MUST assemble and return the audit record.
   read record step 4.2: IF retention state EQUALS retained AND content readable EQUALS yes for the event's data THEN [Read Record] step 4 MUST report coverage status per event.
   read record step 4.3: IF retention state EQUALS retained AND content readable EQUALS yes for the event's data AND a covering seal EXISTS THEN [Read Record] step 4 MUST return the covering seal's full range.
   read record step 4.4: WHEN retention state EQUALS purged:
       read record step 4.4a: IF a destruction record EXISTS for the event THEN [Read Record] step 4 MUST read action reference, actor reference and attestation instant from the attestation records through the pair alone.
       read record step 4.4b: [Read Record] step 4 MUST NOT read the who, the what and the when from the event payload.
       read record step 4.4c: [Read Record] step 4 MUST return no data.
       read record step 4.4g: IF no destruction record EXISTS for the event AND content readable EQUALS yes for the event's data THEN [Read Record] step 4 MUST read action reference, actor reference and attestation instant from the attestation records through the attestation id the event's payload carries (Composition state 10).
       read record step 4.4h: IF no destruction record EXISTS for the event AND content readable EQUALS no for the event's data THEN [Read Record] step 4 MUST answer no answer, the unreadable payload read as content lost.
       read record step 4.4i: IF a destruction record EXISTS for the event OR content readable EQUALS yes for the event's data THEN [Read Record] step 4 MUST assemble and return the audit record.
       read record step 4.4j: IF a destruction record EXISTS for the event OR content readable EQUALS yes for the event's data THEN [Read Record] step 4 MUST report coverage status per event.
   read record step 4.5: IF retention state EQUALS retained AND content readable EQUALS no for the event's data THEN [Read Record] step 4 MUST NOT return BEFORE re-reading the retention.
   read record step 4.6: IF the retention state EQUALS purged at the re-read THEN [Read Record] step 4 MUST answer as for step 4.4.
   read record step 4.7: IF the retention state EQUALS retained at the re-read THEN [Read Record] step 4 MUST answer no answer, the unreadable payload read as content lost.
   ```
   Term audit record: the join of the event's action reference, actor reference, sequence number, recording instant and, for a live event, data (read record step 4.1, 5.1), and for a purged event none (read record step 4.4c); the attestation id (Composition state 10, 11); the retention record's retention id, policy reference, state, retention deadline, purge deadline and purge instant where set; and the coverage status.

   Term coverage status: covered (the covering evidence id with the seal's full sequence-number range, sealing instant, and anchoring instant where the mechanism anchors) | unsealed tail (sequence number EXCEEDS sealed through) | records-purged (the event's own sequence number is a member of the covering seal's purged events) | partially purged (the event's sequence number is not a member while another member's is).

   Term destruction record: the event's deletion record — the one record of the deletion records whose destroyed pattern is `event-log` and whose destroyed id is the event's event id, recorded at [Record Destruction] step 2 (Action wiring 16 through 18), whose recording makes the event's sequence number one of the covering seal's purged events and which carries the pair; the erasure outcome is no part of it (Defensible Retention erasure outcomes 2, Defensible Retention erasure outcomes 4).

   Term pair: the destruction record's `(event_id, attestation_id)`, captured at [Record Destruction] step 2: the deletion record's destroyed id, and the key value it carries under the key word attestation id.

   Term who / what / when: the attestation's actor reference, action reference and attestation instant.

5. **Orphan window.** Record action commits the event and its retention together (record action step 7.10), so a log entry with no retention record is left only by a deployment fault, or by a refusal under the composition's earlier partial-state rules in a deployment that ran them; a read meets it all the same and answers as below.
   ```
   read record step 5.1: IF a log entry EXISTS AND no retention record EXISTS AND content readable EQUALS yes for the event's data THEN [Read Record] step 5 MUST return the audit record with the retention status `unresolved (compensation window)`.
   read record step 5.2: [Read Record] step 5 MUST NOT fabricate a retention.
   read record step 5.3: IF a log entry EXISTS AND no retention record EXISTS AND content readable EQUALS no for the event's data THEN [Read Record] step 5 MUST answer no answer, the unreadable payload read as content lost.
   ```
6. **No verification** (read record 4). [Read Record] presents; [Verify Record] proves. The split is forced by Invariant 7 — verification needs the original payload re-presented, and a read surface that fetched it internally would destroy the asymmetry the app exists to surface. The who it presents is the record's word until [Verify Record] answers verified, its step 3 calling Actor Identity's verify (Actor Identity Composition note 3) and its step 5 holding the stored event to the sealed one (verify record step 5.5).

#### Verify Record contract

```
verify_record(event_id, original_event_payload)
  answers outcome | not-known
```

outcome is `verified` | `failed-verification(reason)` | `unverifiable(reason)`, each of which may additionally carry the qualifier `(compensation-window)`.

```
verify record 1: The compensation-window qualifier MUST ride a separate channel beside the outcome.
NOTE: watch the side-channel qualifier (verify record 1).
verify record 2: The app MUST NOT fold the qualifier into a reason.
verify record 3: The app MUST NOT promote the qualifier to an outcome.
verify record 4: not-known MUST NOT carry the qualifier.
verify record 5: IF the outcome is failed-verification or unverifiable THEN [Verify Record] MUST NOT return BEFORE re-reading the retention per Composition state 9.
verify record 6: IF the retention state EQUALS purged at the re-read THEN [Verify Record] MUST land failed-verification carrying purged.
```

Steps:

1. **Retention state first.**
   ```
   verify record step 1.1: [Verify Record] step 1 MUST read the retention record per Composition state 9.
   verify record step 1.2: IF retention state EQUALS purged THEN [Verify Record] step 1 MUST land failed-verification carrying purged.
   verify record step 1.3: [Verify Record] MUST NOT run step 3 for a purged event.
   ```
2. **Log presence.**
   ```
   verify record step 2.1: [Verify Record] step 2 MUST read the event per Composition state 8.
   verify record step 2.2: IF no retention record EXISTS AND no log entry EXISTS THEN [Verify Record] step 2 MUST land not-known.
   verify record step 2.3: IF a log entry EXISTS AND no retention record EXISTS AND content readable EQUALS yes for the event's data THEN [Verify Record] MUST proceed to step 3 and carry the qualifier on the outcome.
   verify record step 2.4: IF a log entry EXISTS AND content readable EQUALS no for the event's data THEN [Verify Record] step 2 MUST NOT return BEFORE re-reading the retention per Composition state 9.
   verify record step 2.5: IF content readable EQUALS no for the event's data AND the retention state EQUALS purged at the re-read THEN [Verify Record] step 2 MUST land failed-verification carrying purged.
   verify record step 2.6: IF content readable EQUALS no for the event's data AND the retention state DOES NOT EQUAL purged at the re-read THEN [Verify Record] step 2 MUST answer no answer, the unreadable payload read as content lost.
   verify record step 2.7: IF content readable EQUALS no for the event's data THEN [Verify Record] MUST NOT run step 3.
   ```
3. **Attestation.**
   ```
   verify record step 3.1: [Verify Record] step 3 MUST call Actor Identity's Verify on the attestation id the event's payload carries (Composition state 10).
   verify record step 3.2: [Verify Record] step 3 MUST land a failed-verification whose reason DOES NOT EQUAL registry-unavailable as failed-verification carrying the reason prefixed `attestation-`.
   verify record step 3.3: [Verify Record] step 3 MUST route registry-unavailable to step 6.
   verify record step 3.4: [Verify Record] step 3 MUST land Actor Identity's not-known as failed-verification carrying attestation-not-known.
   verify record step 3.5: IF step 3 lands failed-verification AND the retention state DOES NOT EQUAL purged at the re-read THEN [Verify Record] MUST return the step-3 outcome.
   verify record step 3.6: IF step 3.2 or step 3.4 lands failed-verification THEN [Verify Record] MUST NOT run steps 4, 5 and 6.
   verify record step 3.7: IF step 3 routes registry-unavailable THEN [Verify Record] MUST NOT run steps 4 and 5.
   verify record step 3.8: [Verify Record] MAY run steps 4 and 5 ONLY IF step 3 landed verified.
   ```
4. **Locate the covering seal.**
   ```
   verify record step 4.1: [Verify Record] step 4 MUST locate the covering seal.
   verify record step 4.2: IF partly-purged coverage EXISTS THEN [Verify Record] step 4 MUST land unverifiable carrying partially-purged-coverage.
   verify record step 4.3: IF partly-purged coverage EXISTS THEN [Verify Record] MUST NOT run step 5.
   verify record step 4.4: IF no covering seal EXISTS AND unsealed tail mode EQUALS strict THEN [Verify Record] step 4 MUST land failed-verification carrying unsealed.
   verify record step 4.5: WHEN no covering seal EXISTS AND unsealed tail mode EQUALS lenient:
       verify record step 4.5a: [Verify Record] step 4 MUST treat coverage as satisfied.
       verify record step 4.5b: [Verify Record] MUST skip step 5 and proceed to step 6.
   ```
   Term partly-purged coverage: a covering seal whose purged events is non-empty and does not contain the event's own sequence number.

5. **Seal.**
   ```
   verify record step 5.1: [Verify Record] step 5 MUST call Tamper Evidence's Verify of evidence id and original event payload.
   verify record step 5.2: [Verify Record] step 5 MUST land a failed-verification whose reason DOES NOT EQUAL mechanism-verification-unavailable as failed-verification carrying the reason prefixed `seal-`.
   verify record step 5.3: [Verify Record] step 5 MUST route mechanism-verification-unavailable to step 6.
   verify record step 5.4: [Verify Record] step 5 MUST land Tamper Evidence's not-known as failed-verification carrying seal-not-known.
   verify record step 5.5: IF Tamper Evidence's Verify answers verified THEN [Verify Record] step 5 MUST compare the presented member with the stored event, byte for byte, reading nothing inside the data member (Primitive policy 16).
   verify record step 5.6: IF member mismatch EXISTS THEN [Verify Record] step 5 MUST land failed-verification carrying seal-proof-invalid.
   ```
   Term slice first: the first sequence number of the covering seal's slice, which the slice reference encodes (Term slice reference).

   Term member position: `((sequence_number - slice_first) + 1)` — the event's place in original event payload, counted from the presentation's first member.

   Term presented member: the member of original event payload at the member position; the event's payload as the seal committed it where the presentation is the record set the seal committed.

   Term stored event: the event's payload as [Verify Record] step 2 read it (Composition state 8), which carries the attestation id step 3 verifies (Composition state 10).

   Term member mismatch: a presented member that differs, byte for byte, from the stored event.

   The seal proves the presentation and step 3 proves the stored link; step 5.5 ties the two, so verified never stands over a stored event altered after sealing while the caller presents the original from an archive. A member mismatch answers what an altered stored event presented as stored answers, `failed-verification(seal-proof-invalid)`: the app cannot tell an altered store from a caller's wrong presentation of the right count, and reads both as the record's, as it reads a presentation that breaks Primitive policy 26 (Capability requirement 6a, 6b).

6. **Availability arm.**
   ```
   verify record step 6.1: [Verify Record] step 6 MUST land unverifiable carrying attestation-registry-unavailable for registry-unavailable.
   verify record step 6.2: [Verify Record] step 6 MUST land unverifiable carrying seal-mechanism-verification-unavailable for mechanism-verification-unavailable.
   ```
7. **Verified.**
   Term standing finding: a `failed-verification(reason)` or `unverifiable(reason)` outcome one of steps 1–6 landed.
   ```
   verify record step 7.1: IF no standing finding EXISTS THEN [Verify Record] step 7 MUST land verified.
   verify record step 7.2: IF step 2 established the compensation window THEN the returned outcome MUST carry the qualifier.
   ```

#### Verify Journal Record contract

```
verify_journal_record(event_id, original_journal_payload)
  answers outcome | not-known
```

outcome is `verified` | `failed-verification(reason)` | `unverifiable(reason)`, with no compensation-window qualifier: the journal stream carries no retention of the app's, so no compensation window opens on it. The journal covering seal's range rides beside the outcome (verify journal record step 2.3).

```
verify journal record 1: The journal covering seal's range MUST ride a separate channel beside the outcome.
verify journal record 2: The app MUST NOT fold the range into a reason.
```

The read that shows a change to a record of the journal stream (Bonds journal 11): it reads the record by its event id, locates the journal covering seal, and passes the caller's presentation to the journal seal's Verify. It changes no record. An intent or a closing record carries no attestation of this app's: Durable Intent checks the credential of its attested append at the seam (Durable Intent Primitive policy 6a, Durable Intent Capability requirement 16), so no step verifies one here.

Steps:

1. **The record.**
   ```
   verify journal record step 1.1: [Verify Journal Record] step 1 MUST read the record from the journal instance by the event id the caller supplies (Event Log Operation 28, Operation 29).
   verify journal record step 1.2: IF no record of the journal stream carries the event id THEN [Verify Journal Record] step 1 MUST answer not-known.
   ```
2. **Locate the journal covering seal.**
   ```
   verify journal record step 2.1: [Verify Journal Record] step 2 MUST locate the journal covering seal.
   verify journal record step 2.2: IF no journal covering seal EXISTS THEN [Verify Journal Record] step 2 MUST land failed-verification carrying unsealed.
   verify journal record step 2.3: [Verify Journal Record] MUST carry the journal covering seal's range on EVERY outcome step 3 lands.
   ```
3. **Seal.**
   ```
   verify journal record step 3.1: [Verify Journal Record] step 3 MUST call the journal seal's Verify of the journal covering seal's evidence id and original journal payload.
   verify journal record step 3.2: [Verify Journal Record] step 3 MUST land a failed-verification whose reason DOES NOT EQUAL mechanism-verification-unavailable as failed-verification carrying the reason prefixed `seal-`.
   verify journal record step 3.3: [Verify Journal Record] step 3 MUST land mechanism-verification-unavailable as unverifiable carrying seal-mechanism-verification-unavailable.
   verify journal record step 3.4: [Verify Journal Record] step 3 MUST land the journal seal's not-known as failed-verification carrying seal-not-known.
   verify journal record step 3.5: IF the journal seal's Verify answers verified THEN [Verify Journal Record] step 3 MUST compare the presented journal member with the stored journal record, byte for byte.
   verify journal record step 3.6: IF journal member mismatch EXISTS THEN [Verify Journal Record] step 3 MUST land failed-verification carrying seal-proof-invalid.
   verify journal record step 3.7: [Verify Journal Record] MUST pass original journal payload through to the journal seal's Verify unchanged.
   verify journal record step 3.8: [Verify Journal Record] MUST NOT pass a record set the app read from the journal instance to the journal seal's Verify.
   ```
   Term original journal payload: original_journal_payload — the record set [Verify Journal Record] re-presents to the journal seal: one payload for each record of the journal covering seal's range, in sequence-number order, from the caller's own copy.

   Term journal slice first: the first sequence number of the journal covering seal's slice, which the journal slice reference encodes (Term journal slice reference).

   Term journal member position: `((sequence_number - journal_slice_first) + 1)` — the record's place in original journal payload, counted from the presentation's first member.

   Term presented journal member: the member of original journal payload at the journal member position.

   Term stored journal record: the record's payload as [Verify Journal Record] step 1 read it.

   Term journal member mismatch: a presented journal member that differs, byte for byte, from the stored journal record.

   As at [Verify Record] step 5.5, the seal proves the presentation and step 3.5 ties it to the record the journal instance keeps, so verified never stands over a stored record altered after sealing while the caller presents the original from an archive. A caller that does not know the range presents nothing: the record set match answers no, and the outcome carries the range (verify journal record step 2.3).
4. **Verified.**
   Term journal standing finding: a `failed-verification(reason)` or `unverifiable(reason)` outcome one of steps 2 and 3 landed.
   ```
   verify journal record step 4.1: IF no journal standing finding EXISTS THEN [Verify Journal Record] step 4 MUST land verified.
   ```

#### Record Destruction contract

```
record_destruction(event_id)
  answers ok
  refuses not-known | retention-period-not-elapsed | destruction-failure(step)
```

For an event whose retention has elapsed, the app action that ends the event's retention and records the event's destruction, in one transaction (Invariant 4.2): step 1 is Retention Window's purge of the event's retention, the state transition alone; step 2 is Deletion Record's record of the destruction, made before anything is destroyed and carrying the event's attestation id, so the pair is a key value. Where the two atoms' fields meet: Retention Window's record reference, which is the event id (Composition state 9), is Deletion Record's destroyed id; Retention Window's retention id is Deletion Record's authority reference, under the authority kind retention-purge; and the event's attestation id is the deletion record's one key value, under the key word attestation id, the key Actor Identity offers. The action supplies the rest: the destroyed pattern `event-log` and reconciliation operator as the actor reference. It seals nothing, destroys no content and disposes of no seal; asking for the seal, calling this action and delegating the destruction of the content is [Defensible Retention](../../compositions/defensible-retention.md)'s purge_event. The arms: ok when the deletion record stands, a repeat adopting the deletion record already recorded; not-known for an id no constituent knows; retention-period-not-elapsed when Retention Window's no-early-purge gate refuses; [Destruction Failure] carrying the step, which, as every refusal, commits nothing (Execution Contract Read 4, Database 1), the retention standing as the call found it, a call whose answer was lost excepted (Execution Contract Error model 1).

The two calls are the action's own lines, not a bond: Retention Window's purge offers no follow-up, since a purge erases the record its retention names where no composing pattern owns the destruction (Retention Window Operation 13b) and Bonds Follow-up 9 keeps a follow-up from following an action Execution Contract Undo 1 makes irreversible.

```
Action wiring 7: IF no retention record EXISTS AND no log entry EXISTS THEN [Record Destruction] MUST land not-known.
Action wiring 8: [Destruction Failure] MUST carry EXACTLY ONE OF step-1, step-2.
```

Steps:

1. **Purge the retention.**
   ```
   Action wiring 9: [Record Destruction] step 1 MUST call Retention Window's Purge with the retention id of the event's retention (Composition state 9).
   Action wiring 10: [Record Destruction] step 1 MUST pass retention-period-not-elapsed through unchanged.
   Action wiring 11: [Record Destruction] step 1 MUST pass not-known through unchanged.
   Action wiring 12: IF step 1 lands not-retained THEN [Record Destruction] MUST resume from step 2.
   Action wiring 13: [Record Destruction] step 1 MUST land storage-failure as destruction-failure carrying step-1.
   Action wiring 14: IF the purge answers no answer THEN [Record Destruction] step 1 MUST land destruction-failure carrying step-1.
   ```
2. **Record the deletion record, before anything is destroyed.**
   ```
   Action wiring 15: [Record Destruction] MUST NOT call Deletion Record's Record Destruction BEFORE Retention Window's Purge has answered at step 1 (Invariant 4.2).
   Action wiring 16: [Record Destruction] step 2 MUST call Deletion Record's Record Destruction with the event id as the destroyed id and the retention id as the authority reference.
   Action wiring 17: [Record Destruction] step 2 MUST pass event-log as the destroyed pattern, retention-purge as the authority kind and reconciliation operator as the actor reference.
   Action wiring 18: [Record Destruction] step 2 MUST pass the event's attestation id as the one key value, under the key word attestation id of Actor Identity's key offer, read from the destruction record where one exists and from the event's payload where none does (Composition state 10, 11, Deletion Record Term key word).
   Action wiring 20: IF no destruction record EXISTS for the event AND content readable EQUALS no for the event's data THEN [Record Destruction] step 2 MUST land destruction-failure carrying step-2 with no call of Deletion Record's Record Destruction.
   Action wiring 21: IF Deletion Record's Record Destruction answers recorded THEN [Record Destruction] MUST land ok.
   Action wiring 22: IF Deletion Record's Record Destruction answers duplicate THEN [Record Destruction] step 2 MUST adopt the deletion record as landed.
   Action wiring 23: A step-2 failure MUST land destruction-failure carrying step-2.
   Action wiring 24: IF a call or a read [Record Destruction] issues at step 2 answers no answer THEN [Record Destruction] MUST land destruction-failure carrying step-2 with no further write.
   ```
   Term step-2 failure: Deletion Record's Record Destruction answering invalid-request, storage-failure or state-unavailable, or a read [Record Destruction] issues at step 2 failing or answering invalid-query (Capability requirement 3a).

#### Wiring decision

*The destruction record.*

The app's load-bearing wiring decision: when an event's retention elapses, the app ends the one record it is permitted to end — the Retention Window record (Action wiring 9) — and has Deletion Record record the event's destruction, which makes the event's sequence number one of the covering seal's purged events and keeps the event's `(event_id, attestation_id)` binding as the deletion record's destroyed id and key value before the event is destroyed (Action wiring 16 through 18), the two in one transaction (Invariant 4.2). It destroys nothing itself, disposes of no seal (Tamper Evidence Invariant 9.1, Execution Contract Atom interface 1), and re-seals nothing (seal now 12); the sealing ahead of it, the decision to ask and the delegation of the destruction of the content to the deployment's erasure mechanism are [Defensible Retention](../../compositions/defensible-retention.md)'s, which owns the end of a record's life.

<details markdown="block">
<summary>WHY</summary>

*Principle.* When a regulated record reaches the end of its lifetime, the records of all four constituents must reach a coherent end state together: no retained event without attribution or integrity coverage, and no destroyed event leaving a dangling attestation or a live content claim on a seal. Coordinating that across four constituents' records is work no constituent can do — each knows only its own record — so it belongs at the app layer, with the honest record of what the coordination achieved.

*Likely objection.* Why does the app not delete the content directly? It knows which event, which attestation and which seal are involved.

*Mechanism that resolves it.* Two of the four constituents forbid it in their own invariant text, and a composition that overrode them would be silently substituting weaker atoms. Event Log declares only append and read, holds Invariant 1 (append-only), and routes true deletion to a composing pattern in its *Erasure where law requires it* edge case. Actor Identity's Invariant 9 states that an attestation is never deleted by the atom, and its Composition note 4 gives an attestation's retention to the composing pattern. So the destruction surface is named where the atoms say it belongs, a composing pattern, and this app keeps the record of what that pattern was asked.

*Result.* Four constituent invariants hold verbatim over their instances — Event Log's 1 and 2, Actor Identity's 9 and 1 — which is what makes Invariant 5 a literal claim; a lawfully destroyed event still answers `failed-verification(purged)` from its *purged* record, still leaves a seal whose purged events names it, and still distinguishes lawful destruction from a missing record (Invariant 8).

</details>

#### Boundary two — the app disposes of no seal and writes no replacement

Boundary two is the app's, with the sealing leg it bounds: no atom keeps a seal's disposal or its replacement.

```
Boundary two 1: EVERY seal MUST remain the only seal over the seal's range.
Boundary two 2: IF seal disposal EXISTS THEN the deployment MUST compose Deletion Record for the seal-disposal surface and the coverage bookkeeping.
Boundary two 3: IF re-sealing EXISTS THEN the deployment MUST compose Seal Lifecycle.
Boundary two 4: The app MUST NOT carry a which-seal-is-current fact.
```

Term seal disposal: a jurisdiction's requirement to dispose of a seal — a commitment over erased personal data treated as residual personal data.

Term re-sealing: a deployment's requirement to write a second seal over a range some seal covers — a partly-purged seal's survivors made verifiable again, or a seal rotated onto a sound mechanism ahead of a deprecation.

#### Reconciliation

Record action leaves nothing owed: its writes commit together or not at all (record action step 7.10), so the scan, the owed records a refused record action once wrote under the owing patterns `audit-trail.event` and `audit-trail.retention`, and the compensating leg that placed a missing retention are gone, with no successor. What stays is the sweep Defensible Retention's cascade needs: a cascade that stopped after its step 1 owes its destroyed outcome, recorded in the app's [Owed Record](../../atoms/owed-record.idd) instance (Composes 18; Defensible Retention purge event step 1.8), and [Sweep](../../atoms/sweep.idd) closes an overdue one as it closes an intent (Sweep Term owed intent): from its due-by instant to its horizon edge, under the act's critical section, by the act probe Defensible Retention binds, writing only what it reads back and escalating what it cannot settle; Defensible Retention's re-drive leg, an invocation of [Durable Intent](../../atoms/durable-intent.idd), runs once per run of the sweep, and Defensible Retention settles each cascade obligation from the run's answer (Defensible Retention Re-drive 1 through 11). What a run sees is recorded in [Condition Register](../../atoms/condition-register.idd): an owed record past its horizon as a sighting, once per subject; a dependency outage as a standing condition, one span per outage.

```
Reconciliation 15: The app MUST record a sighting of the condition beyond horizon for EVERY owed record the run answers among the late owed intents, the owed id as the subject.
Reconciliation 17: The app MUST report EVERY dependency outage as a standing condition of dependency outage scoped by the dependency, on EVERY run that sees the outage.
Reconciliation 28: The app MUST report a dependency outage clear on the first run whose calls to the dependency all answered.
Reconciliation 29: EVERY call of Condition Register made for a run MUST carry the run id of the run.
Reconciliation 30: IF a call of Condition Register made for a run answers duplicate or none-open THEN the app MUST count the call as landed (Condition Register Operation 4, Operation 24).
Reconciliation 31: IF a call of Condition Register made for a run answers storage-failure or no answer THEN the app MUST NOT fail the rest of the run's work (Condition Register Composition note 3).
```

Term conditions: the conditions the app declares to Condition Register (Condition Register Composition note 1) — beyond horizon, a sighting; dependency outage, a standing condition.

Term content lost: an event whose data IS unreadable and that no destruction record names — content lost without record, a fact about one event and never an outage (Term dependency outage), answered no answer by a read that meets it (read record step 4.4h, 4.7, 5.3; verify record step 2.6). Restoring the content is the deployment's.

Term live content lost: content lost of a live event (Term live event), an event no retention covers included: the case read record step 4.7 and 5.3 and verify record step 2.6 answer no answer for.

#### Instance start

```
Instance start 15: IF no per-act critical section EXISTS THEN the instance MUST NOT start.
Instance start 23: IF a Defensible Retention cascade runs over the instance THEN the instance MAY start ONLY IF purge completion bound EXCEEDS twice seal completion bound.
Instance start 25: The instance MAY start ONLY IF EVERY completion bound EXCEEDS twice call pause bound (Lease Sizing 9).
Instance start 27: IF no sealing lock EXISTS THEN the instance MUST NOT start.
Instance start 28: IF no journal sealing lock EXISTS THEN the instance MUST NOT start.
Instance start 29: IF seal cadence EQUALS interval-based AND no time arm EXISTS THEN the instance MUST NOT start (seal cadence 1a).
Instance start 30: IF reference length cap EXCEEDS reference headroom THEN the instance MUST NOT start (reference length cap 2).
```

Term completion bound: record action completion bound, purge completion bound and seal completion bound.

#### Invariants

These invariants emerge from the app; none belongs to a single constituent atom. Each carries a *Rests on:* line naming the wiring that establishes it and the constituent invariants it stands on. Per the section titled Structural-relation invariant templates in [`spec-format.md`](../../../how/spec-format.md), the app's three structural relations are: event ↔ attestation, one-to-one, mandatory on both sides at quiescence (Invariant 1, in the orphan-freedom template's safety-plus-liveness form); event ↔ retention, one-to-one, mandatory on both sides at quiescence, the retention governing the event's attestation jointly (Invariant 2); seal → events, one-to-many, optional on the event side while the event is in the unsealed tail and mandatory once sequence number ≤ sealed through (Invariant 3) — a composed Seal Lifecycle *(forthcoming)* would make it many-to-one and own the *which seal is current* bookkeeping that reading requires. The inverse directions are read from the constituents' own records (Composition state 8 through 12).

Term dependency outage: a dependency whose calls answer no answer, state-unavailable or storage-failure over an interval longer than the failing call's own bound (Term no answer) — a constituent's records, the actor registry, the policy registry, the Legal Hold records, the erasure mechanism or the lease host — recorded as a standing condition, one span per outage (Reconciliation 17). An unreadable payload no destruction record names is no outage: it is content lost (Term content lost).

Term compliance alert: a finding surfaced on the deployment's alerting surface, never silently carried.

Term quiescence: for an act, no [Record Action] in flight for it, and for a cascade no owed record its step 1 left open: discharged, or flagged by the sweep for a person (Defensible Retention Re-drive 9; Sweep Invariant 4.2). A refused [Record Action] leaves no owed record (record action step 7.10).

A cascade whose records stay out of reach keeps its owed record open, since the sweep closes nothing during the outage (Sweep Invariant 4.3), and the outage stands recorded as a standing condition until a run sees the dependency answer (Reconciliation 17).

Term recorded through [Record Action]: the quantifier of Invariants 1, 2 and 8 — this app declares exactly one way in, and an event written around it is not one these invariants cover (Non-goal 2).

Term unbound: of an event's attestation side, carrying no committed attestation id inside the event's own payload (Invariant 1.3).

Term unsurfaced: of an event's attestation side, carried to the caller by no refusal of the action that left the event.

- **Invariant 1 — Attribution coverage (safety + liveness at quiescence).**
  ```
  Invariant 1.1: An action of this app MUST NOT leave an event in the audit log with the event's attestation side unbound and unsurfaced.
  Invariant 1.2: [Record Action] MUST NOT append BEFORE attesting.
  Invariant 1.3: EVERY appended event MUST carry a committed attestation id inside the event's own payload.
  Invariant 1.5: WHEN quiescence EXISTS:
      Invariant 1.5a: For EVERY event id recorded through [Record Action] by a record action that is quiescent, the attestation id the event's payload carries MUST reference a recorded attestation carrying a readable action reference and actor reference.
  Invariant 1.6: WHEN retention state DOES NOT EQUAL purged:
      Invariant 1.6a: The attestation's action reference and actor reference MUST match the event payload's, byte for byte.
  Invariant 1.7: WHEN retention state EQUALS purged:
      Invariant 1.7a: The attestation the pair names MUST exist with readable surviving fields.
      Invariant 1.7b: An auditor MUST evaluate Invariant 1.5a against the attestation records' surviving fields alone.
      Invariant 1.7c: An auditor MUST NOT read the who, the what and the when from the destruction record.
  ```
  *Rests on:* [Record Action] steps 2 and 3, which commit in one transaction, so no attestation commits without its event and no event without its attestation (record action step 7.10; Execution Contract Database 1); Actor Identity Invariants 1 (attestation immutability), 2 (action binding), 3 (actor binding) and 9 (attestation durability); Event Log Invariants 1 (append-only) and 2 (event immutability).

- **Invariant 2 — Retention coverage (safety + liveness at quiescence).**
  ```
  Invariant 2.1: A successful [Record Action] MUST NOT return an event id with no retention record.
  Invariant 2.4: WHEN quiescence EXISTS:
      Invariant 2.4a: For EVERY event id recorded through [Record Action] by a record action that is quiescent, EXACTLY ONE recorded retention of either retention state MUST carry the event id as the retention's record reference.
  ```
  *Rests on:* [Record Action] steps 3 and 4, which commit in one transaction: Retention Window's Place Under Retention follows the audit log's Append by the bond, and a refused placement leaves the Append uncommitted (record action step 4.3, 7.10; Bond instance 1; Bonds Follow-up 1, Follow-up 5; Execution Contract Database 1), so no event commits without its retention, and each Append's fresh event id takes one placement (Composes 9a); Defensible Retention's purge event step 0½ as the arm that keeps the cascade out of a window a deployment fault leaves (Defensible Retention purge event step 0½.2); Retention Window Invariants 1 (membership exclusivity), 5 (record reference and policy reference immutability) and 10 (retention record durability); Event Log Invariant 1.

- **Invariant 3 — Integrity coverage (modulo unsealed tail).**
  ```
  Invariant 3.1: IF the event's sequence number DOES NOT EXCEED sealed through THEN EXACTLY ONE seal MUST cover the event.
  Invariant 3.2: A purged event MUST remain covered by the covering seal.
  Invariant 3.3: IF the sequence number of a record of the journal stream DOES NOT EXCEED journal sealed through THEN EXACTLY ONE journal seal MUST cover the record.
  ```
  *Rests on:* [Seal Now] (and [Record Action] step 6 under per-event cadence), and [Seal Journal] for Invariant 3.3, with Defensible Retention's purge event step 0 keeping it true of every purged event by construction; Tamper Evidence Invariants 1 (evidence immutability), 3 (record-set binding) and 9 (seal record durability, why a seal outlives the records it committed to); Event Log Invariants 3 (total order) and 4 (sequence-number monotonicity), without which a contiguous range is not a well-defined cover.

- **Invariant 4 — The destruction record commits with the retention's transition.**
  ```
  Invariant 4.2: [Record Destruction] MUST commit step 2's destruction record in one transaction with step 1's transition (Execution Contract Database 1).
  ```
  *Rests on:* [Record Destruction] steps 1 and 2, defended by the destruction-record wiring decision: a deletion record is recorded only in the transaction of its event's purge (Action wiring 15, Composes 4b, Composes 10b), so every member of a covering seal's purged events names a purged event; Retention Window Invariants 3 (terminal absorption), 7 (no early purge) and 8 (purge timestamp consistency); Deletion Record Invariants 1 (a deletion record never changes) and 2 (at most one per destroyed record); Tamper Evidence Invariant 1. The cascade around it, and the delegation of the destruction of the content, rest on Defensible Retention Invariant 11.

- **Invariant 5 — Constituent invariants preserved, or discharged by the destruction record.**
  ```
  Invariant 5.1: EVERY invariant of the four constituent atoms Composes 1 through 4 name MUST hold over the atom's instance for EVERY event whose retention state DOES NOT EQUAL purged.
  Invariant 5.4: An auditor MUST read a constituent invariant that needs a readable proof or a re-presented record set as discharged by the destruction record, for a purged event and for a live event whose covering seal is partly purged.
  ```
  *Rests on:* the whole action wiring — every constituent call this app makes is a declared surface of that constituent, and no step reaches around one (Execution Contract Atom interface 1), so no log entry is removed and no stored field is rewritten but by a constituent's own action (Event Log Invariant 1 and 2, Actor Identity Invariant 1 and 9, Tamper Evidence Invariant 1 and 9); the cascade-on-purge rule is where the claim would otherwise break; Composes 13 and Boundary two 1 for the seal records; Boundary two 3 for Tamper Evidence Invariant 2.3, whose re-seal the deployment owes through Seal Lifecycle *(forthcoming)*.

- **Invariant 6 — Forensic completability.**
  ```
  Invariant 6.1: IF every constituent read answers AND no content lost EXISTS for the event THEN [Read Record] MUST return EXACTLY ONE OF the audit record, not-known.
  Invariant 6.2: IF every constituent read answers AND no live content lost EXISTS for the event THEN [Verify Record] MUST return EXACTLY ONE OF verified, failed-verification carrying a reason, unverifiable carrying a reason, not-known.
  ```

  NOTE: watch the external answer that moves (Invariant 6.3).

  *Rests on:* [Read Record] and [Verify Record]; for a purged event the *who / what / when* half of the join on the pair captured at [Record Destruction] step 2 and the surviving fields it names (read record step 4.4), the only route left once Event Log's data field is unreadable; Actor Identity Invariants 1 and 9 (without which the record would not still be there to read), 6 (self-containment) and 7 (verification consistency under fixed registry state); Tamper Evidence Invariants 4 (verification self-containment given the originating records) and 7 (verification consistency under a fixed record set); Invariant 1 through 3 above for the completeness of what is joined.

- **Invariant 7 — Verification asymmetry preserved.**
  ```
  Invariant 7.1: [Verify Record] MUST require the original record set re-presented.
  Invariant 7.2: [Verify Record] MUST NOT require the actor's credential beyond the registry's public material.
  Invariant 7.3: The app MUST NOT pass a record set the app read from the audit log to Tamper Evidence's Verify.
  ```
  *Rests on:* [Verify Record] steps 3 and 5; [Read Record] step 4, which supplies the covering range (read record step 4.3); Primitive policy 25 through 28, which fix both shapes; Tamper Evidence Invariants 3 (record-set binding) and 4; Actor Identity Invariant 6.

- **Invariant 8 — Honest representation of destruction (at quiescence).**
  ```
  Invariant 8.1: WHEN quiescence EXISTS:
      Invariant 8.1a: EVERY event the app recorded whose record action is quiescent and whose cascade is quiescent or absent MUST stand in EXACTLY ONE OF retained, lawfully destroyed, held.
  Invariant 8.2: A retained event MUST carry a retention record in retained.
  Invariant 8.2a: A held event MUST carry a retention record in purged and a hold.
  Invariant 8.2b: [Read Record] and [Verify Record] MUST answer a held event as a purged event.
  Invariant 8.4: [Verify Record] MUST NOT read purged off the absence of content.
  Invariant 8.5: The app MUST reserve not-known for an event id no constituent has heard of.
  ```
  Term event standing: retained | lawfully destroyed | held — held is a purged retention whose cascade a hold has left open; its content is readable unless a delegation destroyed it and the outcome was not recorded (Defensible Retention, Term cascade-failure(step-3)).

  *Rests on:* [Record Destruction] steps 1 and 2, Defensible Retention's purge event steps 0 and 4 and [Verify Record] steps 1–2; [Read Record] step 5 and [Verify Record] step 2 for the compensation-window reading (read record step 5.1, verify record step 2.3); the compensation-window state, which record action's one transaction leaves to a deployment fault alone (Invariant 2.1); the liveness arm, for a cascade, on the erasure mechanism reporting destroyed inside the sweep's closure window (Defensible Retention erasure mechanism 10); Retention Window Invariants 1 (membership exclusivity), 3 (terminal absorption) and 10 (retention record durability); Tamper Evidence Invariant 1; Invariant 2 above for the window it is conditioned on and Invariant 4 and Defensible Retention Invariant 11 for the coordination that produces the surviving records.

Attribution coverage and retention coverage together give the complete-record property; integrity coverage modulo unsealed tail names the cadence trade-off honestly; the destruction record, and Defensible Retention's cascade coordination on purge, prevent dangling state across the four constituents' records without pretending to a destruction surface two constituents forbid; honest representation of destruction is what distinguishes a *complete* audit trail from a *suspicious* one.

#### Conformance checks

A derived implementation of Audit Trail is acceptable — in the regulator-acceptance sense — when the checks below are provable to an external auditor given the app's emergent state plus the four constituent records. The first list is what the app's own records answer; the second is what arises around the app and needs evidence the app does not hold.

```
Check 1.1: An auditor MUST obtain, from one [Read Record] call on any event id, the joined audit record of what, who, integrity and retention.
Check 1.2: An auditor MUST confirm that not-known is returned only for an event id no constituent knows.
Check 1.3: An auditor MUST confirm that an invalid-request refusal of [Record Action] carries the refusal's step and that the step names the state the refusal left.
Check 2.1: An auditor MUST verify all eight app invariants over the record set.
Check 3.1: An auditor MUST verify all seven Event Log invariants over the audit log instance.
Check 3.3: An auditor MUST verify Actor Identity's and Tamper Evidence's Generation-acceptance bars over the respective instances for EVERY event whose retention state DOES NOT EQUAL purged, and Retention Window's over the Retention Window instance for EVERY event, reading a bar clause that needs a re-presented record set as discharged for a live member of a partly-purged seal (Invariant 5.4).
Check 4.1: An auditor MUST bound the forensic window of any detected tampering by the latest verified seal and the first failed seal, with the seal stamps.
Check 4.2: An auditor MUST walk EVERY entry in the seal records.
Check 4.3: An auditor MUST step over a seal answering unverifiable carrying partially-purged-coverage to the nearest presentable seal.
Check 4.4: An auditor MUST read the mechanism's chaining posture from the deployment's declaration.
Check 5.10: An auditor MUST confirm the live members of a partly-purged seal answer unverifiable carrying partially-purged-coverage.
Check 5.11: An auditor MUST read an instance answering verified for a live member of a partly-purged seal as composing Seal Lifecycle, audited against that pattern's bar.
Check 5.12: IF no retention record EXISTS for an event AND content readable EQUALS yes for the event's data THEN an auditor MUST confirm the event carries the retention status `unresolved (compensation window)` (read record step 5.1, 5.2).
Check 6.1: An auditor MUST confirm that verification could not be performed surfaces as unverifiable carrying a reason and never as failed-verification carrying a reason, for attestation-registry-unavailable, seal-mechanism-verification-unavailable and partially-purged-coverage.
Check 8.1: An auditor MUST identify the composing patterns active in the deployment and the patterns' configuration.
Check 8.2: An auditor MUST NOT run Check 1 through 6 BEFORE identifying Reverse Index, Legal Hold, Deletion Record composed for seal disposal, and Seal Lifecycle.
```

Term seal stamps: sealing instant, and anchoring instant where the mechanism anchors.

#### External checks

```
External check 2: An auditor MUST clear from external evidence that the actor registry retained the registry's historical public material across key rotation.
External check 3: An auditor MUST clear from external evidence that the seal mechanism is cryptographically sound for EVERY seal's audit horizon.
External check 4: An auditor MUST clear from external evidence that the mechanism's seal-time rendering agrees with the verify-time presentation.
External check 6: An auditor MUST clear from external evidence that the configured retention policy was the correct one for the record class.
External check 8: An auditor MUST clear from the deployment's own matching logic that record set match judges the presented record set against the reference the seal committed to.
External check 10: An auditor MUST clear from the deployment's own lock that the sealing lock is a lease held under a fresh holder value, and that the sealing lock is shared by every process serving the instance, is a lease of seal completion bound plus the time resolution (Term need guard, Term seal holder, Per-act critical section 1e).
External check 11: An auditor MUST clear from the deployment's own lock that the per-act critical section is shared by every process serving the instance, keyed by the act's id namespaced by the act's kind, and held under a holder value minted fresh for each attempt, a cascade's section being the lease Defensible Retention's External check 17 clears (Per-act critical section 1, 1a, 1b, 1c).
External check 13: An auditor MUST clear from the deployment's own reports that every dependency outage a run saw is reported as a standing condition and reported clear on the first run that saw the dependency answer, and that the call pause bound is not exceeded by the worst call the clients make (Reconciliation 17, 28; call pause bound 1).
External check 14: An auditor MUST clear from the deployment's own read path that content readable answers no for content the erasure mechanism destroyed and for no other content (Capability requirement 8, Defensible Retention erasure mechanism 6c).
External check 15: An auditor MUST clear from the deployment's own record which mechanism cut EVERY seal in the seal records (Capability requirement 10a).
External check 17: An auditor MUST clear from the deployment's own wiring that EVERY one of the four constituent instances Composes 1 through 4 name is dedicated to this app, and that the wired Retention Window instance's purge is the state transition alone (Composes 4a, Capability requirement 9).
External check 18: An auditor MUST clear from the deployment's own alerting surface that EVERY alert a rule of this app obliges, a compliance alert and a deployment fault alike, is surfaced there (Capability requirement 12).
External check 19: An auditor MUST clear from the deployment's own record the instants from which and until which EVERY reconciliation operator held the role (reconciliation operator 3).
```

Term external evidence: evidence outside the records — the mechanism's documentation and configuration, the registry's retention policy, cryptographic review, time-service logs, the deployment's regulations.

#### Generator's contract

```
Generator's contract 1: An implementation derived from this app MUST produce records and actions that clear Check 1 through 8.
Generator's contract 2: An implementation derived from this app MUST make External check 2 through 6 and External check 8 through 18 answerable to an auditor, naming the external evidence each needs.
```

#### Non-goals

```
Non-goal 1: The app MUST specify one instance.
Non-goal 2: The app MUST NOT provide a path for a pre-attestation legacy event.
Non-goal 3: A Legacy Import pattern MUST NOT write into the audit log around [Record Action].
Non-goal 4: A Legacy Import pattern MUST take EXACTLY ONE OF attesting each imported record under a declared import identity through [Record Action], keeping separate records with no attestation that the auditor reads as history with no actor.
Non-goal 5: The app MUST NOT invalidate a recorded attestation.
Non-goal 6: The app MUST NOT adjudicate an erasure request against a retention obligation.
Non-goal 7: The app MUST NOT declare who stores the seal records, a seal's retention being retention policy 5's alone.
Non-goal 8: The app MUST NOT rotate a seal onto a new mechanism.
Non-goal 9: seal mechanism MUST govern seals cut from the time of setting on.
Non-goal 10: [Verify Record] MUST answer an event the same in EVERY storage tier.
Non-goal 11: The app MUST NOT place a retention on, or destroy, an attestation that has no event.
Non-goal 14: The app MUST NOT bound the seal records the read of sealed through enumerates; the deployment bounds the seal records by rotating the audit instance (Non-goal 1).
```

No orphan attestation arises: an attestation commits only with its event, in record action's one transaction (record action step 7.10), so no attestation stands with no log entry to cascade through, and the lifetime the Summary claims is the lifetime of every attestation as of every event. An orphan the composition's earlier partial-state rules left, in a deployment that ran them, stays for the life of the attestation records (Actor Identity Invariant 9), and Non-goal 11 keeps it out of a retention.

NOTE: the owners — the deployment and an Audit Federation pattern *(forthcoming)* (Non-goal 1); Compromise Disclosure *(forthcoming)* (Non-goal 5); Erasure Coordination *(forthcoming)* (Non-goal 6); Storage Tier *(forthcoming)* (Non-goal 10); a Failed-Attempt Log *(forthcoming)* (Failed attribution 1, Failed attribution 2).

#### Failed attribution attempts

```
Failed attribution 1: The app MUST NOT record a [Record Action] rejected at step 1.
Failed attribution 2: The app MUST NOT record a [Record Action] rejected at step 2.
```

Where the app breaks down: when the four constituent records share an adversary with write access to all of them and external anchoring is absent; when the host cannot supply a stable, reproducibly-addressable record set at verify time; when the retention policy and the integrity-coverage cadence are mismatched — events purged before their covering seal is verified against them; when the actor registry's historical public material is not retained and old attestations begin failing under a new key.

#### Concurrency

The sealing lock is the app's guard need (the section titled Bonds, Term need guard); beside it, one rule that forbids a lock.

```
Concurrency 10: [Read Record] and [Verify Record] MUST NOT take a serialization lock.
```

#### Clock source for cadence and purge

```
Clock source 1: The app MUST NOT read now other than for the seal cadence timer.
```

Term invocation: a [Record Action] or a [Record Destruction] between the invocation's first write and the invocation's return.

#### Cross-store consistency under failure

The Execution Contract owns it, cited and not restated: an action's writes commit together (Execution Contract Database 1), a committed write is kept across a restart and is never rolled back (Execution Contract Database 3 and 4), a write that must be undone after another fails is undone by a compensating pattern and not by the flow (the section titled Boundary rules in [`execution-contract.md`](../../execution-contract.md)), and the implementation supplies the mechanism.

#### Durability across crashes

The app keeps no element, so a crash loses nothing of its own: a committed write is kept across a restart (Execution Contract Database 3), and a refused [Record Action] leaves nothing behind to be lost (record action step 7.10).

#### Verification of the unsealed tail

```
Unsealed tail 1: The deployment MUST monitor the depth and age of the unsealed tail and of the journal stream past journal sealed through against seal cadence.
Unsealed tail 2: The deployment MUST read a [Mechanism Failure] with a preconditions reason as a standing defect of configuration.
Unsealed tail 3: The deployment MUST read a [Seal Now] invalid-request as a standing defect.
```

#### Composing patterns

NOTE: composing patterns — [Actor Suspension](../../compositions/actor-suspension.md), [Capability-Backed Sharing](../../compositions/capability-backed-sharing.md), [Chain of Custody](../../compositions/chain-of-custody.md), [Customer Onboarding](../../compositions/customer-onboarding.md), [Defensible Retention](../../compositions/defensible-retention.md), [Execute Gated Workflow](../../compositions/execute-gated-workflow.md), [External Onboarding](../../compositions/external-onboarding.md), [Immutable Ledger with Selective Disclosure](../../compositions/immutable-ledger.md), [Login](../../compositions/login.md), [Multi-Party Approval](../../compositions/multi-party-approval.md), [Privileged Access Provisioning](../../compositions/privileged-access-provisioning.md), [Propagate Consent Revocation Downstream](../../compositions/propagate-consent-revocation-downstream.md), [Recoverable Invocation](../../compositions/recoverable-invocation.md), [Verified Repair](../../compositions/verified-repair.md).

#### Vocabulary

The words the app uses, in GRACE lang's categories. Backticked rather than declared, because they are reasons or qualifiers under inherited tokens: `unsealed` and purged under failed-verification, partially-purged-coverage under unverifiable, and the reserved references `audit.compensation` and `audit.reconciliation`; the verify outcome, unverifiable and the compensation-window qualifier are the shared vocabulary's, cited and not redeclared. The app keeps no element of its own.

Term actors: the app; the deployment; the host; the implementation; the instance; the invocation; a [Record Action] step (also: the step); a cadence firing; the sweep (also: a run of the sweep, the run), Defensible Retention's re-drive leg (also: the leg); the reconciliation path; the holder; a reader; a writer; a caller; the verifier; an auditor; an action of this app; an id-addressed action; a read path; a policy selector; a regulated deployment; an implementation derived from this app; a Legacy Import pattern; the next run; the next cadence firing; a constituent — Event Log, Actor Identity, Retention Window, Tamper Evidence, Owed Record, Sweep, Durable Intent, Condition Register, Deletion Record, Lease — and the audit log, the journal instance, the attestation records, the retention records, the seal records, the owed records and the deletion records; the invocation journal; an element; a coverage range; a seal; an attestation; an event; a retention record; the destruction record; a finding; an entry.

Term composing patterns: (named, never constituents) Deletion Record for seal disposal (Boundary two 2), apart from the constituent instance Composes 4b names, Seal Lifecycle, Reverse Index, Legal Hold, Defensible Retention, Legacy Import, Policy Reconciliation, Mechanism Registry, Storage Tier, Trusted Timestamping, Compromise Disclosure, Erasure Coordination, Failed-Attempt Log, Schema Evolution, Audit Federation, External Anchoring.

Term records: audit event — an Event Log event the app appends, its data field the action's data, carrying event id, sequence number, attestation id and data field; attestation — a record of the app's Actor Identity instance, carrying attestation id, action reference and actor reference; retention record — a record of the app's Retention Window instance, carrying event id and retention status; seal — an evidence record of the audit seal, carrying record set reference, sealing instant and anchoring instant; journal seal record — an evidence record of the journal seal, carrying record set reference, sealing instant and anchoring instant; destruction record — the event's deletion record, carrying destroyed pattern and destroyed id; owed record — a record of the app's Owed Record instance, carrying owing pattern, owed id, cause id, recording instant, due-by instant and status; owed closing — the record a sweep run writes in the journal for an owed intent, carrying owed id; intent — the intent record of a re-drive of Defensible Retention's cascade, a Durable Intent invocation, carrying invocation id, kind, act key and intent data; sighting — a record of the app's Condition Register instance, carrying condition, subject, run id and seen instant; standing record — a record of the app's Condition Register instance, carrying standing id, condition, scope, first seen and last seen; Audit Record — the one structure [Read Record] answers for one event, carrying the event, its attestation, its retention and its seal coverage.

Term record verbs: discharge, open, serve, call, read, delete, evaluate, write, dispose, seal, expose, alert, surface, retry, sit, consult, treat, claim, modify, remove, populate, classify, take, re-key, resolve, ask, key, overlap, carry, flag, record, address, land, close, compute, keep, filter, cover, set, place, hold, retain, select, declare, pass, inspect, log, wire, rewrite, leave, report, name, evidence, measure, run, govern, provision, decide, hand, apply, size, widen, exclude, supply, release, skip, block, issue, implement, re-read, start, contain, validate, normalize, compare, consume, store, count, yield, present, canonicalize, return, adopt, guess, fall, depend, defer, invoke, advance, re-seal, change, produce, verify, assemble, fabricate, ride, fold, promote, route, proceed, locate, map, re-derive, share, reject, re-offer, re-drive, invent, resume, add, destroy, repair, remain, conclude, grow, suspend, stay, append, match, exist, condition, reconcile, commit, bound, answer, fetch, reserve, stand, obtain, confirm, enumerate, build, fail, walk, step, discard, regenerate, expect, identify, clear, specify, provide, invalidate, adjudicate, rotate, serialize, require, own, monitor, examine, test, delegate, compose, reference, raise, make, encode, judge, wait, include, namespace, bind, end, re-declare, re-run, go, re-issue, recompute, re-resolve, restart, shred.

Term cited: append, read, read event, event id, sequence number, recording instant, data, next sequence number, supplied stream, invalid-stream, invalid-query, invalid-payload, storage-failure, appended, events: Event Log. attest, verify, read attestation, attestation id, action reference, actor reference, attestation instant, proof, invalid-credential, invalid-request, not-known, registry-unavailable, mechanism-unavailable: Actor Identity. place_under_retention, purge, purge eligible, retention id, policy reference, record reference, retention state, retention deadline, purge deadline, purge instant, retention-period-not-elapsed, not-retained, invalid-policy, policy-not-found, registry-unavailable, invalid-request, not-known, retention period, time resolution: Retention Window. seal, verify, evidence id, record set reference, record set match, mechanism credential, sealing instant, anchoring instant, `mechanism-failure(reason)`, mechanism-verification-unavailable, seal-record-set-mismatch, seal-proof-invalid: Tamper Evidence. record_destruction, read_deletion_record, deletion record, destroyed id, destroyed pattern, authority kind, authority reference, actor reference, key value, key word, retention-purge, recorded, duplicate: Deletion Record. discharge, flag, owed record, owing pattern, cause id, due-by window, due-by instant, fulfilment id, status, open, flagged, discharged: Owed Record. owed intent, owed closing, late owed intents, act probe, service identity, bindings table, sweep cadence, closure window, horizon edge, run id: Sweep. intent: Durable Intent. sighting, standing condition, condition, subject, scope: Condition Register. take, remaining, release: Lease. follow-up, bond instance, atom instance, guard: Bonds. owed id, invocation journal, invocation id, act key, verify outcome, unverifiable, compensation-window: Shared vocabulary.

Term value sets: seal cadence = per-event | interval-based | on-demand. unsealed tail mode = strict | lenient. mechanism class = unkeyed | keyed | anchored. coverage status = covered | unsealed tail | records-purged | partially purged. subject = attestation | event. recording-failure step = step-2 | step-3 | step-4. seal position = before-seal | seal-no-answer. destruction-failure step = step-1 | step-2. invalid-request step = step-1 | step-2 | step-3 | step-4. lease = live | expired. retention status on the audit record = the retention record's state | unresolved (compensation window). attribution on the audit record = the surviving fields. reserved references = audit.compensation | audit.reconciliation. conditions = beyond horizon | dependency outage. event standing = retained | lawfully destroyed | held.

Term bounds: call pause bound, record action completion bound, purge completion bound, seal completion bound, payload cap, reference length cap, slice cap, attestation id width.

Term cadences: seal cadence.

Term qualifiers: migrated — rewritten in GRACE lang v0.35 (2026-09-11).

Term terms: (each declared where it is used) audit log, journal instance, audit seal, journal seal, journal stream, audit stream, attestation records, retention records, seal records, journal seal records, journal sealing lock, journal sealing lock key, journal slice, journal slice read, journal tail position, journal slice reference, journal seal coverage, journal sealed through, journal covering seal, original journal payload, journal slice first, journal member position, presented journal member, stored journal record, journal member mismatch, journal standing finding, owed records, surviving fields, open-upper-bound read, live event, purged, purged events, covering seal, sealed through, unsealed tail, resolved policy, time arm, forensic window, audit horizon, chained mechanism, verify-time presentation, mechanism class, independently trusted substrate, standing false negative, `Event Log's data field`, serialized envelope, reference headroom, largest intended data, `act's kind`, lease, holder, pre-check, full constructed payload, reserved namespace, reconciliation path, subject-kind discriminator, non-storage refusal, slice, slice read, tail position, seal position, audit record, coverage status, pair, partly-purged coverage, slice first, member position, presented member, stored event, member mismatch, quiescence, `recorded through [Record Action]`, app-built query, reconciled policy, held critical section, truth-bearing write, `who / what / when`, seal disposal, re-sealing, dependency outage, compliance alert, event standing, seal stamps, invocation, malformed reference, standing finding, external evidence, sealing lock, sealing lock key, seal holder, no answer, call pause bound, completion bound, content readable, unreadable, deletion records, step-2 failure, conditions, content lost, recording failure, nothing to seal, mechanism failure, destruction failure; the seam-injected reading (Clock source 1; Execution Contract Logic confinement 11).

Term recording failure: recording-failure — the app's rejection for a database that refused the write, a registry a constituent reads at its seam that could not be read, or a call that gave no answer, a placement's excepted (record action step 4.9): from [Record Action] carrying the step, nothing committed; from [Seal Now] or [Seal Journal] carrying its seal position (Term seal position, seal now 29, seal journal 16), not its cause, when the seal records would not persist a computed proof, when the sealing lock is not taken or its lease expires before the seal call has answered, or when the seal call or a call it issues before it gives no answer (seal now 20, 28, 30). The surface that failed is a database, a registry or a lease, not a mechanism.

Term nothing to seal: nothing-to-seal — [Nothing To Seal], the app's rejection from [Seal Now] when the unsealed tail is empty, and from [Seal Journal] when the journal slice read returns no event.

Term mechanism failure: mechanism-failure — [Mechanism Failure], the app's rejection from [Seal Now] or [Seal Journal] when the mechanism could not compute a proof, carrying Tamper Evidence's reason unchanged: a transient outage or a standing preconditions failure, told apart by the reason; not a malformed request (invalid-request) and not a database refusal ([Recording Failure]). No evidence is written and sealed through does not move.

Term destruction failure: destruction-failure — [Destruction Failure], the app's rejection from [Record Destruction] when a database refused the write, a call gave no answer or the pair cannot be read, carrying the step: step-1, the retention's purge; step-2, Deletion Record's record or the pair the deletion record carries. Under each the retention stands as found, a step-2 call that landed without an answer excepted (Execution Contract Read 4, Execution Contract Error model 1).

[Record Action]: #record-action-contract
[Seal Now]: #seal-now-contract
[Seal Journal]: #seal-journal-contract
[Read Record]: #read-record-contract
[Read Events]: #read-events-contract
[Verify Record]: #verify-record-contract
[Verify Journal Record]: #verify-journal-record-contract
[Record Destruction]: #record-destruction-contract
[Audit Record]: #read-record-contract
[Recording Failure]: #vocabulary
[Nothing To Seal]: #vocabulary
[Mechanism Failure]: #vocabulary
[Destruction Failure]: #vocabulary

## Glue

None. The composition counted none either: what it kept beside its constituents moved into the atoms the dissolve units named, and what was left is the app's own lines above.

## Actions

The app's programming interface. Every action is called with no session and is gated by no permission check: the deployment decides who may call it, and read record carries no permissions layer (read record 3). The Inputs column names each action's inputs, by name, in the order the call carries them; `none` names no input. A row names the atoms' actions in the order the action calls them; each action's steps above own its answers and its refusals.

| Action | Inputs | Atoms' actions it calls |
|---|---|---|
| record action | action reference, actor reference, credential, data | Actor Identity's Attest of the action reference, the actor reference and the credential (step 2); the audit log's Append of the full constructed payload, the attestation id Attest answers inside it (step 3); Retention Window's Place Under Retention follows the Append, of the event id the Append answers as the record reference and the resolved policy as the policy reference, which the app supplies (Bonds Follow-up 1, Follow-up 2, Follow-up 8; step 4); the three in one transaction; under per-event cadence, [Seal Now] once they commit (step 6) |
| seal now | none | Lease's Take of the sealing lock key; Tamper Evidence's Read of every evidence, for sealed through; the audit log's Read of the slice; Tamper Evidence's Seal of the slice reference and the mechanism credential; Lease's Remaining before each write; Lease's Release on return (seal now 1 through 31) |
| seal journal | none | Lease's Take of the journal sealing lock key; the journal seal's Read of every evidence, for journal sealed through; the journal instance's Read of the journal slice; the journal seal's Seal of the journal slice reference and the mechanism credential; Lease's Remaining before each write; Lease's Release on return (seal journal 1 through 20) |
| read events | read range | the audit log's Read of the range, passed through unchanged (Action wiring 1 through 6) |
| read record | event id | Retention Window's Read of the event id as the record reference; the audit log's Read Event; Deletion Record's Read Deletion Record of the event id; Actor Identity's Read Attestation of the attestation id; Tamper Evidence's Read, for the covering seal; the audit log's Read of that seal's range and Deletion Record's Read Deletion Record of each event the range read returns, for the seal's purged events (read record step 1 through 5) |
| verify record | event id, original event payload | Retention Window's Read of the event id as the record reference; the audit log's Read Event; Actor Identity's Verify of the attestation id; Tamper Evidence's Read, for the covering seal; the audit log's Read of that seal's range and Deletion Record's Read Deletion Record of each event the range read returns, for the seal's purged events; Tamper Evidence's Verify of the evidence id and the original event payload; Retention Window's Read again before a failed-verification or an unverifiable returns (verify record step 1 through 7, verify record 5) |
| verify journal record | event id, original journal payload | the journal instance's Read Event of the event id; the journal seal's Read, for the journal covering seal; the journal seal's Verify of the evidence id and the original journal payload (verify journal record step 1 through 4) |
| record destruction | event id | Retention Window's Read and the audit log's Read Event; Retention Window's Purge of the event's retention (step 1); Deletion Record's Read Deletion Record of the event id; Deletion Record's Record Destruction of the event id, the retention id, the destroyed pattern `event-log`, the authority kind retention-purge, reconciliation operator and the attestation id (step 2); the two in one transaction (Action wiring 7 through 24, Invariant 4.2) |

Three legs run on a starter and on no caller's call (Execution Contract Scheduled leg 1): the sealing leg, which runs [Seal Now] and [Seal Journal] on the seal cadence, both in one firing (seal cadence 4, 4a, 6 and 6a); the sweep's runs, which close Defensible Retention's overdue cascade obligations (Sweep's Reconcile; Defensible Retention Re-drive 7) and report what they see to Condition Register (Reconciliation 15, 17, 28); and Defensible Retention's re-drive leg, once per run of the sweep (Defensible Retention Re-drive 1). [Read Record], [Verify Record] and [Verify Journal Record] change no record. What undoes a write: nothing; record action and record destruction leave records that are final, an attestation, an event and a deletion record each kept for good (Actor Identity Invariant 9, Event Log Invariant 1, Deletion Record Invariant 1), a seal is never replaced (Boundary two 1), and a purge is irreversible (Retention Window Invariant 3), so no undo is owed (Execution Contract Undo 4).

## Status

`doing` — see the Ledger. Made by the unit `audit trail: the residue` (2026-12-09; Scott's answers of 2026-12-09 1:39 PM Central, "yes to all", to the report of the step before the draft), the sixth and last step of the dissolve plan (Scott's design review of 2026-12-06): the composition [Audit Trail](../../compositions/audit-trail.md) as it stood at 69e79218, every rule still standing on it moved here under its own label, record action made one transaction (Attest, then Append in the app's flow, then Place Under Retention as Append's follow-up), its partial-state rules and the reconciliation that served them retired, and the verify outcome words moved to the shared vocabulary. The rules that failed the grammar's pretest were reworded as they moved, each keeping its meaning. Final Critique 1 (2026-12-10), a full round of three readers, frozen at 39291ae4: four foundational cured (a placement that gives no answer answers state-unavailable, as Bonds Follow-up 10 obliges; the audit log's one stream is named; Attest's mechanism-unavailable is passed through and named on record action's refuses line; a record destruction repeated on a destroyed event reads the attestation id from the destruction record), with refining cures, the page `doing` and its next round a delta round. Final Critique 2 (2026-12-10), a delta round of three readers, frozen at f333f9da: one foundational by the blind second triage, the credential check of the journal's attested appends, whose cure is on Durable Intent's page, and refining cures here (the journal stream is supplied and named, and the cells and terms the round pressed are stated); the page stays `doing`.

status: doing
formal: none of its own; the composition's models stay in library/compositions/models and are not redrawn while new modelling is paused (budget.toml formal_new_models = false); model redraw deferred to Rocq: audit-trail-record.tla, record action step 7.11, 7.15 and 7.16, retired (record action is one transaction; Execution Contract Database 1, Bonds Follow-up 5); model redraw deferred to Rocq: audit-trail.als, record action step 7.10, reworded to every step, and record action step 7.11, retired; model redraw deferred to Rocq: audit-trail.als, the compensating placement, Reconciliation 19 through 23, retired; model redraw deferred to Rocq: audit-trail.als, verify record 1 through 4, the compensation-window qualifier, now cited from the shared vocabulary; model redraw deferred to Rocq: audit-trail.als, Composes 4d, seal journal 1 through 20, verify journal record step 1.1 through 4.1 and Invariant 3.3 (the journal seal), 2026-12-10
last gate: 2026-12-12 — Final Critique 5, a full round, frozen at c6d71867 — foundational count 7, not clean
foundational: 2026-12-12 — Final Critique 5 — verify record step 3.6 stopped steps 4, 5 and 6 after any failed-verification while step 3.3 routes registry-unavailable to step 6, so one build stopped with failed-verification and another reached unverifiable, which Check 6.1 requires
foundational: 2026-12-12 — Final Critique 5 — Instance start 23 held purge completion bound above twice seal completion bound where no cascade runs and purge completion bound 4 fixes it at the longest Record Destruction, so no value obeyed both and the instance could never start
foundational: 2026-12-12 — Final Critique 5 — no rule kept a holder value to the holder its take names, which Lease Term holder and Composition note 5a oblige of the composing pattern, so a value that left its take let a stranger release the sealing lock mid-seal
foundational: 2026-12-12 — Final Critique 5 — Primitive policy 16 forbade the app any reading inside a caller's data while Primitive policy 17 let a policy selector inspect it, so one build served content-derived retention and another could not
foundational: 2026-12-12 — Final Critique 5 — Term no answer gave no bound to the read that locates a covering seal, the read of its range, the journal covering seal's read or the starter's count of the events arm, so one build answered no answer at the call pause bound and another waited
foundational: 2026-12-12 — Final Critique 5 — slice cap 0 was a count no start rule refused though it makes every [Seal Now] answer Nothing To Seal, so one build started and another refused
foundational: 2026-12-12 — Final Critique 5 — unsealed tail mode 1 allowed lenient only over a standing false negative measured on an undefined coarse interval, so one build read any interval cadence as qualifying and another stayed strict
retired labels: 31, listed in [the history](index.hist.md), beside the composition's 417, which stay reserved

NOTE: End of Audit Trail as an app.
