---
title: Audit Trail — app history
nav_exclude: true
search_exclude: true
---

# Audit Trail — app history

The dated record of how [Audit Trail as an app](./index.md) got here, moved out of the app page because a reader does not need it to use the page today. The page's rules came from the composition [Audit Trail](../../compositions/audit-trail.md), whose own record, its decisions and its 417 labels retired before this page was made, is in [the composition's history](../../compositions/audit-trail.hist.md); those labels stay reserved here too. Everything smaller is in `git log --follow -- library/apps/audit-trail/index.md`.

## Decisions

- **2026-12-10 — The sealing run seals the invocation journal too, by a second Tamper Evidence instance.** *Chose:* the journal seal (Composes 4d), a Tamper Evidence instance of its own, sealing the journal stream by [Seal Journal], which the seal cadence's starter runs in the firing that runs [Seal Now] (seal cadence 4a, 6a) under its own lock (Term journal sealing lock), with [Verify Journal Record] to show a change to a sealed intent or closing record, and Invariant 3.3 for its coverage; [Seal Now]'s contract unchanged. *Over:* one Tamper Evidence instance sealing both logs, which Tamper Evidence's rules allow, since the host owns what a record set is (Tamper Evidence Term record set reference, Identity 8), but which would put the journal's ranges into the seal records sealed through is the maximum over (Term sealed through) and into the enumeration Composes 4a keeps to the audit log's own; and a [Seal Now] that sealed both, whose answers Defensible Retention's purge event step 0 reads for the audit log's coverage alone. *Because:* Scott, 2026-12-10 9:41 AM Central, "YY" to the 13:57Z recommendation (1): Durable Intent's journal need names the tamper sealed, and Bonds journal 11 (cured at 5055ec5d) puts the duty to show a change on the app.

- **2026-12-09 — The residue: an app with no screen, the composition superseded.** *Chose:* the composition's rules still standing move to this page under their own labels, gaps left, so Defensible Retention, Chain of Custody and Immutable Ledger keep citing the same rules; record action is one transaction, Actor Identity's Attest, then the audit log's Append in the app's flow, then Retention Window's Place Under Retention as the Append's follow-up (Bond instance 1), so a refused step commits nothing (record action step 7.10) and the partial-state rules and the compensating leg retire; the attestation id travels inside the payload the app builds; the sealing leg, its settings, the input caps, the primitive policy, the instance start and the reconciliation legs that remain move here; Owed Record, Sweep, Durable Intent and Condition Register stay as the atoms of Defensible Retention's cascade, with Event Log held twice so their invocation journal stays off the audit log (Composes 22, Bond instance 2, Bond instance 3); the verify outcome words go to the shared vocabulary; the rules that failed the grammar's pretest are reworded, each keeping its meaning. *Over:* Append as a follow-up of Attest, since a follow-up need on Append fills Append's data from the followed answer (Bonds Follow-up 2) and one that took nothing would meet every follow-up offer of an app's atoms, Credential's Verify in the to-do apps among them (Bonds Bond 3); and the order turned around, Append first and then Attest of the event, which would change what an attestation attests. *Because:* Scott's answers of 2026-12-09 1:39 PM Central ("yes to all") to the report of the step before the draft: record action is one transaction, its partial-state rules retire; the app builds the payload with the attestation id in it, and no invariant moves; the rest moves to the app with its labels kept.

## Deleted rules

The labels retired when the page was made from the composition, each reserved so that a citation still names the same rule (GRACE-lang Hard invariant 25 and Hard invariant 27): no rule of [Audit Trail as an app](./index.md) may carry one again. Each was a rule of the composition; its text stands there as history.

