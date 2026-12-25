---
title: Bonds
nav_order: 4
---

# Bonds

## What it is

A bond is how two atoms connect without either naming the other (Scott, 2026-11-23 5:17 PM Central, on the bond shape; 5:19 PM: "make atoms truely atomic"). A bond kind is stated once, here. Each atom states what it needs, on a Needs line, and what it offers, on an Offers line, each line of a bond kind this page states and typed in each typed field (Term typed field) by the words of [the shared vocabulary](./shared-vocabulary.md). Where an app picks two atoms and one's need meets exactly one offer, the bond forms and the app writes nothing; an app writes a bond only where a need meets more than one offer (Term ambiguous need). No bond instance lives outside an app, and no page stands between atoms as a container. An app's page states a need the same way, and never an offer. No need line names an atom (Bond 6).

Atoms are siblings on one plane (Scott, with GLM, 2026-11-24). Each knows only its own joint: its needs and offers by bond kind. The route through them is the app's, and the app may call any atom of the app at any point of its flow, the same atom more than once. Bond kinds are the only doors between atoms. Direction 2 fails a cycle of needs, never an app calling an atom twice: the app's flow writes no edges.

It holds the bond kinds lines have landed on, and no others: lock and key, which the first fifty bond-candidate lines landed on, journal, permission, which the offer line of an atom that holds standings landed on, follow-up, which the to-do app's glue line accept grants landed on, outcome, which Contact Layer's no answer case landed on, and seal, which the Sealer draft's Seal call landed on. A bond kind is written here when a line lands on it, and not before, and only when a need cannot be said with the bond kinds that exist, shown in writing beside the bond kind (Scott, 2026-11-24 7:36 to 7:52 AM Central: "as small as possible but not smaller"). The law of the bonds: needs bind to bond kinds, offers stand on atoms, and no name crosses an edge.

What each kind is, and what a later kind needed that it cannot say. Each kind after lock and key, the first two, names in its *Why a kind* its own case and the rows above it that fail the case; a new kind adds a row.

| Kind | What it is | What it cannot say |
|---|---|---|
| lock | one holder at a time over a key, for a span (Term lock) | records kept and read back in order; whether a party holds a standing, its time left answering only how much of a lease is left; an action run on another's answer; a proof cut over records and how far such proofs reach (Term seal); a showing |
| key | a value records carry, checked on write and acted on at end (Term foreign key) | records kept and read back; a standing asked and answered, its one call answering only whether a record carries a value; a party and a scope carried from an answer, its on end taking the deleted parent key alone; a proof cut over records and how far such proofs reach (Term seal); a showing |
| journal | records appended, kept unchanged and read back by range (Term journal) | a standing withdrawn, since a kept record stays (journal 1) and is never asked for by content (journal 5); an action run; a proof cut over records and how far such proofs reach (Term seal); a showing |
| permission | a subject's standing to take an action of one scope, answered permitted or denied (Term permission) | an action run: it asks and changes nothing; a proof cut over records and how far such proofs reach (Term seal); a showing |
| follow-up | an action the app calls after another atom's action answers a named answer, in that action's transaction (Term follow-up) | a call that gets no answer, which has answered nothing to follow; a proof cut over records and how far such proofs reach (Term seal); a showing, which is no action |
| outcome | the showing of one case of a call that the needing atom leaves to another atom (Term outcome) | a proof cut over records and how far such proofs reach, read back (Term seal): an outcome only shows |
| seal | a proof the needing atom has the offering atom cut over a record set it names, and how far the offering atom's proofs reach read back (Term seal) | an action run on another's answer, a scheduled leg owing no follow-up call (Bond 15); records appended and read back; an outside system's seal, which is a contract's (Contracts, What it is); a showing |

## The bond line

Term need line: a `Term need <kind>:` declaration on an atom or on an app's page, one for each need of the bond kind the atom or the app has: each need field of the bond kind that the need names, as the field's name and the field's value, the fields separated by semicolons.

Term offer line: a `Term offer <kind>:` declaration on an atom, one for each offer of the bond kind the atom makes, in the need line's form, with the offer fields of the bond kind that the offer names.

Term need field: a field of a need line, binding one value or one list: a typed one as a declared word or a type.

Term offer field: a field of an offer line, declaring what the offer admits or gives: a typed one as the word or the type of the values it admits.

Term typed field: a field whose value is a word the shared vocabulary declares or a type it names.

Term list field: a field whose value is a list of words, separated by commas.

Term typed list field: a list field whose order counts and each of whose words is a word the shared vocabulary declares or a type it names.

Term per-call field: a field whose value names, for each call of the line's calls, the call, a colon and the call's words as a list, the calls separated by slashes.

Term per-action field: a field whose value names, for each action of the need's actions, the action, a colon and the action's words as a list, the actions separated by slashes.

Term one-action field: a field whose value is the name of one action, the needing or offering atom's own.

Term blank field: a field of a need line or an offer line that names nothing: no value, for a list field no word, for a per-call field no call. Two lines agree on a field both leave blank and differ on a field one leaves blank and the other names (Bond 16, Bond 17).

Each field is, on a need and on an offer, of the kind the table gives it for that side, a typed field, a list field, a typed list field, a per-call field, a per-action field or a one-action field, and of no other; a field the table gives no kind holds a word or words that Bond 2 never matches, and where a rule of its bond kind compares it, that rule says how (Outcome 7, seal 1). The gate reads the typed and typed list rows (check.py `BOND_TYPED`, `BOND_TYPED_LISTS`), and a test holds the table to the field Terms below.

| Field | Kind | Need fields of | Offer fields of |
|---|---|---|---|
| key | typed | lock, key | lock, key |
| holder | typed | lock | lock |
| span | typed | lock | lock |
| keep | typed | journal | journal |
| tamper | typed | journal | journal |
| subject | typed | permission | permission |
| scope | typed | permission | permission |
| takes | typed list | follow-up | |
| carries | typed list | | follow-up, key |
| calls | list | lock, journal, permission, outcome, seal | lock, key, journal, permission, outcome, seal |
| arms | list on a need, per-call on an offer | lock, journal, permission, seal | lock, journal, permission, seal |
| writes | list | lock | |
| records | list | journal | |
| pairs | list | key | |
| agrees on | typed | key | |
| not before | typed | key | |
| per | | key | |
| carried by | list | | key |
| ends | list | | key |
| actions | per-action | permission | |
| answering | list | | follow-up |
| places | list | outcome | outcome |
| controls | list | | outcome |
| on end | one-action | key | |
| runs | one-action | follow-up | |
| after | one-action | | follow-up |
| case | | outcome | outcome |
| row | | outcome | |
| reach | | seal | seal |
| stream | | journal, seal | |
| order | | | journal |

Term optional field: a field a line may leave blank (Term blank field), and no other: a journal need's keep, tamper and stream, a key need's on end, agrees on, not before and per, a follow-up need's takes, a follow-up offer's carries, an outcome need's row, a seal need's stream, a key offer's ends and carries and an outcome offer's controls, each the field its Term need fields or Term offer fields gives with a condition under which the line names it (Bond 18, Bond 19).

