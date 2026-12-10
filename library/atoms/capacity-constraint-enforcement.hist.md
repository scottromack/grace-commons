---
title: Capacity Constraint Enforcement — history
nav_exclude: true
search_exclude: true
---

# Capacity Constraint Enforcement — history

The dated record of how [Capacity Constraint Enforcement](./capacity-constraint-enforcement.idd) got here, moved out of the spec on 2026-10-20 because a reader does not need it to use the spec today. The spec keeps every section `spec-format.md` requires and its `Deleted:` tombstones; everything smaller is in `git log -- atoms/capacity-constraint-enforcement.md`.

## Decisions

Entries that record a migration rather than a turn the pattern took.

- **2026-09-12 — Rewritten in GRACE lang v0.36; nothing but language changed.** *Chose:* the eight actions as a signature block, the fourteen invariant numbers unchanged, the six acceptance areas opened into `Check 1.1 through 6.1` with three External checks for what the store cannot answer, the arithmetic routed through declared requested total and released total so no rule carries a sum, the three host obligations Invariant 4 rests on given their own families (`Concurrency`, `Crash atomicity`, `Arithmetic`). *Over:* the prose spec. *Because:* the migration plan; nothing cites this atom by label. The open question this atom was picked to answer — whether a domain whose logic *is* arithmetic survives Hard invariant 24 — answers yes: `MUST NOT EXCEED` and `EXCEEDS` carry every comparison directly, and only the two sums needed names.

- **2026-10-20 — The store's guarantees cited, not restated.** *Chose:* the pool store supplied under Execution Contract Store 1 through 4 (Capability requirement 5), and the twelve rules that restated them tombstoned to their owner — Invariant 14.1 and Crash atomicity 1, an action's records committed in one operation, Invariant 1.3 and Invariant 14.2, no partial pool or record on storage-failure, and Invariant 14.3, that commit resting on a host obligation, to Store 1; Crash atomicity 2, 3 and 5, no crash inside a writing action leaving an audit event without its pool change, a pool change without its audit event, or a pool [Declare Pool] did not finish, to Store 1 and Store 3; Crash atomicity 4, a recovered store standing in no violation of Invariant 4.1, to Store 3; Concurrency 2, the arithmetic guard and the write one transition, to Store 1 and Store 2; Concurrency 1, concurrent calls on one pool serialized, and Concurrency 3, a compare-and-set on allocated discharging Concurrency 2, to Store 2; rules 222 to 211. *Over:* the atom restating, for its own store, what every deployment's store guarantees. *Because:* the maintainer ruled 2026-10-12 that the corpus takes a store's specification, never the store, and `execution-contract.md` writes it once as the Store contract. Invariant 4.1 and Invariant 5.1 now rest on the host obligations Capability requirement 5 and Arithmetic 1 name (Invariant 4.4, Invariant 5.3). The bound and its guards stay the atom's own (Invariant 4.1 through 4.3, Operation 13, Operation 22, Operation 32), as do a refused action leaving the pool as the call found it and appending no audit event (Operation 58, Operation 59), the store refusing a colliding pool id (Identity 14), and the records the atom never removes, re-orders or changes (State 7 through 10, State 19, State 20, Invariant 1.1, 1.2, 7.1, 8.1 through 8.3, 9.1 through 9.3, 12.1, 12.2). The audit log is carried on the pool record, ordered by insertion by the atom itself (State 3, State 11), and an auditor replays it forward rather than reading a record as it stood at a past commit (Check 2.1), so the atom cites neither History 1 nor Order 1. What the atom does for its domain is unchanged.

