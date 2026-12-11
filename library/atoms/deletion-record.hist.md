---
title: Erasure Tombstone — history
nav_exclude: true
search_exclude: true
---

# Erasure Tombstone — history

The dated record of how [Erasure Tombstone](./deletion-record.idd) got here, begun on 2026-11-13 when the spec's tombstones moved out of it because a reader does not need them to use the spec today; everything smaller is in `git log -- atoms/erasure-tombstone.md`.

## Decisions


- **2026-11-01 — Drafted as the extraction nine compositions name.** *Chose:* one record per destruction — destroyed pattern, destroyed id, destruction instant, authority kind and reference, actor — with no content of the destroyed record and no state, three actions (record, read one, list a window), the destroying pattern calling [Record Destruction] in the transaction that deletes, two authority kinds every deployment keeps and others it may add, and stated default caps a deployment may override. The record is named *erasure tombstone* in full, since GRACE-lang already calls a deleted rule's label a tombstone. *Over:* a tombstone that also deletes, judges lawfulness, or keeps any field of the destroyed record. *Because:* Scott's interview of 2026-11-01 and his ruling the same day that a host's bounds take a stated default a deployment may override; the atom carries exactly what the nine compositions' extraction-pending facts need, and nothing a deletion would have to forget.

- **2026-11-26 — The atom converted to the bond shape, batch 6 of the converter: it mints no id, offers nothing, needs nothing, and names no other pattern.** *Chose:* the tree order, every label kept and none renumbered. An erasure tombstone is identified by the destroyed pattern and the destroyed id (Identity 1): it extends the destroyed record, so Bonds Key 11 asks no minted id of it and Key 14 forbids offering an id it does not mint, as on Owed Record. No need: the actor reference is never interpreted (Identity 4). The five `MUST compose <pattern>` Non-goals (2, 4, 10, 12, 15) tombstoned to the Non-goal that states what the atom does not do; Non-goal 6 and 8 compose an erasure coordination and a shred pattern by job; the WHY, the scenarios, the owners NOTE and the composing NOTE say each job, not a pattern. Labelled rules 97 before, 92 after; 577 lines before, 600 after. *Over:* the drafted erasure tombstone id offer and actor id need. *Because:* unit `atom: Erasure Tombstone, converted` (batch 6, 2 of 5).

- **2026-12-06 — Renamed from Erasure Tombstone to Deletion Record (Scott, 11:58 and 11:59 AM Central: "Lawful Destruction nor Erasure Tombstone are very self descriptive terms?", then "Deletion Record, no hurry though").** *Chose:* the name Deletion Record and its record the deletion record, its action Read Tombstone renamed Read Deletion Record, the file library/atoms/deletion-record.idd with its models, coverage matrix, ledger rows and the to-do app's built piece under the same stem, every live page and tool naming it, and a redirect from each old address; every label kept. *Over:* Erasure Tombstone, a name that does not say what it keeps. *Because:* the atom keeps the permanent record that a record was deleted — which one, when, and on whose authority — and the new name reads at a glance beside Owed Record; the dated entries above, the Deleted rules below and the other pages' histories keep the name they were written under.

- **2026-12-06 — A deletion record keeps the keys the destroyed record carried, so a key followed from it still resolves.** *Chose:* one field, key values: the keys the destroyed record carried, each a key word (the word of a key bond, such as attestation id) and its value, none or more and no two under one word, taken by [Record Destruction] as an optional structured input (State 1, State 4, Operation 1, Identity 5, Operation 29 through 33, Term key value, Term key word, Term key values, Term key value cap, Capability requirement 11, Composition note 10 and 11, Check 1.1 and 3.1, the Key Values field entry); Invariant 3.2 admits a key word beside the destroyed pattern and id, since a key is a reference to another pattern's record, not content of the destroyed record (Invariant 3.1). *Over:* (a) leaving a composing pattern to keep the keys of a destroyed record in records of its own, as Audit Trail's destruction record kept the pair (event id, attestation id); (b) a key value per input, which would change the action's inputs for every key a pattern has. *Because:* the second step of Audit Trail's dissolution (rounds/side/audit-trail-dissolve/plan.md, passed by Scott 2026-12-06 12:53 PM Central, the unit `audit trail: destruction`): Audit Trail's [Record Destruction] becomes Retention Window's purge followed by this atom's record, and the pair becomes a key value. The page is ahead of its pin and owes a delta round; the to-do app's built atom (demos/todo/deletion-record) owes a rebuild.

