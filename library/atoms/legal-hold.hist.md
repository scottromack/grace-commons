---
title: Legal Hold — history
nav_exclude: true
search_exclude: true
---

# Legal Hold — history

The dated record of how [Legal Hold](./legal-hold.idd) got here, moved out of the spec on 2026-10-20 because a reader does not need it to use the spec today. The spec keeps every section `spec-format.md` requires and its `Deleted:` tombstones; everything smaller is in `git log -- atoms/legal-hold.md`.

## Decisions

Entries that record a migration rather than a turn the pattern took.

- **2026-09-12 — Rewritten in GRACE lang v0.35; nothing but language changed.** *Chose:* labelled rules in fenced blocks, the three actions as a signature block, the read's filter axes and malformed-query grounds as rules rather than a paragraph, the eight invariant numbers unchanged, Generation acceptance as conformance checks plus external checks ahead of Non-goals, Non-goals and Edge cases as two sections, the transition table kept beside the rules as the case space. *Over:* the prose spec. *Because:* the migration plan, and this atom completes [Defensible Retention](../compositions/defensible-retention.md)'s constituent set with [Retention Window](./retention-window.idd) and [Audit Trail](../compositions/audit-trail.md).

- **2026-10-20 — The store's guarantees cited, not restated.** *Chose:* the hold store supplied under Execution Contract Store 1 through 4 (Capability requirement 4), and the five rules that restated them tombstoned to their owner — Invariant 8.3, no partial hold left by a storage-failure from [Place], to Store 1; Concurrency 1 and 2, two releases of one hold id serialized and the later one answering already-released, to Store 2; Operation 22, a release the store refused leaving the hold active, to Store 3; Non-goal 16, a deployment's sweep of the hold store leaving every stored field as written, to Store 4; rules 135 to 131. *Over:* the atom restating, for its own store, what every deployment's store guarantees. *Because:* the maintainer ruled 2026-10-12 that the corpus takes a store's specification, never the store, and `execution-contract.md` writes it once as the Store contract. The caller's reading of a refused place or release stays the atom's own (Place persistence 1 through 4), as do two placements over one record recording two holds (Concurrency 3), the placement fields that never change (Invariant 1.1) and the atom's no-removal rules (State 7, Invariant 8.1, Invariant 8.2, Non-goal 15). Held at an instant is read from the placement and release instants each hold carries, and [Read] orders by placement instant and hold id, so the atom cites neither History 1 nor Order 1. What the atom does for its domain is unchanged.

- **2026-10-21 — [Release]'s refusal order stays the page's own.** *Chose:* Operation 42 and Term release refusal order kept, and only their watch flag removed: [Release] answers invalid-request on a blank hold id ahead of not-known, and on a blank attribution or a time fault after not-known and already-released, so invalid-request holds two places in the order and no fixed refuses line can carry both; the Execution Contract reads a refusal Operation 42 keeps [Release] from answering as not applying to the call (Execution Contract Refusal 1). [Place] and [Read] each answer one refusal before the write, so the page cites nothing new; rules 132 unchanged. *Over:* deleting the order to the contract's rule, which would answer invalid-request ahead of not-known on every call. *Because:* the maintainer ruled on 2026-10-21 that the Execution Contract states once that the refusal listed first on an action's refuses line answers, and that a page keeps its own rule only where its order depends on a condition a fixed line cannot express.