- **2026-10-21 — Which refusal answers is the Execution Contract's.** *Chose:* [Allocate]'s refuses line listing its refusals in the order the page states — not-known, the pool's state (suspended, closed) ahead of over-capacity as Operation 14 held it, state ahead of format as the Rejection paths say, then storage-failure, which answers only at the write — and the order cited from the Execution Contract (Capability requirement 5, Execution Contract Refusal 1); Operation 14 (over-capacity only on an open pool) and Operation 60 (storage-failure behind every precondition), which only stated the order, deleted to Refusal 1; rules 211 to 209. *Over:* the page stating for itself which of an action's refusals answers when several apply. *Because:* the maintainer ruled on 2026-10-21 that the Execution Contract states once that the refusal listed first on an action's refuses line answers. What each action answers on every call is unchanged.

- **2026-10-22 — What the pool records cannot show is read beside them; an input past its bound is refused; format answers before arithmetic.** *Chose:* Check 6.1 deleted to External check 4, the auditor reading which composing patterns a deployment wired in from the deployment's own declaration; Check 5.1 through 5.4 deleted to External check 5, the attribution surface found on every audit event outside the composed erasure mechanism's scrub records; Check 3.2 held to the allocation events the replay reaches, and External check 6 reading the capacity across a purge from the anchor Check 2.3 names; Arithmetic 4 and 5 refusing a capacity and a new capacity past the integer width, and String 4 a reason past the reason cap, each with invalid-request; [Allocate], [Release] and [Adjust Capacity] listing invalid-request ahead of their arithmetic refusal; Non-goal 30 and 31 sending a retried call to Duplicate Prevention; Operation 55 and 56 deleted to Execution Contract Read 1, which Capability requirement 5 now cites. *Over:* conformance checks no pool record could clear once a deployment wired in, scrubbed or purged what the page admits (Composition note 1, Invariant 8.4, Invariant 9.4); inputs every build had to refuse with no refusal named; and arithmetic refusals answering ahead of a malformed input, against the page's own Invalid Request entry. *Because:* Final Critique 9 found each, and the corpus held the cures: the external checks to which eight atoms had moved the wiring declaration and three the composed erasure's checks, and Final Critique 8's own text, which answered an overflow and an over-long reason with invalid-request, answered format before any arithmetic check, read the capacity across a purge from the archival step's boundary snapshot, and gave idempotent allocation under retry to Duplicate Prevention. Smaller fixes rode with it, none changing what a rule means: the Summary, the Regulator audit scenario and the Closing Balance entry check the bound against the capacity the declaration and the adjustments set; the airline and banking examples read as their rules answer; and the Not Open and Not Suspended entries name the one state each answers. What each action does on a well-formed call is unchanged.

- **2026-10-22 — The wiring and a composed scrub are read outside the pool records, as the Execution Contract says.** *Chose:* External check 4, the auditor reading which composing patterns a deployment wired in from the deployment's own declaration, deleted to Execution Contract Conformance 9, and External check 5, the attribution surface read outside the composed erasure mechanism's scrub records, deleted to Execution Contract Database 6, with the tombstones of Check 5.1 through 5.4 and Check 6.1, which named them, now naming the contract and the checks NOTE cut to External check 6; both labels cited on Capability requirement 5; rules 209 to 207. External check 6 is kept as the page's own: the capacity at a purge boundary is read from the anchor the page itself obliges (Check 2.3), not from the purging pattern's records. *Over:* the page stating for itself that the wiring is an external check and that a scrub another specification declares is answered outside the pool records. *Because:* the maintainer ruled on 2026-10-22 that five repeated cures are each stated once, the wiring declaration and the composed erasure among them; this page's ninth Final Critique had made both cures one specification at a time. What each action does and answers is unchanged.

