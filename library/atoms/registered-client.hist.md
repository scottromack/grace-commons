---
title: Registered Client — history
nav_exclude: true
search_exclude: true
---

# Registered Client — history

The dated record of how [Registered Client](./registered-client.idd) got here, moved out of the spec because a reader does not need it to use the spec today. Everything smaller is in `git log -- library/atoms/registered-client.idd`.

## Decisions

- **2026-12-23 — Drafted as the atom that keeps an app's registered clients and the agent each acts as for a person.** *Chose:* a client naming its name and its redirect addresses under a client id the host allocates; a pairing naming, for one client and one person, the one agent the client acts as, a repeated pair answering ok and another agent answering already-paired; no action that removes either, so a restart or a deploy leaves both. *Over:* the clients and their agents kept in Shared Todo's own table (Shared Todo App permission 101, Scott 2026-12-21 9:02 AM Central), or an atom that also owns the sign-in's calls, which would need Delegation and Capability, both done, to declare follow-up needs. *Because:* Scott, 2026-12-22 10:31 PM Central ("the assistant's sign-in is an atom", unit 3 of the drain), and his map of the same day, all is atoms unless it is an app; the predesign is council rounds/side/assistant-sign-in/predesign.md.

## Gate history

- last gate: 2026-12-23 — Final Critique 2, a delta round, frozen at d4dc8e92 — foundational count 0, not clean
- last gate: 2026-12-23 — Final Critique 1, a full round, frozen at 7c465667 — foundational count 1, not clean
  - foundational: 2026-12-23 — Final Critique 1 — Pair's person and agent were actor ids held with no rule telling the seam's canonical form (Execution Contract Logic confinement 13) from the exact comparison of an id (Logic confinement 22), so one build answered already-paired for one person spelled composed and decomposed and another recorded two pairings; cured by Term reference naming person and agent as references canonicalized at the seam, and Capability requirement 1 citing both rules
- last gate: none
