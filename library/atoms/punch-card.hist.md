---
title: Punch Card — history
nav_exclude: true
search_exclude: true
---

# Punch Card — history

The dated record of how [Punch Card](./punch-card.idd) got here, moved out of the spec on 2026-11-16 because a reader does not need it to use the spec today. Everything smaller is in `git log -- atoms/punch-card.md`.

## Deleted rules

The spec's tombstones: each `Deleted:` line under the heading its rule stood under on the page. A tombstone carries no obligation, and its label stays reserved (GRACE-lang Hard invariant 25 and Hard invariant 27).

### What it keeps › Card Id

```
Deleted: Identity 10. Execution Contract Logic confinement 22 owns it.
```

## Decisions

- **2026-11-13 — Drafted through the Grace connector mirroring Gift Card, for GitHub user scottromack.** *Chose:* a punch card that collects one stamp per purchase toward a goal of five and is redeemed at the goal for one free item (the submitter, 2026-11-12: "one stamp per purchase, ten for a free item"); the goal the deployment's, five where none is declared, copied onto the punch card at issue (Capability requirement 5, Operation 2, Invariant 2.2); a redeem that empties the punch card and counts the redemption, so one punch card serves a customer for good (Operation 13, Operation 14); a card id for the shop's records beside a random card code its holder presents (Identity 1 through 5, Operation 18). *Over:* a punch card used up at its first redemption (a stored used-up state and a new punch card per free item, where the stamps at zero already say empty); a stamp on a full punch card rolling into the next five (one call would mean two things, and a free item could go unclaimed); a goal read from the deployment on every call (a changed setting would move a customer's finish line). *Because:* the EOS test keeps one freestanding concept, a count raised to a goal and traded, and names an owner for everything a shop layers on it (Non-goal 1 through 13); as simple as possible without losing fidelity keeps three stored numbers and no status.

- **2026-11-28 — The record carries a digest of the card code, never the card code (Final Critique 7, a delta round, the blind second triage's one foundational finding).** *Chose:* the punch card carries a card code digest the seam computes (Execution Contract Logic confinement 8), State 3 forbids storing the card code, [Issue] answers the live card code once, and [Check Stamps], [Stamp] and [Redeem] find the punch card by the digest of the code they present (State 1, Identity 2 through 5, 7 and 9, Operation 1 and 20, Invariant 2.1, Capability requirement 10), as Gift Card did in its Final Critique 5 (2026-11-23). *Over:* the card code stored as supplied, with the record reading as the bearer secret in Identity 3 through 5 (a database dump would hand out every punch card, since the card code stamps and redeems); a digest answered to the shop's back office by [Read] (Operation 20 keeps it from the shop's records as well). *Because:* Execution Contract Logic confinement 21 has no clause letting a specification keep a live bearer secret, and the page's own opening says whoever holds the code collects the stamps and claims the free item.