- **2026-11-21 — The eleven open lines of Final Critique 10 are closed.** *Chose:* one party draws the ids (the deployment, where the page said the host and the deployment); the pool records refuse a colliding write (Capability requirement 8, answered storage-failure by Operation 57); the anchor across a purge is Capability requirement 7, not an auditor's check; Check 2.4 and Check 2.5 chain every event and the pool's current record to the replay, and Check 7.1 through 7.3, 8.1 and 8.2 check the adjustment and state-change surfaces; the owners of the seven non-goals named, or stated to be none; sixteen names in the Terms registry each given a Term declaration; Invariant 3.2, 3.3, 10.1 and 11.1 written as where the audit log stands, and Invariant 4.2, 4.3, 5.2, 6.2 and 6.3 deleted to the Operation that owns each answer; the audit-log read named as the deployment's read of the pool records, not an action; a composed scrub may reach the declaring actor reference and the declaration reason; String 12 deleted to Execution Contract Logic confinement 13. *Over:* leaving the lines open until a round decided them, an audit-log read action, a scrub that stops at the audit events, and a normalization rule for fields the atom never compares. *Because:* a pattern done with its open lines in its text is not done (Scott, 2026-11-19), and a rule of the corpus decided each cure (Standard label 14, Logic confinement 3, 13 and 16, Database 6, Check 3.2's own form); the chain checks walk a pool's audit log from the declaration, which Check 3.1 and Check 3.2 do not, and where an event was purged they do not run and the anchor stands in (External check 6).

- **2026-11-22 — Final Critique 12: a scrubbed attribution surface still counts as carried, a stored string takes the seam's form, and the closed-pool invariants say what they meant.** *Chose:* Invariant 8.6 (an attribution surface a composed erasure mechanism scrubbed stands as carried by every rule that obliges a pool or an audit event to carry it, Execution Contract Database 6); String 11 stating the stored form by Execution Contract Input 4 and Term actor reference naming the references the deployment canonicalizes at the seam (Logic confinement 13); Invariant 3.2 and Invariant 3.3 reading "no allocation, no adjustment later in insertion order than a close", the reading the Alloy model already checks, where "closed BEFORE an allocation event" read under GRACE-lang Timing 5 forbade closing a pool that had no allocation yet; Arithmetic 1 deleted to Execution Contract Logic confinement 9; Check 2.1 replaying from the pool's first committed version (Database 5, named in Capability requirement 5), Check 3.3, 3.4 and 7.4 testing the closed-pool invariants and Operation 10 and 11; the reason cap a default a deployment may override (Capability requirement 6, Input 2); the record types Pool, Audit Event and Pool Snapshot declared and every audit field retargeted; two empty headings and a dead NOTE removed. *Over:* Linus's proposal to delete Invariant 3.2 and 3.3, which would have dropped the closed-is-absorbing property the twins buggy-allocate-on-closed and buggy-adjust-on-closed break. *Because:* a build that scrubs a reason to blank breaks Invariant 11.2 beside one that scrubs to a marker; two builds record `" Alice@X "` raw and canonical; and the old closed-pool wording refuses closing a pool no allocation has touched, which Operation 46 admits.

- **2026-11-26 — The atom converted to the bond shape, un-parked by Scott: it offers the pool id and the audit event id, the audit event id read by a new [Read Audit Event], and names no other pattern.** *Chose:* the tree order, every label kept and none renumbered; `Term offer key: key pool id; carried by pools; calls Query` and `Term offer key: key audit event id; carried by audit events; calls Read Audit Event` (Bonds Key 9, 10, 26), both ids declared (Key 18); the event id renamed the audit event id, the record it names (Key 17), the four per-class answer names kept. No action read one audit event by its id ([Query] answers the pool snapshot and not the log), so [Read Audit Event] answers one or not-known (Operation 65 through 68), as Opus chose for Condition Register (ae6d2e48). No need: every actor reference is opaque (Non-goal 12). The nine `MUST compose <pattern>` Non-goals (2, 6, 11, 13, 19, 22, 24, 27 and 31) tombstoned to the Non-goal that says what the atom does not do; the WHY, the owners NOTE, the breakdown, External check 1 through 3, the declaring actor reference entry, one scenario and three standards lines say each job, not a pattern. Labelled rules 176 before, 171 after; 1128 lines before, 1255 after. *Over:* the drafted actor id need, and an audit event as an extension record (it carries an id of its own the deployment draws, Identity 4, and composers record it, Composition note 4). *Because:* unit `atom: Capacity Constraint Enforcement, converted` (Scott 2026-11-26 9:38 AM Central, "un park").

