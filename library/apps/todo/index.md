---
title: Shared Todo as an app
audience: common
nav_exclude: true
---

# Shared Todo as an app

<details markdown="block">
<summary>Table of contents</summary>
1. TOC
{:toc}
</details>

## What it is

Shared Todo is an app: an author sends a set of to-dos to a team, in the author's order of priority, and the team sees them, claims them and checks them off; the first check-off wins and who did it is saved. It is built from ten atoms wired by their own need and offer lines, one bond instance and one counted line of glue. It is the first app in the bond shape; the composition [Shared Todo](../../compositions/shared-todo.md) is superseded and kept as history.

<details markdown="block">
<summary>WHY</summary>

The app is the 1.0 target (Scott, 2026-11-21 to 2026-11-25): one whole app built from the tree, end to end. Every need of its atoms but one meets exactly one offer of its atoms, so the bonds form and the app writes nothing for them ([Bonds](../../bonds.md), Bond 8); the one need that meets several offers is the one bond the app writes (Bond 7). What no atom or bond carries yet is the glue below, counted, each line tagged with its exit.

</details>

## Jobs

Each job has one acceptance check, the test that says the app does it.

1. **Hand out work in priority order.** Check: the team reads the list in the author's order.
2. **Know who is on what.** Check: a claimed task shows its assignee; a reassign keeps the history; a reassign to someone the list is not shared with is refused.
3. **Know what is done and by whom.** Check: a completed task shows its completer and stays crossed out a week; a second check-off is refused. Task refuses it for complete; the app answers `not-known` for claim, recall, reassign and move (App check 5).
4. **Keep it the author's list.** Check: a non-author's rename, delete list, add, edit, reorder, delete, recall, reassign or invite is refused.
5. **See my lists.** Check: after sign in, a person sees every list they may read, their own included, by its name and its author, and no other list.

Two answers settle what the jobs leave open (Scott, 2026-11-25 7:15 PM Central):

- **No reopen.** A done task is a recorded fact with a week's display life (the window of one week that read list passes to [Task](../../atoms/task.idd)'s Read): a second check-off is refused, claim, recall, reassign and move task refuse a done task with `not-known` (App check 5), and the journal keeps who completed it. The app offers no reopen. A done task keeps its claim: complete calls only Task's Complete, the read list shows the claimant while the task stays inside its week, recall and reassign refuse it (App check 5), and the claim ends only when the task is deleted, by delete task inside its week or by delete list, as the on end calls of Task's Delete follow.
- **The author alone recalls or reassigns a claim.** The author may take a claim back ([Assignment](../../atoms/assignment.idd)'s Recall For Task) or give it to someone the list is shared with (its Reassign, through its Active For; App check 2), and the history is kept; a non-author may do neither, and a reassign to someone the list is not shared with is refused. Reassign is an author action, not a glue line.

## Atoms

Ten, each used as it stands:

- **[Task](../../atoms/task.idd)** — the tasks of a list: add, edit, complete, delete; mints the task id; saves the completer.
- **[List](../../atoms/list.idd)** — makes a list, mints its list id, holds its name and its author.
- **[Ordering](../../atoms/ordering.idd)** — one list's sequence: the author's order of priority, a new task at the bottom.
- **[Assignment](../../atoms/assignment.idd)** — who is on a task: assign, recall, reassign, with its history.
- **[Permissions](../../atoms/permissions.idd)** — who may do what on a list: grant, revoke, permitted, and the read of every grant that read my lists filters to the caller's.
- **[Invitation](../../atoms/invitation.idd)** — bringing a person into a list: initiate, accept, decline.
- **[Actor Identity](../../atoms/actor-identity.idd)** — who someone is; offers the actor id the app's actions carry.
- **[Session](../../atoms/session.idd)** — who is calling; mints the session id.
- **[Credential](../../atoms/credential.idd)** — the proof checked at sign-in.
- **[Event Log](../../atoms/event-log.idd)** — the history: the journal of task, assignment and invitation events.

Not in the app (the design of 2026-11-24): Capability (Permissions covers sharing), Party Identity (a team is a Permissions group in the first version), Restorable Delete (Task's plain delete in the first version). Every call of the atoms that no row, check or answer of this page names is left to no action of this version, and four on purpose: Actor Identity's Mint Actor Id and Credential's Register (the actor id and the credential of a person who signs in are provisioned outside the app, and the app takes an actor id as given; each such actor id is minted outside the app's actions (App permission 6), before its credential is registered (App permission 8)), Permissions' Revoke (a grant is never taken back: a member stays a member, and a deleted list's grants reach nothing) and Invitation's Revoke (a pending invitation ends by accept, decline, its expiry or the deletion of its list).

