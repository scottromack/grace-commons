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

- 2026-11-30 — Final Critique 1, a full round, frozen at 18f23bf0 — foundational count 7, not clean
  - foundational: 2026-11-30 — Final Critique 1 — No answer 3 put the message beside a form and No answer 5 at the top of the page, so a form's no answer followed by the read's no answer in the tunnel owed two messages where each rule says EXACTLY ONE, and one build showed one and another two
  - foundational: 2026-11-30 — Final Critique 1 — a no answer of an action that is no form's action owed no message, and the check again control lives in the message, so the page was unconfirmed with every control off and no way out
  - foundational: 2026-11-30 — Final Critique 1 — Invariant 1.1 and Unconfirmed 1 barred every action control of an unconfirmed page while the check again control, which calls [Check Again], stands on it, so one build turned check again off and the page could never be read again
  - foundational: 2026-11-30 — Final Critique 1 — No answer 1 showed the page the action was called from and No answer 2 barred the page shown after the action's success, one page for the to-do app's add task, so the Example itself breached No answer 2
  - foundational: 2026-11-30 — Final Critique 1 — an answer arriving after its call met no answer, or while the page was unconfirmed, had no rule, so one build cleared the form and showed the success while the message said the words were kept, and another kept them; the span of unconfirmed also began at the call or at its no answer
  - foundational: 2026-11-30 — Final Critique 1 — the page's message, its timer and the values a form keeps had no lawful owner, since the Execution Contract allows a UI component no local state not derivable from Q; cured by naming the page's view state in the atom, the Contract's replacement held for the maintenance window
  - foundational: 2026-11-30 — Final Critique 1 — the atom carried the words a person reads while the Execution Contract allows only Contact Layer to carry wording for people; the wording is back with its owner, the no answer row of Contact Layer's message table, which Contact Layer owes
- last gate: none
