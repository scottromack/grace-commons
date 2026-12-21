---
title: Capability — history
nav_exclude: true
search_exclude: true
---

# Capability — history

The dated record of how [Capability](./capability.idd) got here, moved out of the spec on 2026-10-20 because a reader does not need it to use the spec today. The spec keeps every section `spec-format.md` requires and its `Deleted:` tombstones; everything smaller is in `git log -- atoms/capability.md`.

## Decisions

Entries that record a migration rather than a turn the pattern took.

- **2026-09-12 — Rewritten in GRACE lang v0.35; nothing but language changed.** *Chose:* labelled rules in fenced blocks, the four actions as a signature block, the thirteen invariant numbers and the six acceptance checks unchanged, the derived lapse routed through a declared lapsed and revocable so no rule carries the comparison, the arithmetic in `allocated_at + ttl` moved into a declared expiry deadline (Hard invariant 24), the two things the store cannot clear promoted from prose caveats to `External check 1 through 2`, the two Alloy-confirmed entailments kept as prose beneath the invariants rather than given numbers they never had, Non-goals and Edge cases split into two sections. *Over:* the prose spec. *Because:* the migration plan; nothing in the corpus cites this atom by label, so the rewrite is free of frozen-number risk. The rewrite surfaced one cross-atom fork it does not resolve: a lapsed capability answers [Already Terminal] to [Revoke] while a lapsed [Session](./session.idd) accepts one, same mechanic and opposite rulings, neither declaring the other — docketed rather than reconciled, because reconciling it is logic.

- **2026-10-20 — The store's guarantees cited, not restated.** *Chose:* the capability store supplied under Execution Contract Store 1 through 4 (Capability requirement 5), and the thirteen rules that restated them, or stood in for them, tombstoned to their owner — Operation 34 and Invariant 4.1, [Redeem]'s lowering and exhausting move committed in one operation, Operation 45, [Revoke]'s status move and its three revocation fields committed in one operation, Invariant 4.7, no partial write standing as an observable capability, and Invariant 11.3, no partial capability left by a storage-failure, to Store 1; Invariant 4.5, an uncommitted crash leaving the capability as the call found it, to Store 1 and Store 3; Invariant 4.6, a committed crash leaving the lowering standing, and Operation 49, a write the store refused leaving the store as the call found it, to Store 3; Concurrency 1, writes on one capability token serialized, Invariant 4.2 and 4.3, two concurrent redeems at one remaining redemption answering redeemed once and the later one exhausted, and Concurrency 3, a compare-and-set as a way to discharge Concurrency 2, to Store 2; Concurrency 2, the counter read and the counter write one transition, to Store 1 and Store 2; rules 208 to 196. *Over:* the atom restating, for its own store, what every deployment's store guarantees. *Because:* the maintainer ruled 2026-10-12 that the corpus takes a store's specification, never the store, and `execution-contract.md` writes it once as the Store contract. The redemption bound stays the atom's own (Invariant 4.4), as do a refused [Redeem] lowering nothing (Operation 31), the store refusing a reused capability token (Identity 11, Invariant 12.2) and the atom's no-removal rules (State 13, Invariant 11.1 and 11.2); Check 2.4 now names Operation 32, the exhausting move whose effect it reads. The atom keeps no history of a capability's fields (External check 3 sends it to the composing Audit Trail) and orders nothing by commit, so it cites neither History 1 nor Order 1. What the atom does for its domain is unchanged.

- **2026-10-21 — Which refusal answers is the Execution Contract's.** *Chose:* [Revoke]'s refuses line listing its refusals in the order the revoke refusal order gave them — not-known, already-terminal, invalid-request, then storage-failure, which answers only at the write — and the order cited from the Execution Contract (Capability requirement 5, Execution Contract Refusal 1); Operation 66, which evaluated the revoke refusal order, deleted to Refusal 1, and Term revoke refusal order deleted with it; rules 201 to 200. Operation 65 and Term redeem refusal order stay the page's own: they order the redemption failure [Redeem] answers inside invalid(redemption failure), an answer and no refusal, and Refusal 1 orders only a refuses line. *Over:* the page stating for itself which of [Revoke]'s refusals answers when several apply. *Because:* the maintainer ruled on 2026-10-21 that the Execution Contract states once that the refusal listed first on an action's refuses line answers; this page's sixth Final Critique had made the cure one specification at a time. What each action answers on every call is unchanged.