## Bonds

Bond kinds are [the bonds page](../../bonds.md)'s, one source; this app names the one instance it writes and defines no kind.

The [connector diagram](./connections.md) draws these bonds and the glue below, generated from the atoms' need and offer lines and never drawn by hand.

Every need of the ten atoms but one meets exactly one offer of the ten, and that offer serves it with nothing written (Bond 8): the list id needs by List's offer, the actor id needs by Actor Identity's, and Assignment's task id need by Task's. The three journal needs, Task's, Assignment's and Invitation's, each meet the one journal offer, Event Log's, so the one Event Log serves all three with nothing written (Bond 8, Bond 9 and journal 8). Permissions' follow-up need meets one follow-up offer of the ten, Invitation's accept, so an accept answering accepted is followed by Permissions' Grant of the accepting identity on the scope the invitation offers, in the accept's transaction, with nothing written (Bonds Follow-up 1, Follow-up 3, Bond 8). Session's follow-up need meets one follow-up offer of the ten, Credential's verify, so a verify answering verified is followed by Session's Issue of the principal and the credential id the answer carries, the app supplying `shared todo` as the issue's issued_by_ref, in the verify's transaction, with nothing written (Bonds Follow-up 1, Follow-up 2, Follow-up 8). Session's credential id need meets Credential's key offer, so a session pairs on the credential it was issued after, and a credential's Revoke ends its sessions (Bonds Key 3); no action of the app calls Credential's Revoke, so the on end runs only where the deployment revokes a credential outside the app, and the deployment makes the on end call there (App permission 10). Ordering's item need is keyed on `opaque`, so it meets every key offer of the app's atoms (list id, task id, actor id, session id, credential id): an ambiguous need, served by the one instance below.

```
Bond instance 1: Ordering's key need that pairs entries MUST be served by Task's key offer of task id (Bonds Bond 7).
```

Cascades written: none; the cascade of delete list below is the atoms' own on end calls, not a line of this page. Delete list reads the list's task ids by Ordering's Read Order inside its own transaction (Execution Contract Database 1). The sequence holds every task of the list, the done tasks past Task's one-week window included, since add task places each task it adds and no action of the app takes an entry out but through a task's deletion. Delete list then calls Task's Delete of each id. Each Delete ends its task id, so Ordering's Remove Item Everywhere (through Bond instance 1) and Assignment's Recall For Task run with that id (Bonds Key 3). It then calls List's Delete List, which ends the list id, so Task's Delete List Tasks (finding no task, it answers ok and writes nothing, Bonds Key 7), Ordering's Remove List Sequence and Invitation's Revoke List Invitations run. The read supplies only the app's own calls of Task's Delete, never an on end call (Bonds Key 6, Execution Contract Atom interface 1), and the tasks are deleted one by one ahead of Delete List because Task's Delete List Tasks answers no task id. The app action's one transaction spans the read, every call and every on end call, so the cascade needs no glue line (Bonds Key 3, Key 4).

Not ended by deleting a list: the grants on it, since the permission scope is opaque, not a key. A grant on a deleted list reaches nothing: App check 3 answers `not-known` on it, every other action the grant admits finds no list, task or entry to act on, and the list id is never minted again (Bonds Key 16).

### The app's permission need

The app's gate is one rule set, stated as the app's own need line (Bonds Bond 13, Term app page need): the author may do everything on their list; anyone the list is shared with may read it, claim and complete, nothing else. The scope a check asks for is a list id paired with one of two standings, `author` or `member`, written as the list id, a colon and the standing (`<list id>:author`), the same bytes in every grant and every check; making a list gives its maker both, and accepting an invitation to it gives `member`: invite offers the scope `member` of the list, and the follow-up on accept grants it (Bonds Follow-up 1).

Term need permission: subject actor id; scope opaque; actions rename list, delete list, add task, edit task, move task, delete task, recall, reassign, invite, read list, claim, complete; calls permitted; arms permitted, denied.

Term scope length: the length of the scope `member` of a list (`<list id>:member`) in Unicode code points, counted PER Execution Contract Input 2, so the list id's length plus 7, the suffix `:member` being 7 code points; the scope `author` of the list (`<list id>:author`, a suffix of 7 code points too) has the same length.

