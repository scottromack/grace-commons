---
title: Todo — history
nav_exclude: true
search_exclude: true
---

# Todo — history

The dated record of how [Todo](./index.md) got here, kept out of the app page because a reader does not need it to use the page today. Everything smaller is in `git log -- library/apps/todo/index.md` from 2026-12-02; before that the path held [Shared Todo as an app](../shared-todo/index.md), whose record is its own history.

## Decisions

- **2026-12-04 — A list shows its open count, and a task carries a note.** *Chose:* read my lists answers each list with the count of the pending tasks Task's Read of it answers with the window of one week (App check 19; a removed task and a done task are not counted, since Task's Read answers no removed task and the count takes the pending tasks alone), a read over Task's Read that adds no rule to any atom; add task carries an optional note to Task's Add and edit task an optional new note to Task's Edit, the Inputs column saying so, and an edit task whose new note is blank leaves the task with no note (Task Operation 80). *Over:* a count kept on the list (List would hold a number another atom's writes change), and a count of every task the list shows (a done task is finished, and the job is what is left to do). *Because:* Scott, 2026-12-03 1:25 to 1:28 PM Central, shown an MVP story list for a personal to-do app: "Take what we can get cheaply and push the rest to future version"; his session chose the open count and the note as the cheap two, and due dates, today and overdue, important, moving a task to another list and a completed view go to 1.1.

- **2026-12-03 — A removed task can be restored: restore task, and delete task asks no confirmation.** *Chose:* an eighteenth action, restore task, which calls Task's Restore after App check 17 (Task's Read Task of the task id answers the list id the call carries; App check 18 answers `not-known` where it does not) and is gated as delete task is (App permission 1, the scope `author`); delete task removes a task and keeps its place, so its row names no on end call; delete list calls List's Delete List alone, whose on end calls take out every task of the list, the removed ones too (Task's Delete List Tasks, now the one action that ends a task id, answering the ids it ended for Ordering's on end call); a removed task keeps its place and is counted, as a done task past its week is (move task, read list); delete task is undone by restore task and restore task by delete task; App answer 3's delete list clause of the same day goes, since delete list's first writing call is now List's Delete List on any list. Delete task asks no confirmation, and delete list keeps its own: the confirm step is for what cannot be undone. *Over:* delete task as final, a re-added copy the only way back. *Because:* Scott, 2026-12-01 8:55 PM Central, relaying G's reply as theirs ("G & I"): "Yes — make the remove action undoable" (assets/design/todo-app.md, "Delete is undoable"). Shared Todo as an app is parked for 1.1 and takes no edit here.