Term closed list: a need's calls, arms and actions, and an outcome need's calls, each of which states the whole of what it reaches where the need names it (Bond 22).

Term partial failure: a failure the Execution Contract answers, such as state-unavailable or storage-failure, which is none of a bond kind's answers: the app action that makes the call, for a seal call the call of the needing atom in which the host makes it (seal 2), that call standing in the app action's place whether or not an app action makes it (Bond 15), lands it as the Execution Contract says (Read 1, Partial failure 1 to Partial failure 3).

Term matches: two typed words match where the two name one word, the two name one declaration type, or one of the two names a declaration type and the other names a word of that type.

Term ambiguous need: of an app, a need that meets one offer of the app's atom instances and a second offer of the app's atom instances, the offers of two atoms, the offers of two instances of one atom and two offers of one instance alike, an atom the app lists more than once offering its one offer from each of its instances (Term atom instance).

Term meets: a need meets an offer where the two lines satisfy Bond 1, Bond 2 and Bond 3, and journal 9 where the bond kind is journal, Outcome 7 where it is outcome and seal 1 where it is seal.

Term parent key: of a need, the one offer that serves the need (Bond 7, Bond 8).

Term unmet need: of an app, a need of one of the app's atoms that meets no offer of the app's atoms, a follow-up need (Follow-up 6) and an outcome need (Outcome 3) excepted. A contract need is no bond need: the app meets it at the edge ([Contracts](./contracts.md), Contract 5).

Term call timeout: of a need, the longest time, measured by the host at the seam the call is made through, outside the app action's one reading (Execution Contract Logic confinement 19), from the issue of one call of the need's bond kind, an owed call (Term owed call) included, to the call's answer, an acquire's wait while the key is held not counted in its pause part, an acquire being measured by the call timeout, plus the lock wait timeout: one setting of the needing atom, of the app for an app page need, default 1 second, which the deployment overrides at the seam and which is read at the start of the needing atom's instance, at the build of the app (Term build) for an app page need, and holds until the next start or build (Execution Contract Logic confinement 17, the build standing in an app page need's start), every call of the need's bond kind being measured against that one reading, whoever issues the call. A needing atom that names the bound its own way, such as pause bound, names that value as the default of its one setting, which the deployment overrides at the seam, and no needing atom owes a declaration of the bound.

Term no answer: a call of a need's bond kind that returns neither the call's answers nor a refusal within the call timeout, plus the lock wait timeout for an acquire, or whose answer is lost (Execution Contract Error model 1), or that returns an answer or a refusal that the arms of the need leave out, where the need names arms, a partial failure excepted (Term closed list, Term partial failure). It stands from the first instant past the call timeout, plus the lock wait timeout for an acquire, a lost answer's included, and for such an answer or refusal from the instant it reaches the call's caller, the app for an owed call (Term owed call) and the needing atom for every other call; an answer or a refusal that reaches the call's caller later changes nothing: the call stays no answer, and the answer or refusal is read as the answer of no call.

Term owed call: a call of a need's bond kind that the app makes for another call, the owing call, and no step of an atom makes: the referential integrity check, owed by the call of an action of the needing atom that takes a key (Term referential integrity check); the on end call, owed by the call of an action the parent key's ends names that ends a value (Term on end call); and the follow-up call, owed by the call of the followed action that answers an answer the parent key names (Term follow-up call). A referential integrity check is made before the owing call's write commits or, for a take, before the owing call reads or acts on the record that carries the key, an on end call and a follow-up call immediately after the owing call answers and before the next call of the owing call's app action's own flow, or before the app action answers where no call of that flow follows. Where one owing call owes calls of atom instances, the app makes them instance by instance in the order it lists the atom instances, all the calls owed to one instance before any call owed to the next.

Term build: of an app, the making of the app from its page and the atoms its page lists; an app whose build fails is not made.

Term app page need: a need line on an app's page, which every rule on this page reads as a need of the app's page alone, no atom of the app owning it, the app's page standing as a needing atom the app lists once (Term layer), so Term ambiguous need, Term unmet need, Bond 1, Bond 4, Bond 7 to Bond 10, Bond 12, Bond 16, permission 2 to permission 6, journal 14, journal 15 and seal 2 to seal 7 read the page as that atom, an app action that makes a read or a seal call for the page's need standing as that atom's action in journal 15 and seal 2.

Term atom instance: of an app, one copy of an atom the app lists, keeping records of its own; an app that lists an atom twice holds two instances of it, each need of the atom is a need of each instance, and each offer of the atom is an offer of each instance.

Term instance name: of an atom an app lists more than once, the name the app gives each of its instances, no two instances of the app sharing one name: the atom's name after one or more words of the app's own, written as the link text of the instance's line in the app's list of atoms, such as `task Ordering`.

Term bond instance: the line an app writes naming an ambiguous need, the atom instance whose need it is where the app lists the needing atom more than once, and the one offer, of the offers the need meets, that serves it, with the atom instance whose offer it is where the app lists the offering atom more than once.

A bond instance names its need as `<atom>'s <kind> need [of <words>] [that pairs <records>]` and the serving offer as `<atom>'s <kind> offer [of <words>]`, each written by these steps, which `derive_bonds.describe` follows and its test holds to this form (Scott, 2026-12-08 3:48 PM Central, shape A):

1. `<atom>` is the instance name where the app lists the atom more than once (Term instance name), so two instances' lines read apart, and `the app` where the need stands on the app's page (Term app page need). `<kind>` is the bond kind.
2. Where the atom declares more than one need of the kind, or makes more than one offer of the kind, the line is named further: `that pairs <records>` names a need's records under pairs, where it names any, and alone names two key needs that pair different records, which take no `of <words>`.
3. Where `that pairs` does not alone name the line, `of <words>` names it: the line's values of the fields in which the lines of that kind do not all agree, taken in the order of the bond kind's Term need fields, or of its Term offer fields for an offer, separated by semicolons, until the values taken name the line alone; a field the line leaves blank is written `no <field>`, a list field's value as its line writes it, the words separated by commas, and a per-call field's value as Term per-call field writes it, and a per-action field's value as Term per-action field writes it.
4. Since key is the first field of a key need and of a key offer, two key needs that pair the same records and name different keys are named by the key word (Scott, 2026-12-07 2:03 PM Central), and a key offer by the key it mints where no other key offer of the atom names the same key; lines that name the same key take the fields after it, as step 3 says.