## Migration notes

- **2026-09-15 — Clock dependence 1 and 2, cut out of Clock semantics.** Whether a guard's decision may depend on the clock reading, and under what condition — one question, stated in its own family rather than among the rules about what the clock is and what a transition stamps from it. Both rules keep the words they carried as Clock semantics 4 and 5; only the heading changed.
- **2026-09-15 — Capability requirement 1, moved from Operation.** What the deployment supplies, which is what the family means. The rule stood under `Operation` — one action's rules — while naming no action, because this spec was migrated before the standard family had a home in an atom; the five atoms migrated a day later put the same obligation here. The words are the words the rule carried (council read 76).

## Deleted rules

The spec's tombstones, moved here from the page on 2026-11-13 because the spec is done (GRACE-lang Hard invariant 25 and Hard invariant 27, since v0.71): each `Deleted:` line byte for byte and in the page's order, under the heading it stood under there. A tombstone carries no obligation, and each still reserves its label: no rule of [Capacity Constraint Enforcement](./capacity-constraint-enforcement.idd) may carry it again.

### Structure › Identity model

```
Deleted: Identity 5. Execution Contract Logic confinement 3 owns it.
Deleted: Identity 6. Execution Contract Logic confinement 3 owns it.
```

### Structure › Capability requirement

```
Deleted: Capability requirement 2. Execution Contract Logic confinement 7 owns it.
Deleted: Capability requirement 3. Execution Contract Logic confinement 7 owns it.
Deleted: Capability requirement 4. Execution Contract Logic confinement 7 owns it.
Deleted: Clock semantics 1. Execution Contract Logic confinement 7 owns it.
Deleted: Clock semantics 2. Execution Contract Logic confinement 7 owns it.
Deleted: Clock semantics 3. Capability requirement 1 and Execution Contract Logic confinement 7 own it: the seam supplies now, and the reading's honesty is the deployment's.
Deleted: Clock semantics 4. Clock dependence 1 owns it.
Deleted: Clock semantics 5. Clock dependence 2 owns it.
Deleted: Clock semantics 6. Non-goal 29 owns it.
```

### Structure › Operations

```
Deleted: Operation 14. Execution Contract Refusal 1 owns it.
Deleted: Operation 55. Operation 51 and Execution Contract Read 1 own it.
Deleted: Operation 56. Execution Contract Read 1 owns it.
Deleted: Operation 60. Execution Contract Refusal 1 owns it.
Deleted: Operation 61. Capability requirement 1 owns it.
Deleted: Operation 62. Execution Contract Logic confinement 3 owns it.
Deleted: Operation 63. Execution Contract Logic confinement 3 owns it.
Deleted: Operation 64. Clock dependence 1 owns it.
```

### Structure › Invariants › Invariant 1 — Pool record permanence under this atom's actions

```
  Deleted: Invariant 1.3. Execution Contract Database 1 owns it.
```

### Structure › Invariants › Invariant 4 — Capacity constraint

```
  Deleted: Invariant 4.2. Operation 13 owns it.
  Deleted: Invariant 4.3. Operation 32 owns it.
```

### Structure › Invariants › Invariant 5 — Non-negativity

```
  Deleted: Invariant 5.2. Operation 22 owns it.
```

### Structure › Invariants › Invariant 6 — Capacity non-negativity

```
  Deleted: Invariant 6.2. Operation 7 and Arithmetic 4 own it.
  Deleted: Invariant 6.3. Operation 30 and Arithmetic 5 own it.
```

### Structure › Invariants › Invariant 14 — Action atomicity

```
  Deleted: Invariant 14.1. Execution Contract Database 1 owns it.
  Deleted: Invariant 14.2. Execution Contract Database 1 owns it.
  Deleted: Invariant 14.3. Execution Contract Database 1 owns it: an action's writes commit together or not at all, and the atom names no host obligation left for the commit to rest on.
```

