---
title: Bonds
nav_order: 4
---

# Bonds

## What it is

A bond is how two atoms connect without either naming the other (Scott, 2026-11-23 5:17 PM Central, on the bond shape; 5:19 PM: "make atoms truely atomic"). A bond kind is stated once, here. Each atom states what it needs, on a Needs line, and what it offers, on an Offers line, each line of a bond kind this page states and typed by the words of [the shared vocabulary](./shared-vocabulary.md). Where an app picks two atoms and one's need meets exactly one offer, the bond forms and the app writes nothing; an app writes a bond only where a need meets more than one offer (Term ambiguous need). No bond instance lives outside an app, and no page stands between atoms as a container. An app's page states a need the same way, and never an offer. This page names no atom.

Atoms are siblings on one plane (Scott, with GLM, 2026-11-24). Each knows only its own joint: its needs and offers by bond kind. The route through them is the app's, and the app may call any atom of the app at any point of its flow, the same atom more than once. Bond kinds are the only doors between atoms. Direction 2 fails a cycle of needs, never an app calling an atom twice: the app's flow writes no edges.

It holds the bond kinds lines have landed on, and no others: guard and key, which the first fifty bond-candidate lines landed on, journal, permission, which the offer line of an atom that holds grants landed on, follow-up, which the to-do app's glue line accept grants landed on, and outcome, which Contact Layer's no answer case landed on. A bond kind is written here when a line lands on it, and not before, and only when a need cannot be said with the bond kinds that exist, shown in writing beside the bond kind (Scott, 2026-11-24 7:36 to 7:52 AM Central: "as small as possible but not smaller"). The law of the bonds: needs bind to bond kinds, offers stand on atoms, and no name crosses an edge.

## The bond line

Term need line: a `Term need <kind>:` declaration on an atom or on an app's page, one for each need of the bond kind the atom or the app has: each need field of the bond kind as the field's name and the field's value, the fields separated by semicolons.

Term offer line: a `Term offer <kind>:` declaration on an atom, one for each offer of the bond kind the atom makes, in the need line's form, with the bond kind's offer fields.

Term typed field: a field whose value is a word the shared vocabulary declares or a type it names; key, holder, span, keep, tamper, subject and scope are typed fields, and no other field is one.

Term list field: a field whose value is a list of words, separated by commas; calls, a need's arms, writes, records, carried by, pairs, actions, ends, answering, takes, carries, places and controls are list fields, and on end, runs and after are list fields of one action.

Term typed list field: a list field whose order counts and each of whose words is a word the shared vocabulary declares or a type it names; takes and carries are typed list fields.

Term matches: two typed words match where the two name one word, the two name one declaration type, or one of the two names a declaration type and the other names a word of that type.

Term per-call field: a field whose value names, for each call of the line's calls, the call, a colon and the call's words as a list, the calls separated by slashes; an offer's arms is a per-call field.

Term ambiguous need: of an app, a need that meets one offer of the app's atom instances and a second (Term atom instance).

Term meets: a need meets an offer where the two lines satisfy Bond 1, Bond 2 and Bond 3, and journal 9 where the bond kind is journal and Outcome 7 where it is outcome.

Term meeting offer: of a need, the one offer that serves the need (Bond 7, Bond 8).

Term unmet need: of an app, a need of one of the app's atoms that meets no offer of the app's atoms, a follow-up need (Follow-up 6) and an outcome need (Outcome 3) excepted. A contract need is no bond need: the app meets it at the edge ([Contracts](./contracts.md), Contract 5).

Term no answer: a call of a need's bond kind whose answer does not reach the needing atom: the call returns neither the call's answers nor a refusal within the need's call pause bound (Term call pause bound), where a take's time is that bound added to the longest wait the offering atom's rules give a take (guard 5), or the call's answer is lost (Execution Contract Error model 1). An answer that reaches the needing atom after that time has passed leaves the call no answer. A no answer, a lost answer's included, stands from the instant that time passes.

Term call pause bound: of a need, the longest time from the issue of one call of the need's bond kind to the call's answer, not counting a take's wait while the key is held: one setting of the needing atom, of the app for an app page need, with a default of 1 second, which the deployment overrides at the seam and which an instance reads at the instance's start (Execution Contract Logic confinement 17). A needing atom that declares a value of the bound under a name of the atom's own, such as pause bound, uses that value and that default as the bound, this one's value and default standing in no place beside them, and no needing atom owes a declaration of the bound.

Term build: of an app, the making of the app from its page and the atoms its page lists; an app whose build fails is not made.

Term app page need: a need line on an app's page, which every rule on this page reads as a need of one of the app's atoms and the app's page as a needing atom the app lists once.

Term atom instance: of an app, one copy of an atom the app lists, keeping records of its own; an app that lists an atom twice holds two instances of it, each need of the atom is a need of each instance, and each offer of the atom is an offer of each instance.

Term instance name: of an atom an app lists more than once, the name the app gives each of its instances: the atom's name after one or more words of the app's own, written as the link text of the instance's line in the app's list of atoms, such as `task Ordering`.

Term bond instance: the line an app writes naming an ambiguous need, the atom instance whose need it is where the app lists the needing atom more than once, and the one offer, of the offers the need meets, that serves it, with the atom instance whose offer it is where the app lists the offering atom more than once.