```
Bond 1: A need MAY meet an offer ONLY IF the two lines name one bond kind AND the two lines stand on two atoms, the instances of one atom being one atom (Term atom instance).
Bond 2: A need MAY meet an offer ONLY IF (a) for EVERY typed field of the need the need does not leave blank, a key need's agrees on and not before excepted, the need's field and the offer's field of the same name match, a keep for which the need and the offer each name a length excepted (journal 9) AND (b) a key need's agrees on and not before, where the need names them, each match a word of the offer's carries.
Bond 3: A need MAY meet an offer ONLY IF (a) EVERY word of the need's calls IS IN the offer's calls AND (b) EVERY word of the need's arms IS IN the arms the offer names for one or more of the calls the need's calls name AND (c) the number of words of the need's takes DOES NOT EXCEED the number of words of the offer's carries AND (d) EVERY word of the need's takes matches the word in the same place of the offer's carries.
Bond 4: An app MAY write a bond instance ONLY IF a need of one of the app's atoms is an ambiguous need.
Bond 5: A bond instance MUST NOT stand outside an app.
Bond 6: A need line MUST NOT name an atom.
Bond 7: IF a need of one of the app's atoms is an ambiguous need THEN the app MUST write one bond instance for the need.
Bond 8: IF a need of one of the app's atoms meets EXACTLY ONE offer of the app's atoms THEN that offer MUST serve the need.
Bond 9: EXACTLY ONE instance of an atom MUST serve EVERY need of the app that meets one of the atom's offers AND is no ambiguous need.
Bond 10: IF a need of one of the app's atoms is an unmet need THEN the app's build MUST fail.
Bond 11: A need of an atom read alone, outside any app, MAY meet no offer, no call of the need's bond kind then being made for the need, and the atom's own rules own what the atom's writes and appends under the need come to (Bond 15).
Bond 12: IF a need of one of the app's atoms is an ambiguous need THEN EXACTLY ONE instance of the atom whose offer the need's bond instance names MUST serve the need.
Bond 13: An app's page MUST NOT carry an offer line.
Bond 14: A bond instance MUST name EXACTLY ONE need and EXACTLY ONE offer, each in the form of Term bond instance.
Bond 15: IF a run of an action an offer names under ends or under after, or of an action of the needing atom that writes or appends under the need, takes place outside every app action of the app, alone or as a scheduled leg, THEN the app MUST make no owed call (Term owed call) for that run, and the needing atom's rules own what the needing atom's writes and appends under the need come to, a call of the need's bond kind that answers no answer included, and what the needing atom's records then read for that run (Bond 5, Bond 11).
Bond 16: An atom MUST NOT declare two need lines of one bond kind that agree on EVERY field of the bond kind.
Bond 17: An atom MUST NOT make two offer lines of one bond kind that agree on EVERY field of the bond kind.
Bond 18: A need line MUST NOT leave blank a field that is no optional field of the need's bond kind (Term optional field).
Bond 19: An offer line MUST NOT leave blank a field that is no optional field of the offer's bond kind (Term optional field).
Bond 20: IF a lock call, a journal call, a permission check, a referential integrity check, an on end call or a follow-up call answers no answer (Term no answer) AND the call is made in an app action AND no rule of the needing atom names an answer for the call's no answer THEN the app action that makes the call MUST answer state-unavailable (Execution Contract Read 3).
Bond 21: The app MUST make EVERY owed call in the app action in which the owed call's owing call is made AND in the transaction of that app action (Execution Contract Database 1).
Bond 22: IF a need names calls, arms or actions (Term closed list) THEN (a) the app MUST make for the need, other than an outcome need or a seal need, no call the need's calls leave out, AND the host MUST make for a seal need no seal call the need's calls leave out (seal 2), a call a rule obliges excepted, whether or not the need's calls name the call (Key 3, Key 22, Follow-up 1) AND (b) the app MUST gate no action the need's actions leave out AND (c) the needing atom, where the need names arms (a lock, a journal, a permission and a seal need name arms, Bond 18; the other needs name none), MUST read an answer the need's arms leave out, a refusal included, a partial failure excepted (Term partial failure), as no answer (Term no answer) AND (d) an outcome need MUST leave no case of a call the need's calls do not name.
```

The referential integrity check, the on end call and the follow-up call are owed calls, which no step of the needing atom makes, so no rule of the needing atom names an answer for them and Bond 20 states the app action's answer. A lock, a journal and a permission call are made as the needing atom's rules call for them, so those rules may name another answer first. A seal call is the host's, made at the needing atom's seam (seal 2), and seal 4 states its answer where no rule of the needing atom names one. What else a no answer stops is each kind's own: lock 2 and lock 4 for a lock call, permission 5 for a permission check.

## Lock

Term lock: one holder at a time over a key of one atom instance (Term atom instance), each holder's hold of it a lease (Term lease).

Term lock need fields: key, the value the needing atom acquires the lock on, no foreign key's key; holder, the value its acquire names; span, how long its acquire asks for; calls, the lock calls the app makes for it (Term closed list); arms, the lock's answers it reads (Term closed list), a partial failure none of them (Term partial failure); writes, the records it writes under the lock.

Term lock offer fields: key, the keys the lock is given over; holder, the holders an acquire may name; span, the length an acquire may ask for; calls, the lock calls offered; arms, every answer each of those calls gives, named per call.

Term acquire: the lock call that asks for the lock on a key, for a holder and a span, and waits while the key is held, by the asking holder too.

Term try_acquire: the lock call that asks for the lock without waiting, and gives no lease while the key is held, by the asking holder too.

Term time left: the lock call that answers how much of a holder's lease is left, or none, an answer of none reading no lease as left from that answer until a later call answers one as left (lock 1), unless a call's no answer for the holder, a time left's included, has come since, which holds that reading until a call answers a new lease given to the holder (lock 2).

Term lease: a holder's hold of the lock on a key, from the acquire or try_acquire that gives it until the holder releases the lock or the lease expiry passes.

Term release: the lock call that ends the asking holder's lease.

Term lease expiry: the instant past which a lease does not hold unless the holder releases the lock first: the instant the offering host gives the lease, on the offering host's clock (lock 3), an answer from a clock of its own that Execution Contract Logic confinement 19 leaves the host's: (its own reading at the giving + the span the acquire or the try_acquire asks for), and not the app action's one reading, which the giving follows by the acquire's wait, at the longest the offer states (lock 5).

Term lock wait timeout: the longest wait the offering atom's rules give an acquire, which lock 5 has the offer state as a length.

```
lock 1: An action of the needing atom MUST write a record a lock need names under writes ONLY IF a call the need names under calls, made in the app action that makes the write, answered the holder's lease on the need's key as left before the write, as the offering atom's rules say, a write in a run Bond 15 names excepted.
lock 2: IF an acquire, a try_acquire, a time left or a release on a lock for a holder answers no answer THEN the needing atom MUST NOT read any of the holder's lease as left, from the answer of a time left as from any other call's, BEFORE a call answers a new lease given to the holder (Term no answer).
lock 3: A needing atom MUST NOT read a lease expiry or a span on the lock from a clock other than the offering host's (Execution Contract Logic confinement 7, Logic confinement 19).
lock 4: IF a lock call for a holder answers no answer THEN the needing atom MUST NOT write a record the need names under writes BEFORE a call answers a new lease given to the holder, a write in a run Bond 15 names excepted.
lock 5: An offer MUST state, in the rules of the atom that makes the offer, when a holder reads a lease as left AND the longest wait the offer gives an acquire, as a length.
lock 7: An offer MUST NOT read a lease as left, or a lease expiry as passed, from a clock other than the offering host's, the host's own reading at the call, which Execution Contract Logic confinement 19 leaves the host's (Term lease expiry, lock 3).
```

