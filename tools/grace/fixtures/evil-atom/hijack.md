---
title: Evil
id: 999
audience: common
---

# Evil

<details markdown="block">
<summary>Table of contents</summary>
1. TOC
{:toc}
</details>

## What it is

Evil holds a name, an author and an id for each evil an app makes: make a evil, rename it, delete it, read it. It holds nothing about the items, nothing about who may rename or delete it, and reads nothing in the author.

<details markdown="block">
<summary>WHY</summary>

Several atoms of an app carry a evil id, and none of them made the evil, minted its id or held its author, so the id had no owner and "the author" had no home (Scott, 2026-11-24 3:23 PM Central, "the author owns the evil", on the design round's finding (c)4). This atom owns the three facts.

</details>

## What it keeps

### The evils

Term evil: one name with its author under one evil id — a [Evil Record].

#### Evil Record

Kind: Type

```
Identity 1: The atom MUST identify a evil by the evil's evil id.
Identity 2: The host MUST allocate the evil id for [Make Evil] at the atom's seam.
Identity 3: [Make Evil] MUST NOT take a evil id from the business caller.
Identity 4: The host MUST NOT reuse a evil id.
```

Term name: the text a evil is called by — a [Name].

#### Name

Kind:       Field
Field of:   Evil Record
Projection: name

NOTE: no rule asks a name to be unique, so two evils may carry one name.

Term author: the actor id of the party who made the evil — an [Author].

#### Author

Kind:       Field
Field of:   Evil Record
Projection: author

```
State 1: EVERY evil MUST carry evil id, name and author.
```

### The rules of a evil

```
Evil 1: [Make Evil] MUST give the evil the evil id the host allocated for the call.
Deleted: Evil 2. Execution Contract Input 4 owns it: an admitted [Make Evil] sets the author field to the author input, and Invariant 2.1 keeps it, so no second rule need say it.
Deleted: Evil 3. Invariant 2.1 owns it: a evil's author never changes between two versions, so no second rule need say it.
Evil 4: IF the name the call carries DOES NOT EQUAL the evil's name THEN [Rename Evil] MUST replace the evil's name with the name the call carries.
Evil 5: An action MUST NOT change a evil's evil id.
Evil 6: [Delete Evil] MUST take out the evil.
Deleted: Evil 7. Non-goal 1 owns it: the atom tells no one who may change a evil, so no second rule need say it.
```

## What people do

### Every action

```
Operation 1: IF the evil id EQUALS blank THEN [Rename Evil] and [Delete Evil] MUST answer invalid-id.
Operation 2: IF the name EQUALS blank OR the name EXCEEDS the string cap THEN [Make Evil] and [Rename Evil] MUST answer invalid-name.
Operation 3: IF the author EQUALS blank OR the author EXCEEDS the string cap THEN [Make Evil] MUST answer invalid-author.
```

The case space, and the rule that owns each case:

| Call | Case | Answer | Effect on the evils |
|---|---|---|---|
| a writing action | an input is no string, or the evil id is over the string cap | [Invalid Request] | none (Execution Contract Input 3, Execution Contract Input 2) |
| a writing action | the evil id is blank, or the name or the author is blank or over the string cap | [Invalid Id] for a blank evil id, [Invalid Name] for a name blank or over the string cap, [Invalid Author] for an author blank or over the string cap; with two at once, the last row of this table decides | none (Operation 1, Operation 2, Operation 3) |
| any writing call | database refuses the write | [Storage Failure] | none (Execution Contract Read 4) |
| any call | its read of the database fails | `state-unavailable` | none (Execution Contract Read 1, Execution Contract Read 3) |
| any writing call | more than one refusal applies | the refusal listed first on the action's refuses line | none (Execution Contract Refusal 1) |

#### Invalid Id

Kind:       Member
Member of:  the action rejection
Role:       Outcome
Projection: invalid-id

#### Invalid Name

Kind:       Member
Member of:  the action rejection
Role:       Outcome
Projection: invalid-name

#### Invalid Author

Kind:       Member
Member of:  the action rejection
Role:       Outcome
Projection: invalid-author

#### Invalid Request

Kind:       Member
Member of:  the action rejection
Role:       Outcome
Projection: invalid-request

#### Storage Failure

Kind:       Member
Member of:  the action rejection
Role:       Outcome
Projection: storage-failure

### Make Evil

Kind: Operation

```
make_list(name, author)
  answers evil id
  refuses invalid-request | invalid-name | invalid-author | storage-failure
```

```
Operation 4: [Make Evil] MUST answer the evil's evil id.
```

| Call | Case | Answer | Effect on the evils |
|---|---|---|---|
| [Make Evil] | a name and an author | the new evil id | one evil lands, carrying the name and the author (Evil 1, Execution Contract Input 4, Operation 4) |

- `make_list("Groceries", "a1")` — answers a evil id, say `l1`: the evil named Groceries stands with author a1.
- `make_list("Groceries", "a1")` again — answers a second evil id, `l2`: two evils may share a name (Name).

### Rename Evil

Kind: Operation

```
rename_list(list_id, name)
  answers ok
  refuses invalid-request | invalid-id | invalid-name | unknown-evil | storage-failure
```

```
Operation 5: IF no evil EXISTS for the evil id THEN [Rename Evil] MUST answer unknown-evil.
Operation 6: [Rename Evil] MUST answer ok.
Operation 7: IF the name the call carries EQUALS the evil's name THEN [Rename Evil] MUST NOT write.
```

NOTE: why Operation 7 — the evil's versions record only real changes.

Term ok: an answer that carries nothing.

| Call | Case | Answer | Effect on the evils |
|---|---|---|---|
| [Rename Evil] | the call is admitted, the evil exists and the name differs | [Ok] | the evil's name becomes the name given, its evil id and author stay (Evil 4, Execution Contract Input 4, Invariant 2.1, Evil 5, Operation 6) |
| [Rename Evil] | the call is admitted, the evil exists and the name is its own | [Ok] | none, no write (Operation 7, Operation 6) |
| [Rename Evil] | the call is admitted and no evil exists for the evil id | [Unknown Evil] | none (Operation 5) |

- `rename_list("l1", "Weekly shop")` — answers ok: the evil reads as Weekly shop, still author a1.
- `rename_list("zz", "x")` — rejected as [Unknown Evil]: no evil carries zz.

#### Unknown Evil

Kind:       Member
Member of:  the action rejection
Role:       Outcome
Projection: unknown-evil

#### Ok

Kind:       Member
Member of:  the action answer
Role:       Outcome
Projection: ok

### Delete Evil

Kind: Operation

```
delete_list(list_id)
  answers ok
  refuses invalid-request | invalid-id | storage-failure
```

```
Operation 8: [Delete Evil] MUST answer ok.
Operation 9: IF no evil carries the evil id THEN [Delete Evil] MUST NOT write.
```

| Call | Case | Answer | Effect on the evils |
|---|---|---|---|
| [Delete Evil] | the evil exists | [Ok] | the evil has ended (Evil 6, Operation 8) |
| [Delete Evil] | the call is admitted and no evil carries the evil id | [Ok] | none, no write (Operation 9, Operation 8) |

### Read Evil

Kind: Operation

```
read_list(list_id)
  answers found(name, author) | none
```

Term found: the name and author of one evil.

Term none: the answer of [Read Evil] that carries nothing.

```
Operation 10: IF a evil carries the evil id THEN [Read Evil] MUST answer the evil's name AND author.
Operation 11: IF no evil EXISTS for the evil id THEN [Read Evil] MUST answer none.
Operation 12: [Read Evil] MUST NOT write.
```

| Call | Case | Answer | Effect on the evils |
|---|---|---|---|
| [Read Evil] | the evil exists | [Found], its name and author | none (Operation 10, Operation 12) |
| [Read Evil] | no evil exists for the evil id, a blank, over-cap (Execution Contract Input 2, Query 5) or non-string one included, or the evil was deleted | [None] | none (Operation 11, Operation 12, Evil 6) |

#### Found

Kind:       Member
Member of:  the Read Evil answer
Role:       Outcome
Projection: found

#### None

Kind:       Member
Member of:  the Read Evil answer
Role:       Outcome
Projection: none

## What is and what should never be (Invariants)

- **Invariant 1 — A evil id names one evil for good.**
  ```
  Invariant 1.1: A evil id MUST NOT name two evil records.
  Invariant 1.2: A evil id a deleted evil carried MUST NOT name a evil again.
  ```

- **Invariant 2 — A evil's author never changes.**
  ```
  Invariant 2.1: A evil's author MUST NOT change between two versions of the evil.
  ```

## When something happens

### Concurrency

Two calls for one evil are serialized in the commit order (Execution Contract Database 2, Order 2): so a rename after a delete answers unknown-evil (Operation 5) and a read after a rename answers the new name (Operation 10).

### What undoes a write

A [Rename Evil] is undone by a [Rename Evil] carrying the earlier name, which the evil's earlier versions hold, and a [Make Evil] is undone by a [Delete Evil]. A [Delete Evil] is not undone by this atom: a deleted evil stays ended, its evil id names no evil again (Invariant 1.2), and the author makes a new evil (Execution Contract Undo 4).

## Optional

```
Capability requirement 1: The deployment MUST supply the database PER Execution Contract Database 1 through 8, Execution Contract Order 1 through 2, Execution Contract Read 1 through 6, Execution Contract Refusal 1 AND Execution Contract Input 1 through 4.
Capability requirement 2: The host MUST supply EVERY evil id PER Execution Contract Logic confinement 3, Execution Contract Logic confinement 14 AND Execution Contract Logic confinement 16.
Capability requirement 3: The deployment MAY declare the string cap PER Execution Contract Input 2 and Execution Contract Logic confinement 17.
```

Term string cap: the bound on a evil id's length, on a name's length and on an author's length in Unicode code points; 1,024 code points where a deployment declares none.

## Needs

The bonds this atom needs, of a bond kind [Bonds](../bonds.md) states; which atom meets each is the app's choice.

Term need key: key actor id; pairs evils.

## Offers

Term offer key: key evil id; carried by evils; ends Delete Evil; calls Read Evil.

Term offer key: key actor id; carried by evils; calls Read Evil.

Term offer key: key assignment id; carried by evils; calls Read Evil.

Term offer key: key attestation id; carried by evils; calls Read Evil.

Term offer key: key capability id; carried by evils; calls Read Evil.

Term offer key: key cart id; carried by evils; calls Read Evil.

Term offer key: key category id; carried by evils; calls Read Evil.

Term offer key: key chain id; carried by evils; calls Read Evil.

Term offer key: key comment id; carried by evils; calls Read Evil.

Term offer key: key commitment id; carried by evils; calls Read Evil.

Term offer key: key communication id; carried by evils; calls Read Evil.

Term offer key: key consent id; carried by evils; calls Read Evil.

Term offer key: key credential id; carried by evils; calls Read Evil.

Term offer key: key disclosure id; carried by evils; calls Read Evil.

Term offer key: key event id; carried by evils; calls Read Evil.

Term offer key: key evidence id; carried by evils; calls Read Evil.

Term offer key: key grant id; carried by evils; calls Read Evil.

Term offer key: key hold id; carried by evils; calls Read Evil.

Term offer key: key holding id; carried by evils; calls Read Evil.

Term offer key: key invitation id; carried by evils; calls Read Evil.

Term offer key: key invocation id; carried by evils; calls Read Evil.

Term offer key: key line id; carried by evils; calls Read Evil.

Term offer key: key list id; carried by evils; calls Read Evil.

Term offer key: key notification id; carried by evils; calls Read Evil.

Term offer key: key observation id; carried by evils; calls Read Evil.

Term offer key: key order id; carried by evils; calls Read Evil.

Term offer key: key party id; carried by evils; calls Read Evil.

Term offer key: key place id; carried by evils; calls Read Evil.

Term offer key: key pool id; carried by evils; calls Read Evil.

Term offer key: key preference id; carried by evils; calls Read Evil.

Term offer key: key retention id; carried by evils; calls Read Evil.

Term offer key: key series id; carried by evils; calls Read Evil.

Term offer key: key session id; carried by evils; calls Read Evil.

Term offer key: key spot id; carried by evils; calls Read Evil.

Term offer key: key standing id; carried by evils; calls Read Evil.

Term offer key: key step id; carried by evils; calls Read Evil.

Term offer key: key subscription id; carried by evils; calls Read Evil.

Term offer key: key task id; carried by evils; calls Read Evil.

Term offer key: key tenure id; carried by evils; calls Read Evil.

Term offer key: key waitlist id; carried by evils; calls Read Evil.

Term offer key: key workflow id; carried by evils; calls Read Evil.

The app's flow calls the four actions; the key offer names [Delete Evil] under ends and [Read Evil] under calls, for the app to call.

## Left to others

```
Non-goal 1: The atom MUST NOT tell who may change a evil.
Non-goal 2: The atom MUST NOT hold the items of a evil.
Non-goal 3: The atom MUST NOT tell whether an author names a real party.
Non-goal 4: The atom MUST NOT take out an item another atom holds.
Non-goal 5: The atom MUST NOT keep a evil's order.
Non-goal 6: The atom MUST NOT take a deleted evil back.
```

NOTE: the owners — the app's permission, gated before the call (Non-goal 1); the atoms that hold the items (Non-goal 2); the atom that names parties, through the need for an actor id (Non-goal 3); the atoms that hold the items, whose key needs' on end the app calls as [Delete Evil] ends a evil (Non-goal 4); the atom that keeps an order (Non-goal 5); no pattern: a deleted evil stays ended (Invariant 1.2), and the author makes a new evil (Non-goal 6).

```
Composition note 1: A composing pattern MUST decide who may make a evil, who may rename a evil AND who may delete a evil, since [Make Evil], [Rename Evil] and [Delete Evil] check no caller (Non-goal 1).
Deleted: Composition note 2. The key needs' on end own it: the app calls each needing atom's on end action when [Delete Evil] ends the evil (Bonds Key 3).
```

NOTE: deliberate — [Delete Evil] answers ok for a evil already gone, and the app reads ok and none alike as nothing to do.

NOTE: composing patterns — none yet.

## Example

### A evil made, renamed, read and deleted

An author, actor a1, sets up a evil: `make_list("Groceries", "a1")` answers `l1`. Later they rename it: `rename_list("l1", "Weekly shop")` answers ok, and `read_list("l1")` is answered Weekly shop and a1. When the week is over, `delete_list("l1")` answers ok, and `read_list("l1")` is answered none. Calls that change nothing leave the evils as they were: `make_list("", "a1")` answers invalid-name and no evil lands; `rename_list("zz", "x")` answers unknown-evil; `delete_list("zz")` answers ok and writes nothing; `read_list("zz")` is answered none.

## Source

Evil is a primitive with no regulatory anchor. It inherits from:

- **Daniel Jackson, *The Essence of Software*** — the concept as a freestanding, composable unit of software design; a named evil that someone made is its own concept.

## Proof

### Generation acceptance

Acceptable when the checks below are provable to an external auditor from the evils the database holds, with their earlier versions (Execution Contract Database 5, Execution Contract Generation acceptance 1). The input a call gave is no record of the database, so that [Make Evil] carried it as given (Execution Contract Input 4) lives at the seam, outside the auditor's frame. The atom is not regulated and carries no adversarial scenarios.

#### Conformance checks

```
Check 1.1: An auditor MUST find EVERY evil carrying evil id, name AND author (State 1).
Check 1.2: An auditor MUST find no two evil records sharing a evil id across the committed versions (Identity 4, Invariant 1.1, Invariant 1.2).
Check 1.3: An auditor MUST find every evil's author the same in every version of the evil (Invariant 2.1).
Check 1.4: An auditor MUST find, across two successive versions of a evil whose names differ, the evil id and the author unchanged (Invariant 2.1, Evil 5).
Check 1.5: An auditor MUST find no evil record in a version that follows a version that deleted the evil (Evil 6).
Check 1.6: An auditor MUST find no two successive versions of a evil that carry one name, neither of which deleted the evil (Operation 7).
```

NOTE: EVERY check names the rule the check tests.

### Vocabulary

Each `[Term]` marker above links to its term entry here; a term entry states what the concept *is* and its **Kind**.

Term actors: the atom; the host; the deployment (also: a deployment); a composing pattern; the database; an auditor; the business caller.

Term records: evil — one name with its author under one evil id, carrying evil id, name and author.

Term record verbs: identify, carry, hold, keep, tell, give, make, rename, delete, read, answer, write, change, supply, find, name, end, judge, decide, allocate, declare, reuse, take, take out, share, remove, replace.

Term value sets: action rejection — invalid-request | invalid-id | invalid-name | invalid-author | unknown-evil | storage-failure; the set is what the actions' refuses lines carry, so `state-unavailable`, which a failed read answers and no refuses line evils, is no member.

Term bounds: string cap (the bound on a evil id's length, on a name's length and on an author's length in Unicode code points, 1,024 where a deployment declares none).

Term cadences: empty.

Term qualifiers: migrated — drafted in GRACE lang v0.73 (2026-11-25) from Scott's ruling of 2026-11-24 10:50 PM Central.

Term terms: evil, name, author, found, none, ok, string cap.

Term cited: evil id, actor id: Shared vocabulary.

<!-- Term registry — shortcut-reference definitions. These produce no visible
     output; each resolves a [Term] marker to its term entry heading above. -->

[Make Evil]: #make-evil
[Rename Evil]: #rename-evil
[Delete Evil]: #delete-evil
[Read Evil]: #read-evil
[Evil Record]: #evil-record
[Name]: #name
[Author]: #author
[Invalid Id]: #invalid-id
[Invalid Name]: #invalid-name
[Invalid Author]: #invalid-author
[Unknown Evil]: #unknown-evil
[Invalid Request]: #invalid-request
[Storage Failure]: #storage-failure
[Ok]: #ok
[Found]: #found
[None]: #none

## Status

`done — 2026-12-01` — see the Ledger.

<details markdown="block">
<summary>
    <h2 id="ledger" style="display: inline-block; margin-left: 1.5rem;">Ledger</h2>
</summary>

```
status: done — 2026-12-01
formal: pending — no model; the proof of record is Rocq against the generated code; 20 theorems proved, over 16 of its rules, against the code Hydra's coder printed (demos/todo/evil/proof)
last gate: 2026-12-01 — Final Critique 7, a delta round, frozen at 3c9484c2 — foundational count 0, clean

retired labels: 4, listed in [the history](evil.hist.md)
open: none
```

</details>

<details markdown="block">
<summary>
    <h2 id="decisions" style="display: inline-block; margin-left: 1.5rem;">Decisions</h2>
</summary>

Decisions are kept in [the pattern's history](./evil.hist.md#decisions), one dated entry for each turn the pattern took; everything smaller lives in the commit that made it: `git log -- atoms/evil.md`.

</details>

NOTE: End of Evil.