```
App permission 1: rename list, delete list, add task, edit task, move task, delete task, recall, reassign and invite MUST be gated on the scope `author` of the list the action is on.
App permission 2: read list, claim and complete MUST be gated on the scope `member` of the list the action is on.
App permission 3: make list, accept, decline, sign in, sign out and read my lists MUST NOT be gated.
App permission 4: The host MUST supply EVERY list id, when the host supplies it, at a scope length that DOES NOT EXCEED Permissions' string cap AND DOES NOT EXCEED Invitation's string cap (App permission 5 and App permission 9 hold both caps there afterwards).
App permission 5: The deployment MUST NOT change Invitation's string cap for the life of Invitation's instance.
App permission 6: The deployment MUST mint EVERY actor id a credential or a session names as its principal by Actor Identity's Mint Actor Id, on the one Actor Identity instance the app's actor id needs meet (Bonds Bond 9).
App permission 7: The host MUST supply EVERY list id, EVERY task id, EVERY actor id AND EVERY credential id at a length that DOES NOT EXCEED EVERY string cap of an atom of the app that applies to an input carrying the id (Execution Contract Input 2), a list id included; a list id meets App permission 4 as well, since a scope carries it with its `:member` or `:author` suffix.
App permission 8: The deployment MUST NOT call Credential's Register with a principal reference BEFORE Actor Identity's Mint Actor Id answers the principal reference as an actor id, on the one Actor Identity instance App permission 6 names.
App permission 9: The deployment MUST NOT declare a string cap of an atom of the app that applies to an input carrying a list id, a task id, an actor id or a credential id such that an input carrying an id the host has supplied EXCEEDS it, the input counted as the call carries it (a scope carries its list id with the suffix of 7 code points, Term scope length) PER Execution Contract Input 2, whether or not a record of that atom holds the id yet (App permission 7).
App permission 10: IF the deployment calls Credential's Revoke THEN the deployment MUST call Session's Revoke Sessions For Credential with the credential id Credential's Revoke ends, once, in the flow of Credential's Revoke AND in the transaction of Credential's Revoke (Bonds Key 3).
App permission 11: The deployment MUST NOT declare a string cap of Session that applies to the issued by reference such that `shared todo` EXCEEDS the string cap AND MUST NOT declare a string cap of Session that applies to the reason such that `signed out` EXCEEDS the string cap, counted PER Execution Contract Input 2 (Session String 6, Session String 7, Session String 10).
App permission 12: The deployment MUST NOT call an action of an atom of the app that writes but Actor Identity's Mint Actor Id, Credential's Register, Credential's Revoke, Session's Revoke and Session's Revoke Sessions For Credential (App permission 6, App permission 8, App permission 10).
```

Make list's grant is an effect of the generated action, not a gate: once List's Make List answers, make list calls Permissions' Grant of `author` and `member` on the new list to the caller, and no check is asked before it (App permission 3).

The subject of every check is the caller (Bonds permission 3), the actor id that [Session](../../atoms/session.idd)'s Validate answers for the call's session. Every input that names the acting party (the author, the inviter, the completer, the accepting identity, the revoker, and the assignee a claim binds) is that same actor id, never a value the call carries (Bonds Key 19); the subject of the grant that follows an accept is the accepting identity Invitation's Accept answers, so it is that actor id too (Bonds Follow-up 2). Two values the call carries are no acting party: a reassign's new assignee, which App check 2 admits only where it answers permitted, and a sign in's principal, which Credential's Verify checks against the material the call carries and which grants no authority to act (Bonds Key 19). App check 2 is a call of Permissions' Permitted in reassign's flow after the gate, asked of the new assignee for no gated action, as make list's Grant is a call, and no permission check of the app's need (Bonds Term permission check): the gate of reassign is App permission 1's, asked of the caller (Bonds permission 2, Bonds permission 3).

### The app's checks and answers