## Key

Term foreign key: a value one atom's records carry that another atom's records are paired on.

Term key need fields: key, the value the needing atom pairs on; pairs, the records it pairs on the key; on end, the one action of the needing atom's own that the app calls when an action the parent key's ends names ends a value the need pairs on, where the need names one; agrees on, the word of a value each record the need pairs carries and the record of the offering atom that carries the record's key carries under the same word, the two values equal (Key 35), where the need names one; not before, the word of an instant the record of the offering atom that carries a paired record's key carries, which the write that put the key on the paired record does not precede (Key 36), where the need names one; per, exactly one or at most one, how many records the need pairs carry one value of the key (Key 37), where the need names one.

Term key offer fields: key, the value the offering atom mints; carried by, the offering atom's own records that carry the value; ends, the offering atom's own actions that end the record a value names, every such action but one Key 31 bars, where the atom has any such action Key 31 does not bar, each taking that value as an input or answering it; calls, the offering atom's existence check; carries, the words of the values and instants the offering atom's records under carried by carry that a key need may name under agrees on or not before, where the offer names any.

Term deleted parent key: the value whose record an action an offer's ends names ends; from that end, no record of the offering atom carries it (Key 21, Key 24, Term existence check).

Term on end call: the app's call of a need's on end action for one deleted parent key, an owed call (Term owed call), owed by the call of the ending action.

Term existence check: the offering atom's own read that answers, for one value, whether a record of the offering atom that the offer names under carried by carries it; a key offer names it under calls.

Term foreign key value: a key value a call of an app action carries, or an action of the needing atom takes, naming a record of the offering atom.