Deleted: record action step 7.8. Nothing owns it: record action leaves no partial state to compensate, its writes committing together or not at all (record action step 7.10).
Deleted: record action step 7.11. Nothing owns it: a refusal at step 3 or step 4 commits nothing, the attestation and the event included (record action step 7.10; Execution Contract Database 1; Bonds Follow-up 5).
Deleted: record action step 7.12. Nothing owns it: no partial state is left to surface (record action step 7.10).
Deleted: record action step 7.13. Nothing owns it: a second call after a refusal attests afresh and commits once, since the refusal committed nothing (record action step 7.10).
Deleted: record action step 7.15. Nothing owns it: an invalid-request carrying step-3 carries no committed id, none being committed (record action step 7.10).
Deleted: record action step 7.16. Nothing owns it: an invalid-request carrying step-4 carries no committed id, none being committed (record action step 7.10).
Deleted: record action step 7.18. Nothing owns it: a refusal at step 3 leaves no attestation that owes its event.
Deleted: record action step 7.19. Nothing owns it: a refusal at step 4 leaves no event that owes its retention.
Deleted: record action step 7.20. Nothing owns it: record action records no owed record.
Deleted: record action step 7.21. Nothing owns it: record action records no owed record.
Deleted: Reconciliation 8. Nothing owns it: no owed record of `audit-trail.event` or `audit-trail.retention` is recorded; Defensible Retention Re-drive 7 hands the sweep the cascade obligations.
Deleted: Reconciliation 9. Nothing owns it: no owed record of `audit-trail.event` is recorded.
Deleted: Reconciliation 10. Nothing owns it: no owed record of `audit-trail.retention` is recorded.
Deleted: Reconciliation 11. Nothing owns it: no owed record of `audit-trail.retention` is recorded.
Deleted: Reconciliation 12. Nothing owns it: no owed record of `audit-trail.retention` is recorded.
Deleted: Reconciliation 13. Nothing owns it: no owed record of `audit-trail.retention` is recorded; Defensible Retention Re-drive 8 discharges a cascade obligation.
Deleted: Reconciliation 14. Defensible Retention Re-drive 9 owns it for the one owing pattern left, a cascade obligation.
Deleted: Reconciliation 16. Nothing owns it: the probe of Reconciliation 12 that met content lost is gone with it.
Deleted: Reconciliation 18. Nothing owns it: the compensating leg is gone; record action places the retention in its own transaction (record action step 4.3).
Deleted: Reconciliation 19. Nothing owns it: the compensating leg is gone.
Deleted: Reconciliation 20. Nothing owns it: the compensating leg is gone.
Deleted: Reconciliation 21. Nothing owns it: the compensating leg is gone.
Deleted: Reconciliation 22. Nothing owns it: the compensating leg is gone.
Deleted: Reconciliation 23. Nothing owns it: the compensating leg is gone.
Deleted: Reconciliation 24. Nothing owns it: the compensating leg is gone.
Deleted: Reconciliation 25. Nothing owns it: the compensating leg is gone; record action step 4.7 alerts on the same refusals at step 4.
Deleted: Reconciliation 26. Defensible Retention Re-drive 4 owns it for the one kind left, `defensible-retention.cascade`.
Deleted: Reconciliation 27. Nothing owns it: the compensating leg is gone.
Deleted: Check 2.15. Nothing owns it: a refused record action records no owed record to read.
Deleted: Check 2.16. Nothing owns it: no owed record of the app's own owing patterns is discharged or flagged.
Deleted: Instance start 12. Owner: Execution Contract Logic confinement 15, since purge completion bound has no default and an instance does not start while a required setting is blank.

## Gate history

- last gate: 2026-12-12 — Final Critique 4, a delta round, frozen at 54f3fc95 — foundational count 3, not clean
  - foundational: 2026-12-12 — Final Critique 4 — the slice read and the journal slice read enumerate and had no no-answer bound, so one build borrowed seal completion bound and another left the leg unbounded under the lock
  - foundational: 2026-12-12 — Final Critique 4 — Capability requirement 8 named the audit log's Read alone while read record and verify record read the event by Read Event, so one build supplied content readable at the one and another at both
  - foundational: 2026-12-12 — Final Critique 4 — the time resolution the leases are padded by was no cited term of the app, so two deployments padded by different values and a leg that overran by the difference landed differently
- last gate: 2026-12-12 — Final Critique 3, a delta round, frozen at 5b3f9d7f — foundational count 2, not clean
  - foundational: 2026-12-12 — Final Critique 3 — the events arm counted the audit log's tail alone and an interval-based cadence could carry it alone, so the journal stream could stay unsealed without bound in depth or age, which Bonds journal 11 forbids of every record the journal need appends
  - foundational: 2026-12-12 — Final Critique 3 — seal now 21 and seal journal 17 released the sealing lock on return even where a call under the grant had answered no answer, which Lease Composition note 5c forbids, so one build released and another kept the lease to its instant
- last gate: 2026-12-10 — Final Critique 2, a delta round, frozen at f333f9da — foundational count 1, not clean
  - foundational: 2026-12-10 — Final Critique 2 — nothing the app wires checks the credential of Durable Intent's and the sweep's attested appends, which Durable Intent's Term attested append holds on the app's glue, so Sweep Invariant 5.2 is not met; the rule is Durable Intent's offer's to state (Scott's ruling of 2026-11-24)
- last gate: 2026-12-10 — Final Critique 1, a full round, frozen at 39291ae4 — foundational count 4, not clean
  - foundational: 2026-12-10 — Final Critique 1 — record action step 4.9 landed recording-failure on a placement with no answer, which Bonds Follow-up 10 obliges to answer state-unavailable
  - foundational: 2026-12-10 — Final Critique 1 — the app supplied no stream to the audit log, so one build kept one order and another several, and a sealed range is of one order
  - foundational: 2026-12-10 — Final Critique 1 — record action named no landing for Attest's mechanism-unavailable, which Constituent failure 2 passes through
  - foundational: 2026-12-10 — Final Critique 1 — a record destruction repeated on a destroyed event read the attestation id from the unreadable payload
- last gate: none
