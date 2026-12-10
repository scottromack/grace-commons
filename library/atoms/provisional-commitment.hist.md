---
title: Provisional Commitment — history
nav_exclude: true
search_exclude: true
---

# Provisional Commitment — history

The dated record of how [Provisional Commitment](./provisional-commitment.idd) got here, moved out of the spec on 2026-10-20 because a reader does not need it to use the spec today. The spec keeps every section `spec-format.md` requires and its `Deleted:` tombstones; everything smaller is in `git log -- atoms/provisional-commitment.md`.

## Decisions

Entries that record a round or a migration rather than a turn the pattern took.

- **2026-12-10 — The window length cap has a default.** *Chose:* a cap on the window length of 31,536,000 seconds (365 days) where a deployment declares none, a whole number of seconds that a deployment overrides. *Over:* no upper end where none is declared. *Because:* Execution Contract Input 2 states a bound as a cap with a default value and spec-format's *Defaults, not decisions* writes no knob without one; the number holds every window the page's examples use, and the maintainer may change it (Final Critique 25).
- **2026-06-23 — Expiry stays a stored terminal reached by an explicit expire event; the derived-expiry refactor is withdrawn for this atom.** *Chose:* stored `Expired` with lapse instant, the window-not-elapsed rejection and confirm's window-elapsed guard restored. *Over:* the corpus-wide derive-expiry-at-read-time move applied two days earlier. *Because:* this atom's lapse has a side effect — expire releases the resource, and in a pool-backed composition returns a capacity slot — which Reserve from Pool and Idempotent Reservation call and map; derived expiry is for side-effect-free lapses only.
- **2026-11-20 — The critical section leaves the atom, and Lease owns exclusive standing over a resource for the span of a call.** *Chose:* Capability requirement 3, 4, 18, 19, 28, 31 and 32, Operation 42, the availability read span, the critical section bound and the registry-unavailable refusal removed; Capability requirement 16 keeps the verdict alone; Non-goal 29 and Non-goal 30 name Lease as the owner; the atom keeps its hold lifecycle, Capability requirement 17 and Concurrency 3. *Over:* keeping the rules and curing each finding in place. *Because:* the rules drew a foundational finding in Final Critique 9, 11, 14 and 15, four rounds on one mechanic, and the atom's job is the hold lifecycle; Scott's session decided it on 2026-11-20 (rounds/escalations.md 12:42Z, answering 05:32Z and 07:05Z), for the direction that recurring glue goes to the atom that owns it. What leaves with it: a build composing Lease ends the section at the lease's terminus, an instant, not at the later of the caller's return and the hold write's end; the stronger guarantee is Lease's to state, with its fences, and a deployment that wants the old liveness reads it there.

- **2026-09-13 — The window boundary is declared once, as a term, instead of being restated at four guard sites.** *Chose:* open and lapsed as a two-member window reading, with the boundary instant declared onto the lapsed side. *Over:* repeating `now < expires_at` and `now ≥ expires_at` in each guard, which is how the prose carried it. *Because:* the boundary is one proposition and a spec pays for a proposition once (GRACE-lang Authority 3); four copies are four chances for an edit to move three of them. It also routes the comparison out of the rules, which carry no arithmetic (GRACE-lang Hard invariant 24).

- **2026-09-13 — Invariant 4 and Invariant 9 are tombstoned; Identity owns id stability and id reuse.** *Chose:* Identity 4 and Identity 5 as the single owners. *Over:* keeping the invariants, which restated them. *Because:* Authority 3 — and Identity 5 is the stronger claim, since two commitments never share an id whether or not either has resolved.

- **2026-09-13 — The resource return is the registry's obligation, not the atom's.** *Chose:* Capability requirement 10 and Capability requirement 11. *Over:* an `Operation` obliging the atom to return the resource, which a draft of this migration carried. *Because:* the atom cannot see availability (Non-goal 11) and External check 1's own WHY says so, which made the rule either false or unfalsifiable — a MUST whose subject cannot evaluate it is decoration. The asymmetry was the tell: the negative half (*an admitted confirm MUST NOT return it*) was specifiable and the positive half was not.

