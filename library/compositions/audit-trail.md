---
title: Audit Trail
id: 21
audience: common
nav_order: 3
---

# Audit Trail

<details markdown="block">
<summary>Table of contents</summary>
1. TOC
{:toc}
</details>

**Frozen** (2026-11-29): this pattern takes no more review rounds and dissolves into atoms and bonds after 1.0.0; where an atom's page differs, the atom is right.

## Summary

Audit Trail answers, all at once, the four questions a regulator or investigator asks about any consequential action: what happened, who authorized it, has the record been altered, and was it kept long enough? It is a composition — a pattern built by wiring simpler patterns together, adding no new building block of its own — and it wires four of them into one record that can be searched: an append-only event log (what happened), cryptographic attribution tying each event to the person or system that performed it (who), tamper-evident sealing that makes any change to an event after it is sealed detectable (has it been altered), and a retention policy that fixes how long records are kept (kept long enough). None of the four answers the whole question alone; wired together, each successful recording logs, attributes and places its event under retention at once, the event is then sealed on the schedule the organization running it sets, and, while its records can be read, a question about any event it recorded gets a definite answer that tells a lawfully destroyed record from a missing one.

None of the four patterns, as this composition wires them, ever deletes a record of its own, which is what makes them trustworthy, so the end of a record's life is not a deletion: when the retention period has lawfully ended, the composition ends the retention record, marks on the seal that covers the record exactly which of the records the seal protects were destroyed, and keeps the proof of what was destroyed, while the destruction of the stored content, and the decision to ask for it, are [Defensible Retention](./defensible-retention.md)'s, which hands that destruction to the method of destruction the organization running it has declared. What survives is the proof that the record existed and was destroyed lawfully, which is what the regulator asks for.

Audit requirements for financial controls, healthcare access, cardholder data and broker-dealers rest on this structure, and other patterns in the library build on it for their own audit records.

---

## Intent

<details markdown="block">
<summary>WHY</summary>

Every regulated system carries the same obligation: when the auditor arrives, the system must answer four questions about any action of consequence — what happened, who authorized it, has the record been altered, and was the retention obligation honored — for any record, on demand, over the regulatory horizon. Each question maps onto one of four atoms. Event Log records the fact and does not bind it to an actor; Actor Identity binds the actor and does not commit to the record's integrity; Retention Window bounds the lifetime and does not detect rewriting; Tamper Evidence detects rewriting and does not name the actor. Stacked, they answer in one structure: an [Audit Record]. The four atoms are unchanged; the composition is the wiring — one consolidated audit surface rather than four record sets the auditor correlates by hand. The construction is signed events appended to an immutable log, sealed on a cadence against a tamper-evident structure, and governed by a retention policy whose no-early-purge guarantee is a precondition of Retention Window's own purge (Retention Window Invariant 7).

</details>

---

## Composes

- **[Event Log](../atoms/event-log.idd)** — the append-only, totally-ordered sequence the *what happened* answer is read from. The composition's one instance is the audit log.
- **[Actor Identity](../atoms/actor-identity.idd)** — the verifiable attribution the *who authorized it* answer is read from. The one instance keeps the attestation records.
- **[Retention Window](../atoms/retention-window.idd)** — the policy-bounded lifetime the *was the retention honored* answer is read from. The one instance, configured with the host's regulatory policy or a policy selector, keeps the retention records.
- **[Tamper Evidence](../atoms/tamper-evidence.idd)** — the integrity proof the *has the record been altered* answer is read from. The one instance keeps the seal records, sealing ranges of the audit log on a configured cadence.
- **[Deletion Record](../atoms/deletion-record.idd)** — the permanent record that an event was lawfully destroyed, and under which retention. The one instance keeps the deletion records [Record Destruction] records, each carrying the event's attestation id, from which a purged event's attribution and a seal's purged events are read.

```
Composes 1: EXACTLY ONE Event Log instance MUST serve the composition.
Composes 2: EXACTLY ONE Actor Identity instance MUST serve the composition.
Composes 3: EXACTLY ONE Retention Window instance MUST serve the composition.
Composes 4: EXACTLY ONE Tamper Evidence instance MUST serve the composition.
Composes 4a: EVERY one of those four instances MUST serve this composition alone, so that no record another composition or a direct caller wrote enters an enumeration the composition reads.
Composes 4b: EXACTLY ONE Deletion Record instance MUST serve the composition, and this composition alone.
Composes 5: The composition MUST call ActorIdentity.attest at [Record Action] step 2 alone.
Composes 6: The composition MUST call ActorIdentity.verify at [Verify Record] step 3 alone.
Composes 7: The composition MUST read an attestation's surviving fields through Actor Identity's declared read.
Composes 9: The composition MUST call RetentionWindow.place_under_retention at [Record Action] step 4 and at the third half's compensating placement alone.
Composes 9a: The composition MUST NOT place a retention over an event a retention already stands over.
Composes 10: The composition MUST call RetentionWindow.purge at [Record Destruction] step 1 alone.
Composes 10b: The composition MUST call DeletionRecord.record_destruction at [Record Destruction] step 2 alone.
Composes 10a: The composition MUST call EventLog.append at [Record Action] step 3 alone.
Composes 13: The composition MUST call TamperEvidence.seal from [Seal Now] alone.
Composes 14: The composition MUST call TamperEvidence.verify at [Verify Record] step 5 alone.
```

Owning the retention records' purge (Capability requirement 9), the composition owns joint enforcement as well (Retention Window Simultaneous retention 6a), and Composes 4a and 9a leave it nothing to serialize: no record reference of the instance carries two retentions, and the third half places only after event to retention, rebuilt from the retention records, shows none (Third half 2, 3, 6).

Term audit log: the composition's Event Log instance.

Term attestation records: the records of the composition's Actor Identity instance.

Term retention records: the records of the composition's Retention Window instance.

Term seal records: the records of the composition's Tamper Evidence instance.

Term deletion records: the records of the composition's Deletion Record instance.

Term surviving fields: an attestation's attestation id, action reference, actor reference and attestation instant — Actor Identity's five-field record less the proof.

---

## Composition logic

### Composition state

Nine elements, each carrying the Contract classification of the section titled Composition state in [`execution-contract.md`](../execution-contract.md). Six are wholly derived indexes — event to retention, event to sequence, sealed through, the uncovered mark, seal coverage, whose purged events are read from the deletion records and kept nowhere else, and event to attestation, rebuilt from the event's payload or, for an event a destruction record names, from the deletion record (event to attestation 3a, 3d). Two split — compensated attestations and reported beyond horizon are derived for a member taken from an event no destruction record names and extraction-pending for one a destruction record carries. One is wholly extraction-pending — the outage record, against [Condition Register](../atoms/condition-register.idd); erasure outcomes, the cascade's element, moved to [Defensible Retention](./defensible-retention.md) with the cascade. The destruction record is no element of its own: it is the event's deletion record, a constituent's record, from which the purged events and the pair are read, with, for an `audit.compensation` or `audit.reconciliation` event, the reserved-reference facts beside it, which hold what the two markers' rebuilds take (compensated attestations 1a, reported beyond horizon 1a).

Term derived index: an element regenerated from the constituent records by the element's rebuild procedure.

Term extraction-pending: an element carrying truth no constituent's records replay, classified against a named proposed atom.

Term rebuild-on-miss: a read of a derived index that runs the element's rebuild procedure on a missing entry and concludes nothing from the miss itself.

Retention state is Retention Window's, cited and not redeclared (GRACE-lang Closed vocabulary 17), with its two members, retained and purged: an event's retention state is that of the retention whose record reference is the event's event id, and an event no retention covers has none.

Term live: an event whose retention state DOES NOT EQUAL purged, an event no retention covers included.

Term purged: said of an event whose retention state EQUALS purged, Retention Window's member, cited and not redeclared (GRACE-lang Closed vocabulary 15).

What a derived index owes is the Execution Contract's, cited and not restated: the three obligations of the section titled App state in [`execution-contract.md`](../execution-contract.md), and Execution Contract Derived index 1, the read Term rebuild-on-miss names.

```
Composition state 6: The composition MUST NOT modify an inserted entry of an insert-only map.
Composition state 7: The composition MUST NOT remove an inserted member of a closed-state marker.
```

Term insert-only map: event to attestation, event to retention, event to sequence, and the ranges of seal coverage; purged events are read from the deletion records and are not part of the range.

Term closed-state marker: compensated attestations and reported beyond horizon.

- **event to attestation**
  Term event to attestation: map from event id to the attestation id Actor Identity produced at record time; the auditor's traversal from an event to its attribution. The rebuild's source splits by whether the event's destruction record exists, because the payload does not survive the delegation of the destruction of the content, and the deletion record, recorded before it, carries the attestation id.
  ```
  event to attestation 1: [Record Action] step 5 MUST populate event to attestation with the event's event id mapped to the attestation id.
  event to attestation 2: WHEN no destruction record EXISTS for the event:
      event to attestation 2a: The composition MUST classify the entry as derived index.
      event to attestation 2b: The rebuild MUST take, for EVERY event the full enumeration returns whose data IS NOT unreadable, the event's event id as the key and the payload's attestation id as the value.
  event to attestation 3: WHEN a destruction record EXISTS for the event:
      event to attestation 3a: The composition MUST classify the entry as derived index.
      event to attestation 3b: The destruction record MUST carry the pair (event id, attestation id).
      event to attestation 3d: The rebuild MUST take, for EVERY deletion record the deletion records hold, the destroyed id as the key and the attestation id the deletion record carries under the key word attestation id as the value.
  ```
- **event to retention**
  Term event to retention: map from event id to the retention id Retention Window produced at record time; the policy the event is held under.
  ```
  event to retention 1: [Record Action] step 5 MUST populate event to retention with the event's event id mapped to the retention id.
  event to retention 2: The composition MUST classify event to retention as derived index.
  event to retention 3: The rebuild MUST enumerate the retention records and re-key each retention record by the record's record reference.
  ```
- **event to sequence**
  Term event to sequence: map from event id to the sequence number Event Log assigned at append; the index that makes id-addressed reads possible.
  ```
  event to sequence 1: [Record Action] step 5 MUST populate event to sequence with the event's event id mapped to the sequence number.
  event to sequence 2: The composition MUST classify event to sequence as derived index.
  event to sequence 3: The rebuild MUST re-key EVERY event the full enumeration returns by the event's own event id.
  event to sequence 4: [Read Record], [Verify Record] and [Record Destruction] MUST resolve a caller-supplied event id through event to sequence.
  event to sequence 5: An id-addressed action MUST read the event by EventLog.read over the singleton range at the resolved sequence number.
  event to sequence 6: The composition MUST NOT ask EventLog.read to select on event id.
  event to sequence 7: The composition MUST NOT ask EventLog.read for a payload predicate.
  ```
  An event id no constituent knows misses event to sequence on every call, so each id-addressed call for it runs the rebuild, one full enumeration, before it lands not-known (Execution Contract Derived index 1, event to sequence 3).
- **seal coverage**
  Term seal coverage: for each evidence id in the seal records, the contiguous sequence-number range the seal commits to as [Seal Now] cut it, and the seal's purged events, read from the deletion records; what tells the verifier which record set to present.
  ```
  seal coverage 1: [Seal Now] MUST populate seal coverage with the evidence id mapped to the sealed slice.
  seal coverage 2: The composition MUST classify the ranges of seal coverage as derived index.
  seal coverage 3: The rebuild of the ranges MUST enumerate the seal records and read each evidence record's record set reference.
  seal coverage 4: The rebuild of the ranges MUST NOT issue EventLog.read.
  seal coverage 5: A coverage range MUST key on sequence number.
  seal coverage 6: A coverage range MUST NOT key on event id.
  seal coverage 7: Two coverage ranges MUST NOT overlap.
  seal coverage 8: A coverage range MUST NOT carry a hole.
  seal coverage 13: The slice reference MUST encode the slice's first and last sequence number.
  seal coverage 14: The slice reference MUST carry the count of events the slice holds.
  ```
  Term slice reference: slice_ref — the reference naming the slice a seal covers.

  Term purged events: the sequence numbers, within one seal's range, of the events a destruction record names — read, for each event the slice read of the range returns, by DeletionRecord.read_deletion_record of the event's event id, and kept nowhere else; each deletion record is recorded before the destruction of the event's content is delegated (Defensible Retention purge event step 2.4).

  Term covering seal: the evidence id whose seal coverage range contains the event's sequence number.

- **sealed through**
  ```
  sealed through 1: The composition MUST classify sealed through as derived index.
  sealed through 2: The rebuild MUST compute sealed through from the rebuilt ranges of seal coverage.
  sealed through 3: IF the uncovered mark IS set OR IS unknown OR the ranges index IS absent THEN [Read Record], [Verify Record] and the starter of seal cadence 5a MUST NOT read sealed through BEFORE rebuilding the ranges of seal coverage from the seal records.
  NOTE: watch the miss read before its rebuild (sealed through 3).
  ```
  Term sealed through: the maximum sequence number over all seal coverage ranges; zero for empty seal records.

  Term unsealed tail: the events whose sequence number EXCEEDS sealed through.

- **uncovered mark**
  Term uncovered mark: set | clear | unknown — one record per instance, kept apart from the sealing lock's grant, which [Seal Now] sets before its seal call (seal now 4) with its holder value and clears once the coverage entry has landed, by a compare under [Seal Now]'s live lease (seal now 15, 22, 23), and leaves set where that lease expires before the clear or the seal call or the coverage write gives no answer (seal now 19, 24). The one fact it carries, whether a seal may stand in the seal records without its coverage entry, is regenerated from the seal records: a set or unknown mark sends the next [Seal Now] to rebuild the ranges from the seal records before it reads sealed through, and that rebuild lets it clear the mark (seal now 13, 16); it sends [Read Record], [Verify Record] and the seal cadence's starter to the same rebuild before they read sealed through (sealed through 3).
  ```
  uncovered mark 1: The composition MUST classify the uncovered mark as derived index.
  uncovered mark 2: The rebuild MUST leave the uncovered mark unknown (Concurrency 1b, seal now 13, seal now 16).
  ```
- **compensated attestations**
  Term compensated attestations: the set of attestation id values for which an `audit.compensation` event has been recorded; the closed-state marker for orphan reconciliation.
  ```
  compensated attestations 1: The composition MUST classify a member taken from an audit.compensation event no destruction record names as derived index.
  compensated attestations 1a: The composition MUST classify a member taken from the destruction record of a purged audit.compensation event as extraction-pending against Owed Record.
  compensated attestations 2: The rebuild MUST keep, from the full enumeration, EVERY event no destruction record names whose action reference EQUALS audit.compensation AND whose payload subject EQUALS attestation, and take the attestation id each payload names.
  compensated attestations 2a: The rebuild MUST take the id the subject names from EVERY destruction record whose action reference EQUALS audit.compensation AND whose subject EQUALS attestation.
  compensated attestations 3: The rebuild MUST filter on the subject-kind discriminator.
  compensated attestations 4: The rebuild MUST filter in composition code.
  compensated attestations 5: A deployment composing Reverse Index MAY filter through Reverse Index as an instance optimization.
  ```
  Term reconciled: an orphan whose attestation id is a member of compensated attestations.

- **reported beyond horizon**
  Term reported beyond horizon: the set of attestation id values for which the scan's second half has recorded a *beyond the horizon* finding; the closed-state marker for that report.
  ```
  reported beyond horizon 1: The composition MUST classify a member taken from a beyond-horizon report no destruction record names as derived index.
  reported beyond horizon 1a: The composition MUST classify a member taken from the destruction record of a purged beyond-horizon report as extraction-pending against Owed Record.
  reported beyond horizon 2: The rebuild MUST keep, from the full enumeration, EVERY event no destruction record names whose action reference EQUALS audit.reconciliation AND whose payload subject EQUALS attestation AND whose payload disposition EQUALS beyond-horizon, and take the attestation id each names.
  reported beyond horizon 2a: The rebuild MUST take the id the subject names from EVERY destruction record whose action reference EQUALS audit.reconciliation AND whose subject EQUALS attestation AND whose disposition EQUALS beyond-horizon.
  ```
- **outage record**
  Term outage record: for each dependency outage, the dependency, the outage's start instant and end instant and the rule that joined its failures (Composition-level invariant 1d, 1f); for each suspended entry, the instant of each run that landed the entry under-legal-hold and of the hold-free run after it (Defensible Retention Invariant 12.2) — what an auditor reads a late closure against.
  ```
  outage record 1: The composition MUST classify the outage record as extraction-pending against Condition Register.
  outage record 2: The deployment MUST NOT modify an entry of the outage record once written.
  ```

### Capability requirement

```
Capability requirement 2: The deployment MUST alert on invalid-query from a composition-built query as a deployment fault.
Capability requirement 3: The composition MUST NOT surface invalid-query from a composition-built query as an outcome of any action.
Capability requirement 3a: The composition MUST land an invalid-query from a composition-built query where a failed read of that query lands.
Capability requirement 5: The deployment MUST supply record set match at TamperEvidence's seam from the presented record set and the evidence's record set reference.
Capability requirement 6: The deployment MUST judge record set match against the record set reference the seal committed to.
Capability requirement 6a: IF the presented record set's count of events DOES NOT EQUAL the count the slice reference carries THEN the deployment MUST answer record set match no.
Capability requirement 6b: The deployment MUST NOT answer record set match no on a ground other than Capability requirement 6a.
Capability requirement 8: The deployment MUST supply content readable at the seam of EventLog.read and of Actor Identity's declared read, for EVERY event and EVERY attestation the read answers.
Capability requirement 9: The deployment MUST wire a Retention Window instance whose purge is the state transition alone, the destruction of the content being Defensible Retention's (Defensible Retention Boundary one 2, Retention Window Record divergence 4).
Capability requirement 10: The deployment MUST supply, at TamperEvidence.verify's seam, the cryptographic material of the mechanism that cut the seal.
Capability requirement 10a: The deployment MUST record, for EVERY evidence id, the mechanism that cut the seal, for the life of the seal record.
Capability requirement 11: The deployment MUST supply at start the retention period of the resolved policy for an audit.compensation reference and for an audit.reconciliation reference.
Capability requirement 12: The deployment MUST supply the alerting surface on which EVERY compliance alert and EVERY deployment fault is surfaced.
Capability requirement 14: The deployment MUST supply [Record Destruction] to Defensible Retention's purge_event alone (Invariant 3.2).
```

Term open-upper-bound read: `EventLog.read` over a sequence-number range beginning at a given sequence number with no upper bound.

Record set match is Tamper Evidence's, cited and not redeclared (GRACE-lang Closed vocabulary 17): the host's answer at that atom's seam, which the atom cannot judge (its Capability requirement 5, Operation 22b). Tamper Evidence leaves what a record set is to the host (its Term record set reference), and this host knows a record set by the count of events the slice reference carries (Capability requirement 6a, 6b): a presentation carries no sequence number (Term verify-time presentation), and the composition does not fetch the covering record set to compare it with (Invariant 7.3). So a presentation of that count is the record set the reference names, whatever events its payloads came from, and answers yes, its content for TamperEvidence.verify to judge, as Tamper Evidence's Term record set match has the named record set answer yes even where its content differs; a presentation of another count is a different record set and answers no. A presentation of that count that breaks Primitive policy 26 answers `failed-verification(seal-proof-invalid)` as altered content would, the caller's error read as the record's, which the composition cannot tell apart without the payload's identity. A no surfaces as `failed-verification(seal-record-set-mismatch)` (verify record step 5.2).

Term content readable: yes | no — the host's answer, at the seam of Event Log's read and of Actor Identity's read, to whether a returned event's data field, or a returned attestation's proof, can be read; neither atom's read declares it (Event Log State 2, Actor Identity Operation 28), and a conforming erasure mechanism is the one thing that turns it to no (Defensible Retention erasure mechanism 6a, 6b, 6c).

Term unreadable: a data field or a proof for which content readable EQUALS no.

Term retention period: the duration a policy carries, resolved from the policy reference at the seam as the wired Retention Window instance resolves it for its placement (Retention Window State 5); the policy reference itself is opaque.

Term full enumeration: the open-upper-bound read beginning at sequence 1.

Term composition-built query: the open-upper-bound read, the slice read, and the singleton range read of event to sequence 5 — queries the composition builds from its own indexes and from an event id a constituent already knows, which no unvalidated caller input reaches.

<details markdown="block">
<summary>WHY</summary>

Twenty knobs and two instance capability requirements: the per-act critical section, here, and the sealing lock (Concurrency 1); the knobs of the audit cascade, the erasure mechanism and Legal Hold among them, are Defensible Retention's (Defensible Retention Capability requirement 69 through 72); the reconciliation scan's starter and the seal's, for an interval-based cadence and for a per-event cadence's retry (seal cadence 4, seal cadence 6), are the deployment's by Execution Contract Scheduled leg 1. Each knob carries a type, a default and a setting rule; every default of *none* is deployment-required, and the section titled *Instance start* is the one owner of what an instance refuses to start without. A constituent's own capability requirements bind the deployment that wires its instance, and a requirement above restates one only where it adds to it, as Capability requirement 5 and 10 do at Tamper Evidence's seam (Execution Contract Conformance 8).

</details>

- **retention policy**
  Term retention policy: a Retention Window policy reference, or a policy selector `(action_ref, actor_ref, data) → policy_ref` for content-derived rules. *Default:* none.
  ```
  retention policy 1: The deployment MUST set retention policy to the reconciled policy for the record class.
  retention policy 2: [Record Action] step 4 MUST place the retention under the resolved policy.
  retention policy 3: EXACTLY ONE retention record MUST govern an audit event and the event's attestation.
  retention policy 4: The composition MUST NOT hold an attestation meta-retention policy.
  retention policy 5: The composition MUST retain a seal indefinitely.
  retention policy 6: The deployment MUST set retention policy so that retention policy's answer for an audit.compensation reference and for an audit.reconciliation reference does not vary with the payload.
retention policy 8: The composition MUST NOT bind the destruction of an event to the destruction of a second event, an intent to an outcome and a co-tenant event of the instance included.
  ```
  A purged event's fact the scan or an auditor needs is read from its destruction record, so no order of destruction is owed (compensated attestations 2a, reported beyond horizon 2a, Compensation 10a).

  Term reconciled policy: the longest applicable retention across every regulation in force, the strictest data-minimization posture, and any conflicting destruction rules reconciled — produced by Policy Reconciliation *(forthcoming)*.

  Term resolved policy: retention policy where the knob is a policy reference; the policy reference the selector returns where the knob is a selector.

