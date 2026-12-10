---
title: Message Preference — history
nav_exclude: true
search_exclude: true
---

# Message Preference — history

The dated record of how [Message Preference](./notification-preference.idd) got here, moved out of the spec on 2026-10-20 because a reader does not need it to use the spec today. The spec keeps every section `spec-format.md` requires and its `Deleted:` tombstones; everything smaller is in `git log -- atoms/message-preference.md`.

## Decisions

Entries that record a migration rather than a turn the pattern took.

- **2026-12-10 — Renamed from Message Preference to Notification Preference (Scott, 2026-12-09 9:12 AM Central: "we will go with the Broader of the 2 Notification").** *Chose:* the name Notification Preference, singular as every atom is named for one of its records, so notification means one thing across the library: the page, its history, its 27 model files (the Alloy module and TLA+ MODULE lines with them), its coverage matrix and its harness ledger rows move to the stem notification-preference; every heading and Term takes the plain name, every label kept, the record keeping its name, preference record. Where the page said "message" for what one Notification delivers it says notification. *Over:* keeping Message Preference beside an atom named Notification. *Because:* "message" connotes a message board or a chat, and the feature an app builds from Subscription, Notification Preference and Notification is what people call notifications; the old addresses redirect through _data/moves.json.
- **2026-09-12 — Rewritten in GRACE lang v0.35; nothing but language changed.** *Chose:* labelled rules in fenced blocks, the five actions as a signature block, the ten invariant numbers unchanged and Timestamp ordering kept outside them as its own label family, the six acceptance checks renumbered only into `Check N.k`, the case space kept beside the rules as a table, Non-goals and Edge cases split into two sections. *Over:* the prose spec. *Because:* the migration plan; nothing in the corpus cites this atom by label, so the rewrite is free of frozen-number risk.

- **2026-10-20 — The store's guarantees cited, not restated.** *Chose:* the preference store supplied under Execution Contract Store 1 through 4 (Capability requirement 6), and the sixteen rules that restated them tombstoned to their owner — Operation 15 and Invariant 4.1, the new record and the supersession committed in one operation, and Invariant 4.2 and Concurrency 3, no reader observing two records in effect for one principal or a torn record, to Store 1; Invariant 4.3 and 4.4, a refused supersession leaving the prior record in effect and recording no new one, Operation 30, a refused write leaving the store as the call found it, and Supersession atomicity 4 through 7, no crash inside [Set], [Suspend] or [Delete] leaving part of its writes, to Store 1 and Store 3; Supersession atomicity 8, a recovered store standing in no violation of Invariant 3.1, to Store 3; Supersession atomicity 1, the currency check and the supersession write one transition, to Store 1 and Store 2; Concurrency 1 and Supersession atomicity 2, the calls on one principal serialized, and Supersession atomicity 3, an isolation level foreclosing two concurrent [Set] calls, to Store 2; rules 211 to 196. *Over:* the atom restating, for its own store, what every deployment's store guarantees. *Because:* the maintainer ruled 2026-10-12 that the corpus takes a store's specification, never the store, and `execution-contract.md` writes it once as the Store contract. At most one record in effect per principal stays the atom's own (Invariant 3.1, Operation 14), as do the instants a supersession and each lifecycle move stamp (State 9 through 12), the recorded timestamps witnessing the serialization order (Concurrency 2), and the records the atom never removes and the count that never falls (State 17, Invariant 9.1 through 9.3). A superseded record stays a record of its own with its own instants, and an auditor reconstructs which record governed from those instants (Check 2.1), so the atom cites neither History 1 nor Order 1. What the atom does for its domain is unchanged.

- **2026-10-21 — The page's records-alone claims read as provable.** *Chose:* *provable* (`glossary.md`: shown by the records alone, never by a system's say-so) where the page wrote *from the database alone*, *from the record alone* or *with no recourse to source code, runbooks or developer narration*: Invariant 10.3, under which an auditor clears Check 5.1 provably, and, by wording alone, the Summary's self-containment claim, the auditability property, the quiet-hours example and the acceptance bar; rules 196 to 196. *Over:* the phrase restated at each site. *Because:* the maintainer ruled 2026-10-21 that *shred*, *grant* and *provable* are declared domain terms, each defined once, in `glossary.md`, and that the specifications say them where their meaning stood; the wording of Invariant 10.3 changed and no obligation did.