- **2026-09-13 — Single-resolution is stated as at-most-one, and the at-least-one half is a non-goal.** *Chose:* `Invariant 2.1` and `Invariant 2.2` alone, with `Non-goal 25` naming the limit and `Capability requirement 12` where a deployment may close it. *Over:* a third rule reading *EXACTLY ONE resolving action MUST commit*. *Because:* its marginal content over the other two was liveness, which an atom that licenses lazy expiry cannot deliver — and the model says the same: `INVARIANT Safety` with no temporal property, and `Inv_SingleResolution` checking only that a written resolution matches the state. The spec claimed *exactly*; the model checked *at most*. GRACE's `MUST` has no temporal scope to tell them apart, which is now a docket row.

- **2026-09-26 — The read surface restored.** *Chose:* `read()` in the signature block, answering every commitment with its stored fields (Operation 38 through 41). *Over:* an atom with no declared read. *Because:* the prose spec declared its read surface in its Outputs section — "the current set of [Held] commitments" and the terminal ones, each with its fields — and the migration dropped it with the section. Restored as the prose had it, not widened. Found beside the same loss in Permissions and Actor Identity, which the cold regeneration of the Attributed Permissions Admin demo surfaced (council read 230).

- **2026-10-20 — The store's guarantees cited, not restated.** *Chose:* the commitment store supplied under Execution Contract Store 1 through 4 (Capability requirement 15), and the nine rules that restated them tombstoned to their owner — Operation 27, a resolving action's state change and recorded instant in one transition, Invariant 10.3, no partial commitment on storage-failure, and Atomic writes 1, 3 and 4, a transition committed whole inside the implementation's transactional boundary and no repair of a dangling one, to Store 1; Atomic writes 2, an uncommitted transition discarded whole, to Store 1 and Store 3; Capability requirement 6, a write acknowledged only once it commits, to Store 3; Concurrency 1, the state check and the state change of a resolving action as one operation, to Store 1 and Store 2; Concurrency 2, the losing resolving action answering not-held from what the winner committed, to Store 2; rules 162 to 154. *Over:* the atom restating, for its own store, what every deployment's store guarantees. *Because:* the maintainer ruled 2026-10-12 that the corpus takes a store's specification, never the store, and `execution-contract.md` writes it once as the Store contract. The registry's critical section over the availability read and the hold write stays the registry's (Capability requirement 3 through 5, Concurrency 3): the registry is the deployment's, outside the atom and its store, and its verdict reaches the transition at the seam, so no Store rule reaches it. A refused action leaving the commitment as the call found it stays the atom's own (Operation 30 through 32), as do the id and properties that never change (Identity 4, Invariant 5.1) and the atom's no-removal rules (State 11, Invariant 10.1, Invariant 10.2). The window reading is taken against the expiry instant each commitment carries, and ordering one commitment's transitions is the composing Event Log's (Non-goal 26), so the atom cites neither History 1 nor Order 1. What the atom does for its domain is unchanged.

- **2026-10-21 — Which refusal answers is the Execution Contract's.** *Chose:* each refuses line kept as the page wrote it, already in the page's order — [Place Hold] invalid-request ahead of resource-unavailable; a resolving action not-known ahead of not-held, and not-held ahead of a window rejection; storage-failure last, answering only at the write — and the order cited from the Execution Contract (Capability requirement 15, Execution Contract Refusal 1); the pairs that only stated it deleted to Refusal 1: Operation 6 (resource-unavailable only once every well-formedness check passes), Operation 16 (not-held only for an id naming a commitment), Operation 20 (a window rejection only on a held commitment) and Operation 29 (storage-failure behind every precondition), with Term well-formedness check, which only Operation 6 read; rules 154 to 150. *Over:* the page stating for itself which of an action's refusals answers when several apply. *Because:* the maintainer ruled on 2026-10-21 that the Execution Contract states once that the refusal listed first on an action's refuses line answers. What each action answers on every call is unchanged.

