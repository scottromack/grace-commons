---
title: Permissions — history
nav_exclude: true
search_exclude: true
---

# Permissions — history

The dated record of how [Permissions](./permissions.idd) got here, moved out of the spec on 2026-10-19 because a reader does not need it to use the spec today. The spec keeps every section `spec-format.md` requires and its `Deleted:` tombstones; everything smaller is in `git log -- atoms/permissions.md`.

## Decisions

Entries that record a round or a migration rather than a turn the pattern took.

- **2026-09-12 — Rewritten in GRACE lang v0.35; nothing but language changed.** *Chose:* labelled rules in fenced blocks, the three actions as a signature block, the string policy as its own rule family, the ten invariant numbers unchanged, Generation acceptance as conformance checks plus external checks ahead of Non-goals, Non-goals and Edge cases as two sections, the transition table kept beside the rules as the case space. *Over:* the prose spec. *Because:* the migration plan, and this atom completes [Shared Todo](../compositions/shared-todo.md)'s constituent set — Personal Todo, Assignment and Permissions all migrated, which makes that composition the one with no inherited term collision to resolve.

- **2026-09-26 — The read surface restored.** *Chose:* `read()` in the signature block, answering every grant with its stored fields (Operation 26 through 29). *Over:* an atom with no declared read. *Because:* the prose spec declared its read surface in its Outputs section — "the current set of grants", each with its fields — and the migration dropped it with the section, while Deprovisioning 2, Check 1.1, Attributed Permissions Admin and Actor Suspension all read the store through it. Restored as the prose had it, not widened: no filter, so a composing pattern filters in its own code. Found by the cold regeneration of the Attributed Permissions Admin demo (council read 228).

- **2026-10-19 — The store's guarantees cited, not restated.** *Chose:* the grant store supplied under Execution Contract Store 1 through 4 (Capability requirement 4), and the seven rules that restated them tombstoned to their owner — Operation 8 and Invariant 10.3, no partial grant, to Store 1; Operation 12, the active-to-revoked move committed as one write, to Store 1 and Store 2; Revoke concurrency 1 and 2, two revokes of one grant never both succeeding and the later answering not-active, and External check 4, the deployment's evidence of that serialization, to Store 2; Operation 14, a refused revoke leaving the grant active, to Store 3; rules 111 to 105. *Over:* the atom restating, for its own store, what every deployment's store guarantees. *Because:* the maintainer ruled 2026-10-12 that the corpus takes a store's specification, never the store, and `execution-contract.md` writes it once as the Store contract. The grant set that never shrinks stays (Invariant 10.2), the atom's own surface that Check 5.1 reads, and so does the caller's reading of a refused revoke (Operation 15, Revoke persistence 1 through 4): it binds the caller, which no Store rule does. What the atom does for its domain is unchanged.

- **2026-10-21 — A failed read answers on every action, each writing action's refusals in one stated order; coverage is no ground for refusal; a deprovisioning is recorded only once no grant stands.** *Chose:* state-unavailable on all four actions where the read of the grant store fails, the Execution Contract's Step 1 failure (Operation 30, Term store read), [Check] and [Read] refusing nothing else and answering only on an answered read (Operation 16, Operation 18, Operation 19, Operation 26, Operation 29), the refusals of [Grant] and [Revoke] in one stated order, the store read first (Operation 31, Operation 32, Term grant refusal order, Term revoke refusal order), and Invariant 3.1, which said outside that order what Operation 10 says, deleted to it; [Grant] forbidden to refuse a call on the ground that an active grant already covers the pair, not to refuse a covered pair at all (Operation 6); a composing pattern recording a subject's deprovisioning only where no active grant exists for the subject (Deprovisioning 5); a check that finds permitted for a matched pair, Check 3.2 citing the rule it tests (Check 3.3, Operation 17); the composing patterns a deployment wired in read from the deployment's own declaration (External check 5). *Over:* [Check] and [Read] forbidden to refuse a store they cannot read; a ban on refusing a covered pair that the write refusal, a lowered string cap and the failed read each break; a sweep recorded complete while a grant issued during it, or one whose revoke never answered, stays active; conformance checks a build denying every pair clears; a check reading what the grant store does not carry. *Because:* Final Critique 5 found each a divergence between conforming builds, or a stated check a conforming build fails or a violating one passes, and the corpus already held three of the cures: Actor Identity's fifth round answers a failed store read on every action and reads the composing patterns from the deployment's declaration, and Retention Window's eighth answers each writing action's refusals in one stated order, the form the maintainer ruled for Verified Repair on 2026-10-19, and forbids a refusal on a stated ground (its Operation 18). Compositions affected: the pages that compose this atom route state-unavailable from all four actions, and record a deprovisioning only once no grant stands, when their rounds read them.