NOTE: a bond instance names its need by the needing atom, the bond kind and, where the need names records under pairs, those records (`<atom>'s key need that pairs <records>`); where the atom declares two needs of one kind that pair the same records, the line names the need's key word too (`<atom>'s key need of <key> that pairs <records>`), and where the atom declares two needs of another kind, the line names the need's first field's value too (`<atom>'s guard need of <key>`), so the line names one need (Scott, 2026-12-07 2:03 PM Central); where the app lists the needing atom more than once, the line names the need's atom instance by its instance name in the atom's place (`<instance name>'s key need that pairs <records>`), so that two instances' lines read apart (Scott, 2026-12-08 3:48 PM Central, shape A). It names the serving offer by the offering atom and the bond kind, with the key the offer mints where the kind is key (`<atom>'s key offer of <key>`), and with the offering instance's instance name in the atom's place where the app lists the offering atom more than once.

```
Bond 1: A need MAY meet an offer ONLY IF the two lines name one bond kind AND the two lines stand on two atoms.
Bond 2: A need MAY meet an offer ONLY IF, for EVERY typed field of the need, the need's field and the offer's field of the same name match, a keep for which the need and the offer each name a length excepted (journal 9).
Bond 3: A need MAY meet an offer ONLY IF EVERY word of the need's calls IS IN the offer's calls AND EVERY word of the need's arms IS IN the arms the offer names for one or more of the calls the need's calls name AND the need's takes names no more words than the offer's carries AND EVERY word of the need's takes matches the word in the same place of the offer's carries.
Bond 4: An app MAY write a bond instance ONLY IF a need of one of the app's atoms is an ambiguous need.
Bond 5: A bond instance MUST NOT stand outside an app.
Bond 6: A need line MUST NOT name an atom.
Bond 7: IF a need of one of the app's atoms is an ambiguous need THEN the app MUST write one bond instance for the need.
Bond 8: IF a need of one of the app's atoms meets EXACTLY ONE offer of the app's atoms THEN that offer MUST serve the need.
Bond 9: EXACTLY ONE instance of an atom MUST serve EVERY need of the app that meets one of the atom's offers AND is no ambiguous need.
Bond 10: IF a need of one of the app's atoms is an unmet need THEN the app's build MUST fail.
Bond 11: A need of an atom read alone, outside any app, MAY meet no offer.
Bond 12: IF a need of one of the app's atoms is an ambiguous need THEN EXACTLY ONE instance of the atom whose offer the need's bond instance names MUST serve the need.
Bond 13: An app's page MUST NOT carry an offer line.
```

## Guard

Term guard: one holder at a time over a key, from the take or try_take that gives a grant until the holder releases the guard or the grant's expiry instant passes.

Term guard need fields: key, the value the needing atom takes the guard on, no key bond's key; holder, the value its take names; span, how long its take asks for; calls, the guard calls the app makes for it, and the app makes for it no call the list leaves out; arms, the guard's answers it reads, and it discards a guard answer the list leaves out, while a failure the Execution Contract answers, such as state-unavailable or storage-failure, is none of the guard's answers and the app action that makes the call lands it as the Execution Contract says (Read 1, Constituent failure 1 and Constituent failure 3); writes, the records it writes under the guard.

Term guard offer fields: key, the word or the type of the keys the guard is given over; holder, the word or the type of the holders a take may name; span, the length a take may ask for; calls, the guard calls offered; arms, every answer each of those calls gives, named per call.

Term take: the guard call that asks for the guard on a key, for a holder and a span, and waits while the key is held, by the asking holder too.

Term try_take: the guard call that asks for the guard without waiting, and gives no grant while the key is held, by the asking holder too.

Term remaining: the guard call that answers how much of a holder's grant is left, or none.

Term grant: a holder's hold of the guard on a key, from the take or try_take that gives it until the holder releases the guard or the grant's expiry instant passes.

Term release: the guard call that ends the asking holder's grant.

Term expiry instant: the instant a grant ends at unless the holder releases the guard first: the instant the offering host gives the grant, on the offering host's clock (guard 3; Execution Contract Logic confinement 19), added to the span the take or the try_take asks for.

```
guard 1: An action of the needing atom MUST write a record a guard need names under writes ONLY IF the needing atom reads the holder's grant on the need's key as left, as the offering atom's rules say.
guard 2: IF a take, a try_take, a remaining or a release on a guard answers no answer THEN the needing atom MUST NOT read any of the holder's grant as left BEFORE a new grant is given to the holder (Term no answer).
guard 3: A needing atom MUST NOT read a grant's expiry instant or a span on the guard from a clock other than the offering host's (Execution Contract Logic confinement 7).
guard 4: IF a guard call answers no answer THEN the needing atom MUST NOT write a record the need names under writes BEFORE a new grant is given to the holder.
guard 5: An offer MUST state when a holder reads a grant as left AND the longest wait the offer gives a take.
```

## Key

Term key bond: a value one atom's records carry that another atom's records are paired on.

Term key need fields: key, the value the needing atom pairs on; pairs, the records it pairs on the key; on end, the one action of the needing atom's own that the app calls when an action the meeting offer's ends names ends a value the need pairs on, where the need names one.

Term key offer fields: key, the value the offering atom mints; carried by, the offering atom's own records that carry the value; ends, the offering atom's own actions that end the record a value names, where the offer names any; calls, the offering atom's existence read.

Term ended value: the value whose record an action an offer's ends names ends.

Term on end call: the app's call of a need's on end action for one ended value.

Term existence read: the offering atom's own read that answers, for one value, whether a record of the offering atom carries it; a key offer names it under calls.

