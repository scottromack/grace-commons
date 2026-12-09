---
title: Due Date — history
nav_exclude: true
search_exclude: true
---

# Due Date — history

The dated record of how [Due Date](./due-date.idd) got here, moved out of the spec because a reader does not need it to use the spec today. Everything smaller is in `git log -- library/atoms/due-date.idd`.

## Decisions

- **2026-12-07 — Drafted as the atom that keeps the day an item is due, a calendar date with no time of day and no place.** *Chose:* one due day per item, keyed on an item reference the atom reads nothing in, set, cleared and read; the due day a calendar date in the date range; no comparison with now, which is left to the pattern that knows the reader's place and reads the day there through Calendar Time. *Over:* a due date on Task, which Task Non-goal 11 declines; a due instant, which fixes the day's end in one city; and an atom that answers today and overdue itself, which would need a place it does not hold. *Because:* Scott's scope for the to-do app's next module (2026-12-03 1:25 PM Central): "due dates with a today view and overdue flagged (one new idea, likely a small Due Date atom, and two reads)"; and Scott, 2026-12-07: "Let's fast track the full todo app." Passed by Scott, 2026-12-07 2:03 PM Central ("yes to all"), landed by the unit `app: due dates, important, moving tasks and a completed view`.

## Gate history

- last gate: 2026-12-08 — Final Critique 2, a delta round, frozen at 5f470aa2 — foundational count 1, not clean
  foundational: 2026-12-08 — Final Critique 2 — no rule answered a blank due day, which Execution Contract Input 1 leaves to the specification, so one build refused it as invalid-date and another recorded a due date with no due day, breaking State 1
- last gate: 2026-12-07 — Final Critique 1, a full round, frozen at ebc2cceb — foundational count 0, clean
- last gate: none