- **2026-10-21 — A failed read answers as the Execution Contract says.** *Chose:* the failed read cited from the Execution Contract (Capability requirement 4, Execution Contract Read 1 through 3) and the four rules that restated it deleted to it: the atom-wide state-unavailable (Operation 30) to Read 1; [Check]'s and [Read]'s state-unavailable on a failed read alone (Operation 19, Operation 29) to Read 2 beside the rules that close each action's answers; and the grant refusal order (Operation 31), whose rules after the read all answer invalid-request, to Read 1; the read's condition off the rules it held to an answered read (Operation 16, Operation 18, Operation 26), the read off the revoke refusal order, Term database read deleted, and state-unavailable off every signature; rules 109 to 105. *Over:* the page stating for itself what every action answers when the grant records cannot be read. *Because:* the maintainer ruled on 2026-10-21 that the Execution Contract states the failed read once; this page's fifth Final Critique had made the cure the contract's Read family is written from. What [Check] answers on an answered read is unchanged.

- **2026-10-21 — Which refusal answers is the Execution Contract's.** *Chose:* [Revoke]'s refuses line kept as the page wrote it, already in the order the revoke refusal order gave — not-known, not-active, then storage-failure, which answers only at the write — and the order cited from the Execution Contract (Capability requirement 4, Execution Contract Refusal 1); Operation 32, which evaluated the revoke refusal order, deleted to Refusal 1, and Term revoke refusal order deleted with it; rules 105 to 104. *Over:* the page stating for itself which of [Revoke]'s refusals answers when both apply. *Because:* the maintainer ruled on 2026-10-21 that the Execution Contract states once that the refusal listed first on an action's refuses line answers; this page's fifth Final Critique had made the cure one specification at a time. What each action answers on every call is unchanged.

- **2026-10-22 — The wiring is read outside the records, and a ban on refusing names its ground, as the Execution Contract says.** *Chose:* External check 5, the auditor reading which composing patterns a deployment wired in from the deployment's own declaration, deleted to Execution Contract Conformance 9, with Check 6.1's tombstone, which named it, now naming the contract, the checks NOTE's clause restating it removed, and the label cited on Capability requirement 4; Operation 6's ground clause retired, the rule written again as the page first had it, *[Grant] MUST NOT refuse a pair an active grant already covers*, which Execution Contract Refusal 1's second sentence reads as naming the ground, so a blank reference still answers invalid-request; rules 104 to 103. *Over:* the page stating for itself that the wiring is an external check, and Operation 6 carrying the ground clause its fifth Final Critique wrote. *Because:* the maintainer ruled on 2026-10-22 that five repeated cures are each stated once, the wiring declaration and the refusal ban among them; this page's fifth Final Critique had made both cures one specification at a time. What each action does and answers is unchanged.

- **2026-11-02 — The string cap has a default.** *Chose:* the string cap stated as 256 Unicode code points where a deployment declares none, and Capability requirement 5 turned from *supply* to *declare*, citing Execution Contract Input 2; String 6, String 7 and Capability requirement 6 stand. *Over:* a cap the deployment must supply before the atom can refuse an over-long string. *Because:* the maintainer ruled on 2026-11-01 that what the host must bound takes one posture, a corpus default a deployment may override; both string inputs, a subject reference and an action scope, are identifiers, and 256 code points holds an email address (254) with room to spare.

