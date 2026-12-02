---
title: Todo — history
nav_exclude: true
search_exclude: true
---

# Todo — history

The dated record of how [Todo](./index.md) got here, kept out of the app page because a reader does not need it to use the page today. Everything smaller is in `git log -- library/apps/todo/index.md` from 2026-12-02; before that the path held [Shared Todo as an app](../shared-todo/index.md), whose record is its own history.

## Decisions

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

- last gate: none