- **2026-10-21 — [Release]'s refusals answer in one stated order; [Read]'s answer carries the database name; the wiring declaration is an external check.** *Chose:* [Release]'s refusal rules evaluated in one order — a blank hold id first, then an unknown hold, a released hold, a blank attribution and the two time guards (Operation 42, Term release refusal order) — the priority Final Critique 4 stated and the GRACE-lang migration dropped; [Read]'s answers arm carrying the database name the read was routed to (`holds(store_name)`), so the name Instance 5 obliges is answered on every answered read, an empty one included; Check 7.1 deleted to External check 5, the auditor reading which composing patterns a deployment wired in from the deployment's own declaration. *Over:* seven refusal rules any two of which could oblige different answers on one call; a database name obliged by a rule and carried by no declared answer, which a build could put on each hold, leaving an empty answer with nothing for a composing pattern to match (Instance 7, Aggregate 3); and a conformance check no hold record can answer. *Because:* Final Critique 5 found each a divergence between conforming builds, two rules no build can both obey, or a check a conforming deployment fails, and the corpus held each cure: the refusal order Approval Step, Retention Window and Selective Disclosure carry, in this page's own Final Critique 4 priority; the signature form, whose arm carries the names an answer holds; and the external check to which Actor Identity, Tamper Evidence, Retention Window, Permissions and Assignment moved the same check. What each action does on a call it admits is unchanged.

- **2026-10-22 — The wiring is read outside the records, and a ban on refusing names its ground, as the Execution Contract says.** *Chose:* External check 5, the auditor reading which composing patterns a deployment wired in from the deployment's own declaration, deleted to Execution Contract Conformance 9, with Check 7.1's tombstone, which named it, now naming the contract; Non-goal 4 kept as written and read by Execution Contract Refusal 1's second sentence, so the ban names its ground, a hold over a destroyed record, and keeps [Place] from no refusal its line declares, a blank or malformed input still answering invalid-request; both labels cited on Capability requirement 4; rules 132 to 131. *Over:* the page stating for itself that the wiring is an external check; Non-goal 4 read alone, keeping [Place] from every refusal on a hold over a destroyed record. *Because:* the maintainer ruled on 2026-10-22 that five repeated cures are each stated once, the wiring declaration and the refusal ban among them; this page's fifth Final Critique had made the first cure one specification at a time, and the 12:03Z escalation named Non-goal 4 among the refusal ban's uncured sites. What each action does and answers is unchanged.

- **2026-10-24 — [Release]'s refusal order is the Execution Contract's.** *Chose:* the refuses line listing not-known, already-released, invalid-request, then storage-failure, which answers only at the write, and Operation 13 answering not-known only for a hold id that is not blank, so Execution Contract Refusal 1 answers the order the page kept as its own: a blank hold id first, then an unknown hold, a released hold, a blank attribution and the two time guards; Operation 42 deleted to Refusal 1, and Term release refusal order with it. *Over:* Operation 42 kept, which names neither a refusal nor the ground one answers on, so Refusal 1's second sentence reads it as keeping [Release] from no refusal and the line's invalid-request answers ahead of not-known and already-released. *Because:* Final Critique 6 found two builds answering one call differently, one by Operation 42 and one by the refuses line; the maintainer ruled on 2026-10-21 that a page keeps its own order only where a fixed line cannot express it, and with not-known held to a hold id that is not blank, one fixed line expresses this one. What [Release] answers on every call is unchanged.

- **2026-11-02 — The string cap has a default.** *Chose:* the string cap stated as 1,024 Unicode code points where a deployment declares none, Capability requirement 5 added, citing Execution Contract Input 2. *Over:* a bound the deployment must supply, or silence. *Because:* the maintainer ruled on 2026-11-01 that what the host must bound takes one posture, a corpus default a deployment may override; the string inputs run from references to a free-text reason, and 1,024 code points, the corpus's default for text (Personal Todo's description cap), holds a sentence or two.

- **2026-11-26 — The atom converted to the bond shape, batch 4 of the converter: it mints and offers the hold id, needs an actor id, and names no other pattern.** *Chose:* the tree order, every label kept and none renumbered; `Term offer key: key hold id; carried by holds; calls Read` and `Term need key: key actor id; pairs holds` for the placing and releasing actors (Bonds Key 9, 10, 26), the hold id declared (Key 18); the four `MUST compose <pattern>` Non-goals (2, 6, 8, 12) tombstoned to the Non-goal that states what the atom does not do; External check 2 and 3, the two NOTEs, a WHY sentence, a scenario and three sources say each job, not a pattern. Labelled rules 126 before, 122 after; 697 lines before, 736 after. *Over:* splitting by length (Scott, 2026-11-25 11:14 PM Central: "don't arbetrarly split at 800 lines"). *Because:* unit `atom: Legal Hold, converted` (batch 4, 2 of 5).