- **2026-11-16 — A person holds a permission once.** *Chose:* at most one active grant over one pair (Identity 7, Invariant 11.1); [Grant] on a pair an active grant matches answers that grant's id and writes nothing (Operation 33, Operation 34); two concurrent [Grant] calls on one pair record one grant (Grant concurrency 1, by Execution Contract Database 2); Operation 6 and Grant concurrency 2 deleted; a revoked pair may be granted again, as a new grant. *Over:* the choice of 2026-09 that two grants over one pair are two independent facts, with Operation 6 (a covered pair is no ground for refusal) and Grant concurrency 2 (a composing pattern intending one authoritative grant guards a concurrent issue). *Because:* the maintainer ruled on 2026-11-16 ("we are not even talking about what different people do I am logged in as me and can add the same thing 10 times. it makes no sense"; "People with admin rights can set other peoples rights, People can only have one of each boolean"). The reason the old choice gave, that two administrators granting on two days is two facts, is the composing pattern's to keep: who granted and when is Actor Identity's attestation and Event Log's record, and the atom's own ledger already held the doubt open (2026-10-21-e, which this closes). A second administrator granting a held permission changes nothing in the grant records, and a revoke ends the access whole, which is what an administrative surface asked of the atom all along (the beacon demo's screen listed one person twelve times).

- **2026-11-19 — Grant concurrency 1 holds where no revoke falls between the two commits.** *Chose:* Grant concurrency 1 says the admitted concurrent [Grant] calls on an unheld pair, with no [Revoke] of the pair's grant between the calls' commits, record exactly one grant in all (the model's probes found two more gaps in the first wording: with three calls in flight the second and third record none, and two calls whose writes the database refuses record none, Operation 7); Operation 1, Operation 33, Operation 34 and Identity 7 stand as they are (105 rules before and after, no label added or deleted). *Over:* the rule as written on 2026-11-16, which read "two concurrent [Grant] calls on the pair MUST record EXACTLY ONE grant" whatever the calls between: where a [Revoke] of the first call's grant commits between the two calls' commits, the second call finds no active grant, Operation 1 has it record one, and two concurrent calls record two. *Because:* the formal layer's TLA+ model (unit `atoms/permissions.md formal layer`, 2026-11-19, page-findings row 41) reached that case on a build that followed the page; Operation 1 and Identity 7 say what a call on an unheld pair does, so the concurrency rule gives way to the case it was written for, two calls that both met the pair unheld and no revocation between their commits (Execution Contract Database 2).

- **2026-11-20 — The grant id's source and the alert's receiver are among what the deployment supplies, and the page cites the contract's labels.** *Chose:* Capability requirement 7, the deployment supplying at the seam, for each [Grant] call, a grant id no grant has carried PER Execution Contract Logic confinement 3 and 16 (Identity 2 stands); Capability requirement 8 and 9, the deployment declaring itself high-assurance and the receiver of Revoke persistence 4's alert, in the form Notification took; Revoke persistence 2 giving the caller the retry's count and interval; Operation 35, a call of permitted calling [Check], so the wire's name and the rules' name are tied on the normative surface; the seam, the transition and the business caller citing Execution Contract Logic confinement 14 by label. *Over:* a retry bound the atom fixes, an action renamed on the wire (every composing page calls permitted), or a section title the contract does not carry. *Because:* the atom cannot know how long a deployment's store stays down, so the bound is the caller's, as Notification's Deliver persistence 2 settled; the grant id is injected at the seam as every host-allocated id is, and the Capability requirement block is where the atom shape lists what a deployment supplies; the gloss on Term now is the form some forty atoms carry, left for the contract to admit (a held cure to Logic confinement 11).

- **2026-11-25 — The atom reorganised into the tree order and bonded: grants are held per actor id and scope, and no pattern is named.** *Chose:* the tree order Task, List and Ordering stand in, every label kept and none renumbered, no rule added; the subject reference is the actor id of who holds the grant, met by the need `key actor id; pairs grants`; the permission offer stays as `bonds: permission` landed it, its subject `opaque` until an app page names `actor id` (Bond 2), and moves under Offers; Non-goal 10 and 12 (each "MUST compose" a named pattern) tombstoned to Non-goal 9 and 11, Non-goal 17 says the declined job (the atom vouches for no instant a grant carries); External check 1 and 2, the WHY, the owners NOTE, the examples' closing paragraph, the adversarial scenario and the NIST 800-63-3 source line name no pattern. *Over:* a subject reference no atom offers, and a page naming four other patterns. *Because:* Scott's ruling of 2026-11-25 9:49 AM Central ("Go with your 'task'"), the unit `atom: Permissions, bonded`.

- **2026-11-28 — The action takes the name its signature gives.** *Chose:* the action's entry [Permitted], the name of its signature `permitted(subject_ref, action_scope)`, of the permission kind's one verb (Bonds Term permission) and of the offer's call; its rules, rows and prose name [Permitted], and the answer's entry is [Permitted Answer], its projection still permitted, as Session's [Invalid Expired] projects expired; Operation 35, which tied the rules' [Check] to the wire's permitted, retires; the Member entries of [Active] and [Revoked] are of the grant status, the [Status] field they are values of; Operation 11 cites Operation 10, the refusal that leaves active the one state [Revoke] starts from under State 1. Rules 108 to 107. The to-do app's App check 2 names Permissions' Permitted. *Over:* a signature renamed check, which the permission kind's verb, the offer line and six compositions' calls of Permissions' permitted would no longer meet, and an action entry and an answer entry under one anchor. *Because:* the measure of the to-do app's ten atoms (assets/design/lowering-measure.md, two page cures beside Scott's ruling of 2026-11-28 2:44 PM Central on the six language fixes) found Operation 16 through 18 and 20 through 22 naming an action on no signature, and Operation 11 standing the grant in a state no Field's Member entry held; the name was chosen by a subagent on Opus 5.5. No obligation changes; the page stays done and takes a delta round on the renamed rules.