An action that acts on a task names its task id and the list id of its gate, and the gate is asked of that list. Edit task, delete task, move task, claim, complete, recall and reassign each run App check 1 after the gate; Task's Read of the list, with the window of one week, is the read App check 1 makes of the task id; Task's offer names Read Task as its existence read (Bonds Key 26), and App check 1 runs Task's Read of the list in its place, which answers a task only while the list shows it, so a done task past its week answers `not-known` as a task id no task carries does (Bonds Key 21 to Key 25); Actor Identity's offer names Read Actor, and every action that writes an actor id onto a record a key need pairs makes the key check of Bonds Key 22 by Read Actor in the action's one transaction, and Read Actor finds the actor, so Bonds Key 24's `not-known` is never answered there: App permission 6 and App permission 8 have the deployment mint every actor id a credential names before the credential is recorded, the principal of every session is the principal of a credential Verify answers (Bonds Follow-up 2), and Actor Identity retires no actor (Actor Identity Non-goal 2); the new assignee of a reassign is an actor id App check 2 finds holding the scope `member` of the list, and make list and the follow-up on accept grant that scope only to a caller, whose actor id is the principal of a session and so was minted; and Place Item's task id in add task is the id Task's Add answers in the action's one transaction, the task Add wrote or the pending task Add matched, so the key check of Bonds Key 22 finds the record and Bonds Key 24's `not-known` is never answered there. Claim, recall, reassign and move task run App check 5 right after App check 1, on the task App check 1's read answers: a done task inside its week is refused there, as one past its week is refused by App check 1, and Task's own Edit refuses a done task as not-editable. Reassign runs App check 2 right after App check 5: the new assignee must be someone the list is shared with. Add task, invite and read list run App check 3 after the gate, since the list id they carry is a key the app's write or read meets (Bonds Key 21). Sign in runs App check 4 after Credential's Verify answers verified and before Session's Issue, since the credential id Issue writes is a key the app's write meets (Bonds Key 21): that read is the key check of the id, and no input of Issue comes from it, Issue's inputs being the values of Verify's answer and the app's `shared todo` (Bonds Follow-up 2, Follow-up 4, Follow-up 8). The `not-known` of App check 1, App check 3 and App check 5 stands where Execution Contract Refusal 3 puts it, and each check's read comes before the atom's call it guards, in the action's one transaction (Bonds Key 22), since Task's Delete ends the task id that App check 1 asks Task's Read to answer, and a read after it would answer `not-known` on every delete task.

```
App check 1: edit task, delete task, move task, claim, complete, recall and reassign MUST confirm, in the action's one transaction, that Task's Read of the list id the call carries, with a window of one week (Term one week), answers the task id, and MUST answer `not-known` and commit nothing where it does not (Bonds Key 24; Execution Contract Refusal 3).
App check 2: reassign MUST confirm, in the action's one transaction, that Permissions' Permitted of the new assignee's actor id on the scope `member` of the list the call carries answers permitted, and MUST answer `denied` and commit nothing where it does not.
App check 3: add task, invite and read list MUST confirm, in the action's one transaction, that List's Read List of the list id the call carries answers the list, and MUST answer `not-known` and commit nothing where it answers none (Bonds Key 21, Bonds Key 24; Execution Contract Refusal 3).
App check 4: sign in MUST confirm, in the action's one transaction and before Session's Issue, that Credential's Read of the credential id Verify answers answers the credential, and MUST answer `not-known` and commit nothing where it answers none (Bonds Key 21, Bonds Key 22, Bonds Key 24; Execution Contract Refusal 3).
App check 5: claim, recall, reassign and move task MUST answer `not-known` and commit nothing where the task App check 1's read answers is a done task (a done task carries Task's Completion Instant, present only while the task is done; Execution Contract Refusal 3).
App check 6: read my lists MUST answer, in the action's one transaction, EVERY list whose list id an active grant of the caller on the scope `member` of the list names AND whose List's Read List answers found, AND MUST NOT answer another list, AND MUST answer the lists in the order of their list ids, ascending (Execution Contract Read 5, which lets a specification name its own order; Execution Contract Logic confinement 10).
App answer 1: an action called with a session whose Validate answers invalid, the lookup-miss outcome of a session token digest no record carries included, MUST answer invalid with Validate's failure as it stands, MUST call no atom's action beyond Session's Validate and MUST commit nothing.
App answer 2: sign in, where Credential's Verify answers failed-verification, MUST answer failed-verification with Verify's failure as it stands and MUST call no Session action (Bonds Follow-up 1).
App answer 3: an action that writes MUST answer the answer of the first atom action the action's row names that writes, or, in add task, the answer of Task's Add whether or not Add wrote, AND MUST carry no answer of another atom action the row names.
```

