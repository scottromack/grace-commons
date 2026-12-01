---
title: Dropped Connection — history
nav_exclude: true
search_exclude: true
---

# Dropped Connection — history

The dated record of how [Dropped Connection](./dropped-connection.idd) got here, moved out of the spec because a reader does not need it to use the spec today. Everything smaller is in `git log -- library/atoms/dropped-connection.idd`.

## Decisions

- **2026-11-30 — Split out of Contact Layer as an optional atom, the person driving the check.** *Chose:* one state of a page, unconfirmed, from a no answer until a read of the page answers; while it lasts the page's actions are off and nothing is sent; one control, check again, calls the page's read; one timer, the reply window, 10 seconds by default; the form keeps what the person typed until a success. *Over:* Contact Layer's cluster of fifteen rules with three timers (the reply window, a re-read within one window, a re-read every window after) and an out of date notice, which four rounds running found the next edge of; and composing Recoverable Invocation for the wait. *Because:* Scott ruled on 2026-11-30 at 3:49 in the afternoon Central, answering the council's ask of 21:39Z: "Yes. Approve the split, the simpler person-driven rules, and the name Dropped Connection." and "Proceed with the split, the four-rule version, and the name." On the window, 4:05 in the afternoon: "well on the new server it is ms. vs. seconds." No wait is left but one timeout, so nothing composes Recoverable Invocation.
- **2026-12-01 — The four rules Scott approved, and the labels that carry them.** Scott approved four rules in plain words on 2026-11-30 at 3:49 in the afternoon Central; a rule says one thing (GRACE-lang), so the page holds them as more labels. No reply in the reply window shows the message, stays on the page and never shows success: Term no answer, Term reply window, No answer 1, 2, 3, 5 and 9, No answer 10 and Invariant 1.3. What the person typed is kept: Invariant 1.2. Until the page has been read fresh nothing is sent and the buttons show as off: Term unconfirmed, Invariant 1.1, No answer 8, Unconfirmed 1 and 4. The message has one check again control and a fresh read clears it: No answer 6 and 7, [Check Again], Unconfirmed 2, 3 and 5. The wording put to him said 30 seconds; the window became 10 seconds on his word of 4:05 the same afternoon. (GLM's review of the page, relayed by Scott at 5:20 in the afternoon, item 7.)

## Gate history

Each round's `last gate:` entry as the Ledger held it until 2026-11-30, newest first. The Ledger now names the last round and its count, with each foundational finding on its own line (unit `library: retired labels in every Ledger, one form of last gate`).

- last gate: none