- **2026-12-04 — Invariant 9.1 cites the contract's two clock laws.** *Chose:* Invariant 9.1 and Term now cite Execution Contract Logic confinement 24 and Logic confinement 25, which keep a revocation from being stamped before its grant on every conforming build, an app action's one reading included. *Over:* Logic confinement 7 alone, under which an app action could revoke a grant committed after its reading and stamp the revocation earlier (Final Critique 30). *Because:* Scott's ruling of 2026-12-02 17:18Z ("contract") and the host law of 18:49Z; Invariant 9.1 keeps its promise and no rule's meaning changes.

## Migration notes

- **2026-09-15 — Capability requirement 1, moved from Operation.** What the deployment supplies, which is what the family means. The rule stood under `Operation` — one action's rules — while naming no action, because this spec was migrated before the standard family had a home in an atom; the five atoms migrated a day later put the same obligation here. The words are the words the rule carried (council read 76).

## Deleted rules

The spec's tombstones, moved here from the page on 2026-11-13 because the spec is done (GRACE-lang Hard invariant 25 and Hard invariant 27, since v0.71): each `Deleted:` line byte for byte and in the page's order, under the heading it stood under there. A tombstone carries no obligation, and each still reserves its label: no rule of [Permissions](./permissions.idd) may carry it again.

### Structure › Identity model

```
Deleted: Identity 5. Invariant 5.1 owns it.
```

### Structure › State

```
Deleted: State 6. Invariant 2.2 owns it.
Deleted: State 7. Invariant 10.1 owns durability.
Deleted: State 8. Non-goal 1 owns it.
Deleted: State 9. Non-goal 3 owns it.
Deleted: State 10. Non-goal 6 owns it.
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
Deleted: Operation 6. Operation 33 and Operation 34 own what [Grant] answers and writes on a pair an active grant matches (Identity 7, Invariant 11.1).
Deleted: Operation 7. Execution Contract Read 4 owns it.
Deleted: Operation 8. Execution Contract Database 1 owns it.
Deleted: Operation 12. Execution Contract Database 1 and Execution Contract Database 2 own it.
Deleted: Operation 13. Execution Contract Read 4 owns it.
Deleted: Operation 14. Execution Contract Database 3 owns it.
Deleted: Operation 19. Operation 16 and Execution Contract Read 2 own it.
Deleted: Operation 21. Term matches and String 1 own it.
Deleted: Operation 22. Term matches and String 1 own it.
Deleted: Operation 23. Capability requirement 1 owns it.
Deleted: Operation 24. Execution Contract Logic confinement 3 owns it.
Deleted: Operation 25. Execution Contract Logic confinement 3 owns it.
Deleted: Operation 29. Operation 26 and Execution Contract Read 2 own it.
Deleted: Operation 30. Execution Contract Read 1 owns it.
Deleted: Operation 31. Execution Contract Read 1 owns it: after the read, every refusal rule of [Grant] before the write answers invalid-request.
Deleted: Operation 32. Execution Contract Refusal 1 owns it.
Deleted: Operation 35. The action's entry is [Permitted], the name its signature gives, so no rule ties the two.
```

