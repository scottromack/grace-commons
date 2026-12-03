---
title: Todo as an app
audience: common
nav_exclude: true
---

# Todo as an app

<details markdown="block">
<summary>Table of contents</summary>
1. TOC
{:toc}
</details>

## What it is

Todo is an app for one person: a person keeps lists of to-dos in their own order of priority and checks them off; a second check-off is refused and who did it is saved. A person signs up with an email and an emailed link, signs in with a password, and sets a forgotten password again by an emailed link. It is built from eleven atoms wired by their own need and offer lines and two bond instances, with no glue. It is cut from [Shared Todo as an app](../shared-todo/index.md), which waits for 1.1 and adds sharing to it; the records Todo writes are the records Shared Todo writes for the same calls, so 1.1 needs no migration.

<details markdown="block">
<summary>WHY</summary>

The app is the 1.0 target (Scott, 2026-12-01 3:24 PM Central, cut from the target of 2026-11-21 to 2026-11-25): one whole app built from the tree, end to end. Every need of its atoms but three meets exactly one offer of its atoms, so the bonds form and the app writes nothing for them ([Bonds](../../bonds.md), Bond 8); the two needs that meet several offers are the two bonds the app writes (Bond 7), and the third, Permissions' follow-up need, meets none, so nothing follows (Bonds Follow-up 6).

</details>

## Jobs

Each job has one acceptance check, the test that says the app does it.

1. **Keep work in priority order.** Check: the author reads the list in the author's order; a task the author removes and restores comes back in its place, and read list shows it there unless it is a done task past its week (App check 13).
2. **Know who is on what.** Cut with claim, recall and reassign; Shared Todo as an app keeps it for 1.1.
3. **Know what is done and by whom.** Check: a completed task shows its completer and stays crossed out a week; a checked task can be unchecked by reopen task while it stays crossed out, and past its week reopen task answers `not-known` (App check 7); a second check-off of a done task is still refused. Task refuses it for complete inside the week, and the app answers `not-known` for it past the week (App check 7); the app answers `not-known` for move (App check 5 inside the week, App check 7 past it).
4. **Keep it the author's list.** Check: a non-author's rename, delete list, add, edit, reorder, delete or restore is refused.
5. **See my lists.** Check: after sign in, a person sees every list they may read, their own included, by its name and its author, and no other list.
6. **Join and come back.** Check: a person signs up by an email and the link mailed to it, and signs in by a password; on sign in, an email no person holds is answered as a wrong password is (App answer 2); and a forgotten password is set again by a mailed link, which ends every session of the person.

## Atoms

Eleven, each used as it stands:

- **[Task](../../atoms/task.idd)** — the tasks of a list: add, edit, complete, reopen, delete and restore; mints the task id; saves the completer; keeps a removed task, in its place, until its list ends.
- **[List](../../atoms/list.idd)** — makes a list, mints its list id, holds its name and its author.
- **[Ordering](../../atoms/ordering.idd)** — one list's sequence: the author's order of priority, a new task at the bottom.
- **[Permissions](../../atoms/permissions.idd)** — who may do what on a list: grant, revoke, permitted, and the read of every grant that read my lists filters to the caller's.
- **[Actor Identity](../../atoms/actor-identity.idd)** — who someone is; offers the actor id the app's actions carry.
- **[Session](../../atoms/session.idd)** — who is calling; mints the session id.
- **[Credential](../../atoms/credential.idd)** — the proof checked at sign-in: a password and the one-use links.
- **[Event Log](../../atoms/event-log.idd)** — the history: the journal of task events.
- **[Profile](../../atoms/profile.idd)** — who a person is to other people: their email and optional user name under their actor id, found by email.
- **[Notification](../../atoms/notification.idd)** — the record of each mailed link, naming only its kind; the mail itself is the transport's.
- **[Dropped Connection](../../atoms/dropped-connection.idd)** — what the render does when a call gets no answer: one message beside the form, the typed words kept, and nothing sent from the page until the person taps Check again and the page's read answers inside the reply window.

Contact Layer is no atom of the eleven: every app's render takes its own copy of the Contact Layer atom, whose page frame, page map and messages give the render its wording and the outcome it shows for each call's answer, and the app's actions, checks and answers on this page are what the render maps; it adds no call to the app.