Term written key: a key value an action of the needing atom writes onto a record the need names under pairs.

Term key check: the app's existence read of a written key, made in the app action whose call writes the key, before the write commits.

Term minted id: the value an atom mints for one of its records when the record is made, the host supplying it at the atom's seam (Key 15), naming that record alone.

Term link record: a record whose only identity is the ids of the records it joins, as an entry joining a list id and an item id.

Term extension record: a record that extends exactly one record of another atom, one to one.

Term one at a time: of an atom's actions on the atom's records, that no action makes or changes a second record of the atom's own.

```
Key 1: EVERY record a key need names under pairs MUST carry the key the meeting offer mints.
Key 2: Two atoms of an app MUST NOT offer one key, an ambiguous need the app writes a bond instance for excepted (Bond 7).
Key 3: IF an action the meeting offer's ends names ends a value the need pairs on AND the need names an on end action THEN the app MUST make the need's on end call once, with the ended value as the on end action's one input, in the ending action's app action AND in the ending action's transaction (Execution Contract Database 1).
Key 4: An app MUST NOT write a line for an on end call, the bond instance of an ambiguous need excepted (Bond 7, Bond 8).
Key 5: An on end action MUST find the records the need names under pairs that carry the ended value in the needing atom's own state.
Key 6: An app MUST NOT read an atom's records to make an on end call (Key 3).
Key 7: IF the needing atom holds no record paired on the ended value THEN the on end action MUST answer what the on end action's answers line names AND MUST NOT write.
Key 8: IF an on end call refuses THEN the ending action MUST commit nothing.
Key 9: IF an atom's actions act on the atom's records one at a time THEN the atom MUST mint an id for EVERY record the atom makes, in the action that makes the record, a link record and an extension record excepted (Key 11).
Key 10: An atom that mints an id MUST offer the minted id as a key from the atom's first version, whether or not a need meets the offer.
Key 11: An atom MUST NOT mint an id for a link record or for an extension record.
Key 12: A link record MUST carry the ids the link record joins as the link record's name.
Key 13: An extension record MUST carry the id of the record the extension record extends.
Key 14: An atom MUST NOT offer an id the atom carries and does not mint.
Key 15: The host MUST supply EVERY minted id at the atom's seam, fresh and opaque.
Key 16: An atom MUST NOT reuse a minted id.
Key 17: EVERY minted id's word MUST name the record the minted id names, followed by "id".
Key 18: EVERY minted id's word MUST stand in the shared vocabulary.
Key 19: An action MUST NOT take an id as the action's authority to act.
Key 20: An atom MUST NOT use a name, an email address or a token digest as a record's id.
Key 21: A write MUST meet a key need ONLY IF a record of the offering atom carries the written key at that write.
Key 22: The app MUST make the key check in the transaction of the app action whose call writes the key (Execution Contract Database 1, Execution Contract Database 2, Execution Contract Atom interface 1).
Key 23: The needing atom MUST NOT call the offering atom.
Key 24: IF the key check finds no record carrying the written key THEN the app action whose call writes the key MUST answer not-known AND MUST commit nothing (Execution Contract Refusal 3).
Key 25: The app action whose call writes a key MUST NOT answer storage-failure for a written key no record carries (Execution Contract Refusal 3).
Key 26: EVERY key offer MUST name the offering atom's existence read under calls.
Key 27: An atom MUST declare a key need for EVERY reference the atom holds to a record another atom keeps.
Key 28: IF the key check answers no answer THEN the app action whose call writes the key MUST answer state-unavailable (Execution Contract Read 3).
Key 29: IF two key needs of one atom each name an on end action THEN the two key needs MUST NOT name one record under pairs.
Key 30: IF an on end call answers no answer THEN the ending action's app action MUST answer state-unavailable (Execution Contract Read 3).
```

A key bond is a foreign key: it is checked on write and acted on at delete (Scott, 2026-11-25 11:10 PM Central, "Foreign keys are checked on write and acted on at delete"). The delete half is on end (Key 3 to 8); the write half is the key check (Key 21 to 26 and Key 28), decided once here for every key need, an opaque one included. The needing atom confirms nothing: the app asks the offering atom's existence read inside the transaction of the app action whose call writes the key, so a write naming a record that does not stand commits nothing and answers not-known, never storage-failure. An atom's own rule that it does not confirm a reference stands: the app confirms it.

The on end call is a call the app makes in the ending action's app action, from the need line's declaration; the database runs no cascade (Execution Contract Database 4), and there is no event bus and no callback out of an atom. Each field names only its own atom's actions, so nothing looks up and no atom is named (Bond 6, Direction).

Every key starts on the atom that mints it (Scott, 2026-11-25 3:22 PM Central, "Yes", on "Think what a good DB would do"): as every table of a good database has a key from its first row, and any key can be referenced without the referenced table opting in, an atom offers its records' id before any need meets it, and an atom added later needs it without the offering atom changing. The host mints the id at the seam, as it injects now, so the atom's actions stay pure. An id is named for what it names: task id, list id, actor id, invocation id, session id. An id grants nothing: a token, a permission or a credential grants, and each is its own atom's. A name, an email address or a token digest may be a unique field of a record, never the record's id.

## Journal

Why a bond kind: an atom that appends its records to a store it never changes and reads them back in order cannot say so with a guard, which is one holder over a key, or a key, which is a value records carry; so the need could not be said with the bond kinds that existed, and journal is written.

