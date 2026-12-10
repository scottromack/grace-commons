---
title: Moderation — history
nav_exclude: true
search_exclude: true
---

# Moderation — history

The dated record of how [Moderation](./moderation.idd) got here, kept out of the spec because a reader does not need it to use the spec today. Everything smaller is in `git log -- library/atoms/moderation.md`.

## Decisions

- **2026-11-26 — The atom converted to the bond shape, batch 6 of the converter: it mints no id, offers nothing, needs nothing, and names no other pattern.** *Chose:* the tree order, every label kept and none renumbered. A standing is identified by the item reference alone (Identity 1), one for each item, so it extends the item's record and mints no id (Bonds Key 11); a report is identified by its item reference, reporter reference and flagged instant (Identity 2) and no action acts on one report alone ([Dismiss] clears an item's reports together), so Key 9 asks no minted id of it. No need: the item and person references are opaque. The WHY, an example, the breakdown and both NOTEs say each job, not a pattern. Labelled rules 75 before, 75 after; 578 lines before, 630 after. This history file is new with this unit. *Over:* the drafted standing id offer, the converter's fallback for a record whose description names no id. *Because:* unit `atom: Moderation, converted` (batch 6, 1 of 5).

## Gate history

Each round's `last gate:` entry as the Ledger held it until 2026-11-30, newest first. The Ledger now names the last round and its count, with each foundational finding on its own line (unit `library: retired labels in every Ledger, one form of last gate`).

- 2026-12-09 — Final Critique 5, a delta round, frozen at 0ddb40e3 — foundational count 2, not clean
  - foundational: 2026-12-09 — Final Critique 5 — the Indeterminate outcome section said a flag repeated after a hide records a new report while Operation 29 and the Concurrency section say a hidden posting takes no flag, so one build recorded a pending report on a hidden posting and broke Invariant 1.1 and another wrote nothing; cured by a flag repeated after a hide writing nothing and answering ok (Operation 29)
  - foundational: 2026-12-09 — Final Critique 5 — Capability requirement 7 forbade one now for two flags of one posting by one person while Execution Contract Logic confinement 19 gives every call of one app action one now, so an app action that flagged, dismissed and flagged again either broke the clock rule or recorded two reports of one identity; cured by Capability requirement 7 leaving the calls of one app action to Logic confinement 19 and Composition note 5
- 2026-11-27 — Final Critique 4, a delta round, frozen at 7dd2f3aa — foundational count 0, clean
- 2026-11-27 — Final Critique 4, a delta round (diff base cf9777df, 7 labels), one reader (Linus opencode-go/beam-free; GRID and EOS not run), frozen at 7dd2f3aa — foundational count 0 after the blind second triage, clean, one sample (Linus's one foundational claim, that `a standing carries the item reference` in Operation 10, 12 and 14 could mean any item's standing, was placed rhetorical by both triages: `the item reference` is the call's input, one standing is one item's (Identity 1, State 1), and the page writes the same idiom in Operation 17, 19 and 22; no cure)