- **2026-10-21 — A failed read answers as the Execution Contract says.** *Chose:* the failed read cited from the Execution Contract (Capability requirement 5, Execution Contract Read 1 through 3) and the two rules that restated it deleted to it: the atom-wide state-unavailable (Operation 62) to Read 1, and the allocate refusal order (Operation 64), whose rules after the read all answer invalid-request, to Read 1; state-unavailable off [Redeem]'s answers (Operation 19) and the read's condition off [Read]'s (Operation 50), the read off the redeem and revoke refusal orders, Term database read deleted, state-unavailable off every signature, and the failed read off the case table and the redeem example; rules 203 to 201. *Over:* the page stating for itself what every action answers when the capability records cannot be read. *Because:* the maintainer ruled on 2026-10-21 that the Execution Contract states the failed read once; this page's sixth Final Critique had made one of the cures the contract's Read family is written from. What each action answers on an answered read is unchanged, [Redeem]'s storage failure included.

- **2026-10-21 — A failed read and a refused write answer on every action, [Redeem] included; each writing action's refusals answer in one stated order; the effective status reads the stored status; the length cap refuses only the writes; a count is whole, and the default window positive.** *Chose:* state-unavailable on all four actions where the read of the capability records fails, the Execution Contract's Step 1 failure (Operation 62, Term database read), and storage-failure on [Redeem] where the database refuses its write, the contract's Step 3 failure (Operation 63), the arm the row titled *A mutating action with no write-failure outcome* in `open-questions.md` had parked; one refusal order for each writing action, the read first, since the pipeline reads at Step 1 before any guard (Operation 64 through 66), Expiry 8 and Expiry 9 deleted to Operation 26 and Operation 38, which the orders hold, and [Read]'s answer held to an answered read; Invariant 13.4 and Check 4.3 resting the effective status on the stored status, expiry instant and now, as Term effective status already did; String 7 naming [Allocate], and String 9 and String 10 refusing an over-long revoked by reference or reason only on a revocable capability, so [Redeem] and [Read], which refuse no length, meet none, and an over-long token names no capability; a supplied max redemptions held to the whole counts (Operation 61, Term whole count); the default capability ttl held above the zero duration (Capability requirement 6), and Operation 13's floor held to a supplied ttl. *Over:* a redeem whose refused write one build answers storage-failure, as the contract obliges, and another `invalid(exhausted)`; a failed read no signature names; a length refusal obliged on two actions whose signatures carry none; an invariant the page's own Term breaks on every revoked capability past its deadline; a fraction the first redeem lowers below zero; and a configured default of zero or less, which one build refuses and another allocates as a window already closed. *Because:* Final Critique 6 found each a divergence between conforming builds, or two rules no build can both obey, and the corpus already held each cure: Actor Identity's fifth round and the rounds after it answer the failed read on every action, Session's sixth round cured the effective status, the length cap and the default window on its twin mechanics, and Capacity Constraint Enforcement declares its whole counts. The write arm is the one cure the corpus leaves: the maintainer's Database contract, which the atom takes (Capability requirement 5), guarantees no write commits, so no host obligation could make the write unfailable. What the atom answers a well-formed call on a database that reads and writes is unchanged.

- **2026-10-22 — The length refusal's split stays the page's own.** *Chose:* String 7, String 9 and String 10 kept as written, the category reach's flag removed: GRACE-lang Closed vocabulary 29 now reads a rule over several actions as binding each only where its signature carries the outcome, so [Redeem] and [Read] would meet no length refusal under one rule over every action, but the split also refuses on [Revoke] only an over-long revoked by reference or reason, and only on a revocable capability, as Operation 39 and Operation 40 refuse a blank one; one rule over every action would also refuse an over-long capability token on a revocable capability, which the page leaves to the token's own lookup. *Over:* String 7 written again as one rule over every action, the page's form before its sixth Final Critique. *Because:* the maintainer ruled on 2026-10-22 that five repeated cures are each stated once, the category reach among them, and that a page keeps its own rule where its domain differs. What each action does and answers is unchanged.

