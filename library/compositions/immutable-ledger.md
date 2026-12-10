---
title: Immutable Ledger with Selective Disclosure
id: 6
audience: common
nav_order: 19
---

# Immutable Ledger with Selective Disclosure

<details markdown="block">
<summary>Table of contents</summary>
1. TOC
{:toc}
</details>

**Frozen** (2026-11-29): this pattern takes no more review rounds and dissolves into atoms and bonds after 1.0.0; where an atom's page differs, the atom is right.

## Summary

Immutable Ledger with Selective Disclosure is a regulated composition (a spec that wires two or more atoms — freestanding, self-contained pattern specs — together) that solves a problem no single atom solves alone: keeping a tamper-evident, attributed, append-only ledger *and* being able to hand a regulator, counterparty, or data subject a verifiable slice of it — proving that slice is genuine and was part of the ledger, recording that the disclosure happened and under what authority, and revealing nothing about the rest. It wires three constituents: Recoverable Invocation (the protocol its accounting write follows — intent, act, outcome, and a sweep that finishes the accounting an invocation leaves open), the Audit Trail substrate (the immutable, attributed, tamper-evident, retention-governed ledger, assembled from Event Log, Actor Identity, Tamper Evidence, and Retention Window) and Selective Disclosure (the durable, append-only accounting of every disclosure — recipient, scope, authority, time).