## Migration notes

- **2026-09-15 — Capability requirement 1, moved from Operation.** What the deployment supplies, which is what the family means. The rule stood under `Operation` — one action's rules — while naming no action, because this spec was migrated before the standard family had a home in an atom; the five atoms migrated a day later put the same obligation here. The words are the words the rule carried (council read 76).

## Deleted rules

The spec's tombstones, moved here from the page on 2026-11-13 because the spec is done (GRACE-lang Hard invariant 25 and Hard invariant 27, since v0.71): each `Deleted:` line byte for byte and in the page's order, under the heading it stood under there. A tombstone carries no obligation, and each still reserves its label: no rule of [Legal Hold](./legal-hold.idd) may carry it again.

### Structure › Identity model

```
Deleted: Identity 6. Execution Contract Logic confinement 10 owns it.
```

### Structure › State

```
Deleted: State 1. Invariant 2.1 owns it.
Deleted: State 6. Invariant 3.2 owns the absent re-activation.
Deleted: State 7. Invariant 8.1 owns it.
Deleted: State 9. Non-goal 9 owns the case lifecycle.
```

### Structure › Capability requirement

```
Deleted: Capability requirement 2. Execution Contract Logic confinement 7 owns it.
Deleted: Capability requirement 3. Execution Contract Logic confinement 7 owns it.
Deleted: Clock semantics 1. Execution Contract Logic confinement 7 owns it.
Deleted: Clock semantics 2. Execution Contract Logic confinement 7 owns it.
Deleted: Clock semantics 3. Non-goal 17 owns it.
```

### Structure › Operations

```
Deleted: Operation 9. Execution Contract Logic confinement 12 owns it.
Deleted: Operation 18a. Execution Contract Logic confinement 12 owns it.
Deleted: Operation 20. Invariant 4.1 owns it.
Deleted: Operation 22. Execution Contract Database 3 owns it.
Deleted: Operation 32. Execution Contract Query 3 and Operation 23 own it.
Deleted: Operation 33. Execution Contract Query 3 and Operation 23 own it.
Deleted: Operation 35. Capability requirement 1 owns it.
Deleted: Operation 36. Execution Contract Logic confinement 3 owns it.
Deleted: Operation 37. Execution Contract Logic confinement 3 owns it.
Deleted: Operation 40. Operation 8 and Operation 10 own it.
Deleted: Operation 41. Operation 17 and Operation 18 own it.
Deleted: Operation 42. Execution Contract Refusal 1 owns it.
```

### Structure › Invariants › Invariant 8 — Hold record durability

```
  Deleted: Invariant 8.3. Execution Contract Database 1 owns it.
```

### Generation acceptance › Conformance checks

```
Deleted: Check 7.1. Execution Contract Conformance 9 owns it.
```

### Generation acceptance › External checks

```
Deleted: External check 5. Execution Contract Conformance 9 owns it.
```

### Non-goals

```
Deleted: Non-goal 16. Execution Contract Database 4 owns it.
```

### Edge cases › Concurrency

```
Deleted: Concurrency 1. Execution Contract Database 2 owns it.
Deleted: Concurrency 2. Execution Contract Database 2 owns it.
```

### Edge cases › Back-dating a placement or a release

```
Deleted: Backdating 1. Operation 10 owns it.
Deleted: Backdating 2. Operation 8 owns it.
```

### Edge cases › The aggregate question

```
Deleted: Aggregate 3. Instance 7 owns it.
```

### Composition notes

```
Deleted: Composition note 1. Execution Contract Conformance 9 owns it.
```

## Gate history

Each round's `last gate:` entry as the Ledger held it until 2026-11-30, newest first. The Ledger now names the last round and its count, with each foundational finding on its own line (unit `library: retired labels in every Ledger, one form of last gate`).