- **2026-11-20 — [Redeem]'s refusal order goes, and the redemption failure has one owner.** *Chose:* Operation 65 and Term redeem refusal order deleted, since the four rules they ordered (Operation 23 through 26) hold in four states no capability is in at once (no capability, redeemed, revoked, allocated and lapsed), so no two apply to one call and there is nothing to order; Operation 19 answers redeemed, a redemption failure or storage-failure, Term redemption failure owning the four reasons and Term value sets citing it (GRACE-lang Closed vocabulary 15); Operation 31 names the answer it holds the counter for, a redemption failure, where it said a refused [Redeem], a word the deleted term gave its reach (Operation 63 answered only at the write, which no refused call reached, so the reach was the four failures); Term value sets declares the member-of targets the term entries name (the action outcome, the Revoke rejection, the action rejection, the derived effective status); External check 1 says what it reads (the refused call, from a composing Audit Trail where the deployment composes one) and no longer cites Invariant 7.3, which a refusal cannot show, and Check 5.2 cites the rules that entail its property (Operation 46, Operation 31, Operation 32, Invariant 7.2). *Over:* keeping an order the earlier entry of 2026-10-21 kept for an answer that is no refusal, and moving the four failures onto the refuses line so that Execution Contract Refusal 1 orders them. *Because:* the corpus decides each cure (the open lines 2026-10-21-e, -f and -i, each carrying its arrow); the entry above held the order because it governed an answer, and the order governs nothing where the rules are exclusive, as Operation 27 and Operation 28 already say of expired and redeemed.

- **2026-11-26 — The atom converted to the bond shape, batch 2 of the converter: it mints a capability id and offers it, needs an actor id, and names no other pattern.** *Chose:* the tree order, every label kept and none renumbered. The atom identified a capability by its bearer token alone, which Bonds Key 20 forbids as a record's id (measured 2026-11-25: "Each owes a minted id"), so it now mints a capability id as Session mints its session id (Scott's option (b) of 2026-11-25): the host allocates it at the seam (Identity 14, 15, Capability requirement 10), no two capabilities share one (Identity 16, Check 7.1), every capability carries one (State 16), [Allocate] records and answers it beside the token (`allocated(capability_token, capability_id)`, Operation 72, 73) and [Read] carries it and filters by it (Operation 74, Term filter); the token stays the bearer credential [Redeem] and [Revoke] take, never the id (Key 19). `Term offer key: key capability id; carried by capabilities; calls Read` and `Term need key: key actor id; pairs capabilities` (Key 9, 10, 26), the capability id declared (Key 18). The six `MUST compose <pattern>` Non-goals (2, 14, 16, 18, 20, 27) tombstoned to the Non-goal that states what the atom does not do; the owners NOTE, the WHY's peer, an example, two scenarios and External check 1 say each job, not a pattern. Labelled rules 180 before, 183 after; 817 lines before, 880 after. *Over:* offering the token as the key (Key 20, Key 19); splitting by length (Scott, 2026-11-25 11:14 PM Central: "don't arbetrarly split at 800 lines"). *Because:* unit `atom: Capability, converted` (batch 2, 5 of 5).

- **2026-11-26 — The record carries a digest of the capability token, never the live token (Final Critique 14: two readers, one finding).** *Chose:* State 17 and the Terms token digest and token material, with the page's keys (Identity 1, 6, 7 and 17, Invariant 1.1 and 12, Check 7.2, Operation 23, 35 and 79, Capability requirements 11 and 12) reading the digest; the live token is answered by [Allocate] alone, and [Read] answers capabilities that carry the digest, which a holder cannot present. Beside it, the cap's default (Term maximum length, 1,024 code points, String 6 now MAY declare it), the page's own answers for a malformed filter (Operation 68, 77 and 78) and for a malformed or over-cap token at [Redeem] and [Revoke] (Operation 75 and 76, not-known). *Over:* editing Execution Contract Logic confinement 21 to let a specification keep a live token (GRID), and a Term-level clause that left every rule naming the token (EOS). *Because:* Logic confinement 21 says a record carries a digest of a bearer token and names a capability token, and Invitation (Final Critique 11), Session and Gift Card already carry one; Capability-Backed Sharing's Capability requirement 35 already expects Capability's token digest.

- **2026-11-28 — Defaults, not decisions: the atom states the default capability lifespan.** *Chose:* a default capability lifespan of 24 hours the atom states and a deployment may override above the zero duration (Capability requirement 6); Capability requirement 7, the deployment MUST configure one, retires; Operation 11 becomes the start check on an override (an instance whose default does not exceed the zero duration does not start), and the blank default it refused can no longer happen; the Invalid Request entry and the [Allocate] refusal row lose the arm for an absent default. *Over:* a default the deployment had to configure, with [Allocate] refusing every call without a lifespan while it had not. *Because:* spec-format's *Defaults, not decisions* (Scott, 2026-11-28 7:57 AM Central, "Decisions are waste, sensible overridable defaults for everything"), found by the blind second triage of Final Critique 19; the value is the mayor's, as Invitation's 7 days and Session's 12 hours were the unit's.