### Generation acceptance › Conformance checks

```
Deleted: Check 2.3. Capability requirement 7 owns it.
Deleted: Check 5.1. Execution Contract Database 6 owns it.
Deleted: Check 5.2. Execution Contract Database 6 owns it.
Deleted: Check 5.3. Execution Contract Database 6 owns it.
Deleted: Check 5.4. Execution Contract Database 6 owns it.
Deleted: Check 6.1. Execution Contract Conformance 9 owns it.
```

### Generation acceptance › Conformance checks › External checks

```
Deleted: External check 4. Execution Contract Conformance 9 owns it.
Deleted: External check 5. Execution Contract Database 6 owns it.
```

### Edge cases › Concurrency

```
Deleted: Concurrency 1. Execution Contract Database 2 owns it.
Deleted: Concurrency 2. Execution Contract Database 1 and Execution Contract Database 2 own it.
Deleted: Concurrency 3. Execution Contract Database 2 owns it: the arithmetic guard and the write are one transaction, and the atom names no rule left for a compare-and-set to discharge.
```

### Edge cases › String policy

```
Deleted: String 3. Execution Contract Input 2 owns it, and Term actor reference cap supplies the default.
Deleted: String 4. String 5 owns it: a reason's maximum length is the reason cap.
Deleted: String 12. Execution Contract Logic confinement 13 owns it, and Identity 10 and Identity 11 own the one comparison the atom makes.
```

### Edge cases › Arithmetic

```
Deleted: Arithmetic 1. Execution Contract Logic confinement 9 owns it: every total the deployment computes is exact.
```

### Edge cases › Crash atomicity

```
Deleted: Crash atomicity 1. Execution Contract Database 1 owns it.
Deleted: Crash atomicity 2. Execution Contract Database 1 and Execution Contract Database 3 own it.
Deleted: Crash atomicity 3. Execution Contract Database 1 and Execution Contract Database 3 own it.
Deleted: Crash atomicity 5. Execution Contract Database 1 and Execution Contract Database 3 own it.
Deleted: Crash atomicity 4. Execution Contract Database 3 owns it.
```

### Composition notes

```
Deleted: Composition note 1. Execution Contract Conformance 9 owns it.
Deleted: Composition note 8. Execution Contract Atom interface 1 owns it.
```

### What it keeps › The pools

```
Deleted: Identity 11. Execution Contract Logic confinement 22 owns it.
```

### What it keeps › The pools

```
Deleted: Identity 2. The journal need owns it: the journal names each audit event by the event id its append answers, and keeps it unchanged and unshared.
Deleted: Identity 4. The journal need owns it: the journal names each audit event by the event id its append answers, and keeps it unchanged and unshared.
Deleted: Identity 8. The journal need owns it: the journal names each audit event by the event id its append answers, and keeps it unchanged and unshared.
Deleted: Identity 16. The journal need owns it: the journal names each audit event by the event id its append answers, and keeps it unchanged and unshared.
Deleted: Identity 17. The journal need owns it: the journal names each audit event by the event id its append answers, and keeps it unchanged and unshared.
Deleted: State 3. The journal need owns it: the audit events stand in the journal, which keeps their order and removes none, not on the pool.
Deleted: State 8. The journal need owns it: the audit events stand in the journal, which keeps their order and removes none, not on the pool.
Deleted: State 9. The journal need owns it: the audit events stand in the journal, which keeps their order and removes none, not on the pool.
Deleted: State 10. The journal need owns it: the audit events stand in the journal, which keeps their order and removes none, not on the pool.
Deleted: State 11. The journal need owns it: the audit events stand in the journal, which keeps their order and removes none, not on the pool.
Deleted: State 12. The journal need owns it: the audit events stand in the journal, which keeps their order and removes none, not on the pool.
Deleted: State 13. The journal need owns it: the audit events stand in the journal, which keeps their order and removes none, not on the pool.
Deleted: State 20. The journal need owns it: an audit event stands in the journal as appended, and the atom has no action over it.
```