### Structure › Invariants › Invariant 2 — Status monotonicity

```
  Deleted: Invariant 2.1. State 1 owns it.
```

### Structure › Invariants › Invariant 3 — Revocation is terminal

```
  Deleted: Invariant 3.1. Operation 10 owns it.
```

### Structure › Invariants › Invariant 10 — Grant record durability

```
  Deleted: Invariant 10.2. Invariant 10.1 owns it (Execution Contract Database 6).
  Deleted: Invariant 10.3. Execution Contract Database 1 owns it.
```

### Generation acceptance › Conformance checks

```
Deleted: Check 6.1. Execution Contract Conformance 9 owns it.
```

### Generation acceptance › External checks

```
Deleted: External check 5. Execution Contract Conformance 9 owns it.
Deleted: External check 4. Execution Contract Database 2 owns it.
```

### Edge cases › Deprovisioning a subject

```
Deleted: Deprovisioning 1. Identity 8 owns one revoke reaching one grant.
```

### Edge cases › Grant concurrency and revoke concurrency

```
Deleted: Grant concurrency 2. Identity 7 owns it: the atom itself keeps one grant per pair, so no composing pattern guards a concurrent issue.
Deleted: Revoke concurrency 1. Execution Contract Database 2 owns it.
Deleted: Revoke concurrency 2. Execution Contract Database 2 owns it.
```

### Edge cases › Revoke persistence failure

```
Deleted: Revoke persistence 1. Operation 15 owns it.
```

## Gate history

Each round's `last gate:` entry as the Ledger held it until 2026-11-30, newest first. The Ledger now names the last round and its count, with each foundational finding on its own line (unit `library: retired labels in every Ledger, one form of last gate`).

- last gate: 2026-12-02 — Final Critique 29, a delta round, frozen at 46283563 — foundational count 1, not clean
  foundational: 2026-12-02 — Final Critique 29 — Invariant 9.2 and Term live at an instant measured a grant's standing in active against clock stamps, though a committed version is decided by the commit order (Execution Contract Order 2) and a call's clock reading precedes its commit (Logic confinement 3, Logic confinement 19), so a [Permitted] answered between a [Revoke]'s reading and its commit, or against a grant stamped after the app's reading, broke the invariant on a conforming build (Invariant 9.2, Term live at an instant, Check 2.1; found by the blind second triage)
- 2026-12-02 — Final Critique 28, a delta round, frozen at b8ef3b6a — foundational count 1, not clean
  foundational: 2026-12-02 — Final Critique 28 — a grant granted and revoked at one clock reading, which Invariant 9.1 admits, was live at no instant (Term live at an instant held the revocation instant out), though it stood in active between the two calls, so a [Permitted] answered there broke Invariant 9.2 and left Check 2.1's reconstruction empty over an answer that was given (Invariant 9.1, Invariant 9.2, Check 2.1; found by the blind second triage, from Linus's finding on the disputed-access bound)