- **2026-12-21 — A capability may carry no expiry, where its allocation asks for none.** *Chose:* the value no expiry of the lifespan input, carried as the string `no-expiry` (Term no expiry, Term supplied lifespan), on which [Allocate] records no expiry instant (Operation 81) and stamps none from the expiry deadline (Operation 15), so the capability ends only by its last redemption or a [Revoke]; Invariant 10 now says a capability carrying no expiry instant never lapses (Invariant 10.1) and that one carries none only where its [Allocate] call asked (Invariant 10.2); State 2 no longer lists the expiry instant, which Term lapsed, the Expiry Instant and Effective Status entries, Term expiry instant, Term expiry deadline, Revoke's entry, Operation 13, the [Allocate] rows, the Invalid Request entry, Check 1.1, Check 1.2, Check 5.3 and Check 5.4 now read as present or absent; Check 4.4 and External check 5 test Invariant 10; the default capability lifespan stays a window length, so no expiry is only ever asked for by a call (Operation 80, Capability requirement 6 unchanged), and every label is kept. *Over:* a finite lifetime for every capability (Invariant 10 as it stood), which made Shared Todo's connector access token lapse at the 24-hour default and its assistant sign in again each day, or a ten-year lifespan standing in for none. *Because:* Scott, 2026-12-21 9:02 AM Central, "yes" to the mayor's ask of 14:59Z: Capability takes a no-expiry lifespan like Credential's (Credential Operation 85, Term no expiry), so the connector's token ends only when it is revoked; a delta round follows.

## Migration notes

- **2026-09-15 — Capability requirement 1, moved from Operation.** What the deployment supplies, which is what the family means. The rule stood under `Operation` — one action's rules — while naming no action, because this spec was migrated before the standard family had a home in an atom; the five atoms migrated a day later put the same obligation here. The words are the words the rule carried (council read 76).
- **2026-09-15 — Clock dependence 1 and 2, cut out of Clock semantics.** Whether a guard's decision may depend on the clock reading, and under what condition — one question, stated in its own family rather than among the rules about what the clock is and what a transition stamps from it. Both rules keep the words they carried as Clock semantics 4 and 5; only the heading changed.

## Deleted rules

The spec's tombstones, moved here from the page on 2026-11-13 because the spec is done (GRACE-lang Hard invariant 25 and Hard invariant 27, since v0.71): each `Deleted:` line byte for byte and in the page's order, under the heading it stood under there. A tombstone carries no obligation, and each still reserves its label: no rule of [Capability](./capability.idd) may carry it again.

### Structure › Identity model

```
Deleted: Identity 5. Execution Contract Logic confinement 3 owns it.
Deleted: Identity 8. Invariant 12.1 owns it.
Deleted: Identity 11. Invariant 12.2 owns it.
Deleted: Identity 13. Non-goal 1 owns it.
```

### Structure › State

```
Deleted: State 3. Invariant 10.1 owns it.
Deleted: State 5. Invariant 6.2 owns it.
Deleted: State 8. Invariant 13.1 owns it.
Deleted: State 9. Invariant 13.2 owns it.
Deleted: State 10. Invariant 3.4 owns it.
Deleted: State 14. Non-goal 3 owns it.
```

### Structure › State › Expiry

```
Deleted: Expiry 1. Invariant 13.3 owns it.
Deleted: Expiry 8. Operation 26 owns it.
Deleted: Expiry 9. Operation 38 owns it.
```

### Structure › Capability requirement

```
Deleted: Capability requirement 2. Execution Contract Logic confinement 7 owns it.
Deleted: Capability requirement 3. Execution Contract Logic confinement 7 owns it.
Deleted: Capability requirement 4. Execution Contract Logic confinement 7 owns it.
Deleted: Capability requirement 7. Capability requirement 6 and Term default capability lifespan own it: the atom states the default, 24 hours, and the deployment may configure another above the zero duration.
Deleted: Clock semantics 1. Execution Contract Logic confinement 7 owns it.
Deleted: Clock semantics 2. Execution Contract Logic confinement 7 owns it.
Deleted: Clock semantics 3. Execution Contract Logic confinement 7 owns it.
Deleted: Clock semantics 4. Clock dependence 1 owns it.
Deleted: Clock semantics 5. Clock dependence 2 owns it.
Deleted: Clock semantics 6. Non-goal 28 owns it.
```