Term one week: the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone); a done task lies inside it where its completion instant does not precede now by more than that, the instant exactly one week back included (Task's Read; Execution Contract Query 2).

A done task past its week stands on no list the app reads, so every action that runs App check 1 answers `not-known` on it, a second check-off included (refused either way). Where an action writes, its success answer is App answer 3's: add task answers the task id Task's Add answers (the id of the task already there, where Add matches the normalized description to a pending task of the list), make list the list id Make List answers, reassign the new assignment id Reassign answers, accept the accepted answer Accept gives and sign in the issued answer Session's Issue gives, and the place Place Item answers and the grant id Grant answers are the answer of no action. Every other answer of an action is the answer of the atom's call that gave it, each rejection passed through unchanged (Execution Contract Constituent failure 1 to Constituent failure 3), with `denied` for a failed gate and for a reassign App check 2 refuses, Permitted's own answer. Recall on a task with no active assignment answers ok, Assignment's Recall For Task's own answer, where reassign answers `not-known` (its row, once App check 2 admits the new assignee): a recall has nothing to take back and leaves the task as it is, and a reassign has no assignment to give.

## Glue

One line, counted. It carries its birth tag and leaves by promoting, demoting or dying (the glue rule of 2026-11-23). Two have left by demoting. Accept grants is the follow-up bond (Bonds Follow-up), written in the unit `bonds: the follow-up bond kind, accept grants first` (Scott, 2026-11-27 11:17 AM Central). Sign in is a follow-up bond too, Session's Issue following Credential's Verify, written in the unit `composition: Login dissolved, the first dissolve` (Scott, 2026-11-27 6:43 PM Central); it made no atom.

```
claim: claim MUST be Assignment's Assign whose assignee is the caller. {birth: bond candidate}
```

Claim waits for a bond that carries the caller as a value.

## Actions

The app's programming interface, generated, never written by hand. Every action but sign in is called with a session, and is gated as the permission need says (App permission 1, App permission 2, App permission 3). A row names no gate, no refusal of the gate and no key check but those of App check 1, App check 3 and App check 4; every other key check (an actor id's by Read Actor, add task's task id by Task's Read Task) runs as the key bond lowers it, in the action's one transaction before the write (Bonds Key 22): the refusals of an action come in one order, `invalid` for a session Validate refuses (App answer 1), then `denied` for a failed gate, then the checks the row names, in the order it names them, the `not-known` of App check 1, App check 3 and App check 5 standing where Execution Contract Refusal 3 puts it, then each atom's own refusal as the atom's call answers it, passed through unchanged.

| Action | Atoms' actions it calls |
|---|---|
| make list | List's Make List with the caller as author; Permissions' Grant of `author` and `member` on the new list to the caller |
| rename list | List's Rename List |
| delete list | Ordering's Read Order of the list, then Task's Delete of each task id it answers (the on end calls of each follow), then List's Delete List (the on end calls follow), in the one transaction |
| add task | Task's Add (App check 3); Ordering's Place Item of the task Add answers, at the bottom; the action answers the task id Add answers (App answer 3), which, where Add matches the normalized description to a pending task of the list, is the id of the task already there: Add writes nothing, and Place Item leaves that task in its place |
| edit task | Task's Edit (App check 1) |
| move task | Ordering's Move Item (App check 1, then App check 5), the place counted in the sequence Ordering's Read Order gives, the done tasks past the week included: a place is a place of that whole sequence, the place read list answers for a task, so a caller who counts only the tasks it sees counts a place short wherever a done task past its week stands ahead of the place it names |
| delete task | Task's Delete (App check 1; the on end calls follow) |
| claim | Assignment's Assign, the caller as assignee (App check 1, then App check 5; Glue, claim) |
| recall | Assignment's Recall For Task (App check 1, then App check 5) |
| reassign | Assignment's Active For of the task id, then Assignment's Reassign of the assignment it answers (App check 1, then App check 5, then App check 2, then `not-known` where Active For answers none) |
| complete | Task's Complete, the caller as completer (App check 1) |
| invite | Invitation's Initiate, the caller as inviter, the list id as its context, the scope `member` of the list (`<list id>:member`) as its offered scope (App check 3) |
| accept | Invitation's Accept, the caller as accepting identity; Permissions' Grant follows it, of the accepting identity on the offered scope Accept answers (Bonds Follow-up 1, Follow-up 2) |
| decline | Invitation's Decline |
| sign in | Credential's Verify; Session's Issue follows it, of the principal and the credential id Verify answers, `shared todo` as its issued_by_ref and no session duration (Bonds Follow-up 1, Follow-up 2, Follow-up 8; App check 4; App answer 2) |
| sign out | Session's Revoke of the call's session, the caller as revoked_by_ref, the reason `signed out` |
| read my lists | Permissions' Read, then List's Read List of each list id that an active grant of the caller on a scope `member` names, the list id being the scope with its 7-code-point suffix `:member` taken off (Term scope length); the answer carries each list Read List answers found, with its list id, its name and its author, in the order of the list ids, ascending (App check 6) |
| read list | List's Read List (App check 3), Ordering's Read Order, Task's Read with a window of one week (Term one week), Assignment's Active For and History For of each task answered; the answer carries the tasks Task's Read answered, each with its active assignment, its history and its place in the sequence Ordering's Read Order gives, the done tasks past the week counted in that sequence's numbering (the places the answer carries keep the sequence's own numbers and are not renumbered, so a place is missing from the answer wherever a done task past its week stands), in the order Ordering's Read Order gives, and no entry Task's Read did not answer and no task Ordering's Read Order did not give |

