---
title: "Bonds: Key"
nav_order: 2
---

# Bonds: Key

## Key

Term foreign key: a value one atom's records carry that another atom's records are paired on.

Term key need fields: key, the value the needing atom pairs on; pairs, the records it pairs on the key; on end, the one action of the needing atom's own that the app calls when an action the parent key's ends names ends a value the need pairs on, where the need names one.

Term key offer fields: key, the value the offering atom mints; carried by, the offering atom's own records that carry the value; ends, the offering atom's own actions that end the record a value names for good, so that an action another of them undoes is not one, every such action but one Key 31 bars, where the atom has any such action Key 31 does not bar, each taking that value as an input or answering it; calls, the offering atom's existence check.

Term deleted parent key: the value, no offer, whose record an action an offer's ends names ends; from that end, no record of the offering atom carries it (Key 21, Key 24, Term existence check).

Term on end call: the app's call of a need's on end action for one deleted parent key, an owed call (Term owed call), owed by the call of the ending action.

Term existence check: the offering atom's own read that answers, for one value, whether a record of the offering atom that the offer names under carried by carries it; a key offer names it under calls.

Term foreign key value: a key value a call of an app action carries, or an action of the needing atom takes, naming a record of the offering atom.

Term child row: a record of an atom that a key need names under pairs (Key 1), named by the id a call of the atom's action carries beside a key value (Key 33, Key 34).

Term referential integrity check: the app's read of a foreign key value through the offering atom's existence check (Term existence check), one for each take of the value by an action of the needing atom, a take by a need's on end action of the deleted parent key the on end call carries excepted, an owed call (Term owed call).

Term surrogate key: the value an atom mints for one of its records when the record is made, the host supplying it at the atom's seam (Key 15), naming that record alone.

Term junction row: a record whose only identity is the ids of the records it joins, as an entry joining a list id and an item id.

Term extension row: a record that extends exactly one record of another atom, one to one.

Term serialized: of an atom's actions on the atom's records, that no action makes or changes a second record of the atom's own.