### Structure › Operations

```
Deleted: Operation 3. The allocate signature's answers line owns it (Closed vocabulary 21 and Closed vocabulary 25).
Deleted: Operation 18. Execution Contract Read 4 owns it.
Deleted: Operation 20. Invariant 3.1 owns it.
Deleted: Operation 30. Operation 71 owns it.
Deleted: Operation 34. Execution Contract Database 1 owns it.
Deleted: Operation 45. Execution Contract Database 1 owns it.
Deleted: Operation 47. The revoke signature's answers line owns it (Closed vocabulary 21 and Closed vocabulary 25).
Deleted: Operation 48. Execution Contract Read 4 owns it.
Deleted: Operation 49. Execution Contract Database 3 owns it.
Deleted: Operation 55. Capability requirement 1 owns it.
Deleted: Operation 56. Execution Contract Logic confinement 3 owns it.
Deleted: Operation 57. Execution Contract Logic confinement 3 owns it.
Deleted: Operation 61. Execution Contract Input 1 owns it.
Deleted: Operation 62. Execution Contract Read 1 owns it.
Deleted: Operation 63. Execution Contract Read 4 owns it.
Deleted: Operation 64. Execution Contract Read 1 owns it: after the read, every refusal rule of [Allocate] answers invalid-request.
Deleted: Operation 65. Operation 24, Operation 25 and Operation 26 own it: each holds in one status, so no two apply to one call and nothing is left to order.
Deleted: Operation 66. Execution Contract Refusal 1 owns it.
Deleted: Operation 67. Execution Contract Input 1 owns it.
```

### Structure › Invariants › Invariant 2 — Redemption counter monotonic

```
  Deleted: Invariant 2.2. Operation 17 owns it.
  Deleted: Invariant 2.4. Operation 71 owns it.
```

### Structure › Invariants › Invariant 4 — Exhaustion atomicity

```
  Deleted: Invariant 4.1. Execution Contract Database 1 owns it.
  Deleted: Invariant 4.2. Execution Contract Database 2 owns it.
  Deleted: Invariant 4.3. Execution Contract Database 2 owns it.
  Deleted: Invariant 4.5. Execution Contract Database 1 and Execution Contract Database 3 own it.
  Deleted: Invariant 4.6. Execution Contract Database 3 owns it.
  Deleted: Invariant 4.7. Execution Contract Database 1 owns it.
```

### Structure › Invariants › Invariant 5 — Audit asymmetry

```
  Deleted: Invariant 5.2. Invariant 3.4 owns it.
```

### Structure › Invariants › Invariant 8 — Scope immutability

```
  Deleted: Invariant 8.2. Non-goal 29 owns it.
```

### Structure › Invariants › Invariant 11 — Capability durability over this atom's own surface

```
  Deleted: Invariant 11.3. Execution Contract Database 1 owns it.
```

### Structure › Invariants › Invariant 12 — Capability token uniqueness

```
  Deleted: Invariant 12.3. Identity 6 owns it.
```

### Generation acceptance › Conformance checks › External checks

```
Deleted: External check 3. Check 1.2 owns it.
```

### Non-goals

```
Deleted: Non-goal 4. Composition note 2 owns it.
```

### Edge cases › Concurrency

```
Deleted: Concurrency 1. Execution Contract Database 2 owns it.
Deleted: Concurrency 2. Execution Contract Database 1 and Execution Contract Database 2 own it.
Deleted: Concurrency 3. Execution Contract Database 2 owns it: the counter's read and write are one transaction, and the atom names no rule left for a compare-and-set to discharge.
```

### Edge cases › String policy

```
Deleted: String 8. Execution Contract Logic confinement 13 owns it.
```

### Composition notes

```
Deleted: Composition note 1. Capability requirement 9 owns it.
Deleted: Composition note 7. Execution Contract Atom interface 1 owns it.
```

### While something is so › String policy

```
Deleted: String 5. GRACE-lang Term blank owns it: a value carrying only white space is blank.
```

## Gate history

Each round's `last gate:` entry as the Ledger held it until 2026-11-30, newest first. The Ledger now names the last round and its count, with each foundational finding on its own line (unit `library: retired labels in every Ledger, one form of last gate`).