- **2026-10-21 — A composed retention may purge what the atom never removes; a refusal leaves what it found; a refused re-hold records nothing.** *Chose:* Invariant 10.2 deleted to Invariant 10.1 and Execution Contract Database 4, so the atom never removes a commitment and a composed Retention Window destroys a terminal one only as its own page says (Composition note 5); Check 6.1 and Check 6.2, which cannot tell a purge from a removal from the commitment records alone, moved to External check 7, which reads the Retention Window's purge records beside two reads; Operation 32 deleted to Operation 30, so a refused resolving action leaves the commitment as the call found it, terminal or held, and a call naming no commitment leaves nothing; and Invariant 5.2 deleted to Operation 8, with Term re-hold, which only it read. *Over:* a commitment count that may never fall beside the retention the page sends to Retention Window; a refused resolving action left in held where the not-held refusal answers on a terminal commitment and the not-known refusal on none; and a re-hold obliged to produce a commitment where a refused [Place Hold] records none. *Because:* Final Critique 5 found each a reachable state that breaks a rule of the page or fails one of its checks, and the page's earlier text held each cure: Final Critique 4 kept the record indefinitely from the atom's perspective with retention, archival and purge left to composing patterns, left the commitment in Held only where the store write failed, and made a re-hold a new commitment with a new id. What each action answers on every call is unchanged.

- **2026-10-22 — An admitted call, a composed purge and the wiring are the Execution Contract's.** *Chose:* the four admitted terms (place hold, confirm, release, expire) citing Execution Contract Read 4 for what an action admits, in place of the commit clause this page's fifth Final Critique wrote into each; External check 7, a composing Retention Window's purge records read beside the commitment records, deleted to Execution Contract Database 6, with the tombstones of Check 6.1 and Check 6.2, which named it, now naming the contract; External check 6, the composing patterns read from the deployment's own wiring, deleted to Execution Contract Conformance 9; the three labels cited on Capability requirement 15; rules 146 to 144. *Over:* the page stating for itself which calls its effect rules reach, that a purge another specification declares is answered outside the commitment records, and that the wiring is an external check. *Because:* the maintainer ruled on 2026-10-22 that five repeated cures are each stated once, the admitted effect, the composed erasure and the wiring declaration among them; this page's fifth Final Critique had made the first two cures one specification at a time. What each action does and answers is unchanged.

- **2026-10-29 — The registry's verdict follows the commitment records.** *Chose:* Capability requirement 17 kept, so the registry refuses a resource a held commitment carries; Capability requirement 20, the registry never removing the resource from availability on a refused [Place Hold], so the registry's own record of a hold follows the commit of the hold write, a storage-failure included (closing open line 2026-10-21-b); Capability requirement 18 and Capability requirement 19, the registry bounding its critical section and never releasing it while a hold write in it is in flight, as Lease's holder never releases a grant with a call in flight, with Capability requirement 5, the release on the caller's death, deleted to them, since a registry cannot tell a dead caller from a paused one (Lease Invariant 3) and a paused caller's hold write landing after the release would stand two held commitments on one resource (closing 2026-10-28-a); Term hold write and Term hold write in flight, naming the database write Capability requirement 3's critical section covers, apart from the registry's own record; rules 145 to 147. *Over:* option (b) of the 2026-10-28 09:25Z escalation, availability wholly the registry's own (Non-goal 11, Non-goal 12), with Capability requirement 17 deleted and the Summary's promise rewritten as the registry's; and a declared bound with a fence carried to the database, Lease's shape, which would choose the registry's mechanism for it. *Because:* the maintainer ruled on 2026-10-29 that the registry's verdict follows the commitment records, a held commitment's resource is refused, and the open lines settle the same way, the registry's own record of a hold following the commit; Concurrency 3, Capability requirement 3, 10 and 11 and Reserve from Pool's wiring already read the registry so. Each new rule binds the registry, as Capability requirement 3 through 5 did: the atom still defines no availability and decides no hold-ability (Non-goal 11, Non-goal 12), and what each action does and answers is unchanged.