- 2026-12-02 — Final Critique 27, a full round, frozen at 447abd71 — foundational count 3, not clean
  foundational: 2026-12-02 — Final Critique 27 — a [Permitted] argument over the string cap as the call carries it and within it as the seam leaves it was counted two ways, the call's own count (Execution Contract Query 5, a malformed filter value) and the pair's (String 7, Term pair), so one build answered denied against an active grant and another permitted (Invariant 7.1, Operation 17; the older Final Critique 24 finding's next facet; found by GRID)
  foundational: 2026-12-02 — Final Critique 27 — Check 1.3 and Check 5.1 stated the two-readings method Execution Contract Generation acceptance 1 rejects, so a deployment that rewrote or dropped a grant before the auditor's first read passed checks that claim to catch it (Invariant 1.1, Invariant 10.1; found by GRID)
  foundational: 2026-12-02 — Final Critique 27 — a [Grant] call whose read found no active grant matching the pair, losing a concurrent call's commit, had no stated answer, so one build answered the winner's grant id and another storage-failure (Grant concurrency 1, Operation 33, Operation 34, Execution Contract Database 2, Execution Contract Read 4; found by EOS)
- 2026-12-02 — Final Critique 26, a delta round, frozen at 78edc5fc — foundational count 1, not clean
  foundational: 2026-12-02 — Final Critique 26 — Check 3.1 named only a [Grant] and Check 3.3 only a [Revoke] in their window between the auditor's reading and the auditor's [Permitted] call, and neither named which came first, so an auditor who called first and read after met the other action in the window and a conforming run failed the check (Operation 17, Operation 18, Invariant 7.1; found by the blind second triage's own hunt)
- 2026-12-02 — Final Critique 25, a delta round, frozen at 5a618f66 — foundational count 1, not clean
  foundational: 2026-12-02 — Final Critique 25 — Check 3.1 and Check 3.3 stated no window between the auditor's reading of the grant records and the auditor's [Permitted] call, so a [Grant] or a [Revoke] of the pair's grant committing between them made a conforming run fail the check (Operation 17, Operation 18, Invariant 7.1; Check 3.2 already carried its window)
  foundational: 2026-12-02 — Final Critique 25 — Operation 1 recorded a grant and no rule gave it the call's subject reference and action scope (State 2 only has a grant carry some), so one build recorded the pair the call carried and another any well-formed values, and `permitted(a, s)` after `grant(a, s)` answered two ways (Operation 33, Operation 17; found by the Permissions build's lowering)
- 2026-12-02 — Final Critique 24, a delta round, frozen at 8dfcf02a — foundational count 1, not clean
  foundational: 2026-12-02 — Final Critique 24 — String 7 counted no form of the pair's inputs, so a subject reference over the string cap as the call carries it and within it as the seam leaves it (Execution Contract Logic confinement 13) answered denied by String 7 while an active grant matched it (Invariant 7.1, Operation 17), and two builds counted it two ways
- 2026-11-30 — Final Critique 23, a delta round, frozen at ae9a3a84 — foundational count 0, clean
- 2026-11-28 — Final Critique 22, a delta round, frozen at 0e583c83 — foundational count 0, clean
- 2026-11-28 — Final Critique 22, a delta round (diff base 16929f26, 27 labels: the reach of Final Critique 21's settle and of 618ba8c3, which named the Check signature Permitted), one reader (Linus opencode/minimax-m3; GRID and EOS not run; the Claude reader off), frozen at 0e583c83 — foundational count 0 after the blind second triage, clean, no sample (Linus held one foundational Kind A: that Operation 11 is satisfied vacuously by a retried revoke or a revoke of an id that names no grant, so one build answers ok and another not-known. Refuted by both triages: Operation 9 answers not-known for an id naming no grant, Operation 10 answers not-active for a grant whose status equals revoked, the refuses line lists both, and Revoke persistence 3 has the caller read not-active from a retry as the revocation standing; Operation 11 cites Operation 10 and binds the calls those two admit, and his cure would answer not-known for a revoked grant against Operation 10. Linus's refining items: the subject reference and the actor id as two names refuted (the Subject Reference entry and Term pair state the tie), the lower-case "(subject, scope) pair" in prose refuted (Casing 3), and the Lampson line's object and right collapsed into one action scope cured as wording, one sentence added to it. The blind second triage's own hunt found the Needs paragraph's unqualified "Follow-up 2", cured to Bonds Follow-up 2, and the shortcut line the rename left for the old signature name, kept and placed rhetorical, since the Ledger's earlier entries and the formal line still name that bracketed word and the linter reads it with no registry line as dangling. The checker's four acronym hits (FDA, AC, ISO, IEC) placed no defect, each glossed at first use)
- 2026-11-28 — Final Critique 21, a delta round (diff base 99f2dd54, 5 labels: Invariant 9.2, Composition note 4, Composition note 5, Check 2.1 and Check 3.2, the reach of Final Critique 20's settle and of the grammar sweep since), one reader (Linus opencode-go/beam-free; GRID and EOS not run; the Claude reader off), frozen at 16929f26 — foundational count 0 after the blind second triage, clean, one sample (Linus held one foundational: that a grant live at an instant but not active there, a revoked grant with a future revocation instant or a suspended one, would put a grant in Check 2.1's reconstruction that Invariant 9.2 does not let stand active. Refuted by both triages: the state is not reachable, since State 1 gives two statuses and no suspension, State 5 stamps revocation instant from the injected now in the call that Operation 11 stands in revoked, and State 3, State 11 and Invariant 2.2 keep it so, which makes a grant live at an instant exactly when it stood in active there; his proposed converse invariant would restate those rules. The blind second triage's own hunt found Check 3.2's "matching active grant" open to an auditor who reads status after a later revoke; a second Opus call placed it refining B, not foundational, since Check 3.2 tests Operation 17, which limits an answer when it is given, and Term live at an instant bars reading the past from status; cured as wording: Check 3.2 now says the permitted answer is the one the auditor's [Check] call returns with no [Revoke] between the call and the reading. The checker's four acronym hits (FDA, AC, ISO, IEC) are false hits, each glossed at its first use)
- 2026-11-28 — Final Critique 20, a delta round (diff base 1d57d1e5, 2 labels: Term need follow-up and Composition note 5, the reach of the follow-up bond kind ad8745b8 and the Login dissolve 129a1ad2, with the Needs paragraph and the Term cited line they changed), one reader (Linus opencode/beam-free; GRID and EOS not run; the Claude reader off), frozen at 99f2dd54 — foundational count 0 after the blind second triage, clean, no sample (Linus held two foundational: that a refused grant cannot undo an irreversible followed action (Execution Contract Undo 1 against Bonds Follow-up 5), and that Composition note 5 gives an app a record it cannot own (Two kinds). The first refuted by both triages: "undoes" is the same-transaction rollback of Database 1 and Bonds Follow-up 1 and 5, the followed action commits nothing, Undo 1 to Undo 4 govern an action's own undo on its own page, and whether a follow-up may follow an irreversible action is the bond kind's, so the atom's behaviour is one in every build. The second placed refining by both: an app keeps the record in an atom's records it chooses (Atom interface 1, Conformance 9) and "own" is the obligation sense Composition note 2 through 4 use, so no two builds differ, but the note said the composing pattern owns a record it cannot, cured as wording: it owns the writing of the record (Deprovisioning 5); Linus's "audit substrate" cure was refused as a layer no app has. Refining cured, found by the blind second triage: Term terms still listed action scope as the page's own term after the dissolve moved its definition to Declarations (Term cited), dropped from the list; the Action Scope field entry stays as the record's field card. The Needs paragraph's restatement of Bonds Follow-up 1, 2, 5 and 6 placed rhetorical and left, as its citations keep one owner. The checker's four acronym hits placed no defect, each glossed at first use)
- 2026-11-27 — Final Critique 19, a delta round (diff base 4151edcc, 7 labels: Deprovisioning 4 and 5, String 1 and 5, Capability requirement 7, Composition note 5 and External check 3, the reach of the grammar batch 4c409f2e and of the Execution Contract's Logic confinement 16 rewording), one reader (Linus opencode-go/beam-free; GRID and EOS not run), frozen at 1d57d1e5 — foundational count 0 after the blind second triage, clean, no sample (Linus held two foundational Kind A: String 1 against String 5 on a whitespace-only input, and Capability requirement 7 against Execution Contract Logic confinement 16 on an id supplied to two calls whose writes fail; both refuted by both triages, since String 5 gives the atom its test for blank (Operation 4, 5; GRACE-lang Term blank) while String 1 and Operation 21 and 22 govern matching, so every call answers a whitespace-only input the same under either reading, and Capability requirement 7 cites Logic confinement 16, which binds the deployment in full and itself lets a specification's own id-names-no-record-held rule stand beside it and forbids restating it; its one refining item, "for each [Grant] call" against "admitted", left as the corpus's form of the requirement (Assignment, Capability, Cart, Category), no cure owed, the blind second triage's narrower wording ("that records a grant") failing against Logic confinement 16, which counts a call whose write fails; one refining item of the blind second triage's, that no rule makes the removal record Deprovisioning 5 gates and External check 3 reads, cured in Composition note 5, which now owns the record with the sweep; the checker's four acronym hits were false, each glossed at first use)
- 2026-11-26 — Final Critique 18, a delta round (diff base b54aa06c, 1 label, String 8, and the case row, the Not Known entry and the NIST line its settle wrote), one reader (Linus opencode-go/beam-free; GRID and EOS not run), frozen at 4151edcc — foundational count 0 after the blind second triage, clean, no sample (Linus held one foundational Kind A: String 8 against Execution Contract Input 2 and Input 3 on a grant id that is over the cap or not a string; refuted by both triages, since Input 2 ends "one that states its own answer for an input keeps it in place of this one" and Input 3 answers invalid-request "unless the specification states its own answer for that input, which stands in place of this one", so String 8 is that answer and the refuses line lists no invalid-request; its two refining items refuted, the lower-case "or" in String 8 being English (GRACE-lang Casing 3) and the NIST line framing AC-3 as the composing pattern's obligation as spec-format's Standards references item asks, and its rhetorical item left; the checker's four acronym hits were false, each glossed at first use)
- 2026-11-26 — Final Critique 17, a delta round (diff base 65987fe9, 1 label, String 8, and the text its settle wrote), one reader (Linus Claude Sonnet 5.5; GRID and EOS not run), frozen at b54aa06c — foundational count 1 after the blind second triage, cured, not clean, no sample (Linus counted 0 and held its three questions, and the blind second triage, one cold Opus subagent, placed one foundational Kind A that Linus had held: a grant id that is not a string, which Execution Contract Input 3 answers invalid-request unless the specification states its own answer, while Operation 9 answers not-known for an id naming nothing and [Revoke] lists no invalid-request arm, so two builds answer differently, the shape Final Critique 16 settled for the over-length id; String 8, the row and the Not Known entry now read a grant id over the string cap or not a string as naming no grant, as Category, Comment and Gift Card word the same case; Linus's three refining and two rhetorical reports refuted but the NIST line's AC-3 claim, which overstated the atom's role and now reads that the composing pattern enforces what the atom decides)
- 2026-11-26 — Final Critique 16, a delta round (diff base 4b89d32b, 9 labels), one reader (Linus opencode-go/beam-free; GRID and EOS not run), frozen at 65987fe9 — foundational count 1 after the blind second triage, not clean, no sample; Linus counted 0 and held its three questions, and the blind second triage (one cold Opus subagent) placed one foundational Kind A that no rule of the page or the Execution Contract answers: [Revoke]'s grant id over the string cap (Input 2 answers invalid-request, the refuses line lists none), cured by String 8 and the not-known table row; the checker's one true hit (SP unglossed) cured; Composition note 1, which restated Execution Contract Conformance 9, deleted to it (the blind second triage's refining, outside the reach)
- 2026-11-25 — Final Critique 15, a delta round (diff base c3a23fde, 106 labels), one reader (Linus opencode/beam-free; GRID and EOS not run), frozen at 4b89d32b — foundational count 0 after the blind second triage, clean, no sample
- 2026-11-20 — Final Critique 14, a delta round, frozen at c3a23fde — foundational count 0 after the blind second triage, clean, no sample

## Retired labels, as the Ledger said them

- retired labels: Operation 35, retired 2026-11-28 when the action's entry took the name its signature gives, listed with the others in [the history](permissions.hist.md).