Term journal: records an atom appends, which the offer keeps, and which the atom reads back by range. The bond kind has three verbs and no more: append, keep, read by range.

Term journal need fields: records, the records the needing atom appends; calls, the journal calls the app makes for it, and the app makes for it no call the list leaves out; arms, the journal's answers it reads, and it discards a journal answer the list leaves out, while a failure the Execution Contract answers, such as state-unavailable or storage-failure, is none of the journal's answers and the app action that makes the call lands it as the Execution Contract says (Read 1, Constituent failure 1 and Constituent failure 3); keep, how long it needs each record it appends kept, where it needs a keeping period the offer's keep does not already give, a need that names none taking the offer's keep; tamper, how it needs a change to a kept record to show, where it needs the change to show; stream, the stream it appends to and reads from, where it names one.

Term journal offer fields: calls, the journal calls offered; arms, every answer each of those calls gives, named per call; keep, how long the offer keeps a record: a length, or the type duration where the offer keeps each record for the keep of the needs it serves (journal 1) and, for a need that names no keep, as long as the offer's own rules say; tamper, how a change to a kept record shows: a word of the shared vocabulary, or the type opaque where the offer shows no change of its own and the app shows the change a need names (journal 11); order, the order a read by range answers in, per stream at least.

Term append: the journal call that adds one record at the end of a stream and answers the record's place in the stream's order.

Term read: the journal call that answers the records whose places lie in a range of one stream's order, in that order. A read of one record is a read of the range that holds the record's place and no other: the place an append answered names the record, and no call of its own looks a record up by that place.

Term stream: records an offer keeps in one order, one for each need the offer serves that names no stream and one for each stream a need names (journal 8).

Term place: a record's position in its stream's order.

Term payload cap: the bound an offer sets on the size of one record an append admits, where the offer sets one, such as Event Log's Term payload cap; the host holds it, by the cap it declares or by the offer's default, and an append of a record over the cap the host holds is refused as the offer's own rules say.

```
journal 1: An offer MUST keep EVERY record an append answered a place for, unchanged, for the keep of EVERY need the offer serves that appends to the record's stream.
journal 2: A read MUST answer EVERY record whose place lies in the range AND no other record, in the stream's order.
journal 3: IF a read is issued after an append answered AND the read's range holds the appended record's place AND the offer keeps the appended record THEN the read MUST answer the appended record.
journal 4: A needing atom MUST read a range ONLY within one stream's order.
journal 5: A journal need MUST NOT ask for a record by the record's content AND MUST NOT ask to be told of a record appended later.
journal 6: An atom that needs a keeping period other than the offer's keep MUST state the period as the keep of the atom's need.
journal 7: IF a record is wanted by the place an append answered THEN the read MUST name the range whose first place and last place are that place.
journal 8: An offer MUST keep the records of EVERY need the offer serves in a stream of the need's own, unless the need names a stream.
journal 9: IF a need and an offer each name a length under keep AND the need's keep EXCEEDS the offer's keep THEN the need MUST NOT meet the offer.
journal 10: IF an offer sets a payload cap THEN the host MUST hold a payload cap AND the offer MUST refuse an append of a record the cap EXCEEDS, as the offer's own rules say.
journal 11: IF a journal need names a tamper AND the offer that serves the need names the type opaque under tamper THEN the app MUST show a change to EVERY record the need appends, as the need names under tamper.
```

## Permission

Why a kind: a pattern that gates an action on a standing it does not own, a grant given and taken back with no redeploy, cannot say so with the kinds that existed. A guard is asked for on a span, one holder at a time over a key, and ends by the holder's release or at an instant; its question, remaining, answers how much of a holder's grant is left, not whether a party holds a standing. A key is a value records carry, and its fields are that value and the records alone: no call and no answer. A journal is records an atom appends and reads back by range, which a need may not ask for by content (journal 5) and which the offer keeps unchanged (journal 1), so a standing withdrawn would leave its record standing. So the need could not be said, and permission is written.

Term permission: a subject's standing to take an action of one scope, asked of the atom that holds the standings and answered permitted or denied. The kind has one verb and no more: permitted.

Term permission need fields: subject, the party that calls the gated action, as a declared word or a type; scope, the declared word or type of the action scopes its permission checks ask for, the scope of each action being the needing atom's to state; actions, the app's actions the need gates, and the app gates no action the list leaves out; calls, the permission calls the app makes for it, and the app makes for it no call the list leaves out; arms, the permission's answers it reads, and it discards a permission answer the list leaves out, while a failure the Execution Contract answers, such as state-unavailable or storage-failure, is none of the permission's answers and the app action that makes the call lands it as the Execution Contract says (Read 1, Constituent failure 1 and Constituent failure 3).

Term permission offer fields: subject, the word or the type of the subjects a permission check may be asked for; scope, the word or the type of the action scopes a permission check may be asked for; calls, the permission calls offered; arms, every answer each of those calls gives, named per call.

Term permitted: the permission call that asks whether the subject holds the scope, in force as the offer's own rules say.

Term gated action: an action a permission need names under actions.

Term permission check: one permitted call, asked for one gated action under one scope.

Term known caller: of a call of a gated action, the actor id the app page's Term caller gives the call, ahead of every permission check; a call to which that Term gives none has no known caller.