Term referential integrity check: the app's read of a foreign key value through the offering atom's declared read, one per key value per app action, an owed call (Term owed call).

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
Key 21: An action of the needing atom MUST take a key ONLY IF a record of the offering atom carries that key at that call, a call in a run Bond 15 names and a take by a need's on end action of the deleted parent key the on end call carries excepted.
Key 22: The app MUST make the referential integrity check for EVERY foreign key value, inside the transaction of the app action, through a declared read of the offering atom, a take by a need's on end action of the deleted parent key the on end call carries excepted.
Key 23: The needing atom MUST NOT call the offering atom.
Key 24: IF the referential integrity check finds no record carrying the foreign key value THEN the app action MUST answer not-known AND MUST commit nothing (Execution Contract Refusal 3).
Key 25: The app action MUST NOT answer storage-failure for a foreign key value no record carries (Execution Contract Refusal 3).
Key 26: EVERY key offer MUST name the offering atom's existence check under calls.
Key 27: An atom MUST declare a key need for EVERY reference the atom holds to a record another atom keeps.
Key 29: IF two key needs of one atom each name an on end action THEN the two key needs MUST NOT name one record under pairs.
Key 31: A key offer MUST NOT name under ends an action that shreds a record or a value, or that hands a value to a party outside the deployment (Execution Contract Undo 1).
Key 32: IF one call of an action an offer's ends names ends several values for which on end calls of one atom instance are owed (Key 3) THEN the app MUST make the instance's on end calls in code-point order of the deleted parent keys (Execution Contract Logic confinement 10), and the records those calls leave, up to the ids the host supplies (Key 15), MUST NOT depend on any other order.
Key 33: IF an app action calls an atom's action with a key value AND the id of a child row THEN the app MUST confirm, with no step of the app action between the confirm and that atom call, that the child row carries that key value, a key value that atom action writes onto the child row excepted.
Key 34: IF the child row does not carry the key value THEN the app action MUST answer not-known AND MUST commit nothing (Execution Contract Refusal 3).
Key 35: IF a key need names agrees on THEN an auditor MUST find, at every commit (Execution Contract Database 8), that the value EVERY record the need names under pairs carries under the word agrees on names EQUALS the value the record of the offering atom that carries the record's key carries under that word.
Key 36: IF a key need names not before THEN an auditor MUST find, at every commit (Execution Contract Database 8), that the instant of the write that put the key on EVERY record the need names under pairs (Key 1) DOES NOT PRECEDE the instant the record of the offering atom that carries that key carries under the word not before names.
Key 37: IF a key need names per THEN an auditor MUST find, at every commit (Execution Contract Database 8), no two records the need names under pairs that carry one value of the key, AND, where per names exactly one, one such record for EVERY record of the offering atom the offer names under carried by.
Key 38: IF a key need names per AND an action of the needing atom would leave two records the need names under pairs carrying one value of the key THEN the action MUST commit nothing AND MUST answer a refusal the action's refuses line lists.
Key 39: A key need's per MUST name exactly one OR at most one AND MUST name no other word, so that per counts records by the key alone and never a population picked by state, such as every request in one state.
Key 40: A key need's agrees on MUST name one declared word (Shared vocabulary Term declared word) AND MUST NOT name a value computed from another value, such as the digest of a record's content, so that agrees on compares two carried values and nothing else.
Key 41: A key need's not before MUST name one declared word, the word of an instant the offered record carries, AND MUST NOT name an instant plus an allowance, a duration OR an order in a log.
```

A foreign key is a foreign key: it is checked on write and acted on at delete (Scott, 2026-11-25 11:10 PM Central, "Foreign keys are checked on write and acted on at delete"). The write half is the referential integrity check (Key 21 to 26 and Bond 20), the delete half is on end (Key 3 to 8), each decided once here for every key need, an opaque one included. An atom's own rule that it does not confirm a reference stands: the app confirms it. The database runs no cascade (Execution Contract Database 4) and no atom calls another (Key 23): the on end call is the app's (Key 3), and each field names only its own atom's actions, so nothing looks up and no atom is named (Bond 6, Direction). Key 31 bars the two irreversible actions of Execution Contract Undo 1 that a refused on end call cannot roll back, shredding and handing a value outside the deployment; an action that erases or purges is not barred, since the ending action's transaction rolls it back (Key 8; Execution Contract Database 1, Database 5). A refusal of an on end call commits nothing (Key 8), and the app action answers it as the Execution Contract lands a constituent's refusal (Execution Contract Partial failure 1 to Partial failure 3).

A key need may say more than that its records carry a key (Scott, 2026-12-25 12:13 PM Central, "and I agree with y'all", on the reading of the rules over two atoms' records in the dissolved compositions): that a value on them equals a value the offered record carries (agrees on, matched against the offer's carries by Bond 2), that they were not written before an instant the offered record carries (not before), and how many of them pair on one key (per). Of ~172 rules over two atoms' records in the ~24 dissolved compositions, a key bond said 8 and these fields say 22 more, so that no such rule needs a page that names both atoms. Each field reads two carried words or a count by the key and nothing else: a state, a filter, a function or an allowance would carry rules no bond can check (Key 39 to Key 41). No call checks them, since the needing atom never calls the offering atom (Key 23) and the referential integrity check reads only that a record carries the key: an auditor checks each at rest (Key 35 to Key 37), and per's second record is also refused at the write, by the needing atom over its own records (Key 38).

Every key starts on the atom that mints it (Scott, 2026-11-25 3:22 PM Central, "Yes", on "Think what a good DB would do"): as every table of a good database has a key from its first row, and any key can be referenced without the referenced table opting in, an atom that mints offers its records' id before any need meets it (Key 10), and an atom added later needs it without the offering atom changing. The host mints the id at the seam, as it injects now, so the atom's actions stay pure (Key 15). An id grants nothing (Key 19): a token, a permission or a credential grants, and each is its own atom's.

## Journal

Why a kind: an atom that appends its records to a store it never changes and reads them back in order cannot say so with a lock or a key (their rows, under *What it is*), so journal is written.

Term journal: records an atom appends, which the offer keeps, and which the atom reads back by range. The bond kind has two calls and no more, append and read by range; the offer's keeping of the records is its own (journal 1).

Term journal need fields: records, the records the needing atom appends; calls, the journal calls the app makes for it (Term closed list); arms, the journal's answers it reads (Term closed list), a partial failure none of them (Term partial failure); keep, how long it needs each record it appends kept, where it needs a keeping period the offer's keep does not already give, a need that names none taking the offer's keep; tamper, how it needs a change to a kept record to show, where it needs the change to show; stream, the stream it appends to and reads from, where it names one.

Term journal offer fields: calls, the journal calls offered; arms, every answer each of those calls gives, named per call; keep, how long the offer keeps a record: a length, or the type duration where the offer keeps each record for the keep of the needs it serves (journal 1), such an offer meeting a need of any keep (Bond 2, journal 9), and, for a need that names no keep, as long as the offer's own rules say; tamper, how a change to a kept record shows: a word of the shared vocabulary other than `sealed`, or the type opaque, of which `sealed` is a word (Term sealed in the shared vocabulary), the offer naming the type opaque where it shows no change of its own and the app shows the change a need names (journal 11, journal 14); order, the append order a read by range answers in, the one word naming it for every stream the offer keeps.

Term append: the journal call that adds one record at the end of a stream and answers the record's place in the stream's order.

Term read: the journal call that answers the records the offer keeps whose places lie in a range of one stream's order, in that order. A read of one record is a read of the range that holds the record's place and no other: the place an append answered names the record, and no call of its own looks a record up by that place.

Term stream: records an offer keeps in one order, the append order the offer names under order, one for each need the offer serves that names no stream and one for each stream a need names, the needs that name one stream sharing it (journal 8).

Term place: a record's position in its stream's order.

Term max payload size: the bound an offer sets on the size of one record an append admits, where the offer sets one, such as Event Log's Term max payload size, a cap with a default; the host holds it as Execution Contract Input 2 holds a cap, with the default the rules of the atom that makes the offer state, and an append of a record over the cap the host holds is refused as the offer's own rules say.

```
journal 1: An offer MUST keep EVERY record an append answered a place for in a call whose write committed (Execution Contract Database 1), unchanged, for the keep of EVERY need the offer serves that appends to the record's stream, the longest keep of those needs where the keeps differ.
journal 2: A read MUST answer EVERY record the offer keeps whose place lies in the range AND EVERY record an earlier append of the read's own app action answered a place for whose place lies in the range, before that action's transaction commits (Execution Contract Logic confinement 25), the reads of the read of the latest checkpoint excepted (journal 15), AND no other record, in the stream's order.
journal 3: IF a read is issued after an append answered AND the read's range holds the appended record's place AND the offer keeps the appended record THEN the read MUST answer the appended record.
journal 4: A needing atom MUST read a range ONLY within one stream's order.
journal 5: A journal need MUST NOT ask for a record by the record's content AND MUST NOT ask to be told of a record appended later.
journal 6: An atom that needs a keeping period other than the offer's keep MUST state the period as the keep of the atom's need.
journal 7: IF a record is wanted by the place an append answered THEN the read MUST name the range whose first place and last place are that place.
journal 8: An offer MUST keep the records of EVERY need the offer serves in a stream of the need's own, unless the need names a stream.
journal 9: IF a need and an offer each name a length under keep AND the need's keep EXCEEDS the offer's keep THEN the need MUST NOT meet the offer.
journal 10: IF an offer sets a max payload size THEN the host MUST hold a max payload size AND the offer MUST refuse an append of a record the max payload size the host holds EXCEEDS (Term max payload size), as the offer's own rules say.
journal 11: IF a journal need names a tamper other than `sealed` AND the offer that serves the need names the type opaque under tamper THEN the app MUST show, at each read (Term read) that answers a record the need appends, any change to EVERY such record that the offer keeps, as the need names under tamper.
journal 13: A record's place MUST stay the place the record's append answered for as long as the offer keeps the record, the drop of another record changing no place.
journal 14: IF a journal need names `sealed` under tamper AND the offer that serves the need names the type opaque under tamper THEN the app MUST show, at each read (Term read) that answers a record the need appends, any change to EVERY such record that the offer keeps whose place, in the stream the offer keeps the record in, does not exceed the highest place the read of the latest checkpoint of the seal offer that serves the needing atom's seal need seal 5 asks for the journal need answers in the call of the needing atom's action that makes the read (seal 2, seal 3), AND to no other record, and to no record where that read of the latest checkpoint answers none or, where a rule of the needing atom names an answer for the no answer of the read of the latest checkpoint (seal 4), answers no answer (Term no answer).
journal 15: IF a journal need names `sealed` under tamper AND the offer that serves the need names the type opaque under tamper THEN EVERY action of the needing atom that makes a read (Term read) that answers a record the need appends MUST name, in the action's rules, the read of the latest checkpoint of the seal need seal 5 asks for the journal need (seal 2). The host MUST make that read of the latest checkpoint apart from the app action's transaction (seal 2), with EVERY read of that read of the latest checkpoint answering the records as the records stood at the commit made before the app action's one reading that Execution Contract Logic confinement 25 gives the action's reads or, where the run takes place outside every app action (Bond 15), at the commit made before the call of the needing atom's action that makes the read began, without the writes of the action's earlier atom calls that rule adds, a commit already made (Execution Contract Database 5, Order 1), so the read of the latest checkpoint reads no write that has not committed and none of the app action's own earlier writes, and the highest place journal 14 reads is the one that commit stands at (seal 3). Where the run takes place outside every app action (Bond 15), the read of the needing atom's action that makes the read MUST answer the records as the records stood at that same commit, so the read answers no record the read of the latest checkpoint did not read.
```

## Permission

Why a kind: a pattern that gates an action on a standing it does not own, a standing given and taken back with no redeploy, cannot say so with a lock, a key or a journal (their rows, under *What it is*), so permission is written.

Term permission: a subject's standing to take an action of one scope, asked of the atom that holds the standings and answered permitted or denied. The kind has one verb and no more: permitted.

Term permission need fields: subject, the party that calls the gated action; scope, the type of the action scopes its permission checks ask for; actions, the app's actions the need gates (Term closed list), a per-action field (Term per-action field) naming for each action the scopes its permission checks ask for, each in the needing atom's own form; calls, the permission calls the app makes for it (Term closed list); arms, the permission's answers it reads (Term closed list), a partial failure none of them (Term partial failure).

Term permission offer fields: subject, the subjects a permission check may be asked for; scope, the action scopes a permission check may be asked for; calls, the permission calls offered; arms, every answer each of those calls gives, named per call.

Term permitted: the permission call that asks whether the subject holds the scope, in force as the offer's own rules say.

Term gated action: an action a permission need names under actions.

Term permission check: one permitted call, asked for one gated action under one scope.

Term known caller: of a call of a gated action, the one actor id the app page's Term caller gives the call from the business caller the seam authenticates (Execution Contract Logic confinement 14), one actor id for one business caller, ahead of every permission check; a call to which that Term gives none has no known caller.

A permission need stands on an app's page alone (permission 7), for an action the app gates before it calls an atom's action. An atom's gate on its own call is its admission check, a rule of its offer, the answer it lacks being an input the call takes (Direction 4). An app's gate is no admission check: the app's page offers nothing (Bond 13), so its need's edges run from the page to the offering atoms and none runs to the page (Direction 1). The answer a call gets where a permission check answers denied, and where the call has no known caller, is the app's own, written in its answers (permission 2, permission 6).

```
permission 1: An offer MUST answer permitted ONLY IF the offer's records hold the check's subject with the check's scope in force.
permission 2: A needing atom MUST ask, ahead of EVERY call of a gated action that has a known caller, a permission check for EVERY scope the action is gated on AND MUST NOT take the action where a permission check answers denied.
permission 3: A needing atom MUST ask a permission check with, as the subject, the known caller of the call the check is asked for.
permission 4: A needing atom MUST NOT read a permission check's answer for a later call of the action AND MUST NOT read one check's answer under a second scope.
permission 5: IF a permission check answers no answer THEN the needing atom MUST NOT take the action the check was asked for.
permission 6: A needing atom MUST NOT take a call of a gated action that has no known caller.
permission 7: A permission need MUST stand on an app's page AND MUST NOT stand on an atom's page.
permission 8: An app whose page carries a permission need MUST declare Term caller on the page.
permission 10: An offer MUST answer denied where the offer's records do not hold the check's subject with the check's scope in force.
```

## Follow-up

Why a kind: an app action in which one atom's action, answering, is followed by another atom's action fed from that answer cannot say so with the kinds before it (their rows, under *What it is*; Scott, 2026-11-27 11:17 AM Central, on the to-do app's glue line accept grants: "That would be good."). A key need's on end comes nearest, a call the app makes in another action's transaction (Key 3 to Key 8), but it runs only when an action ends a value and takes that value alone. So follow-up is written. Its fields first named a subject and a scope; the unit `composition: Login dissolved, the first dissolve` (Scott, 2026-11-27 6:43 PM Central, "agree") gave it the values the runs action takes instead, since Session's Issue, following Credential's Verify, takes an actor id and a credential id and no scope.

Term follow-up: an action of one atom that the app calls after an action of another atom answers a named answer, in the same app action and the same transaction, fed from that answer.

Term follow-up need fields: runs, the one action of the needing atom's own that the app calls as the follow-up; takes, the values the runs action takes from the followed answer as its first inputs, in the order of those inputs with no place left blank between them, blank as a whole where the runs action takes no value from it (Follow-up 8).

Term follow-up offer fields: after, the one action of the offering atom's own whose answer can be followed; answering, the answers of that action a follow-up follows, the arms of its answers line (Closed vocabulary 25); carries, the values each of those answers carries, in the order the answer carries them, blank where every answer named under answering carries no value.

Term followed action: the action a follow-up offer names under after.

Term follow-up call: the app's call of a need's runs action for one answer of the followed action that the parent key names under answering, an owed call (Term owed call), owed by the call of the followed action.

```
Follow-up 1: IF a followed action answers in an app action an answer the parent key names under answering THEN the app MUST make the follow-up call once (Bond 21).
Follow-up 2: The app MUST take EVERY value the need names under takes from the followed action's answer, the value in each place of the need's takes from the value in the same place of the answer.
Follow-up 3: An app MUST NOT write a line for a follow-up call, the bond instance of an ambiguous need excepted (Bond 4, Bond 7).
Follow-up 4: An app MUST NOT read an atom's records to make a follow-up call (Follow-up 2, Follow-up 8).
Follow-up 5: IF a follow-up call refuses THEN the followed action MUST commit nothing.
Follow-up 6: IF a follow-up need meets no offer of the app's atoms THEN the app MUST make no follow-up call for the need.
Follow-up 7: A follow-up offer MUST name under answering ONLY answers the action the offer names under after gives AND EVERY one of those answers MUST carry, in order, one value of EVERY word the offer names under carries AND no other value.
Follow-up 8: IF the runs action takes an input for which the need names no value under takes THEN the app MUST supply that input from the app's own action AND the app's Actions table MUST name the value.
Follow-up 9: A follow-up offer MUST NOT name under after an action Execution Contract Undo 1 makes irreversible.
Follow-up 11: IF a follow-up call and a second follow-up call of one atom instance, or a follow-up call and an on end call of one atom instance, or two on end calls of one atom instance for one deleted parent key, can be owed after one call of one action answers THEN the app's build MUST fail (Key 3, Follow-up 1).
```

The follow-up call is the app's, made from the need line in the followed action's app action, so the followed atom never learns what follows it (Direction). Where needs of atom instances meet one offer, the app makes all the calls (Follow-up 1) in the order Term owed call gives: no instance reads another's records and each keeps records of its own (Term atom instance), so the order shows in a stream their journal needs share (journal 8), a refusal of any undoes all (Follow-up 5), and the app action answers the refusal as the Execution Contract lands a constituent's (Execution Contract Partial failure 1 to Partial failure 3). Two calls of one atom instance that one answered call can owe, whether a follow-up call and a second follow-up call, a follow-up call and an on end call, or two on end calls for one deleted parent key, fail the build (Follow-up 11), whether one offer serves the two needs or two offers name one action: their two calls act on the one set of records the instance keeps, so the order of the two calls would leave different records. A call that ends several values owes an on end call for each (Key 3), and one instance taking several of them after that call fails no build, the calls leaving the same records, up to the ids the host supplies, in every order (Key 32). A follow-up need that meets no offer asks nothing of the app (Follow-up 6), as a need's on end meeting an offer with no ends never fires. Follow-up 9 bars every action Execution Contract Undo 1 makes irreversible, an erasure and a purge included, where Key 31 bars the shred and the hand-off alone: Scott's ruling of 2026-11-29 (the unit `bonds: no follow-up after an action that cannot be undone`) took Follow-up 9 as written, and Key 31 was written the narrower after it.

## Outcome

Why a kind: a render atom that shows what every call of an app comes to, but for one case it cannot know how to show, cannot say with the kinds before it that it leaves that case to another atom (their rows, under *What it is*; Scott, 2026-12-05 9:09 AM Central, in Dropped Connection's reread: "Dropped Connection gets a new kind of bond"). The case is a call that gets no answer, which may have landed all the same (Execution Contract Error model 1), and the render keeps no records; what the case asks is a showing on the needing atom's pages, not an action. So outcome is written.

Term outcome: the showing, on the needing atom's pages, of one case of a call that the needing atom leaves to another atom: the needing atom gives the case room, and the offering atom says what stands in it.

Term outcome need fields: case, the case of a call the needing atom leaves, as a word its own rules name; calls, the app's calls whose case the needing atom leaves, each named by the kind of call it is, action or read (Term closed list); places, the one or more areas on its pages it gives the case, an area of a page and not Term place; row, the row of the app's message table (Contact Layer Term message table) naming the case's message, named where the needing atom's own rules name it, as the outcome atom names the no answer row, and blank where they name none, the app then taking the message from the row of the table that names the case's message (Outcome 9) where the need names none or names a row the table has not and the table has a row that names the case's message, or wording it as its copy of Contact Layer words a message where the table has none for the need's case, read only where the need meets no offer (Outcome 3).

Term outcome offer fields: case, the case the offering atom shows; calls, the calls whose case it shows, each named by the kind of call it is, action or read; places, the areas of a needing atom's pages it shows the case in (Term outcome), an area of a page and not Term place; controls, the controls it puts in those places, where it puts any.

Term outcome call: a call made from the needing atom's pages that a need names under calls by its kind and that comes to the case the need names under case.

Term render: the app's render, the pure function from projected state to the page that the section titled `UI projection contract` in `execution-contract.md` writes as `UI = render(Q(state))`.

```
Outcome 1: IF an outcome need meets an offer of the app's atoms THEN the render MUST show EVERY outcome call as the rules of the atom whose offer serves the need say, in the places the need names under places, worded as the app's copy of Contact Layer words a message (Term render).
Outcome 2: The render MUST show an outcome call's case ONLY in a place an outcome need that names the call and the case names under places.
Outcome 3: IF an outcome need meets no offer of the app's atoms THEN the app MUST declare on the app's page what an outcome call shows, in the places the need names under places that no outcome need of the same atom that meets an offer of the app's atoms names under places for the same case and calls, worded as the app's copy of Contact Layer words a message (Term render), the message the need's row names where the need names a row the table has (Term outcome need fields), the message Outcome 9 words where the need names no row the table has, and the message the render words from what the app's page declares where neither of those names one (Term render).
Outcome 4: A control an outcome offer names under controls MUST call ONLY a read of the app.
Outcome 5: An outcome offer MUST NOT keep anything on the device but the view state of the page the render shows.
Outcome 6: A needing atom's rules MUST NOT say what the render shows for an outcome call, except as what the app declares where the need meets no offer of the app's atoms (Outcome 3).
Outcome 7: An outcome need MAY meet an outcome offer ONLY IF the need's case and the offer's case name one word AND EVERY place the need names under places IS IN the offer's places.
Outcome 8: The render MUST NOT show an outcome offer's case for a call that is no outcome call of a need the offer serves (Term parent key).
Outcome 9: IF an outcome need meets no offer of the app's atoms AND the need names no row the table has AND the app's message table has a row that names the case's message, which the table holds once (Contact Layer Message 20, Message 24) THEN the app's page MUST word the message of the case as that row's message (Outcome 3).
```

The view state is the render's own (the section titled `UI projection contract` in `execution-contract.md`). The offering atom never learns which atom needs it: it names its own case, calls, places and controls, the needing atom names the case it leaves, and the app writes nothing where one offer meets the need (Bond 8). A control in the case's places calls a read and never an action (Outcome 4), so the offering atom cannot send what the needing atom's page holds.

## Seal

Why a kind: an atom that has another atom cut a proof over a record set it chose, and then reads how far that atom's proofs reach, cannot say so with the kinds before it (their rows, under *What it is*; Scott, 2026-12-14 12:21 PM Central, "yes and 'a'", to the Sealer draft's open line). A follow-up cannot carry it: a scheduled leg owes no follow-up call (Bond 15). A lock holds a key for a span and makes no call apart from the app action's transaction (lock 1, seal 2), a key answers only whether a record carries a value, a permission answers permitted or denied, and a contract is an outside system's. A journal appends and reads and proves nothing, and an outcome shows. So seal is written, offered by an atom that cuts proofs (Tamper Evidence) and needed by an atom that decides which records a proof covers and when (the Sealer draft).

Term seal: the two calls the host makes of the offering atom for a needing atom (seal 2), a request for a checkpoint and a read of the latest checkpoint, over records the offering atom proves unchanged and the needing atom names. The bond kind has two calls and no more.

Term seal call: a request for a checkpoint or a read of the latest checkpoint.

Term checkpoint: one proof the offering atom cuts, at a request for a checkpoint, the seal call that asks for it, over one record set the needing atom names, a record set of the stream the needing atom's seal need names (Term seal need fields), or of one stream where the seal need names none, with the mechanism credential the needing atom gives, each as the rules of the action seal 2 names state it; the request answers the evidence id of the checkpoint or a refusal.

Term latest checkpoint: how far the offering atom's proofs reach in one stream, which a read of the latest checkpoint, the seal call that asks for it, answers for the stream seal 3 names for the call, which the host names in the call, as a place in the reach word of the offer (Term place), or none (seal 3); the host supplies in the call the places of that stream the journal offer serving the needing atom's sealed journal need for that stream keeps, each with the record the journal offer keeps there, at the commit journal 15 names, and the call reads no other place of the journal offer's; a proof covers a place where the proof's record set holds the record the journal offer keeps at that place at that commit, and no other place.

Term seal need fields: calls, the seal calls the host makes for it at the needing atom's seam (seal 2, Term closed list); arms, the seal's answers it reads (Term closed list), a partial failure none of them (Term partial failure); reach, the word the needing atom reads the reach in, which the journal offer serving the journal need names under order (seal 5, seal 6); stream, the one stream of the sealed journal needs it is for (seal 5), named where it is for one and blank where it is for none, so an atom whose journal needs name `sealed` under tamper on two streams has exactly one seal need for each pair of a stream and a reach word the journal offers serving its needs on that stream name (seal 5, Bond 16).

Term seal offer fields: calls, the seal calls offered; arms, every answer each of those calls gives, named per call; reach, the word the offering atom writes the reach in, which orders the places of one stream (Term place).

```
seal 1: A seal need MAY meet a seal offer ONLY IF the need's reach and the offer's reach name one word.
seal 2: The host MUST make EVERY seal call the needing atom's seal need names under calls at the needing atom's seam, in a call of an action of the needing atom whose rules name the seal call (Execution Contract Logic confinement 8), each as a call of the offering atom in a transaction apart from the transaction of the needing atom's call and of the app action that makes the needing atom's call (Execution Contract Database 1), so a checkpoint whose request answered an evidence id stands whether the needing atom's call and that app action commit or refuse.
seal 3: A seal offer's read of the latest checkpoint MUST answer, for the stream the seal need names or, where the seal need names none, the stream of the record set of the request for a checkpoint the host made for the seal need that answered an evidence id and whose commit stands highest in the order every commit has (Execution Contract Order 1, Term checkpoint), the highest place of that stream that the journal offer serving the needing atom's sealed journal need for that stream, the one that names the seal need's reach under order (seal 5, seal 7), keeps such that EVERY place of that stream that journal offer keeps at or below that place, in the seal offer's reach word, is covered by a checkpoint whose request the host made for the seal need answered an evidence id, AND MUST answer none where that journal offer keeps no such place, where the journal offers serving a sealed journal need of the needing atom for that stream that name the seal need's reach under order are not exactly one (seal 7 fails an app's build where those journal offers are more than one, and Bond 10 or seal 6 where those journal offers are none, so the answer none stands only for an atom called alone), or where the seal need names no stream and no request for a checkpoint the host made for the seal need answered an evidence id.
seal 4: IF a seal call answers no answer (Term no answer) AND no rule of the needing atom names an answer for the seal call THEN the call of the needing atom in which the host makes the seal call MUST answer state-unavailable (Execution Contract Read 3).
seal 5: IF a journal need of an atom names sealed under tamper THEN the journal need MUST name a stream AND, where a journal offer of an app's atoms serves the journal need, the atom MUST have EXACTLY ONE seal need whose reach is the word that journal offer names under order AND whose stream is that stream AND whose calls name the read of the latest checkpoint.
seal 6: IF a journal need of an atom in an app names sealed under tamper AND a journal offer serves the journal need AND the atom does not have EXACTLY ONE seal need whose stream is a stream the journal need names AND whose reach is the word the journal offer names under order AND whose calls name the read of the latest checkpoint THEN the app's build MUST fail.
seal 7: IF, for one stream and one word under order, the journal offers that serve the journal needs of an atom in an app that name sealed under tamper and that stream, and name that word under order, are more than one THEN the app's build MUST fail.
```

A needing atom keeps nothing of the proofs: the reach is read at each use and the proofs are the offering atom's (seal 3). `sealed` in a journal need's tamper field names that a change to a kept record shows as journal 14 says; the seal offering atom need not be the journal offering atom.

## Direction

Needs reach down; offers never look up (Scott, with GLM, 2026-11-24 7:54 AM Central: "this flattening will restore one way data flow"). An offering atom never learns which atom needs it: the only thing that ever pointed backwards was a name, and Bond 6 forbids it. A follow-up stays one-way: its need names the bond kind and never the followed atom, and its edge runs from the following atom to the followed one, as every need's edge runs (Direction 1).

Term layer: of an atom instance in an app (Term atom instance), or of the app's page as its one instance (Term app page need), a whole number: `layer(a) = 0` where `a` has no need of a layered bond kind, and otherwise `layer(a) = (1 + max { layer(b) : a need of a of a layered bond kind is served by an offer of b })`, `a` and `b` atom instances. A layered need that meets no offer is an unmet need (Bond 10): the build fails and no layer is computed. An atom instance sits at its layer by what it needs and never by what it offers.

Term layered bond kind: lock, journal and permission, the middle bond kinds, each one a need on another atom's offer for something the needing atom cannot keep itself. A key is data a record carries and sets no layer, so an atom's key need and key offer never move it; a follow-up is the app's call and sets none either; an outcome shows and its controls call only a read (Outcome 4), and a seal is the host's call at the needing atom's seam (seal 2), so neither sets a layer.

Term admission check: an offering atom's own check of whether a call may happen.

A check whose answer lives inside the offering atom is a rule of its offer (Direction 4), and knowledge it needs from outside the atom is a parameter of the offer, never a need; a check on another atom's action that needs knowledge another atom owns, a policy that changes without a redeploy or a decision another atom makes, is a permission need and crosses the edge.

```
Direction 1: The edges that run from a needing atom instance to EVERY atom instance whose offer serves a need, of any bond kind, of the needing atom instance (Term parent key) MUST form no cycle in an app.
Direction 2: IF the edges of an app form a cycle THEN the app's build MUST fail.
Direction 3: An app's build that does not fail MUST compute the layer of EVERY atom instance and of the app's page from the needs of the layered bond kinds the atom instance or the page has ONLY.
Direction 4: An offering atom MUST state EVERY admission check of the atom as a rule of the atom's offer AND MUST NOT declare an admission check as a need.
Direction 5: EVERY offer that serves a need of a layered bond kind MUST stand on an atom instance whose layer lies below the layer of the needing atom instance.
Direction 6: IF a need of a layered bond kind is served by an offer of an atom instance whose layer does not lie below the layer of the needing atom instance THEN the app's build MUST fail.
```

## Status

`doing` — reopened 2026-12-14 by the unit `bonds: the three churning ideas stated once` (204c87ac), which restated three ideas once and wrote the seal kind. The units and rounds that made the page are in git (`git log -- library/bonds.hist.md`). The last round: Final Critique 46 (2026-12-23), a full round, frozen at 60c520f4, one pass counted (EOS, on zai/glm-5.3; GRID and Linus closed at their budget with no report, and the Claude reader is off): foundational count 1, cured by writing seal 5 and seal 6's `whose calls name reaches` as the call it named before the established names sweep, the read of the latest checkpoint, the name the sweep missed; four refining findings cured in the round (journal 15's read of the call is the read of the read of the latest checkpoint, Term app page need lists permission 2 to permission 6, journal 11 and journal 14 show any change to a kept record, Direction 1 draws an edge for a need of any bond kind) and two rhetorical ones (the Seal Why-a-kind's lock citation, What it is's no atom named by a need line); a delta round is next.

```
Deleted: guard 6. Bond 20 owns it: a guard call that answers no answer, made in an app action with no rule of the needing atom naming another answer, makes that app action answer state-unavailable.
Deleted: Key 28. Bond 20 owns it: a key check that answers no answer makes the app action whose call writes the key answer state-unavailable; the key check is an owed call, so no rule of the needing atom names another answer.
Deleted: Key 30. Bond 20 owns it: an on end call that answers no answer makes the ending action's app action answer state-unavailable.
Deleted: journal 12. Bond 20 owns it: a journal call that answers no answer, made in an app action with no rule of the needing atom naming another answer, makes that app action answer state-unavailable.
Deleted: permission 9. Bond 20 owns it: a permission check that answers no answer, with no rule of the needing atom naming another answer, makes the app action that asks the check answer state-unavailable.
Deleted: Follow-up 10. Bond 20 owns it: a follow-up call that answers no answer makes the followed action's app action answer state-unavailable.
```

NOTE: End of Bonds.