- **seal cadence**
  Term seal cadence: `per-event` | interval-based | on-demand; an interval-based cadence carries an events arm (every N events), a time arm (every T seconds), or both. *Default:* none.
  ```
  seal cadence 1: The deployment MUST set seal cadence from the forensic window the deployment's regime tolerates.
  seal cadence 2: A deployment whose auditor requires a bounded per-event tampering window MUST set per-event.
  seal cadence 3: A per-event seal that failed at step 6 MUST stand as the alert of record action step 6.5 until a later [Record Action] or [Seal Now], or a cascade of Defensible Retention's, seals the event.
  seal cadence 4: IF seal cadence EQUALS interval-based THEN [Seal Now] MUST run on EVERY arm the cadence carries (Execution Contract Scheduled leg 1).
  seal cadence 5: The events arm MUST count the log tail less sealed through.
seal cadence 5a: The starter MUST count the events arm by the open-upper-bound read beginning at sealed through plus one, sealed through read under sealed through 3.
seal cadence 5b: The starter's count MUST NOT stand for the slice: [Seal Now] reads sealed through again under the sealing lock (seal now 17).
  seal cadence 6: IF seal cadence EQUALS per-event THEN [Seal Now] MUST run PER reconciliation cadence (Execution Contract Scheduled leg 1).
  ```
  Under per-event cadence an event stays in the unsealed tail past its own [Record Action] only where its step-6 seal failed, so the run of seal cadence 6 is the retry that ends the alert of seal cadence 3 on a log that has gone quiet, and on an empty tail it answers [Nothing To Seal]. It runs as a leg of its own, apart from the reconciliation scan, so that a seal never spends a scan leg's lease (Per-act critical section 13a); it borrows the scan's cadence alone, which a per-event deployment sets, that cadence carrying no time arm (reconciliation cadence 3).
  Term time arm: the every-T-seconds arm of an interval-based seal cadence.

  Term forensic window: the interval a detected tampering is bounded to, from the latest seal that verifies to the first seal that fails, read on the seal stamps (Check 4.1).