Where a permission need stands: on an app's page alone, for an action the app gates before it calls an atom's action (permission 7), which is the check the paragraph after Term admission check lets cross the edge. An atom takes no action of another atom, since the app makes every call, and an atom's gate on its own call is its admission check, a rule of its offer, the answer the atom lacks being an input the call takes (Direction 4). An app's gate is no atom's admission check: the app's page offers nothing (Bond 13), so its need's edges run from the app's page to the offering atoms and no edge runs to the app's page (Direction 1).

```
permission 1: An offer MUST answer permitted ONLY IF the offer's records hold the check's subject with the check's scope in force AND MUST answer denied where the offer's records hold none.
permission 2: A needing atom MUST ask, ahead of EVERY call of a gated action that has a known caller, a permission check for EVERY scope the action is gated on AND MUST NOT take the action where a permission check answers denied.
permission 3: A needing atom MUST ask a permission check with, as the subject, the known caller of the call the check is asked for.
permission 4: A needing atom MUST NOT read a permission check's answer for a later call of the action AND MUST NOT read one check's answer under a second scope.
permission 5: IF a permission check answers no answer THEN the needing atom MUST NOT take the action the check was asked for.
permission 6: A needing atom MUST NOT take a call of a gated action that has no known caller.
permission 7: A permission need MUST stand on an app's page AND MUST NOT stand on an atom.
permission 8: An app whose page carries a permission need MUST declare Term caller on the page.
```

## Follow-up