- 2026-12-21 — Final Critique 25, a delta round, frozen at a1fbdbed — foundational count 1, not clean
  - foundational: 2026-12-21 — Final Critique 25 — Check 5.3 and Check 5.4 compare against the expiry instant the capability carries, which a capability allocated with no expiry does not, so two auditors place a conforming no-expiry record differently and one fails a run that conforms
- 2026-11-30 — Final Critique 24, a delta round, frozen at 6692e153 — foundational count 0, clean
- 2026-11-30 — Final Critique 23, a delta round, frozen at 05bf7689 — foundational count 1, not clean
  - foundational: 2026-11-30 — Final Critique 23 — Check 1.2 omits the capability token digest that Invariant 1.1 lists first, so a digest rewritten after the commit that wrote it passes every check of the Proof section and the surface Invariant 1.1 claims verifies five of its six fields; cured by Check 1.2 and the Example's regulator audit naming the capability token digest beside the five
- 2026-11-30 — Final Critique 22, a delta round, frozen at a6bb2e1b — foundational count 1, not clean
  - foundational: 2026-11-30 — Final Critique 22 — Invariant 5.2 and the rules that say a redeemer's identity are false in a reachable state: the allocator or revoker who also redeems is a redeemer, and its reference stands in the record; cured by Term redeemer's identity (a reference carried in another role is that role's)
- 2026-11-28 — Final Critique 21, a delta round, frozen at fbfecb18 — foundational count 0, clean
- 2026-11-28 — Final Critique 21, a delta round (diff base 26dd2470, 13 labels, the reach of Final Critique 20's cures: Operation 80, Term default capability lifespan and Term expiry deadline, with Operation 10 through 13, Operation 15, Operation 70, Capability requirement 6, Term lifespan, Term zero duration and Term window length), one reader (Linus opencode/minimax-m3; GRID and EOS not run; the Claude reader off), frozen at fbfecb18 — foundational count 0 after the blind second triage, clean, one sample (Linus reported no foundational finding and pressed three questions, all held: Operations 11 and 80 split the default's values between them with no gap, Operations 12 and 13 are one condition's accept and refuse arms, and the expiry deadline's sum is exact under Execution Contract Logic confinement 9; his four refining lines and one rhetorical were placed rhetorical or refuted by both triages (the two start rules guard different states as Session's Operation 56 and 65 do; the Term types the value and the rules bound it; Operation 15 inherits the Execution Contract's answers); the blind second triage, one cold reader on Opus 5.5, found no foundational and three refining of its own, cured: Operation 12 reads a supplied lifespan as Operation 70 does, Operation 11 and 80 cite Logic confinement 17, and Capability requirement 6 admits a default only if it is a window length; rhetorical cured with them: the Source's dangling reference to an Edge cases section, the I/O gloss at its first use and the owners NOTE's tombstoned labels; rhetorical left: the checker's URL lines (spec-format's whitelist), the stale `a default configured` of the compiling decision row)
- 2026-11-28 — Final Critique 20, a delta round (diff base 62467934, 12 labels, the reach of the unit that states the default lifespan: Operation 10 through 13, Operation 15, Operation 70, Capability requirement 6, Term lifespan, Term default capability lifespan, Term zero duration, Term window length and Term expiry deadline), one reader (Linus opencode/minimax-m3; GRID and EOS not run), frozen at 26dd2470 — foundational count 1 after the blind second triage, cured, not clean, no sample (Linus's one foundational, that Operation 11's start guard does not cover a failed read of the configured default, was refuted by both triages: a setting is the deployment's declaration read once at the instance's start (Execution Contract Logic confinement 15 and 17), not a database read that Read 1 answers, an instance holding no reading has no start to judge, and the same state stands for every setting of every page, which the Execution Contract and not this atom would own, and its cure would not parse (state-unavailable is an answer, not a value a setting holds); the blind second triage, one cold reader on Opus 5.5, found the one foundational: the default is typed a window length, a whole number of seconds, and Capability requirement 6 admits any value above zero, so a configured default of 1800.5 seconds exceeded zero and Operation 11 let the instance start, one build refusing it and another stamping expiry instants no supplied lifespan could make (Operation 70 refuses a supplied lifespan that is no window length), cured by Operation 80 refusing the start as Session's Operation 65 does and the Term naming both; refining cured: Term expiry deadline names the default as the lifespan of a call that supplied none (Operation 10); rhetorical and refuted left: no idempotency on a lost reply of Allocate (Execution Contract Error model 1 leaves the retry to the app), a lost Allocate answer leaving no token to name in a Revoke (the same rule), `the instance` as the subject of a start rule (the corpus's form, as in Session Operation 56) and the checker's URL lines (spec-format's whitelist))
- 2026-11-28 — Final Critique 19, a delta round (diff base 3d8a37e7, 15 labels: the lifespan rename that replaced TTL and Final Critique 18's cures, Operation 10 through 13, Operation 15, Operation 70, Capability requirement 6, 7 and 13, Term lifespan, default capability lifespan, zero duration, window length, expiry deadline and External check 4), one reader (Linus opencode-go/beam-free; GRID and EOS not run; the Claude reader off), frozen at 62467934 — foundational count 0 after the blind second triage, clean, one sample (Linus held two foundational, both refuted by both triages: that a blank lifespan is obliged the default by Operation 10 and refused by Operation 12 (a blank call carries no lifespan to accept, Operation 13 is scoped "IF lifespan DOES NOT EQUAL blank", and the default Capability requirement 6 lets a deployment configure exceeds zero, so a build has one behaviour), and that a default of zero reaches Allocate (a deployment that configures it breaks Capability requirement 6, a start condition under Logic confinement 15 and 17, and no conforming run reaches Allocate); his four refining findings were placed rhetorical (the sequence of Operations 10 and 15 is the lifespan's data dependency, an over-cap token answers not-known, a cap below a supplied token breaks Capability requirement 13, and allocated_at is the Allocation Instant entry's Projection name). The second triage placed the zero default refining B, hardening: Operation 11 now also refuses a default that does not exceed the zero duration, so a deployment that breaks Capability requirement 6 gets invalid-request on every Allocate and not a capability expired at birth, and the Invalid Request entry says so. The checker's URL and URLs hits are false hits, URL standing on spec-format's acronym whitelist. The page has no default value for its one setting, which the convention Defaults, not decisions (Scott, 2026-11-28 7:57 AM Central) asks of every knob but the clock allowance; the second triage noted it, a value for the default capability lifespan is a unit, and none is made here)
- 2026-11-28 — Final Critique 18, a delta round (diff base b6fb2930, 9 labels), one reader (Linus opencode-go/beam-free; GRID and EOS not run), frozen at 3d8a37e7 — foundational count 1 after the blind second triage, cured, not clean, no sample (Linus reported 1 foundational and 2 refining, all three refuted on the page and the Execution Contract: Capability requirement 12 counts a capability id the host allocates and a token material Identity 17 assigns unchanged, neither a reference Logic confinement 13 canonicalizes, so the supplied count is the seam-left count; Operation 68's `no capability` is the page's own answer to a filter value, which Query 5 keeps in place of its own; Capability requirement 14's "the same function for every call naming one retained capability" fixes the function for the capability's life; the blind second triage placed one finding of its own foundational: Capability requirement 13 barred declaring a maximum length below a retained capability's token material but not a return to the default, which Input 2's start-time protection cannot see since the record holds only the token digest, so a deployment withdrawing its override stranded a live capability, [Redeem] and [Revoke] answering not-known; cured by `hold` in place of `declare`, `declared or by default` and the three inputs that name the token, which the blind second triage's own scope finding asked for (String 6 declares a cap per string input); the checker's three acronym hits placed false, URL on the whitelist, and TTL, which the blind second triage placed rhetorical, glossed at first use)
- 2026-11-27 — Final Critique 17, a delta round (diff base 5a40d0f3, 5 labels, the reach of Final Critique 16's cures and the String policy tombstones), one reader (Linus opencode-go/beam-free; GRID and EOS not run), frozen at b6fb2930 — foundational count 0 after the blind second triage, clean, one sample; Linus's two foundational claims were refuted: that a lapse can stamp a capability or clear its expiry instant (Expiry 4 forbids the atom to stamp a lapse, Invariant 13.3 forbids a lapse to write, Invariant 1.1 and Invariant 10.1 keep the expiry instant, and Term lapsed is a condition the guards derive and never stamp, so no build carries a lapse stamp), and that External check 4 leaves the retention of the seam's calls unnamed (an external check names where an auditor reads and binds no build, as Cart's External check 3 and the sibling pages word it, and the deployment's seam is outside what the atom decides); the blind second triage, one cold reader on Opus 5.5, found one rhetorical sentence of its own, Invariant 13.2 following from Expiry 4 and Invariant 13.3, and no cure was owed for it; the mayor's strict blind rerun (one cold reader on Opus 5.5 given the frozen page and the test alone) placed the same count and four refining findings the first blind triage missed, three cured and one placed refuted by the settle: External check 4 still reads the length from the calls the deployment's seam received, since an external check names where an auditor reads and obliges no build, and the deployment's declaration the rerun offered as the source is one no rule obliges (Execution Contract Conformance 9 reads only the wiring of composing patterns); Capability requirement 14 names the same digest function for every call naming one retained capability, Capability requirement 12 and 13 and External check 4 count the length in Unicode code points as supplied, and Check 5.3 and Check 5.4 check the stored redemption and revocation instants against the expiry instant (Invariant 7.3), the one rule no check named
- 2026-11-27 — Final Critique 16, a delta round (diff base 00ef299b, 14 labels, the reach of Final Critique 15's cures, the sweeps and Logic confinement 22 since), one reader (Linus claude-sonnet-5-5 on the plan; GRID and EOS not run), frozen at 5a40d0f3 — foundational count 2, cured, not clean, no sample (Invariant 12.2 forbade any write carrying a digest any retained capability carries, the capability's own included, so a literal database refused every revoke and every redeem, and it now forbids a write recording a capability that carries a digest another retained capability carries; Capability requirement 14 compared a digest's length with the token entropy in bits with no unit, so a 64-character hex digest of 256 bits passed one reading and failed the other, and it now counts the digest's output in bits and not in the length of the encoding, as Capability requirement 8 counts the token material; the settle's refining cures: Invariant 13.2 and Check 4.2 name the forbidden field a stamp of a lapse, as Expiry 4 does, and External check 4 says the length Capability requirement 13 guards is read from the calls the deployment's seam received; refuted: a reference the seam canonicalizes to blank, which Operation 39 refuses on the value the seam leaves (Execution Contract Logic confinement 13), and Check 6.1's whitespace-only field, which Term blank reads as holding nothing)
- 2026-11-27 — Final Critique 15, a delta round, one reader (Linus opencode/beam-free; GRID and EOS not run), frozen at 00ef299b — foundational count 2 after the blind second triage, not clean, one sample (Linus's one foundational, that State 2 omits the capability id, was placed no defect by both triages, since State 16 and Operation 72 carry it; the blind second triage found two of its own that the delta set shows: the token cap could be declared below the length of a live capability's token material, now that no record holds the token, so a live capability became unreachable (Capability requirement 13), and the digest function was unnamed, so a truncated digest collided and let a forged token redeem (Capability requirement 14))
- 2026-11-26 — Final Critique 14, a full round, three readers (GRID opencode-go/glm-5.3-flash, EOS opencode-go/minimax-m3, Linus opencode-go/mimo-v2.6-pro), frozen at ea9725b2 — foundational count 1 after the blind second triage, not clean, three samples; the record's live capability token (Execution Contract Logic confinement 21) cured by the token digest (State 17, Identity 1, 6, 7 and 17, Invariant 1.1 and 12, Check 7.2, Operation 23, 35 and 79), and three findings the second triage placed refining cured with it: the maximum length's default (Term maximum length), [Read]'s malformed filter (Operation 68, 77 and 78) and the malformed token at [Redeem] and [Revoke] (Operation 75 and 76); thirteen refining findings cured
- 2026-11-20 — Final Critique 13, a delta round, one reader (Linus claude-haiku-5-5), frozen at b3cc5b70 — foundational count 0 after the blind second triage, clean, one sample; Linus's three held questions placed refuted by both triages (a zero counter outside [Redeemed] is unreachable, Operation 32, Operation 46, Operation 36 through 38; Term redemption failure declares expired among its members; Operation 23 through 26 answer on the answers line); External check 1 names the call by its answer
- 2026-11-17 — Final Critique 12, a delta round, frozen at 5a146b13 — foundational count 0 after the blind second triage, clean, no sample

## Retired labels, as the Ledger said them

- retired labels: TTL, retired for Lifespan (Scott, 2026-11-28 8:08 AM Central: "Lifespan?"); Capability requirement 7, retired 2026-11-28 when the atom came to state its default capability lifespan, listed with the others in [the history](capability.hist.md).