- 2026-11-28 — Final Critique 17, a delta round (diff base d0498ffd, 3 labels: Term held at an instant, Check 4.2, Check 4.3, the reach of Final Critique 16's cure), one reader (Linus opencode/beam-free; GRID and EOS not run; the Claude reader off), frozen at 0bfa7bf9 — foundational count 0 after the blind second triage, clean, one sample (Linus rated one finding foundational, that the hold's committed version is unpinned from the record's, so an auditor reading a record at commit 15 and its hold at commit 25 answers differently from one reading the hold at commit 15; the blind second triage, one cold reader on Opus 5.5, refuted it, Kind D: the atom keeps no record and reads none (State 8, Aggregate 2, Non-goal 3), so the only read is a read of holds, and Execution Contract Read 6 answers every page of a read at one commit, each hold as it stood at that commit (Database 5), so a build answering a commit-15 read from the commit-25 version breaks Read 6 and is no conforming build; his two auditors made two reads at two commits, each answer correct for its commit, and his cure restates Read 6 and its Check 4.3 old text did not match the page; the checker's four lines placed false hits, as Final Critique 16 placed them; one rhetorical finding the blind triage found, the HHS and HIPAA acronyms in a heading before their gloss, cured by a heading that names neither)
- 2026-11-28 — Final Critique 16, a delta round (diff base 3fc69a3b, 1 label: Check 4.3), one reader (Linus opencode/beam-free; GRID and EOS not run; the Claude reader off), frozen at d0498ffd — foundational count 1, cured, not clean, no sample; Linus found Check 4.3 read "a read answered from" where Check 4.2 reads "the read", so any read's committed version could oblige an auditor's reading; cured to bind the auditor's own read to the same committed version, and the Term held at an instant says the auditor's read; the checker's four hits are false hits (Invariant 4.3 stands in a Deleted line; UTC, OCR and FDA are each glossed where first used)
- 2026-11-27 — Final Critique 15, a delta round (diff base 5cfcc040, 3 labels: Non-goal 17, Check 4.2, External check 6), one reader (Linus opencode-go/beam-free; GRID and EOS not run; the Claude reader off), frozen at 3fc69a3b — foundational count 1 after the blind second triage, cured, not clean, no sample; Linus counted 0 and pressed three questions that held (Check 4.2 against Non-goal 17: the reconstruction compares stored claimed instants inside a committed version and the weight of a back-dated one is External check 6's; "May be released or read" against preservation: releasing is what ends the obligation, Operation 14 and 19, Composition note 4 owns who may; deleting Invariant 4.3 into Check 4.2: Standard label 14); the blind second triage (one cold Opus 5.5 subagent, given the test paragraph alone) found one foundational report no pass raised: Check 4.2 reads "MUST read a record as held at an instant ONLY IF a hold over the record is held at the instant", a necessary condition only, so one build reads a record held whenever any hold over it is held at the instant and another only when every hold is, and a third never, the three alike conforming, and Invariant 4.3's text had moved into the check unchanged; cured by Check 4.3, the converse (IF a hold over the record is held at the instant THEN the auditor MUST read the record as held), and the tombstone of Invariant 4.3 now names both checks; the status falls to doing until the delta round reads the cure; the two refining remarks refuted (External check 6's weight is the deployment's, Backdating 3 and 4; who may read is no gate of the atom) and the rhetorical one placed (Non-goal 17's "on a hold"); the checker's ISO line cured in the Source section (the acronym is glossed in parentheses at its first use) and its other four lines placed false hits
- 2026-11-27 — Final Critique 14, a delta round (diff base 77e6708a, 10 labels), one reader (Linus Claude Sonnet 5.5; GRID and EOS not run), frozen at 5cfcc040 — foundational count 0 after the blind second triage, clean, one sample (Linus rated one finding foundational, that Composition note 10 binds the purge's check to "the committed version the check reads" and not to the purge's own commit, so a purge that read version 4 and committed after a hold committed at position 5 could purge a held record; the blind second triage, one cold reader on Opus 5.5, refuted it, Kind A: Composition note 7 puts the check inside the purge's own transaction and Execution Contract Database 2 forbids a write to commit against a state its guards did not see, so that build is no conforming build, and the proposed cure restates Database 2; four refining reports cured: Invariant 4.3 moved to Check 4.2 since a rule of the Invariant family obliges no act (Standard label 14), the [Active] term entry carries no purge obligation, the owners NOTE names the case-management system for Non-goal 9, Non-goal 17 says what the atom does not carry and leaves the deployment's need to Backdating 3, Backdating 4 and External check 6; one refuted on Operation 30, which owns an inverted range; one rhetorical placed; the next round is a delta round on those cures)
- 2026-11-27 — Final Critique 13, a delta round (diff base e5104028, 111 labels), one reader (Linus opencode/beam-free; GRID and EOS not run), frozen at 77e6708a — foundational count 2 after the blind second triage, cured, not clean, no sample (Linus held his three questions and raised two refining lines, both refuted; the blind second triage placed his third question foundational, Kind A: Aggregate 1 read a record held on the hold state alone while Invariant 4.3 asked for a placement instant at or before the instant, so under clock skew the deployment owns a composing pattern could read the record held or purge it, cured by Invariant 4.3 binding the auditor's reconstruction and Composition note 10 deciding the purge check by the hold state in commit order; and found one of its own, Kind A: nothing fixed a record's database instance over its life, so a record moved between instances escapes Instance 7 and 10, cured by Instance 11; its two refining lines, Identity 3 restating Execution Contract Logic confinement 3 and Operations 29, 44 and 45 restating Query 1 and Query 5, are cured by tombstones and Operation 46)
- 2026-11-26 — Final Critique 12, a full round (GRID opencode-go/glm-5.3-flash, EOS opencode-go/minimax-m3, Linus opencode-go/mimo-v2.6-pro; the Claude reader read beside them), frozen at e5104028 — foundational count 3, cured, not clean, no sample
- 2026-11-25 — Final Critique 11, a delta round, one reader (Linus Claude Sonnet 5.5; GRID and EOS not run), frozen at c00e24f8 — foundational count 0 after the blind second triage, clean, one sample (the diff base 35745b6a, the reach of the page's seven labels changed or citing a change since Final Critique 10; Linus rated one finding foundational, that Invariant 4.3's second "an instant" is not bound to its first, so a read at a past instant could answer held; the blind second triage, one cold reader on Opus 5.5, placed it refining, Kind A: the atom answers no "held" (Operation 23 answers holds, State 8 and Aggregate 2 hold no record-level reading), so no two builds differ, and the only reader at a past instant is an auditor; five refining and one rhetorical report placed, one refuted on Backdating 3; cured as refining in the round: Invariant 4.3 now binds the instant by the Term, the Term's closing phrase reads over the stored fields as they stand, Instance 7 compares names with a name, External check 6 reads the weight of a back-dated supplied instant from outside the records, and the OCR heading is spelled out; the next round is a delta round on those cures)
- 2026-11-21 — Final Critique 10, a full round, frozen at 35745b6a — foundational count 0 after the blind second triage, clean, one sample; Grid's one foundational claim (a placement instant equal to now) refuted, since Operation 8 refuses only a future instant, the case table admits one that is not future and a blank one resolves to exactly now (Execution Contract Logic confinement 12), and Linus's five placed refining or refuted (a released hold's storage-failure leaves it active, Place persistence 4; Database 5 binds every deployment and the checks cite Generation acceptance 1); the settle's own refining cures: Operation 10 admits a placement instant at or below now, Instance 7 reads a mismatched answer as deciding nothing, Backdating 4 gives a back-dated release instant its owner, Composition note 1 deleted to Execution Contract Conformance 9, Term held at an instant states its boundary, Non-goal 17's pattern marked forthcoming
- 2026-11-02 — Final Critique 9, a delta round, frozen at d1e9f55 — foundational count 0, clean, no sample
- 2026-10-24 — Final Critique 8, frozen at c39a73f — foundational count 0, clean, one sample