- **2026-11-02 — The string cap has a default.** *Chose:* the string cap stated as 256 Unicode code points where a deployment declares none, Capability requirement 21 added, citing Execution Contract Input 2. *Over:* a bound the deployment must supply, or silence. *Because:* the maintainer ruled on 2026-11-01 that what the host must bound takes one posture, a corpus default a deployment may override; both string inputs, a resource and a requester, are opaque references, and 256 code points holds an email address (254) with room to spare.
- **2026-11-19 — The registry releases the critical section on the caller's return and not before it.** *Chose:* Capability requirement 28, the registry never releasing the critical section before the caller's return, beside Capability requirement 4 (release on the return) and Capability requirement 19 (not while a hold write is in flight), so the section ends when the caller has returned and no hold write stands, and no other event ends it; Term hold write in flight and the Registry Unavailable entry say who ends it (the database's commit or refusal for a write, the caller's return for a section) and that a write the database never resolves, or a caller that never returns, leaves every later [Place Hold] answering registry-unavailable, the "transient" replaced by what bounds the condition (closing open line 2026-11-05-a). *Over:* a registry that releases after a timeout under a fence, and a hold write bound after which the registry reads the write as refused. *Because:* the 2026-10-29 entry already decided that a registry cannot tell a dead caller from a paused one, and a paused caller's hold write landing after a release stands two held commitments on one resource; the Execution Contract's Database rules carry no fence that refuses such a write, and the label does not stop the database committing it later (Execution Contract Database 3), so a release before the return is no safer than the Capability requirement 5 it replaces; the posture is Lease's holder with a call in flight (Lease Composition note 5c), whose liveness a deployment supplies by resolving the write and returning the call.

- **2026-11-26 — The atom converted to the bond shape, batch 3 of the converter: the id is the commitment id, offered; the atom needs an actor id and a journal, and names no other pattern.** *Chose:* the tree order, every label kept and none renumbered. The minted id's word was a bare "id", and Bonds Key 17 asks the record's word before it, so "id" is "commitment id" in every rule, term, entry, signature and projection (`commitment_id`); "id material", the seam's word, stays. `Term offer key: key commitment id; carried by commitments; calls Read` and `Term need key: key actor id; pairs commitments` (Key 9, 10, 26), the commitment id declared (Key 18). Composition note 3's composing event log becomes the atom's own journal need (`Term need journal: records commitment events`) and Operation 43 appends one record for every admitted call, as Medication Order's Operation 88 does, Storage Failure naming the journal's refusal (Execution Contract Constituent failure 1); commitment events declared. The seven `MUST compose <pattern>` Non-goals (2, 4, 15, 17, 20, 28, 30) tombstoned to the Non-goal that states what the atom does not do; the named Composition notes, External check 2 through 4, Non-goal 26, the owners NOTE, Term composing pattern, the requester entry, a scenario and three sources say each job, not a pattern. Labelled rules 153 before, 146 after; 760 lines before, 800 after. *Over:* splitting by length (Scott, 2026-11-25 11:14 PM Central: "don't arbetrarly split at 800 lines"). *Because:* unit `atom: Provisional Commitment, converted` (batch 3, 2 of 5).