- **2026-10-21 — Which refusal answers is the Execution Contract's.** *Chose:* [Set]'s refuses line kept as the page wrote it, already in the page's order — invalid-request, undeclared-channel, then storage-failure, which answers only at the write — and the order cited from the Execution Contract (Capability requirement 6, Execution Contract Refusal 1); Operation 9 (undeclared-channel only once the principal reference and a preference field are supplied), which only stated it, deleted to Refusal 1; rules 196 to 195. *Over:* the page stating for itself which of [Set]'s refusals answers when both apply. *Because:* the maintainer ruled on 2026-10-21 that the Execution Contract states once that the refusal listed first on an action's refuses line answers. What each action answers on every call is unchanged.

- **2026-10-22 — A composed retention may dispose of what the atom never removes, no check asks for what no record carries, and no rule moves a status no call moves.** *Chose:* Invariant 9.2, the count that never falls, deleted to State 17 and Execution Contract Database 4, with Check 1.1 citing Invariant 9.1 alone; Check 6.1 deleted to External check 1, the auditor reading which composing patterns a deployment wired in from the deployment's own declaration, and Check 6.2 to Capability requirement 7, the deployment disclosing the fanout-on-no-record policy; Invariant 2.1 and Invariant 2.2, each read as obliging a status to move, deleted to State 1 and Invariant 2.3. *Over:* a count no lawful disposal may lower beside a non-goal sending lawful disposal to Retention Window; two conformance checks no preference record can answer, under an acceptance an external auditor clears from the stored fields; and two rules that a record left suspended by a principal who never returns breaks. *Because:* Final Critique 9 found all three, and the corpus held each cure: the composed erasure's, made on five atoms; the wiring declaration's, made on nine; and the method's 2026-10-08 rule, under which a rule a lawful state breaks is deleted to a rule that already holds that state. Smaller fixes rode with them: the supersession gap bound, with Temporal property 4, Capability requirement 5 and Check 4.1 and 4.2, deleted to State 11 and State 12, since one injected now stamps both instants of a supersession and the atomicity the bound once checked is Execution Contract Database 1's; Temporal property 5 deleted to Execution Contract Logic confinement 7; Composition note 13 to Channel set evolution 1, the declared channel set's governance the deployment's, as Final Critique 8's text had it; Invariant 5.2 and Invariant 10.3 to Check 5.1; Capability requirement 8, the deployment supplying the declared channel set at the seam; rules 195 to 185. What each action answers and writes on every call is unchanged.

- **2026-10-22 — The wiring and a composed retention's disposal are the Execution Contract's.** *Chose:* External check 1, the auditor reading which composing patterns a deployment wired in from the deployment's own declaration, deleted to Execution Contract Conformance 9, with Check 6.1's tombstone, which named it, now naming the contract and the checks NOTE's sentence restating it removed; State 17 read by Execution Contract Database 6, so the atom removes no preference record and a disposal a composing retention pattern declares is answered by that pattern's records; both labels cited on Capability requirement 6; rules 185 to 184. *Over:* the page stating for itself that the wiring is an external check and that its no-removal rule binds the atom alone. *Because:* the maintainer ruled on 2026-10-22 that five repeated cures are each stated once, the wiring declaration and the composed erasure among them; this page's ninth Final Critique had made both cures one specification at a time. What each action does and answers is unchanged.

