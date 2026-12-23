---
title: Scheduled Publish — history
nav_exclude: true
search_exclude: true
---

# Scheduled Publish — history

The dated record of how [Scheduled Publish](./scheduled-publish.idd) got here, moved out of the spec because a reader does not need it to use the spec today. Everything smaller is in `git log -- library/atoms/scheduled-publish.idd`.

## Decisions

- **2026-12-23 — Drafted as the atom that keeps the instant an item is to go out, in its smallest version.** *Chose:* a schedule naming an item by a reference the atom reads nothing in, with one publish instant; Schedule, Cancel and Read as Due Date's Set, Clear and Read; Due answering every schedule whose instant now does not precede, earliest first; no action that publishes, so the composing pattern publishes through the atom that keeps the item and cancels the schedule. *Over:* a publish instant kept on Post (Post's Non-goal 7 declines it), or an atom that publishes, which would call another atom. *Because:* the timed atom of the unit `council: one atom, timed, the short way` (Scott, 2026-12-22 15:01Z; the pick by the rule of rounds/escalations.md 2026-12-23 15:33Z): the smallest atom the library lacks that the forum needs (working-ideas/forum-demo.md, deferred 1.1); the predesign is council rounds/side/one-atom-timed/predesign.md.

## Gate history

- last gate: none