### What people do › Read Audit Event

```
Deleted: Operation 65. The journal need owns it: an auditor or an app reads an audit event from the journal by the event id, and the atom offers no read of it.
Deleted: Operation 66. The journal need owns it: an auditor or an app reads an audit event from the journal by the event id, and the atom offers no read of it.
Deleted: Operation 67. The journal need owns it: an auditor or an app reads an audit event from the journal by the event id, and the atom offers no read of it.
Deleted: Operation 68. The journal need owns it: an auditor or an app reads an audit event from the journal by the event id, and the atom offers no read of it.
```

### What is and what should never be (Invariants)

```
Deleted: Invariant 8.1. The journal need owns it: an audit event stands in the journal as appended, and the atom has no action over it.
Deleted: Invariant 8.3. The journal need owns it: an audit event stands in the journal as appended, and the atom has no action over it.
Deleted: Invariant 9.1. The journal need owns it: the journal keeps the audit events, removes and re-orders none under this atom, and owns how long each is kept.
Deleted: Invariant 9.2. The journal need owns it: the journal keeps the audit events, removes and re-orders none under this atom, and owns how long each is kept.
Deleted: Invariant 9.3. The journal need owns it: the journal keeps the audit events, removes and re-orders none under this atom, and owns how long each is kept.
Deleted: Invariant 9.4. The journal need owns it: the journal keeps the audit events, removes and re-orders none under this atom, and owns how long each is kept.
Deleted: Invariant 9.5. The journal need owns it: the journal keeps the audit events, removes and re-orders none under this atom, and owns how long each is kept.
Deleted: Invariant 12.2. The journal need owns it: the journal names each audit event by its event id and changes none.
Deleted: Invariant 13.2. The journal need owns it: the journal names each audit event by an event id no other audit event carries.
Deleted: Invariant 13.3. The journal need owns it: the journal names each audit event by an event id no other audit event carries.
```

## Gate history

Each round's `last gate:` entry as the Ledger held it until 2026-11-30, newest first. The Ledger now names the last round and its count, with each foundational finding on its own line (unit `library: retired labels in every Ledger, one form of last gate`).