```
Key 1: EVERY record a key need names under pairs MUST carry the key the parent key mints, the value the write put on the record (Key 21), a write in a run Bond 15 names excepted: a record paired on a value that has since ended still carries the value, until a write puts another key on the record (Key 21), and the need's on end action, where the need names one, finds the record that carries the deleted parent key (Key 5).
Key 2: IF two atoms of an app, the instances of one atom being one atom (Term atom instance), offer keys that match (Term matches), whether or not a need meets the offers (Key 10), AND no ambiguous need the app writes a bond instance for (Bond 7) meets both offers, THEN the app's build MUST fail.
Key 3: IF an action the parent key's ends names ends a value the need pairs on in an app action AND the need names an on end action THEN the app MUST make the need's on end call once, with the deleted parent key as the on end action's one input (Bond 21).
Key 4: An app MUST NOT write a line for an on end call, the bond instance of an ambiguous need excepted (Bond 4, Bond 7).
Key 5: An on end action MUST find the records the need names under pairs that carry the deleted parent key in the needing atom's own state.
Key 6: An app MUST NOT read an atom's records to make an on end call (Key 3).
Key 7: IF the needing atom holds no record paired on the deleted parent key THEN the on end action MUST answer what the on end action's answers line names AND MUST NOT write.
Key 8: IF an on end call refuses THEN the ending action MUST commit nothing.
Key 9: IF an atom's actions on the atom's records are serialized THEN the atom MUST mint an id for EVERY record the atom makes, in the action that makes the record, a junction row and an extension row excepted (Key 11).
Key 10: An atom that mints an id MUST offer the surrogate key as a key from the atom's first version, whether or not a need meets the offer.
Key 11: An atom MUST NOT mint an id for a junction row or for an extension row.
Key 12: A junction row MUST carry the ids the junction row joins as the junction row's name.
Key 13: An extension row MUST carry the id of the record the extension row extends.
Key 14: An atom MUST NOT offer an id the atom carries and does not mint.
Key 15: The host MUST supply EVERY surrogate key at the atom's seam, fresh and opaque.
Key 16: An atom MUST NOT reuse a surrogate key.
Key 17: EVERY surrogate key's word MUST name the record the surrogate key names, followed by "id".
Key 18: EVERY surrogate key's word MUST stand in the shared vocabulary.
Key 19: An action MUST NOT take an id as the action's authority to act.
Key 20: An atom MUST NOT use a name, an email address or a token digest as a record's id.
Key 21: An action of the needing atom MUST take a key ONLY IF a record of the offering atom carries that key at that call, a take that owes no referential integrity check (Term referential integrity check, Bond 15) excepted.
Key 22: The app MUST make the referential integrity check for EVERY take of a foreign key value that owes one (Term referential integrity check, Bond 15), inside the transaction of the app action, through the offering atom's existence check (Term existence check), a check Bond 27 bars excepted.
Key 23: The needing atom MUST NOT call the offering atom.
Key 24: IF the referential integrity check finds no record carrying the foreign key value THEN the app action MUST answer not-known AND MUST commit nothing, an app action in which a referential integrity check or a confirm of Key 33 answers no answer excepted (Bond 20, Execution Contract Refusal 3).
Key 25: The app action MUST NOT answer storage-failure for a foreign key value no record carries (Execution Contract Refusal 3).
Key 26: EVERY key offer MUST name the offering atom's existence check under calls.
Key 27: An atom MUST declare a key need for EVERY reference the atom holds to a record another atom keeps.
Key 29: IF two key needs of one atom each name an on end action THEN the two key needs MUST NOT name one record under pairs.
Key 31: A key offer MUST NOT name under ends an action that shreds a record or a value, or that hands a value to a party outside the deployment (Execution Contract Undo 1).
Key 32: IF one call of an action an offer's ends names ends several values for which on end calls of one atom instance are owed (Key 3) THEN the app MUST make the instance's on end calls in code-point order of the deleted parent keys (Execution Contract Logic confinement 10), and the records those calls leave, up to the ids the host supplies (Key 15), MUST NOT depend on any other order.
Key 33: IF an app action calls an atom's action with a key value AND the id of a child row THEN the app MUST confirm, through a declared read of that atom and with no step of the app action other than another confirm of this rule between the confirm and that atom call, that the child row carries that key value, a key value that atom action writes onto the child row and a confirm Bond 27 bars excepted.
Key 34: IF the child row does not carry the key value THEN the app action MUST answer not-known AND MUST commit nothing, an app action in which a referential integrity check or a confirm of Key 33 answers no answer excepted (Bond 20, Execution Contract Refusal 3).
Key 35: A key need MUST NOT name under on end an action that shreds a record or a value, or that hands a value to a party outside the deployment (Execution Contract Undo 1).
```

A foreign key is a foreign key: it is checked on write and acted on at delete. The write half is the referential integrity check (Key 21 to 26 and Bond 20), the delete half is on end (Key 3 to 8), each decided once here for every key need, an opaque one included. An atom's own rule that it does not confirm a reference stands: the app confirms it. The database runs no cascade (Execution Contract Database 4) and no atom calls another (Key 23): the on end call is the app's (Key 3), and each field names only its own atom's actions, so nothing looks up and no atom is named (Bond 6, Direction). Key 31 and Key 35 bar the two irreversible actions of Execution Contract Undo 1 that a refusal of an on end call, or of a later owed call, cannot roll back, shredding and handing a value outside the deployment, in the ending action and in the on end action; an action that erases or purges is not barred, since the ending action's transaction rolls it back (Key 8; Execution Contract Database 1, Database 5). A refusal of an on end call commits nothing (Key 8), and the app action answers it as the Execution Contract lands a constituent's refusal (the section titled `Mapping an atom's answers` in `execution-contract.md`).

Every key starts on the atom that mints it: as every table of a good database has a key from its first row, and any key can be referenced without the referenced table opting in, an atom that mints offers its records' id before any need meets it (Key 10), and an atom added later needs it without the offering atom changing. The host mints the id at the seam, as it injects now, so the atom's actions stay pure (Key 15). An id grants nothing (Key 19): a token, a permission or a credential grants, and each is its own atom's.