- **2026-12-03 — The page names each action's inputs and answers, so the build guesses none of them.** *Chose:* an Inputs column in the Actions table, each action's inputs by name in the order the call carries them, the session excepted (the five actions called with no session lose the inputs their rows opened with); make list's row names Permissions' Grant twice, once of `author` and once of `member`, two calls; App answer 3 has delete list answer List's Delete List's answer whether or not a Task's Delete ran, so a list with no tasks answers as one with tasks; App check 12 to App check 16 say the reads' joins the rows said only in prose: what each list read my lists answers carries (its list id, name, author and the author's shown name), and read list's tasks, none outside them, their order and what each carries (its place in Ordering's sequence and its completer's shown name). *Over:* the rows' prose, which the first slice's build read by hand: it guessed the inputs, granted only `author` until a call could run twice, and answered delete list on an empty list with a call App answer 3 did not name. *Why:* Scott, 2026-12-03 9:41 AM Central, "pass the slice", on the recommendation that the page say what the build had to guess, so the next slice lowers it by form. Shared Todo as an app is parked for 1.1 and takes no edit here.

- **2026-12-02 — The rules written in GRACE lang, every one read as one tree.** *Chose:* the reviewed draft of the builder's unit `app: Todo's rules drafted in GRACE lang, one tree each, nothing landed` (rounds/side/app-todo-rules-grace-lang/report.md), applied as Scott ruled ("apply", 2026-12-02 7:03 AM Central): 33 rules become 52, each read by the grammar as one tree (0 of 33 before). The page's own words broke GRACE lang's rules (the passive, two obligations in one rule, a parenthesis mid-rule, no record verbs declared, a pronoun). One `Term record verbs` line; 13 rules split, each keeping its label for its first obligation, the others taking the next free number of the family above Todo's and Shared Todo's highest so that 1.1 can merge the two pages with no clash and no retired label reused (GRACE-lang Hard invariant 27): App permission 11 into 11 and 19 to 22, App permission 13 into 13 and 23, App check 1 into 1 and 7, App check 3 into 3 and 8, App check 4 into 4 and 9, App check 6 into 6, 10 and 11, App answer 1 into 1 and 12, App answer 2 into 2, 13 and 14, App answer 3 into 3 and 16, App answer 4 into 4 and 15, App answer 5 into 5, 17 and 18, App answer 6 into 6 and 19, App answer 7 into 7 and 20. Eight `commit nothing` tails go where the Execution Contract covers them (Read 4, Refusal 3; App answer 1's also by Session Operation 20 and Atom interface 1); four stay as rules of their own (App answer 14, 17, 18, 20), whose calls answer no refusal. App permission 17 takes reading A, the link material is what EXCEEDS the material bound, as App permission 16 and Term link material measure it (decided by Scott's session from the page's own rules). The reasons and glosses move to a WHY block under each rule block. Reopen task, added since the draft (685f2c15), is written the same way in App permission 2 and App check 1 and 7. *Over:* leaving the page's wording, which no tool read. *Why:* a rule the grammar cannot read cannot be lowered or checked by form.

- **2026-12-02 — A checked task can be unchecked: reopen task, and No reopen goes.** *Chose:* a seventeenth action, reopen task, which calls Task's Reopen after App check 1 and is gated as complete is (App permission 2, the scope `member`); complete undone by reopen task and reopen task by complete; job 3's check says a checked task can be unchecked and a second check-off of a done task is still refused. *Over:* the answer of 2026-11-25 7:15 PM Central, No reopen (a done task a recorded fact with a week's display life). *Because:* Scott, 2026-12-01 8:26 PM Central: "of course, all ui stuff is undoable." App check 5 and the week a done task is shown stand. Shared Todo as an app is parked for 1.1 and takes no edit here.

- **2026-12-02 — Cut from Shared Todo as an app, for one person.** *Chose:* eleven of Shared Todo's fourteen atoms (Assignment, Invitation and Erasure Tombstone out) and sixteen of its twenty-seven actions (claim, recall, reassign, invite, accept, decline, accept and sign up, sign in with Google, set user name, change password and delete account out), each kept rule word for word but where it named what is out, the labels kept with gaps, and the records Shared Todo would write for the same calls (make list still grants `author` and `member` to the caller), so that 1.1 adds sharing with no migration. *Why:* Scott, 2026-12-01 3:24 PM Central, "my lean right now is a constrained todo app rather than pushing any more dated": three of fourteen atoms were built on 2026-12-01 at about one a day, so the date holds and the app is smaller and real. Shared Todo moved whole to library/apps/shared-todo/ and waits for 1.1.


## Deleted rules

The labels the cut retired, each reserved so that a citation of Shared Todo still names the same rule (GRACE-lang Hard invariant 25 and Hard invariant 27): no rule of [Todo](./index.md) may carry one again.

### The app's permission need

```
Deleted: App permission 5. Invitation is out of the app; Shared Todo as an app keeps the rule.
Deleted: App permission 15. Sign in with Google is out of the app; Shared Todo as an app keeps the rule.
```

### The app's checks and answers

```
Deleted: App check 2. Reassign is out of the app; Shared Todo as an app keeps the rule.
Deleted: App answer 11. Change password and sign in with Google are out of the app; Shared Todo as an app keeps the rule.
```

## Gate history

Each round's `last gate:` entry as the Ledger held it until 2026-11-30, newest first. The Ledger now names the last round and its count, with each foundational finding on its own line (unit `library: retired labels in every Ledger, one form of last gate`).

- 2026-12-04 — Final Critique 9, a delta round, frozen at ceccddfd — foundational count 1, not clean
  - foundational: 2026-12-04 — Final Critique 9 — where two inputs of one call were malformed, the page ordered only edit task's new description and new note, so a finish sign up with a password that is no string and a user name over its cap could answer `invalid-request` or `invalid-user-name`, and an edit task with a malformed task id and a new description over its cap `not-known` or `invalid-description`
- 2026-12-04 — Final Critique 8, a delta round, frozen at 661dd953 — foundational count 1, not clean
  - foundational: 2026-12-04 — Final Critique 8 — an edit task whose new note or new description is malformed or over its cap, on a done task inside its week, could answer Task's `not-editable`, the input's `invalid-note` or `invalid-description`, or `invalid-request`, since Task's rules for the input name a pending task and App answer 9 named no order against them
- 2026-12-04 — Final Critique 7, a delta round, frozen at 3fa842bc — foundational count 0, clean
- 2026-12-04 — Final Critique 6, a delta round, frozen at fd31b55c — foundational count 1, not clean
  - foundational: 2026-12-04 — Final Critique 6 — Credential and Permissions record a reference in the deployment's canonical form while Actor Identity, List, Task and Profile hold an id as supplied, and the page held no id to that form, so under one conforming deployment no sign-up commits and read my lists finds no list
- 2026-12-04 — Final Critique 5, a full round, frozen at f740ebb1 — foundational count 1, not clean
  - foundational: 2026-12-04 — Final Critique 5 — Task's journal need names no stream and the page named none, while Event Log takes the stream from the app at the seam and records it on every event, so one build writes the task events in one stream and another in another, and a rebuilt app splits a task's history
- 2026-12-03 — Final Critique 4, a delta round, frozen at 727a847c — foundational count 2, not clean
  - foundational: 2026-12-03 — Final Critique 4 — request sign up and request reset hand a link out of the deployment and are irreversible (Execution Contract Undo 1), while the page named no action irreversible and gave them an undo sentence, so one render warns and takes a confirmation before the two calls and another does not
  - foundational: 2026-12-03 — Final Critique 4 — finish sign up and finish reset record a password `with no expiry`, while Credential gives a blank expiry the deployment's default expiry (Credential Operation 13, Operation 62), so a password lapses on one deployment and not on another; the cure is the queued unit `atom: Credential's no expiry, and the app's sign-in rows as ruled` (Scott, 2026-12-03 3:22 PM Central)
- 2026-12-03 — Final Critique 3, a delta round, frozen at 67da5841 — foundational count 1, not clean
  - foundational: 2026-12-03 — Final Critique 3 — Jobs 3's check said a checked task can be unchecked by reopen task while it stays crossed out, while reopen task answers `duplicate-active` where another pending task of the list carries its description (Task Operation 64), so two conforming builds could lower acceptance tests that disagree
- 2026-12-03 — Final Critique 2, a delta round, frozen at 120c16d4 — foundational count 2, not clean
  - foundational: 2026-12-03 — Final Critique 2 — Jobs 3's check said a checked task can be unchecked by reopen task with no limit, while App check 7 answers `not-known` past the done task's week, so two conforming builds could lower acceptance tests that disagree
  - foundational: 2026-12-03 — Final Critique 2 — Jobs 1's check said a task the author removes and restores comes back in its place, while read list shows a done task only inside its week (App check 13), so a done task restored past its week was promised back and not shown
- 2026-12-01 — Final Critique 1, a full round, frozen at cdcedca5 — foundational count 2, not clean
  - foundational: 2026-12-01 — Final Critique 1 — the rows of finish sign up and finish reset named no issued_by_ref and no session duration for Session's Issue, which Bonds Follow-up 8 owes the Actions table, so a build lowered from the rows called Issue with a blank issued-by reference and every finish sign up and finish reset failed
  - foundational: 2026-12-01 — Final Critique 1 — a pending task's blank completer was an actor id Read Profile answers none for, so every pending task of read list carried the shown name `a former member` in one build and no shown name in another
- last gate: none