- **seal mechanism**
  Term seal mechanism: a Tamper Evidence mechanism reference: hash chain, Merkle tree, RFC 3161-anchored timestamp (RFC 3161, Request for Comments 3161: the Internet Engineering Task Force's Time-Stamp Protocol). *Default:* none.
  ```
  seal mechanism 1: The deployment MUST select a mechanism sound for EVERY seal's audit horizon.
  seal mechanism 2: A deployment requiring the forensic-window bound of Check 4 MUST select a chained mechanism.
  seal mechanism 3: The deployment MUST set seal mechanism to the mechanism the wired Tamper Evidence instance runs.
  seal mechanism 4: The deployment MUST alert on a disagreement between seal mechanism and the wired instance's mechanism as a deployment fault.
  seal mechanism 5: The mechanism's seal-time rendering MUST match the verify-time presentation.
  seal mechanism 6: The deployment MUST declare the agreement of seal mechanism 5.
  ```
  Term audit horizon: of a set of events, the span through which any of them is live: to the latest of their purge deadlines, or later while a hold keeps one of them retained (Defensible Retention purge event 5b); a seal's audit horizon is that of the events the seal covers, and the instance's that of EVERY event the composition recorded.

  Term chained mechanism: a mechanism under which each seal commits to its predecessor.

  Term verify-time presentation: the payloads of every event in the covering seal's range, byte-exact, in ascending sequence number order — no re-serialization, key reordering or encoding fixup.

- **mechanism credential**
  Mechanism credential is Tamper Evidence's, cited and not redeclared (GRACE-lang Closed vocabulary 17): here the deployment's setting for the material passed to `TamperEvidence.seal` on every seal, whatever the cadence — a signing key for a keyed mechanism, a TSA (Time-Stamp Authority — a trusted third party that signs proofs of when data existed) client credential for an anchored one. *Default:* empty (unkeyed).
  ```
  mechanism credential 1: The composition MUST pass mechanism credential to TamperEvidence.seal on every seal.
  mechanism credential 2: The composition MUST pass mechanism credential through unchanged.
  mechanism credential 3: The composition MUST NOT inspect mechanism credential.
  mechanism credential 4: The composition MUST NOT log mechanism credential.
  mechanism credential 5: IF mechanism class DOES NOT EQUAL unkeyed THEN the deployment MUST set mechanism credential.
  mechanism credential 6: IF mechanism class EQUALS unkeyed THEN the deployment MUST NOT set mechanism credential.
  mechanism credential 7: A deployment requiring non-repudiation of the seal MUST set a credential whose nature supplies non-repudiation.
  mechanism credential 8: IF mechanism credential EQUALS blank THEN the composition MUST pass an empty credential.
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
  Term independently trusted substrate: a log substrate trusted apart from this composition's seals — WORM (write once, read many) storage, an external replica.

  Term standing false negative: the strict unsealed tail mode answering `failed-verification(unsealed)` for the whole of a coarse cadence interval.

  Term Event Log's data field: the whole constructed object `{action_ref, actor_ref, attestation_id, data}` [Record Action] step 3 appends; the caller-supplied data is one member inside it.

- **compensation window**
  Term compensation window: the duration within which the liveness arms of Invariants 1, 2 and 8 close: an orphan attestation, an unretained event or a half-completed cascade is surfaced and reconciled inside it. *Default:* none.
  ```
  compensation window 1: The deployment MUST set compensation window from the tightest reconciliation deadline the deployment's regime imposes.
  compensation window 2: The composition MUST measure compensation window from the finding's creation, a suspended entry's window from the instant Defensible Retention Invariant 12.1 restarts the window.
  compensation window 3: The composition MUST NOT measure compensation window from the finding's detection.
  compensation window 4: An auditor MUST read the end of an act's compensation window in Check 2.2 from window span.
  ```
  Term finding's creation: the orphan attestation's attestation instant; the unretained event's recording instant; the half-completed cascade's purge instant.

- **reachability bound**
  Term reachability bound: the deployment's declared maximum for how long an act whose compensation window has elapsed waits for its constituents' records to become reachable, counted from the end of that window as Composition-level invariant 1c runs it on and Defensible Retention Invariant 12.1 restarts it; past it the act is quiescent with its outcome unknown (Term quiescence). *Default:* none.
  ```
  reachability bound 1: The deployment MUST set reachability bound from the longest wait for unreachable constituent records the deployment's regime tolerates.
  ```

- **reconciliation cadence**
  Term reconciliation cadence: how often the reconciliation scan runs, measured from one run's start to the next's. *Default:* the time arm of seal cadence where that cadence carries one; none otherwise.
  ```
  reconciliation cadence 1: The reconciliation scan MUST run PER reconciliation cadence.
  reconciliation cadence 1a: A run MUST start no later than reconciliation cadence after the previous run's start.
  reconciliation cadence 3: IF time arm EQUALS blank THEN the deployment MUST set reconciliation cadence.
  reconciliation cadence 4: IF time arm DOES NOT EQUAL blank AND reconciliation cadence EQUALS blank THEN the instance MUST take the time arm as reconciliation cadence.
  reconciliation cadence 5: reconciliation cadence MUST govern all three halves of the scan.
  ```
- **reconciliation operator**
  Term reconciliation operator: an actor reference: the deployment's maintenance actor authorized to record under the reserved `audit.*` namespace; the discriminator [Record Action] step 1's namespace gate turns on, and the actor reference of every deletion record [Record Destruction] records (Action wiring 17). *Default:* none.
  ```
  reconciliation operator 1: The deployment MUST provision reconciliation operator as an actor in the actor registry the wired Actor Identity instance reads, with usable credential material.
  reconciliation operator 2: [Record Action] step 1 MUST decide the reconciliation path by actor reference EQUALS reconciliation operator, byte-identity.
reconciliation operator 3: The deployment MUST keep, for EVERY reconciliation operator the deployment has set, the instants from which and until which the operator held the role, for the life of the audit log.
  ```
- **reconciliation operator credential**
  Term reconciliation operator credential: opaque credential material for the actor reconciliation operator names. *Default:* none.
  ```
  reconciliation operator credential 1: The scan MUST hand reconciliation operator credential to ActorIdentity.attest on EVERY reconciliation-path write.
  reconciliation operator credential 2: The composition MUST NOT inspect reconciliation operator credential.
  ```
- **payload cap**
  Term payload cap: the byte ceiling [Record Action] step 1 checks the full constructed payload against. *Default:* none.
  ```
  payload cap 1: The deployment MUST set payload cap to the wired Event Log instance's own configured cap.
  payload cap 2: [Record Action] step 1 MUST measure the serialized envelope against payload cap.
  payload cap 3: [Record Action] step 1 MUST NOT measure the sum of the members' own lengths.
  payload cap 4: The deployment MUST alert on invalid-payload at [Record Action] step 3 as a deployment fault.
  ```
  Term serialized envelope: the byte length of Event Log's data field exactly as handed to `EventLog.append`, in the encoding the wired instance sizes it in, framing and field names included.

- **reference length cap**
  Term reference length cap: a byte length, applied independently to action reference and actor reference at [Record Action] step 1. *Default:* 1 KB (kilobyte) each.
  ```
  reference length cap 1: [Record Action] step 1 MUST apply reference length cap to action reference and to actor reference independently.
  reference length cap 2: reference length cap MUST NOT EXCEED reference headroom.
  reference length cap 3: A deployment MAY raise reference length cap above 1 kilobyte ONLY IF a genuine reference scheme EXCEEDS 1 kilobyte.
  reference length cap 4: IF reference length cap EQUALS blank THEN the instance MUST take 1 kilobyte.
  ```
  Term reference headroom: `((((payload_cap - envelope_framing) - attestation_id_width) - largest_intended_data) / 2)`, rounded down to a whole byte — each of the two references' share of what the serialized envelope leaves.

  Term envelope framing: the most bytes the wired Event Log instance's encoding adds to the four members of the full constructed payload, field names, separators and escaping included.

  Term largest intended data: the byte length of the largest data the deployment intends to accept.

- **attestation id width**
  Term attestation id width: the width of the attestation id the configured Actor Identity instance allocates. *Default:* none.
  ```
  attestation id width 1: The deployment MUST set attestation id width to the maximum width the wired Actor Identity instance allocates.
  attestation id width 2: [Record Action] step 1 MUST size the payload with attestation id width.
  ```
- **record action completion bound**
  Term record action completion bound: the longest a [Record Action] may take between its first write (step 2's attestation, stamped attestation instant at Actor Identity's seam) and its last (step 5's index writes). *Default:* none.
  ```
  record action completion bound 1: The deployment MUST set record action completion bound from the observed worst-case latency of [Record Action] steps 2 through 5 with headroom, constituent round-trips included.
  record action completion bound 2: The deployment MUST include in record action completion bound twice the call pause bound (Lease Sizing 4).
  ```
- **purge completion bound**
  Term purge completion bound: the longest a cascade, Defensible Retention's purge event, may take between taking the per-act critical section and step 3's outcome record, step 0 included. *Default:* none.
  ```
  purge completion bound 1: The deployment MUST set purge completion bound from the observed worst-case latency of a cascade's steps 0 through 3 with headroom, the erasure mechanism's round-trip included.
  purge completion bound 2: The deployment MUST include in purge completion bound twice the call pause bound (Lease Sizing 4).
purge completion bound 3: The instance MUST carry purge completion bound whether or not a Defensible Retention cascade runs over the instance.
purge completion bound 4: A deployment with no cascade MUST set purge completion bound to the longest a caller's [Record Destruction] may take.
  ```
- **seal completion bound**
  Term seal completion bound: the longest a [Seal Now] may take between taking the sealing lock and the coverage entry of seal now 5, the mechanism's round-trip included. *Default:* none.
  ```
  seal completion bound 1: The deployment MUST set seal completion bound from the observed worst-case latency of a [Seal Now] over a slice of slice cap events, from taking the sealing lock to the coverage entry of seal now 5, with headroom, the rebuild of seal now 13 and the clear of seal now 23 included.
  seal completion bound 2: The deployment MUST include in seal completion bound twice the call pause bound (Lease Sizing 4).
  ```
- **slice cap**
  Term slice cap: the most events one seal covers. *Default:* none.
  ```
  slice cap 1: The deployment MUST set slice cap to a count of events one [Seal Now] seals inside seal completion bound.
  slice cap 2: The count of events one slice holds MUST NOT EXCEED slice cap.
  ```
- **call pause bound**
  Term call pause bound: this composition's value of [Lease](../atoms/lease.idd)'s call pause bound: the longest time from a holder's decision to issue one call — a lease take, a lease check, a write to a constituent, a delegation to the erasure mechanism, never a whole [Record Action] and never a read that enumerates (Term no answer) — to the moment the call has taken effect or failed. *Default:* none.
  ```
  call pause bound 1: The deployment MUST set call pause bound from the observed worst-case latency of a host or constituent call, a read that enumerates excepted (Term no answer), with headroom.
  call pause bound 2: The deployment MUST declare EVERY completion bound as exceeding twice call pause bound.
  ```
- **compensation closure latency**
  Term compensation closure latency: the deployment's disclosed bound on one whole closure landing, from the moment a scan run starts to the moment the closure's last record has landed, the run's enumeration before it reaches the act included. *Default:* none.
  ```
  compensation closure latency 1: The deployment MUST declare compensation closure latency as the bound on one whole closure.
  compensation closure latency 2: The deployment MUST include in compensation closure latency the call pause bound.
  compensation closure latency 3: The deployment MUST include in compensation closure latency EVERY enumeration a run performs before the run reaches an act.
  compensation closure latency 4: The deployment MUST include in compensation closure latency one record action completion bound for the probe of Invariant 1.10.
  ```
  Term whole closure: for the third half, the `audit.reconciliation` intent, the compensating placement and the `audit.compensation` record — three writes, two an attest-append-place across three constituents' records and one a retention placement; for the second half, the intent and the `audit.compensation` record, which is the second half's compensating write (Compensation 4) — two attest-append-places; for the first half, a re-driven cascade, the erasure mechanism's round-trip included.

- **clock offset allowance**
  Term clock offset allowance: the most the composition's seam clock and any constituent's seam clock may differ. *Default:* none.
  ```
  clock offset allowance 1: The deployment MUST set clock offset allowance from the deployment's clock discipline.
  clock offset allowance 2: The scan MUST widen EVERY comparison of now with a constituent-stamped time by clock offset allowance.
  clock offset allowance 3: The scan MUST NOT decide a write by a cross-seam comparison alone.
  ```
- **Per-act critical section** — an instance capability requirement, not a knob: a per-key mutual exclusion the host supplies, keyed by an act's id — the attestation id [Record Action] step 2 returns for a record action, the event id for a cascade. *Default:* none.
  ```
  Per-act critical section 1: The host MUST supply the per-key critical section as a Lease keyed by the act's id.
  Per-act critical section 1a: The host MUST namespace a critical section's key by the act's kind.
  Per-act critical section 1b: The host MUST share the critical section across EVERY process serving the instance.
  Per-act critical section 1c: A holder MUST present a holder value minted fresh for EVERY attempt.
  NOTE: watch the fresh holder value (Per-act critical section 1c).
  Per-act critical section 1d: The composition MUST bind Lease Sizing 1 through 9, with call pause bound as Lease's call pause bound and EVERY completion bound and the half's work bound as Lease's work bounds.
Per-act critical section 1e: The host MUST set a critical section's lease, a scan leg's excepted (13a, 13d), and the sealing lock's lease above the work's bound by at least the time resolution (Lease Sizing 4a).
  Per-act critical section 2: The host MUST release the critical section ONLY on the holder's release or at the lease's instant.
  Per-act critical section 2b: A holder MUST release the critical section on return WHEN the holder abandoned no call.
  Per-act critical section 3: The host MUST NOT release the critical section on a belief that the holder has died.
  Per-act critical section 4: The host MUST end the critical section at the lease's instant WHEN the holder has not returned.
  Per-act critical section 5: A leg that finds an act's critical section held MUST skip the act for the rest of the run.
  Per-act critical section 6: A leg MUST NOT block on a held critical section.
  Per-act critical section 11: A writer without the critical section MUST NOT read a pre-check BEFORE re-taking the critical section.
  Per-act critical section 12: A writer MUST re-read the pre-check under the re-taken critical section.
Per-act critical section 13: The host MUST hold a scan leg's critical section as a lease:
    Per-act critical section 13a: The host MUST set a scan leg's lease to compensation closure latency less the time the run has spent before the take, measured at the scan's own seam, less call pause bound (Lease Sizing 6).
    Per-act critical section 13b: IF a leg's lease EQUALS expired THEN the leg MUST NOT issue a further write.
    Per-act critical section 13c: A leg whose lease EQUALS expired MUST skip the act for the rest of the run.
    Per-act critical section 13d: IF that remainder DOES NOT EXCEED the half's work bound THEN the leg MUST NOT take the critical section AND MUST skip the act for the rest of the run.
    Per-act critical section 13e: A skip under 13d, a leg stopped by an expired lease under 13b or a run in which an enumeration took longer than measured enumeration MUST surface a compliance alert as a deployment fault AND the deployment MUST re-declare compensation closure latency AND the instance MUST re-run Instance start 16, 18, 19 and 28.
    Per-act critical section 13i: IF a re-run of Instance start 16, 18, 19 or 28 fails on a running instance THEN the deployment MUST surface a compliance alert as a deployment fault until a re-declaration passes the failed check AND the instance MUST go on accepting [Record Action].
Per-act critical section 15: A scan leg MUST take the critical section by Lease's try_take.
Per-act critical section 15c: The composition MUST declare compensation closure latency as the longest duration of a take on a per-act critical section AND seal completion bound plus the time resolution as the longest on the sealing lock (Per-act critical section 1e; Lease Composition note 5d).
Per-act critical section 16: IF a `take`, `try_take`, `remaining` or `release` on a lease this composition takes — the per-act critical section, the sealing lock — answers no answer THEN the holder MUST treat the lease as expired for the rest of the grant (Lease Sizing 7).
Per-act critical section 17: A holder MUST NOT re-issue, within the holder's lease, a call that answered no answer (Lease Sizing 8).
  ```
  Term act's kind: a cascade or a record action — the kind Per-act critical section 1a namespaces a key by. A cascade's key is the event id, taken by Defensible Retention's purge event (Defensible Retention purge event step 0.6), by its first half for the cascade it re-drives (Defensible Retention First half 6, Defensible Retention Cascade critical section 5) and by a hold placement (Defensible Retention Capability requirement 69a); a record action's key is the attestation id [Record Action] step 2 returns, taken by the second half for an orphan (Second half 9) and by the third half for an unretained event (Third half 5).

  Term lease: live or expired as [Lease](../atoms/lease.idd) Sizing 2 reads it, a remaining that answers none or no answer included.

  Term no answer: as [Lease](../atoms/lease.idd) declares it: a call with neither answer nor refusal inside call pause bound, or, for a blocking take, inside the longest duration declared for the key and call pause bound (Per-act critical section 15c); for a read that enumerates, inside the read's own bound and call pause bound — measured enumeration for the full enumeration, the read of the destruction records and the enumeration of the attestation records and of the retention records, seal completion bound for the rebuild's read of the seal records (seal now 13) — a read inside its own bound is answered however long it runs against call pause bound; the lost answer of Execution Contract Error model 1, whose caller cannot tell whether the call landed.

  Term work bound: closure floor plus one measured enumeration for the second half — the one enumeration under the section of Second half 17 — and two for the third half, the audit-log enumeration that reads narrated and the retention-record enumeration of a true miss in event to retention (Third half 6); purge completion bound for the first half.

  Term holder: the party the critical section is held by; a cascade, a hold placement, a scan half, or a [Seal Now].

  Term held critical section: the act's critical section with the invocation as holder, or, for a cascade re-driven by Defensible Retention's first half, with the first half as holder (Defensible Retention Cascade critical section 5).

  Term truth-bearing write: a write to a constituent's records — steps 2–4 of a record action, steps 1–3 of a cascade; the index writes of step 5 are not truth-bearing.

  Term pre-check: the read a writer makes under the critical section before writing — compensated attestations, reported beyond horizon, narrated, event to retention, the destruction record, a destroyed outcome in erasure outcomes, or the first half's predicate.

### Primitive policy

The composition takes four caller-supplied inputs at [Record Action], one at each id-addressed surface, and one more at [Verify Record]. Each is validated at this layer or by a named constituent; nothing is normalized anywhere. That the credential, the caller's and reconciliation operator credential alike, is never stored, logged or written into a record is Actor Identity's, cited and not restated (Actor Identity State 4, State 4a, State 4b).

```
Primitive policy 1: action reference MUST stand non-blank.
Primitive policy 2: actor reference MUST stand non-blank.
Primitive policy 3: [Record Action] step 1 MUST validate action reference and actor reference at this layer.
Primitive policy 4: [Record Action] MUST NOT call a constituent BEFORE step 1 completes.
Primitive policy 5: [Record Action] step 1 MUST land invalid-request(step-1) for a malformed reference, with nothing recorded.
Primitive policy 6: The composition MUST NOT normalize any input.
Primitive policy 7: The composition MUST compare references by byte-identity.
Primitive policy 8: [Record Action] step 1 MUST land invalid-request(step-1) for an action reference whose bytes begin with the prefix audit. from a caller whose actor reference DOES NOT EQUAL reconciliation operator, with nothing recorded.
Primitive policy 9: The reconciliation path MAY record under the reserved namespace ONLY IF the action reference EQUALS audit.compensation OR the action reference EQUALS audit.reconciliation.
Primitive policy 9a: [Record Action] step 1 MUST land invalid-request(step-1) for an action reference in the reserved namespace that DOES NOT EQUAL audit.compensation AND DOES NOT EQUAL audit.reconciliation, with nothing recorded.
Primitive policy 10: The composition MUST consume credential through ActorIdentity.attest alone.
Primitive policy 11: The composition MUST NOT inspect credential.
Primitive policy 15: The composition MUST NOT apply a length cap to credential.
Primitive policy 16: The composition MUST NOT read inside a caller's data.
Primitive policy 17: A policy selector MAY inspect data at [Record Action] step 4's policy resolution and at the third half's.
Primitive policy 18: The composition MUST NOT retain what the selector reads.
Primitive policy 19: The composition MUST NOT log what the selector reads.
Primitive policy 20: The composition MAY read inside a payload's data member ONLY IF the payload's action reference EQUALS audit.compensation OR the payload's action reference EQUALS audit.reconciliation.
Primitive policy 21: [Record Action] step 1 MUST measure the serialized envelope of the full constructed payload against payload cap, sized with attestation id width.
Primitive policy 22: [Record Action] step 1 MUST land invalid-request(step-1) for an oversize payload, with nothing recorded.
Primitive policy 23: An empty data MUST count as valid.
Primitive policy 24: An unknown event id MUST yield not-known from the addressed action.
Primitive policy 25: The composition MUST pass original event payload through to TamperEvidence.verify unchanged.
Primitive policy 26: original event payload MUST match the verify-time presentation.
Primitive policy 27: The caller MUST present a non-empty original event payload.
Primitive policy 28: The composition MUST NOT canonicalize original event payload.
```

Term malformed reference: an action reference or actor reference that EQUALS blank OR whose length EXCEEDS reference length cap.

Term full constructed payload: Event Log's data field — `{action_ref, actor_ref, attestation_id, data}` — the exact object [Record Action] step 3 hands to `EventLog.append`.

Term reserved namespace: every action reference whose bytes begin with `audit.`; `Audit.` is a different reference and is not reserved.

Term reconciliation path: the scan's own writes — `audit.reconciliation` and `audit.compensation` records — identified by actor reference EQUALS reconciliation operator.

Term original event payload: original_event_payload — the record set [Verify Record] re-presents to Tamper Evidence: the verify-time presentation of the covering seal's range as [Read Record] reported it, which is the event's own payload as appended where the range is the one event, and never the event's payload alone where the range is wider (Primitive policy 26).

### Action wiring

One *record* action wraps all four constituents; *seal*, *read*, *verify* and *purge* actions run over the composed surface, and [Read Events] passes Event Log's read through; the consolidated per-event join is [Read Record]. Each step names every rejection its constituent call declares and where the rejection lands at this composition's boundary; the enumeration is exhaustive, because silent rejection-code drift is a Pass 1 reference-graph finding. A constituent's state-unavailable, which a failed read of the database answers on no signature, passes through unchanged wherever no rule here lands it (Execution Contract Read 1 through 3). A call that never answers is the lost answer of Execution Contract Error model 1; the closure table below names where each call's answers, its lost answer among them, land.

```
Action wiring 1: [Read Events] MUST pass a query by sequence-number range through to EventLog.read unchanged.
Action wiring 2: [Read Events] MUST pass a query by wall-time range through to EventLog.read unchanged.
Action wiring 3: [Read Events] MUST NOT serve a query by payload field.
Action wiring 4: A deployment needing a query by payload field MUST compose Reverse Index over the audit log and join the results through [Read Record] one event id at a time.
Action wiring 5: [Read Events] MUST pass the answer and the refusal of a passed-through EventLog.read through unchanged, invalid-query included.
Action wiring 6: [Read Events] MUST return EVERY payload of a passed-through EventLog.read byte-exact as appended, the data field unreadable where destroyed (Defensible Retention erasure mechanism 6a).
```

#### Closure table

Every input an action takes, and every answer a call of the six actions and of the scan's halves can meet — a constituent's action or read, a read or write of this composition's own records, a lease, an action of this composition called inside another — with where the call lands it and the rule that owns the landing. A constituent call meets the answers its signature declares and the state-unavailable a failed read of the database gives every action (Execution Contract Read 1); a call that never answers is the lost answer of Execution Contract Error model 1, written no answer here (Term no answer). The enumeration is exhaustive: an answer a constituent adds is a row this table lacks, and a cell no rule owns is a finding against the pattern.

**Inputs.** [Seal Now] takes none.

| Action | Input | Lands | Owner |
|---|---|---|---|
| [Record Action] | an action reference or actor reference that is blank or longer than reference length cap | invalid-request(step-1), nothing recorded | Primitive policy 1, 2, 5; record action step 1.1, 1.3; reference length cap 1 |
| [Record Action] | an action reference in the reserved namespace from an actor reference other than reconciliation operator | invalid-request(step-1), nothing recorded | Primitive policy 8 |
| [Record Action] | an action reference in the reserved namespace other than audit.compensation and audit.reconciliation | invalid-request(step-1), nothing recorded | Primitive policy 9a |
| [Record Action] | a full constructed payload whose serialized envelope exceeds payload cap | invalid-request(step-1), nothing recorded | Primitive policy 21, 22 |
| [Record Action] | from reconciliation operator, an audit.compensation or audit.reconciliation payload with no subject-kind discriminator or no id for the subject | invalid-request(step-1), nothing recorded | record action step 1.4a, 1.4b |
| [Record Action] | empty data, or a payload of any shape outside the reserved namespace | admitted, nothing inside it read but by a policy selector | Primitive policy 16, 17, 23; record action step 1.5 |
| [Record Action] | credential | consumed by ActorIdentity.attest alone, never inspected, capped, stored, written into a payload or logged | Primitive policy 10, 11, 15; Actor Identity State 4, State 4a, State 4b |
| [Read Record], [Verify Record], [Record Destruction] | an event id no constituent knows | not-known | Primitive policy 24; read record step 3.1; verify record step 2.2; Action wiring 7 |
| [Verify Record] | an original event payload whose count of events differs from the count the slice reference carries: an empty one, or the event's own payload where the range is wider | failed-verification(seal-record-set-mismatch), where step 5 runs | Primitive policy 26, 27; Capability requirement 6a; verify record step 5.2 |
| [Verify Record] | an original event payload the seal verifies whose presented member differs, byte for byte, from the stored event | failed-verification(seal-proof-invalid) | verify record step 5.5, 5.6 |
| [Read Events] | a query by sequence-number range or by wall-time range | passed through to EventLog.read unchanged, its answer and its refusal back unchanged, invalid-query included | Action wiring 1, 2, 5 |
| [Read Events] | a query by payload field | not served here; a deployment composes Reverse Index | Action wiring 3, 4 |

**[Record Action]: steps 2 to 4.** The writes of these steps commit together (Execution Contract Database 1): a call that is refused or gives no answer commits nothing but the evidence a non-storage refusal keeps (record action step 7.11), and a [Record Action] whose own commit gives no answer has none to give, its caller unable to tell whether the call landed (Execution Contract Error model 1).

| Answer | ActorIdentity.attest, step 2 | EventLog.append, step 3 | RetentionWindow.place_under_retention, step 4 |
|---|---|---|---|
| its id | the append (record action step 2.1) | the placement (record action step 3.1) | the indexes (record action step 4.3) |
| invalid-credential | passed through unchanged, nothing recorded (record action step 2.2, 2.5; Failed attribution 2) | — | — |
| invalid-request | invalid-request(step-2), nothing recorded (record action step 2.3, 2.5, 7.10) | — | invalid-request(step-4) carrying the attestation id and the event id, both kept and surfaced (record action step 4.5, 7.11, 7.12, 7.16) |
| invalid-payload | — | invalid-request(step-3) carrying the attestation id, kept and surfaced, a deployment fault (record action step 3.4, 7.11, 7.12, 7.15; payload cap 4) | — |
| invalid-policy, policy-not-found | — | — | invalid-request(step-4), both ids kept, a deployment fault (record action step 4.6, 4.7, 7.11, 7.16) |
| registry-unavailable | recording-failure(step-2), nothing committed (record action step 2.14) | — | recording-failure(step-4), nothing committed (record action step 4.10) |
| storage-failure | recording-failure(step-2), nothing committed (record action step 2.4, 7.14) | recording-failure(step-3), nothing committed (record action step 3.3) | recording-failure(step-4), nothing committed (record action step 4.8) |
| state-unavailable | passed through unchanged, nothing written (Execution Contract Read 1 through 3) | the same | the same |
| no answer | recording-failure(step-2), nothing committed (record action step 2.13) | recording-failure(step-3), nothing committed (record action step 3.7) | recording-failure(step-4), nothing committed (record action step 4.9) |

Every recording-failure carries its step (record action 1). A caller other than the scan does not retry an invalid-request(step-3) or an invalid-request(step-4), which would commit a second attestation (record action step 7.13); the scan's own course is in its tables below.

**[Record Action]: steps 5 and 6.**

| Call | Answer | Lands | Owner |
|---|---|---|---|
| the read-back | the event carrying the returned event id | its sequence number into event to sequence, beside event to attestation and event to retention | record action step 5.1 through 5.4 |
| the read-back | no event carrying it | the rebuild of event to sequence, no sequence number guessed | record action step 5.5, 5.6 |
| the read-back, the rebuild or an index write | a refusal, a failed read, an invalid-query or no answer | a rebuild trigger, never [Recording Failure]: the event id is returned; an invalid-query a deployment fault besides | record action step 5.9, 5.10, 7.1; Capability requirement 2, 3a |
| [Seal Now], under per-event cadence | evidence id | the event id returned | record action step 6.1, 7.1 |
| [Seal Now] | [Nothing To Seal] | the event id returned, no alert | record action step 6.4, 6.5 |
| [Seal Now] | any other answer | the event id returned; an alert carrying the cause, standing until a later action seals the event; the next firing retries, under per-event cadence the run of seal cadence 6 | record action step 6.4 through 6.6; seal cadence 3, 6 |

**[Seal Now].** [Seal Now] answers every call it makes, so its callers (the seal cadence's starter, [Record Action] step 6 and Defensible Retention's cascade at its step 0) always meet an answer; after a rejection the next firing cuts the slice again (seal now 11).

| Call | Answer | Lands | Owner |
|---|---|---|---|
| the take of the sealing lock | its answers | the lease tables below | Concurrency 1g |
| the read of the uncovered mark and of the ranges index | set or unknown, or the index absent | the ranges rebuilt from the seal records before sealed through is read | seal now 13 |
| | clear, the index present | sealed through read from the ranges, never from a process cache | seal now 17, 18 |
| the rebuild's read of the seal records | every evidence | each evidence's record set reference read into the ranges, the audit log unread | seal coverage 3, 4 |
| the read of sealed through | sealed through | the slice read from the next sequence number | seal now 1, 17 |
| the slice read | events | the slice: at most slice cap events, through the tail position | seal now 1, 1a; Term slice; Term slice read; Term tail position |
| | no event | [Nothing To Seal] | seal now 3 |
| the set of the uncovered mark | set, carrying the holder value | the seal call | seal now 4, 15, 22 |
| | refused | [Recording Failure], before-seal | seal now 8, 29 |
| TamperEvidence.seal | evidence id | the coverage entry, sealed through advanced | seal now 5 |
| | mechanism-failure(reason) | [Mechanism Failure] carrying the reason | seal now 6 |
| | invalid-request | passed through unchanged | seal now 7 |
| | storage-failure | [Recording Failure], before-seal | seal now 8, 29 |
| | state-unavailable | passed through unchanged | Execution Contract Read 1 through 3 |
| | no answer | [Recording Failure], seal-no-answer, the mark left set, so a seal that landed is found by the next taker's rebuild | seal now 13, 24, 29 |
| the coverage write | written | the mark cleared, the evidence id returned | seal now 16, 23 |
| | refused | [Recording Failure], after-seal | seal now 14, 29 |
| | no answer | [Recording Failure], after-seal, the mark left set, so a coverage write that landed, sealed through with it, is found by the next taker's rebuild | seal now 9, 10, 13, 24, 29 |
| the clear of the uncovered mark | any answer | the evidence id: sealed through has advanced, so no rejection is open, and a mark left set or unknown sends the next taker to the rebuild | seal now 9, 13, 16, 23 |
| a read before the seal call | a failed read | state-unavailable, no seal cut | Execution Contract Read 1 through 3 |
| | an invalid-query, at the slice read | the same, a deployment fault | Capability requirement 2, 3, 3a |
| a call before the seal call | no answer, where no row above names its arm | [Recording Failure], before-seal, no further write | seal now 28, 29 |

After every rejection but one whose coverage write gave no answer, sealed through does not move and no coverage entry is written (seal now 9, 10, 24); once its coverage write has answered written, [Seal Now] answers its evidence id though its lease expires or its clear is refused, the mark left set for the next taker's rebuild (seal now 8, 13, 20); and the mark is cleared only where the seal call wrote no evidence (seal now 16).

**[Read Record] and [Verify Record]: what the reads answer.**

| Action | What the reads answer | Lands | Owner |
|---|---|---|---|
| [Read Record] | no retention record and no log entry | not-known | read record step 3.1 |
| [Read Record] | a log entry and no retention record over readable data | the audit record, retention status unresolved (compensation window), no retention fabricated | read record step 5.1, 5.2 |
| [Read Record] | a log entry and no retention record over unreadable data | no answer, an outage of Event Log | read record step 5.3 |
| [Read Record] | a retained retention over readable data | the audit record, with its coverage status and, where a covering seal exists, the covering seal's full range | read record step 4.1 through 4.3 |
| [Read Record] | a retained retention over unreadable data | the retention read again: purged, answered as a purged event; still retained, no answer, an outage of Event Log | read record step 4.5 through 4.7 |
| [Read Record] | a purged retention and a destruction record | the audit record: the who, the what and the when through the pair from the attestation records, its coverage status, and no data | read record step 4.4a, 4.4b, 4.4c, 4.4i, 4.4j |
| [Read Record] | a purged retention and no destruction record over readable data | unreachable: step 1's transition commits only with step 2's destruction record; where a deployment fault leaves one, the same through event to attestation's entry | Invariant 4.2; read record step 4.4c, 4.4g, 4.4i, 4.4j |
| [Read Record] | a purged retention and no destruction record over unreadable data | unreachable the same way; where a deployment fault leaves one, no answer, an outage of Event Log | Invariant 4.2; read record step 4.4h |
| [Read Record], [Verify Record], [Record Destruction] | a retention record and no log entry | unreachable: a retention is placed only over an appended event, in the append's transaction or after it; where a deployment fault leaves one, the deployment alerts | Composes 4a, 9; Execution Contract Database 1; read record step 3.3 |
| [Read Record], [Verify Record] | the uncovered mark set or unknown, or the ranges index absent | the ranges of seal coverage rebuilt from the seal records before sealed through is read | sealed through 3 |
| [Verify Record] | a purged retention | failed-verification(purged), with no attestation call | verify record step 1.2, 1.3 |
| [Verify Record] | no retention record and no log entry | not-known, without the qualifier | verify record step 2.2; verify record 4 |
| [Verify Record] | a log entry and no retention record over readable data | step 3, the outcome carrying the qualifier | verify record step 2.3, 7.2 |
| [Verify Record] | a log entry over unreadable data, its retention retained or absent at step 1 | the retention read again: purged, failed-verification(purged); otherwise no answer, an outage of Event Log, with no attestation call | verify record step 2.4 through 2.7 |
| [Verify Record] | partly-purged coverage | unverifiable(partially-purged-coverage), with no seal call | verify record step 4.2, 4.3 |
| [Verify Record] | no covering seal, unsealed tail mode strict | failed-verification(unsealed) | verify record step 4.4 |
| [Verify Record] | no covering seal, unsealed tail mode lenient | coverage satisfied, with no seal call | verify record step 4.5a, 4.5b |
| [Verify Record] | a purged retention at the re-read before a failed-verification or an unverifiable returns | failed-verification(purged) | verify record 5, 6 |

**[Verify Record]: the two verifications.** Record set match no, the host's answer at Tamper Evidence's seam, comes back as Tamper Evidence's record-set-mismatch (Capability requirement 5, 6, 6a, 6b).

| Answer | ActorIdentity.verify, step 3 | TamperEvidence.verify, step 5 |
|---|---|---|
| verified | step 4 (verify record step 3.8) | the presented member compared with the stored event: a member mismatch, failed-verification(seal-proof-invalid) (verify record step 5.5, 5.6); otherwise step 6, then verified where no finding stands (verify record step 7.1) |
| failed-verification carrying registry-unavailable | step 6: unverifiable(attestation-registry-unavailable), steps 4 and 5 not run (verify record step 3.3, 3.7, 6.1) | — |
| failed-verification carrying mechanism-verification-unavailable | — | step 6: unverifiable(seal-mechanism-verification-unavailable) (verify record step 5.3, 6.2) |
| failed-verification carrying any other reason | failed-verification with the reason prefixed attestation-, steps 4 to 6 not run (verify record step 3.2, 3.5, 3.6) | failed-verification with the reason prefixed seal- (verify record step 5.2) |
| not-known | failed-verification(attestation-not-known) (verify record step 3.4) | failed-verification(seal-not-known) (verify record step 5.4) |
| state-unavailable | passed through unchanged (Execution Contract Read 1 through 3) | the same |
| no answer | no answer to give, never not-known or unverifiable (Execution Contract Error model 1) | the same |

**The read surfaces: a read that fails or never answers.**

| Action | A failed read | An invalid-query | No answer |
|---|---|---|---|
| [Read Record] | state-unavailable, never not-known (Execution Contract Read 1 through 3) | the same, a deployment fault (Capability requirement 2, 3a) | no answer to give, never not-known (Execution Contract Error model 1) |
| [Verify Record] | state-unavailable (Execution Contract Read 1 through 3) | the same, a deployment fault (Capability requirement 2, 3a) | no answer to give, never not-known or unverifiable (Execution Contract Error model 1) |
| [Read Events] | state-unavailable, never an empty answer (Execution Contract Read 1 through 3) | passed through to the caller, no deployment fault: a caller's query is no composition-built query (Action wiring 5; Term composition-built query) | no answer to give (Execution Contract Error model 1) |

**[Record Destruction].**

| Call | Answer | Lands | Owner |
|---|---|---|---|
| the resolve through event to sequence | no retention record and no log entry | not-known | Action wiring 7; event to sequence 4 |
| | a failed read or an invalid-query | state-unavailable, nothing written | Execution Contract Read 1 through 3; Capability requirement 3a |
| RetentionWindow.purge, step 1 | ok | step 2 | Action wiring 9, 15 |
| | not-retained | step 2, the destruction resumed | Action wiring 12 |
| | retention-period-not-elapsed | passed through unchanged, nothing else written | Action wiring 10; retention policy 5 |
| | not-known | passed through unchanged | Action wiring 11 |
| | storage-failure | destruction-failure(step-1), the retention as found | Action wiring 13; Execution Contract Read 4 |
| | state-unavailable | passed through unchanged, nothing written | Execution Contract Read 1 through 3 |
| | no answer | destruction-failure(step-1), nothing committed: the purge commits only with step 2's deletion record | Action wiring 14; Execution Contract Read 4; Invariant 4.2 |
| the read of the pair from event to attestation, step 2 | an entry, at once or once the rebuild has run | the attestation id the deletion record carries under the key word attestation id | Action wiring 18 |
| | no entry once the rebuild has run, and no destruction record: the event's data unreadable (event to attestation 2b) | destruction-failure(step-2), nothing committed, the retention as found | Action wiring 20; Execution Contract Read 4 |
| DeletionRecord.record_destruction, step 2 | recorded | ok | Action wiring 16 through 18, 21 |
| | duplicate | the deletion record already recorded adopted as landed: ok | Action wiring 22; Deletion Record Operation 4 |
| | invalid-request, storage-failure or state-unavailable | destruction-failure(step-2), nothing committed, the retention as found | Action wiring 23; Execution Contract Read 4 |
| | no answer | destruction-failure(step-2); a write that landed commits step 1's purge with it, an open entry the caller re-drives | Action wiring 24; Execution Contract Error model 1 |
| the reserved-reference facts' write, step 2 | written | committed with the deletion record | Action wiring 19; Invariant 4.2 |
| | refused | destruction-failure(step-2), nothing committed, the retention as found | Action wiring 23; Execution Contract Read 4 |
| a read at step 2 | a failed read or an invalid-query | the step's destruction-failure, its write not issued | Action wiring 23; Capability requirement 3a |
| | no answer | destruction-failure(step-2), no further write | Action wiring 24 |

**The scan's halves: what the reads answer.**

| Half | What the reads answer | Lands | Owner |
|---|---|---|---|
| second | an attestation in neither enumeration of the binding set, the attestation records enumerated before the audit log | an orphan | Second half 1, 1a, 2, 14, 15 |
| second | under the critical section keyed by its attestation id, the orphan compensated, reported beyond horizon or narrated | no second write of that kind | Second half 8, 10, 17; Compensation 10, 11 |
| second | an orphan past horizon, uncompensated and unreported | the beyond-horizon report, and no compensation | Second half 4 through 7 |
| second | an orphan inside horizon and uncompensated | the intent, then the compensation | Compensation 1, 3, 4, 9; Second half 9, 11, 13 |
| second | an event whose data is unreadable and that no destruction record names | no compensation in the run, a compliance alert, an outage of Event Log | Second half 18; Term dependency outage |
| third | an event whose event to retention entry is missing after the rebuild | a true miss: the critical section keyed by the payload's attestation id | Third half 1 through 3, 5 |
| third | a retention, at the re-read under the critical section | no placement | Third half 6; Invariant 2.3 |
| third | a true miss, at the re-read | the intent, the placement under the resolved policy, then the compensation | Third half 7 through 10, 15 |
| third | an owed narration | its repair recorded, the retention confirmed under the critical section first | Third half 12, 13 |
| third | an intent past the horizon | no finding | Third half 14 |
| third | a true miss whose data is unreadable | no attestation id to key a critical section by, so no write; an outage of Event Log | Third half 5; Reconciliation 6; Term dependency outage |
| every half | a failed read, an invalid-query or no answer | nothing decided or written for the acts that read would have decided, which the next run reads again | Execution Contract Read 2, Execution Contract Error model 1; Capability requirement 3a; Reconciliation 7; reconciliation cadence 1 |
| every half | failed reads or no answers standing longer than the failing call's own bound (Term no answer) | a dependency outage: the liveness arms suspended, every outstanding finding surfaced, the outage recorded | Term dependency outage; Composition-level invariant 1 |

**The scan: a reconciliation-path [Record Action]**, by position. The run's first goes alone, and none starts after it until it has returned, so a first that gives no answer starts no other in the run (Invariant 1.10, 1.11).

| [Record Action] answers | the intent | the compensation | the beyond-horizon report |
|---|---|---|---|
| event id | the act the intent announces (Compensation 3; Third half 8) | the finding reconciled (Second half 13; Third half 10) | the orphan reported (Second half 6, 8) |
| invalid-credential | a deployment fault, no retry in the run (Compensation 17) | the same | the same |
| invalid-request(step-1) or invalid-request(step-2) | nothing committed, a deployment fault, retried on the next run (Compensation 14, 15) | the same | the same |
| invalid-request(step-3) or invalid-request(step-4) | its evidence kept, a deployment fault, no retry in the run, retried on the next run, and no further reconciliation-path [Record Action] in the run (Compensation 13 through 15; Invariant 1.12) | the same | the same |
| recording-failure(step) | nothing committed, no retry in the run, retried on the next run, an alert where it stands across two runs (Third half 11; Compensation 15, 16) | the same | the same |
| state-unavailable | as a recording-failure (Compensation 18) | the same | the same |
| no answer | not issued again under the lease, and no act started on it (Per-act critical section 17; Compensation 3; Third half 8); the next run reads narrated before it records again (Compensation 10, 11) | not issued again under the lease; the next run reads compensated attestations, or confirms the retention, before it records again (Per-act critical section 17; Second half 9, 10; Third half 13) | not issued again under the lease; the next run reads reported beyond horizon before it reports again (Per-act critical section 17; Second half 7, 8) |

**The scan: the third half's placement.**

| RetentionWindow.place_under_retention answers | Lands | Owner |
|---|---|---|
| retention id | the compensation | Third half 9 |
| invalid-policy, policy-not-found | no retry in the run, a deployment fault; no compensation, the finding left to the next run | Third half 9, 16, 17; Reconciliation 4 |
| any other refusal, or state-unavailable | no retry in the run; no compensation, the finding left to the next run | Third half 9, 16; Reconciliation 4 |
| no answer | not issued again under the lease; the next run confirms the retention under the critical section before it records the compensation | Per-act critical section 17; Third half 6, 12, 13 |

**Leases: the take.** A leg takes no critical section where its remainder does not exceed the half's work bound: the act is skipped and the deployment alerted (Per-act critical section 13d, 13e). The cascade of Defensible Retention's takes its own section (Defensible Retention, Closure table).

| take answers | [Seal Now]: take, the sealing lock | a leg: try_take, keyed by the act's id |
|---|---|---|
| granted | the read of the uncovered mark (seal now 13, 17) | the half's predicate read again under the critical section (Second half 9, 17; Third half 6) |
| unavailable, or held | [Recording Failure], before-seal (seal now 20, 29) | the act skipped for the rest of the run, with no wait (Per-act critical section 5, 6) |
| no answer | the lease expired for the grant: [Recording Failure], before-seal, no write (Per-act critical section 16; seal now 19, 20, 29) | the act skipped for the rest of the run (Per-act critical section 13c, 16) |

**Leases: the remaining reading** behind a write.

| remaining answers | [Seal Now] | a leg |
|---|---|---|
| live | the write (seal now 19) | the write (Per-act critical section 13b) |
| expired, none, or no answer (Term lease; Per-act critical section 16) | no further write and [Recording Failure] carrying the seal position where the lease stood expired (seal now 29), or, once the coverage write has answered written, the evidence id with the mark left set; a deployment fault and the bound declared anew (seal now 9, 19, 20, 25 through 27) | no further write, the act skipped for the rest of the run, a deployment fault (Per-act critical section 13b, 13c, 13e) |

**Leases: the release.** Every release leaves the holder's answer as it stands: no rule here refuses on a release's answer (Execution Contract Refusal 1), and once its coverage write has answered written [Seal Now] has no rejection open (seal now 8, 9, 20). A release that gives no answer reads the grant expired and is not issued again (Per-act critical section 16, 17). A holder releases on return (Per-act critical section 2b; seal now 21), save Defensible Retention's cascade, or its first half re-driving one, whose delegation gave no answer: it keeps the lease to its instant (Defensible Retention Cascade critical section 1).

---

#### Record Action contract

```
record_action(action_ref, actor_ref, credential, data)
  answers event_id
  refuses invalid-credential | invalid-request(step, committed_ids) | recording-failure(step)
```

Term committed ids: committed_ids — the ids of the writes an invalid-request refusal leaves committed, so a caller can read the partial state back rather than search for it: none at step-1 and step-2, the step-2 attestation id at step-3, and the step-2 attestation id and the step-3 event id at step-4 (record action step 7.10, 7.11, 7.15, 7.16).

Validates the caller's primitives, attests the actor, appends the event, places the retention, links the three in the derived indexes, and under per-event cadence fires a seal.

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
       record action step 1.4a: [Record Action] step 1 MUST land invalid-request(step-1) for a payload written in the reserved namespace carrying no subject-kind discriminator.
       record action step 1.4b: [Record Action] step 1 MUST land invalid-request(step-1) for a payload written in the reserved namespace carrying no id for the subject.
   record action step 1.5: [Record Action] step 1 MUST NOT validate the shape of a payload written outside the reserved namespace.
   ```
   Term subject-kind discriminator: the payload field subject = attestation | event; with subject set to attestation the payload carries the orphan's attestation id, with subject set to event the event id of the unretained event whose retention the third half places.

2. **Attest.**
   ```
   record action step 2.1: [Record Action] step 2 MUST call ActorIdentity.attest(action reference, actor reference, credential), answering attestation id.
   record action step 2.2: [Record Action] step 2 MUST pass invalid-credential through unchanged.
   record action step 2.3: [Record Action] step 2 MUST land invalid-request as invalid-request(step-2).
   record action step 2.4: [Record Action] step 2 MUST land storage-failure as [Recording Failure].
   record action step 2.5: A step-2 refusal MUST record nothing further.
   record action step 2.13: IF the attest call answers no answer THEN [Record Action] MUST land recording-failure(step-2).
   record action step 2.14: [Record Action] step 2 MUST land registry-unavailable as [Recording Failure] (Execution Contract Constituent failure 2).
   ```
3. **Append.**
   ```
   record action step 3.1: [Record Action] step 3 MUST call EventLog.append with the full constructed payload, answering event id.
   record action step 3.2: The composition MUST NOT supply recording instant.
   record action step 3.3: [Record Action] step 3 MUST land storage-failure as [Recording Failure].
   record action step 3.4: [Record Action] step 3 MUST land invalid-payload as invalid-request(step-3).
   record action step 3.7: IF the append answers no answer THEN [Record Action] step 3 MUST land recording-failure(step-3).
   ```
4. **Place under retention.**
   ```
   record action step 4.3: [Record Action] step 4 MUST call RetentionWindow.place_under_retention(event id, resolved policy) with record reference set to event id, answering retention id.
   record action step 4.5: [Record Action] step 4 MUST land invalid-request as invalid-request(step-4).
   record action step 4.6: [Record Action] step 4 MUST land invalid-policy and policy-not-found as invalid-request(step-4).
   record action step 4.7: The deployment MUST alert on invalid-policy and policy-not-found as a deployment fault.
   record action step 4.8: [Record Action] step 4 MUST land storage-failure as [Recording Failure].
   record action step 4.9: IF the placement answers no answer THEN [Record Action] step 4 MUST land recording-failure(step-4).
   record action step 4.10: [Record Action] step 4 MUST land registry-unavailable as [Recording Failure] (Execution Contract Constituent failure 2).
   ```
5. **Record the indexes.**
   ```
   record action step 5.1: [Record Action] step 5 MUST record event to attestation, event to retention and event to sequence for the event.
   record action step 5.2: [Record Action] step 5 MUST take sequence number from the read-back.
   record action step 5.3: The read-back MUST run from the high-water mark plus one with no upper bound.
   record action step 5.4: The read-back MUST match the returned event id by equality.
   record action step 5.5: IF the read-back returns no event carrying the event id THEN [Record Action] step 5 MUST fall back to the rebuild of event to sequence.
   record action step 5.6: [Record Action] step 5 MUST NOT guess a sequence number.
   record action step 5.8: The composition MUST NOT depend on the append result surfacing sequence number.
   record action step 5.9: The composition MUST treat a step-5 failure as a rebuild trigger.
   record action step 5.10: A step-5 failure MUST NOT land [Recording Failure].
   ```
   Term read-back: the open-upper-bound read through `EventLog.read` over the unsealed tail past the high-water mark (record action step 5.3).

   Term high-water mark: the greater of sealed through and the highest sequence number this instance has itself recorded into event to sequence.

6. **Seal under per-event cadence.**
   ```
   record action step 6.1: IF seal cadence EQUALS per-event THEN [Record Action] step 6 MUST seal through [Seal Now].
   record action step 6.2: IF seal cadence DOES NOT EQUAL per-event THEN [Record Action] step 6 MUST defer sealing to the next cadence firing.
   record action step 6.3: A cadence firing MUST seal the slice.
   record action step 6.4: A seal failure at step 6 MUST NOT reject [Record Action].
   record action step 6.5: The deployment MUST alert on a step-6 seal failure other than [Nothing To Seal] with the cause: the reason of a [Mechanism Failure], the seal position of a [Recording Failure].
   record action step 6.6: The next cadence firing MUST retry the seal.
   ```
7. **Return.**
   ```
   record action step 7.1: [Record Action] step 7 MUST return event id.
   record action step 7.15: An invalid-request(step-3) refusal MUST carry the step-2 attestation id.
   record action step 7.16: An invalid-request(step-4) refusal MUST carry the step-2 attestation id and the step-3 event id.
   record action step 7.5: [Record Action] MUST NOT land a non-storage refusal of steps 3 through 4 as [Recording Failure].
   record action step 7.8: The invocation MUST NOT write a compensation for the partial state the invocation left.
   record action step 7.9: An invalid-request refusal MUST carry the step that landed the refusal: step-1, step-2, step-3 or step-4.
   record action step 7.10: An invalid-request(step-1) or invalid-request(step-2) refusal MUST leave nothing committed.
   record action step 7.11: An invalid-request(step-3) refusal MUST leave the step-2 attestation committed, and an invalid-request(step-4) refusal MUST leave the step-2 attestation and the step-3 event committed.
   NOTE: the refusal's evidence — what step 7.11 keeps is written in the refusal's own transaction, a domain choice by the maintainer's ruling of 2026-10-20 (Decisions) and the declared partial-failure surface the section titled *Substrate composition invocation* in `execution-contract.md` names for this action; the section titled *The pipeline applies to composition actions* in `execution-contract.md` states the multi-write obligation without it.
   record action step 7.12: An invalid-request(step-3) or invalid-request(step-4) refusal MUST surface the partial state the invocation left.
   record action step 7.13: A caller other than the scan MUST NOT retry [Record Action] on an invalid-request(step-3) or invalid-request(step-4) refusal.
   record action step 7.14: IF [Record Action] step 2 lands storage-failure THEN [Record Action] MUST return recording-failure(step-2) (Execution Contract Constituent failure 1).
   ```
   Term non-storage refusal: invalid-payload at step 3; invalid-request, invalid-policy or policy-not-found at step 4 — the refusals that keep the partial state of record action step 7.11; registry-unavailable, an outage, is none (record action step 2.14, 4.10).

---

#### Seal Now contract

```
seal_now()
  answers evidence_id
  refuses nothing-to-seal | mechanism-failure(reason) | invalid-request | recording-failure(position)
```

Under interval or on-demand cadence, seals the current unsealed tail; [Record Action] step 6, the per-event retry of seal cadence 6 and Defensible Retention's cascade at its step 0 reach it too.

```
seal now 1: [Seal Now] MUST read the tail position by the slice read.
seal now 1a: The count of events [Seal Now] takes from the read MUST NOT EXCEED slice cap.
seal now 2: [Seal Now] MUST NOT read next sequence number.
seal now 3: IF the slice read returns no event THEN [Seal Now] MUST land [Nothing To Seal].
seal now 4: [Seal Now] MUST call TamperEvidence.seal(slice reference, mechanism credential) over the slice.
seal now 5: [Seal Now] MUST record the seal coverage entry for evidence id as the slice and advance sealed through to the tail position.
seal now 6: [Seal Now] MUST land mechanism-failure(reason) as [Mechanism Failure] carrying the reason unchanged.
seal now 7: [Seal Now] MUST pass invalid-request through unchanged.
seal now 8: [Seal Now] MUST land storage-failure as [Recording Failure], a [Seal Now] whose coverage entry of seal now 5 has landed excepted (seal now 9).
seal now 9: IF [Seal Now] rejects THEN sealed through MUST NOT advance, a [Seal Now] whose coverage write gave no answer excepted (seal now 24; Execution Contract Error model 1).
seal now 10: IF [Seal Now] rejects THEN [Seal Now] MUST NOT write a seal coverage entry, a [Seal Now] whose coverage write gave no answer excepted (seal now 24; Execution Contract Error model 1).
seal now 11: IF [Seal Now] rejects THEN the next cadence firing MUST recompute the slice and seal what is not covered.
seal now 12: The composition MUST NOT expose a re-sealing surface.
seal now 13: IF the uncovered mark IS set OR IS unknown OR the ranges index IS absent at the take THEN [Seal Now] MUST NOT read sealed through BEFORE rebuilding the ranges of seal coverage from the seal records.
seal now 14: IF the coverage write of seal now 5 fails after the seal call of seal now 4 returned THEN [Seal Now] MUST land storage-failure as [Recording Failure].
seal now 15: [Seal Now] MUST NOT issue the seal call of seal now 4 BEFORE setting the uncovered mark.
seal now 16: [Seal Now] MUST clear the uncovered mark ONLY IF the coverage entry of seal now 5 has landed OR the seal call of seal now 4 has answered a rejection that wrote no evidence OR the rebuild of seal now 13 has completed.
seal now 17: [Seal Now] MUST read sealed through from the seal coverage ranges under the sealing lock.
seal now 18: [Seal Now] MUST NOT read sealed through from a process-local cache.
seal now 19: IF the sealing lock's lease EQUALS expired THEN [Seal Now] MUST NOT issue a further write.
seal now 20: IF the sealing lock's lease EQUALS expired OR the take answers unavailable THEN [Seal Now] MUST land [Recording Failure], a [Seal Now] whose coverage entry of seal now 5 has landed excepted (seal now 9).
seal now 21: [Seal Now] MUST release the sealing lock on return.
seal now 22: [Seal Now] MUST set the uncovered mark carrying [Seal Now]'s own holder value.
seal now 23: [Seal Now] MUST clear the uncovered mark ONLY by a compare against the holder value the mark carried when [Seal Now] last read the mark under [Seal Now]'s live lease — [Seal Now]'s own once [Seal Now] has set the mark (seal now 15, 22), the value found at the rebuild — AND MUST issue the compare ONLY IF [Seal Now]'s lease EQUALS live.
seal now 24: IF the seal call or the coverage write answers no answer THEN [Seal Now] MUST land [Recording Failure] AND MUST leave the uncovered mark set.
seal now 25: A [Seal Now] stopped by an expired lease under seal now 19 MUST surface a compliance alert as a deployment fault.
seal now 26: IF a [Seal Now] is stopped under seal now 19 THEN the deployment MUST declare seal completion bound anew.
seal now 27: IF seal completion bound is declared anew THEN the instance MUST run Instance start 23 and Instance start 25 against the new bound.
seal now 28: IF a call [Seal Now] issues BEFORE the seal call of seal now 4 answers no answer AND no rule above names the arm THEN [Seal Now] MUST land [Recording Failure] AND MUST issue no further write.
seal now 29: A [Recording Failure] from [Seal Now] MUST carry the seal position of the failure.
```

Term seal position: before-seal | seal-no-answer | after-seal — where a failure of [Seal Now] stands against the seal's commit, the one thing a caller needs of it: before-seal where the seal call was not issued or was refused with no evidence written (seal now 16), so no seal stands and the next firing cuts the slice again; seal-no-answer where the seal call answered nothing (seal now 24), so a seal may stand and the next taker's rebuild finds it (seal now 13); after-seal where the seal call answered an evidence id and the coverage entry has not landed (seal now 14, 24), so a seal stands and the next taker's rebuild finds it. The cause of the failure, a database refusal or lock contention, changes nothing the caller does.

Term slice: the sequence-number range from `(sealed_through + 1)` to the tail position, inclusive.

Term slice read: `EventLog.read` over the sequence-number range from `(sealed_through + 1)` through `(sealed_through + slice_cap)`.

Term tail position: the highest sequence number the slice read returns; an empty result of that read means the unsealed tail is empty (Event Log State 5, State 6; Execution Contract Database 1).

---

#### Read Events contract

```
read_events(range)
  answers events
  refuses invalid-query
```

The passthrough read: a composing layer's read of the audit log by sequence-number range or by wall-time range, passed to Event Log's read and answered as Event Log answers it, a destroyed event's data field unreadable (Action wiring 1 through 6). It changes no state and joins nothing; [Read Record] is the join.

Term read range: a sequence-number range or a wall-time range, the two ranges `EventLog.read` takes; the open-upper-bound read is a sequence-number range with no upper bound.

---

#### Read Record contract

```
read_record(event_id)
  answers audit_record | not-known
```

The consolidated read surface: a pure projection, the surface Invariant 6 rests on and the one [Audit Record] is produced by.

```
read record 1: [Read Record] MUST NOT change state.
read record 2: [Read Record] MUST NOT produce an audit event.
read record 3: [Read Record] MUST NOT carry a permissions layer at this composition.
read record 4: [Read Record] MUST NOT verify.
```

Steps:

1. **Read the retention record.**
   ```
   read record step 1.1: [Read Record] step 1 MUST read the retention record through event to retention.
   ```
2. **Read the event.**
   ```
   read record step 2.1: [Read Record] step 2 MUST read the event per event to sequence 4 and event to sequence 5.
   ```
3. **Decide not-known.**
   ```
   read record step 3.1: IF no retention record EXISTS AND no log entry EXISTS THEN [Read Record] step 3 MUST land not-known.
   read record step 3.2: [Read Record] MUST NOT land not-known for an event id with a log entry.
   read record step 3.3: The deployment MUST alert on a retention record whose event id resolves to no log entry as a deployment fault.
   ```
4. **Assemble the [Audit Record].**
   ```
   read record step 4.1: IF retention state EQUALS retained AND the event's data IS NOT unreadable THEN [Read Record] step 4 MUST assemble and return the audit record.
   read record step 4.2: IF retention state EQUALS retained AND the event's data IS NOT unreadable THEN [Read Record] step 4 MUST report coverage status per event.
   read record step 4.3: IF retention state EQUALS retained AND the event's data IS NOT unreadable AND a covering seal EXISTS THEN [Read Record] step 4 MUST return the covering seal's full range.
   read record step 4.4: WHEN retention state EQUALS purged:
       read record step 4.4a: IF a destruction record EXISTS for the event THEN [Read Record] step 4 MUST read action reference, actor reference and attestation instant from the attestation records through the pair alone.
       read record step 4.4b: [Read Record] step 4 MUST NOT read the who, the what and the when from the event payload.
       read record step 4.4c: [Read Record] step 4 MUST return no data.
       read record step 4.4g: IF no destruction record EXISTS for the event AND the event's data IS NOT unreadable THEN [Read Record] step 4 MUST read action reference, actor reference and attestation instant from the attestation records through event to attestation's entry for the event.
       read record step 4.4h: IF no destruction record EXISTS for the event AND the event's data IS unreadable THEN [Read Record] step 4 MUST answer no answer, the unreadable payload standing as an outage of Event Log (Term dependency outage).
       read record step 4.4i: IF a destruction record EXISTS for the event OR the event's data IS NOT unreadable THEN [Read Record] step 4 MUST assemble and return the audit record.
       read record step 4.4j: IF a destruction record EXISTS for the event OR the event's data IS NOT unreadable THEN [Read Record] step 4 MUST report coverage status per event.
   read record step 4.5: IF retention state EQUALS retained AND the event's data IS unreadable THEN [Read Record] step 4 MUST NOT return BEFORE re-reading the retention.
   read record step 4.6: IF the retention state EQUALS purged at the re-read THEN [Read Record] step 4 MUST answer as for step 4.4.
   read record step 4.7: IF the retention state EQUALS retained at the re-read THEN [Read Record] step 4 MUST answer no answer, the unreadable payload standing as an outage of Event Log (Term dependency outage).
   ```
   Term audit record: the join of the event's action reference, actor reference, sequence number, recording instant and, for a live event, data (read record step 4.1, 5.1), and for a purged event none (read record step 4.4c); the attestation id from event to attestation; the retention record's retention id, policy reference, state, retention deadline, purge deadline and purge instant where set; and the coverage status.

   Term coverage status: covered (the covering evidence id with the seal's full sequence-number range, sealing instant, and anchoring instant where the mechanism anchors) | unsealed tail (sequence number EXCEEDS sealed through) | records-purged (the event's own sequence number is a member of the covering seal's purged events) | partially purged (the event's sequence number is not a member while another member's is).

   Term destruction record: the event's deletion record — the one record of the deletion records whose destroyed pattern is `event-log` and whose destroyed id is the event's event id, recorded at [Record Destruction] step 2 (Action wiring 16 through 18), which adds the event's sequence number to the covering seal's purged events and carries the pair — with, for an `audit.compensation` or `audit.reconciliation` event, the reserved-reference facts recorded beside it (Action wiring 19); the erasure outcome is no part of it (Defensible Retention erasure outcomes 2, Defensible Retention erasure outcomes 4).

   Term pair: the destruction record's `(event_id, attestation_id)`, captured at [Record Destruction] step 2: the deletion record's destroyed id, and the key value it carries under the key word attestation id.

   Term who / what / when: the attestation's actor reference, action reference and attestation instant.

5. **Orphan window.**
   ```
   read record step 5.1: IF a log entry EXISTS AND no retention record EXISTS AND the event's data IS NOT unreadable THEN [Read Record] step 5 MUST return the audit record with retention status unresolved (compensation window).
   read record step 5.2: [Read Record] step 5 MUST NOT fabricate a retention.
   read record step 5.3: IF a log entry EXISTS AND no retention record EXISTS AND the event's data IS unreadable THEN [Read Record] step 5 MUST answer no answer, the unreadable payload standing as an outage of Event Log (Term dependency outage).
   ```
6. **No verification** (read record 4). [Read Record] presents; [Verify Record] proves. The split is forced by Invariant 7 — verification needs the original payload re-presented, and a read surface that fetched it internally would destroy the asymmetry the composition exists to surface. The who it presents is the record's word until [Verify Record] answers verified, its step 3 calling Actor Identity's verify (Actor Identity Composition note 3) and its step 5 holding the stored event to the sealed one (verify record step 5.5).

---

#### Verify Record contract

```
verify_record(event_id, original_event_payload)
  answers outcome | not-known
```

outcome is `verified` | `failed-verification(reason)` | `unverifiable(reason)`, each of which may additionally carry the qualifier `(compensation-window)`.

```
verify record 1: The qualifier (compensation-window) MUST ride a separate channel beside the outcome.
NOTE: watch the side-channel qualifier (verify record 1).
verify record 2: The composition MUST NOT fold the qualifier into a reason.
verify record 3: The composition MUST NOT promote the qualifier to an outcome.
verify record 4: not-known MUST NOT carry the qualifier.
verify record 5: IF the outcome is failed-verification or unverifiable THEN [Verify Record] MUST NOT return BEFORE re-reading the retention through event to retention.
verify record 6: IF the retention state EQUALS purged at the re-read THEN [Verify Record] MUST land failed-verification(purged).
```

Steps:

1. **Retention state first.**
   ```
   verify record step 1.1: [Verify Record] step 1 MUST read the retention record through event to retention.
   verify record step 1.2: IF retention state EQUALS purged THEN [Verify Record] step 1 MUST land failed-verification(purged).
   verify record step 1.3: [Verify Record] MUST NOT run step 3 for a purged event.
   ```
2. **Log presence.**
   ```
   verify record step 2.1: [Verify Record] step 2 MUST read the event per event to sequence 4 and event to sequence 5.
   verify record step 2.2: IF no retention record EXISTS AND no log entry EXISTS THEN [Verify Record] step 2 MUST land not-known.
   verify record step 2.3: IF a log entry EXISTS AND no retention record EXISTS AND the event's data IS NOT unreadable THEN [Verify Record] MUST proceed to step 3 and carry the qualifier on the outcome.
   verify record step 2.4: IF a log entry EXISTS AND the event's data IS unreadable THEN [Verify Record] step 2 MUST NOT return BEFORE re-reading the retention through event to retention.
   verify record step 2.5: IF the event's data IS unreadable AND the retention state EQUALS purged at the re-read THEN [Verify Record] step 2 MUST land failed-verification(purged).
   verify record step 2.6: IF the event's data IS unreadable AND the retention state DOES NOT EQUAL purged at the re-read THEN [Verify Record] step 2 MUST answer no answer, the unreadable payload standing as an outage of Event Log (Term dependency outage).
   verify record step 2.7: [Verify Record] MUST NOT run step 3 for an event whose data IS unreadable.
   ```
3. **Attestation.**
   ```
   verify record step 3.1: [Verify Record] step 3 MUST call ActorIdentity.verify on event to attestation's entry for the event id.
   verify record step 3.2: [Verify Record] step 3 MUST land a failed-verification(reason) whose reason DOES NOT EQUAL registry-unavailable with the reason prefixed attestation-.
   verify record step 3.3: [Verify Record] step 3 MUST route registry-unavailable to step 6.
   verify record step 3.4: [Verify Record] step 3 MUST land Actor Identity's not-known as failed-verification(attestation-not-known).
   verify record step 3.5: IF step 3 lands failed-verification AND the retention state DOES NOT EQUAL purged at the re-read THEN [Verify Record] MUST return the step-3 outcome.
   verify record step 3.6: IF step 3 lands failed-verification THEN [Verify Record] MUST NOT run steps 4, 5 and 6.
   verify record step 3.7: IF step 3 routes registry-unavailable THEN [Verify Record] MUST NOT run steps 4 and 5.
   verify record step 3.8: [Verify Record] MAY run steps 4 and 5 ONLY IF step 3 landed verified.
   ```
4. **Locate the covering seal.**
   ```
   verify record step 4.1: [Verify Record] step 4 MUST locate the covering seal.
   verify record step 4.2: IF partly-purged coverage EXISTS THEN [Verify Record] step 4 MUST land unverifiable(partially-purged-coverage).
   verify record step 4.3: IF partly-purged coverage EXISTS THEN [Verify Record] MUST NOT run step 5.
   verify record step 4.4: IF no covering seal EXISTS AND unsealed tail mode EQUALS strict THEN [Verify Record] step 4 MUST land failed-verification(unsealed).
   verify record step 4.5: WHEN no covering seal EXISTS AND unsealed tail mode EQUALS lenient:
       verify record step 4.5a: [Verify Record] step 4 MUST treat coverage as satisfied.
       verify record step 4.5b: [Verify Record] MUST skip step 5 and proceed to step 6.
   ```
   Term partly-purged coverage: a covering seal whose purged events is non-empty and does not contain the event's own sequence number.

5. **Seal.**
   ```
   verify record step 5.1: [Verify Record] step 5 MUST call TamperEvidence.verify(evidence id, original event payload).
   verify record step 5.2: [Verify Record] step 5 MUST land a failed-verification(reason) whose reason DOES NOT EQUAL mechanism-verification-unavailable with the reason prefixed seal-.
   verify record step 5.3: [Verify Record] step 5 MUST route mechanism-verification-unavailable to step 6.
   verify record step 5.4: [Verify Record] step 5 MUST land Tamper Evidence's not-known as failed-verification(seal-not-known).
   verify record step 5.5: IF TamperEvidence.verify answers verified THEN [Verify Record] step 5 MUST compare the presented member with the stored event, byte for byte, the data member as bytes alone (Primitive policy 16).
   verify record step 5.6: IF member mismatch EXISTS THEN [Verify Record] step 5 MUST land failed-verification(seal-proof-invalid).
   ```
   Term slice first: the first sequence number of the covering seal's slice, which the slice reference encodes (seal coverage 13).

   Term member position: `((sequence_number - slice_first) + 1)` — the event's place in original event payload, counted from the presentation's first member.

   Term presented member: the member of original event payload at the member position; the event's payload as the seal committed it where the presentation is the record set the seal committed.

   Term stored event: the event's payload as [Verify Record] step 2 read it (event to sequence 5), from which event to attestation takes the link step 3 verifies (event to attestation 1, 2b).

   Term member mismatch: a presented member that differs, byte for byte, from the stored event.

   The seal proves the presentation and step 3 proves the stored link; step 5.5 ties the two, so verified never stands over a stored event altered after sealing while the caller presents the original from an archive. A member mismatch answers what an altered stored event presented as stored answers, `failed-verification(seal-proof-invalid)`: the composition cannot tell an altered store from a caller's wrong presentation of the right count, and reads both as the record's, as it reads a presentation that breaks Primitive policy 26 (Capability requirement 6a, 6b).

6. **Availability arm.**
   ```
   verify record step 6.1: [Verify Record] step 6 MUST land unverifiable(attestation-registry-unavailable) for registry-unavailable.
   verify record step 6.2: [Verify Record] step 6 MUST land unverifiable(seal-mechanism-verification-unavailable) for mechanism-verification-unavailable.
   ```
7. **Verified.**
   Term standing finding: a `failed-verification(reason)` or `unverifiable(reason)` outcome one of steps 1–6 landed.
   ```
   verify record step 7.1: IF no standing finding EXISTS THEN [Verify Record] step 7 MUST land verified.
   verify record step 7.2: IF step 2 established the compensation window THEN the returned outcome MUST carry the qualifier.
   ```

---

#### Record Destruction contract

```
record_destruction(event_id)
  answers ok
  refuses not-known | retention-period-not-elapsed | destruction-failure(step)
```

For an event whose retention has elapsed, the app action that ends the event's retention and records the event's destruction, in one transaction (Invariant 4.2): step 1 is Retention Window's purge of the event's retention, the state transition alone; step 2 is Deletion Record's record of the destruction, made before anything is destroyed and carrying the event's attestation id, so the pair is a key value. Where the two atoms' fields meet: Retention Window's record reference, which is the event id (event to retention), is Deletion Record's destroyed id; Retention Window's retention id is Deletion Record's authority reference, under the authority kind retention-purge; and the event's attestation id is the deletion record's one key value, under the key word attestation id, the key Actor Identity offers. The action supplies the rest: the destroyed pattern `event-log` and reconciliation operator as the actor reference. It seals nothing, destroys no content and disposes of no seal; asking for the seal, calling this action and delegating the destruction of the content is [Defensible Retention](./defensible-retention.md)'s purge_event. The arms: ok when the deletion record stands, a repeat adopting the deletion record already recorded; not-known for an id no constituent knows; retention-period-not-elapsed when Retention Window's no-early-purge gate refuses; [Destruction Failure] carrying the step, which, as every refusal, commits nothing (Execution Contract Read 4, Database 1), the retention standing as the call found it, a call whose answer was lost excepted (Execution Contract Error model 1).

The two calls are the action's own lines, not a bond: Retention Window's purge offers no follow-up, since a purge erases the record its retention names where no composing pattern owns the destruction (Retention Window Operation 13b) and Bonds Follow-up 9 keeps a follow-up from following an action Execution Contract Undo 1 makes irreversible.

```
Action wiring 7: IF no retention record EXISTS AND no log entry EXISTS THEN [Record Destruction] MUST land not-known.
Action wiring 8: [Destruction Failure] MUST carry EXACTLY ONE OF step-1, step-2.
```

Steps:

1. **Purge the retention.**
   ```
   Action wiring 9: [Record Destruction] step 1 MUST call RetentionWindow.purge with the retention id event to retention holds for the event.
   Action wiring 10: [Record Destruction] step 1 MUST pass retention-period-not-elapsed through unchanged.
   Action wiring 11: [Record Destruction] step 1 MUST pass not-known through unchanged.
   Action wiring 12: IF step 1 lands not-retained THEN [Record Destruction] MUST resume from step 2.
   Action wiring 13: [Record Destruction] step 1 MUST land storage-failure as destruction-failure(step-1).
   Action wiring 14: IF the purge answers no answer THEN [Record Destruction] step 1 MUST land destruction-failure(step-1).
   ```
2. **Record the deletion record, before anything is destroyed.**
   ```
   Action wiring 15: [Record Destruction] MUST NOT call DeletionRecord.record_destruction BEFORE RetentionWindow.purge has answered at step 1 (Invariant 4.2).
   Action wiring 16: [Record Destruction] step 2 MUST call DeletionRecord.record_destruction with the event id as the destroyed id and the retention id as the authority reference.
   Action wiring 17: [Record Destruction] step 2 MUST pass event-log as the destroyed pattern, retention-purge as the authority kind and reconciliation operator as the actor reference.
   Action wiring 18: [Record Destruction] step 2 MUST pass the event's attestation id, read from event to attestation with rebuild-on-miss, as the one key value, under the key word attestation id.
   Action wiring 19: IF the event's action reference EQUALS audit.compensation OR the event's action reference EQUALS audit.reconciliation THEN [Record Destruction] step 2 MUST record the reserved-reference facts in the deletion record's transaction.
   Action wiring 20: IF no destruction record EXISTS for the event AND event to attestation holds no entry for the event after the rebuild of event to attestation THEN [Record Destruction] step 2 MUST land destruction-failure(step-2) AND MUST NOT call DeletionRecord.record_destruction.
   Action wiring 21: IF DeletionRecord.record_destruction answers recorded THEN [Record Destruction] MUST land ok.
   Action wiring 22: IF DeletionRecord.record_destruction answers duplicate THEN [Record Destruction] step 2 MUST adopt the deletion record as landed.
   Action wiring 23: A step-2 failure MUST land destruction-failure(step-2).
   Action wiring 24: IF a call or a read [Record Destruction] issues at step 2 answers no answer THEN [Record Destruction] MUST land destruction-failure(step-2) AND MUST issue no further write.
   ```
   Term step-2 failure: DeletionRecord.record_destruction answering invalid-request, storage-failure or state-unavailable, a write of the reserved-reference facts refused, or a read [Record Destruction] issues at step 2 failing or answering invalid-query (Capability requirement 3a).

   Term reserved-reference facts: for an `audit.compensation` or `audit.reconciliation` event, the event id with the action reference, the payload's subject-kind discriminator, the id the subject names and the payload's disposition where the payload carries one, which the composition records beside the event's deletion record, since a deletion record carries nothing of the destroyed record's payload (Deletion Record Invariant 3.1); extraction-pending against Owed Record.

### Wiring decision

*The destruction record.*

The composition's load-bearing wiring decision: when an event's retention elapses, the composition ends the one record it is permitted to end — the Retention Window record (Action wiring 9) — and has Deletion Record record the event's destruction, which adds the event's sequence number to the covering seal's purged events and keeps the event's `(event_id, attestation_id)` binding as the deletion record's destroyed id and key value before the event is destroyed (Action wiring 16 through 18), the two in one transaction (Invariant 4.2). It destroys nothing itself, disposes of no seal (Tamper Evidence Invariant 9.1, Execution Contract Atom interface 1), and re-seals nothing (seal now 12); the sealing ahead of it, the decision to ask and the delegation of the destruction of the content to the deployment's erasure mechanism are [Defensible Retention](./defensible-retention.md)'s, which owns the end of a record's life.

<details markdown="block">
<summary>WHY</summary>

*Principle.* When a regulated record reaches the end of its lifetime, the records of all four constituents must reach a coherent end state together: no retained event without attribution or integrity coverage, and no destroyed event leaving a dangling attestation or a live content claim on a seal. Coordinating that across four constituents' records is work no constituent can do — each knows only its own record — so it belongs at the composition layer, with the honest record of what the coordination achieved.

*Likely objection.* Why does the composition not delete the content directly? It knows which event, which attestation and which seal are involved.

*Mechanism that resolves it.* Two of the four constituents forbid it in their own invariant text, and a composition that overrode them would be silently substituting weaker atoms. Event Log declares only append and read, holds Invariant 1 (append-only), and routes true deletion to a composing pattern in its *Erasure where law requires it* edge case. Actor Identity's Invariant 9 states that an attestation is never deleted by the atom, and its Composition note 4 gives an attestation's retention to the composing pattern. So the destruction surface is named where the atoms say it belongs, a composing pattern, and this composition keeps the record of what that pattern was asked.

*Result.* Four constituent invariants hold verbatim over their instances — Event Log's 1 and 2, Actor Identity's 9 and 1 — which is what makes Invariant 5 a literal claim; a lawfully destroyed event still answers `failed-verification(purged)` from its *purged* record, still leaves a seal whose purged events names it, and still distinguishes lawful destruction from a missing record (Invariant 8).

</details>

#### Boundary two — the composition disposes of no seal and writes no replacement

```
Boundary two 1: EVERY seal MUST remain the only seal over the seal's range.
Boundary two 2: IF seal disposal EXISTS THEN the deployment MUST compose Deletion Record for the seal-disposal surface and the coverage bookkeeping.
Boundary two 3: IF re-sealing EXISTS THEN the deployment MUST compose Seal Lifecycle.
Boundary two 4: The composition MUST NOT carry a which-seal-is-current fact.
```

Term seal disposal: a jurisdiction's requirement to dispose of a seal — a commitment over erased personal data treated as residual personal data.

Term re-sealing: a deployment's requirement to write a second seal over a range some seal covers — a partly-purged seal's survivors made verifiable again, or a seal rotated onto a sound mechanism ahead of a deprecation.

### Reconciliation

The scan is this composition's reconciliation leg: each finding closes within the compensation window (Reconciliation 4) and the scan writes the compensating records, so something awaits its output.

#### The reconciliation scan — three halves

The composition's three liveness arms fail in three structurally different ways — a cascade that stopped partway, an attestation nothing points at, and an event nothing bounds — and each needs its own detector, predicate and compensating write. A scan that ran only the first two would carry the third state forever, because no other surface looks for it. The first half, the detector of a cascade that stopped partway, is [Defensible Retention](./defensible-retention.md)'s, which owns the cascade (Defensible Retention First half 1 through 13) and runs it as the scan's leg; the second and third halves are below, and the closure arithmetic of this pattern prices all three.

```
Reconciliation 1: The reconciliation scan MUST run a first half over purged retentions, a second half over the attestation records, and a third half over the audit log.
Reconciliation 1a: A leg MUST NOT wait for another leg's closure BEFORE the leg starts, within a half or across halves, the probe of Invariant 1.10 excepted.
Reconciliation 1b: A leg MUST NOT wait on the probe of Invariant 1.10 BEFORE taking the leg's critical section.
Reconciliation 1c: A half's enumeration MUST NOT wait for another half's enumeration.
Reconciliation 2: The scan MUST surface EVERY unreconciled finding as a compliance alert.
Reconciliation 3: The scan MUST NOT carry an unreconciled finding silently.
Reconciliation 4: The scan MUST close EVERY finding WITHIN compensation window of the finding's creation.
NOTE: watch satisfaction — what a run that misses WITHIN is (Reconciliation 4) is decided by Composition-level invariant 1 for an outage and by Check 2 otherwise; the language says nothing.
Reconciliation 5: The scan MUST read now once per run at the scan's own seam.
Reconciliation 5b: The scan MUST NOT start a run's enumeration BEFORE taking that run's reading of Reconciliation 5.
Reconciliation 5a: A leg MUST read now at the leg's take, solely to size the leg's lease under Per-act critical section 13a.
Reconciliation 6: The scan MUST NOT write BEFORE taking the per-act critical section for the act.
Reconciliation 7: EVERY half MUST decide a write by the half's own predicate, read under the critical section.
```

Term leg: one scan half's handling of one act, from its examination to its closure.

Term record edge: `(record_action_completion_bound + clock_offset_allowance)`.

Term lower edge: the point from which a half examines an act.

Term upper edge: the point past which a half examines no act.

Term horizon: the lesser of the retention periods retention policy gives an `audit.compensation` event and an `audit.reconciliation` event.

Term attestation age: `(now - attested_at)`.

Term event age: `(now - recorded_at)`.

The second half's lower edge, and the third half's for an unretained event, is the commit of the [Record Action] that wrote the record, not an age: its writes commit together (Execution Contract Database 1), so no leg reads a record action still in flight, and an attestation with no event, or an event with no retention, is the evidence a refused call left (record action step 7.11).

*Second half — the orphan-attestation predicate.*

```
Second half 1: The second half MUST build the binding set.
Second half 1a: The second half MUST NOT start the full enumeration BEFORE enumerating the attestation records.
Second half 2: The second half MUST treat an attestation absent from the binding set as an orphan.
Second half 4: IF attestation age EXCEEDS horizon AND the orphan's attestation id IS NOT IN compensated attestations AND the orphan's attestation id IS NOT IN reported beyond horizon THEN the second half MUST report the orphan as beyond the horizon.
Second half 5: IF attestation age EXCEEDS horizon THEN the second half MUST NOT write a compensation.
Second half 6: A beyond-horizon report MUST carry subject set to attestation, the attestation id and disposition set to beyond-horizon, as an audit.reconciliation record.
Second half 7: The second half MUST NOT report BEFORE reading reported beyond horizon under the critical section.
Second half 8: The second half MUST NOT report an orphan whose attestation id is a member of reported beyond horizon.
Second half 9: The second half MUST NOT write a compensation BEFORE reading compensated attestations under the critical section keyed by the orphan's attestation id.
Second half 10: The second half MUST NOT write a compensation for a reconciled orphan.
Second half 11: The second half MUST hold the critical section through the compensating write.
Second half 12: A writer other than the scan MUST NOT write an orphan's compensation.
Second half 13: IF attestation age DOES NOT EXCEED horizon THEN the second half MUST write EXACTLY ONE compensation per orphan, a duplicate of Durability 5 excepted.
Second half 14: The second half MUST take, for EVERY event the full enumeration returns whose data IS NOT unreadable, the payload's attestation id, whatever the event's retention state.
Second half 15: The second half MUST read the destruction records ONLY AFTER the full enumeration.
Second half 17: The second half MUST serve the marker reads of Second half 4 and Second half 9 and the narrated read of Compensation 10 from ONE enumeration read under the critical section, together with the destruction records read after the enumeration.
Second half 18: IF the full enumeration returns an event whose data is unreadable AND no destruction record names the event THEN the second half MUST write no compensation in the run AND MUST surface a compliance alert.
```

Term binding set: the union of the payload's attestation id of every event the full enumeration returns whose data IS NOT unreadable, whatever the event's retention state, and the attestation id values in destruction records.

Term orphan: an attestation in the database whose attestation id is in neither enumeration of the binding set.

*Third half — the unretained-event predicate.*

```
Third half 1: The third half MUST enumerate the audit log by the full enumeration.
Third half 2: The third half MUST test EVERY returned event against event to retention with rebuild-on-miss.
Third half 3: The third half MUST NOT conclude a missing retention BEFORE rebuilding event to retention.
Third half 5: The third half MUST take the critical section keyed by the event's payload attestation id for a true miss.
Third half 6: The third half MUST NOT place BEFORE re-reading event to retention under the critical section.
Third half 7: The third half MUST hold the critical section through the placement.
Third half 8: The third half MUST NOT place BEFORE the audit.reconciliation intent has landed.
Third half 9: The third half MUST NOT write the audit.compensation record BEFORE the placement has landed.
Third half 10: The audit.compensation record MUST carry subject set to event and the event id.
Third half 11: The scan MUST NOT retry within a run a reconciliation-path [Record Action] refused with recording-failure.
Third half 12: The third half MUST treat an owed narration as a repair to record.
Third half 13: The next run MUST NOT record an owed compensation BEFORE confirming under the critical section that the retention exists.
Third half 14: The third half MUST NOT treat an intent past the horizon as a finding.
Third half 15: The third half MUST place the retention under the policy resolved from the event's payload by the resolution [Record Action] step 4 uses.
Third half 16: IF the placement is refused OR answers state-unavailable THEN the third half MUST NOT retry within the run.
NOTE: watch the constituent's failed read (Third half 16).
Third half 17: The deployment MUST alert on invalid-policy and policy-not-found from the third half's placement as a deployment fault.
```

Term true miss: a miss of event to retention that survives the rebuild.

Term unretained event: an event in the audit log over which no retention record stands — the third half's finding, found as a true miss.

Term owed narration: an `audit.reconciliation` intent whose subject is set to event, carrying no disposition, older than record edge, inside the horizon, whose subject has no matching `audit.compensation` record — both read composition-side out of the full enumeration filtered on the two reserved references.

The compensating placement takes no policy of its own: the event is in the log with the action reference, actor reference and data a selector reads, so the third half resolves the policy exactly as step 4 would have (Third half 15, Primitive policy 17), and a knob that is a policy reference gives the same one. Retention Window starts the clock at placement, so an event the scan places late is retained for the retention period from the placement, over-retained by the scan's delay, which the compensation window bounds (Retention Window State 4).

*Where the compensation lands — the composition is its own event log.*

```
Compensation 1: The scan's second half and third half MUST record EVERY finding as an audit.reconciliation event through [Record Action].
Compensation 2: The scan MUST record one audit.reconciliation record per finding, the beyond-horizon report of Second half 6 excepted (Compensation 11).
Compensation 3: The scan MUST NOT write a compensating act BEFORE the finding's audit.reconciliation record has landed.
Compensation 4: The scan MUST record EVERY compensating write as an audit.compensation event through [Record Action].
Compensation 5: The scan MUST supply actor reference set to reconciliation operator and credential set to reconciliation operator credential at EVERY reconciliation-path [Record Action].
Compensation 6: The composition MUST NOT grow composition records for the reconciliation history.
Compensation 7: The composition MUST NOT add an action for the reconciliation path.
Compensation 8: The composition MUST place a reconciliation-path event under retention policy like any other event.
Compensation 9: A finding's audit.reconciliation record MUST carry subject and the id the subject names.
Compensation 10: The scan MUST NOT record a finding's audit.reconciliation record BEFORE reading narrated under the critical section.
Compensation 10a: The narrated read MUST take the subject and the id from EVERY destruction record whose action reference EQUALS audit.reconciliation, a purged intent standing as narrated as a live one.
Compensation 11: IF the finding is narrated THEN the scan MUST NOT record a second audit.reconciliation record for the finding, the beyond-horizon report of Second half 6 over an orphan whose only record is the orphan's intent excepted.
Compensation 13: The scan MUST NOT retry within a run a reconciliation-path [Record Action] refused with invalid-request(step-3) or invalid-request(step-4).
Compensation 14: The deployment MUST alert on an invalid-request refusal of a reconciliation-path [Record Action] as a deployment fault.
Compensation 15: The scan MUST retry on the next run the write of a finding whose reconciliation-path [Record Action] was refused with invalid-request or recording-failure, AND MUST NOT record again a write that has landed (Compensation 10, Compensation 11, Second half 9, Second half 10).
Compensation 16: The deployment MUST alert on a reconciliation-path recording-failure standing across two runs.
Compensation 17: IF a reconciliation-path [Record Action] is refused with invalid-credential THEN the scan MUST alert as a deployment fault AND MUST NOT retry within the run.
Compensation 18: The scan MUST treat a reconciliation-path [Record Action] that answers state-unavailable as refused with recording-failure.
NOTE: watch the constituent's failed read (Compensation 18).
```

Term intent: a finding's `audit.reconciliation` record, which the scan lands before the act it announces (Compensation 3).

Term narrated: a finding whose subject and id an `audit.reconciliation` record names, the record live in the log or purged and named by its destruction record (Action wiring 19), read composition-side out of the full enumeration filtered on the reserved reference and, after it, out of the destruction records.

### Instance start

```
Instance start 6: IF reconciliation cadence EQUALS blank AND time arm EQUALS blank THEN the instance MUST NOT start.
Instance start 12: IF purge completion bound EQUALS blank THEN the instance MUST NOT start.
Instance start 15: IF no per-act critical section EXISTS THEN the instance MUST NOT start.
Instance start 16: The instance MAY start ONLY IF compensation window EXCEEDS closure sum.
Instance start 17: The instance MUST read EVERY term of closure sum at start.
Instance start 18: The instance MAY start ONLY IF compensation closure latency EXCEEDS closure spend.
Instance start 19: The instance MAY start ONLY IF compensation closure latency EXCEEDS re-drive spend.
Instance start 21: The instance MUST resolve horizon at start from retention policy for an audit.compensation event AND for an audit.reconciliation event by action reference and actor reference alone (retention policy 6), and take the lesser of the two retention periods the deployment supplies (Capability requirement 11).
Instance start 22: The instance MAY start ONLY IF horizon EXCEEDS compensation window.
Instance start 23: The instance MAY start ONLY IF purge completion bound EXCEEDS twice seal completion bound.
Instance start 25: The instance MAY start ONLY IF EVERY completion bound EXCEEDS twice call pause bound (Lease Sizing 9).
Instance start 27: IF no sealing lock EXISTS THEN the instance MUST NOT start.
Instance start 28: The instance MUST run one enumeration of the audit log followed by one read of the destruction records, one of the attestation records and one of the retention records at start.
Instance start 33: A change to a setting MUST NOT take effect on a running instance BEFORE EVERY Instance start rule reading the setting, directly and through the terms resolved from the setting, has passed against the change.
Instance start 34: IF reachability bound EQUALS blank THEN the instance MUST NOT start.
```

Term closure sum: `((max((2 * record_action_completion_bound), purge_completion_bound) + (2 * clock_offset_allowance)) + (2 * (reconciliation_cadence + compensation_closure_latency)))`, plus `(purge_completion_bound + reconciliation_cadence)` WHERE Legal Hold EQUALS composed — one hold placement that holds an open entry's critical section when a first-half leg comes for it, placed or not: its lease (Defensible Retention Capability requirement 69c) and the run it displaces (Per-act critical section 5), the one displacement Defensible Retention Capability requirement 69i admits within compensation window of a finding's creation.

Term completion bound: record action completion bound, purge completion bound and seal completion bound.

Term closure floor: `((4 * record_action_completion_bound) + (8 * call_pause_bound))`, plus `(6 * seal_completion_bound)` WHERE seal cadence EQUALS per-event, each of the three [Record Action] calls on the closure — the probe's and the two nested — sealing at step 6 before it returns (record action step 6.1), a seal priced at twice its bound as Instance start 23 prices it — the whole closure of the second and third halves is the probe's wait of Invariant 1.10, the intent, the placement under its live test and the compensation, each call carrying its pause.

Term closure spend: `((closure_floor + call_pause_bound) + (4 * measured_enumeration))` — what one closure of the second or third half spends of compensation closure latency: the call pause of the take (Per-act critical section 13a), up to two measured enumerations before the take — the second half's binding set and attestation records, the third half's audit-log pass and the rebuild of event to retention that makes a miss a true miss (Third half 3) — and the work bound's own, up to two under the lease.

Term re-drive spend: `((purge_completion_bound + call_pause_bound) + measured_enumeration)` — what one re-drive of Defensible Retention's first half spends of compensation closure latency: the retention-record enumeration before the take (Defensible Retention First half 1), the call pause of the take, and the cascade.

Term measured enumeration: the longest of one enumeration of the audit log followed by one read of the destruction records (Second half 15), one enumeration of the attestation records and one of the retention records, each run once at start (Instance start 28).

---

## Composition-level invariants

These invariants emerge from the composition; none belongs to a single constituent atom. Each carries a *Rests on:* line naming the wiring that establishes it and the constituent invariants it stands on. Per the section titled Structural-relation invariant templates in [`spec-format.md`](../../how/spec-format.md), the composition's three structural relations are: event ↔ attestation, one-to-one, mandatory on both sides at quiescence (Invariant 1, in the orphan-freedom template's safety-plus-liveness form); event ↔ retention, one-to-one, mandatory on both sides at quiescence, the retention governing the event's attestation jointly (Invariant 2); seal → events, one-to-many, optional on the event side while the event is in the unsealed tail and mandatory once sequence number ≤ sealed through (Invariant 3) — a composed Seal Lifecycle *(forthcoming)* would make it many-to-one and own the *which seal is current* bookkeeping that reading requires. The inverse directions are read through the derived indexes; a lost index entry is a rebuild trigger, never a relation violation.

```
Composition-level invariant 1: WHEN dependency outage EXISTS:
    Composition-level invariant 1a: The liveness arms of Invariants 1, 2 and 8 MUST suspend for the outage.
    Composition-level invariant 1b: EVERY outstanding finding MUST stay surfaced through the outage.
    Composition-level invariant 1c: A finding's compensation window MUST run to the later of the window's own end and closure sum counted from the latest end among the dependency outages whose start PRECEDES the window's end as the window then stood, AND MUST NOT carry the window's end past the later of the window's own end and the horizon counted from the finding's creation (Second half 4, Second half 5).
    Composition-level invariant 1d: The deployment MUST record the start instant and the end instant of every dependency outage in the outage record, AND the rule by which the deployment joins intermittent failures into one outage.
    Composition-level invariant 1f: The deployment MUST NOT record as one dependency outage two failures of a dependency between which a run's calls to that dependency all answered.
```

Term dependency outage: a dependency whose calls answer no answer, state-unavailable or storage-failure over an interval longer than the failing call's own bound (Term no answer) — a constituent's records, the actor registry, the policy registry, the Legal Hold records, the erasure mechanism or the lease host. A standing unreadable payload no destruction record names (Second half 18) reads as an outage of Event Log, from the first run that met it to the first run that does not; the deployment owns clearing it by restoring the destruction record or, for an event no cascade reached, the content's readability.

Term compliance alert: a finding surfaced on the deployment's alerting surface, never silently carried.

Term quiescence: for an act, no [Record Action] in flight for it, its compensation window, run on under Composition-level invariant 1c and restarted under Defensible Retention Invariant 12.1, elapsed, the act not a suspended entry of Defensible Retention's first half, and constituent records reachable or reachability bound run out since that window's end — the act then quiescent with its outcome unknown where the records stay unreachable.

An act whose constituents' records stay unreachable is quiescent once reachability bound has run, so the invariants that hold at quiescence and the checks that read it bind over it, Defensible Retention's checks of a quiescent cascade among them (Defensible Retention Check 8.1, 8.13, 8.14): an auditor who cannot read the records such a check names has not cleared the check, so the failed-verification(purged) backing of a purged event whose records stay unreachable is owned by those checks.

Term recorded through [Record Action]: the quantifier of Invariants 1, 2 and 8 — this composition declares exactly one way in, and an event written around it is not one these invariants cover (Non-goal 2).

- **Invariant 1 — Attribution coverage (safety + liveness at quiescence).**
  ```
  Invariant 1.1: An action of this composition MUST NOT leave an event in the audit log with the event's attestation side unbound and unsurfaced.
  Invariant 1.2: [Record Action] MUST NOT append BEFORE attesting.
  Invariant 1.3: EVERY appended event MUST carry a committed attestation id inside the event's own payload.
  Invariant 1.5: WHEN quiescence EXISTS:
      Invariant 1.5a: For EVERY event id recorded through [Record Action] by a record action that is quiescent, event to attestation's entry MUST reference a recorded attestation carrying a readable action reference and actor reference.
  Invariant 1.6: WHEN retention state DOES NOT EQUAL purged:
      Invariant 1.6a: The attestation's action reference and actor reference MUST match the event payload's, byte for byte.
  Invariant 1.7: WHEN retention state EQUALS purged:
      Invariant 1.7a: The attestation the pair names MUST exist with readable surviving fields.
      Invariant 1.7b: An auditor MUST evaluate Invariant 1.5a against the attestation records' surviving fields alone.
      Invariant 1.7c: An auditor MUST NOT read the who, the what and the when from the destruction record.
  Invariant 1.8: A new orphan a compensating write leaves MUST count as a new finding with the new orphan's own attestation instant.
  Invariant 1.10: A run MUST issue the run's first reconciliation-path [Record Action] alone.
  Invariant 1.11: A run MUST NOT start a further reconciliation-path [Record Action] BEFORE the first has returned.
  Invariant 1.12: IF a refusal of a reconciliation-path [Record Action] of the run left committed state, an attested orphan or an unretained event, THEN the run MUST NOT start a further reconciliation-path [Record Action].
  ```
  *Rests on:* [Record Action] steps 2, 3 and 5; the liveness arm on [Record Action] itself — the compensating record is written through it under `audit.compensation` and the finding under `audit.reconciliation` (Compensation 1 through 5), with the observable closure on compensated attestations pre-checked under the per-attestation id critical section (Second half 9, Concurrency 9); Actor Identity Invariants 1 (attestation immutability), 2 (action binding), 3 (actor binding) and 9 (attestation durability — why the closure needs a marker at all, since the orphan it forecloses deleting is permanent); Event Log Invariants 1 (append-only) and 2 (event immutability).

- **Invariant 2 — Retention coverage (safety + liveness at quiescence).**
  ```
  Invariant 2.1: A successful [Record Action] MUST NOT return an event id with no retention record.
  Invariant 2.3: The reconciliation path MAY place a retention ONLY IF true miss EXISTS for the event id.
  Invariant 2.4: WHEN quiescence EXISTS:
      Invariant 2.4a: For EVERY event id recorded through [Record Action] by a record action that is quiescent, event to retention's entry MUST reference EXACTLY ONE recorded retention of either retention state.
  ```
  *Rests on:* [Record Action] steps 3, 4 and 5; the liveness arm on [Record Action] itself (Compensation 1 through 5); the composition's own event to retention pre-check under the per-act critical section (Third half 2, Third half 3, Third half 5 through 7), which supplies the idempotence Retention Window's place_under_retention nowhere declares; the third half as the arm's detector (Third half 1); Defensible Retention's purge event step 0½ as the arm that keeps the cascade out of the window (Defensible Retention purge event step 0½.2); Retention Window Invariants 1 (membership exclusivity), 5 (record reference and policy reference immutability), place_under_retention's fresh retention id per call (which makes the pre-check necessary) and 10 (retention record durability); Event Log Invariant 1.

- **Invariant 3 — Integrity coverage (modulo unsealed tail).**
  ```
  Invariant 3.1: IF the event's sequence number DOES NOT EXCEED sealed through THEN EXACTLY ONE seal MUST cover the event.
  Invariant 3.2: A purged event MUST remain covered by the covering seal.
  ```
  *Rests on:* [Seal Now] (and [Record Action] step 6 under per-event cadence), with Defensible Retention's purge event step 0 keeping it true of every purged event by construction; Tamper Evidence Invariants 1 (evidence immutability), 3 (record-set binding) and 9 (seal record durability, why a seal outlives the records it committed to); Event Log Invariants 3 (total order) and 4 (sequence-number monotonicity), without which a contiguous range is not a well-defined cover.

- **Invariant 4 — The destruction record commits with the retention's transition.**
  ```
  Invariant 4.2: [Record Destruction] MUST commit step 2's destruction record in one transaction with step 1's transition (Execution Contract Database 1).
  ```
  *Rests on:* [Record Destruction] steps 1 and 2, defended by the destruction-record wiring decision: a deletion record is recorded only in the transaction of its event's purge (Action wiring 15, Composes 4b, Composes 10b), so every member of a covering seal's purged events names a purged event; Retention Window Invariants 3 (terminal absorption), 7 (no early purge) and 8 (purge timestamp consistency); Deletion Record Invariants 1 (a deletion record never changes) and 2 (at most one per destroyed record); Tamper Evidence Invariant 1. The cascade around it, and the delegation of the destruction of the content, rest on Defensible Retention Invariant 11.

- **Invariant 5 — Constituent invariants preserved, or discharged by the destruction record.**
  ```
  Invariant 5.1: EVERY invariant of the four constituent atoms MUST hold over the atom's instance for EVERY event whose retention state DOES NOT EQUAL purged.
  Invariant 5.4: For a purged event, AND for a live event whose covering seal is partly purged, an auditor MUST read a constituent invariant that needs a readable proof or a re-presented record set as discharged by the destruction record.
  ```
  *Rests on:* the whole action wiring — every constituent call this composition makes is a declared surface of that constituent, and no step reaches around one (Execution Contract Atom interface 1), so no log entry is removed and no stored field is rewritten but by a constituent's own action (Event Log Invariant 1 and 2, Actor Identity Invariant 1 and 9, Tamper Evidence Invariant 1 and 9); the cascade-on-purge rule is where the claim would otherwise break; Composes 13 and Boundary two 1 for the seal records; Boundary two 3 for Tamper Evidence Invariant 2.3, whose re-seal the deployment owes through Seal Lifecycle *(forthcoming)*.

- **Invariant 6 — Forensic completability.**
  ```
  Invariant 6.1: For EVERY event id, IF every constituent read answers AND the event's data IS NOT unreadable under a retained retention (read record step 4.7) AND the event's data IS NOT unreadable with no retention record (read record step 5.3) AND the event's data IS NOT unreadable under a purged retention no destruction record names (read record step 4.4h) THEN [Read Record] MUST return EXACTLY ONE OF the audit record, not-known.
  Invariant 6.2: For EVERY event id, IF every constituent read answers AND the event's data IS NOT unreadable under a retained retention (verify record step 2.6) AND the event's data IS NOT unreadable with no retention record (verify record step 2.6) THEN [Verify Record] MUST return EXACTLY ONE OF verified, failed-verification(reason), unverifiable(reason), not-known.
  ```

  NOTE: watch the external answer that moves (Invariant 6.3).

  *Rests on:* [Read Record] and [Verify Record]; for a purged event the *who / what / when* half of the join on the pair captured at [Record Destruction] step 2 and the surviving fields it names (read record step 4.4), the only route left once Event Log's data field is unreadable; Actor Identity Invariants 1 and 9 (without which the record would not still be there to read), 6 (self-containment) and 7 (verification consistency under fixed registry state); Tamper Evidence Invariants 4 (verification self-containment given the originating records) and 7 (verification consistency under a fixed record set); Invariant 1 through 3 above for the completeness of what is joined.

- **Invariant 7 — Verification asymmetry preserved.**
  ```
  Invariant 7.1: [Verify Record] MUST require the original record set re-presented.
  Invariant 7.2: [Verify Record] MUST NOT require the actor's credential beyond the registry's public material.
  Invariant 7.3: The composition MUST NOT fetch the covering record set internally for verification.
  ```
  *Rests on:* [Verify Record] steps 3 and 5; [Read Record] step 4, which supplies the covering range (read record step 4.3); Primitive policy 25 through 28, which fix both shapes; Tamper Evidence Invariants 3 (record-set binding) and 4; Actor Identity Invariant 6.

- **Invariant 8 — Honest representation of destruction (at quiescence).**
  ```
  Invariant 8.1: WHEN quiescence EXISTS:
      Invariant 8.1a: EVERY event the composition recorded whose record action is quiescent, and whose cascade, where one EXISTS, is quiescent or a suspended entry of Defensible Retention's first half, MUST stand in EXACTLY ONE OF retained, lawfully destroyed, held.
  Invariant 8.2: A retained event MUST carry a retention record in retained.
  Invariant 8.2a: A held event MUST carry a retention record in purged and a hold.
  Invariant 8.2b: [Read Record] and [Verify Record] MUST answer a held event as a purged event.
  Invariant 8.4: [Verify Record] MUST NOT read purged off the absence of content.
  Invariant 8.5: The composition MUST reserve not-known for an event id no constituent has heard of.
  ```
  Term event standing: retained | lawfully destroyed | held — held is a purged retention whose cascade a hold has left open; its content is readable unless a delegation destroyed it and the outcome was not recorded (Defensible Retention, Term cascade-failure(step-3)).

  *Rests on:* [Record Destruction] steps 1 and 2, Defensible Retention's purge event steps 0 and 4 and [Verify Record] steps 1–2; [Read Record] step 5 and [Verify Record] step 2 for the compensation-window reading (read record step 5.1, verify record step 2.3); the liveness arm — that the compensation-window state is bounded and closes — on [Record Action], through which the scan records its findings and the compensating placement (Compensation 1 through 5), and, for a cascade, on the erasure mechanism reporting destroyed inside the compensation window (Defensible Retention erasure mechanism 10); Retention Window Invariants 1 (membership exclusivity), 3 (terminal absorption) and 10 (retention record durability); Tamper Evidence Invariant 1; Invariant 2 above for the window it is conditioned on and Invariant 4 and Defensible Retention Invariant 11 for the coordination that produces the surviving records.

Attribution coverage and retention coverage together give the complete-record property; integrity coverage modulo unsealed tail names the cadence trade-off honestly; the destruction record, and Defensible Retention's cascade coordination on purge, prevent dangling state across the four constituents' records without pretending to a destruction surface two constituents forbid; honest representation of destruction is what distinguishes a *complete* audit trail from a *suspicious* one.

---

## Examples

### Walkthrough

A regulated bank deploys the composition as the canonical audit trail for its core ledger: `retention_policy = sox_7_year` (SOX, the Sarbanes-Oxley Act: seven years, then a max purge delay of 60 days); `seal_cadence = every 1000 events or 60 seconds, whichever first`; `slice_cap = 5000 events`; `seal_mechanism = SHA-256 hash chain, newest link anchored synchronously at seal time to an RFC 3161 TSA`, linked across seals (SHA-256: Secure Hash Algorithm, 256-bit — a standard cryptographic hash function); `compensation_window = 24 hours`; `record_action_completion_bound = 30 seconds`; `purge_completion_bound = 5 minutes`; `seal_completion_bound = 2 minutes`; `compensation_closure_latency = 6 minutes` (a run's enumeration included; the start-time measurement came to 40 seconds); `call_pause_bound = 2 seconds`; `clock_offset_allowance = 2 seconds`; `reconciliation_cadence = 60 seconds` (the derived default — the time arm of its interval cadence; the thousand-event arm is not a duration); `payload_cap = 64 KB`, matching the wired Event Log instance. Instance start 16 holds with room to spare: closure sum is max(2 * 30 seconds, 5 minutes) + 2 * 2 seconds + 2 * (60 seconds + 6 minutes), 19 minutes 4 seconds, against 24 hours; Instance start 18 and 19 hold because 6 minutes exceeds both closure spend, 298 seconds (4 * 30 seconds plus 8 * 2 seconds, the 2-second call pause bound and four times the 40-second measured enumeration — two before the take, two under the lease) and re-drive spend, 342 seconds (5 minutes, the call pause bound and one measured enumeration), and Instance start 25 holds because 4 seconds is below every completion bound.

1. **A wire-transfer authorization arrives.** `record_action(wire_w91, supervisor_s12, supervisor_credential, {amount: 50000, counterparty: ...})`. Actor Identity → `attestation_a44`; Event Log → `event_e9301`; Retention Window → `retention_r9301` with `retention_until = 2033-05-10`; the event lands in the unsealed tail. Returns `event_e9301`.
2. **The cadence fires.** The thousand-event arm trips first: [Seal Now] runs over the slice `[8302 .. 9301]`, whose last member is `e9301`. The chain's newest link is anchored to the TSA synchronously, within the seal call — which is what entitles the record to carry anchoring instant at all; batched anchoring after the fact is a separate External Anchoring pattern — and `evidence_s127` is recorded with `anchored_at = 2026-05-10T14:33:00Z`. The seal coverage entry for `s127` is `[8302 .. 9301]`; sealed through advances to 9301.
3. **Six years later, a SOX section 404 audit.** *Show me the supervisor authorization on wire w91, and prove it hasn't been altered.* `read_record(e9301)` returns the [Audit Record] in one shot: action `wire_w91`, actor `supervisor_s12`, attestation `a44`, retention `r9301` in *retained*, and coverage `s127` over `[8302 .. 9301]` — the instruction for the next call. This deployment runs interval cadence, so the auditor pulls all thousand payloads for that range — through Event Log's range read where the log is online, from the archive otherwise — and calls `verify_record(e9301, payloads_8302_through_9301)`. Retention reads *retained* (no purged short-circuit), the event is present, the attestation verifies against `s12`'s public material, `s127` is the covering seal, the presented range passes through to `TamperEvidence.verify`, and its thousandth payload, `e9301`'s, matches the stored event byte for byte. Returns `verified`. Under a per-event cadence the same call would carry `e9301`'s single payload; the argument is the same argument, only its extent moves.
4. **Seven years and one month later.** Defensible Retention's `purge_event(e9301)` finds `e9301` on its nightly list of events whose retention has elapsed, reads the event with `read_record(e9301)`, and finds `s127` covering it (`9301 ≤ sealed_through`), so it asks for no seal. It calls `record_destruction(e9301)`: `RetentionWindow.purge(r9301)` moves the retention to *purged* with `purged_at = 2033-06-14`; `9301` joins `s127`'s purged events — just that one number, since the other 999 members are under their own retentions — and the same transaction captures the pair `(e9301, a44)` before anything is destroyed. Destruction of Event Log's data field for `e9301` and of `a44`'s proof is the cascade's, delegated to the erasure mechanism the deployment wired under Defensible Retention (here per-event content-key shredding at the storage layer), which shreds both and reports destroyed. The Event Log entry's and the attestation's stored fields are byte-for-byte what they were; the key is gone, so the payload and the proof no longer read, while `a44`'s action reference, actor reference and attestation instant still do. `verify_record(e9301, ...)` now returns `failed-verification(purged)`, read off `r9301` before any `ActorIdentity.verify` call. No re-seal follows: `s127` stays the one seal over `[8302 .. 9301]`, and its 999 survivors answer `unverifiable(partially-purged-coverage)` for the rest of their retained lifetimes — unknown, not bad. A bank that could not accept that composes Seal Lifecycle *(forthcoming)*, at the cost of a mechanism round-trip per purge and a pattern to wire.
5. **A subsequent regulator inquiry.** *What happened to wire w91?* The retention records hold `r9301` in *purged* with purge instant inside the lawful window; the seal records retain `s127` indefinitely, now carrying `9301` in purged events and still the cover for its other members; the attestation records retain `a44` with its surviving fields readable. `read_record(e9301)` sees *purged*, takes `(e9301, a44)` out of the destruction record, and reads the *who / what / when* off `a44` — so the answer is not merely *something was destroyed* but *the authorization `a44` records, `supervisor_s12`'s of `wire_w91` attested at that moment, was destroyed lawfully on 2033-06-14*: the fields read as recorded, no longer verifiable, since [Verify Record] answers `failed-verification(purged)` once the proof is destroyed.

### Walkthrough — rejection paths

**Orphan attestation — attest succeeds, append is refused.** `record_action(wire_w92, supervisor_s12, supervisor_credential, {amount: 75000, ...})`.

1. Step 1 passes: both references are far inside the 1 KB cap and the full constructed payload is about 2 KB against the 64 KB cap. Nothing is recorded yet.
2. Step 2: `ActorIdentity.attest(...)` → `attestation_a45`.
3. Step 3: `EventLog.append({...})` — the wired Event Log instance was reconfigured to a 1 KB cap and refuses invalid-payload, payload cap and the instance's cap disagreeing (payload cap 4). `event_e9302` does not exist and never will.
4. The composition returns `invalid-request(step-3)` carrying `a45`, the refusal keeping `a45` committed as the evidence of the attempt; it writes nothing further and yields. On its next run the scan takes the critical section on `a45`, records an `audit.reconciliation` finding naming it, then a compensating record naming `a45` as unbound — through [Record Action] under `audit.compensation`, attributed to the bank's operator identity, raised as a high-priority compliance finding. The scan found `a45` by the binding-set test — in the attestation records, in no live payload, in no destruction record — and, finding it absent from compensated attestations, wrote the one compensation; the next scan leaves it alone.
5. The caller does not retry the refusal, which would commit a second attestation; the deployment restores the cap. `a45` remains in the database forever as a surfaced, reconciled orphan — the honest record of what happened rather than a defect to be hidden.

Had data been 80 KB, the rejection would have arrived at step 1 as invalid-request(step-1) with nothing recorded — no attestation to orphan; that is why the size check sits where it does.

### Selected rejection and outcome runs

Selected, not exhaustive; each makes a distinction the composition is built on legible.

**`unverifiable(attestation-registry-unavailable)`.** During the same audit, `verify_record(e9308, payloads_9302_through_10301)`: retention *retained*, log entry present, `ActorIdentity.verify(a51)` — and the registry is unreachable behind a network partition. Step 3 does not prefix registry-unavailable; it routes it to step 6, which returns `unverifiable(attestation-registry-unavailable)`. Steps 4 and 5 do not run, so no integrity claim is made either way. The auditor records the outage, not a finding, and retries when the registry returns.

**A lenient-mode verify in the unsealed tail.** A second deployment — an internal operations trail over a WORM substrate, `seal_cadence = every 6 hours`, `unsealed_tail_mode = lenient` — records `e440` at 09:12 and verifies it at 09:20. `read_record(e440)` reports *unsealed tail* (`440 > sealed_through = 431`). `verify_record(e440, e440_payload)`: retention *retained*, log entry present, attestation verifies; step 4 finds no covering seal and, under lenient, treats coverage as satisfied, skips step 5, finds no availability failure at step 6, and returns `verified` at step 7. The same call against the bank's strict instance returns `failed-verification(unsealed)` — same records, different declared posture, visible in unsealed tail mode.

**invalid-credential — rejected before anything is written.** A terminated supervisor's smart card: `record_action(wire_w95, supervisor_s12, revoked_credential, {...})`. Step 1 passes; step 2's attest refuses invalid-credential; the composition propagates it and stops. No attestation, no event, no retention, no seal attempt, no orphan. The log carries no trace of the attempt — the scope line of Failed attribution 1; a deployment that must audit the attempt composes a Failed-Attempt Log *(forthcoming)*.

### Regulated deployments

*Banking — SOX section 404.* Every action against the general ledger is recorded with the controller's attested approval, retained 7 years per SOX section 802, sealed in a hash-chained log anchored to a qualified TSA; the external auditor walks the trail without privileged database access, and [Verify Record] over each in-scope action is what *adequate internal controls* operationally means.

*Healthcare — HIPAA (US Health Insurance Portability and Accountability Act) section 164.312(b).* Every read, write or amendment of protected health information is recorded with the clinician's attestation, retained for the longer of HIPAA's 6-year baseline or state law, sealed in a per-patient Merkle tree; a section 164.524 access request and a breach investigation walk the same trail.

*Payments — PCI DSS (Payment Card Industry Data Security Standard) Requirement 10.* Every access to cardholder data, every export, every key-management operation is recorded with the operator's attestation, retained per Requirement 3.1, chained by HMAC (Hash-based Message Authentication Code) per 10.5; the annual QSA (Qualified Security Assessor — an auditor the card industry certifies) assessment runs [Verify Record] over the year's high-risk actions.

*Pharmaceutical — 21 CFR (Code of Federal Regulations — the codification of US federal agency rules) Part 11.* Every change to an electronic batch record is recorded with the operator's qualified electronic signature, retained per the predicate rule, sealed in a hash chain; an FDA (US Food and Drug Administration) inspection produces the verified history of any batch, and the ALCOA properties (attributable, legible, contemporaneous, original, accurate) are the composition's emergent property.

*Communications — SEC (US Securities and Exchange Commission) Rule 17a-4.* Every business communication at a registered broker-dealer is recorded with the originator's attestation, retained 3–7 years with the first two immediately accessible (composing a Storage Tier *(forthcoming)*), Merkle-tree sealed; a FINRA (Financial Industry Regulatory Authority) examination and a litigation discovery walk the same trail. WORM storage is one mechanism the composition can be realized over; the composition names the structural form.

### Regulated adversarial scenarios

**Regulator audit — "show me the complete, verifiable history of action X over the retention horizon."** *Every event referencing action X* is a query by payload field, so the enumeration is a composed Reverse Index *(forthcoming)*, not a passthrough (Action wiring 3, Action wiring 4); a sequence-number or wall-time window would pass straight through. From there the composition answers per event: `verified` for each retained event, the *purged* retention record for each destroyed one. Invariants 1, 2, 3 and 8 make the answer provable.

**Disputed action — "I didn't do that."** The investigator retrieves the event and calls [Verify Record]. If `verified`, the attestation binds the named actor to the named action at attestation instant (Actor Identity's non-repudiation contract, through Invariant 5); the actor cannot plausibly deny it without claiming credential compromise, which Compromise Disclosure *(forthcoming)* handles by new records, never by mutating the trail.

**Breach forensics — "when was the trail compromised?"** The responder walks every seal in sealing instant order — one seal per range, never a replacement — running [Verify Record] against representative events in each range. The most recent seal that returns `verified` end-to-end and the next that returns `failed-verification(seal-proof-invalid)` bound the forensic window, provided the mechanism is chained across seals (seal mechanism 2); under independent per-range seals a failed seal narrows the tampering only to its own range, and the responder gets a set of compromised ranges rather than a window — which of the two the mechanism is, the deployment declares, since mechanism opacity hides it (Tamper Evidence Invariant 8). An `unverifiable(...)` result bounds nothing: under the availability reasons the responder retries; under partially-purged-coverage the responder steps over the seal to the nearest presentable one, which widens the window rather than falsifying it. Where seals carry anchoring instant from a TSA outside the adversary's reach, the upper bound on the time of tampering is independently established.

---

## Generation acceptance

A derived implementation of Audit Trail is acceptable — in the regulator-acceptance sense — when the checks below are provable to an external auditor given the composition's emergent state plus the four constituent records. The first list is what the composition's own records answer; the second is what arises around the composition and needs evidence the composition does not hold.

### Conformance checks

```
Check 1.1: An auditor MUST obtain, from one [Read Record] call on any event id, the joined audit record — what, who, integrity and retention.
Check 1.2: An auditor MUST confirm that not-known is returned only for an event id no constituent knows.
Check 1.3: An auditor MUST confirm that an invalid-request refusal of [Record Action] carries the refusal's step and that the step names the state the refusal left.
Check 2.1: An auditor MUST verify all eight composition-level invariants over the record set.
Check 2.2: An auditor MUST verify Invariants 1 and 2 at quiescence (Term quiescence), reading the end of the act's compensation window from window span and, where the act's constituents' records stay unreachable, the end of reachability bound's run from that end.
Check 2.3: An auditor MUST enumerate the log against the attestation records and the retention records.
Check 2.4: IF attestation age EXCEEDS audit edge THEN an auditor MUST read an unreconciled orphan as a residual finding.
Check 2.5: IF event age EXCEEDS audit edge THEN an auditor MUST read an unreconciled unretained event as a residual finding.
Check 2.6: IF audit edge EXCEEDS a finding's age THEN an auditor MUST NOT read the finding as a residual finding.
Check 2.7: IF attestation age EXCEEDS horizon THEN an auditor MUST read the orphan against the scan's beyond-horizon audit.reconciliation findings.
Check 2.8: An auditor MUST NOT read a purged compensation of a standing orphan as a violation.
Check 2.9: An auditor MUST run the retention side of the enumeration as the mirror of the third half: the full enumeration, the per-event test of event to retention with rebuild-on-miss first, and a true miss past the window read as a finding.
Check 2.10: An auditor MUST build the binding set and take EVERY attestation in neither enumeration as an orphan.
Check 2.11: An auditor MUST read an orphan in compensated attestations as reconciled and the orphan's audit.compensation event as the proof.
Check 2.12: An auditor MUST read an orphan not in compensated attestations, past audit edge, as the residual finding.
Check 2.13: IF compensation window EQUALS blank THEN an instance MUST fail Check 2.
Check 2.14: An auditor MUST read the attestation id of an event payload in any retention state, and the destruction records after the full enumeration.
Check 3.1: An auditor MUST verify all seven Event Log invariants over the audit log instance.
Check 3.3: An auditor MUST verify Actor Identity's and Tamper Evidence's Generation-acceptance bars over the respective instances for EVERY event whose retention state DOES NOT EQUAL purged, reading a bar clause that needs a re-presented record set as discharged for a live member of a partly-purged seal (Invariant 5.4), and Retention Window's over the Retention Window instance for EVERY event.
Check 4.1: An auditor MUST bound the forensic window of any detected tampering by the latest verified seal and the first failed seal, with the seal stamps.
Check 4.2: An auditor MUST walk EVERY entry in the seal records.
Check 4.3: An auditor MUST step over a seal answering unverifiable(partially-purged-coverage) to the nearest presentable seal.
Check 4.4: An auditor MUST read the mechanism's chaining posture from the deployment's declaration.
Check 5.10: An auditor MUST confirm the live members of a partly-purged seal answer unverifiable(partially-purged-coverage).
Check 5.11: An auditor MUST read an instance answering verified for a live member of a partly-purged seal as composing Seal Lifecycle, audited against that pattern's bar.
Check 5.12: An auditor MUST confirm an event with no retention record carries retention status unresolved (compensation window), an event whose data IS unreadable excepted (read record step 5.3).
Check 6.1: An auditor MUST confirm that verification could not be performed surfaces as unverifiable(reason) and never as failed-verification(reason), for attestation-registry-unavailable, seal-mechanism-verification-unavailable and partially-purged-coverage.
Check 7.1: An auditor MUST discard event to retention, event to sequence, sealed through, the uncovered mark, seal coverage's ranges, compensated attestations and reported beyond horizon, run the rebuild procedures against the constituent records and the destruction records, and reproduce EVERY traversal answer.
Check 7.2: An auditor MUST discard event to sequence first.
Check 7.3: An auditor MUST confirm EVERY member of compensated attestations came from an event carrying an `audit.*` action reference whose actor reference EQUALS the reconciliation operator that held the role at the event's recording instant (reconciliation operator 3), read from the event's payload where no destruction record names the event and from the attestation the destruction record's pair names where one does.
Check 7.4: An auditor MUST regenerate event to attestation's entry for EVERY live event from the event's payload, an event whose data IS unreadable excepted (event to attestation 2b; Term dependency outage).
Check 7.7: An auditor MUST confirm the scan's binding set and event to attestation's two halves agree.
Check 7.8: An auditor MUST NOT expect a rebuild of an extraction-pending fact.
Check 8.1: An auditor MUST identify the composing patterns active in the deployment and the patterns' configuration.
Check 8.2: An auditor MUST NOT run Check 1 through 7 BEFORE identifying Reverse Index, Legal Hold, Deletion Record composed for seal disposal, and Seal Lifecycle.
```

Term window span: the duration from a finding's creation to the end of the finding's compensation window as Composition-level invariant 1c runs it on and Defensible Retention Invariant 12.1 restarts it, the instants read from the outage record (Composition-level invariant 1d, 1h).

Term audit edge: `(window_span + clock_offset_allowance)`, a suspended entry having none — the auditor's own reading compared to a constituent's stamp only under the allowance.

Term residual finding: an unreconciled finding older than the audit edge, never a suspended entry, which has none — the conformance failure Check 2 reports, and Defensible Retention Check 8.12 for a divergence.

Term seal stamps: sealing instant, and anchoring instant where the mechanism anchors.

Term extraction-pending fact: the reserved-reference facts a destruction record carries.

### External checks

```
External check 2: An auditor MUST clear from external evidence that the actor registry retained the registry's historical public material across key rotation.
External check 3: An auditor MUST clear from external evidence that the seal mechanism is cryptographically sound for EVERY seal's audit horizon.
External check 4: An auditor MUST clear from external evidence that the mechanism's seal-time rendering agrees with the verify-time presentation.
External check 6: An auditor MUST clear from external evidence that the configured retention policy was the correct one for the record class.
External check 8: An auditor MUST clear from the deployment's own matching logic that record set match judges the presented record set against the reference the seal committed to.
External check 10: An auditor MUST clear from the deployment's own lock that the sealing lock is a lease held under a fresh holder value, and that the sealing lock is shared by every process serving the instance, is a lease of seal completion bound plus the time resolution, and that the uncovered mark is carried across a restart and past the lease's expiry, stored apart from the grant (Concurrency 1a, Concurrency 1b, Concurrency 1h, Concurrency 1c).
External check 11: An auditor MUST clear from the deployment's own lock that the per-act critical section is a lease of compensation closure latency less the run's elapsed time at the take and call pause bound for a scan leg, shared by every process serving the instance, keyed by the act's id namespaced by the act's kind, and held under a holder value minted fresh for each attempt (Per-act critical section 1, 1a, 1b, 1c, 13a, 13d), and that no scan leg's start waits on another leg's closure (Reconciliation 1a); a cascade's section is the lease Defensible Retention's External check 17 clears.
External check 13: An auditor MUST clear from the outage record that every dependency outage's start instant and end instant is recorded with the rule that joins intermittent failures (Composition-level invariant 1d, 1f), that the instant of each run that landed an entry under-legal-hold and of the hold-free run after that run is recorded (Defensible Retention Invariant 12.2), and that the call pause bound is not exceeded by the worst call the clients make (call pause bound 1).
External check 14: An auditor MUST clear from the deployment's own read path that content readable answers no for content the erasure mechanism destroyed and for no other content (Capability requirement 8, Defensible Retention erasure mechanism 6c).
External check 15: An auditor MUST clear from the deployment's own record which mechanism cut EVERY seal in the seal records (Capability requirement 10a).
External check 16: An auditor MUST clear from the deployment's own policy source that the two retention periods supplied at start are the durations the wired Retention Window instance applies (Capability requirement 11).
External check 17: An auditor MUST clear from the deployment's own wiring that EVERY one of the four constituent instances is dedicated to this composition, and that the wired Retention Window instance's purge is the state transition alone (Composes 4a, Capability requirement 9).
External check 18: An auditor MUST clear from the deployment's own alerting surface that EVERY alert a rule of this composition obliges, a compliance alert and a deployment fault alike, is surfaced there (Capability requirement 12).
```

Term external evidence: evidence outside the records — the mechanism's documentation and configuration, the registry's retention policy, cryptographic review, time-service logs, the deployment's regulations.

### Generator's contract

```
Generator's contract 1: An implementation derived from this composition MUST produce records and a runtime surface that clear Check 1 through 8.
Generator's contract 2: An implementation derived from this composition MUST make External check 1 through 6 and External check 8 through 18 askable, naming the external evidence each needs.
```

---

## Non-goals

```
Non-goal 1: The composition MUST specify one instance.
Non-goal 2: The composition MUST NOT provide a path for a pre-attestation legacy event.
Non-goal 3: A Legacy Import pattern MUST NOT write into the audit log around [Record Action].
Non-goal 4: A Legacy Import pattern MUST take EXACTLY ONE OF attesting each imported record under a declared import identity through [Record Action], separate unattested records the auditor reads as explicitly unattributed history.
Non-goal 5: The composition MUST NOT invalidate an attestation retroactively.
Non-goal 6: The composition MUST NOT adjudicate an erasure request against a retention obligation.
Non-goal 7: The composition MUST NOT declare who stores the seal records, a seal's retention being retention policy 5's alone.
Non-goal 8: The composition MUST NOT rotate a seal onto a new mechanism.
Non-goal 9: seal mechanism MUST govern seals cut from the time of setting on.
Non-goal 10: The composition MUST NOT treat a storage tier differently at [Verify Record].
Non-goal 11: The composition MUST NOT place a retention on, or destroy, an attestation that has no event.
Non-goal 12: The composition MUST NOT bound the population the composition's scan enumerates; the deployment bounds the population by rotating the audit instance (Non-goal 1) before measured enumeration outgrows Instance start 16, 18 and 19, and a failing re-run of those checks raises the alert of Per-act critical section 13i.
Non-goal 14: The composition MUST NOT bound the seal records the rebuild of seal now 13 enumerates; the deployment bounds the seal records by rotating the audit instance (Non-goal 1).
```

An orphan attestation, one step 3 never bound to an event, is the one record this composition cannot retire: it has no log entry to cascade through and Composes 9 forbids placing it, so its proof and its action and actor references stay readable for the life of the attestation records, and it stands in the reconciled set rather than in a lifetime. Its retirement joins what Deletion Record *(forthcoming)* owns; until then the lifetime the Summary claims is the lifetime of every event.

NOTE: the owners — the deployment and an Audit Federation pattern *(forthcoming)* (Non-goal 1); Compromise Disclosure *(forthcoming)* (Non-goal 5); Erasure Coordination *(forthcoming)* (Non-goal 6); Storage Tier *(forthcoming)* (Non-goal 10); a Failed-Attempt Log *(forthcoming)* (Failed attribution 1, Failed attribution 2).

### Failed attribution attempts

```
Failed attribution 1: The composition MUST NOT record a [Record Action] rejected at step 1.
Failed attribution 2: The composition MUST NOT record a [Record Action] rejected at step 2.
```

Where the composition breaks down: when the four constituent records share an adversary with write access to all of them and external anchoring is absent; when the host cannot supply a stable, reproducibly-addressable record set at verify time; when the retention policy and the integrity-coverage cadence are mismatched — events purged before their covering seal is verified against them; when the actor registry's historical public material is not retained and old attestations begin failing under a new key.

## Edge cases

### Concurrency

Three serialization obligations (Concurrency 1, 8 and 9), all implementation-owned, and one rule that forbids a lock.

```
Concurrency 1: The implementation MUST serialize the read-seal-advance sequence per instance across [Seal Now], the cadence-fired seal and the [Seal Now] that a cascade of Defensible Retention's invokes at step 0.
Concurrency 1a: The host MUST share the sealing lock across EVERY process serving the instance.
Concurrency 1b: IF the implementation does not carry the uncovered mark across EVERY process serving the instance and across a restart THEN the implementation MUST leave the mark unknown.
Concurrency 1c: The host MUST supply the sealing lock as a Lease of seal completion bound plus the time resolution (Per-act critical section 1e).
Concurrency 1d: The implementation MUST NOT take the sealing lock outside [Seal Now].
Concurrency 1f: A [Seal Now] MUST present a holder value minted fresh for EVERY attempt.
NOTE: watch the fresh holder value (Concurrency 1f).
Concurrency 1g: [Seal Now] MUST take the sealing lock by Lease's take, waiting no longer than Lease's arrival term (Lease Operation 3).
Concurrency 1h: The implementation MUST store the uncovered mark apart from the lock's grant, outliving the lease.
NOTE: watch cardinality — the pressure at Second half 12 (one writer) and Compensation 2 (one record per finding).
Concurrency 8: [Record Action] step 6 MUST take the per-instance sealing lock of Concurrency 1 through [Seal Now] alone.
Concurrency 9: The scan MUST serialize an orphan's compensation per attestation id.
Concurrency 10: [Read Record] and [Verify Record] MUST NOT take a serialization lock.
```

Term sealing lock: the lease of Concurrency 1c that serializes the read-seal-advance sequence per instance.

Term probe: a run's first reconciliation-path [Record Action], issued alone (Invariant 1.10).

### Clock source for cadence and purge

```
Clock source 1: The composition MUST NOT read now other than for the seal cadence timer, the scan's once-per-run reading, and a scan leg's reading at the leg's take to size the leg's lease (Per-act critical section 13a).
```

Term invocation: a [Record Action] or a [Record Destruction] between the invocation's first write and the invocation's return.

### Cross-store consistency under failure

The Execution Contract owns it, cited and not restated: an action's writes commit together (Execution Contract Database 1), a committed write is kept across a restart and is never rolled back (Execution Contract Database 3 and 4), a write that must be undone after another fails is undone by a compensating pattern and not by the flow (the section titled Boundary rules in [`execution-contract.md`](../execution-contract.md)), and the implementation supplies the mechanism.

### Durability across crashes

The obligation follows the classification, not the element list. A derived-index entry a crash lost is a rebuild trigger, nothing decided on the miss (the section titled App state in [`execution-contract.md`](../execution-contract.md), Execution Contract Derived index 1); the closed-state markers' rebuilds are this pattern's.

```
Durability 4: A short rebuild of a closed-state marker MUST NOT produce a false record.
Durability 5: A short rebuild of a closed-state marker MAY produce a duplicate record.
```

### Partial attestation on step failure

The state, the surfacing and the closure are owned where they happen: the invocation surfaces the orphan in `invalid-request(step-3)` and writes no compensation (record action step 7.12, record action step 7.8); the scan is the one writer of the compensating record (Second half 12), finds the orphan by the binding set (Second half 1, Second half 2), and pre-checks compensated attestations (Second half 9); reconciled has the observable form the term reconciled names; the compensating record is an audit event (Compensation 4). High-assurance deployments treat any orphan in none of the binding set, compensated attestations and reported beyond horizon, past the window, as a gap in the audit surface and alert.

### Verification of the unsealed tail

```
Unsealed tail 1: The deployment MUST monitor the unsealed tail's depth and age against seal cadence.
Unsealed tail 2: The deployment MUST read a [Mechanism Failure] with a preconditions reason as a standing misconfiguration.
Unsealed tail 3: The deployment MUST read a [Seal Now] invalid-request as a standing defect.
```

---

## Composition notes

NOTE: composing patterns — [Actor Suspension](./actor-suspension.md), [Capability-Backed Sharing](./capability-backed-sharing.md), [Chain of Custody](./chain-of-custody.md), [Customer Onboarding](./customer-onboarding.md), [Defensible Retention](./defensible-retention.md), [Execute Gated Workflow](./execute-gated-workflow.md), [External Onboarding](./external-onboarding.md), [Immutable Ledger with Selective Disclosure](./immutable-ledger.md), [Login](./login.md), [Multi-Party Approval](./multi-party-approval.md), [Privileged Access Provisioning](./privileged-access-provisioning.md), [Propagate Consent Revocation Downstream](./propagate-consent-revocation-downstream.md), [Recoverable Invocation](./recoverable-invocation.md), [Verified Repair](./verified-repair.md).

---

## Terms

Each `[Term]` marker above links to its term entry here; a term entry states what the concept *is* and its **Kind** — Type, Operation, Member, Field or Parameter — with the Type it is a Member of, its Role, and one **Projection** line for every pinned or wire Member, the single canonical lowering token every target casing is derived from by [`tools/harness/term-adapter.mjs`](https://github.com/scottromack/grace-commons/blob/main/tools/harness/term-adapter.mjs). This is a composition, so its concepts are the composed action-wirings, the consolidated read, the [Audit Record], and its own outcomes and rejections. Backticked rather than carded, because they are reasons or qualifiers under inherited tokens rather than outcomes of their own: `unsealed` and purged under `failed-verification(...)`, partially-purged-coverage under `unverifiable(...)`, the `(compensation-window)` qualifier, and the reserved references `audit.compensation` and `audit.reconciliation`. The derived indexes store no truth the constituent records do not, and the two extraction-pending facts will be carded on Deletion Record's own pattern when it lands. Constituent operations, inherited outcome tokens, constituent id tokens, the nineteen knobs and the per-act critical section stay backticked. *(annotation.md Terms registry; representational only — it changes no guarantee, invariant or behavior of the composition above.)*

### Vocabulary

Term actors: the composition; the deployment; the host; the implementation; the instance; the invocation; a [Record Action] step (also: the step); a cadence firing; the reconciliation scan (also: the scan, a scan run) and its first half, second half and third half (also: a leg, the reconciliation path); the holder; a reader; a writer; a caller; the verifier; an auditor; an action of this composition; an id-addressed action; a read path; the rebuild; the read-back; a policy selector; a regulated deployment; an implementation derived from this composition; a Legacy Import pattern; the next run; the next cadence firing; a constituent — Event Log, Actor Identity, Retention Window, Tamper Evidence, Deletion Record — and the audit log, the attestation records, the retention records, the seal records and the deletion records; a derived index; an element; a coverage range; a seal; an attestation; an event; a retention record; the destruction record; a finding; an entry.

Term composing patterns: (named, never constituents) Deletion Record for seal disposal (Boundary two 2), apart from the constituent instance Composes 4b names, Seal Lifecycle, Reverse Index, Legal Hold, Defensible Retention, Legacy Import, Policy Reconciliation, Mechanism Registry, Storage Tier, Trusted Timestamping, Compromise Disclosure, Erasure Coordination, Failed-Attempt Log, Schema Evolution, Audit Federation, Condition Register, External Anchoring.

Term records: the audit event (Event Log's data field); the attestation; the retention record; the seal (evidence record); the destruction record; the `audit.reconciliation` record; the `audit.compensation` record; the beyond-horizon report; the [Audit Record]; the derived indexes — event to attestation, event to retention, event to sequence, seal coverage, sealed through, the uncovered mark, compensated attestations, reported beyond horizon; the outage record.

Term record verbs: serve, call, read, delete, evaluate, write, dispose, seal, expose, alert, surface, retry, sit, consult, treat, claim, modify, remove, populate, classify, take, re-key, resolve, ask, key, overlap, carry, flag, record, address, land, close, compute, keep, filter, cover, set, place, hold, retain, select, declare, pass, inspect, log, wire, rewrite, leave, report, name, evidence, measure, run, govern, provision, decide, hand, apply, size, widen, exclude, supply, release, skip, block, issue, implement, re-read, start, contain, validate, normalize, compare, consume, store, count, yield, present, canonicalize, return, adopt, guess, fall, depend, defer, invoke, advance, re-seal, change, produce, verify, assemble, fabricate, ride, fold, promote, route, proceed, locate, map, re-derive, share, reject, re-offer, re-drive, invent, resume, add, destroy, repair, remain, conclude, grow, suspend, stay, append, match, exist, condition, reconcile, commit, bound, answer, fetch, reserve, stand, obtain, confirm, enumerate, build, fail, walk, step, discard, regenerate, expect, identify, clear, specify, provide, invalidate, adjudicate, rotate, serialize, require, own, monitor, examine, test, delegate, compose, reference, raise, make, encode, judge, wait, include, namespace, bind, end, re-declare, re-run, go, re-issue, recompute, re-resolve, restart, shred.

Term cited: append, read, event id, sequence number, recording instant, data, next sequence number, invalid-query, invalid-payload, storage-failure: Event Log. attest, verify, attestation id, action reference, actor reference, attestation instant, proof, invalid-credential, invalid-request, not-known, registry-unavailable: Actor Identity. place_under_retention, purge, purge eligible, retention id, policy reference, record reference, retention state, retention deadline, purge deadline, purge instant, retention-period-not-elapsed, not-retained, invalid-policy, policy-not-found, registry-unavailable: Retention Window. seal, evidence id, record set reference, record set match, mechanism credential, sealing instant, anchoring instant, `mechanism-failure(reason)`, mechanism-verification-unavailable, seal-record-set-mismatch, seal-proof-invalid: Tamper Evidence. record_destruction, read_deletion_record, deletion record, destroyed id, destroyed pattern, authority kind, authority reference, actor reference, key value, key word, retention-purge, recorded, duplicate: Deletion Record.

Term value sets: seal cadence = per-event | interval-based | on-demand. unsealed tail mode = strict | lenient. mechanism class = unkeyed | keyed | anchored. coverage status = covered | unsealed tail | records-purged | partially purged. verify outcome = verified | failed-verification(reason) | unverifiable(reason). unverifiable reasons = attestation-registry-unavailable | seal-mechanism-verification-unavailable | partially-purged-coverage. composition-introduced failed-verification reasons = unsealed | purged | attestation-not-known | seal-not-known, plus the constituents' reasons prefixed `attestation-` and `seal-`, registry-unavailable and mechanism-verification-unavailable excepted (verify record step 3.2, 5.2). subject = attestation | event. disposition = beyond-horizon. recording-failure step = step-2 | step-3 | step-4. seal position = before-seal | seal-no-answer | after-seal. destruction-failure step = step-1 | step-2. invalid-request step = step-1 | step-2 | step-3 | step-4. classification = derived index | extraction-pending.  lease = live | expired. retention status on the audit record = the retention record's state | unresolved (compensation window). attribution on the audit record = the surviving fields. reserved references = audit.compensation | audit.reconciliation. event standing = retained | lawfully destroyed | held.

Term bounds: call pause bound, compensation window, reachability bound, record action completion bound, purge completion bound, seal completion bound, compensation closure latency, clock offset allowance, payload cap, reference length cap, slice cap, attestation id width.

Term cadences: seal cadence, reconciliation cadence.

Term qualifiers: migrated — rewritten in GRACE lang v0.35 (2026-09-11); `(compensation-window)` — carried beside a [Verify Record] outcome on a separate channel.

Term terms: (each declared where it is used) audit log, attestation records, retention records, seal records, surviving fields, open-upper-bound read, full enumeration, derived index, extraction-pending, rebuild-on-miss, live, purged, purged events, covering seal, sealed through, unsealed tail, reconciled, resolved policy, time arm, forensic window, audit horizon, chained mechanism, verify-time presentation, mechanism class, independently trusted substrate, standing false negative, `Event Log's data field`, `finding's creation`, serialized envelope, reference headroom, largest intended data, whole closure, `act's kind`, lease, holder, pre-check, closure sum, full constructed payload, reserved namespace, reconciliation path, committed ids, subject-kind discriminator, read-back, high-water mark, non-storage refusal, slice, slice read, tail position, seal position, audit record, coverage status, pair, partly-purged coverage, slice first, member position, presented member, stored event, member mismatch, record edge, lower edge, upper edge, horizon, attestation age, event age, binding set, orphan, true miss, unretained event, owed narration, narrated, intent, quiescence, `recorded through [Record Action]`, window span, audit edge, composition-built query, insert-only map, closed-state marker, reconciled policy, held critical section, truth-bearing write, `who / what / when`, seal disposal, re-sealing, dependency outage, compliance alert, event standing, residual finding, seal stamps, extraction-pending fact, invocation, malformed reference, standing finding, external evidence, sealing lock, uncovered mark, probe, no answer, call pause bound, closure floor, measured enumeration, work bound, closure spend, re-drive spend, content readable, unreadable, retention period, outage record, deletion records, step-2 failure, reserved-reference facts; the seam-injected reading (Clock source 1; Execution Contract Logic confinement 11).

#### Record Action

The composition's core action: validates the caller's primitives, attests the actor, appends the event, places the retention, links the three in the derived indexes, and under per-event cadence fires a seal over the slice the firing cuts. Returns the new event id; invalid-credential before anything is recorded; invalid-request carrying the step and the committed ids — nothing recorded at step-1 or step-2, the attestation committed at step-3 and the event too at step-4; [Recording Failure] carrying the step where a database refused or a registry could not be read. A seal failure at step 6 does not reject the call.

Kind: Operation

#### Seal Now

The action that seals the current unsealed tail — under interval or on-demand cadence, from [Record Action] step 6 under per-event cadence, and from Defensible Retention's cascade at its step 0 — over the slice, where the tail position is the highest sequence number the slice read returns; records the coverage and advances sealed through. Cuts new coverage only. Returns the evidence id, [Nothing To Seal], [Mechanism Failure] with the mechanism's reason, invalid-request, or [Recording Failure] carrying its seal position; under each rejection the events stay in the unsealed tail, save where a coverage write that gave no answer landed, and the next firing retries.

Kind: Operation

#### Read Record

The consolidated read: resolves the event id through event to sequence, joins the event, its attestation reference, its retention record and its coverage status into one [Audit Record], or returns not-known. For a purged event reads the *who / what / when* from the attestation record through the pair, or, before [Record Destruction] has written its destruction record, through event to attestation's entry. Returning the covering range is what tells a [Verify Record] caller what to present. A pure projection; it presents, [Verify Record] proves.

Kind: Operation

#### Verify Record

The four-way verification query: retention state first, then log presence, then the attestation, then the covering seal. Returns `verified`, a prefixed `failed-verification(reason)` (including purged), [Unverifiable], or not-known; any of the first three may carry `(compensation-window)` on a separate channel. The record set re-presented is always the payloads of the covering seal's range, and the event's own payload among them is held to the stored event.

Kind: Operation

#### Record Destruction

The app action that ends an event's retention and records the destruction: Retention Window's purge of the retention and, in the same transaction, Deletion Record's record of the event's destruction, which adds the event's sequence number to the covering seal's purged events and keeps the pair as its destroyed id and key value, before anything is destroyed. Seals nothing, destroys no content, disposes of no seal. Returns ok, not-known, retention-period-not-elapsed or [Destruction Failure] carrying the step; asked by [Defensible Retention](./defensible-retention.md)'s purge_event.

Kind: Operation

#### Read Events

The composition's passthrough read: a composing layer's read of the audit log by sequence-number range or by wall-time range, passed to Event Log's read unchanged and answered as Event Log answers it, a destroyed event's data field unreadable. Joins nothing and verifies nothing; [Read Record] is the join. Returns the events, or invalid-query as Event Log refuses it.

Kind: Operation

#### Audit Record

The composition's emergent output, produced by [Read Record]: the single consolidated structure the four atoms together present for one event — the event bound to its attestation, its retention and its seal coverage. No constituent presents it alone.

Kind: Type

#### Recording Failure

The composition's rejection for *a database refused the write*, a registry a constituent reads at its seam could not be read, or a call gave no answer, carrying the step from [Record Action]: on any constituent storage-failure, registry-unavailable or no answer, nothing committed; and from [Seal Now] its seal position (Term seal position, seal now 29), not its cause, when the seal records would not persist a computed proof or its coverage entry, when the sealing lock is not taken or its lease expires before the coverage entry has landed, or when a call it issues before the clear of the uncovered mark gives no answer (seal now 20, 24, 28). The surface that failed is a database, a registry or a lease, not a mechanism.

Kind:       Member
Member of:  the record-action and seal rejections
Role:       Rejection
Projection: recording-failure

#### Nothing To Seal

The composition's rejection from [Seal Now] when the unsealed tail is empty.

Kind:       Member
Member of:  the seal rejection
Role:       Rejection
Projection: nothing-to-seal

#### Mechanism Failure

The composition's rejection from [Seal Now] when the mechanism could not compute a proof, carrying the constituent's `(reason)` unchanged: a transient outage or a standing preconditions failure, told apart by the reason. Not a malformed request (invalid-request) and not a database refusal ([Recording Failure]). No coverage entry is written and sealed through does not move.

Kind:       Member
Member of:  the seal rejection
Role:       Rejection
Projection: mechanism-failure

#### Destruction Failure

The composition's rejection from [Record Destruction] when a database refused the write, a call gave no answer or the pair cannot be read, carrying the step: step-1, the retention's purge; step-2, Deletion Record's record, the reserved-reference facts' write or the pair the deletion record carries. Under each the retention stands as found, a step-2 call that landed without an answer excepted (Execution Contract Read 4, Execution Contract Error model 1).

Kind:       Member
Member of:  the record-destruction rejection
Role:       Rejection
Projection: destruction-failure

#### Unverifiable

The composition's [Verify Record] outcome for *verification could not be performed*: two availability reasons, retried when the surface returns, and partially-purged-coverage, standing for the rest of the event's retained lifetime. Nothing is known to be wrong with the record.

Kind:       Member
Member of:  the verify-record outcome
Role:       Outcome
Projection: unverifiable

[Record Action]: #record-action
[Seal Now]: #seal-now
[Read Record]: #read-record
[Read Events]: #read-events
[Verify Record]: #verify-record
[Record Destruction]: #record-destruction
[Audit Record]: #audit-record
[Recording Failure]: #recording-failure
[Nothing To Seal]: #nothing-to-seal
[Mechanism Failure]: #mechanism-failure
[Destruction Failure]: #destruction-failure
[Unverifiable]: #unverifiable

---

## Standards references

The composition is the structural form of what every major audit regime requires: SOX section 404 (internal control over financial reporting) and section 802 (records retention); HIPAA section 164.312(b) (audit controls) and section 164.530(j) (documentation retention); PCI DSS Requirement 10 — 10.2, 10.3, 10.5, 10.7; 21 CFR Part 11 (ALCOA and ALCOA+); SEC Rule 17a-4 and FINRA Rule 4511 (composing with Storage Tier); ISO/IEC 27001 (the information-security standard of the International Organization for Standardization and the International Electrotechnical Commission) clause A.12.4.1–4 (the clock-synchronization control via Trusted Timestamping); GDPR (General Data Protection Regulation — the European Union's data-protection law) Articles 30 and 32; eIDAS (the European Union's Regulation 910/2014 on electronic identification, authentication and trust services) qualified preservation, with anchoring instant from a qualified TSA as the time anchor, what that time proves belonging to Trusted Timestamping *(forthcoming)* (Tamper Evidence Non-goal 9); DoD 5015.02-STD (the US Department of Defense's design criteria for electronic records management software); NIST SP 800-92 (Special Publication 800-92 of the National Institute of Standards and Technology — the US federal standards body); Basel III BCBS 239 (the Basel Committee on Banking Supervision's principles for risk data aggregation and reporting). A GDPR Article 17 erasure request that collides with a retention obligation is a composed Erasure Coordination pattern's decision, not this composition's (Non-goal 6). The four atoms carry their own standards inheritance. It inherits from Daniel Jackson, *The Essence of Software* — a composition is the wiring of freestanding concepts, not a new primitive; from the audit-grade systems literature — COSO (the Committee of Sponsoring Organizations of the Treadway Commission's internal-control framework), COBIT (Control Objectives for Information and Related Technologies) and SOC 2 (Service Organization Control 2 — an audit standard for service-provider security controls) name attribution, integrity, retention and event recording as the four pillars the frameworks assume but never specify; and from Schneier and Kelsey 1999, *Secure Audit Logs to Support Computer Forensics*, the original formal framing of cryptographically protected audit logs.

---

## Status

`doing` — see the Ledger.

<details markdown="block">
<summary>
    <h2 id="ledger" style="display: inline-block; margin-left: 1.5rem;">Ledger</h2>
</summary>

```
status: doing
formal: verified — audit-trail.tla + 3 twins (cascade; scan first half) and audit-trail-record.tla + 5 twins (record action, one step under Execution Contract Store 1; scan second and third halves; re-derived 2026-10-20) and audit-trail-binding.tla + 3 twins (binding-set predicate against an in-flight cascade), re-derived against the fresh-reader gates of rounds 9 to 18, derived from the page as it stands; the legal hold over an open cascade entry (its model, five twins and three probes, 43,688 states within 15 ticks) moved with the gate to Defensible Retention, and audit-trail.tla and its twins, which check the cascade's order and Invariant 8 together, are cited by both pages; the closure arithmetic — a leg's lease against its work (Instance start 18, 19, Per-act critical section 13a, 13b, 13d) and a finding's closure against closure sum with one dead run and one hold placement (Instance start 16) — enumerated by tools/harness/audit-trail-closure.py + 5 twins over 5,184 leg tuples and 5,184 schedule tuples at conforming constants, which no model reaches; the other cures of rounds 19 to 26 are carried on the NOT MODELED lists, not re-derived; the cascade models commit steps 1 and 2 apart, a superset of the one transaction Invariant 4.2 states since Final Critique 59; verify record step 5.5 and 5.6 compare the presented member whole since Final Critique 61, which audit-trail.als does not (it compares the attestation id, action reference and actor reference and models no data member), and Invariant 1.5a, 2.4a and 8.1a bind the events of a quiescent act, which the models state over every event: both carried on the NOT MODELED lists, not re-derived; models and enumerator last run; audit-trail.als + 18 twins (the static data model, 2026-11-11, re-derived 2026-11-19 over verify record step 5.5 and 5.6: Invariant 1.3, 1.5a, 1.6a, 1.7a, 2.1, 2.3, 2.4a, 3.1, 3.2 and 4.5 checked on every state the admitted writes leave, Invariant 6.1, 6.2, 7.1, 7.3, 8.2b, 8.4 and 8.5 and verify record step 5.6 on what [Read Record] and [Verify Record] land over one state, a stored event altered after sealing among them, Invariant 1, 4.5 and 8 a cross-check with the TLA+ models; nothing testable in Alloy for Invariant 1.1, whose content in one state is 1.3's, 1.2, 1.8, 1.10 through 1.12 and 4.2, orders of writes and calls, 1.7b, 1.7c and 5.4, an auditor's reading, 2.4a's at-least-one half and 8.1a, the scan's liveness, 5.2 and 5.3, which compare two readings, 7.2, the signature, and 8.2 and 8.2a, which define event standing; 5.1 is each constituent's own); audit-trail-seal-retry.tla + 1 twin (seal cadence 6: a failed step-6 seal under per-event cadence leaves the unsealed tail within the starter's runs on a log gone quiet, 2026-11-19); audit-trail-quiescence.tla + 1 twin (Term quiescence: an act whose records stay unreachable is quiescent once reachability bound has run, 2026-11-19); coverage 2026-11-10 (unit formal: more coverage for the yes votes), 2026-11-11: owed rows: Invariant 5.2; Invariant 5.3; 2a: Reconciliation 4 — held as an invariant: the model clock (now, MaxTime) bounds it, and the Invariant 8 liveness arm is bounded; no row owed, 2026-11-02; model redraw deferred to Rocq: audit-trail.als and its twins, Invariant 4.5, retired, and record destruction step 2.2, 2.3, 2.3b, 2.6, 2.7 and 2.9, retired (purged events and the pair are read from Deletion Record's records, Action wiring 15 through 22; the models still keep a purged-events set and a destruction record of their own), 2026-12-06
last gate: 2026-11-22 — Final Critique 62, a delta round (the reach of Final Critique 61's cure and the later commits on the page and its constituents, 15 rules and terms), one reader (Linus opencode/minimax-m3), frozen at 6e98e08e — foundational count 0 after the blind second triage, clean, one sample; Linus's three foundational claims refuted by both triages, each because the deciding rule sat outside the delta set he read: the code `seal-proof-invalid` for a member mismatch is the page's stated choice (the gloss under verify record step 5.6: the composition cannot tell an altered store from a wrong presentation and reads both as the record's) and the closure table's [Verify Record] input rows list inputs, not the answers of TamperEvidence.verify, which verify record step 5.2 through 5.4 and the table of the two verifications land arm by arm (seal-not-known, seal-record-set-mismatch, seal-proof-invalid, unverifiable(seal-mechanism-verification-unavailable)); Check 8.2 only orders the audit's steps after Check 8.1's identification of the configuration, and Invariant 8.1a's lawfully destroyed rests on [Record Destruction] and the Purged retention, not on Erasure Tombstone; the four refining claims refuted (15c's longest duration is Lease Composition note 5d's declared parameter, window span and reachability bound are declared at their Terms, Lease Sizing 1 through 9 stand in Lease, the lease tables below are the three Leases subsections) and the two rhetorical (Instance start 33's two reaches differ, the two closure sub-table headers answer two scopes), no cure; 2026-11-19 — Final Critique 61, a delta round, frozen at 09264667 — foundational count 3, not clean, no sample; 2026-11-06 — Final Critique 60, a delta round, frozen at 21ece33 — foundational count 0, clean, one sample; 2026-11-01 — Final Critique 59 — foundational count 2, not clean, no sample

retired labels: 201, listed in [the history](audit-trail.hist.md)
open:
- 2026-10-03-d · refining · Second half 18; Term dependency outage · content lost with no cascade and not restorable leaves the second half writing no compensation with nothing to end it → a standing for content lost without record; contract-shaped, own round
```

</details>

<details markdown="block">
<summary>
    <h2 id="decisions" style="display: inline-block; margin-left: 1.5rem;">Decisions</h2>
</summary>

Decisions are kept in [the pattern's history](./audit-trail.hist.md#decisions), one dated entry for each turn the pattern took; everything smaller lives in the commit that made it: `git log -- compositions/audit-trail.md`.

</details>

NOTE: End of Audit Trail.