- 2026-11-28 — Final Critique 16, a delta round, frozen at c7d696ad — foundational count 0, clean
- 2026-11-28 — Final Critique 16, a delta round (diff base c4e8fc1c, 13 labels, the reach of Final Critique 15's cures and of the grammar sweep's spelling), one reader (Linus opencode-go/beam-free; GRID and EOS not run), frozen at c7d696ad — foundational count 0 after the blind second triage, clean, one sample (Linus's one foundational-rated finding, that a refused write is never recorded so Identity 14's "a colliding write EXISTS" can never hold, was placed rhetorical, Kind D, by both triages: Execution Contract Database 1 and Database 3 speak of the writes an action makes and of a write that did not commit, so the colliding write is the Declare Pool write the database decides, and Identity 13, Invariant 13.1, Operation 57 and Capability requirement 8 carry the refusal; Linus's four refining findings each misread a term the page defines, the closing balance as the request where Term requested total and Term released total are running totals, and Logic confinement 9 as no deployment obligation where it says the deployment computes without loss, and its rhetorical one, Check 2.4's "the allocated", names the declared Term allocated; the blind second triage's own three: two acronyms first used unglossed, I/O and EU, are spelled out (rhetorical, Kind D), and Check 3.2's "no higher than" and the Invariant 14 heading line are the corpus's accepted forms and were left; no model redraw)
- 2026-11-27 — Final Critique 15, a delta round (diff base 809bd644, 101 labels, the reach of the conversion of the audit log to a journal need), one reader (Linus opencode-go/beam-free; GRID and EOS not run), frozen at c4e8fc1c — foundational count 0 after the blind second triage, clean, one sample (Linus's one foundational-rated finding, that Operation 6, Operation 17, Operation 25, Operation 35 and Operation 48 answer an id unconditionally while Operation 57 and Operation 70 answer storage-failure, was placed rhetorical, Kind C, by both triages: Execution Contract Read 4 holds a rule of what an action answers only for a call the action admits, a call whose write fails answers storage-failure, and the proposed ONLY IF cure would restate Read 4 and drop the obligation to answer the id on an admitted call; refining, cured: Capability requirement 5 cites Execution Contract Database 1 through 7, Database 7 routing every call of one instance to one database instance, which Invariant 4.4's resting on Capability requirement 5 depends on; Term colliding write reads a recorded pool, not a live one, which the page never declares; the Not Known entry no longer names purged audit events, which live in the journal; Linus's refining report that capacity and allocated carry no width bound was placed rhetorical, since Term capacity is within the integer width and Invariant 4.1 holds allocated to it; the checker's two hits, Invariant 14 cited with no rule carrying it and SOX first used unglossed, were false as in Final Critique 13 and 14)
- 2026-11-27 — Final Critique 14, a delta round (diff base c3c7c1b0, 14 labels, the reach of Final Critique 13's settle and the sweeps since), one reader (Linus opencode/beam-free; GRID and EOS not run), frozen at 809bd644 — foundational count 0 after the blind second triage, clean, one sample (Linus's one foundational-rated finding, Non-goal 28's owner naming no pattern and no marker, was placed refining, Kind C, and cured in the NOTE with the forthcoming marker spec-format's Non-goals item 8 requires; the checker's arm-row hit stood and took one Every-action table row for the invalid-request answer of Suspend Pool, Resume Pool and Close Pool; no rule changed)
- 2026-11-27 — Final Critique 13, a full round, three readers (GRID opencode-go/glm-5.3-flash, EOS opencode-go/claude-haiku-5-5, Linus opencode-go/mimo-v2.6-pro), frozen at c3c7c1b0 — foundational count 1, not clean, one sample (Invariant 10.1 and 11.1 oblige the audit log to carry an event for every change while Invariant 9.4 lets a composed retention pattern purge one, so an invariant broke in a state the page permits: Invariant 9.5 has a purged event stand as carried, the form Invariant 8.6 gave the scrub; the blank pool id answers not-known by Refusal 1 and 2, and the pool id's and audit event id's missing cap changes no answer, both refuted)
- 2026-11-22 — Final Critique 12, a full round, frozen at 3fb2f381 — foundational count 3 (a scrubbed attribution surface against the rules that oblige a pool or an audit event to carry it; String 11's stored form against the seam's canonical form; Invariant 3.2 and Invariant 3.3 forbidding the close of a pool no allocation or adjustment had touched, which Operation 46 admits), not clean, no sample; GRID's three foundational claims (an id source, a released total, an empty Invariant 14) and EOS's declared-capacity claim were placed refining or false, and their tombstoned labels read as absent were refuted
- 2026-11-04 — Final Critique 11, a delta round, frozen at 5506e77 — foundational count 0, clean, no sample
- 2026-11-03 — Final Critique 10, a full round, frozen at 383178a — foundational count 3, cured, not clean, no sample
- 2026-10-22 — Final Critique 9, the council's first round on the page and the first on its Store-contract rewrite (ec7ffec) and the refusal-order sweep (c2f4e9a), three fresh readers on free models (GRID Nemotron 3 Ultra, EOS MiniMax M3.1 Flash, Linus GLM-5.3 Flash), each handed only the round's reading set, three passes on one text (frozen at 973e2e3); the round rests on three counted passes — foundational count 5 after triage (9 reports: 5 standing; 3 sent down; 1 rejected), Kind A: conformance checks no pool record could clear once a deployment wired in, scrubbed or purged what the page admits, and a capacity past the integer width and a reason past its cap, which every build had to refuse with no refusal named; 12 refining reports, 5 rhetorical reports; not clean; every foundational and refining finding cured in place
- 2026-08-26 — Final Critique 8, fresh reader — clean