## Deleted rules

The spec's tombstones, moved here from the page on 2026-11-13 because the spec is done (GRACE-lang Hard invariant 25 and Hard invariant 27, since v0.71): each `Deleted:` line byte for byte and in the page's order, under the heading it stood under there. A tombstone carries no obligation, and each still reserves its label: no rule of [Erasure Tombstone](./deletion-record.idd) may carry it again.

### Structure › Operations

```
Deleted: Operation 17. Term matching erasure tombstone owns it.
```

### Generation acceptance › Conformance checks

```
Deleted: Check 5.1. Execution Contract Database 6 owns it: a purge another specification declares is answered by that specification's records.
```

### While something is so › String policy

```
Deleted: String 5. GRACE-lang Term blank owns it: a value carrying only white space is blank.
```

## Gate history

Each round's `last gate:` entry as the Ledger held it until 2026-11-30, newest first. The Ledger now names the last round and its count, with each foundational finding on its own line (unit `library: retired labels in every Ledger, one form of last gate`).

- 2026-12-07 — Final Critique 10, a delta round, frozen at 40813a08 — foundational count 0, clean
- 2026-12-07 — Final Critique 9, a delta round, frozen at 81d7b239 — foundational count 2, not clean
  - foundational: 2026-12-07 — Final Critique 9 — Invariant 3.2 barred an input named as a field of the destroyed record, which the atom cannot know (Operation 11), so one build answered recorded and another invalid-request; it now names the six inputs and answers invalid-request to any other
  - foundational: 2026-12-07 — Final Critique 9 — Invariant 5.1 and Check 7.1 left out the page size, which a restart may change over one database state (Capability requirement 8, Execution Contract Logic confinement 17), so the invariant broke on a conforming deployment
- 2026-11-28 — Final Critique 8, a delta round, frozen at ed887a75 — foundational count 0, clean
- 2026-11-28 — Final Critique 8, a delta round (diff base 29e021c7, 1 label: Composition note 6, whose citation the grammar sweep moved to the end of the rule), one reader (Linus opencode-go/beam-free; GRID and EOS not run; the Claude reader off), frozen at ed887a75 — foundational count 0 after the blind second triage, clean, one sample; Linus rated one finding foundational, that Composition note 6 sets no order between the removal and the destruction and says nothing of a lost answer, and both triages refuted it: Composition note 1 puts the removal and the call in one transaction (Execution Contract Database 1), so a failed destruction fails the whole app action (Constituent failure 1), no build can remove before it commits, and a retry is a second call that meets duplicate (Error model 1, Operation 4); of three refining, the citation and the unreachable invalid-request arm are placed no defect (Operation 6, 7 and 9 reach it with the record identifiable), and the settle took the second triage's own refining findings: Term destroyed record declares what Composition note 1, 6 and 7 and Invariant 3 name (Closed vocabulary 4), and Composition note 6 says the removal it forbids is the one in the call's transaction; the checker said nothing)
- 2026-11-27 — Final Critique 7, a delta round (diff base cf9777df, 15 labels, the reach of Final Critique 6's settle and the changes since), one reader (Linus opencode/beam-free; GRID and EOS not run), frozen at 29e021c7 — foundational count 0 after the blind second triage, clean, one sample; Linus's one foundational-rated finding (Capability requirement 2 omits Read 5, Read 6 and Query 2) was refuted: Term listing key and Operation 16, Term page size, Operation 15 and Non-goal 16, and Term window displace them, and no cure was owed