- **2026-11-20 — The opaque input has a cap with a default, and the answer arm ok is declared.** *Chose:* the opaque input cap stated with its default, 65,536 bytes where a deployment declares none (the payload cap of Event Log), the deployment declaring its own PER Execution Contract Input 2, a [Set] over it answering invalid-request (Operation 48, the refusal Input 2 names for a call over a cap), and Opaque input bound 2 reading that the atom bounds an opaque input at that cap, where it said the atom bounds none and the deployment owns the bound; the success arm ok of [Suspend] and [Delete] declared as the Member entry Ok, with a marker in Term status. *Over:* settling that an opaque input is uncapped, and naming the arm a deployment disclosure. *Because:* Execution Contract Input 2 says a bound is a default cap and a cap is never left unstated, a deployment never having to supply one; and Scott's direction of 2026-11-19 (group 1 of his ruling of 21:32Z) says a word the grammar resolves to no declaration is declared. The per-principal history read the Summary and the Account-closure example rest on (open line 2026-11-03-b) is a question to Scott, in `## Needs Scott`.

- **2026-11-20 — The atom declares a per-principal history read.** *Chose:* [History For] (`history_for(principal_ref)`), answering every preference record the principal reference carries, a deleted one included, each whole, by set instant earliest first and then by preference id ascending (Operation 50 through 56; the order is Execution Contract Read 5's, which the call names), the answer paged at the deployment's choice as Execution Contract Read 6 allows (Capability requirement 6 now supplies the records PER Read 5 and Read 6); the Summary's and the Account-closure example's promise that the history is queryable now rests on that call; the regulator-audit scenario stays an auditor's read of the database (Check 1.1). *Over:* keeping the history only as records an auditor reads from the database and leaving the access request to the composing pattern, which the Execution Contract's atom interface contract bars from reading an atom's table outside its declared query surface. *Because:* Scott's session decided it for him on 2026-11-20 (rounds/escalations.md, the 12:42Z entry, answering the 09:53Z ask): a promise in the Summary needs a declared call, and Resolve a Person's Data Rights needs a subject-scoped enumeration it cannot otherwise get; the call adds no state and changes no rule that governs [Set], [Suspend], [Delete], [Current For] or [Read]. Its model rows (Operation 50 through 56) are owed, as Operation 48's are.

## Migration notes

- **2026-09-15 — Clock dependence 1 and 2, moved from Operation.** Whether a guard's decision may depend on the clock reading, and under what condition. Both rules stood under `Operation` until council read 75 swept the corpus by rule text rather than by family name; neither word changed.
- **2026-09-15 — Capability requirement 1, moved from Operation.** What the deployment supplies, which is what the family means. The rule stood under `Operation` — one action's rules — while naming no action, because this spec was migrated before the standard family had a home in an atom; the five atoms migrated a day later put the same obligation here. The words are the words the rule carried (council read 76).

- **2026-11-26 — The atom converted into the tree order and bonded: it mints and offers the preference id, its principal reference is the actor id, and no pattern is named.** *Chose:* the bonding converter's draft (grace-council assets/bond.py), judged line by line: the tree order Task, List and Ordering stand in, every label kept and none renumbered (161 before and after); `preference id` declared in declarations.md and offered as `key preference id; carried by preference records`; the principal reference is the actor id, met by the need `key actor id; pairs principal references`, as Session's is; Non-goal 7, 9, 14, 18, 24, 27 and 29 tombstoned to the Non-goal that owns each declined job (24, naming Permissions, is cut though the converter missed it); the owners NOTE, the Source lines and the onboarding example name no pattern, and two Source lines cite the owning Non-goals in place of the tombstones; the invariants the draft placed twice kept once, the Instance rules under their *Database instance model* heading, and Optional before Needs. *Over:* the converter's need `pairs preference records`, since the principal reference is the field that carries the actor id. *Because:* Scott's ruling of 2026-11-25 8:07 PM Central ("NEXT"), the unit `atom: Message Preference, converted`, batch 1, 4 of 5.

## Deleted rules

The spec's tombstones, moved here from the page on 2026-11-13 because the spec is done (GRACE-lang Hard invariant 25 and Hard invariant 27, since v0.71): each `Deleted:` line byte for byte and in the page's order, under the heading it stood under there. A tombstone carries no obligation, and each still reserves its label: no rule of [Message Preference](./notification-preference.idd) may carry it again.

### Structure › Identity model

```
Deleted: Identity 3. Execution Contract Logic confinement 3 owns it.
Deleted: Identity 11. Execution Contract Logic confinement 13 owns it.
```

### Structure › Capability requirement

```
Deleted: Capability requirement 2. Execution Contract Logic confinement 7 owns it.
Deleted: Capability requirement 3. Execution Contract Logic confinement 7 owns it.
Deleted: Capability requirement 4. Execution Contract Logic confinement 7 owns it.
Deleted: Capability requirement 5. State 11 and State 12 own it: one injected now stamps both instants of a supersession.
Deleted: Clock semantics 1. Execution Contract Logic confinement 7 owns it.
Deleted: Clock semantics 2. Execution Contract Logic confinement 7 owns it.
Deleted: Clock semantics 3. Capability requirement 1 and Execution Contract Logic confinement 7 own it: the seam supplies now, and the reading's honesty is the deployment's.
Deleted: Clock semantics 4. Capability requirement 5 owns it.
```

### Structure › Operations

```
Deleted: Operation 6. State 4 owns it: an empty channel preferences map EQUALS blank.
Deleted: Operation 7. State 4 owns it: an empty channel preferences map EQUALS blank.
Deleted: Operation 9. Execution Contract Refusal 1 owns it.
Deleted: Operation 15. Execution Contract Database 1 owns it.
Deleted: Operation 30. Execution Contract Database 1 and Execution Contract Database 3 own it.
Deleted: Operation 39. Capability requirement 1 owns it.
Deleted: Operation 40. Execution Contract Logic confinement 3 owns it.
Deleted: Operation 41. Execution Contract Logic confinement 3 owns it.
Deleted: Operation 42. Clock dependence 1 owns it.
Deleted: Operation 43. Clock dependence 2 owns it.
```

### Structure › Invariants › Invariant 2 — Status monotonicity

```
  Deleted: Invariant 2.1. State 1 owns it.
  Deleted: Invariant 2.2. State 1 and Invariant 2.3 own it.
```

### Structure › Invariants › Invariant 4 — Supersession atomicity

```
  Deleted: Invariant 4.1. Execution Contract Database 1 owns it.
  Deleted: Invariant 4.2. Execution Contract Database 1 owns it.
  Deleted: Invariant 4.3. Execution Contract Database 1 and Execution Contract Database 3 own it.
  Deleted: Invariant 4.4. Execution Contract Database 1 and Execution Contract Database 3 own it.
```

### Structure › Invariants › Invariant 5 — Channel preferences reference declared channels, and the proof is on the record

```
  Deleted: Invariant 5.2. Check 5.1 owns it.
```

### Structure › Invariants › Invariant 6 — Suspension is value-preserving

```
  Deleted: Invariant 6.2. Operation 21 owns it.
```

### Structure › Invariants › Invariant 8 — No id reuse

```
  Deleted: Invariant 8.1. Instance 2 owns it: the rule ranges over one database instance.
```

### Structure › Invariants › Invariant 9 — Record durability over this atom's own surface

```
  Deleted: Invariant 9.2. State 17 and Execution Contract Database 4 own it.
```

### Structure › Invariants › Invariant 10 — Validation-context self-containment

```
  Deleted: Invariant 10.3. Check 5.1 owns it: a conformance check reads the records alone.
```

### Structure › Invariants › Temporal property — Timestamp ordering

```
  Deleted: Temporal property 4. State 11 and State 12 own it: one injected now stamps both instants of a supersession.
  Deleted: Temporal property 5. Execution Contract Logic confinement 7 owns it: the deployment owns the clock's guarantees, the implementation none of them.
```

### Structure › Database instance model

```
Deleted: Instance 1. Execution Contract Database 7 owns it.
```

### Generation acceptance › Conformance checks

```
Deleted: Check 4.1. State 11 and State 12 own it: one injected now stamps both instants of a supersession.
Deleted: Check 4.2. State 11 and State 12 own it: one injected now stamps both instants of a supersession.
Deleted: Check 4.3. Capability requirement 5 owns it; a deployment obligation is not an auditor's check.
Deleted: Check 6.1. Execution Contract Conformance 9 owns it.
Deleted: Check 6.2. Capability requirement 7 owns it; a deployment obligation is not an auditor's check.
```

### Generation acceptance › External checks

```
Deleted: External check 1. Execution Contract Conformance 9 owns it.
```

### Edge cases › Concurrency

```
Deleted: Concurrency 1. Execution Contract Database 2 owns it.
Deleted: Concurrency 3. Execution Contract Database 1 owns it.
```

### Edge cases › Re-creation after deletion

```
Deleted: Re-creation 3. Identity 4 and Instance 2 own it.
```

### Edge cases › Supersession atomicity

```
Deleted: Supersession atomicity 1. Execution Contract Database 1 and Execution Contract Database 2 own it.
Deleted: Supersession atomicity 2. Execution Contract Database 2 owns it.
Deleted: Supersession atomicity 3. Execution Contract Database 2 owns it.
Deleted: Supersession atomicity 4. Execution Contract Database 1 and Execution Contract Database 3 own it.
Deleted: Supersession atomicity 5. Execution Contract Database 1 and Execution Contract Database 3 own it.
Deleted: Supersession atomicity 6. Execution Contract Database 1 and Execution Contract Database 3 own it.
Deleted: Supersession atomicity 7. Execution Contract Database 1 and Execution Contract Database 3 own it.
Deleted: Supersession atomicity 8. Execution Contract Database 3 owns it.
```

### Composition notes

```
Deleted: Composition note 1. Capability requirement 10 owns it.
Deleted: Composition note 13. Channel set evolution 1 owns it: the declared channel set and its change history are the deployment's.
```

## Gate history

Each round's `last gate:` entry as the Ledger held it until 2026-11-30, newest first. The Ledger now names the last round and its count, with each foundational finding on its own line (unit `library: retired labels in every Ledger, one form of last gate`).

- 2026-11-28 — Final Critique 18, a delta round (diff base 9820deb2, 2 labels, the reach of Final Critique 17's Resumption 3 pointer and the key offer's `calls Read`), one reader (Linus opencode/minimax-m3; GRID and EOS not run; the Claude reader off), frozen at b34e69f0 — foundational count 0 after the blind second triage, clean, no sample; Linus's three questions held and its two refining findings were both refuted by both triages: Refining 1 (drop Resumption 3's degenerate condition) would set Resumption 3 against Instance 13 and 15, since Operation 8 and Operation 45 carry the same condition and a degenerate set may not be validated or answered; Refining 2 (name Operation 8 ahead of Operation 45) would reverse Set's refuses line, invalid-request first, which Execution Contract Refusal 1 reads; the checker's three acronym hits false; the blind second triage's own refining find, that Resumption 3 obliges [Set] on "a replayed" key though a [Set] call does not show it is a replay and Operation 8 already reaches every key, cured by stating the operand [Set] sees (every key a call carries, a replayed key included), no obligation added, the label and its two pointers unchanged; its note on the key offer's `calls Read` refuted (Bonds Key 26 names exactly the existence read, and a deleted record is a state Read answers); model redraw: none, the three .als comments cite the label only
- 2026-11-27 — Final Critique 17, a delta round (diff base 82ae4049, 6 labels, the reach of Final Critique 16's degenerate arms), one reader (Linus opencode-go/beam-free; GRID and EOS not run; the Claude reader off), frozen at 9820deb2 — foundational count 0 after the blind second triage, clean, one sample; Linus's one foundational claim, that Resumption 3 names no answer for a replayed channel preferences key that fails validation, was refuted by both triages: Resumption 2 sends the replay through a fresh [Set] call, so Operation 8 answers a key outside the declared set with undeclared-channel and Operation 45 a malformed channel preferences with invalid-request, Execution Contract Read 4 keeps a refused call from writing, and the finder's cure (invalid-request for a failed key) would contradict Operation 8, the case table and the Invalid Request entry; the three notes (Operation 1's "successful call" against Read 4, the degenerate row against Instance 11 and 13 through 16, the single record in effect against Invariant 3.1) refuted, and the checker's three acronym hits false; cured as refining, Resumption 3 now points at Operation 8 and Operation 45 (a pointer, no obligation added); model redraw: none
- 2026-11-27 — Final Critique 16, a delta round (diff base 894be4e7, 148 labels), one reader (Linus opencode-go/beam-free; GRID and EOS not run), frozen at 82ae4049 — foundational count 1 after the blind second triage, cured, not clean, no sample; Linus rated two foundational and pressed two notes; the first triage placed Foundational 1 refined (Instance 14 and 15 already forbid a degenerate [Set] to write or answer) and Foundational 2 refuted, and the blind second triage, one cold reader on Opus 5.5, placed Foundational 1 foundational, Kind A: Operation 3 (answers the preference id) and Operation 14 (stands the prior record in deleted) carried no degenerate arm, so a degenerate [Set] met a rule that required the answer and the write against Instance 15 and Instance 14, and the page's own practice guarded Operation 4, 5, 8, 44, 45 and 48 alone; cured by the same arm on Operation 1, 2, 3, 14 and 16 and, the second triage's own find, on Resumption 3 (Instance 13 forbids a degenerate [Set] to validate a channel preferences key), and the case table's degenerate row lists all of them as standing aside; Foundational 2 (a replay that drops every key meets Operation 5, and no rule says what the composing pattern then does) refuted by both triages: Resumption 2, 3 and 4 and Operation 5 fix the atom's answer, invalid-request with nothing written, and Channel set evolution 4 and Non-goal 16 leave the composing pattern's flow to it; the two notes (Invariant 1.4 for metadata, a map of blank values) rhetorical and refuted, Invariant 1.7 and Term blank deciding them; the checker's three acronym hits false; model redraw: none, the guards add no obligation to Instance 14 and 15, which the .als twin for Instance 14 already checks
- 2026-11-20 — Final Critique 15, a delta round, one reader (Linus nemotron-3.5-super-vl-free), frozen at 894be4e7 — foundational count 0 after the blind second triage, clean, no sample (Linus's three questions held, all refuted by both triages: Operation 52's order against State 11, which stamps the set instant from the injected now, so no caller supplies it and Logic confinement 12 never applies; Non-goal 27 against Defensible Retention's own placement and purge path; Non-goal 25 and Non-goal 26 against Non-goal 27, which forbid the atom and oblige no other pattern; the owners NOTE no longer names Retention Window for Non-goal 26, which that pattern does not own, cured as refining); last gate: 2026-11-20 — Final Critique 14, a delta round, one reader (Linus nemotron-3.5-super-vl-free), frozen at 56955216 — foundational count 0 after the blind second triage, clean, no sample (Linus's three questions held and its one refining finding, that Operation 52 displaces Execution Contract Read 5's default order, refuted: Term set instant makes the set instant the creation instant, so the order is Read 5's own; the page now states that order once, by citing Read 5, in Operation 52, the case row, the term entry and the example)
- 2026-11-20 — Final Critique 13, a delta round, frozen at 15e8c30f — foundational count 0 after the blind second triage, clean, one sample (Linus's one report claimed three foundational, all three placed refuted by both triages: Concurrency 5 against Execution Contract Database 2's first sentence, which keeps a write from committing against a state its guards did not see; Operation 48's degenerate arm against Instance 14 through 16, which forbid [Set] to write; "currently in effect" against Term currently in effect; the degenerate row's list, Check 3.1's Database 8 citation and Check 1.1's declared channels cured as refining)
- 2026-11-20 — Final Critique 12, frozen at afcc3ab3 — foundational count 4 after the first triage (no blind second triage, the count is not zero), cured in the round, not clean, one sample (Linus's two reports, GRID's one and EOS's four: the opaque input cap's unit and scope, the clock's guarantees cited, the timestamps' tie, two [Set] calls for one principal serialized; refining and rhetorical cured with them, one question to Scott)
- 2026-11-04 — Final Critique 11, a delta round, frozen at cef41e2 — foundational count 0, clean, no sample
- 2026-11-03 — Final Critique 10 — foundational count 3, not clean, no sample