Why a kind: an app action in which one atom's action, answering, is followed by another atom's action fed from that answer cannot say so with the kinds that existed (Scott, 2026-11-27 11:17 AM Central, on the to-do app's glue line accept grants: "That would be good."). A guard is one holder over a key, and a journal is records appended and read back by range; neither runs an action. A permission asks whether a subject holds a scope and changes nothing. A key need's on end is the nearest shape, a call the app makes in another action's transaction (Key 3 to Key 8), but it runs only when an action ends a value and takes that value alone, so it cannot carry a party and a scope from an answer. So the need could not be said, and follow-up is written. Its fields first named a subject and a scope; the unit `composition: Login dissolved, the first dissolve` (Scott, 2026-11-27 6:43 PM Central, "agree") gave it the values the runs action takes instead, since Session's Issue, following Credential's Verify, takes an actor id and a credential id and no scope.

Term follow-up: an action of one atom that the app calls after an action of another atom answers a named answer, in the same app action and the same transaction, fed from that answer.

Term follow-up need fields: runs, the one action of the needing atom's own that the app calls as the follow-up; takes, the values the runs action takes from the followed answer as its first inputs, in the order of those inputs, each a declared word or a type.

Term follow-up offer fields: after, the one action of the offering atom's own whose answer can be followed; answering, the answers of that action a follow-up follows; carries, the values each of those answers carries, in the order the answer carries them, each a declared word or a type.

Term followed action: the action a follow-up offer names under after.

Term follow-up call: the app's call of a need's runs action for one answer of the followed action that the meeting offer names under answering.

```
Follow-up 1: IF a followed action answers an answer the meeting offer names under answering THEN the app MUST make the follow-up call once, in the followed action's app action AND in the followed action's transaction (Execution Contract Database 1).
Follow-up 2: The app MUST take EVERY value the need names under takes from the followed action's answer, the value in each place of the need's takes from the value in the same place of the answer.
Follow-up 3: An app MUST NOT write a line for a follow-up call, the bond instance of an ambiguous need excepted (Bond 7, Bond 8).
Follow-up 4: An app MUST NOT read an atom's records to make a follow-up call (Follow-up 2, Follow-up 8).
Follow-up 5: IF a follow-up call refuses THEN the followed action MUST commit nothing.
Follow-up 6: IF a follow-up need meets no offer of the app's atoms THEN the app MUST make no follow-up call for the need.
Follow-up 7: A follow-up offer MUST name under answering ONLY answers the action the offer names under after gives AND EVERY one of those answers MUST carry, in order, one value of EVERY word the offer names under carries AND no other value.
Follow-up 8: IF the runs action takes an input for which the need names no value under takes THEN the app MUST supply that input from the app's own action AND the app's Actions table MUST name the value.
Follow-up 9: A follow-up offer MUST NOT name under after an action Execution Contract Undo 1 makes irreversible.
Follow-up 10: IF a follow-up call answers no answer THEN the followed action's app action MUST answer state-unavailable (Execution Contract Read 3).
Follow-up 11: One offer MUST NOT serve two follow-up needs of one atom instance.
```

The follow-up call is a call the app makes, from the need line's declaration, in the followed action's app action: no atom calls another, and the followed atom never learns what follows it (Direction). Each field names only its own atom's action, so nothing looks up and no atom is named (Bond 6). Where two follow-up needs meet one offer, the app makes both calls (Follow-up 1); neither atom reads the other's records, so either order leaves the same records, and a refusal of either undoes all (Follow-up 5); the app action answers the refusal as the Execution Contract lands a constituent's (Execution Contract Constituent failure 1 to Constituent failure 3). A follow-up need of an atom in an app where no atom offers an action it can follow is no unmet need and asks nothing of the app (Term unmet need, Follow-up 6), as a need's on end meeting an offer with no ends never fires.

## Outcome

Why a kind: a render atom that shows what every call of an app comes to, but for one case it cannot know how to show, cannot say with the kinds that exist that it leaves that case to another atom (Scott, 2026-12-05 9:09 AM Central, in Dropped Connection's reread: "Dropped Connection gets a new kind of bond"). The case is a call that gets no answer, which may have landed all the same (Execution Contract Error model 1). A guard is one holder over a key, and a key is a value records carry, while the render keeps no records. A journal is records appended and read back by range. A permission asks whether a subject holds a scope and changes nothing. A follow-up is an action the app calls after another action answers, in that action's transaction, and a call that gets no answer has answered nothing, so nothing can follow it; what the case asks is a showing on the needing atom's pages, not an action. So the need could not be said, and outcome is written.

Term outcome: the showing, on the needing atom's pages, of one case of a call that the needing atom leaves to another atom: the needing atom gives the case room, and the offering atom says what stands in it.

Term outcome need fields: case, the case of a call the needing atom leaves, as a word its own rules name; calls, the calls the app makes for it whose case it leaves, and it leaves no case of a call the list leaves out; places, the one or more areas on its pages it gives the case; row, the row of its message table its copy words for the case, where it has one, read only where the need meets no offer (Outcome 3).

Term outcome offer fields: case, the case the offering atom shows; calls, the calls whose case it shows; places, the areas it shows the case in; controls, the controls it puts in those places, where it puts any.

Term outcome call: a call a need names under calls that comes to the case the need names under case.

Term render: the app's render, the pure function from projected state to the page that the section titled `UI projection contract` in `execution-contract.md` writes as `UI = render(Q(state))`.

```
Outcome 1: IF an outcome need meets an offer of the app's atoms THEN the render MUST show EVERY outcome call as the rules of the atom whose offer serves the need say, in the places the need names under places, worded as the app's copy of Contact Layer words a message (Term render).
Outcome 2: The render MUST show an outcome call's case ONLY in a place an outcome need that names the call and the case names under places.
Outcome 3: IF an outcome need meets no offer of the app's atoms THEN the app MUST declare what an outcome call shows, as the needing atom's rules say.
Outcome 4: A control an outcome offer names under controls MUST call ONLY a read of the app.
Outcome 5: An outcome offer MUST NOT keep anything on the device but the view state of the page the render shows.
Outcome 6: A needing atom's rules MUST NOT say what the render shows for an outcome call where the outcome need meets an offer of the app's atoms.
Outcome 7: An outcome need MAY meet an outcome offer ONLY IF the need's case and the offer's case name one word AND EVERY place the need names under places IS IN the offer's places.
Outcome 8: The render MUST NOT show an outcome offer's case for a call no outcome need of the app names under calls.
```

The view state is the render's own (the section titled `UI projection contract` in `execution-contract.md`). The offering atom never learns which atom needs it: it names its own case, calls, places and controls, and the needing atom names the case it leaves; the app writes nothing where one offer meets the need (Bond 8). Where no atom of the app offers the case, the need is no unmet need and the app declares the case itself (Outcome 3), as an app that picks no atom of the kind does today. A control in the case's places calls a read and never an action (Outcome 4), so the offering atom cannot send what the needing atom's page holds.

## Direction

Needs reach down; offers never look up (Scott, with GLM, 2026-11-24 7:54 AM Central: "this flattening will restore one way data flow"). An offering atom never learns which atom needs it: the only thing that ever pointed backwards was a name, and Bond 6 forbids it. A follow-up stays one-way: its need names the bond kind and never the followed atom, and its edge runs from the following atom to the followed one, as every need's edge runs (Direction 1).

Term layer: of an atom in an app, a whole number: 0 where no need of the atom is of a layered bond kind; otherwise one above the highest layer among the atoms whose offers the atom's needs of a layered bond kind meet. An atom sits at its layer by what it needs and never by what it offers. The app's page, a needing atom the app lists once (Term app page need), holds a layer as this declares.

Term layered bond kind: guard, journal and permission, the middle bond kinds, each one a need on another atom's offer for something the needing atom cannot keep itself. A key is data a record carries and sets no layer, so an atom's key need and key offer never move it; a follow-up is the app's call and sets none either.

Term admission check: an offering atom's own check of whether a call may happen.

A check whose answer lives inside the offering atom is a rule of its offer; a check on another atom's action that needs knowledge another atom owns, a policy that changes without a redeploy or a decision another atom makes, is a permission need and crosses the edge. An offering atom's own admission check is always a rule of its offer: where the check would need knowledge from outside the atom, that knowledge is a parameter of the offer, never a need. An offer's own check is a rule: no new term is written for it, since every obligation is already a rule.

```
Direction 1: The edges that run from a needing atom to EVERY atom whose offer the need meets MUST form no cycle in an app.
Direction 2: IF the edges of an app form a cycle THEN the app's build MUST fail.
Direction 3: An app's build MUST compute the layer of EVERY atom and of the app's page from the needs of the layered bond kinds the atom or the page has ONLY.
Direction 4: An offering atom MUST state an admission check as a rule of the atom's offer AND MUST NOT declare an admission check as a need.
Direction 5: A need of a layered bond kind MUST meet an offer of an atom whose layer lies below the layer of the needing atom.
Direction 6: IF a need of a layered bond kind meets an offer of an atom whose layer does not lie below the layer of the needing atom THEN the app's build MUST fail.
```

## Status

`doing` — written by the unit `bonds: the fifty` (2026-11-23); the bond shape passed Scott's design review (2026-11-23 6:39 and 6:40 PM Central) once the unit `bonds: three fixes` gave the guard its clock, cut an arm no offer carries from guard 2 and gave Key its two rules. Final Critique 1 (2026-11-24), a full round of three readers in a scratch slot, frozen at ca124ecf, under the unit `pressure test: bonds, contracts, declarations, glue`: four foundational cured (a bond now forms by rule, an ambiguous need gets one bond instance, the guard's answers are told from the Execution Contract's failures, one instance of an atom serves every need it meets), three filed as design questions for Scott (a need that meets no offer, key matching on pairs and carried by, arms tied to calls). Scott ruled on them (2026-11-23 10:56 PM Central, "as recommended") in the unit `bonds: five rulings` (2026-11-24): an unmet need fails an app's build (Bond 10, Bond 11), Bond 3 reads pairs within carried by, an offer names its arms per call, a guard call that answers no answer stops writes until a new take (guard 4), and a bond kind is written only when a line lands on it. Final Critique 2 (2026-11-24), a delta round of one reader (Linus) in a scratch slot, frozen at b6ad4b52 from diff base ca124ecf, under the unit `library: the files match the tree`: four foundational cured (an ambiguous need is served by the one instance its bond instance names, Bond 9 and Bond 12; guard 2 covers try_take; Bond 2 binds each field to the offer's field of the same name; Bond 3 reads each arm against any of the need's calls, as the gate does), two refining cured (a bond instance names an offer the need meets; an atom read alone may meet no offer); not clean, and its cures owe a delta round. The unit `bonds: journal` (2026-11-24) added the bond kind journal and the section *Direction* (one-way flow, the cycle the gate fails, the layer order and the admission check), ruled by Scott 2026-11-24 7:36 to 7:54 AM Central; it passed his design review (2026-11-24 9:47 AM Central, "AR"). The unit `bonds: journal, finished` (2026-11-24) followed the ruling and GLM's review of this page: a read of one record is a read of the range that holds its place (journal 7), the tamper and the stream are need fields (journal 8; the tamper a typed field), a need whose keep exceeds the offer's keep meets nothing (journal 9), an atom's layer is computed from its needs of the layered bond kinds and a key sets none (Direction 3, 5 and 6, the gate's B-app-layer), an offering atom's own admission check is always a rule of its offer (Direction 4's text); step 4 of the ruling, the attested append as a need field, stopped for his review: no journal offer's record carries an actor and the credential check is a call whose answer another atom decides, so the held lines wait on the app page for `bonds: permission`. The unit `bonds: permission` (2026-11-24, from GLM's pin-down of the kind, as Scott's session designed it) wrote the kind: an app's page may carry a need line and never an offer line (Bond 13, Term app page need, the gate's B-app-offer), subject and scope are typed fields, and Permissions offers it; no guard, key or journal can say a standing given and taken back with no redeploy (the paragraph *Why a kind* under Permission). The unit `bonds: the fixes` (2026-11-25, ruled by Scott 10:48 AM Central and designed in his session): Bond 2 reads both ways, so a need naming a declaration type meets an offer naming a word of it, as the gate already matched; Bond 3 no longer reads a key need's pairs against the offer's carried by, and carried by names only the offering atom's own records, reversing that clause of `bonds: five rulings` by his later rulings on Direction (2026-11-24 7:54 AM Central) and the to-do design (2026-11-24 2:03 PM Central), since an offer would otherwise have to list the records of every atom that needs it; Key 1 still binds the needing atom's records. The unit `bonds: on end` (2026-11-25, ruled by Scott 10:48 AM Central, "basic DB stuff applied at the source" at 10:33 AM, step 2 reshaped by GLM's cross-check at 11:45 AM): the key offer gains ends and the key need on end, the follow-up of a deleted record as two fields of the key bond rather than a new bond kind (Key 3 through 8); it runs on Task and Ordering only and waits for his design review before any other atom takes the fields. The unit `bonds: every atom mints its id` (2026-11-25, ruled by Scott 3:22 PM Central, "Yes") wrote Key 9 through 20: an atom whose records are acted on one at a time mints and offers an id from birth, a link record and an extension record mint none, the id is named for what it names and declared, and an id grants nothing; the atoms take their ids as the bonding converter rewrites them, and the Key section owes a delta round. The unit `bonds: a key is checked on write` (2026-11-26, ruled by Scott 11:10 PM Central on 2026-11-25: "A key bond is a foreign key. Foreign keys are checked on write and acted on at delete") wrote Key 21 through 26 and Term existence read, written key and key check: the app checks a written key through the offering atom's existence read, inside the writing action's transaction, and a missing record is refused not-known (Execution Contract Refusal 3), never storage-failure; a key offer names its existence read under calls. No key offer names one yet: each atom gains its read in its own next unit, and the gate reports an app's unread key need as B-app-key-read, advisory until then. The unit `bonds: the follow-up bond kind, accept grants first` (2026-11-27, ruled by Scott 11:17 AM Central, "That would be good.", from the sketch of his session, assets/design/follow-up-bond.md in the council, and his 11:31 AM ruling "Yes to \"invite as member\"") wrote the kind follow-up (Follow-up 1 to 7): one atom's action, answering a named answer, is followed by another atom's action in the same app action and transaction, the app making the call from the answer's values, and a refusal of the follow-up undoing the followed action. Invitation offers its accept, Permissions' grant follows it, and the to-do app's glue line accept grants became the bond. It waits for his design review before the next unit, `composition: Login dissolved, the first dissolve`. The unit `composition: Login dissolved, the first dissolve` (2026-11-28, ruled by Scott 2026-11-27 6:43 PM Central, "agree", on assets/design/login-dissolve.md in the council, A to F) gave the follow-up need `runs; takes` and the offer `after; answering; carries`, takes and carries typed list fields whose order counts (Term typed list field, Term matches, Bond 3): the app takes each value the need takes from the value in the same place of the answer (Follow-up 2), every answer the offer follows carries one value per word of carries (Follow-up 7), and an input the answer does not carry is the app's own, named in its Actions table (Follow-up 8). Credential's verify offers itself and Session's issue follows it, so Login's wiring is a bond; Invitation's and Permissions' lines were rewritten in the new fields with the declared word action scope in place of `opaque`, since an `opaque` takes would meet Credential's verify too. It pauses for his review as the first dissolve. The unit `atom: Dropped Connection rereads against Contact Layer` (2026-12-06, ruled by Scott 2026-12-05 9:09 AM Central, "Dropped Connection gets a new kind of bond", and 11:37 AM, "ship it already") wrote the kind outcome (Outcome 1 to 6): Contact Layer leaves the case of a call that gets no answer to an atom the app picks, Dropped Connection offers it, and an outcome need that meets no offer is no unmet need, the app declaring the case itself. The unit `app: due dates, important, moving tasks and a completed view` (2026-12-07, Scott's yes of 2:03 PM Central) stated the form of a bond instance that names its need's key word, the NOTE under Term bond instance. The unit `app: lists keep the person's order, a new list at the bottom` (2026-12-08, Scott's ruling of 3:48 PM Central, shape A: "A") wrote Term atom instance and Term instance name, and a bond instance now names the atom instance whose need it settles where an app lists the needing atom more than once, as the to-do apps list Ordering twice (task Ordering and list Ordering). Final Critique 3 (2026-12-08), a delta round of three readers in slot b, frozen at b7876fc0 from diff base b6ad4b52, reaching the whole page: six foundational cured (an offer of an atom listed twice is each instance's, and a bond instance names the serving instance; an outcome need meets only an offer of its case that shows in its places; the layers and the cycle read every offer a need meets, as the gate does; no answer reaches every bond kind's call and a lost answer; a keep is compared as a length by journal 9; a permission need stands on an app's page alone), with the refining cures of the round; not clean, and its cures owe a delta round. Final Critique 4 (2026-12-09), a delta round of three readers in slot b, frozen at ae4c3a6c from diff base b7876fc0, reaching the whole page: two foundational cured (a bond call's no answer runs on the need's call pause bound, one setting with a default of 1 second, a take's on that bound added to the longest span; an outcome call's case shows in the places of every outcome need that names the call and the case), with the refining cures of the round; not clean, and since its last three rounds were delta rounds each counting foundational, its next round is a full round. Final Critique 5 (2026-12-09), a full round of three readers in slot a, frozen at f4468355, reaching the whole page: three foundational cured (a take's no answer no longer adds the longest span of the key's takes to the call pause bound but leaves the take's wait while the key is held out of it, one reading for every build, with the instant a no answer stands; a grant's expiry instant is the instant the offering host gives the grant, on that host's clock, added to the span asked, so a take that waited is not born expired; journal 10 no longer obliges a host cap above every record a need may ask to append, an append over the cap being refused as the offer's own rules say), with the refining cures of the round; not clean, and its cures owe a delta round. Final Critique 6 (2026-12-09), a delta round of three readers in slot a, frozen at ebce698b from diff base f4468355, reaching the whole page: one foundational cured (Key 9's "one at a time" is defined as Scott ruled it, 2026-12-09 7:21 AM Central, "YYY": no action of the atom makes or changes a second record of the atom's own), with the refining cures of the round; not clean, and its cures owe a delta round. Final Critique 7 (2026-12-10), a delta round of three readers in slot a, frozen at 77281330 from diff base ebce698b, reaching the whole page: one foundational cured (guard 1 no longer judges the writer's hold at the app action's one clock reading, which is taken before any take the action makes, so a writer who took the guard in the action that writes could never write under it; ONLY IF places the hold at the write), with the refining cure of the round (journal 3 reads on a record the offer keeps); not clean, and its cures owe a delta round. Final Critique 8 (2026-12-10), a delta round of three readers in slot b, frozen at 39cc8754 from diff base 77281330, reaching guard 1 and journal 3 with the sections the two stand in: one foundational cured (Term journal offer fields said an offer naming opaque under tamper shows a change as each need names, while no rule made anyone show one and the one journal offer must not detect tampering; an offer naming opaque shows no change of its own, and journal 11 has the app show it, as Scott's 2026-11-24 ruling set the seal); not clean, and its cure owes a full round, the third delta round running to count a foundational finding. Final Critique 9 (2026-12-10), a full round of three readers in slot b, frozen at 5055ec5d, reaching the whole page: eleven foundational cured by the blind second triage's placements (a take's silence is read after the longest wait its offer gives, and a lost answer's no answer stands from that instant too; an offer states when a grant reads as left, guard 1 binds the needing atom's actions to that reading, and try_take gives a holder no second grant; a need meeting two instances' offers is ambiguous; a key check, an on end call and a follow-up call that get no answer commit nothing and answer state-unavailable; one offer serves one follow-up need of an atom, no two needs of one atom end one record, and an on end action finds its own need's records; a permission need's actions are the app's), with the refining cures of the round; not clean, and its cures owe a delta round.

NOTE: End of Bonds.
