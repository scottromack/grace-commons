---
title: Gift Card — history
nav_exclude: true
search_exclude: true
---

# Gift Card — history

The dated record of how [Gift Card](./gift-card.idd) got here, moved out of the spec on 2026-11-16 because a reader does not need it to use the spec today. Everything smaller is in `git log -- atoms/gift-card.md`.

## Decisions

- **2026-10-30 — Drafted through the Grace connector from the maintainer's interview, mirroring Cart.** *Chose:* a plain gift card, loaded once and spent down (the maintainer, 2026-10-30: "it is a simple gift card concept"; "it is loaded once and used"); a card id for the seller's records beside a random card code its holder spends with (Identity 1 through 4, Operation 16); a spend taking exactly the amount asked or refused (Operation 11, Invariant 4.1); no reload, split, transfer, refund to a gift card or cancelling, which the maintainer placed in a loyalty card system, and no expiry or fee (Non-goal 1 through 7); the card cap the deployment's, per currency (Capability requirement 6), the $500 consumer cap the maintainer named appearing in the examples. *Over:* a gift card named by its code alone, as Capability's token names a capability (the seller's records would carry the secret that spends the gift card); a spend taking what is left when the amount is over the balance (one call would mean two things); a stored used-up state (a balance of zero already says it). *Because:* the EOS test keeps one freestanding concept, a value spent down, and names an owner for everything a store layers on it (Non-goal 1 through 15); with nothing raising a balance and every spend exact, a balance is always the value less the spends an auditor reads from the gift card's versions (Execution Contract Database 5).

- **2026-11-23 — The record carries a digest of the card code, never the card code (Final Critique 5, a delta round, Linus's one foundational finding).** *Chose:* the gift card carries a card code digest the seam computes (Execution Contract Logic confinement 8), State 3 forbids storing the card code, [Issue] answers the live card code once, and [Check Balance] and [Spend] find the gift card by the digest of the code they present (State 1, Identity 2 through 4, 6 and 8, Operation 4 and 16, Invariant 3.1, Capability requirement 12), as Invitation did in its Final Critique 11 and Session by its unit of 2026-11-21. *Over:* Logic confinement 21 left to a deployment's reading (a database dump would hand out every unspent gift card, since the card code spends); a digest answered to the seller's support desk by [Read] (Operation 16 now keeps it from the seller's records as well). *Because:* Execution Contract Logic confinement 21, written 2026-11-19, has no clause letting a specification keep a live bearer credential; the 2026-10-30 entry already refused to let the seller's records carry "the secret that spends the gift card" (a gift card named by its code alone), and the digest keeps that refusal in the records themselves.

## Deleted rules

The spec's tombstones, moved here from the page: each `Deleted:` line byte for byte and in the page's order, under the heading it stood under there. A tombstone carries no obligation, and each still reserves its label: no rule of [Gift Card](./gift-card.idd) may carry it again.

### Left to others › Composition notes

```
Deleted: Composition note 2. Term amount owns it: a [Spend] takes no currency, and an amount is in the gift card's currency.
```

### What it keeps › Card Id

```
Deleted: Identity 11. Execution Contract Logic confinement 22 owns it.
```

## Gate history

Each round's `last gate:` entry as the Ledger held it until 2026-11-30, newest first. The Ledger now names the last round and its count, with each foundational finding on its own line (unit `library: retired labels in every Ledger, one form of last gate`).

- 2026-11-30 — Final Critique 15, a delta round, frozen at e50667c0 — foundational count 2, not clean
  foundational: 2026-11-30 — Final Critique 15 — a card code is no record, so Execution Contract Input 2's guard against a cap a stored value exceeds cannot see a card code's length, and a deployment that lowered the string cap under the length of a card code it had already supplied made Operation 7 answer not-known for a gift card that exists, two conforming deployments answering one spend differently; cured so Capability requirement 15 holds every card code the deployment has supplied, not only those it supplies, to the cap
  foundational: 2026-11-30 — Final Critique 15 — Capability requirement 13 let a deployment declare any string cap above zero while Capability requirement 15 and Capability requirement 4 obliged every supplied card code to be both within the cap and at least 64 bits of random material, which no code of under four Unicode code points carries, so a cap of three obliged the impossible; cured so Capability requirement 13 permits the declaration only if the code length floor, four code points, does not exceed it
- 2026-11-30 — Final Critique 14, a delta round, frozen at ae9a3a84 — foundational count 1, not clean
  foundational: 2026-11-30 — Final Critique 14 — the pattern treats a card id and a card code as strings (the string cap, Operation 14, Operation 7's row, Capability requirement 12, 15 and 16) but Term card id and Term card code say "value", so a seam that supplied a non-string id or code made Operation 14 and Operation 15 oblige opposite answers to one read, and a stored non-string code kept Operation 7 from firing on a presented one; cured so both terms say string, which gives Capability requirement 16 and the rows that say a non-string code names nothing the same ground
- 2026-11-30 — Final Critique 13, a delta round, frozen at 34b46df7 — foundational count 1, not clean
  foundational: 2026-11-30 — Final Critique 13 — Capability requirement 16 forbids the deployment to supply a digest of a card code that is not a string, so the seam's mechanism supplies no result and the call answers state-unavailable, where Operation 7 answers not-known
- 2026-11-30 — Final Critique 12, a full round, frozen at b867826c — foundational count 2, not clean
  foundational: 2026-11-30 — Final Critique 12 — Capability requirement 2 bounds no card code the host allocates, so a code over the string cap names nothing (Operation 7) and its gift card is unspendable for good, where a host that caps the code spends it
  foundational: 2026-11-30 — Final Critique 12 — Capability requirement 12 supplies a digest for a card code that is a string and says nothing of one that is not, so a call presenting 42 answers state-unavailable in one build and not-known in another
- 2026-11-30 — Final Critique 11, a delta round, frozen at 05bf7689 — foundational count 1, not clean
  foundational: 2026-11-30 — Final Critique 11 — Execution Contract's injection paragraph and Error model name no answer for a seam mechanism that supplies no result, so a deployment whose digest is a facility answers state-unavailable, storage-failure or neither, and State 1's card code digest has no pinned failure arm; cured by held replacements to the contract
- 2026-11-30 — Final Critique 10, a delta round, frozen at a6bb2e1b — foundational count 1, not clean
  foundational: 2026-11-30 — Final Critique 10 — Execution Contract's pipeline sentence runs every mechanism after Step 1, while Logic confinement 21 makes the digest the key Step 1 reads by, so a record keyed by a card code digest cannot be read; cured by a held replacement to the contract's injection paragraph
- 2026-11-30 — Final Critique 9, a delta round, frozen at 15fd2698 — foundational count 1, not clean
  foundational: 2026-11-30 — Final Critique 9 — Execution Contract Logic confinement 21's sizing bound (the value's entropy does not exceed the digest's output, counted in bits) names no declared term for either, so two builds read it as binding or as vacuous and State 1's card code digest holds 256 or 160 bits; cured by a held replacement to Logic confinement 21
- 2026-11-28 — Final Critique 8, a delta round, frozen at 5826cae6 — foundational count 0, clean
- 2026-11-28 — Final Critique 8, a delta round (diff base 9b79557b, 3 labels), one reader (Linus opencode-go/beam-free; GRID and EOS not run), frozen at 5826cae6 — foundational count 0 after the blind second triage, clean, one sample (Linus's two foundational claims, both on the grammar batch's edits, were placed not foundational: that Identity 3 and 4 leave open whether a caller digests the card code was placed rhetorical, since the signature takes the card code, Identity 2 and Capability requirement 12 put the digest at the seam, and the Execution Contract states it once in Logic confinement 8; that Capability requirement 5 lost its citation of a term was placed rhetorical by the first triage and refining by the blind one, since Term minor unit stands at line 112 and nothing cites Money, and the blind triage's one refining point, that "gives" and "accepts" are verbs of rules the Term record verbs did not declare, was cured by declaring both; no rule changed; the checker's four hits placed false by the first triage, the blind one reading the Issue case row as a minor miss that two builds cannot differ on, left as it stands)
- 2026-11-27 — Final Critique 7, a delta round (diff base e057eb2c, 9 labels), one reader (Linus opencode-go/beam-free; GRID and EOS not run), frozen at 9b79557b — foundational count 0 after the blind second triage, clean, one sample (Linus's one foundational claim, that two builds could evaluate Operation 14's second clause on a card id that is not a string differently, was placed rhetorical by both triages: the OR is flat and inclusive, so the first clause holds the condition and [Read] answers not-known, and Execution Contract Input 3 lets a specification state its own answer for a malformed id; its refining rating, that no rule states what a presented card code that is not a string yields, was placed rhetorical: Operation 7 states it; its rhetorical rating needs no edit; no cure)
