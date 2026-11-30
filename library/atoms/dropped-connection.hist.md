---
title: Dropped Connection — history
nav_exclude: true
search_exclude: true
---

# Dropped Connection — history

The dated record of how [Dropped Connection](./dropped-connection.idd) got here, moved out of the spec because a reader does not need it to use the spec today. Everything smaller is in `git log -- library/atoms/dropped-connection.idd`.

## Decisions

- **2026-11-30 — Split out of Contact Layer as an optional atom, the person driving the check.** *Chose:* one state of a page, unconfirmed, from a no answer until a read of the page answers; while it lasts the page's actions are off and nothing is sent; one control, check again, calls the page's read; one timer, the reply window, 10 seconds by default; the form keeps what the person typed until a success. *Over:* Contact Layer's cluster of fifteen rules with three timers (the reply window, a re-read within one window, a re-read every window after) and an out of date notice, which four rounds running found the next edge of; and composing Recoverable Invocation for the wait. *Because:* Scott ruled on 2026-11-30 at 3:49 in the afternoon Central, answering the council's ask of 21:39Z: "Yes. Approve the split, the simpler person-driven rules, and the name Dropped Connection." and "Proceed with the split, the four-rule version, and the name." On the window, 4:05 in the afternoon: "well on the new server it is ms. vs. seconds." No wait is left but one timeout, so nothing composes Recoverable Invocation.