The composition's two defining emergent guarantees are **disclosure-accountability binding bijection** — every [Disclose Subset] writes exactly one Selective Disclosure record *and* exactly one Audit Trail ledger event recording that the disclosure happened — preceded by an intent event that records the attempt and is where the discloser's credential is checked — three writes, intent then accounting record then outcome, and where the audit trail refuses the outcome, Recoverable Invocation's sweep lands it or escalates it with a record — so the act of disclosing is itself an immutable, attributed, sealed ledger entry and no disclosure ever lacks its ledger proof silently or permanently — and **verifiable partial disclosure** — any disclosed subset can be independently verified by its recipient as authentic and derived from the ledger, while the undisclosed remainder stays undisclosed and its integrity uncompromised. The first is a structural binding between the ledger and the accounting records; the second is a behavioral obligation on the ledger's tamper-evidence, realized (not defined) by mechanisms such as Merkle inclusion proofs (a path of sibling hashes from one entry to a hash tree's root), cryptographic accumulators (a constant-size commitment with a per-member witness), or signed disclosure packages.

This composition's most common uses are broker-dealer transaction records under SEC (the US Securities and Exchange Commission) Rule 17a-4, accounting-of-disclosures under HIPAA (the US Health Insurance Portability and Accountability Act) section 164.528, regulatory submissions under 21 CFR (the US Code of Federal Regulations) Part 11, and data-subject disclosure accounting under GDPR (the EU General Data Protection Regulation) Article 15. Any system that must keep an immutable, attributed ledger and prove a *subset* of it to an outside party — without exposing the rest and without being able to deny that the disclosure occurred — is a candidate for this composition.

---

## Intent

Every domain that keeps a record of consequential activity faces the same paired requirement. First, the record must be a **trustworthy ledger**: append-only and totally ordered (no entry inserted out of sequence or quietly back-dated), attributed (every entry tied to a verified actor), tamper-evident (any after-the-fact rewrite provable), and retention-governed (kept for its regulatory lifetime, lawfully destroyable with a defensible record). Second, the record must be **selectively shareable with accountability**: a regulator, counterparty, auditor, or data subject is shown a *subset* of the ledger — a single trade, one patient's billing disclosures, the records pertaining to one matter — and that act of sharing must itself be recorded (to whom, what scope, under what authority, when), while the disclosed subset can be independently verified as genuine and the undisclosed remainder is neither revealed nor weakened.

No single atom satisfies both. The Audit Trail substrate supplies the first: it is the immutable, attributed, tamper-evident, retention-governed ledger, assembled from Event Log (append-only total order), Actor Identity (attribution), Tamper Evidence (sealing), and Retention Window (lifetime). Selective Disclosure supplies the accountability half of the second: a durable, append-only record of every disclosure — recipient, scope, authority, timestamp. But neither provides the full surface until they are wired together. Audit Trail does not know what a *disclosure* is or that disclosing a subset of its own events is itself an auditable event. Selective Disclosure does not perform disclosures, does not seal anything, and — by its own Invariant 5 (no-disclosure-unrecorded) — cannot enforce from inside that every disclosure was in fact recorded; it names that as an integration obligation for a composing pattern to close. The wiring is this composition.

The cross-domain structural identity is the composition's thesis. Under SEC Rule 17a-4 a broker-dealer must keep transaction records in a non-rewritable, non-erasable form and produce them, or a defined subset, on demand for an examiner. Under HIPAA section 164.528 a covered entity must give an individual an accounting of disclosures of their protected health information — what was disclosed, to whom, when, and why — provable from its records. Under 21 CFR Part 11 an electronic record submitted to a regulator must be attributable, contemporaneous, and tamper-evident, with disclosures to the agency themselves recorded. Under GDPR Article 15 a data subject may demand to know what data was disclosed and to which recipients. The structural form is identical across all four: one immutable attributed ledger, and an accountable, independently verifiable mechanism for disclosing a subset of it. One grounded composition satisfies all four.

This is a composition, not a new primitive. The Audit Trail substrate (with its constituent atoms Event Log, Actor Identity, Retention Window, and Tamper Evidence, reached transitively) and Selective Disclosure are unchanged. The composition is the wiring that makes them coherent as a single immutable-ledger-with-accountable-disclosure surface. It introduces emergent actions — [Record Entry], [Disclose Subset], [Verify Disclosure], [Verify Ledger], and a read passthrough — that belong to no single constituent and exist only because the two are wired together. [Disclose Subset] in particular belongs to neither: Selective Disclosure records *that* a disclosure happened but does not seal a verifiable subset of a ledger; Audit Trail seals events but does not know a disclosure is occurring or that it must be accounted. The composition is the layer that answers: *was this subset genuinely part of the ledger, was its disclosure recorded and authorized, and did showing it compromise nothing else?*

What the composition is *not*: it is not a redaction or transmission engine (Selective Disclosure's boundary holds — the composition records and proves disclosure; it does not fetch, redact, or route the underlying payloads); it is not the authorization layer that decides *whether* a disclosure is permitted (that is Consent / Permissions, named as a composing peer); it is not the legal-hold suspension layer over the ledger's retention (Legal Hold / Defensible Retention); it is not an at-most-once append guarantee under retry (Idempotent Reservation / Duplicate Prevention, named as an optional enrichment); and it is not the clock-authority layer (inherited from Audit Trail). Each is named explicitly in Non-goals.

---

## Composes

- **[Audit Trail](./audit-trail.md)** — the regulated-audit substrate that *is* the immutable ledger: every entry, every disclosure intent and every disclosure outcome is an attributed, sealed, retention-governed Audit Trail event.
- **[Selective Disclosure](../atoms/selective-disclosure.idd)** — the disclosure-accountability surface: the durable, append-only record of every disclosure — recipient, scope, authority, instant.
- **[Durable Intent](../atoms/durable-intent.idd)** — the protocol [Disclose Subset] follows around its accounting write: an intent before it, an outcome after it, the act's critical section over both, and a sweep that closes what an invocation left open. Bound once, for the act kind, on an instance that writes to this composition's Audit Trail instance. The bindings are the disclosure binding below; this pattern restates none of the protocol. The protocol's bindings and the instance's start are [Recoverable Invocation](./recoverable-invocation.md)'s.
- **[Sweep](../atoms/sweep.idd)** — the clean-up run of the same protocol: it closes what an invocation left open, from what the adopter's database can say; this pattern restates none of it.
- **[Escalation](../atoms/escalation.idd)** — the operator's closing and the findings of the same protocol; this pattern restates none of it.

```
Composes 1: EXACTLY ONE Audit Trail instance MUST serve the composition.
Composes 2: EXACTLY ONE Selective Disclosure instance MUST serve the composition.
Composes 3: The composition MUST reach a transitive atom ONLY through the constituent that composes the atom.
Composes 4: The composition MUST NOT compose an instance of a transitive atom.
Composes 5: The composition MUST inherit a constituent's invariants PER Execution Contract Conformance 8.
Composes 6: The composition MUST NOT change a constituent's spec.
Composes 7: The composition MUST select the ledger events through the ledger enumeration.
Composes 8: The composition MUST read an event by id ONLY through the record read.
Composes 10: A deployment MUST NOT record an event under the ledger namespace outside the composition.
Composes 11: A deployment MUST NOT call the disclosure write of the composition's Selective Disclosure instance outside the composition.
Composes 12: EXACTLY ONE Durable Intent instance MUST serve the composition.
Composes 13: The Recoverable Invocation instance MUST write to the composition's Audit Trail instance.
Composes 14: The composition MUST bind the act kind PER the disclosure binding.
Composes 15: The composition MUST declare the minted key deviation for the act kind.
Composes 16: A deployment MUST record a transmission of a subject's data the composition does not perform on another Selective Disclosure instance (Selective Disclosure Capability requirement 6).
Composes 17: EXACTLY ONE Sweep instance MUST serve the composition.
Composes 18: EXACTLY ONE Escalation instance MUST serve the composition.
```

Term composition: this pattern's wiring of [Audit Trail](./audit-trail.md), [Selective Disclosure](../atoms/selective-disclosure.idd) and [Durable Intent](../atoms/durable-intent.idd), [Sweep](../atoms/sweep.idd) and [Escalation](../atoms/escalation.idd) — the entry, the disclosure, the two verifications, the reissue, the binding index and the reconciliation.

Term constituents: [Audit Trail](./audit-trail.md), [Selective Disclosure](../atoms/selective-disclosure.idd), [Durable Intent](../atoms/durable-intent.idd), [Sweep](../atoms/sweep.idd) and [Escalation](../atoms/escalation.idd).

Term transitive atoms: [Event Log](../atoms/event-log.idd), [Actor Identity](../atoms/actor-identity.idd), [Tamper Evidence](../atoms/tamper-evidence.idd) and [Retention Window](../atoms/retention-window.idd), reached through Audit Trail; and [Lease](../atoms/lease.idd), reached through Recoverable Invocation.

Term ledger enumeration: Event Log's read by sequence-number range, from one with an open upper bound, passed through Audit Trail unchanged, with every selection by action reference and payload field made in the composition's own code.

Term record read: Audit Trail's read_record on an event id.

Term audit write: Audit Trail's record_action.

Term verification: Audit Trail's verify_record on an event id and a verify-time presentation.

Term disclosure write: Selective Disclosure's record.

Term disclosure read: Selective Disclosure's read.

Term ledger namespace: the action references ledger.entry, ledger.disclosure.intended, ledger.disclosure.disclosed, ledger.disclosure.refused, ledger.disclosure.recovery_intended, ledger.disclosure.abandoned and ledger.disclosure.escalated on the composition's Audit Trail instance.

Term act kind: ledger.disclosure — the one act kind this composition binds on its Recoverable Invocation instance: a disclosure's accounting write.

Term disclosure binding: the act kind's bindings, each under the name Recoverable Invocation gives it. act key — the act key below. commit — the disclosure write, read through the commit partition. pairing datum — the disclosure instant. repeatable — yes. act probe — the disclosure probe. invocation completion bound — the disclosure completion bound. commit round trip and probe round trip — the deployment's disclosed bounds. journal — the composition's Audit Trail instance, with ledger.disclosure.intended, the one outcome ledger.disclosure.disclosed, and ledger.disclosure.refused. retention period — the ledger retention policy's. settling period — the deployment's settling period. service identity — the recovery identity. outcome envelope — the maximal envelope.

Term act key: a disclosure's subject reference, recipient, scope and authority, in that order. The disclosure id is minted by the commit and cannot key the act ahead of it, which is the minted key deviation (Recoverable Invocation Deviation 4). Two disclosures carrying all four alike are one key, and take the critical section in turn. A caller told act-in-flight finds the named invocation's closing by its id through the read passthrough's invocation query (Action wiring 72) before calling again: a call made once that invocation has closed is a second disclosure, the kind being repeatable. The key is serialized as five byte strings — subject reference, recipient, scope, authority type, authority reference — each behind a four-byte length, and that serialization's length is what Primitive policy 14 compares with the reference length cap.

Term commit partition: committed where the disclosure write answers a disclosure id; pre-commit where it answers invalid-request, unknown-authority-type or storage-failure, each of which Selective Disclosure states leaves the database as the call found it (Selective Disclosure Operation 14, Selective Disclosure Operation 16, Selective Disclosure Operation 17); unknown where it answers a code Selective Disclosure does not declare, AND where its reply has not arrived when the commit round trip has elapsed since the write's issue (Recoverable Invocation commit 6, commit 7).

Term disclosure probe: the disclosure read filtered by the act key's subject reference and recipient and by the intent's disclosure instant as a range of that one instant, kept in the composition's own code to the records carrying the act key's scope and authority — answering committed carrying ledger.disclosure.disclosed and the record's own fields where exactly one record matches, not-committed where none does, undecidable carrying the matching records' disclosure ids where more than one does, and unavailable where the read refuses or gives no answer. Every read of the database shows every record whose write has answered (Capability requirement 36).

Adjacent, **not** constituents: [Consent](../atoms/consent.idd) and [Permissions](../atoms/permissions.idd) (whether a disclosure is permitted); [Defensible Retention](./defensible-retention.md) (hold-blocks-purge over the ledger); [Idempotent Reservation](./idempotent-reservation.md) (at-most-once append); [Chain of Custody](./chain-of-custody.md) (custody of an artifact an entry references).

---

## Composition logic

### Composition state

```
Composition state 1: The composition MUST store the binding index.
Composition state 2: The composition MUST key the binding index by disclosure id.
Composition state 3: A binding MUST carry the outcome event id of the disclosure's outcome event.
Composition state 4: The composition MUST write a binding ONLY AFTER the disclosure's outcome event lands.
Composition state 5: The composition MUST NOT change a purged binding, the rebind of Composition state 19 excepted.
Composition state 6: The composition MUST classify a live binding as a derived index.
Composition state 7: The composition MUST rebuild the live bindings PER the binding rebuild.
Composition state 8: The composition MUST classify a purged binding as extraction-pending against Deletion Record.
Composition state 9: A rebuild MUST NOT remove a purged binding.
Composition state 11: An intent's disclosed entry ids MUST NOT EQUAL blank.
Composition state 12: The count of ledger entries one intent names MUST NOT EXCEED the disclosed entries cap.
Composition state 13: An intent MUST NOT name an event outside the ledger entries.
Composition state 14: The composition MUST NOT store a ledger entry outside Audit Trail.
Composition state 15: The composition MUST NOT duplicate a constituent's records.
Composition state 16: The composition MUST read a disclosure's disclosed set from the intent the disclosure's outcome event names.
Composition state 17: The composition MUST classify a write-ownership finding AND an alert of the composition as extraction-pending against Condition Register.
Composition state 18: The binding rebuild MUST bind a disclosure id to the live outcome event of the lowest sequence number carrying the disclosure id, a disclosure id a purged binding names excepted.
Composition state 19: IF a linked outcome event EXISTS for a disclosure id a purged binding names THEN the binding rebuild MUST bind the disclosure id to the linked outcome event.
Composition state 20: The binding rebuild MUST NOT bind a disclosure id a purged binding names to a live outcome event that is no linked outcome event.
```

Term disclosure id: the opaque id Selective Disclosure's record answers for a disclosure record, taken from the id injected at that atom's own seam — new to this composition at the commit.

Term binding index: the composition's map from a disclosure id to the outcome event that recorded the disclosure in the ledger — `disclosure_to_event` in an implementation.

Term binding: one disclosure id with its outcome event id.

Term ledger entry: a ledger.entry event.

Term ledger event: an Event Log event on the composition's Audit Trail instance carrying an action reference of the ledger namespace.

Term outcome event: a ledger.disclosure.disclosed record — carrying the disclosure id and the accounting record's other fields, and naming the disclosure's intent by intent event id as every record of the act kind but the intent does.

Term intent: the ledger.disclosure.intended record — written by the invocation open ahead of the accounting write, carrying the intent data.

Term disclosed set: the disclosed entry ids a disclosure's intent carries — the one place the set is recorded, reached from the outcome event through the intent event id.

Term live binding: a binding whose outcome event's payload the ledger horizon has not reached.

Term purged binding: a binding whose outcome event's payload the ledger horizon has destroyed and whose surviving attestation carries ledger.disclosure.disclosed as the action reference (Audit Trail read record step 4.4a).

Term linked outcome event: a live outcome event carrying a disclosure id a purged binding names whose own payload, read transitively from the closing records the ledger enumeration answers through live payloads alone, a hop whose payload the horizon destroyed ending the read, names the outcome event the purged binding names in supersedes (Durable Intent Which closing stands 2) — the only live outcome event a purged binding's disclosure id may be bound to; a live outcome event no surviving payload links to the purged binding's event is a duplicate that never revives the binding.

Term binding rebuild: the ledger enumeration kept to the outcome events, read as disclosure id against event id and bound by Composition state 18.

### Capability requirement

```
Capability requirement 1: A deployment MUST set the ledger retention policy on the Audit Trail instance.
Capability requirement 2: The composition MUST NOT pass a retention input to the audit write.
Capability requirement 3: A regulated deployment MUST set a ledger retention policy encoding the regime's minimum retention.
Capability requirement 4: A deployment MUST set the seal cadence on the Audit Trail instance.
Capability requirement 5: The composition MUST NOT override the seal cadence.
Capability requirement 18: A deployment MUST provision the recovery identity.
Capability requirement 21: A deployment MUST declare the partial disclosure capability.
Capability requirement 22: The wired Audit Trail instance MUST expose the ledger enumeration.
Capability requirement 23: The host MUST inject now AND the invocation id at the seam once per invocation.
Capability requirement 24: The composition MUST stamp a ledger entry's payload instant from the invocation's now.
Capability requirement 25: The host MUST inject the invocation's now into Selective Disclosure's seam.
Capability requirement 26: The host MUST inject the reconciliation's now at the reconciliation's own seam, once per run of the sweep, the now the sweep read for that run (Execution Contract Scheduled leg 2).
Capability requirement 27: A deployment MUST disclose the commit round trip, the probe round trip, the reconciliation run bound AND the settling period.
Capability requirement 28: The host MUST NOT inject an equal now into two invocations of one act key on any node of the instance.
Capability requirement 29: An operator MUST NOT leave an unsettled escalation whose intent's horizon edge PRECEDES now.
Capability requirement 30: A deployment MUST persist EVERY write-ownership finding for the ledger horizon.
Capability requirement 30a: A deployment MUST supply a finding surface whose write of a write-ownership finding answers the standing finding AND writes no second finding for the disclosure id where one stands.
Capability requirement 32: A reconciliation run MUST NOT EXCEED the reconciliation run bound.
Capability requirement 33: A deployment MAY set the ledger horizon ONLY IF the ledger horizon EXCEEDS the settled escalation reach AND EXCEEDS the examine reach.
NOTE: watch the horizon against the escalation (Capability requirement 33).
Capability requirement 34: A deployment MUST NOT disclose the entries to the disclosure's recipient BEFORE an outcome event carrying the disclosure id lands.
Capability requirement 36: The deployment MUST supply the database PER Execution Contract Database 1 through 4.
Capability requirement 37: IF the partial disclosure capability EQUALS true THEN the deployment MUST supply the ledger seal reference to the recipient (Invariant 2.1).
Capability requirement 38: The host MUST inject now at [Verify Ledger]'s seam, once per call, for the invocation read (Durable Intent read invocation 1).
Capability requirement 39: A deployment MAY set the disclosed entries cap ONLY IF an intent naming that many entry ids passes Durable Intent Primitive policy 12.
```

Term ledger retention policy: the policy reference configured on the composition's single Audit Trail instance, governing every ledger event — `ledger_retention_policy`.

Term ledger horizon: the ledger retention policy's retention period — a duration; a record's edge is its instant plus it. Audit Trail's Term audit horizon is another thing: the span through which a set of events is live.

Term escalation reach: `(((2 * sweep cadence) + (3 * reconciliation run bound)) + (clock allowance + Recoverable Invocation's journal write bound))` — two sweep cadences and three reconciliation runs, as Recoverable Invocation Instance start 4 counts a dead sweep run, with the clock allowance and the journal write bound.

Term settled escalation reach: `(escalation reach + settling period)` — the escalation reach with the settling period the deployment declares for an operator to settle an escalation the sweep landed at the reach, so the intent's horizon edge follows the last instant an operator may settle it (Capability requirement 29).

Term examine reach: `(((act kind's examine window end + (2 * clock allowance)) + reconciliation run bound) + sweep cadence)` — the aged edge's two allowances and run bound past the young edge, and one sweep cadence, so the band a run examines is a cadence wide.

Term seal cadence: Audit Trail's per-event | interval-based | on-demand setting.

Term disclosure completion bound: the act kind's invocation completion bound — the longest a [Disclose Subset] takes from the invocation open's take of the critical section to the invocation close's last write, the accounting write included.

Term commit round trip: the deployment's disclosed bound on one disclosure write, from issue to reply.

Term sweep cadence: Recoverable Invocation's sweep cadence on the composition's instance — the interval the sweep runs at, and this composition's reconciliation beside it.

Term probe round trip: the deployment's disclosed bound on one disclosure probe, from issue to answer.

Term disclosed entries cap: the most entries one disclosure may name — `disclosed_entry_ids_cap`.

Term recovery identity: the act kind's service identity — the composition's registered actor reference and credential, `application_actor_ref` and `application_credential`, under which the sweep attests every record it writes and the reconciliation attests the resolving closing of Reconciliation 33.

Term accounting records: the Selective Disclosure records.

Term partial disclosure capability: the deployment's declared boolean that the Tamper Evidence mechanism inside the substrate can produce, for a named subset, a verification artifact an independent party checks against the ledger seal without the undisclosed entries — `tamper_evidence_supports_partial_disclosure`.

Term invocation id: the fresh id the host injects at the seam per state-changing invocation, unique across every node for the journal's lifetime (Durable Intent Term invocation id), carried by every record the invocation writes.

Term seam: the composition's input and output boundary — the one place the host reads the clock and mints the invocation id, per the section titled Logic Confinement Principle in `execution-contract.md`.

Term now: the deployment's clock reading at the call, as Execution Contract Logic confinement 11 declares it.

### Primitive policy

```
Primitive policy 1: IF the entry data EQUALS blank THEN [Record Entry] MUST answer invalid-request.
Primitive policy 2: IF the actor reference EQUALS blank THEN the action MUST answer invalid-request.
Primitive policy 3: IF the disclosed entry ids EQUALS blank THEN [Disclose Subset] MUST answer invalid-request.
Primitive policy 4: IF the count of disclosed entry ids EXCEEDS the disclosed entries cap THEN [Disclose Subset] MUST answer invalid-request.
Primitive policy 5: IF the subject reference, the recipient, the scope, the authority type OR the authority reference EQUALS blank THEN [Disclose Subset] MUST answer invalid-request.
Primitive policy 6: IF a disclosed entry id names no ledger entry through the record read THEN [Disclose Subset] MUST answer unknown-entry naming EVERY such id.
Primitive policy 8: An action refused under Primitive policy MUST NOT write.
Primitive policy 9: [Disclose Subset] MUST NOT call the invocation open BEFORE Primitive policy 2 through 6, 14, 16, 23 and 24 pass.
Primitive policy 10: The composition MUST compare an event id, a disclosure id AND an invocation id byte-exact.
Primitive policy 11: The composition MUST NOT normalize a caller string.
Primitive policy 12: The composition MUST NOT inspect a credential.
Primitive policy 13: The composition MUST NOT interpret the entry data.
Primitive policy 14: IF the act key, the actor reference, the purpose OR the recipient address EXCEEDS the reference length cap THEN [Disclose Subset] MUST answer invalid-request.
Primitive policy 16: IF the record read answers read-failed at the membership check THEN [Disclose Subset] MUST answer journal-unavailable.
Primitive policy 18: IF the actor reference names the recovery identity THEN [Record Entry] MUST answer invalid-request.
Primitive policy 20: [Disclose Subset] MUST answer the first refusal in the order Primitive policy 2, 3, 4, 5, 23, 24, 14, 16, 6.
Primitive policy 21: IF the disclosure id EQUALS blank THEN the action MUST answer not-known.
Primitive policy 22: IF a disclosed entry id is named twice THEN Primitive policy 4 MUST read the disclosed entry id once AND the intent data MUST name the disclosed entry id once.
Primitive policy 23: IF the purpose EQUALS blank THEN [Disclose Subset] MUST answer invalid-request.
Primitive policy 24: IF a supplied recipient address EQUALS blank THEN [Disclose Subset] MUST answer invalid-request.
```

Term membership check: Primitive policy 6's reading of EVERY disclosed entry id through the record read.

Term entry data: the opaque payload of a ledger entry, schema the host's.

Term actor reference: the acting party of a ledger write or a disclosure — actor_ref.

Term disclosed entry ids: the set of ledger entry ids a disclosure names — the machine-checkable subset.

Term subject reference: the opaque reference to the subject a disclosed subset pertains to — asserted by the discloser.

Term recipient: the party receiving a disclosure.

Term recipient address: the recipient's address, where known — what 45 CFR 164.528(b)(2)(ii) asks of an accounting beside the recipient's name — asserted by the discloser and carried by the intent and the outcome beside the recipient.

Term purpose: the brief statement of the basis of a disclosure that reasonably informs the subject of it — what 45 CFR 164.528(b)(2)(iv) asks of an accounting — asserted by the discloser and carried by the intent and the outcome, no part of the accounting record.

Term scope: the human- and regulator-facing descriptor of what was disclosed.

Term authority: Selective Disclosure's structured authority — a type of consent, legal-hold or regulatory, with a reference.

Term maximal envelope: the act kind's outcome envelope — the largest outcome payload the kind writes: every field at its minted width; the act key at the reference length cap, and its five serialized byte strings together at that cap once more, where the outcome carries them as fields, Primitive policy 14 capping them jointly; and each actor reference, the purpose and the recipient address the outcome carries at the reference length cap — serialized as the substrate sizes it. The intent, which alone carries the disclosed entry ids, is sized beside it by the invocation open (Durable Intent Primitive policy 12).

Term caller string: a subject reference, a recipient, a recipient address, a scope, a purpose, an authority reference or an actor reference.

### Audit arm

```
Audit arm 15: IF Audit Trail answers invalid-request(step-4) at a ledger entry THEN [Record Entry] MUST answer the event id the refusal carries.
Audit arm 16: An entry read-back MUST match the ledger entry carrying the invocation id.
Audit arm 17: IF the entry read-back finds the entry THEN [Record Entry] MUST answer the entry id.
Audit arm 18: IF Audit Trail answers invalid-request carrying a step below step-4 at a ledger entry THEN [Record Entry] MUST answer invalid-request.
Audit arm 19: IF Audit Trail answers recording-failure carrying a pre-append step at a ledger entry THEN [Record Entry] MUST answer recording-failure.
Audit arm 20: IF Audit Trail answers invalid-credential at a ledger entry THEN [Record Entry] MUST answer invalid-credential.
Audit arm 21: An entry read-back MUST read the ledger enumeration from sequence one.
Audit arm 26: IF [Record Entry] answers an entry id under Audit arm 15 OR Audit arm 17 THEN [Record Entry] MUST alert the finding surface carrying the entry id.
Audit arm 27: IF the entry read-back answers read-failed THEN [Record Entry] MUST answer entry-unconfirmed carrying the invocation id.
Audit arm 28: IF the entry read-back finds no entry THEN [Record Entry] MUST answer entry-unconfirmed carrying the invocation id.
Audit arm 29: IF Audit Trail answers no answer at a ledger entry THEN [Record Entry] MUST answer entry-unconfirmed carrying the invocation id.
Audit arm 30: IF Audit Trail answers recording-failure carrying the append step at a ledger entry THEN [Record Entry] MUST read the entry back.
Audit arm 31: [Record Entry] MUST read a recording-failure carrying step-4 at a ledger entry as a recording-failure carrying the pre-append step.
NOTE: watch the retention step's recording failure (Audit arm 31).
Audit arm 32: [Record Entry] MUST read an audit write that answers state-unavailable at a ledger entry as a recording-failure carrying the pre-append step (Execution Contract Read 3).
NOTE: watch the constituent's failed read (Audit arm 32).
```

Term pre-append step: the recording-failure step naming the step before the substrate's append — step-2; the event is not in the log.

Term append step: the recording-failure step naming the substrate's append — step-3; the append was refused or gave no answer, and the event may be in the log (Audit Trail record action step 3.7).

Term retention step: the step naming the substrate's retention placement on an invalid-request — step-4; the event is appended and attested.

Term invalid-request step: step-1 | step-2 | step-3 | step-4 — the step of Audit Trail's record action that landed the refusal; step-4 is the retention step, and at step-1 through step-3 the event is not in the log. [Record Entry] lands it as invalid-request (Audit arm 18), never re-run with the inputs it refused: at step-3 the attestation is committed and kept (Audit Trail record action step 7.13), and a second call would commit a second.

Term position: intent | outcome | refusal — the position a recording-failure of [Disclose Subset] carries, as Recoverable Invocation exports it: intent, nothing committed and the whole action may be retried; outcome, the accounting record may exist and its ledger record is the sweep's, so the action is never re-run — the code carries the invocation id, and the caller reads that invocation's state through the read passthrough's invocation query (Action wiring 72) and finds its outcome event by the invocation id through the sequence-range query, or, where the invocation read names the standing closing's event id among the invocation's records, by that event id through the record read, disclosing the entries only once the event lands (Capability requirement 34), and where that invocation closes abandoned instead reads the disclosure read by the act key's subject reference and recipient and the intent's disclosure instant as a range of that one instant before any new call: no record carrying the act key's scope and authority, a new call is a new act; such a record, the caller discloses only once an outcome event carrying the record's disclosure id lands (Reconciliation 33); refusal, the accounting write was refused, the refusal record did not land, and the code carries the atom's refusal beside it.

### Action wiring

```
record_entry(entry_data, actor_ref, credential)
  answers entry id
  refuses invalid-credential | invalid-request | recording-failure | entry-unconfirmed(invocation_id)

disclose_subset(disclosed_entry_ids, subject_ref, recipient, scope, authority, purpose, optional recipient_address, actor_ref, credential)
  answers disclosure result
  refuses invalid-credential | invalid-request | unknown-entry | unknown-authority-type | storage-failure | act-in-flight(invocation_id) | section-unavailable | journal-unavailable | already-accounted(closing_event_id) | recording-failure(intent) | recording-failure(outcome, invocation_id) | recording-failure(refusal, constituent_code)

verify_disclosure(disclosed_entries, verification_bundle, ledger_seal_reference)
  answers disclosure proof

verify_ledger(disclosure_id, original_event_payloads)
  answers accountability proof
  refuses not-known | journal-unavailable | store-unavailable | index-unavailable

reissue_bundle(disclosure_id)
  answers verification bundle | unavailable(bundle unavailable reason)
  refuses not-known | journal-unavailable | index-unavailable

read(query)
  answers results
  refuses invalid-query
```

Term entry id: the event id of a ledger entry.

Term disclosure result: the disclosure id, the outcome event id and the [Verification Bundle].

Term disclosed entries: the entries a recipient holds — each its entry id and payload — never the whole ledger.

Term ledger seal reference: the published seal the Tamper Evidence mechanism anchors to.

Term disclosure proof: per presented entry its entry id and authenticity, the [Confidentiality Preserved] assertion, and the overall verdict — disclosure-verified | disclosure-unverified carrying the reasons, each distinct reason once.

Term original event payloads: the caller's map from an audit-log sequence number to the byte-exact payload Event Log holds at that position.

Term accountability proof: the disclosure id and the binding verdict, and with them — under bound, the outcome event id, the attestation verification and the retention state the record read answers for that event; under binding-purged, the indexed event id, failed-verification carrying purged and Purged; under binding-duplicate, the event ids; under binding-escalated, the cause; under binding-gap, the state of the record's invocation where one exists (Verdict 15), which tells an invocation still inside its window from a failure.

Term results: what the routed constituent read answers, its state-unavailable included (Execution Contract Read 1).

Term entry-unconfirmed: [Record Entry]'s refusal where the entry is or may be in the ledger and its id could not be read — never re-run; the entry, where it exists, carries the invocation id the refusal names, and the caller finds it by that id through the read passthrough's sequence-range query. Absence by that id is final once Audit Trail's call pause bound added to its record action completion bound has passed since the refusal — a floor, since the window is the longest the audit write can still land after its issue, and the issue precedes the refusal.

Term entry read-back: [Record Entry]'s read of the ledger entry carrying the invocation id, through Audit Trail's sequence-range read (Audit arm 16).

Term store-unavailable: [Verify Ledger]'s refusal where the read of the accounting records answered read-failed — nothing is concluded about the disclosure.

Term attestation verification: what the substrate's verify_record answers for the outcome event's covering range, or what Action wiring 35, Action wiring 67, Action wiring 71 and Verdict 7 put in its place.

Term retention state: Audit Trail's retention state, Retained | Purged, as the record read answers it for an event; unresolved is the record read's retention status for an event with no retention record yet, inside Audit Trail's compensation window.

Term bundle construction: building the verification bundle over the disclosed set through the verification routine.

Term verification routine: the partial-disclosure mechanism's prover and verifier, which the partial disclosure capability declares.

Term degraded bundle: the bundle a mechanism without the partial disclosure capability produces and declares as degraded (Invariant 2.3) — a whole-ledger seal with no inclusion structure (the bundle construction, Concurrency 2).

Term index-unavailable: [Verify Ledger]'s and [Reissue Bundle]'s refusal where no live outcome answers for the disclosure and the binding index read answered read-failed — nothing is concluded, a purged disclosure and a gap being told apart by the index alone.

Term not-known: [Verify Ledger]'s refusal where the disclosure id EQUALS blank or the accounting records carry no record of it, and [Reissue Bundle]'s where the disclosure id EQUALS blank or no live outcome and no purged binding names it (Primitive policy 21, Action wiring 22, Action wiring 28).

Term no answer: Audit Trail's Term no answer (Closed vocabulary 15) — a read or a write that returns neither its answer nor a refusal inside the call's own bound and call pause bound.

Term read-failed: the reading of a read of a constituent or of the binding index that gives no answer, answers unavailable or state-unavailable (Execution Contract Read 1), answers not-known for an id the composition resolved from the substrate's own answer in the call, or answers invalid-query for a query the composition formed — wider than no answer, which is the first of these alone, and the reading every read rule here meets.

Term binding index read: the read of the binding index by disclosure id that [Verify Ledger] and [Reissue Bundle] make where no live outcome event answers — an event id the index names, none, or read-failed (Action wiring 74).

Term invocation pair: the invocation id and the intent event id the invocation open answered.

```
Action wiring 1: A validated entry MUST record the ledger entry carrying the invocation id, the entry data AND now as the payload instant under the actor's credential.
Action wiring 2: A landed entry MUST answer the entry id.
Action wiring 3: A validated disclosure MUST call the invocation open with the act kind, the act key, the actor reference, the credential AND the intent data.
Action wiring 6: An admitted disclosure MUST call the disclosure write with the subject reference, the recipient, the scope, the authority AND now as the disclosure instant.
Action wiring 16: A landed disclosure MUST write the binding.
Action wiring 17: A landed disclosure MUST construct the verification bundle over the disclosed set.
Action wiring 18: IF the read of the disclosed set from the intent OR the bundle construction fails THEN the landed disclosure MUST carry unavailable carrying the reason as the verification bundle.
Action wiring 20: A landed disclosure MUST answer the disclosure result.
Action wiring 22: IF no live outcome event carries the disclosure id AND no purged binding names the disclosure id THEN [Reissue Bundle] MUST answer not-known.
Action wiring 23: A found reissue MUST construct the verification bundle over the disclosed set.
Action wiring 24: [Verify Disclosure] MUST check EVERY presented entry against the verification bundle AND the ledger seal reference.
Action wiring 25: [Verify Disclosure] MUST NOT read an undisclosed entry.
Action wiring 26: [Verify Disclosure] MUST NOT refuse a call.
Action wiring 27: [Verify Disclosure] MUST NOT read the binding index.
Action wiring 28: IF the accounting records carry no record for the disclosure id THEN [Verify Ledger] MUST answer not-known.
Action wiring 29: A found ledger verification MUST resolve the binding through the ledger enumeration kept to the outcome events carrying the disclosure id.
Action wiring 30: A found ledger verification MUST NOT rest a verdict on the binding index alone.
Action wiring 33: A bound ledger verification MUST read the outcome event's covering range through the record read.
Action wiring 34: IF the record read answers partially-purged coverage THEN the bound ledger verification MUST call the verification with the covering range's members the original event payloads carry, original event payloads carrying no member of the covering range excepted.
Action wiring 35: IF a member of a whole covering range IS NOT IN the original event payloads THEN the attestation verification MUST carry payload-not-supplied AND the missing sequence numbers.
NOTE: watch the purged co-member (Action wiring 34, Action wiring 35, Action wiring 71).
Action wiring 36: IF EVERY member of the covering range IS IN the original event payloads THEN the bound ledger verification MUST call the verification with the covering range's payloads in ascending sequence order.
Action wiring 37: IF the record read names no covering range AND the outcome event's sequence number IS IN the original event payloads THEN the verify-time presentation MUST carry the outcome event's own payload from the original event payloads.
Action wiring 38: The bound ledger verification MUST carry the verification's outcome AND reason unchanged as the attestation verification.
Action wiring 39: The bound ledger verification MUST carry the verification's compensation-window qualifier beside the attestation verification.
Action wiring 40: The read passthrough MUST route an accounting query to the disclosure read.
Action wiring 41: The read passthrough MUST route a sequence-range query AND a wall-time-range query to Event Log's read through Audit Trail.
Action wiring 42: The read passthrough MUST route an event-id query to the record read.
Action wiring 43: IF the query conforms to no routed shape THEN the read passthrough MUST answer invalid-query.
Action wiring 44: IF the routed read answers invalid-query THEN the read passthrough MUST answer invalid-query.
Action wiring 45: A read-only action MUST NOT record an audit event.
Action wiring 47: IF the invocation open refuses THEN [Disclose Subset] MUST answer the invocation open's refusal.
Action wiring 48: IF the disclosure write answers a disclosure refusal THEN [Disclose Subset] MUST call the invocation refusal with the act kind, the act key, the invocation pair, the caller's actor reference AND credential, AND the disclosure refusal as the reason AND as the constituent code.
Action wiring 49: IF the invocation refusal answers THEN [Disclose Subset] MUST answer the disclosure refusal.
Action wiring 50: IF the invocation refusal refuses THEN [Disclose Subset] MUST answer the invocation refusal's own refusal.
Action wiring 51: IF the disclosure write's answer falls in the unknown partition THEN [Disclose Subset] MUST call the invocation yield with the act kind, the act key AND the invocation id, carrying answered for an undeclared code AND lost for a lost reply.
Action wiring 52: A yielded disclosure MUST answer recording-failure carrying outcome.
Action wiring 53: An accounted disclosure MUST call the invocation close with the act kind, the act key, the invocation pair, the caller's actor reference AND credential, ledger.disclosure.disclosed as the outcome action reference AND the outcome data.
Action wiring 54: IF the invocation close refuses THEN [Disclose Subset] MUST answer recording-failure carrying outcome.
Action wiring 55: IF the record read answers Purged for the intent a found reissue's outcome event names THEN the found reissue MUST answer unavailable carrying entry-set-purged.
Action wiring 56: IF the invocation read answers journal-unavailable OR read-failed THEN [Verify Ledger] MUST answer journal-unavailable.
Action wiring 57: IF the record read, the ledger enumeration OR the verification answers read-failed THEN [Verify Ledger] MUST answer journal-unavailable.
Action wiring 58: IF the disclosure read answers read-failed THEN [Verify Ledger] MUST answer store-unavailable.
Action wiring 59: IF the record read OR the ledger enumeration answers read-failed THEN [Reissue Bundle] MUST answer journal-unavailable.
Action wiring 60: The read passthrough MUST answer a routed read's read-failed unchanged.
Action wiring 61: An admitted disclosure MUST call the disclosure write WITHIN Recoverable Invocation's pause bound of the invocation open's answer (Recoverable Invocation commit 15).
Action wiring 62: IF no live outcome event carries the disclosure id AND a purged binding names the disclosure id THEN [Reissue Bundle] MUST answer unavailable carrying entry-set-purged.
Action wiring 63: IF the bundle construction fails at a found reissue THEN [Reissue Bundle] MUST answer unavailable carrying the reason.
Action wiring 64: IF no live outcome event carries the disclosure id AND the binding index read answers read-failed THEN [Verify Ledger] MUST answer index-unavailable.
Action wiring 65: IF no live outcome event carries the disclosure id AND the binding index read answers read-failed THEN [Reissue Bundle] MUST answer index-unavailable.
Action wiring 66: IF the binding's write gives no answer at a landed disclosure THEN the landed disclosure MUST answer the disclosure result.
Action wiring 67: IF the record read names no covering range AND the outcome event's sequence number IS NOT IN the original event payloads THEN the attestation verification MUST carry payload-not-supplied.
Action wiring 68: EVERY recording-failure [Disclose Subset] answers carrying outcome MUST carry the invocation id.
Action wiring 69: [Verify Ledger] MUST answer the first refusal in the order Primitive policy 21, Action wiring 58, 28, 56, 57, 64.
Action wiring 70: [Reissue Bundle] MUST answer the first refusal in the order Primitive policy 21, Action wiring 59, 65, 22.
Action wiring 71: IF the record read answers partially-purged coverage AND no member of the covering range IS IN the original event payloads THEN the attestation verification MUST carry payload-not-supplied AND the missing sequence numbers.
Action wiring 72: The read passthrough MUST route an invocation query, the act key AND an invocation id, to the invocation read.
Action wiring 73: IF the record read of the covering range answers Purged for the outcome event of a bound ledger verification THEN the bound ledger verification MUST answer the purge first, binding-purged AND failed-verification carrying purged (Verdict 3, Verdict 7).
Action wiring 74: The binding index's read MUST answer EXACTLY ONE OF an event id, none OR read-failed, a refusal that reports a missing key reading as none.
```

Term validated entry: a [Record Entry] call whose inputs cleared Primitive policy.

Term landed entry: a validated entry whose ledger entry landed.

Term validated disclosure: a [Disclose Subset] call whose inputs, membership and caps cleared Primitive policy.

Term admitted disclosure: a validated disclosure whose invocation open answered.

Term invocation open: Recoverable Invocation's open — taking the act's critical section and writing the intent.

Term invocation close: Recoverable Invocation's close — writing the outcome, or adopting one another writer landed, and releasing the critical section.

Term invocation refusal: Recoverable Invocation's refuse — closing an intent whose commit a pre-commit arm refused.

Term invocation yield: Recoverable Invocation's yield — nothing written, the intent left to the sweep, and the critical section released or left to end at its instant as that pattern's yield decides.

Term invocation read: Recoverable Invocation's read_invocation on the act kind, an act key and an invocation id — answering the invocation's state as that pattern reads which closing stands.

Term sweep: Recoverable Invocation's reconcile on the composition's instance, run at every restart and every sweep cadence.

Term intent data: what a validated disclosure passes the invocation open — the disclosed entry ids, the subject reference, the recipient, the scope, the authority, the purpose, the recipient address where supplied and now as the disclosure instant. It carries nothing a constituent mints.

Term outcome data: what an accounted disclosure passes the invocation close — the disclosure id, the subject reference, the recipient, the scope, the authority and the disclosure instant: the accounting record's own fields, so an invocation's outcome and a recovered one carry the same, and with them the purpose and the recipient address where supplied, which the accounting record keeps no field for and the sweep reads from the intent.

Term disclosure refusal: invalid-request | unknown-authority-type | storage-failure — Selective Disclosure's refusals of the disclosure write on the commit partition's pre-commit arms; each relayed by name once its refusal is recorded (Recoverable Invocation commit 2, commit 3).

Term accounted disclosure: an admitted disclosure whose disclosure write answered the disclosure id.

Term yielded disclosure: an admitted disclosure whose disclosure write's answer fell in the unknown partition.

Term landed disclosure: an accounted disclosure whose invocation close answered — with its own outcome, or with one another writer landed and the close adopted.

Term disclosure instant: Selective Disclosure's term of the name (Closed vocabulary 15), narrowed here by Capability requirement 25 and Action wiring 6 to the now an admitted disclosure carries in its intent data and passes to the disclosure write — disclosed_at, the accounted time of disclosure and the act kind's pairing datum. This composition reads the atom's instant the disclosure happened as the admission's: the data reaches the recipient only once the outcome event lands (Capability requirement 34), after the invocation's own run, the sweep's, or an operator's settling. A disclosure found late, made outside the composition, is never recorded here at its own date (Composes 11).

Term payload instant: the now a ledger entry's payload carries — the payload's recorded_at, distinct from Event Log's own recording instant for the append.

Term found reissue: a [Reissue Bundle] call whose disclosure id a live outcome event carries.

Term found ledger verification: a [Verify Ledger] call whose disclosure id the accounting records carry.

Term bound ledger verification: a found ledger verification whose binding verdict carries bound.

Term covering range: the sequence range the record read names for an event's covering seal.

Term whole covering range: a covering range the record read does not answer partially-purged coverage for.

Term read passthrough: the composition's read — routed to the constituent whose declared query shape the query conforms to.

Term read-only action: [Verify Disclosure], [Verify Ledger], [Reissue Bundle] or the read passthrough.

#### Closure table

Every input an action takes, and every answer a call of the five actions, the read passthrough and the reconciliation can meet — Audit Trail's record_action, read_record, verify_record and range read, Selective Disclosure's record and read, Recoverable Invocation's open, close, refuse, yield, resolve and read_invocation, the binding index's read and write, the verification routine and the finding surface — with where the call lands it and the rule that owns the landing. A constituent call meets the answers its signature declares, the state-unavailable a failed read of the database gives every action (Execution Contract Read 1), which Term read-failed reads as read-failed at a read, and a lost answer (Execution Contract Error model 1). The calls Recoverable Invocation makes inside its open, close, refuse and yield, to the journal and to Lease, land in that pattern's own closure table (Composes 12). A cell no rule owns is a finding against the pattern.

**Inputs.**

| Action | Input | Lands | Owner |
|---|---|---|---|
| [Record Entry] | entry data or actor reference blank | invalid-request, nothing written | Primitive policy 1, 2, 8 |
| [Record Entry] | an actor reference naming the recovery identity | invalid-request, nothing written | Primitive policy 18, 8 |
| [Record Entry] | a credential, actor reference or entry data Audit Trail refuses | the audit write's refusal, landed below | Audit arm 18, 20 |
| [Disclose Subset] | actor reference, disclosed entry ids, subject reference, recipient, scope, authority type, authority reference or purpose blank, or a supplied recipient address blank | invalid-request, nothing written, the first refusal in Primitive policy 20's order | Primitive policy 2, 3, 5, 8, 20, 23, 24 |
| [Disclose Subset] | more disclosed entry ids than the disclosed entries cap | invalid-request, nothing written | Primitive policy 4, 8 |
| [Disclose Subset] | an act key, actor reference, purpose or recipient address over the reference length cap | invalid-request, nothing written | Primitive policy 14, 8 |
| [Disclose Subset] | a disclosed entry id named twice | collapsed to one entry id before the count and the intent | Primitive policy 22 |
| [Disclose Subset] | a credential the invocation open refuses | the open's refusal, landed below | Action wiring 47 |
| [Disclose Subset] | an authority type outside Selective Disclosure's three | the disclosure write's unknown-authority-type, landed below | Action wiring 48 |
| [Verify Disclosure] | no entry presented | disclosure-unverified carrying no-entries-presented | Verdict 12 |
| [Verify Disclosure] | a malformed bundle or ledger seal reference | every presented entry unverifiable carrying bundle-malformed | Verdict 11 |
| [Verify Disclosure] | a ledger seal reference that names another seal than the bundle's | every presented entry unverifiable carrying seal-mismatch, never not-in-ledger | Verdict 17, Concurrency 2 |
| [Verify Disclosure] | a degraded bundle | the degradation's verdicts | Degraded bundle 2, 3, 4 |
| [Verify Ledger] | a blank disclosure id | not-known | Primitive policy 21 |
| [Reissue Bundle] | a blank disclosure id | not-known | Primitive policy 21 |
| the read passthrough | a query of no routed shape | invalid-query | Action wiring 43 |
| every action | an event id, disclosure id, invocation id or caller string | compared byte-exact, never normalized | Primitive policy 10, 11 |

**The audit write**, Audit Trail's record_action, at a validated entry (Action wiring 1).

| Answer | Lands | Owner |
|---|---|---|
| an event id | the entry id | Action wiring 2, Invariant 3.2 |
| invalid-credential | invalid-credential | Audit arm 20 |
| invalid-request carrying step-1, step-2 or step-3 | invalid-request, the event not in the log | Audit arm 18 |
| invalid-request carrying step-4 | the event id the refusal carries, the entry appended and attested, and an alert | Audit arm 15, 26 |
| recording-failure carrying step-2 | recording-failure | Audit arm 19 |
| recording-failure carrying step-3 | the entry read-back | Audit arm 30 |
| recording-failure carrying step-4 | recording-failure | Audit arm 31, 19 |
| state-unavailable | recording-failure | Audit arm 32, 19 |
| a lost answer | entry-unconfirmed carrying the invocation id | Audit arm 29 |

**The entry read-back**, Audit Trail's sequence-range read from sequence one (Audit arm 16, 21).

| Answer | Lands | Owner |
|---|---|---|
| the ledger entry carrying the invocation id | the entry id, and an alert | Audit arm 17, 26 |
| no such entry | entry-unconfirmed carrying the invocation id | Audit arm 28 |
| read-failed | entry-unconfirmed carrying the invocation id | Audit arm 27 |

**The membership check**, the record read of each disclosed entry id, ahead of the open (Primitive policy 9).

| Answer | Lands | Owner |
|---|---|---|
| a ledger.entry event, retained or purged | the id admitted; a purged one the bundle marks entry-purged | Primitive policy 6, Verdict 10 |
| any other event, or not-known | unknown-entry naming every such id, nothing written | Primitive policy 6, 8 |
| read-failed | journal-unavailable, nothing written | Primitive policy 16, 8 |

**The invocation open**, Recoverable Invocation's open, at a validated disclosure (Action wiring 3).

| Answer | Lands | Owner |
|---|---|---|
| the invocation pair | the disclosure write, within the pause bound of the answer | Action wiring 6, 61 |
| invalid-credential, invalid-request, act-in-flight(invocation_id), section-unavailable, journal-unavailable or recording-failure(intent) | the same code | Action wiring 47 |
| recording-failure(outcome) | the same code, carrying the invocation id; the intent stands for the sweep | Action wiring 47, 68 |
| act-landed(outcome_event_id) | unreachable: the kind is repeatable | Recoverable Invocation repeatable 1; Term disclosure binding |
| a lost answer | no answer to give | Execution Contract Error model 1 |

**The disclosure write**, Selective Disclosure's record, read through the commit partition. The atom decides on the call's own fields and reads no record, so it meets no failed read.

| Answer | Lands | Owner |
|---|---|---|
| a disclosure id | the invocation close | Action wiring 53 |
| invalid-request or unknown-authority-type | the invocation refusal, then the code | Action wiring 48, 49 |
| storage-failure | the invocation refusal, then storage-failure; the refusal record lands and the intent closes | Action wiring 48, 49 |
| a code Selective Disclosure does not declare | the invocation yield, then recording-failure(outcome) carrying the invocation id | Action wiring 51, 52, 68 |
| a lost answer | the invocation yield carrying lost, then recording-failure(outcome) carrying the invocation id; the intent stands and the accounting record may exist, its outcome is the sweep's | Action wiring 51, 52, 68; Recoverable Invocation commit 6 |

**The invocation refusal**, Recoverable Invocation's refuse, at a disclosure refusal (Action wiring 48).

| Answer | Lands | Owner |
|---|---|---|
| a refusal event id | the disclosure refusal, by name | Action wiring 49 |
| already-accounted(closing_event_id) | the same code | Action wiring 50 |
| recording-failure(refusal, constituent_code) | the same code; the intent stands for the sweep | Action wiring 50 |
| a lost answer | no answer to give | Execution Contract Error model 1 |

**The invocation yield**, Recoverable Invocation's yield, at an answer in the unknown partition (Action wiring 51): it answers ok and writes nothing, and the disclosure answers recording-failure(outcome) carrying the invocation id, the intent left to the sweep (Action wiring 52, 68).

**The invocation close**, Recoverable Invocation's close, at an accounted disclosure (Action wiring 53).

| Answer | Lands | Owner |
|---|---|---|
| its own outcome, or one another writer landed, adopted | a landed disclosure | Term landed disclosure |
| recording-failure(outcome) | the same code, carrying the invocation id; the accounting record stands and its outcome is the sweep's | Action wiring 54, 68 |
| a lost answer | no answer to give | Execution Contract Error model 1 |

**The landed disclosure** (Action wiring 16 through 20).

| Call | Answer | Lands | Owner |
|---|---|---|---|
| the binding's write | written | the binding index carries the binding | Action wiring 16 |
| the binding's write | no answer, a refusal included | the disclosure result all the same; the next rebuild writes the binding | Action wiring 66, Reconciliation 3 |
| the disclosed set's read, the record read of the intent the outcome event names | the intent | the bundle construction over the disclosed set | Composition state 16, Action wiring 17 |
| the disclosed set's read | no answer | the disclosure result carrying unavailable carrying the reason as the bundle; the disclosure has landed and is never refused | Action wiring 18, 20 |
| the bundle construction | a bundle | the disclosure result carrying it | Action wiring 17, 20 |
| the bundle construction | a failure | the disclosure result carrying unavailable carrying the reason as the bundle | Action wiring 18, 20 |
| the bundle construction, per disclosed entry | in the unsealed tail | the entry marked unverifiable carrying unsealed | Verdict 9 |
| the bundle construction, per disclosed entry | Purged | the entry marked unverifiable carrying entry-purged | Verdict 10 |

**[Verify Disclosure]** calls nothing and reads no record, the binding index included (Action wiring 25, 27), and refuses no call (Action wiring 26): every presented entry gets exactly one authenticity from the verification routine (Verdict 8), confidentiality preserved is the routine's own report (Verdict 14), and the overall verdict follows them (Verdict 13).

**[Verify Ledger]**, its refusals first in the order Action wiring 69 gives.

| Call | Answer | Lands | Owner |
|---|---|---|---|
| the disclosure read, by disclosure id | the record | a found ledger verification | Term found ledger verification |
| the disclosure read | no record | not-known | Action wiring 28 |
| the disclosure read | read-failed | store-unavailable | Action wiring 58 |
| the ledger enumeration, kept to the outcome events carrying the disclosure id | exactly one live outcome event | bound | Verdict 1, Action wiring 29 |
| the ledger enumeration | more than one | binding-duplicate naming the event ids | Verdict 2 |
| the ledger enumeration | none | the binding index's read | Verdict 3, 4, 5 |
| the ledger enumeration | read-failed | journal-unavailable | Action wiring 57 |
| the binding index's read | an event the record read answers Purged | binding-purged, and failed-verification carrying purged | Verdict 3, 7 |
| the binding index's read | no purged binding | binding-escalated or binding-gap, by the record's invocation | Verdict 4, 5 |
| the binding index's read | read-failed | index-unavailable | Action wiring 64 |
| the ledger enumeration, kept to the intents, for the record's invocation | read-failed | journal-unavailable | Action wiring 57 |
| the invocation read, where the record's invocation exists | the invocation's state | carried beside binding-gap | Verdict 15 |
| the invocation read | journal-unavailable, or read-failed | journal-unavailable | Action wiring 56 |
| the record read, of a bound outcome event's covering range | a whole covering range, every member in the original event payloads | the verification over the range's payloads in ascending sequence order | Action wiring 33, 36 |
| the record read | a whole covering range, a member not in the original event payloads | payload-not-supplied and the missing sequence numbers | Action wiring 35 |
| the record read | partially-purged coverage | the verification over the members the original event payloads carry; payload-not-supplied and the missing sequence numbers where it carries none | Action wiring 34, 71 |
| the record read | no covering range | the verification over the outcome event's own payload, or payload-not-supplied where the original event payloads lack it | Action wiring 37, 67 |
| the record read | Purged, for the outcome event of the covering range | binding-purged and failed-verification carrying purged | Action wiring 73 |
| the record read | read-failed | journal-unavailable | Action wiring 57 |
| the verification | its outcome and reason | carried unchanged as the attestation verification, the compensation-window qualifier beside it | Action wiring 38, 39 |
| the verification | read-failed | journal-unavailable | Action wiring 57 |

**[Reissue Bundle]**, its refusals first in the order Action wiring 70 gives.

| Call | Answer | Lands | Owner |
|---|---|---|---|
| the ledger enumeration, kept to the outcome events carrying the disclosure id | a live outcome event | a found reissue | Term found reissue |
| the ledger enumeration | none | the binding index's read | Action wiring 22, 62, 65 |
| the ledger enumeration | read-failed | journal-unavailable | Action wiring 59 |
| the binding index's read | a purged binding | unavailable carrying entry-set-purged | Action wiring 62 |
| the binding index's read | no binding | not-known | Action wiring 22 |
| the binding index's read | read-failed | index-unavailable | Action wiring 65 |
| the record read, of the intent the outcome event names | Purged | unavailable carrying entry-set-purged | Action wiring 55 |
| the record read | the intent | the bundle construction over the disclosed set | Action wiring 23 |
| the record read | read-failed | journal-unavailable | Action wiring 59 |
| the bundle construction | a failure | unavailable carrying the reason | Action wiring 63 |

**The read passthrough.**

| Query | Routed to | Lands | Owner |
|---|---|---|---|
| an accounting query | the disclosure read | its results, its read-failed unchanged | Action wiring 40, 60 |
| a sequence-range or wall-time-range query | Event Log's read through Audit Trail | the same | Action wiring 41, 60 |
| an event-id query | the record read | the same | Action wiring 42, 60 |
| an invocation query | the invocation read | the invocation's state, its read-failed unchanged | Action wiring 72, 60 |
| a query of no routed shape | nothing | invalid-query | Action wiring 43 |
| a query the routed read answers invalid-query | the routed read | invalid-query | Action wiring 44 |

**The reconciliation**, at every process start and every sweep cadence (Reconciliation 1, 2), writing no audit event (Reconciliation 27).

| Call | Answer | Lands | Owner |
|---|---|---|---|
| the database read of the accounting records | the records Reconciliation 4 admits | each read against the outcome events | Reconciliation 6 |
| the database read | read-failed | no write-ownership finding, and an alert carrying the read | Reconciliation 29, 30 |
| the database read | no end by the reconciliation run bound | read as read-failed: the enumeration not read, no write-ownership finding, no binding rebuild, and an alert carrying the read | Reconciliation 36, 29, 30 |
| the ledger enumeration | no end by the reconciliation run bound | read as read-failed: no binding rebuild written, and an alert carrying the read | Reconciliation 36, 28, 30 |
| the ledger enumeration | the outcome events | the binding rebuild written into the binding index | Reconciliation 3 |
| the ledger enumeration | read-failed | no binding rebuild written, and an alert carrying the read | Reconciliation 28, 30 |
| the record read of the rebuild | read-failed | no binding rebuild written, and an alert carrying the read | Reconciliation 28, 30 |
| the binding rebuild's write | no answer | an alert | Reconciliation 31 |
| the database read of Reconciliation 7 | an outcome event's disclosure id not in it | an alert carrying the outcome event id | Reconciliation 32 |
| the ledger enumeration, kept to the intents | no intent carries an orphan record's act key and disclosure instant | a write-ownership finding | Reconciliation 14 |
| the ledger enumeration, kept to the intents | an orphan record's invocation closed by an abandonment or a refusal | Recoverable Invocation's resolve under the recovery identity | Reconciliation 33 |
| Recoverable Invocation's resolve | the closing event id | no alert for the false closing | Reconciliation 39 |
| Recoverable Invocation's resolve | a refusal | an alert carrying the disclosure id | Reconciliation 38 |
| the finding surface's read | a write-ownership finding for the disclosure id | no finding opened | Reconciliation 41 |
| the finding surface's read | read-failed | no write-ownership finding, and an alert carrying the read | Reconciliation 29, 30 |
| the finding surface's write | no answer | the run not rejected, a hard alert naming the finding | Reconciliation 35 |
| the finding surface's write | a refusal | the run not rejected, a hard alert naming the finding | Reconciliation 35 |
| the ledger enumeration, kept to the intents | an orphan record's invocation closed by an outcome carrying another disclosure id | a write-ownership finding | Reconciliation 37 |

An aged record is no orphan record and no reconciliation rule reads it for a finding (Term orphan record); where its invocation's intent purged with no closing, Check 1.2 takes it (Verdict 5, Sweep Invariant 7.3).

### Wiring decision

```
Wiring decision 3: The composition MUST NOT expose a disclosure surface other than [Disclose Subset].
Wiring decision 4: The composition MUST NOT require a particular proof mechanism.
```

<details markdown="block">
<summary>WHY</summary>

*Principle.* Disclosure accounting an outside party can trust needs two facts inseparable: that the disclosure was recorded with its authority, and that the record of it is itself immutable, attributed and tamper-evident.

*Likely objection.* Why not let Selective Disclosure carry it alone?

*Mechanism.* Selective Disclosure extracted tamper evidence, retention and the recording actor's binding in its own EOS (Essence of Software — Daniel Jackson's framework for freestanding, composable concepts) pass, and states its no-disclosure-unrecorded invariant as an obligation it cannot self-enforce. The composition is where they re-converge: the substrate supplies attribution, seal and retention in one surface, and making [Disclose Subset] the only disclosure surface that always writes both records closes the obligation for everything routed through it (Wiring decision 3).

*Result.* A disclosure-accounting record that is itself non-repudiable and tamper-evident, which neither constituent provides alone.

*Principle.* The point of disclosing a subset is to prove that slice genuine without exposing the rest.

*Likely objection.* Doesn't this force a Merkle tree — bake a mechanism into the specification?

*Mechanism.* No, deliberately (Wiring decision 4). Tamper Evidence is itself mechanism-neutral — hash chains, Merkle trees and external anchoring are interchangeable realizations — so for this composition to demand Merkle would contradict its own constituent and raise one realization into the ontology. The obligation is behavioural: the substrate's tamper evidence can produce, for a named subset, an artifact an independent party checks against the ledger seal without the undisclosed entries. A deployment whose mechanism cannot is not non-conforming; its bundle degrades to whole-ledger verification and says so (Degraded bundle 1).

*Result.* The essential capability is specified; the mechanism is the deployment's — the line the library holds between *what must be true* and *how it is achieved*.

</details>

### Reconciliation

```
Reconciliation 1: The reconciliation MUST run at EVERY process start.
Reconciliation 2: The reconciliation MUST run once per run of the sweep, every sweep cadence.
Reconciliation 3: EVERY reconciliation run the ledger enumeration answers MUST write the binding rebuild into the binding index by merge, each binding the rebuild names written AND no binding removed.
Reconciliation 4: The reconciliation MUST NOT examine a young record AND MUST NOT examine an aged record.
Reconciliation 6: The reconciliation MUST read EVERY accounting record Reconciliation 4 admits against the outcome events.
Reconciliation 7: The reconciliation MUST read EVERY outcome event against a read of the accounting records the ledger enumeration PRECEDES.
Reconciliation 14: IF no intent carries an orphan record's act key AND disclosure instant THEN the reconciliation MUST open a write-ownership finding for the record.
Reconciliation 27: The reconciliation MUST NOT record an audit event, the resolving closing of Reconciliation 33 excepted.
Reconciliation 28: IF the ledger enumeration OR a record read of the rebuild answers read-failed THEN the reconciliation run MUST NOT write the binding rebuild.
Reconciliation 29: A reconciliation run a read answers read-failed MUST NOT open a write-ownership finding.
Reconciliation 30: A reconciliation run a read answers read-failed MUST alert the finding surface carrying the read.
Reconciliation 31: A reconciliation run whose binding rebuild's write gives no answer MUST alert the finding surface.
Reconciliation 32: IF an outcome event's disclosure id IS NOT IN the database read of Reconciliation 7 THEN the reconciliation MUST alert the finding surface carrying the outcome event id.
Reconciliation 33: IF an orphan record's invocation is closed by an abandonment OR a refusal THEN the reconciliation MUST resolve the invocation through Recoverable Invocation's resolve under the recovery identity, the disposition an outcome carrying the disclosure id AND naming the false closing in supersedes (Escalation resolve 13, resolve 16a).
Reconciliation 34: A reconciliation run MUST NOT read the ledger enumeration BEFORE the database read of Reconciliation 6 ends.
Reconciliation 35: IF a write to the finding surface gives no answer OR answers a refusal THEN the reconciliation MUST leave the run standing AND MUST alert the compliance surface naming the finding (Escalation findings 3, Term hard alert).
Reconciliation 36: IF the database read of Reconciliation 6 OR the ledger enumeration has not ended by the reconciliation run bound THEN the reconciliation MUST read the unended read as answering read-failed (Reconciliation 28, Reconciliation 29, Reconciliation 30).
Reconciliation 37: IF an orphan record's invocation is closed by an outcome carrying another disclosure id THEN the reconciliation MUST open a write-ownership finding for the record.
Reconciliation 38: IF Recoverable Invocation's resolve of Reconciliation 33 answers a refusal THEN the reconciliation MUST alert the finding surface carrying the disclosure id.
Reconciliation 39: IF Recoverable Invocation's resolve of Reconciliation 33 answers the closing event id THEN the reconciliation MUST NOT alert the finding surface for the false closing.
Reconciliation 40: IF the reconciliation is to open a write-ownership finding for a record THEN the reconciliation MUST read the finding surface for the finding of the record's disclosure id.
Reconciliation 41: IF the finding surface's read answers a write-ownership finding for the disclosure id THEN the reconciliation MUST NOT open another.
```

Term reconciliation: the leg the composition runs outside every invocation, beside the sweep — the binding rebuild, and the reading of the accounting records against the ledger, whose output, a write-ownership finding, an auditor awaits.

Term young record: an accounting record whose disclosure instant stands within the act kind's examine window end of the reconciliation's now — a record whose invocation the sweep may still be closing. The edge is read from the disclosure instant and stands at the act kind's examine window end, which already carries Recoverable Invocation's clock allowance (Term examine window end; Execution Contract Logic confinement 18), so the comparison adds none; a record whose intent landed later than the edge allows is read with that intent already visible (Reconciliation 34), so the edge decides no finding.

Term aged record: an accounting record for which the reconciliation's now DOES NOT PRECEDE `(((disclosure instant + ledger horizon) - (2 * clock allowance)) - reconciliation run bound)`. The clock allowance is Recoverable Invocation's (Execution Contract Logic confinement 18), the comparison of the stored instant with now spending it twice. A record written outside the composition with an instant already past the horizon is aged on arrival and never examined (Reconciliation 4); Check 1.2 is where it shows, as a conformance failure (Composes 11).

Term orphan record: an accounting record no outcome event names and no binding names, neither young nor aged.

Term false closing: an invocation closed by an abandonment or a refusal over an accounting record that exists (Reconciliation 33), read from the closing records the ledger enumeration kept to the intents answers. An abandonment of this fenceless kind is always an operator's, which Recoverable Invocation's state projection reads as resolved: the reconciliation resolves it through the resolve of Reconciliation 33, and here resolved names an operator's abandonment, and an abandoned state, an abandonment no operator wrote, is a conformance failure (Durable Intent Term state projection).

Term write-ownership finding: the reconciliation's report of an orphan record no intent carries, or whose intent's invocation an outcome carrying another disclosure id closed (Reconciliation 37) — the record's disclosure id and the run that first met the record; one per record, deduplicated on the disclosure id against the finding surface's read (Reconciliation 40) so two runs that meet the record write one, the first run's finding standing, standing for as long as the record is an orphan, on the finding surface.

Term finding surface: the deployment's compliance surface — the surface Recoverable Invocation's instance writes its register to. A write-ownership finding and this pattern's alerts are written beside that register and are no part of it (Escalation findings 6); an auditor reads them there (External check 1).

Term settling closing: an outcome or an abandonment an operator writes through Recoverable Invocation's resolve, naming an escalated closing in supersedes — an outcome where the accounting record exists, an abandonment where the operator's disclosure probe shows none. An escalation whose cause is outcome-unrecordable is settled by an outcome once the deployment has repaired what refused the write, an abandonment there being false.

Term unsettled escalation: an escalated closing of the act kind no settling closing names.

Term reconciliation run bound: the bound a deployment declares on one reconciliation run, from its start to its last write, over the largest ledger and accounting records the deployment sizes for.

Term settling period: the act kind's settling period, as [Durable Intent](../atoms/durable-intent.idd) declares it: the time a deployment declares for an operator to settle an escalation, the longest outage of the journal or the accounting records the deployment sizes for included.

Term discloser: the original caller of a [Disclose Subset] — the actor a recovered outcome carries as its acting actor reference.

Term recovered outcome: an outcome event the sweep or an operator wrote, carrying recovery and the discloser as the acting actor reference.

Term escalated closing: the standing closing of an invocation the invocation read answers as escalated — a ledger.disclosure.escalated record, carrying its cause.

Term record's invocation: the invocation whose intent carries an accounting record's act key and disclosure instant, found through the ledger enumeration kept to the intents — none once the horizon has purged that intent, so a record whose escalation outlives its intent reads as the gap (Verdict 5).

### Verdict

```
Verdict 1: IF EXACTLY ONE live outcome event carries the disclosure id AND no purged binding names the disclosure id THEN the binding verdict MUST carry bound.
Verdict 1a: IF a linked outcome event EXISTS for a disclosure id a purged binding names AND EXACTLY ONE live outcome event carries the disclosure id THEN the binding verdict MUST carry bound.
Verdict 2: IF the count of live outcome events carrying the disclosure id EXCEEDS one THEN the binding verdict MUST carry binding-duplicate naming the event ids.
Verdict 3: IF a purged binding names the disclosure id AND no linked outcome event EXISTS AND the count of live outcome events carrying the disclosure id DOES NOT EXCEED one THEN the binding verdict MUST carry binding-purged.
Verdict 4: IF no live outcome event carries the disclosure id AND no purged binding names the disclosure id AND an escalated closing stands for the record's invocation THEN the binding verdict MUST carry binding-escalated carrying the cause.
Verdict 5: IF no live outcome event carries the disclosure id AND no purged binding names the disclosure id AND no escalated closing stands for the record's invocation THEN the binding verdict MUST carry binding-gap.
Verdict 7: IF the binding verdict carries binding-purged THEN the attestation verification MUST carry failed-verification carrying purged.
Verdict 8: An entry's authenticity MUST carry EXACTLY ONE OF authentic, altered, not-in-ledger, unverifiable carrying the reason.
Verdict 9: IF a disclosed entry sits in the unsealed tail at the bundle's construction THEN the bundle MUST mark the entry unverifiable carrying unsealed.
Verdict 10: IF a disclosed entry's event carries Purged at the bundle's construction THEN the bundle MUST mark the entry unverifiable carrying entry-purged.
Verdict 11: IF the verification bundle OR the ledger seal reference is malformed THEN EVERY presented entry MUST carry unverifiable carrying bundle-malformed.
Verdict 12: IF no entry is presented THEN the overall verdict MUST carry disclosure-unverified carrying no-entries-presented.
Verdict 13: The overall verdict MUST carry disclosure-verified ONLY IF EVERY presented entry carries authentic AND confidentiality preserved EQUALS true.
Verdict 14: IF [Verify Disclosure] receives no degraded bundle THEN [Verify Disclosure] MUST carry the verification routine's own report as confidentiality preserved.
Verdict 15: IF no live outcome event carries the disclosure id AND no purged binding names the disclosure id AND the record's invocation EXISTS THEN a found ledger verification MUST read the state of the record's invocation through the invocation read carrying the invocation id.
Verdict 17: IF the ledger seal reference DOES NOT EQUAL the seal the verification bundle names (Concurrency 2) AND neither is malformed THEN EVERY presented entry MUST carry unverifiable carrying seal-mismatch.
Verdict 16: IF confidentiality preserved EQUALS false AND [Verify Disclosure] receives no degraded bundle THEN the overall verdict MUST carry disclosure-unverified carrying confidentiality-not-preserved.
Verdict 18: IF a presented entry carries altered AND confidentiality preserved EQUALS true THEN the overall verdict MUST carry disclosure-unverified carrying entries-not-authentic.
Verdict 19: IF a presented entry carries not-in-ledger AND confidentiality preserved EQUALS true THEN the overall verdict MUST carry disclosure-unverified carrying entries-not-authentic.
```

Term binding verdict: [Bound] | [Binding Duplicate] | [Binding Purged] | [Binding Escalated] | [Binding Gap].

Term live outcome event: an outcome event no other closing supersedes, supersession read transitively from the closing records the ledger enumeration answers (Durable Intent Which closing stands 2, Which closing stands 4), the rebuild reading each closing once where an invocation read per outcome would read each invocation twice, and whose retention the record read answers Retained or unresolved in Audit Trail's compensation window for the event.

## Composition-level invariants

These emerge from the composition; none belongs to one constituent, and each needs the Audit Trail substrate and Selective Disclosure together.

- **Invariant 1 — Disclosure-accountability binding bijection.**
  ```
  Invariant 1.3: Two live outcome events MUST NOT carry one disclosure id at act quiescence.
  Invariant 1.4: EVERY outcome event MUST carry a disclosure id the accounting records carry.
  Invariant 1.6: IF an accounting record's outcome event carries Purged THEN the binding index MUST carry the record's binding.
  Invariant 1.7: EVERY outcome event's subject reference, recipient, scope, authority AND disclosure instant MUST EQUAL the fields of the accounting record the outcome event's disclosure id names.
  ```
- **Invariant 2 — Verifiable partial disclosure.**
  ```
  Invariant 2.1: IF the partial disclosure capability EQUALS true THEN a party holding the disclosed entries, the verification bundle AND the ledger seal reference MUST verify EVERY sealed disclosed entry's authenticity, an entry the bundle marks entry-purged excepted, an entry the bundle marks unsealed excepted.
  Invariant 2.2: IF the partial disclosure capability EQUALS true THEN the verification bundle MUST NOT reveal an undisclosed entry.
  Invariant 2.3: IF the partial disclosure capability EQUALS false THEN the verification bundle MUST declare the degradation.
  ```
- **Invariant 3 — Immutable, attributed, retention-governed ledger.**
  ```
  Invariant 3.1: EVERY ledger event MUST carry an attestation AND a position in the Event Log sequence.
  Invariant 3.2: The composition MUST NOT change a ledger event.
  Invariant 3.3: The composition MUST NOT reorder a ledger event.
  Invariant 3.4: EVERY ledger event MUST carry a retention record at quiescence of the substrate's compensation (Audit Trail Invariant 2).
  ```
- **Invariant 4 — No disclosure unrecorded, structurally closed.**
  ```
  Invariant 4.1: A disclosure through the composition MUST NOT answer the disclosure result BEFORE the accounting record AND the outcome event land.
  ```
The binding and no-disclosure-unrecorded give *accountable disclosure*; verifiable partial disclosure gives *the slice is provably genuine and the rest stays hidden*; the immutable ledger underlies both; authentication before commitment, which Durable Intent Invariant 1.1 owns, makes the accounting exact.

---

## Examples

### Walkthrough — broker-dealer trade-confirmation ledger under SEC Rule 17a-4

A registered broker-dealer deploys this composition as the trade-confirmation ledger for one trading desk. Configuration: `ledger_retention_policy = sec_17a4_6yr` (encoding the six-year floor with the first two years immediately accessible), `seal_cadence = per-event` (each entry independently verifiable the moment it lands, so any subset disclosed later carries a valid partial proof), `tamper_evidence_supports_partial_disclosure = true` (the substrate's Tamper Evidence mechanism — a per-ledger Merkle tree — can produce an inclusion proof for any named subset). The desk declares the bounds Capability requirement 33 reads — a reconciliation run bound of five minutes, a sweep cadence of ten, a clock allowance of two seconds, a journal write bound of one second, an examine window end of an hour, a settling period of a day — and the six-year ledger horizon exceeds both the settled escalation reach and the examine reach by years, so the start check passes. The payloads below are abbreviated: every event also carries the invocation id.

1. **Three trades are recorded.** For each executed trade, the desk calls `record_entry(entry_data = {symbol, qty, price, counterparty, …}, actor_ref = "trader-d12", credential = <trader_cred>)`. The composition calls `AuditTrail.record_action(action_ref = ledger.entry, actor_ref = "trader-d12", <trader_cred>, data = {entry_data, recorded_at})` three times → `{entry_id = "ev_5001"}`, `{entry_id = "ev_5002"}`, `{entry_id = "ev_5003"}`. Each entry is now an immutable, attributed, per-event-sealed, retained ledger event. No disclosure has occurred, so `disclosure_to_event` is empty.

2. **An examiner requests one trade.** A FINRA (Financial Industry Regulatory Authority) examiner requests the confirmation for the single trade recorded at `ev_5002` — and only that trade; the desk's other positions are outside the examiner's scope. The compliance officer calls:

   ```
   disclose_subset(
     disclosed_entry_ids = {"ev_5002"},
     subject_ref = "account-7731",
     recipient = "FINRA-exam-2026-Q2",
     scope = "trade-confirmation:single-trade:ev_5002",
     authority = { type: "regulatory", reference: "SEC Rule 17a-4(b)(4) — examiner production" },
     purpose = "production of one trade confirmation to the examiner",
     actor_ref = "compliance-c4",
     credential = <compliance_cred>
   )
   → { disclosure_id = "disc-2210", event_id = "ev_5005", verification_bundle = <Merkle inclusion proof for ev_5002> }
   ```

   The open goes first: `RecoverableInvocation.open(kind = ledger.disclosure, act_key = ("account-7731", "FINRA-exam-2026-Q2", scope, authority), actor_ref = "compliance-c4", <compliance_cred>, intent_data = {disclosed_entry_ids: {"ev_5002"}, subject_ref: "account-7731", recipient, scope, authority.type, authority.reference, purpose, disclosed_at})` takes the act's critical section and writes `ledger.disclosure.intended` → `{invocation_id, intent_event_id: "ev_5004"}`. That write is where `compliance-c4`'s credential is validated, so nothing has been written to the ledger or the accounting records if it does not — the permanent disclosure-accounting record below is never created on an unverified claim. Then the commit: `SelectiveDisclosure.record(...)` → `disc-2210`. Then the close: `RecoverableInvocation.close(kind, act_key, invocation_id, intent_event_id = "ev_5004", actor_ref, <compliance_cred>, outcome_action_ref = ledger.disclosure.disclosed, outcome_data = {disclosure_id: "disc-2210", subject_ref: "account-7731", recipient, scope, authority.type, authority.reference, purpose, disclosed_at})` → `{outcome_event_id: "ev_5005", landed_by: invocation}`; then `disclosure_to_event["disc-2210"] = "ev_5005"`. The outcome names its intent, which is what makes it provable that the disclosing actor was authenticated before the disclosure existed, and where the disclosed set is read. The act of disclosing is now itself an immutable, attributed, sealed ledger entry. The verification_bundle is the Tamper Evidence inclusion proof for `ev_5002` against the published ledger seal — and for `ev_5002` *only*.

3. **The examiner independently verifies the disclosed trade.** The examiner holds the disclosed entry payload (the `ev_5002` confirmation), the verification_bundle, and the broker-dealer's published ledger_seal_reference (the Merkle root, anchored to an RFC 3161 (the Internet standard for trusted time-stamping) Time-Stamp Authority (TSA) — a trusted third party that signs proofs of when data existed). The examiner — *without any access to `ev_5001` or `ev_5003`* — runs `verify_disclosure(disclosed_entries = [ev_5002 payload], verification_bundle, ledger_seal_reference)`:

   - `entries`: `[{entry_id: "ev_5002", authenticity: authentic}]` — the inclusion proof checks against the root, so the disclosed trade is a genuine, unaltered ledger entry.
   - `confidentiality_preserved = true` — the inclusion proof reveals sibling hashes but not the contents, count, or position of `ev_5001` / `ev_5003`.
   - `overall_verdict = disclosure-verified`.

   The examiner trusts the trade without trusting the broker-dealer and without seeing the rest of the book. This is Invariant 2 (verifiable partial disclosure) in operation.

4. **A compliance auditor verifies the accountability side.** Separately, an internal auditor with access to the composition's records asks: *was this disclosure recorded and attributed?* The auditor calls `verify_ledger(disclosure_id = "disc-2210", original_event_payloads)`:

   - `binding = bound` — the `ledger.disclosure.disclosed` event `ev_5005` carries `data.disclosure_id = "disc-2210"`, confirmed by the substrate read (Invariant 1); the enumeration found that event and no other, and the `disclosure_to_event` index names the same one.
   - `attestation_verification = verified` — `read_record("ev_5005")` names its position and covering range, the auditor's original_event_payloads supplies every payload in that range keyed by `sequence_number`, and `AuditTrail.verify_record("ev_5005", <the range's payloads>)` confirms the disclosing officer's credential and the seal over the disclosure event.
   - `retention_state = Retained`.

   The two verification surfaces answer two different questions: [Verify Disclosure] (anyone holding the bundle) proves the *subset is genuine*; [Verify Ledger] (an auditor with the records) proves the *disclosure was accounted*. Neither constituent answers either alone.

### Healthcare — accounting of disclosures under HIPAA section 164.528

A covered entity keeps each patient's billing-disclosure ledger in this composition. Every time PHI (Protected Health Information) is disclosed to a payer, a public-health authority, or a business associate, the entity calls [Disclose Subset] naming the disclosed billing entries, the recipient, and the authority (`{ type: regulatory, reference: "HIPAA §164.512(b)" }` for public-health reporting; `{ type: consent, reference: "<consent-id>" }` for patient-authorized sharing). When the patient exercises their section 164.528 right to an accounting of disclosures, the entity calls read against the Selective Disclosure records filtered by `subject_ref = <patient>`: the result is every disclosure — date, recipient, scope, authority — each provable, the date being the admission's (Term disclosure instant). The call also carries the purpose and, where known, the recipient's address, which the intent and the outcome event keep beside the accounting record's fields (45 CFR 164.528(b)(2)). Because each disclosure is also a `ledger.disclosure.disclosed` event (Invariant 1), the accounting is itself immutable, attributed, and tamper-evident — a property section 164.528's accounting obligation needs but the plain Selective Disclosure atom cannot supply alone.

### Clinical-trial submission ledger under 21 CFR Part 11

A sponsor records each electronic submission to a regulator as a [Record Entry] in a 21 CFR Part 11 submission ledger (attributable, contemporaneous, original, accurate — ALCOA — satisfied by the Audit Trail substrate). When the sponsor discloses a defined subset of the submission record to an inspector or an IRB (Institutional Review Board), [Disclose Subset] produces both the accountable disclosure record and the partial-disclosure proof for exactly the disclosed documents, leaving the remainder of the submission sealed and unrevealed. The inspector verifies the disclosed subset against the published seal; the sponsor's disclosure log answers *what was shown, to whom, under what authority* provably.

### Rejection path — empty or unknown subset

A caller attempts to disclose with no entries: `disclose_subset(disclosed_entry_ids = {}, …)` → `rejected(invalid-request)` at validation (Primitive policy 3); nothing is written to the ledger or the accounting records. A caller names an entry id that is not a ledger entry — a fabricated id, or the `event_id` of a `ledger.disclosure.disclosed` event rather than a `ledger.entry` event: `disclose_subset(disclosed_entry_ids = {"ev_5005"}, …)` → `rejected(unknown-entry)` naming `ev_5005` (it is a disclosure event, not a ledger entry); nothing is written. The membership test (every id resolves to a `ledger.entry` event) runs *before* the irreversible Selective Disclosure write, so an invalid subset never produces a disclosure-accounting record.

### Rejection path — the audit trail refuses the outcome (the orphan)

The compliance officer calls [Disclose Subset] with a valid subset. The open lands the intent and the commit succeeds: `SelectiveDisclosure.record(...)` → `disc-2211` (Selective Disclosure records are immutable once committed). The close fails: the append of the outcome gives no answer, `AuditTrail.record_action(ledger.disclosure.disclosed, …)` answers recording-failure carrying step-3, which the protocol reads as a lost reply (Durable Intent Primitive policy 32a), the close reads it back by the invocation id and finds nothing, and the close returns `recording-failure(outcome)`. The intent committed at the open and the accounting record at the disclosure write; the outcome does not. The composition returns `rejected(recording-failure(outcome, inv-9c4))` — the position telling the officer the accounting record exists and the action must not be re-run, and the invocation by which the officer finds its outcome once the sweep lands it. The result, once the record is no longer young, is an **orphan**: a Selective Disclosure record (`disc-2211`) with no `ledger.disclosure.disclosed` record (and consequently no `disclosure_to_event` entry — the missing record is the orphan's defining lack; the index merely reflects it). Its intent stands open, and Recoverable Invocation's sweep closes it: once the intent is past its examine edge, a run takes the same critical section, probes the accounting records for the act key at the intent's instant, finds `disc-2211`, and writes `ledger.disclosure.recovery_intended` and then the outcome under the recovery identity, `recovery = true`, the officer carried as the acting actor reference. The next reconciliation run writes the binding. Had the database answered two records for that key and instant, the sweep would have chosen neither and written `ledger.disclosure.escalated` naming both, and [Verify Ledger] would answer `binding-escalated` until an operator resolved it.

### Retention horizon — a disclosure event reaches its lawful end

Years later, the `ev_5005` disclosure event from the walkthrough reaches the end of `ledger_retention_policy` and is lawfully purged (Defensible Retention's cascade on the audit instance, which ends the event through Audit Trail's record_destruction): its payload — `data.disclosure_id` included — is unreadable, and the substrate's destruction record keeps only `(ev_5005, a_5005)`, off which `action_ref = ledger.disclosure.disclosed` and the discloser still read. The Selective Disclosure record `disc-2210` survives — its records are not governed by that policy — and so does the composition's own index entry `disclosure_to_event[disc-2210] = ev_5005`, the purged half that is truth-bearing (Composition state). An auditor later calls `verify_ledger("disc-2210", …)`: the rebuild read finds no live `ledger.disclosure.disclosed` event, the index entry resolves `ev_5005` to a `Purged` retention record and a destruction record whose attestation names `ledger.disclosure.disclosed`, and the action returns `binding = binding-purged`, `attestation_verification = failed-verification(purged)`, `retention_state = Purged` — honest destruction, distinguishable from a `binding-gap`, exactly Invariant 1's retention-horizon arm. Nothing is surfaced as a finding; nothing is wrong.

### Regulated adversarial scenarios

Three scenarios the composition must survive in regulated contexts:

**Regulator audit — "produce the accounting of disclosures, and prove each is genuine" (HIPAA section 164.528 / SEC Rule 17a-4).**

A regulator queries the disclosure-accounting surface for a subject (a patient under section 164.528, an account under 17a-4). The system calls read against the Selective Disclosure records filtered by subject_ref, returning every disclosure — date, recipient, scope, authority. For any disclosure the regulator wishes to verify, the system calls `verify_ledger(disclosure_id, original_event_payloads)`:

- `binding = bound`: by Invariant 1 (binding bijection), every disclosure record produced by the composition has exactly one corresponding `ledger.disclosure.disclosed` event. A disclosure cannot appear in the accounting without its immutable, attributed, sealed ledger event.
- `attestation_verification = verified`: by Invariant 3 (immutable, attributed, retention-governed ledger), the disclosure event is attributed to the disclosing actor's verified credential and covered by a seal.
- `retention_state = Retained` (or `Purged` with an honest retention record for lawfully expired entries).

The accounting and its proof are provable. Invariants 1, 3, and 4 are the structural basis.

**Disputed transaction / data-subject request — "prove this disclosed trade subset is authentic without revealing my other trades" (GDPR Article 15).**

A data subject (or a counterparty) was shown a subset of the ledger and challenges it: either (a) the disclosed entries were not genuine ledger entries, or (b) showing them exposed or compromised the undisclosed remainder. The recipient — holding only the disclosed entries, the verification_bundle, and the published ledger_seal_reference — runs [Verify Disclosure]:

- Claim (a): per-entry `authenticity = authentic`, resting on Invariant 2 and Audit Trail Invariant 3 (integrity coverage). The inclusion proof checks each disclosed entry against the published seal; an altered or fabricated entry returns altered or not-in-ledger. The recipient verifies authenticity *without trusting the discloser* — the proof is self-contained against the seal (conditional on the seal-publication obligation: the recipient's ledger_seal_reference must be independently obtained, or the proof is self-contained against whatever ledger the discloser handed them — see the externally-clearable checks).
- Claim (b): `confidentiality_preserved = true`, resting on Invariant 2's zero-knowledge-of-complement obligation. The bundle reveals nothing about the count, content, or position of the undisclosed entries beyond what the published seal inherently commits to. The GDPR Article 15 right to one's own disclosed data is satisfied *without* a parallel breach of every other data subject whose entries share the ledger.

The disputed claim has no structural basis on the authenticity axis: claim (a) is checkable by the challenger themselves against the published seal (Invariant 2, authenticity half). Claim (b) — confidentiality of the remainder — rests on the audited mechanism's zero-knowledge-of-complement property: `confidentiality_preserved` is self-reported, and its independent assurance is the deployment's security review of the mechanism (the externally-clearable check), not a verdict the challenger recomputes. The spec does not overclaim claim (b) as recipient-recomputable.

**Breach or incident investigation — "is every disclosure accounted, and is any disclosure orphaned?"**

An incident responder suspects that a disclosure occurred without being recorded, or that a disclosure record was tampered with. The responder runs the binding-bijection audit (Invariant 1) across the ledger and the accounting records:

- For every Selective Disclosure record produced by the composition, confirm a `ledger.disclosure.disclosed` event exists whose `data.disclosure_id` points back (the authoritative substrate read; `disclosure_to_event` accelerates it as a derived index). A disclosure record with no such event is an **orphan** — an outcome the audit trail refused, whose intent Recoverable Invocation's sweep closes inside the instance's closure window, by a recovered outcome or by an escalation an operator resolves; an orphan found here past that window with no closing on its invocation is a conformance failure, not a transient, and one with no intent at all is a write-ownership finding. A recovered binding is distinguishable by its `recovery` field and its attester.
- For every `ledger.disclosure.disclosed` event, confirm its `data.disclosure_id` resolves to a Selective Disclosure record. A `ledger.disclosure.disclosed` event naming a disclosure_id absent from the disclosure records is the inverse orphan.
- For the disclosure events themselves, walk the Audit Trail seal records in `sealed_at` order (inherited from the substrate's breach-forensics scenario): the most recent seal that verifies end-to-end and the first that returns `failed-verification(seal-proof-invalid)` bound the forensic window during which a disclosure event may have been tampered with.

The binding bijection is what makes "every disclosure is accounted" a checkable property rather than a hope; the orphan is exactly the reachable bad state Check 1.2 names.

---

## Generation acceptance

An implementation is acceptable — in the regulator-acceptance sense — when the checks below are provable to an external auditor given the binding index, the Selective Disclosure records and the Audit Trail substrate's records. Every enumeration of ledger events below runs through the ledger enumeration, never through a query the substrate routes to Reverse Index.

### Conformance checks

```
Check 1.1: An auditor MUST read EVERY accounting record against the outcome events (Reconciliation 6).
Check 1.2: An auditor MUST resolve EVERY accounting record carrying no live outcome event, a young record excepted, to EXACTLY ONE OF binding-purged, binding-escalated, an open invocation inside the instance's closure window, an open invocation outside that window Escalation Check 3.3 exempts, an open invocation outside that window no check exempts, an aged record whose invocation's intent the horizon destroyed with no closing, which Sweep Invariant 7.3 excludes and Verdict 5 reads as binding-gap, a false closing, a write-ownership finding, or no class, a conformance failure (Verdict 3 through 5, Reconciliation 14, Reconciliation 33, Reconciliation 37).
Check 1.3: An auditor MUST read a young record as inconclusive (Reconciliation 4).
Check 1.4: An auditor MUST find EVERY outcome event's disclosure id carried by the accounting records (Invariant 1.4).
Check 1.5: An auditor MUST find no disclosure id two live outcome events carry at act quiescence (Invariant 1.3).
Check 1.10: An auditor MUST find EVERY outcome event's subject reference, recipient, scope, authority AND disclosure instant EQUALing the fields of the accounting record the outcome event's disclosure id names (Invariant 1.7).
Check 2.1: IF the partial disclosure capability EQUALS true THEN an auditor MUST find [Verify Disclosure] answering authentic for EVERY sealed disclosed entry a presented bundle covers, an entry the bundle marks entry-purged excepted, an entry the bundle marks unsealed excepted (Invariant 2.1).
Check 2.2: IF the partial disclosure capability EQUALS false THEN an auditor MUST find the bundle declaring the degradation (Invariant 2.3).
Check 3.1: An auditor MUST find EVERY ledger event attested AND placed in the Event Log sequence (Invariant 3.1).
Check 3.2: An auditor MUST find a passing verification for EVERY ledger event whose covering range the auditor presents (Invariant 3.1).
Check 3.3: An auditor MUST find EVERY ledger event under a retention record, an event unresolved in Audit Trail's compensation window for the event excepted (Invariant 3.4).
Check 4.1: An auditor MUST find [Disclose Subset] the composition's only disclosure surface (Wiring decision 3).
Check 5.6: An auditor MUST read a disclosure's disclosed set from the intent the outcome event names (Composition state 16).
Check 5.7: IF the record read answers Purged for an outcome event's intent THEN an auditor MUST read the disclosed set as unavailable carrying entry-set-purged (Composition state 16, Action wiring 55).
Check 6.1: An auditor MUST clear Audit Trail's Generation acceptance over the Audit Trail instance (Composes 5).
Check 6.2: An auditor MUST clear Selective Disclosure's Generation acceptance over the Selective Disclosure instance (Composes 5).
Check 6.3: An auditor MUST clear Recoverable Invocation's Generation acceptance over the act kind (Composes 5).
```

NOTE: EVERY check names the rule the check tests.

Term passing verification: verified | failed-verification carrying purged | unverifiable carrying partially-purged-coverage — the last being what the substrate answers for every Retained member of a range one member of which the horizon has destroyed.

### External checks

```
External check 1: An auditor needing a write-ownership finding's surfacing confirmed MUST read the deployment's finding surface AND reconciliation schedule (Reconciliation 14).
External check 2: An auditor needing an asserted authority's validity confirmed MUST read the authority's own pattern (Non-goal 1).
External check 3: An auditor needing a disclosure's permission confirmed MUST read the deployment's Consent AND Permissions records (Non-goal 1).
External check 4: An auditor needing the entry data's accuracy confirmed MUST read the host's source of the entry data (Primitive policy 13).
External check 5: An auditor needing the disclosed entries' correspondence to the subject confirmed MUST read the host's subject tagging (Non-goal 6).
External check 6: An auditor needing the partial disclosure capability AND complement confidentiality confirmed MUST read the deployment's security review of the mechanism (Invariant 2.2).
External check 7: An auditor needing the ledger seal reference's singularity AND the verifier's independence confirmed MUST read the deployment's seal publication (Capability requirement 37, Invariant 2.1).
External check 8: An auditor needing a backdated disclosure instant detected MUST read the recording instant Event Log stamped at the append of the outcome event beside the accounting record's disclosure instant, the payload instant never standing for the recording instant (Composes 11, Clock semantics 2; Selective Disclosure External check 3).
```

---

## Non-goals

```
Non-goal 1: The composition MUST NOT decide whether a disclosure is permitted.
Non-goal 2: The composition MUST NOT perform payload handling.
Non-goal 3: The composition MUST NOT guarantee at-most-once append.
Non-goal 4: A deployment needing at-most-once append MUST compose Idempotent Reservation over [Record Entry].
Non-goal 5: The composition MUST NOT suspend a purge of the ledger.
Non-goal 6: The composition MUST NOT validate a disclosed entry's correspondence to the subject reference.
Non-goal 7: The composition MUST NOT record an audit event for a query.
Non-goal 8: The composition MUST NOT disclose an outcome event as a subset.
Non-goal 9: The composition MUST NOT track an artifact's custody.
Non-goal 10: The composition MUST NOT adjudicate an erasure request against a retention obligation.
```

Term payload handling: retrieving, redacting or transmitting a disclosed payload.

Term accounting-horizon cover: a ledger retention policy aligned to the accounting horizon.

Term accounting horizon: the horizon a regime sets for an accounting of disclosures — HIPAA section 164.528's six years, for one.

NOTE: the owners — the deployment (Non-goal 2); the host (Non-goal 6, External check 5); an access-logging wrapper (Non-goal 7); [Chain of Custody](./chain-of-custody.md) (Non-goal 9); Erasure Coordination *(forthcoming)* (Non-goal 10).

---

## Edge cases

### Clock semantics

```
Clock semantics 1: The composition MUST read the Event Log sequence as the order of the ledger.
Clock semantics 2: The composition MUST NOT compare a payload instant with Event Log's recording instant.
```

### Concurrency

```
Concurrency 1: The composition MUST NOT serialize two disclosures carrying distinct act keys.
Concurrency 2: A verification bundle MUST name the seal the bundle anchors to.
```

### Retention asymmetry

```
Retention asymmetry 1: The composition MUST NOT bound the accounting records' retention.
Retention asymmetry 2: A deployment whose accounting horizon is regulated MUST declare an accounting-horizon cover.
```

### Cross-record consistency under partial failure

The intent commits at the open, ahead of the disclosure write, and cannot be rolled back (Execution Contract Database 3; Durable Intent Non-goal 1), so a disclosure whose later write fails leaves a state this section names and the protocol compensates.

```
Partial failure 1: A disclosure whose intent committed AND whose outcome event did not land MUST leave the invocation open for the sweep to resolve (Action wiring 52, Action wiring 54, Action wiring 68).
Partial failure 2: The reconciliation MUST read an accounting record no outcome event names as an orphan record (Reconciliation 14, Reconciliation 33).
```

### Degraded bundle

```
Degraded bundle 1: IF the partial disclosure capability EQUALS false THEN [Disclose Subset] MUST record the accounting record AND the outcome event.
Degraded bundle 2: IF [Verify Disclosure] receives a degraded bundle AND a ledger entry the bundle's seal covers IS NOT IN the disclosed entries THEN EVERY presented entry MUST carry unverifiable carrying whole-ledger-required.
Degraded bundle 3: IF [Verify Disclosure] receives a degraded bundle THEN confidentiality preserved MUST carry false.
Degraded bundle 4: IF [Verify Disclosure] receives a degraded bundle THEN the overall verdict MUST carry disclosure-unverified carrying degraded-bundle.
Degraded bundle 5: IF the partial disclosure capability EQUALS false THEN [Disclose Subset] MUST carry a degraded bundle as the verification bundle.
```

---

## Terms

Each `[Term]` marker above links to its term entry here; a term entry states what the concept *is*, in plain English, and its **Kind**, and — for a Field, a Parameter or a wire Member — carries the one **Projection** line where the concrete name stays visible on the pattern. The composition's own concepts are its actions — [Record Entry], [Disclose Subset], [Verify Disclosure], [Verify Ledger] and [Reissue Bundle]; the [Verification Bundle] and the [Confidentiality Preserved] assertion; the binding verdicts ([Bound], [Binding Duplicate], [Binding Purged], [Binding Escalated], [Binding Gap]); the authenticity verdicts ([Authentic], [Altered], [Not In Ledger]); and its own refusal, [Unknown Entry]. The binding bijection and verifiable partial disclosure are structural properties, not data. The deployment settings keep their wire spellings in configuration — `ledger_retention_policy`, `seal_cadence`, `disclosure_completion_bound`, `commit_round_trip`, `probe_round_trip`, `disclosed_entry_ids_cap`, `application_actor_ref`, `application_credential`, `tamper_evidence_supports_partial_disclosure` — and the binding index its own in an implementation, `disclosure_to_event`; the pattern names each in English where it declares it. *(annotation.md Terms registry; representational only — it changes no guarantee, invariant, or behavior of the composition above.)*

### Vocabulary

Term actors: the composition; the constituents; the host; the reconciliation; the sweep; an operator; a deployment; a regulated deployment; an auditor; a caller; a discloser; a recipient; an invocation; a validated entry; a landed entry; a validated disclosure; an admitted disclosure; an accounted disclosure; a yielded disclosure; a landed disclosure; a found reissue; a found ledger verification; a bound ledger verification; a read-only action.

Term records: the ledger entries the composition records through the audit write; the intents, outcome events, refusals, recovery intents and escalations Recoverable Invocation writes for the act kind — each an Event Log event carrying one action reference below; the accounting records the composition writes through the disclosure write; and the binding index's entries.

Term record verbs: EQUAL, adjudicate, adopt, alert, answer, append, attest, bind, bound, call, carry, change, check, classify, clear, compare, compensate, compose, construct, decide, declare, disclose, duplicate, examine, expose, fall, find, guarantee, inherit, inject, inspect, interpret, join, keep, key, leave, mark, match, name, normalize, open, override, pair, pass, perform, persist, pre-check, proceed, provision, re-derive, re-read, reach, read, rebuild, record, refuse, release, remove, reorder, require, resolve, rest, retry, reveal, route, run, select, serialize, serve, set, stamp, start, store, supersede, supply, suspend, take, track, validate, verify, write.

Term value sets: action reference = ledger.entry | ledger.disclosure.intended | ledger.disclosure.disclosed | ledger.disclosure.refused | ledger.disclosure.recovery_intended | ledger.disclosure.abandoned | ledger.disclosure.escalated. authenticity = authentic | altered | not-in-ledger | unverifiable. unverifiable reason = unsealed | entry-purged | bundle-malformed | whole-ledger-required | seal-mismatch. attestation verification reason = purged | payload-not-supplied | partially-purged-coverage | the substrate's own. bundle unavailable reason = entry-set-purged | the construction's own. overall verdict reason = no-entries-presented | degraded-bundle | confidentiality-not-preserved | entries-not-authentic | an entry's own. The rest are declared where the section that owns each declares it: position, binding verdict, disclosure refusal.

Term bounds: disclosure completion bound (disclosure_completion_bound), commit round trip (commit_round_trip), probe round trip (probe_round_trip), disclosed entries cap (disclosed_entry_ids_cap), ledger horizon (ledger_retention_policy), reconciliation run bound (reconciliation_run_bound), settling period (settling_period).

Term cadences: seal cadence (seal_cadence); the sweep cadence is Recoverable Invocation's.

Term qualifiers: migrated — rewritten in GRACE lang v0.61 (2026-09-24).

Term terms: accounting horizon, attestation verification, retention state, bundle construction, verification routine, degraded bundle, index-unavailable, no answer, read-failed, binding index read, ledger event, reconciliation run bound, escalation reach, settled escalation reach, examine reach, whole covering range, settling period, membership check, entry-unconfirmed, store-unavailable, invocation pair, append step, write-ownership finding, finding surface, settling closing, unsettled escalation, composition, constituents, transitive atoms, ledger enumeration, record read, audit write, verification, disclosure write, disclosure read, ledger namespace, act kind, disclosure binding, act key, commit partition, disclosure probe, disclosure id, binding index, binding, ledger entry, outcome event, intent, disclosed set, live binding, purged binding, binding rebuild, ledger retention policy, ledger horizon, seal cadence, disclosure completion bound, commit round trip, sweep cadence, probe round trip, disclosed entries cap, recovery identity, accounting records, partial disclosure capability, invocation id, seam, now, entry data, actor reference, disclosed entry ids, subject reference, recipient, scope, authority, maximal envelope, caller string, pre-append step, retention step, invalid-request step, position, entry id, disclosure result, disclosed entries, ledger seal reference, disclosure proof, original event payloads, accountability proof, results, validated entry, landed entry, validated disclosure, admitted disclosure, invocation open, invocation close, invocation refusal, invocation yield, invocation read, sweep, intent data, outcome data, disclosure refusal, accounted disclosure, yielded disclosure, landed disclosure, disclosure instant, payload instant, found reissue, found ledger verification, bound ledger verification, covering range, read passthrough, read-only action, reconciliation, young record, aged record, orphan record, discloser, recovered outcome, escalated closing, record's invocation, binding verdict, live outcome event, passing verification, payload handling, accounting-horizon cover, entry read-back, not-known, false closing, linked outcome event.

Term cited: Execution Contract Conformance 8 — the recursive inheritance of a constituent's guarantees. Execution Contract Logic confinement 7 — the clock's guarantees are the deployment's. The section titled Composition state in `execution-contract.md` — the derived-index classification. The section titled Substrate composition invocation in `execution-contract.md` — the mechanism-capability residual and the multi-instance topology. The section titled Logic Confinement Principle in `execution-contract.md` — the seam. The section titled Compositions of compositions in `spec-format.md` — the transitive atoms. record_action, read_record, verify_record, payload cap, sealed through, unsealed tail, step-2, step-3, step-4, invalid-credential, invalid-request, recording-failure, verified, failed-verification, purged, partially-purged coverage, quiescence, Retained, Purged, Deletion Record, verify-time presentation: Audit Trail. reference length cap: Audit Trail. record, read, disclosure id, subject reference, recipient, scope, authority, invalid-request, unknown-authority-type, storage-failure, invalid-query: Selective Disclosure. open, close, refuse, yield, read_invocation, reconcile, resolve, critical section, invocation completion bound, closure window, examine window end, service identity, outcome envelope, pairing datum, commit fence, retry terminus, recovery, acting actor reference, intent event id, cause, act-in-flight, section-unavailable, journal-unavailable, already-accounted, clock allowance, pause bound, horizon edge, act quiescence, supersedes, outcome action reference, constituent code, reply, run bound, journal write bound: Recoverable Invocation. read, invalid-query: Event Log. verify, seal: Tamper Evidence. unverifiable, compensation-window: Shared vocabulary.

Term composing patterns: [Consent](../atoms/consent.idd); [Permissions](../atoms/permissions.idd); [Defensible Retention](./defensible-retention.md); [Idempotent Reservation](./idempotent-reservation.md); [Duplicate Prevention](../atoms/duplicate-prevention.idd); [Chain of Custody](./chain-of-custody.md).

#### Record Entry

The composition action that appends one entry to the ledger — a single `AuditTrail.record_action` (`ledger.entry`) producing an immutable, attributed, sealed, retained event. Returns the `entry_id` (the Audit Trail `event_id`).

Kind: Operation

#### Disclose Subset

The composition's defining action: record that a named subset of ledger entries was disclosed to a recipient under an authority, and produce the [Verification Bundle] by which the recipient can independently verify that subset. Three records in order, under Recoverable Invocation's protocol: the intent that authenticates the discloser, then the Selective Disclosure record and the immutable `ledger.disclosure.disclosed` record — the two truth-bearing writes the binding bijection pairs (Invariant 1).

Kind: Operation

#### Verify Disclosure

The recipient-side emergent verification: given the disclosed entries, the [Verification Bundle], and the published ledger-seal reference, check each entry's authenticity ([Authentic] / [Altered] / [Not In Ledger] / unverifiable) and whether the undisclosed remainder stayed hidden ([Confidentiality Preserved]) — *without* access to the undisclosed contents. Total: always returns a `disclosure-proof`, never a rejection.

Kind: Operation

#### Verify Ledger

The accountability-side verification, run by an auditor with access to the composition's records: given a disclosure_id, resolve whether the disclosure is bound to exactly one immutable, attributed, sealed, retained ledger event — [Bound], [Binding Duplicate] (a second writer — a finding), [Binding Purged] (lawfully destroyed at its retention end), [Binding Escalated] (the sweep could not write the outcome and said why), or [Binding Gap] (a finding). Returns an `accountability-proof`.

Kind: Operation

#### Reissue Bundle

The read-only action that re-derives the [Verification Bundle] for a committed disclosure from the seal material and the disclosed set its sealed intent records — the recovery path for a bundle whose construction failed or was lost. A disclosure whose intent is purged yields the bundle unavailable, never one built from a set no sealed record asserts.

Kind: Operation

#### Verification Bundle

The composition-introduced subset-proof artifact [Disclose Subset] produces and [Verify Disclosure] checks — an independently verifiable proof that each disclosed entry is a genuine, unaltered ledger entry covered by the seal, without exposing the undisclosed remainder. No constituent produces it (Tamper Evidence verifies whole record-sets); it is emergent here, pending a forthcoming Subset Proof atom. Realized as Merkle inclusion proofs, an accumulator witness, or a signed package — the composition requires the capability, not any form.

Kind: Type
Role: the independently-checkable subset proof

#### Confidentiality Preserved

The `disclosure-proof` field asserting that the [Verification Bundle] and disclosed entries reveal nothing about the count, content, or position of undisclosed entries beyond what the seal reference inherently publishes — the structural "the remainder stays undisclosed." Self-reported by the verification routine, its trustworthiness resting on a security review of the mechanism's zero-knowledge-of-complement construction (an externally-clearable check), not on recomputation from the records.

Kind:       Field
Field of:   the disclosure proof
Role:       the remainder-stays-hidden assertion
Projection: confidentiality_preserved

#### Bound

The [Verify Ledger] binding verdict when the disclosure resolves to exactly one live, immutable, attributed, sealed ledger event whose `data.disclosure_id` matches — the bijection holds within the retention lifetime.

Kind:       Member
Member of:  the accountability binding
Role:       Binding verdict
Projection: bound

#### Binding Duplicate

The [Verify Ledger] binding verdict when more than one live `ledger.disclosure.disclosed` event names the disclosure — a second writer the one-writer rule forecloses, reported with every event id rather than resolved by choosing one.

Kind:       Member
Member of:  the accountability binding
Role:       Binding verdict
Projection: binding-duplicate

#### Binding Purged

The [Verify Ledger] binding verdict when no live `ledger.disclosure.disclosed` event names the disclosure but the composition's own index still binds it to an `event_id` whose `Purged` retention record attests the event's honest destruction at its retention end (Invariant 1's retention-horizon arm) — lawful and distinguishable from a gap, not a finding.

Kind:       Member
Member of:  the accountability binding
Role:       Binding verdict
Projection: binding-purged

#### Binding Gap

The [Verify Ledger] binding verdict when no ledger event and no honest-destruction record name the disclosure — a recorded disclosure with no ledger event. Never a steady state under a conforming implementation (Sweep Invariant 4.2); a high-priority finding once the record's invocation is past the instance's closure window.

Kind:       Member
Member of:  the accountability binding
Role:       Binding verdict
Projection: binding-gap

#### Binding Escalated

The [Verify Ledger] binding verdict when no live ledger event names the disclosure but a `ledger.disclosure.escalated` record stands as the closing of the record's invocation: the sweep reached the act and could not write its outcome — more than one candidate in the database, a database that did not show the act when probed, or an outcome the substrate refuses outright — and recorded the cause. A finding with a lawful standing state, superseded by [Bound] when an operator's outcome names it.

Kind:       Member
Member of:  the accountability binding
Role:       Binding verdict
Projection: binding-escalated

#### Authentic

The [Verify Disclosure] per-entry authenticity verdict: the entry is a genuine, unaltered ledger entry covered by the seal.

Kind:       Member
Member of:  the per-entry authenticity
Role:       Authenticity verdict
Projection: authentic

#### Altered

The [Verify Disclosure] per-entry authenticity verdict: the entry does not match what the seal committed to.

Kind:       Member
Member of:  the per-entry authenticity
Role:       Authenticity verdict
Projection: altered

#### Not In Ledger

The [Verify Disclosure] per-entry authenticity verdict: the [Verification Bundle] does not place the entry under the seal.

Kind:       Member
Member of:  the per-entry authenticity
Role:       Authenticity verdict
Projection: not-in-ledger

#### Unknown Entry

The [Disclose Subset] rejection when a named subset id resolves through the record read to no `ledger.entry` event — an unknown id, or any other event, a `ledger.disclosure.disclosed` outcome included — naming every failing id, deterministically.

Kind:       Member
Member of:  the disclose-subset rejection
Role:       Rejection
Projection: unknown-entry

<!-- Term registry — shortcut-reference definitions. These produce no visible
     output; each resolves a [Term] marker to its term entry heading above (kramdown
     auto-generates the heading anchors on GitHub Pages). Standard CommonMark /
     kramdown; no plugin required. -->

[Record Entry]: #record-entry
[Disclose Subset]: #disclose-subset
[Verify Disclosure]: #verify-disclosure
[Verify Ledger]: #verify-ledger
[Reissue Bundle]: #reissue-bundle
[Verification Bundle]: #verification-bundle
[Confidentiality Preserved]: #confidentiality-preserved
[Bound]: #bound
[Binding Duplicate]: #binding-duplicate
[Binding Purged]: #binding-purged
[Binding Gap]: #binding-gap
[Binding Escalated]: #binding-escalated
[Authentic]: #authentic
[Altered]: #altered
[Not In Ledger]: #not-in-ledger
[Unknown Entry]: #unknown-entry

## Standards references

This composition is the structural form of the immutable-ledger-with-accountable-disclosure requirement across its canonical domains:

- **SEC (US Securities and Exchange Commission) Rule 17a-4 (Records to be preserved by certain exchange members, brokers, and dealers)** — requires broker-dealer transaction records to be preserved in a non-rewriteable, non-erasable form and produced, in whole or as a defined subset, on demand for an examiner. Invariant 3, an append-only attributed log under Event Log, holds the non-rewriteable form, Tamper Evidence detecting a rewrite and preventing none, and the non-erasable form is the retention policy's and Audit Trail's structural form composed with Storage Tier *(forthcoming)*; [Disclose Subset] + [Verify Disclosure] (Invariant 2) is the structural form of producing a verifiable *subset* to an examiner without exposing the rest of the book; the configured `ledger_retention_policy` satisfies the six-year (first-two-years-accessible) lifetime requirement.

- **HIPAA (US Health Insurance Portability and Accountability Act) section 164.528 (Accounting of disclosures of protected health information)** — requires a covered entity to give an individual an accounting of disclosures of their PHI: date, recipient, the recipient's address where known, scope, and purpose, each provable, the date being the admission's (Term disclosure instant). The Selective Disclosure records answer the accounting query (read by subject_ref); the binding bijection (Invariant 1) makes each accounted disclosure itself immutable, attributed, and tamper-evident — the property section 164.528 needs but plain disclosure accounting cannot supply alone.

- **21 CFR (US Code of Federal Regulations) Part 11 (Electronic records and electronic signatures)** — requires electronic records submitted to a regulator to be attributable, contemporaneous, original, and accurate (ALCOA), with disclosures to the agency themselves recorded. The four-atom Audit Trail stack supplies ALCOA over every ledger entry; [Disclose Subset] records each disclosure to the agency as an attributed, sealed `ledger.disclosure.disclosed` event.

- **GDPR (EU General Data Protection Regulation) Article 15 (Right of access by the data subject)** — a data subject may demand to know what data was disclosed and to which recipients. The Selective Disclosure records are the source for the recipients-and-scope answer; [Verify Disclosure] additionally lets the subject independently confirm a disclosed subset is genuine *without* the controller exposing every other subject's entries on the shared ledger (Invariant 2's confidentiality half).

- **W3C Verifiable Credentials Data Model and the selective-disclosure / BBS+ (a pairing-based signature scheme supporting selective disclosure of signed messages) proof literature** — the standards surface for cryptographically proving a *subset* of a set of claims authentic while withholding the remainder. This composition's verification_bundle and [Verify Disclosure] are the composition-layer form of this capability; the W3C (the World Wide Web Consortium) VC (Verifiable Credentials) selective-disclosure mechanisms (and accumulator / Merkle-inclusion-proof constructions) are *typical realizations* of Invariant 2's behavioral obligation, named in rationale only — this composition requires the capability, not any particular proof system, exactly as Tamper Evidence is mechanism-neutral.

- **GDPR (EU General Data Protection Regulation) Article 17** — the right to erasure. An erasure request colliding with a retention obligation over the ledger is a composed Erasure Coordination pattern's decision, inherited from Audit Trail Non-goal 6, not this composition's (Non-goal 10).

This composition inherits the broader standards compliance of its constituents:

- Through **Audit Trail** (and its transitive atoms Event Log, Actor Identity, Tamper Evidence, Retention Window): SOX (Sarbanes-Oxley Act) section 802 record retention, HIPAA section 164.312(b) audit controls, PCI DSS (Payment Card Industry Data Security Standard) Requirement 10, 21 CFR Part 11 electronic records, ISO/IEC (International Organization for Standardization / International Electrotechnical Commission) 27001 clause A.12.4 logging and monitoring, GDPR Articles 30 and 32, and the full Audit Trail standards inheritance. Deployments composing this composition receive these as the substrate's contribution; they are framed as inherited, not as this composition's own primary anchors.

- Through **Selective Disclosure**: GDPR Article 15(1)(c) and Article 30, HIPAA section 164.528, and SEC Rule 17a-4 at the disclosure-accounting layer. This composition lifts these to the immutable-and-independently-verifiable form those standards actually require but that Selective Disclosure alone — which records that a disclosure occurred but seals nothing — cannot satisfy.

---

## Status

`doing` — see the Ledger.

<details markdown="block">
<summary>
    <h2 id="ledger" style="display: inline-block; margin-left: 1.5rem;">Ledger</h2>
</summary>

```
status: doing
formal: verified — vote yes: the binding bijection, the order of the two writes and the horizon arithmetic; re-derived 2026-10-19 over what is this page's own, against Recoverable Invocation's contracts, which that page's model proves, in place of immutable-ledger.tla + 1 twin of 2026-06-10, again 2026-10-21 under Execution Contract Store 1, and again 2026-11-22 under Execution Contract Database 3 (the intent committed at the open ahead of the accounting write, in place of the one transaction of 2026-10-21) and Scott's rulings of 2026-11-22: immutable-ledger.tla + 6 twins + 5 probes (the binding, Invariant 1.3, 1.4 and 4.1, its one-to-one binding, Capability requirement 28 and 34, the disclosure probe's four answers, each holding with the accounting write in flight past its invocation's step, three invocations over two act keys sharing a subject and a recipient, -probe-falseclosing reaching an abandonment the write in flight lands under, -buggy-split retired as the page's reading; 383,929 states), immutable-ledger-rebuild.tla + 9 twins + 6 probes (the binding index written every run by merge and the horizon, Invariant 1.6, Reconciliation 1 through 3 and 28 through 31, Composition state 5, 9, 18, 19 and 20 and Verdict 1, 1a and 3 over a purged binding beside a linked outcome event or an unlinked duplicate, Capability requirement 33, a run that may die; 234,656 states, no time horizon), immutable-ledger-reconcile.tla + 11 twins + 7 probes (the reading of two stores, Reconciliation 4, 6, 7, 14, 27, 29, 32, 33, 34 and 38, the resolve of a false closing under the recovery identity naming it in supersedes and the alert on a refused resolve, Capability requirement 29 and 31, the aged edge carrying Inv_R14 again with the write in flight; 331,349 states, no time horizon); the rebuild model found Capability requirement 33 budgeting no dead run, the reconcile model the aged edge an allowance and a run bound short (2026-10-09-m), both cured on the page the day they were found; immutable-ledger.als + 15 twins (the static data model, 2026-11-12, re-derived 2026-11-22: Invariant 1.3, 1.4 and 1.7 (with Check 1.10), Composition state 16 (with Check 5.6), Check 5.7 (with Action wiring 22, 23, 55 and 62), the disclosure probe's committed answer, Verdict 1, 1a and 2 (with Action wiring 28 through 30), Verdict 1 through 5 with 1a giving every disclosure id one verdict, Verdict 3, 4 and 15 (with 5), Action wiring 33 through 37 (with 67 and 71), Reconciliation 14, 33 and 38 and Check 1.2 checked on every state the open, the disclosure write, the close, the sweep's and an operator's closings, the binding's writes and the last reconciliation run can leave, Invariant 1.3, 1.4, the probe and Reconciliation 14 a cross-check with the TLA+ models; nothing testable in Alloy for Invariant 2.1 through 2.3 (the proof mechanism's capability: the bundle is an answer no record keeps, and [Verify Disclosure] reads no record) and Action wiring 38 and 39 (a relay of the verification's own answer); Invariant 1.6, 4.1 and Capability requirement 34 left to the TLA+ models (each holds by an order no record keeps); Check 1.2 holds only under four premises the page does not state, each an open line or a TLA+ check already: no record written outside the composition copies an intent's act key and disclosure instant (2026-10-19-d), no false closing outlives its intent (2026-10-19-e), no outside record is aged on arrival (2026-10-19-g), and Invariant 1.6; and the model shows that an outside record copying an intent whose own write never applied is recovered as that intent's disclosure and read bound with no finding, the pairing datum unable to tell the two writers apart (Composes 11), and that Reconciliation 33's refusal arm is reached only through such a copy, its resolve then always refused, Recoverable Invocation resolve 9 landing already-accounted for an invocation a refusal names, so that arm is only Reconciliation 38's alert); owed, from the open lines of 2026-11-22: Reconciliation 28's record read answering unreadable, 35, 36 and 37, and a twin for Reconciliation 39 (no alert on a resolve that succeeds, written on 2026-11-22 after the models for the ruling's reading that no rule had stated), which no model reads yet (the rebuild model has no record read, the reconcile model no failing finding-surface write, no read timed against the run bound but a read that fails, and no outcome carrying another disclosure id); coverage 2026-11-10 (unit formal: more coverage for the yes votes), 2026-11-12: owed rows: Capability requirement 33; Check 1.1, 1.3; Composes 10, 11, 2026-10-21
last gate: 2026-11-23 — Final Critique 22, a delta round, frozen at 469eeed — foundational count 6, not clean, no sample; 2026-11-23 — Final Critique 21, a full round, frozen at 549717d — foundational count 9, not clean, no sample; 2026-11-22 — Scott's rulings of 2026-11-22 7:01 AM Central applied (not a round): the two readings of a purged binding stated once (Composition state 5, 19, 20, Verdict 1, 1a, 3, Term linked outcome event) and the reconciliation resolves a false closing through Recoverable Invocation's resolve under the recovery identity (Reconciliation 27, 33, 38); open lines 2026-10-09-i, 2026-10-09-q and 2026-10-19-e closed; the next round is a full round; 2026-11-06 — Final Critique 20, a delta round, frozen at 13edae6 (read for Recoverable Invocation's cures, Final Critique 34 and 35) — foundational count 0, clean, one sample; 2026-11-06 — Final Critique 19, a delta round, frozen at ef1f25a — foundational count 0, clean, one sample; 2026-11-04 — Final Critique 18 — foundational count 9, not clean, no sample

retired labels: 93, listed in [the history](immutable-ledger.hist.md)
open: none
```

</details>

<details markdown="block">
<summary>
    <h2 id="decisions" style="display: inline-block; margin-left: 1.5rem;">Decisions</h2>
</summary>

Decisions are kept in [the pattern's history](./immutable-ledger.hist.md#decisions), one dated entry for each turn the pattern took; everything smaller lives in the commit that made it: `git log -- compositions/immutable-ledger.md`.

</details>

NOTE: End of Immutable Ledger with Selective Disclosure.
