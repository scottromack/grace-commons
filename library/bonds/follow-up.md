---
title: "Bonds: Follow-up"
nav_order: 5
---

# Bonds: Follow-up

## Follow-up

Why a kind: an app action in which one atom's action, answering, is followed by another atom's action fed from that answer cannot say so with the kinds before it (their rows, under *What it is*; the to-do app's glue line accept grants is the case). A key need's on end comes nearest, a call the app makes in another action's transaction (Key 3 to Key 8), but it runs only when an action ends a value and takes that value alone. So follow-up is written. Its fields first named a subject and a scope; the unit `composition: Login dissolved, the first dissolve` gave it the values the runs action takes instead, since Session's Issue, following Credential's Verify, takes an actor id and a credential id and no scope.

Term follow-up: an action of one atom that the app calls after an action of another atom answers a named answer, in the same app action and the same transaction, fed from that answer.

Term follow-up need fields: runs, the one action of the needing atom's own that the app calls as the follow-up; takes, the values the runs action takes from the followed answer as its first inputs, in the order of those inputs with no place left blank between them, blank as a whole where the runs action takes no value from it (Follow-up 8).

Term follow-up offer fields: after, the one action of the offering atom's own whose answer can be followed; answering, the answers of that action a follow-up follows, the arms of its answers line (Closed vocabulary 25); carries, the values each of those answers carries, in the order the answer carries them, blank where every answer named under answering carries no value.

Term followed action: the action a follow-up offer names under after.

Term follow-up call: the app's call of a need's runs action for one answer of the followed action that the parent key names under answering, an owed call (Term owed call), owed by the call of the followed action.

```
Follow-up 1: IF a followed action answers in an app action an answer the parent key names under answering THEN the app MUST make the follow-up call once (Bond 21).
Follow-up 2: The app MUST take EVERY value the need names under takes from the followed action's answer, the value in each place of the need's takes from the value in the same place of the answer.
Follow-up 3: An app MUST NOT write a line for a follow-up call, the bond instance of an ambiguous need excepted (Bond 4, Bond 7); the value Follow-up 8 has the app's Actions table name is no line for the call.
Follow-up 4: An app MUST NOT read an atom's records to make a follow-up call (Follow-up 2, Follow-up 8).
Follow-up 5: IF a follow-up call refuses THEN the followed action MUST commit nothing.
Follow-up 6: IF a follow-up need meets no offer of the app's atoms THEN the app MUST make no follow-up call for the need.
Follow-up 7: A follow-up offer MUST name under answering ONLY answers the action the offer names under after gives AND EVERY one of those answers MUST carry, in order, one value of EVERY word the offer names under carries AND no other value.
Follow-up 8: IF the runs action takes an input for which the need names no value under takes THEN the app MUST supply that input from the app's own action AND the app's Actions table MUST name the value.
Follow-up 9: A follow-up offer MUST NOT name under after an action Execution Contract Undo 1 makes irreversible.
Follow-up 11: IF a follow-up call and a second follow-up call of one atom instance, or a follow-up call and an on end call of one atom instance, or two on end calls of one atom instance for one deleted parent key, can be owed after one call of one action answers THEN the app's build MUST fail (Key 3, Follow-up 1).
Follow-up 12: A follow-up need MUST NOT name under runs an action that shreds a record or a value, or that hands a value to a party outside the deployment (Execution Contract Undo 1).
```

The follow-up call is the app's, made from the need line in the followed action's app action, so the followed atom never learns what follows it (Direction). Where needs of atom instances meet one offer, the app makes all the calls (Follow-up 1) in the order Term owed call gives: no instance reads another's records and each keeps records of its own (Term atom instance), so the order shows in a stream their journal needs share (journal 8), a refusal of any undoes all (Follow-up 5), and the app action answers the refusal as the Execution Contract lands a constituent's (the section titled `Mapping an atom's answers` in `execution-contract.md`). Two calls of one atom instance that one answered call can owe, whether a follow-up call and a second follow-up call, a follow-up call and an on end call, or two on end calls for one deleted parent key, fail the build (Follow-up 11), whether one offer serves the two needs or two offers name one action: their two calls act on the one set of records the instance keeps, so the order of the two calls would leave different records. A call that ends several values owes an on end call for each (Key 3), and one instance taking several of them after that call fails no build, the calls leaving the same records, up to the ids the host supplies, in every order (Key 32). A follow-up need that meets no offer asks nothing of the app (Follow-up 6), as a need's on end meeting an offer with no ends never fires. Follow-up 9 bars every action Execution Contract Undo 1 makes irreversible, an erasure and a purge included, where Key 31, Key 35 and Follow-up 12 bar the shred and the hand-off alone, the ending action, the on end action and the runs action standing in the transaction a refusal rolls back, which a shred and a hand-off outlast: the unit `bonds: no follow-up after an action that cannot be undone` (2026-11-29) took Follow-up 9 as written, and Key 31 was written the narrower after it.