Not in the app (the design of 2026-11-24): Capability (Permissions covers sharing), Party Identity (a team is a Permissions group in the first version), Restorable Delete (Task's plain delete in the first version); and, cut for 1.1 with the actions that call them (the design of 2026-12-01), Assignment, Invitation and Erasure Tombstone, which [Shared Todo as an app](../shared-todo/index.md) keeps. Every call of the atoms that no row, check or answer of this page names is left to no action of this version, and these on purpose: Notification's Deliver, Fail and Expire (the transport's outcome is not recorded in this version, so every notification stands pending; the transport is a stand-in, `demos/todo/CORNERS.md`). The app's own actions mint the actor id of a person and register the person's credentials (request sign up), each actor id minted before a credential names it (App permission 6, App permission 8). No action takes a grant back, and a deleted list's grants reach nothing.

## Bonds

Bond kinds are [the bonds page](../../bonds.md)'s, one source; this app names the one instance it writes and defines no kind.

The [connector diagram](./connections.md) draws these bonds and the glue below, generated from the atoms' need and offer lines and never drawn by hand.

Every need of the eleven atoms but three meets exactly one offer of the eleven, and that offer serves it with nothing written (Bond 8): the list id needs by List's offer and the actor id needs by Actor Identity's (Profile's need among them). Profile offers nothing. Task's journal need meets the one journal offer, Event Log's, so the one Event Log serves it with nothing written (Bond 8, Bond 9 and journal 8). Permissions' follow-up need meets no follow-up offer of the eleven, so the app makes no follow-up call for it (Bonds Follow-up 6). Session's follow-up need meets one follow-up offer of the ten, Credential's verify, so every verify answering verified, in any action of the app, is followed by Session's Issue of the principal and the credential id the answer carries, the app supplying `shared todo` as the issue's issued_by_ref, in the verify's transaction, with nothing written (Bonds Follow-up 1, Follow-up 2, Follow-up 8): a session opens only so. Where an action verifies a link (finish sign up, finish reset), the session that follows pairs on the link's credential, and the link's Revoke in the same action ends it (Bonds Key 3), so a link leaves no session standing. Session's credential id need meets Credential's key offer, so a session pairs on the credential it was issued after, and a credential's Revoke ends its sessions (Bonds Key 3): finish sign up, request reset and finish reset call Credential's Revoke, and the on end call follows in each; where the deployment revokes a credential outside the app, the deployment makes the on end call there (App permission 10). Ordering's item need is keyed on `opaque`, so it meets every key offer of the app's atoms (list id, task id, actor id, session id, credential id, notification id): an ambiguous need, served by the first instance below. Notification's key need is keyed on `opaque` too, so it meets the same six offers: an ambiguous need, served by the second, so a notification names the person a link is mailed to.

Term record verbs: gate, serve, supply, mint, call, declare, draw, confirm, answer, carry, hand, commit.

```
Bond instance 1: Task's key offer of task id MUST serve Ordering's key need that pairs entries (Bonds Bond 7).
Bond instance 2: Actor Identity's key offer of actor id MUST serve Notification's key need that pairs notifications (Bonds Bond 7).
```

Cascades written: none; the cascade of delete list below is the atoms' own on end calls, not a line of this page. Delete list calls List's Delete List, which ends the list id, so Task's Delete List Tasks and Ordering's Remove List Sequence run (Bonds Key 3). Task's Delete List Tasks takes out every task of the list, the removed ones included, and is the one action of Task that ends a task id; it answers the task ids it took out, so Ordering's Remove Item Everywhere (through Bond instance 1) runs with each of them, the two-level case Bonds Key 7 leaves order-free, and the app reads no record to make an on end call (Bonds Key 6). Task's Delete ends no task id: it removes a task, which keeps its task id and, in Ordering's sequence, its place, so restore task gives it back where it stood. The app action's one transaction spans every call and every on end call, so the cascade needs no glue line (Bonds Key 3, Key 4).

Not ended by deleting a list: the grants on it, since the permission scope is opaque, not a key. A grant on a deleted list reaches nothing: App check 8 answers `not-known` on it, every other action the grant admits finds no list, task or entry to act on, and the list id is never minted again (Bonds Key 16).

### The app's permission need

The app's gate is one rule set, stated as the app's own need line (Bonds Bond 13, Term app page need): the author may do everything on their list; anyone the list is shared with may read it, complete and reopen, nothing else (in this version the maker alone holds a grant, so the second standing is scenery until sharing arrives with Shared Todo as an app). The scope a check asks for is a list id paired with one of two standings, `author` or `member`, written as the list id, a colon and the standing (`<list id>:author`), the same bytes in every grant and every check; making a list gives its maker both.

Term need permission: subject actor id; scope opaque; actions rename list, delete list, add task, edit task, move task, delete task, restore task, read list, complete, reopen task; calls permitted; arms permitted, denied.

Term scope length: the length of the scope `member` of a list (`<list id>:member`) in Unicode code points, counted PER Execution Contract Input 2, so the list id's length plus 7, the suffix `:member` being 7 code points; the scope `author` of the list (`<list id>:author`, a suffix of 7 code points too) has the same length.

```
App permission 1: The app MUST gate rename list, delete list, add task, edit task, move task, delete task and restore task on the scope `author` of the list the action is on.
App permission 2: The app MUST gate read list, complete and reopen task on the scope `member` of the list the action is on.
App permission 3: The app MUST NOT gate make list, sign in, sign out, read my lists, request sign up, finish sign up, request reset and finish reset.
App permission 4: The host MUST supply EVERY list id at a scope length that DOES NOT EXCEED Permissions' string cap when the host supplies the list id (App permission 9).
App permission 6: The deployment MUST mint EVERY actor id a credential or a session names as principal by Actor Identity's Mint Actor Id, on the one Actor Identity instance the app's actor id needs meet (Bonds Bond 9).
App permission 7: The host MUST supply EVERY list id, EVERY task id, EVERY actor id and EVERY credential id at a length that DOES NOT EXCEED EVERY string cap of an atom of the app that applies to an input carrying the id (Execution Contract Input 2).
App permission 8: The deployment MUST NOT call Credential's Register with a principal reference BEFORE Actor Identity's Mint Actor Id answers the principal reference as an actor id, on the one Actor Identity instance App permission 6 names.
App permission 9: The deployment MUST NOT declare a string cap of an atom of the app that applies to an input carrying a list id, a task id, an actor id or a credential id such that an input carrying an id the host has supplied EXCEEDS the string cap, counted on the input as the call carries the input, whether or not a record of the atom holds the id yet, PER Execution Contract Input 2 (App permission 7, Term scope length).
App permission 10: IF the deployment calls Credential's Revoke outside the flow of an action of the app THEN the deployment MUST call Session's Revoke Sessions For Credential with the credential id Credential's Revoke ends, once, in the same transaction as that call, the two calls being one action of the deployment (Bonds Key 3; Execution Contract Database 1).
App permission 11: The deployment MUST NOT declare a string cap of Session that applies to the issued by reference such that `shared todo` EXCEEDS the string cap, counted PER Execution Contract Input 2 (Session String 6, Session String 7).
App permission 19: The deployment MUST NOT declare a string cap of Session that applies to the reason such that `signed out` EXCEEDS the string cap, counted PER Execution Contract Input 2 (Session String 6, Session String 10).
App permission 20: The deployment MUST NOT declare a length bound of Credential that applies to the credential type such that `sign-up link` EXCEEDS the length bound, counted PER Execution Contract Input 2 (Credential Capability requirement 14).
App permission 21: The deployment MUST NOT declare a length bound of Credential that applies to the reason such that `replaced` EXCEEDS the length bound, counted PER Execution Contract Input 2 (Credential Capability requirement 14).
App permission 22: The deployment MUST NOT declare a length bound of Credential that applies to the revoked by reference such that `shared todo` EXCEEDS the length bound, counted PER Execution Contract Input 2 (Credential Capability requirement 14).
App permission 12: The deployment MUST NOT call, outside the flow of an action of the app, an action of an atom of the app that writes but Actor Identity's Mint Actor Id, Credential's Register, Credential's Revoke, Session's Revoke and Session's Revoke Sessions For Credential (App permission 6, App permission 8, App permission 10).
App permission 13: The host MUST draw EVERY link token of a sign-up link or a reset link at the seam from a cryptographically secure random source, carrying at least 128 bits of entropy.
App permission 23: The host MUST draw EVERY link token of a sign-up link or a reset link as 22 characters of unpadded `base64url`.
App permission 14: The deployment MUST declare in Credential's derivation registry the credential types `password`, `sign-up link` and `reset link`, each credential type with a derivation function and a check function of the credential type's own.
App permission 16: The host MUST draw EVERY link token of a sign-up link or a reset link at a length such that the link material the token makes with a normalized email of Profile's email cap DOES NOT EXCEED Credential's material bound for the credential type the link is registered under, counted in the measure the bound is declared with (Credential Term material bound, Credential Capability requirement 27; Execution Contract Input 2).
App permission 17: The deployment MUST NOT declare a material bound of Credential for the credential type `sign-up link` or `reset link`, or an email cap of Profile, such that the link material the shortest link token carrying at least 128 bits of entropy makes with a normalized email of Profile's email cap EXCEEDS the material bound, counted in the measure the bound is declared with (App permission 13, App permission 16; Credential Term material bound, Credential Capability requirement 27; Profile Term email cap; Execution Contract Input 2).
App permission 18: The deployment MUST NOT declare a sign-up link life or a reset link life of zero seconds or less.
```

<details markdown="block">
<summary>WHY</summary>

App permission 9 holds Permissions' string cap at a list id's scope length once the host has supplied the list id (App permission 4). A list id meets App permission 4 as well as App permission 7, since a scope carries the list id with the suffix `:member` or `:author`, and the input App permission 9 counts for a scope is the scope, the list id with that suffix of 7 code points (Term scope length). Credential's Register refuses an expiry instant that now does not precede (Credential Operation 5), so a link life of zero seconds or less would answer every request sign up and request reset invalid-request (App permission 18).

</details>

The three credential types: `password`, a person's password; and the two one-use links, `sign-up link` and `reset link`, whose material is the link material. A one-use link is ended by the action that uses it (Credential's Revoke, the reason `used`), by its expiry, or, for a reset link, by the next request reset (the reason `replaced`).

Term normalized email: an email as Profile normalizes it (Profile's Term normalized email).

Term link token: the token a link carries: for a sign-up link or a reset link, the token the host draws at the seam, 22 characters of unpadded base64url carrying at least 128 bits of entropy (App permission 13, App permission 23).

Term link material: a link token, a line feed (U+000A), then the normalized email the link is for; the material of a one-use link's credential, of which Credential keeps only the verifier (Credential Operation 17; Execution Contract Logic confinement 21).

Term link: the address the mail transport mails to a person, carrying the actor id the link is for, the link token and the normalized email; no atom of the app stores it.

Term link kind: `sign-up link` | `reset link` — the one value a notification's payload carries, naming no person and no token.

Term sign-up link life: 604800 seconds (seven days of 86400 seconds each), unless the deployment declares another (App permission 18).

Term reset link life: 3600 seconds (60 minutes; Scott, 2026-11-30 9:19 AM Central), unless the deployment declares another (App permission 18).

Term link expiry: of a link's life, the instant the host reads as now at the seam plus that life (Execution Contract Logic confinement 11), passed as Credential's Register's expiry instant.

Term ending a person's sessions: Session's Revoke Sessions For Credential of each credential id Credential's Read answers for the person's actor id alone, carrying no credential type filter and no credential status filter, in the action's one transaction; it is an app call, not an on end call (Bonds Key 3), and it reaches the sessions issued on a rotated credential, which Credential's Rotate leaves standing.

Term shown name: of a non-blank actor id, the display name Profile's Read Profile answers, or `a former member` where Read Profile answers none; a blank actor id has no shown name.

Make list's grants are an effect of the generated action, not a gate: once List's Make List answers, make list calls Permissions' Grant twice, once of `author` and once of `member` on the new list to the caller, and no check is asked before either (App permission 3).

The subject of every check is the caller (Bonds permission 3), the actor id that [Session](../../atoms/session.idd)'s Validate answers for the call's session. Every input that names the acting party (the author, the completer and the revoker of a session) is that same actor id, never a value the call carries (Bonds Key 19). One value the call carries is no acting party: the actor id a link carries, which Credential's Verify checks against the link material the call carries and which grants no authority to act (Bonds Key 19). An action called with no session (App answer 1 aside) acts for the principal Credential's Verify answers, or, in request sign up, for an actor id Actor Identity's Mint Actor Id answers in the action or Profile's Find By Email answers, and in request reset for the owner Find By Email answers; the actor id sign in verifies is the one Find By Email answers for the email the call carries.

### The app's checks and answers

An action that acts on a task names its task id and the list id of its gate, and the gate is asked of that list. Edit task, delete task, move task, complete and reopen task each run App check 1 after the gate, and restore task runs App check 17 after the gate, since Task's Read answers no removed task and Task's Read Task answers a removed task with its stored fields, the list id among them (Task Operation 57); Task's Read of the list, with the window of one week, is the read App check 1 makes of the task id; Task's offer names Read Task as its existence read (Bonds Key 26), and App check 1 runs Task's Read of the list in its place, which answers a task only while the list shows it, so a done task past its week answers `not-known` as a task id no task carries does (Bonds Key 21 to Key 25); Actor Identity's offer names Read Actor, and every action that writes an actor id onto a record a key need pairs makes the key check of Bonds Key 22 by Read Actor in the action's one transaction, and Read Actor finds the actor, so Bonds Key 24's `not-known` is never answered there: App permission 6 and App permission 8 have the deployment mint every actor id a credential names before the credential is recorded, the principal of every session is the principal of a credential Verify answers (Bonds Follow-up 2), and Actor Identity retires no actor (Actor Identity Non-goal 2); the actor id that Profile's Create, Notification's Create and Credential's Register write in an action is one Mint Actor Id answers in that action, one Find By Email answers as a profile's owner, the caller, or the principal Verify answers, each minted; make list grants its scopes only to a caller, whose actor id is the principal of a session and so was minted; and Place Item's task id in add task is the id Task's Add answers in the action's one transaction, the task Add wrote or the pending task Add matched, so the key check of Bonds Key 22 finds the record and Bonds Key 24's `not-known` is never answered there. Move task runs App check 5 right after App check 1, on the task App check 1's read answers: a done task inside its week is refused there, as one past its week is refused by App check 7. Task's own Edit refuses a done task as not-editable, a refusal edit task answers and move task never reaches. Add task and read list run App check 3 after the gate, since the list id they carry is a key the app's write or read meets (Bonds Key 21). Every action that calls Credential's Verify runs App check 4 after each Verify that answers verified and before the Session's Issue that follows it, since the credential id Issue writes is a key the app's write meets (Bonds Key 21): that read is the key check of the id, and no input of Issue comes from it, Issue's inputs being the values of Verify's answer and the app's `shared todo` (Bonds Follow-up 2, Follow-up 4, Follow-up 8). The `not-known` of App check 7, App check 8, App check 9, App check 5 and App check 18 stands where Execution Contract Refusal 3 puts it, and each check's read comes before the atom's call it guards, in the action's one transaction (Bonds Key 22), since Task's Delete ends the task id that App check 1 asks Task's Read to answer, and a read after it would answer `not-known` on every delete task.

```
App check 1: edit task, delete task, move task, complete and reopen task MUST confirm, in the action's one transaction, that Task's Read of the list id the call carries with a window of one week answers the task id (Term one week; Bonds Key 24).
App check 7: edit task, delete task, move task, complete and reopen task MUST answer `not-known` where Task's Read of the list id the call carries with a window of one week does not answer the task id, after the refusal a malformed input of the call answers (Term one week; Bonds Key 24; Execution Contract Refusal 3).
App check 3: add task and read list MUST confirm, in the action's one transaction, that List's Read List of the list id the call carries answers the list (Bonds Key 21, Bonds Key 24).
App check 8: add task and read list MUST answer `not-known` where List's Read List of the list id the call carries answers none, after the refusal a malformed input of the call answers (Bonds Key 21, Bonds Key 24; Execution Contract Refusal 3).
App check 4: sign in, finish sign up and finish reset MUST confirm, in the action's one transaction and before each Session's Issue that follows a Credential's Verify, that Credential's Read of the credential id the Verify answers answers the credential (Bonds Key 21, Bonds Key 22, Bonds Key 24).
App check 9: sign in, finish sign up and finish reset MUST answer `not-known` where Credential's Read of the credential id a Credential's Verify of the action answers answers none, after the refusal a malformed input of the call answers (Bonds Key 21, Bonds Key 22, Bonds Key 24; Execution Contract Refusal 3).
App check 5: move task MUST answer `not-known` where the task App check 1's read answers is a done task, after the refusal a malformed input of the call answers (Execution Contract Refusal 3).
App check 17: restore task MUST confirm, in the action's one transaction, that Task's Read Task of the task id the call carries answers the list id the call carries (Bonds Key 24).
App check 18: restore task MUST answer `not-known` where Task's Read Task of the task id the call carries does not answer the list id the call carries, after the refusal a malformed input of the call answers (Bonds Key 24; Execution Contract Refusal 3).
App check 6: read my lists MUST answer, in the action's one transaction, EVERY list whose list id an active grant of the caller on the scope `member` of the list names AND whose List's Read List answers found.
App check 10: read my lists MUST NOT answer a list outside the lists App check 6 names.
App check 11: read my lists MUST answer the lists in the order of the lists' list ids, ascending (Execution Contract Read 5; Execution Contract Logic confinement 10).
App check 12: read my lists MUST answer, with EVERY list read my lists answers, the list's list id, the list's name, the list's author and the shown name of the list's author.
App check 13: read list MUST answer, in the action's one transaction, EVERY task that Task's Read of the list id the call carries with a window of one week answers AND whose task id Ordering's Read Order of the list id the call carries answers.
App check 14: read list MUST NOT answer a task outside the tasks App check 13 names.
App check 15: read list MUST answer the tasks in the order of Ordering's Read Order of the list id the call carries.
App check 16: read list MUST answer, with EVERY task read list answers, the task's place in Ordering's Read Order of the list id the call carries and the shown name of the task's completer.
App answer 1: IF Session's Validate answers invalid for the session an action is called with OR Session's Validate answers Not Known for the session an action is called with THEN the action MUST answer invalid carrying the failure Session's Validate answers, unchanged, `not-known` included.
App answer 12: IF Session's Validate answers invalid for the session an action is called with OR Session's Validate answers Not Known for the session an action is called with THEN the action MUST call no atom's action beyond Session's Validate.
App answer 2: IF Profile's Find By Email answers none OR Credential's Verify answers failed-verification THEN sign in MUST answer failed-verification carrying material-mismatch.
App answer 13: IF Profile's Find By Email answers none OR Credential's Verify answers failed-verification THEN sign in MUST call no Session action (Bonds Follow-up 1).
App answer 14: IF Profile's Find By Email answers none OR Credential's Verify answers failed-verification THEN sign in MUST commit nothing.
App answer 3: an action that writes, but the actions App answer 4 and App answer 15 name, MUST answer the answer of the first atom action the action's row names that writes, or, in add task, the answer of Task's Add whether or not Add wrote.
App answer 16: an action that writes, but the actions App answer 4 and App answer 15 name, MUST carry no answer of an atom action the action's row names other than the answer App answer 3 names.
App answer 4: request sign up, request reset and finish reset MUST answer ok on success.
App answer 15: finish sign up MUST answer the issued answer of the Session's Issue that follows the row's last Credential's Verify.
App answer 5: request sign up and request reset MUST answer, for a call the action admits, the same answer whether or not Profile's Find By Email answers found (Execution Contract Read 4).
App answer 17: request sign up MUST commit nothing where Profile's Find By Email answers found.
App answer 18: request reset MUST commit nothing where Profile's Find By Email answers none (Profile Operation 19).
App answer 6: request sign up and request reset MUST NOT answer the caller with the link the action issues or the link token.
App answer 19: request sign up and request reset MUST hand the link the action issues and the normalized email the link is for to the mail transport alone, at the seam, once the action commits.
App answer 7: IF Credential's Verify of the link answers failed-verification THEN finish sign up and finish reset MUST answer failed-verification carrying the failure Credential's Verify answers, unchanged.
App answer 20: IF Credential's Verify of the link answers failed-verification THEN finish sign up and finish reset MUST commit nothing.
App answer 8: IF the normalized email the call carries EQUALS blank OR the normalized email the call carries IS NOT IN Profile's valid emails OR the normalized email the call carries EXCEEDS Profile's email cap THEN request sign up MUST answer invalid-email ahead of every call the row names (Profile Operation 2, Profile Term valid emails, Profile Term email cap).
App answer 9: where a malformed input of the call reaches an atom call whose rule for the input answers a refusal, the action MUST answer the refusal the atom's rule gives (Execution Contract Input 1, Execution Contract Input 3).
App answer 10: where a malformed input of the call reaches no atom rule that answers a refusal, the action MUST answer invalid-request (Execution Contract Input 1, Execution Contract Input 3).
```

<details markdown="block">
<summary>WHY</summary>

A refused call writes nothing and answers its refusal (Execution Contract Read 4), and a key the key check finds missing answers `not-known` and commits nothing (Execution Contract Refusal 3), so no rule of this block says that a refusal commits nothing: the `not-known` of App check 7, App check 8, App check 9, App check 5 and App check 18, the `invalid` of App answer 1, the `invalid-email` of App answer 8 and the refusals of App answer 9 and App answer 10 are each a refusal of the action (the section titled Actions). An action that App answer 1 reaches calls only Session's Validate, which writes nothing (Session Operation 20), and an app changes an atom's records only through the atom's actions (Execution Contract Atom interface 1). The `failed-verification` of App answer 2 and App answer 7 is an answer of Credential's Verify and no refusal of Verify, and request sign up and request reset answer `ok` where App answer 17 and App answer 18 reach them, so App answer 14, App answer 17, App answer 18 and App answer 20 say that those calls commit nothing. A done task carries Task's Completion Instant, which stands only while the task is done (App check 5). Execution Contract Read 5 lets a specification name its own order (App check 11, App check 15). A place App check 16 answers is the task's number in the whole sequence Ordering's Read Order gives, the first entry 1, the done tasks past the week and the removed tasks counted, and is not renumbered, so a place is missing from the answer wherever a done task past its week or a removed task stands; a pending task's completer is blank, which has no shown name (Term shown name), so a pending task carries none. Task's Read Task answers a removed task, unlike Task's Read, so App check 17 finds a removed task of the list and Task's Restore answers not-removed where the task is not removed (Task Operation 71). The `failed-verification` carrying `material-mismatch` of App answer 2 is the answer a wrong password gives. Profile's Find By Email answers none for an email that is blank or no valid email and refuses no call, so App answer 18 reaches such an email, and App answer 8 refuses such an email in request sign up alone. A finish sign up or a finish reset that App answer 7 reaches carries a link that is used, expired, replaced or altered, and the person asks for a fresh one. The answer `invalid-email` of App answer 8 is Profile's Invalid Email (Profile Operation 2), and an email that is no string is malformed and is refused as App answer 10 refuses a malformed input (Execution Contract Input 3).

</details>

Term one week: the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone); a done task lies inside it where its completion instant does not precede now by more than that, the instant exactly one week back included (Task's Read; Execution Contract Query 2).

Term now: the deployment's clock reading at the call, as Execution Contract Logic confinement 11 declares it; the comparison of a done task's completion instant with now that Term one week states spends no clock allowance (Execution Contract Logic confinement 18), the operations that compare being App check 1's read and read list's read of Task's Read, and whether the clocks of the two calls agree across nodes is the deployment's (Execution Contract Logic confinement 7).

A done task past its week stands on no list the app reads, and a removed task on none, so every action that runs App check 1 answers `not-known` on either (App check 7), a second check-off included (refused either way). Where an action writes, its success answer is App answer 3's: add task answers the task id Task's Add answers (the id of the task already there, where Add matches the normalized description to a pending task of the list), make list the list id Make List answers, delete list the answer of List's Delete List and sign in the issued answer Session's Issue gives, and no action answers the place Place Item answers or the grant id Grant answers (move task's place is Move Item's, App answer 3). Every other answer of an action is the answer of the atom's call that gave it, each rejection passed through unchanged (Execution Contract Constituent failure 1 to Constituent failure 3), with `denied` for a failed gate.

## Glue

None. Shared Todo as an app counts one line, claim, which goes with claim; its two other lines left by demoting before the cut (accept grants and sign in, each a follow-up bond).

## Actions

The app's programming interface, generated, never written by hand. Every action but sign in, request sign up, finish sign up, request reset and finish reset is called with a session; those five are called with none, so App answer 1 does not reach them. The Inputs column names each action's inputs, by name, in the order the call carries them; the session an action is called with is no input of the column, an input marked optional may be omitted, and `none` names no input. Every action is gated as the permission need says (App permission 1, App permission 2, App permission 3). A row names no gate, no refusal of the gate and no key check but those of App check 1, App check 3, App check 4 and App check 17; every other key check (an actor id's by Read Actor, add task's task id by Task's Read Task) runs as the key bond lowers it, in the action's one transaction before the write (Bonds Key 22): the refusals of an action come in one order, `invalid` for a session Validate refuses (App answer 1), then `denied` for a failed gate, then the refusal a malformed input of the call answers, as App answer 9 and App answer 10 give it (Execution Contract Input 1, Input 3), and, in request sign up where the call carries no malformed input, the refusal App answer 8 gives for an email, decided on the call's inputs alone and before any check's read, then the checks the row names, in the order it names them, the `not-known` of App check 7, App check 8, App check 9, App check 5 and App check 18 standing after that refusal, where Execution Contract Refusal 3 puts it, then each atom's other refusal as the atom's call answers it, passed through unchanged.

| Action | Inputs | Atoms' actions it calls |
|---|---|---|
| make list | name | List's Make List with the caller as author; Permissions' Grant of `author` on the new list to the caller; Permissions' Grant of `member` on the new list to the caller |
| rename list | list id, name | List's Rename List |
| delete list | list id | List's Delete List (the on end calls follow, every task of the list taken out with the removed ones, in the one transaction) |
| add task | list id, description | Task's Add (App check 3); Ordering's Place Item of the task Add answers, at the bottom; the action answers the task id Add answers (App answer 3), which, where Add matches the normalized description to a pending task of the list, is the id of the task already there: Add writes nothing, and Place Item leaves that task in its place |
| edit task | list id, task id, new description | Task's Edit (App check 1) |
| move task | list id, task id, place | Ordering's Move Item (App check 1, then App check 5), its destination the place the call names, counted in the sequence Ordering's Read Order gives, the done tasks past the week and the removed tasks included: a place is a place of that whole sequence, the place read list answers for a task, so a caller who counts only the tasks it sees counts a place short wherever a done task past its week or a removed task stands ahead of the place it names |
| delete task | list id, task id | Task's Delete (App check 1), which removes the task and keeps its place: no on end call follows, since Task's Delete ends no task id |
| restore task | list id, task id | Task's Restore (App check 17), which gives a removed task back as it was, in its place |
| complete | list id, task id | Task's Complete, the caller as completer (App check 1) |
| reopen task | list id, task id | Task's Reopen (App check 1) |
| sign in | email, password | Profile's Find By Email of the email; Credential's Verify of the actor id it answers, `password` and the password; Session's Issue follows it, of the principal and the credential id Verify answers, `shared todo` as its issued_by_ref and no session duration (Bonds Follow-up 1, Follow-up 2, Follow-up 8; App check 4; App answer 2, App answer 13, App answer 14) |
| sign out | none | Session's Revoke of the call's session, the caller as revoked_by_ref, the reason `signed out` |
| request sign up | email | Profile's Find By Email of the email; where it answers none, Actor Identity's Mint Actor Id, Credential's Register of the actor id Mint Actor Id answers, the link material, `sign-up link` and the link expiry of the sign-up link life, and Notification's Create of that actor id and `sign-up link`; where it answers found, no further call (App answer 4, App answer 5, App answer 6, App answer 17, App answer 19) |
| finish sign up | actor id, link token, email, password, user name (optional) | the actor id, the link token and the email are the ones a sign-up link carries: Credential's Verify of the actor id, `sign-up link` and the link material (Session's Issue follows, of the principal and the credential id Verify answers, `shared todo` as its issued_by_ref and no session duration; App check 4; App answer 7, App answer 20); Credential's Revoke of the credential id Verify answers, `shared todo` as revoked_by_ref, the reason `used` (the on end call follows and ends that session); Profile's Create of the principal Verify answers, the email and the user name; Credential's Register of the principal, the password and `password`, with no expiry; Credential's Verify of the principal, `password` and the password, Session's Issue following it, of the principal and the credential id Verify answers, `shared todo` as its issued_by_ref and no session duration (App check 4; App answer 15) |
| request reset | email | Profile's Find By Email of the email; where it answers found, Credential's Read of the owner's credentials of type `reset link`, Credential's Revoke of each effective-active one, `shared todo` as revoked_by_ref, the reason `replaced` (the on end calls follow), Credential's Register of the owner, the link material, `reset link` and the link expiry of the reset link life, and Notification's Create of the owner and `reset link`; where it answers none, no further call (App answer 4, App answer 5, App answer 6, App answer 18, App answer 19) |
| finish reset | actor id, link token, email, new password | the actor id, the link token and the email are the ones a reset link carries: Credential's Verify of the actor id, `reset link` and the link material (Session's Issue follows, of the principal and the credential id Verify answers, `shared todo` as its issued_by_ref and no session duration; App check 4; App answer 7, App answer 20); Credential's Revoke of the credential id Verify answers, `shared todo` as revoked_by_ref, the reason `used` (the on end call follows and ends that session); Credential's Read of the principal's credentials of type `password`, then Credential's Rotate of the effective-active one with the new password and no expiry, or, where none is effective-active, Credential's Register of the principal, the new password and `password`, with no expiry; then ending the person's sessions (App answer 4) |
| read my lists | none | Permissions' Read, then List's Read List of each list id that an active grant of the caller on a scope `member` names, the list id being the scope with its 7-code-point suffix `:member` taken off (Term scope length), and Profile's Read Profile of each author; the answer carries each list Read List answers found, with its list id, its name and its author with the author's shown name, in the order of the list ids, ascending (App check 6, App check 10, App check 11, App check 12) |
| read list | list id | List's Read List (App check 3), Ordering's Read Order, Task's Read with a window of one week (Term one week), and Profile's Read Profile of each non-blank actor id Task's Read answers carry; the answer carries the tasks Task's Read answered, each with its place in the sequence Ordering's Read Order gives, the done tasks past the week and the removed tasks counted in that sequence's numbering (the places the answer carries keep the sequence's own numbers and are not renumbered, so a place is missing from the answer wherever a done task past its week or a removed task stands), in the order Ordering's Read Order gives, and no entry Task's Read did not answer and no task Ordering's Read Order did not give; each non-blank actor id it carries (each completer) comes with its shown name, and a task Task's Read answered with a blank completer (a pending task) carries no shown name; the answer carries the tasks alone, and neither the list's name nor its author, which read my lists carries (App check 13 to App check 16) |

A second request sign up for an email that holds no profile yet finds none and mints a second actor id with a link of its own: each link is one-use, the first finish sign up to commit takes the email, and the other answers Profile's Email Taken as Profile gives it, its Revoke rolled back with the call, so its link lapses at its own expiry. Where a finish sign up or a finish reset committed and its reply was lost, the retry answers failed-verification (App answer 7), the person holds the password the call set and signs in with it, and a request sign up for their email answers ok and mails nothing (App answer 5, App answer 17). No Session's Issue of the app is passed a session duration, so the duration is Session's default session duration, unless the deployment configures another (Session Capability requirement 2).

What undoes a write (Execution Contract Undo 4): make list is undone by delete list, rename list by a rename list carrying the earlier name, add task by delete task, which removes the task, delete task by restore task, restore task by delete task while read list shows the task (for a done task restored past its week delete task answers `not-known`, App check 7, and the task stands until delete list takes it out), edit task by an edit task carrying the earlier description, move task by a move task of the same task back to the earlier place, which restores the order only where no other move task has run on the list since, complete by reopen task inside the done task's week (past it reopen task answers `not-known`, App check 7, and the completion stands until delete list takes the task out), and reopen task by complete, which saves the caller as the new completer, and sign in by sign out; request sign up and request reset have no undoing action in this version, a link ending by its use, its expiry or, for a reset link, the next request reset; finish reset is undone by no action, since the earlier password is not kept (Credential Operation 64), and the person sets another; and delete list, sign out and finish sign up leave a record that is final (a list id is never minted again, nor a task id delete list ends; a revoked credential and a revoked session stay as they are in their atoms; a person who has signed up stays a person in this version, delete account waiting for 1.1), so no undo is owed.

Task appends its events to the one Event Log, as its journal need says; the app writes nothing for it. The host holds Event Log's payload cap at a size that every event Task appends does not exceed (Bonds journal 10), which keeps every event the app's actions append within the cap.

## Status

`doing` — see the Ledger. Cut from [Shared Todo as an app](../shared-todo/index.md) at e43a14a5 by the unit `app: Todo for one person, cut from Shared Todo` (2026-12-02; ruled by Scott 2026-12-01 3:24 PM Central, "1.0 is the to-do app for one person", one person's lists and tasks with real email sign-in for 1.0.0, and sharing, Google sign-in, delete account, set user name and change password for 1.1). Every kept rule is Shared Todo's word for word, changed only where it named an atom or an action that is out; the labels are Shared Todo's, and the four retired with what went out are listed in [the history](index.hist.md). The render's project is demos/todo: its root spec is the target, and CORNERS.md is there.

status: doing
last gate: 2026-12-03 — Final Critique 2, a delta round, frozen at 120c16d4 — foundational count 2, not clean
foundational: 2026-12-03 — Final Critique 2 — Jobs 3's check said a checked task can be unchecked by reopen task with no limit, while App check 7 answers `not-known` past the done task's week, so two conforming builds could lower acceptance tests that disagree
foundational: 2026-12-03 — Final Critique 2 — Jobs 1's check said a task the author removes and restores comes back in its place, while read list shows a done task only inside its week (App check 13), so a done task restored past its week was promised back and not shown
retired labels: 4, listed in [the history](index.hist.md)

NOTE: End of Todo as an app.