Invite passes Invitation's Initiate no invitee and no lifespan, so the lifespan is Invitation's default lifespan, unless the deployment declares another (Invitation Capability requirement 4). Sign in passes Session's Issue no session duration, so the duration is Session's default session duration, unless the deployment configures another (Session Capability requirement 2).

What undoes a write (Execution Contract Undo 4): make list is undone by delete list, rename list by a rename list carrying the earlier name, add task by delete task, edit task by an edit task carrying the earlier description, move task by a move task of the same task back to the earlier place, which restores the order only where no other move task has run on the list since, claim by recall, reassign by another reassign and sign in by sign out; invite has no undoing action in this version, the pending invitation ending by accept, decline, its expiry or the deletion of its list; and complete, delete task, delete list, recall, accept, decline and sign out leave a record that is final (No reopen; a grant is never taken back; a deleted task id or list id is never minted again; Assignment keeps the history of every assignment recall ends; a resolved invitation and a revoked session stay as they are in their atoms), so no undo is owed.

Task, Assignment and Invitation each append their events to the one Event Log, as their journal needs say; the app writes nothing for it. The host holds Event Log's payload cap at a size that every event the three append does not exceed (Bonds journal 10), so no event the app's actions append is refused as over the cap.

## Status

`doing` — see the Ledger. It was done at Final Critique 14, frozen at dfde2aee, a clean delta round counting 0 (Scott's ruling of 2026-11-28 13:50Z: a clean round counting 0 is the page's done round), and once before at Final Critique 12, frozen at d5acdfe7; Task then changed (Add answers the task already there where the description matches a pending task, and a done task no longer counts in the active set), and Final Critique 15 counted one foundational finding on what add task answers, cured, so the page is doing until the delta round that reads the cure. Written by the unit `app: to-do` (2026-11-25, ruled by Scott 7:11 to 7:15 PM Central from the draft of his session); its form passed his design review on 2026-11-28 (7:48 AM Central). The unit `bonds: the follow-up bond kind, accept grants first` (2026-11-27) replaced the glue line accept grants with the follow-up bond: invite offers the scope `member` of the list, and Permissions' Grant follows Invitation's Accept with nothing written. The render's project is demos/todo: its root spec is the target, and CORNERS.md is there. The unit `composition: Login dissolved, the first dissolve` (2026-11-28, ruled by Scott 2026-11-27 6:43 PM Central, "agree") replaced the glue line sign in with a follow-up bond: Session's Issue follows Credential's Verify, of the principal and the credential id Verify answers, with `shared todo` as its issued_by_ref (Bonds Follow-up 8), and App check 4 is its key check; the glue count falls to one, claim. The unit `app: to-do, a done task refuses claim, recall, reassign and move` (2026-11-28, ruled by Scott 2026-11-27 8:02 to 8:06 AM Central) wrote App check 5: claim, recall, reassign and move task answer `not-known` on a done task, read from App check 1's read, which move task now runs too. The unit `app: to-do, a read of my lists for the home page` (2026-11-29, ruled by Scott 9:13 AM Central, "yes") added read my lists, Job 5 and App check 6: Permissions' Read, filtered to the caller's active grants on a scope `member`, and List's Read List of each list id; it is ungated (App permission 3), and its page is the home page after sign in in Contact Layer's page map.

status: doing
last gate: 2026-11-30 — Final Critique 17, a delta round, frozen at 1f721b9a — foundational count 1, not clean
foundational: 2026-11-30 — Final Critique 17 — the app's delete list cascade rested on a closed world the page never stated, so a task the deployment added by a direct call of Task's Add held no Ordering entry and Task's Delete List Tasks ended its id with no on end call owed a value; cured by App permission 12
retired labels: 0

NOTE: End of Shared Todo as an app.
