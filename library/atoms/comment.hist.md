---
title: Comment — history
nav_exclude: true
search_exclude: true
---

# Comment — history

The dated record of how [Comment](./comment.idd) got here, kept out of the spec because a reader does not need it to use the spec today. Everything smaller is in `git log -- library/atoms/comment.md`.

## Deleted rules

The spec's tombstones: each `Deleted:` line under the heading its rule stood under on the page. A tombstone carries no obligation, and its label stays reserved (GRACE-lang Hard invariant 25 and Hard invariant 27).

### What it keeps › The comments

```
Deleted: Identity 7. Execution Contract Logic confinement 22 owns it.
Deleted: Identity 8. Execution Contract Logic confinement 22 owns it.
```

## Decisions

- **2026-11-26 — The atom converted to the bond shape, batch 6 of the converter: it offers the comment id, read by a new [Read Comment], and names no other pattern.** *Chose:* the tree order, every label kept and none renumbered; `Term offer key: key comment id; carried by comments; calls Read Comment` (Bonds Key 9, 10, 26), the comment id declared (Key 18). No action read one comment by its id ([List] takes a target reference), so [Read Comment] answers one (Operation 29, 30) and joins the comment actions, so Operation 4 refuses an id naming no comment; this follows the existence read Opus chose for Condition Register (ae6d2e48). No need: the author and target references are opaque. The owners NOTE and the breakdown say each job, not a pattern. Labelled rules 75 before, 77 after; 550 lines before, 633 after. This history file is new with this unit. *Over:* offering the comment id with no existence read (Key 26). *Because:* unit `atom: Comment, converted` (batch 6, 3 of 5).

## Gate history

Each round's `last gate:` entry as the Ledger held it until 2026-11-30, newest first. The Ledger now names the last round and its count, with each foundational finding on its own line (unit `library: retired labels in every Ledger, one form of last gate`).

- 2026-11-28 — Final Critique 7, a delta round, frozen at 486a3730 — foundational count 0, clean
- 2026-11-28 — Final Critique 7, a delta round (diff base 6fc0bc44, one label, Operation 29, and the changed NOTE of Left to others: the page's rename to .idd), one reader (Linus opencode-go/beam-free; GRID and EOS not run), frozen at 486a3730 — foundational count 0 after the blind second triage, clean, one sample (Linus reported no finding and pressed three cases on Operation 29, a read of a retracted comment, two concurrent readers and a blank or over-cap id, each held; the blind second triage placed nothing foundational and one point only of phrasing, that Operation 29's tail restates Operation 31, rhetorical at most and raised by no reader; the checker's one line, that List answers comments has no term entry projecting it, is the false hit Final Critique 6 and Favorite's Final Critique 6 to 8 placed; no page cure)
- 2026-11-28 — Final Critique 6, a delta round, one reader (Linus opencode/beam-free), frozen at 6fc0bc44 — foundational count 0 after the blind second triage, clean, one sample (Linus's one finding, rated foundational and placed rhetorical, Kind D, by both triages: that the two `Term need key` lines of the Needs section declare one term name twice with different definitions, so a resolver has two declarations to choose between; a need line is no term a resolver binds a name to but a `Term need <kind>:` line of a bond kind, one for each need, two needs here, two lines of the kind `key` told apart by their fields, as every atom that holds two references writes them (spec-format 10a, which names Bonds the owner of the line form), and the page's own Needs sentence says the comment holds two references; his rename of the kind is no form Bonds states; the checker's one line, that List answers comments has no term entry projecting it, is the false hit Favorite's Final Critique 6 to 8 placed, the plural of the Comment entry whose fields carry their own Projection lines; no page cure)
- 2026-11-27 — Final Critique 5, a delta round (diff base 62e7e4d4, 22 labels, the reach of Final Critique 4's settle, the sweeps and Logic confinement 22 since), one reader (Linus opencode/beam-free; GRID and EOS not run), frozen at 40c04769 — foundational count 0 after the blind second triage, clean, one sample (Linus rated nothing foundational and the second triage placed nothing foundational; the settle's own refining cures: a NOTE cited Identity 3 through 8 after Identity 7 and 8 went to Execution Contract Logic confinement 22, so it now cites Identity 3 through 6 and Logic confinement 22; Operation 29 says its text is blank where the comment stands retracted, Operation 31; Capability requirement 8 cites Logic confinement 22; Check 1.6 cites Generation acceptance 1)
- 2026-11-27 — Final Critique 4, a full round, frozen at 62e7e4d4 — foundational count 2, not clean, one sample ([Read Comment] answered a retracted comment's words where the page says a retracted comment shows none, so one call had two answers, and it now answers blank text, Operation 31; a comment id had no canonical form beside the references', so a seam that case-folds one read a different comment, and Identity 7 and 8 with Capability requirement 8 give it the same rule as the references' (as Cart's Final Critique 9 did))
- 2026-11-19 — Final Critique 3, a delta round, one counted reader (Linus opencode-go/minimax-m3), frozen at 23233236 — foundational count 0 after the blind second triage, clean, one sample; the report claimed no foundational and the blind second triage placed none (refuted: Execution Contract Read 6's "Read 5's order" is the specification's own order where one is named, and an added instant is the creation instant on this page, Operation 8; Term comment id is a string); the settle's own refining cures: Operation 19 cites Execution Contract Logic confinement 10 for its tiebreak, Operation 20, Operation 27 and Operation 28 each range over the comments carrying the target reference, as Operation 19 does, and the case-table row and the Term list point at Operation 19's order instead of restating it short; the round read the reach of Final Critique 2's cures (3 labels and the Parent term) by their diff
- 2026-11-19 — Final Critique 2, a delta round, frozen at e3af1687 — foundational count 0, clean, one sample; Operation 27 split in two
- 2026-11-18 — Final Critique 1, frozen at b0af523c — foundational count 2, cured by the settle, not clean, no sample