- **2026-11-26 — The registry's unread verdict has an arm, and the reclamation window bounds the lag of a commitment no storage-failure stands for (Final Critique 19: two readers each).** *Chose:* Operation 44 and the [Registry Unavailable] entry, so a [Place Hold] whose host could not read the registry's availability verdict answers registry-unavailable, listed after invalid-request and before resource-unavailable on the refuses line (Execution Contract Constituent failure 2 names the arm, as Retention Window's place under retention carries it); Term reclamation window and External check 5 naming the commitments no [Expire] call answering storage-failure EXISTS for, which is what Capability requirement 12 already bound, and Capability requirement 30 asking the next firing to call [Expire] where it asked to resolve, since a refused write fails the call again and no firing can then resolve it. *Over:* doubling the reclamation sum (GRID, EOS), which a second refused write breaks again, and deleting Capability requirement 12's condition (EOS). *Because:* the registry-unavailable removed on 2026-11-20 was Operation 42's, the critical section's bound with the section itself; the seam's unread verdict is a different arm that no rule left, and the lease pattern's critical section never read it. What each action answers on a read registry and a clean path is unchanged.

## Migration notes

- **2026-09-13 — Invariant 8, titled for the two instants it floors.** The family floors the two *resolution* instants and not lapse instant, whose floor is the stronger one Invariant 7.2 already carries — an expiry may not precede expiry instant, which by Invariant 6.1 exceeds placement instant. The family was titled *Transition instants* in a draft of the migration, which promised a floor on all three and delivered two (council read 38).
- **2026-09-13 — String 1 through 6, added in the migration.** The family was missing from a draft of the migration, and its absence was invisible rather than benign: Operation 1 and Operation 2 test caller-supplied strings against blank, so without String 5 and String 6 a whitespace-only resource had no declared reading at all and two implementations could disagree about whether it is a hold (council read 38). The reading of blank is shared, which is why the grammar owns it since GRACE-lang v0.52 rather than eleven specs repeating it word for word.

## Deleted rules

The spec's tombstones, moved here from the page on 2026-11-13 because the spec is done (GRACE-lang Hard invariant 25 and Hard invariant 27, since v0.71): each `Deleted:` line byte for byte and in the page's order, under the heading it stood under there. A tombstone carries no obligation, and each still reserves its label: no rule of [Provisional Commitment](./provisional-commitment.idd) may carry it again.

### Structure › Identity model

```
Deleted: Identity 3. Execution Contract Logic confinement 3 owns it.
Deleted: Identity 8. String 1 owns it: every reference is a string input, compared byte for byte.
Deleted: Identity 9. String 3 owns it: every reference is a string input, never normalized by the atom.
Deleted: Identity 13. Execution Contract Database 7 owns it.
```

### Structure › Capability requirement

```
Deleted: Capability requirement 3. Non-goal 30 owns it.
Deleted: Capability requirement 4. Non-goal 30 owns it.
Deleted: Capability requirement 5. Non-goal 30 owns it.
Deleted: Capability requirement 6. Execution Contract Database 3 owns it.
Deleted: Capability requirement 9. Execution Contract Logic confinement 13 owns it.
Deleted: Capability requirement 13. Execution Contract Logic confinement 7 owns it.
Deleted: Capability requirement 14. Execution Contract Logic confinement 7 owns it.
Deleted: Capability requirement 18. Non-goal 30 owns it.
Deleted: Capability requirement 19. Non-goal 30 owns it.
Deleted: Capability requirement 28. Non-goal 30 owns it.
Deleted: Capability requirement 31. Non-goal 30 owns it.
Deleted: Capability requirement 32. Non-goal 30 owns it.
Deleted: Clock semantics 4. Execution Contract Logic confinement 7 owns it.
Deleted: Clock semantics 1. Execution Contract Logic confinement 3 owns it.
Deleted: Clock semantics 2. Execution Contract Logic confinement 3 owns it.
Deleted: Clock semantics 3. Execution Contract Logic confinement 3 owns it.
Deleted: Clock semantics 5. Execution Contract Logic confinement 7 owns it.
Deleted: Clock semantics 6. Non-goal 26 owns it.
```

### Structure › Operations

```
Deleted: Operation 6. Execution Contract Refusal 1 owns it.
Deleted: Operation 16. Execution Contract Refusal 1 owns it.
Deleted: Operation 20. Execution Contract Refusal 1 owns it.
Deleted: Operation 27. Execution Contract Database 1 owns it.
Deleted: Operation 28. Execution Contract Read 4 owns it.
Deleted: Operation 29. Execution Contract Refusal 1 owns it.
Deleted: Operation 32. Operation 30 owns it.
Deleted: Operation 36. Execution Contract Logic confinement 3 owns it.
Deleted: Operation 37. Execution Contract Logic confinement 3 owns it.
Deleted: Operation 42. Non-goal 30 owns it.
```

### Structure › Invariants › Invariant 3 — Terminal absorption

```
  Deleted: Invariant 4. Identity 4 owns id stability.
```

### Structure › Invariants › Invariant 5 — Property immutability

```
  Deleted: Invariant 5.2. Operation 8 owns it.
```

### Structure › Invariants › Invariant 8 — Resolution instants follow placement

```
  Deleted: Invariant 9. Identity 5 owns id reuse for every id, resolved or not.
```

### Structure › Invariants › Invariant 10 — Commitment record durability

```
  Deleted: Invariant 10.2. Invariant 10.1 and Execution Contract Database 4 own it.
  Deleted: Invariant 10.3. Execution Contract Database 1 owns it.
```

### Generation acceptance › Conformance checks

```
Deleted: Check 6.1. Execution Contract Database 6 owns it.
Deleted: Check 6.2. Execution Contract Database 6 owns it.
```

### Generation acceptance › External checks

```
Deleted: External check 6. Execution Contract Conformance 9 owns it.
Deleted: External check 7. Execution Contract Database 6 owns it.
```

### Edge cases › Atomic writes

```
Deleted: Atomic writes 1. Execution Contract Database 1 owns it.
Deleted: Atomic writes 2. Execution Contract Database 1 and Execution Contract Database 3 own it.
Deleted: Atomic writes 3. Execution Contract Database 1 owns it.
Deleted: Atomic writes 4. Execution Contract Database 1 owns it.
```

### Edge cases › Concurrency

```
Deleted: Concurrency 1. Execution Contract Database 1 and Execution Contract Database 2 own it.
Deleted: Concurrency 2. Execution Contract Database 2 owns it.
```

### While something is so › String policy

```
Deleted: String 5. GRACE-lang Term blank owns it: a value carrying only white space is blank.
Deleted: String 6. GRACE-lang Term blank owns it: an absent value is blank.
```

## Gate history

Each round's `last gate:` entry as the Ledger held it until 2026-11-30, newest first. The Ledger now names the last round and its count, with each foundational finding on its own line (unit `library: retired labels in every Ledger, one form of last gate`).

- 2026-12-10 — Final Critique 27, a full round, frozen at a37f052d — foundational count 1, not clean
  - foundational: 2026-12-10 — Final Critique 27 — no rule said which state the availability verdict is read against, so two [Place Hold] calls racing on one resource could both be admitted and Concurrency 3 had no loser; Capability requirement 34 now has the deployment supply the verdict of the state the hold write commits against
- 2026-12-10 — Final Critique 26, a delta round, frozen at 44c2f585 — foundational count 1, not clean
  - foundational: 2026-12-10 — Final Critique 26 — Term now neither spent the clock allowance nor said the atom spends none, though a confirm, a release and an expire compare their own reading with the expiry instant a place hold stamped, so one build could spend the Execution Contract's 1-second default and another none; Term now says the atom spends none and names Operation 17, Operation 18 and Operation 19
- 2026-12-10 — Final Critique 25, a delta round, frozen at 0588e285 — foundational count 2, not clean
- 2026-12-09 — Final Critique 24, a delta round, frozen at b3bdc70d — foundational count 1, not clean
- 2026-11-28 — Final Critique 23, a delta round, frozen at 19a33fb5 — foundational count 0, clean
- 2026-11-28 — Final Critique 23, a delta round (diff base c324a7e6, 3 labels, the reach of Final Critique 22's cures, Operation 45 and Operation 46 with the External check 2 citation, and the Non-goal 4 tombstone's change), one reader (Linus opencode/beam-free; GRID and EOS not run; the Claude reader off), frozen at 19a33fb5 — foundational count 0 after the blind second triage, clean, one sample (Linus rated two findings foundational and both triages placed each below it: the Breach investigation example's ordering sentence is refining, since the example licenses no build that orders from placement instants and says itself that ordering within the window needs the commitment events, and only External check 2 stood beside it where Non-goal 26 gives the ordering of two racing transitions of two commitments, which the example now cites; the event append's ownership is refuted, since Execution Contract Database 1 commits every write an admitted action makes together or not at all, the events record being one of them (Operation 43), and the Storage Failure entry answers the journal's refused append with no commitment recorded or the commitment still held, which the delta set did not carry; his refining reports on the instants an events record carries and on its missing actor and from-state placed no defect, Operation 45 and Operation 46 carry the instants the call recorded, and Non-goal 16 leaves the actor to the app's permission; the checker's two hits are false (Read's `answers every commitment`; the numeral in Basel III); one refining cure, the example's citation of Non-goal 26)
- 2026-11-28 — Final Critique 22, a delta round (diff base 23b75b78, 3 labels, the reach of the grammar sweep on Operation 43 and External check 5, and the String 5 and String 6 tombstones since), one reader (Linus opencode/minimax-m3 on Zen; GRID and EOS not run), frozen at c324a7e6 — foundational count 1 after the first triage, cured, not clean, no sample: Linus rated one finding foundational, three refining and one rhetorical. The first triage refuted his foundational, a journal call that does not append (the Storage Failure entry answers the journal's refused append storage-failure with no commitment recorded or the commitment still held, Execution Contract Database 1, and bonds.md's Journal need fields land a failure the Execution Contract answers as the Execution Contract says), and placed his third refining item foundational, Kind A, cause coverage: Operation 43 obliges one commitment events record per admitted call and says nothing of what it carries, while the page claims the journal holds the transition history and the evidence an attestation requires (External check 2, the PCI and Sarbanes-Oxley lines), so a build appending the commitment id alone obeys every rule and a reader of its journal cannot order a transition (Medication Order's hold and reinstate records, Party Identity's party events records and State Machine's instantiate record state their content the same way); cured by Operation 45 (a place hold's record carries the commitment id, the state the call set, the placement instant and the expiry instant) and Operation 46 (a confirm's, release's and expire's record carries the commitment id, the state the call set and the instant the call recorded), cited beside Operation 43 in External check 2, the Non-goal 4 tombstone and the PCI and Sarbanes-Oxley lines. His other two refining items are refuted (External check 5's filter reads the deployment's own [Expire] calls and their answers, as Capability requirement 12 and Capability requirement 30 do, and the journal is not its evidence; `Capability requirement 8, Capability requirement 12` are two labels, not a run, so a range under Hard invariant 29 would add 9 through 11) and his rhetorical item (the reclamation window twice in External check 5) stands as the parser-readable form; the checker's two hits are false (Read's `answers every commitment`; the numeral in Basel III); no blind second triage, the count is not zero
- 2026-11-27 — Final Critique 21, a delta round, one reader (Linus opencode/beam-free; GRID and EOS not run), frozen at 23b75b78 — foundational count 0 after the blind second triage, clean, one sample (the diff base 4d017e95, the reach of the grammar batch on the page, 6 labels; Linus reported 1 foundational, String 1 against String 5 on a whitespace-only input, refuted on Term reference, which says every reference is canonicalized at the seam before it is compared or recorded (Execution Contract Logic confinement 13), and on GRACE-lang Term blank, which makes blank a predicate, with every blank resource or requester refused (Operation 1, Operation 2) and a blank commitment id meeting not-known (Execution Contract Refusal 2), so no blank input reaches a comparison; its four refining items refuted by Operation 15 (a second confirm answers not-held), Invariant 3.1, Term reference and Execution Contract Input 2, and its rhetorical item by Term commitment; the blind second triage, one cold Opus 5.5 subagent run on the frozen page, placed all six refuted, and the checker's two hits are false (Read's `answers every commitment`; the numeral in Basel III); no cure)
- 2026-11-27 — Final Critique 20, a delta round, one reader (Linus opencode/beam-free; GRID and EOS not run), frozen at 4d017e95 — foundational count 0 after the blind second triage, clean, one sample (the diff base bad327c5, the reach of Final Critique 19's cures and the later site commits on the page, 67 labels; Linus reported two foundational claims and the first triage and the blind second triage, one cold reader on Opus 5.5, placed both refuted on their premises: the terms Linus found undeclared, reclamation sum and reclamation lag, are declared on the page, which the delta set did not carry (Term reclamation lag, Term reclamation sum), and Capability requirement 30 obliges one call at the next firing, not every later one, on a commitment that reads lapsed, which only a held commitment does (Term lapsed, Term window reading), so a commitment an admitted expire has stood in expired owes none; no cure to a rule of the page)
- 2026-11-26 — Final Critique 19, a full round, three readers (GRID opencode-go/glm-5.3-flash, EOS opencode-go/minimax-m3, Linus opencode-go/mimo-v2.6-pro), frozen at bad327c5 — foundational count 2 after the first triage, not clean, three samples (no blind second triage: it is owed at a count of zero); the reclamation window bounded the lag of every lapsed commitment while Capability requirement 12 and 30 let a lapsed commitment an [Expire] call answered storage-failure for outlast it (Term reclamation window and External check 5 now name the commitments no storage-failure stands for, and Capability requirement 30 asks the next firing to call [Expire], which a refused write can fail again), and the registry's verdict had no arm where the host cannot read the registry (Operation 44, registry-unavailable); three foundational claims placed refuted or refining: two [Place Hold] calls racing on one resource (Non-goal 29 gives the critical section to the lease pattern, Scott's ruling of 2026-11-20), the atom's own sweep (Execution Contract Scheduled leg 1 gives a scheduled leg's cadence to the specification, and no wait on a call the atom does not own is in the page) and Check 5.1 and 7.1 against the erasure scenario (Execution Contract Database 6, now cited in both checks and the scenario); nine refining findings cured
- 2026-11-25 — Final Critique 18, a delta round, one reader (Linus opencode-go/beam-free; GRID and EOS not run), frozen at 2a39051c — foundational count 0 after the blind second triage, clean, one sample (the diff base 66dc7f3c, the reach of the Execution Contract's app model cb98fa3c on the page, 1 label, Capability requirement 15, the page's own text unchanged; Linus reported no foundational finding and pressed three questions, that Capability requirement 15's citation of Conformance 9 could let two builds treat the wiring declaration as required or optional, that Storage Failure's "remains [Held]" could leave a commitment in another state, and that "Definitive" could forbid a retry; the blind second triage, one cold reader on Opus 5.5, held all three and refuted both of Linus's refining wording changes, on Conformance 9 (which binds every deployment and which a relying page cites by its label, as eight other atoms do), on Operation 14, Operation 15, Operation 31 and Refusal 1 (a failed write is reached only from held, and place hold's first arm records nothing), and on Error model 1 and Read 4 (a retry is a new call); no cure to a rule of the page)
- 2026-11-20 — Final Critique 17, a delta round, one reader (Linus nemotron-3.5-super-vl-free), frozen at 66dc7f3c — foundational count 0 after the blind second triage, clean, one sample
- 2026-11-20 — Final Critique 16, a delta round, one reader (Linus minimax-m3), frozen at 02a1f4a6 — foundational count 0 after the blind second triage, clean, one sample
- 2026-11-20 — Final Critique 15, a delta round, frozen at a579d088 — foundational count 1 after the blind second triage, cured by the settle, not clean, no sample
- 2026-11-20 — Final Critique 14, frozen at 28ae7e6e — foundational count 3, cured by the settle, not clean, no sample
- 2026-11-05 — Final Critique 13, a delta round, frozen at 8adbf07 — foundational count 0, clean, one sample
- 2026-11-05 — Final Critique 12 — foundational count 3, not clean, no sample
