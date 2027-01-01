---
title: "Bonds: Journal"
nav_order: 3
---

# Bonds: Journal

## Journal

Why a kind: an atom that appends its records to a store it never changes and reads them back in order cannot say so with a lock or a key (their rows, under *What it is*), so journal is written.

Term journal: records an atom appends, which the offer keeps, and which the atom reads back by range. The bond kind has two calls and no more, append and read by range; the offer's keeping of the records is its own (journal 1).

Term journal need fields: records, the records the needing atom appends; calls, the journal calls the app makes for it (Term closed list); arms, the journal's answers it reads (Term closed list), a partial failure none of them (Term partial failure); keep, how long it needs each record it appends kept, where it needs a keeping period of its own, a need that names none taking the offer's keep; tamper, how it needs a change to a kept record to show, where it needs the change to show; stream, the stream it appends to and reads from, where it names one.

Term journal offer fields: calls, the journal calls offered; arms, every answer each of those calls gives, named per call; keep, how long the offer keeps a record: a length, or the type duration where the offer keeps each record for the keep of the needs it serves (journal 1), such an offer meeting a need of any keep (Bond 2, journal 9), and, for a need that names no keep, as long as the offer's own rules say; tamper, how a change to a kept record shows: a word of the shared vocabulary other than `sealed`, or the type opaque, of which `sealed` is a word (Term sealed in the shared vocabulary), the offer naming the type opaque where it shows no change of its own and the app shows the change a need names (journal 11, journal 14); order, the append order a read by range answers in, the one word naming it for every stream the offer keeps.

Term append: the journal call that adds one record at the end of a stream and answers the record's place in the stream's order.

Term read: the journal call that answers the records the offer keeps whose places lie in a range of one stream's order, in that order. A read of one record is a read of the range that holds the record's place and no other: the place an append answered names the record, and no call of its own looks a record up by that place.

Term stream: records an offer keeps in one order, the append order the offer names under order, one for each need the offer serves that names no stream and one for each stream a need names, the needs that name one stream sharing it (journal 8).

Term place: a record's position in its stream's order.

Term max payload size: the bound an offer sets on the size of one record an append admits, where the offer sets one, such as Event Log's Term max payload size, a cap with a default; the host holds it as Execution Contract Input 2 holds a cap, with the default the rules of the atom that makes the offer state.

```
journal 1: An offer MUST keep EVERY record an append answered a place for in a call whose write committed (Execution Contract Database 1), unchanged, for the keep of EVERY need the offer serves that appends to the record's stream, the longest keep of those needs where the keeps differ.
journal 2: A read MUST answer EVERY record the offer keeps whose place lies in the range, as the records stood at the app action's one reading (Execution Contract Logic confinement 25), AND EVERY record an earlier append of the read's own app action answered a place for whose place lies in the range, before that action's transaction commits (Execution Contract Logic confinement 25), the journal reads made for the read of the latest checkpoint, and the read of a run outside every app action that journal 15 gives a commit, excepted (journal 15), AND no other record, in the stream's order.
journal 3: IF a read is issued after an append answered AND the read's range holds the appended record's place AND the offer keeps the appended record AND the appended record is one the app action's one reading holds or an earlier append of the read's own app action (Execution Contract Logic confinement 25) THEN the read MUST answer the appended record, a read journal 15 holds to a commit excepted.
journal 4: A needing atom MUST read a range ONLY within one stream's order.
journal 5: A journal need MUST NOT ask for a record by the record's content AND MUST NOT ask to be told of a record appended later.
journal 6: An atom that needs a keeping period MUST state the period as the keep of the atom's need.
journal 7: IF a record is wanted by the place an append answered THEN the read MUST name the range whose first place and last place are that place.
journal 8: An offer MUST keep the records of EVERY need the offer serves in a stream of the need's own, unless the need names a stream.
journal 9: IF a need and an offer each name a length under keep AND the need's keep EXCEEDS the offer's keep THEN the need MUST NOT meet the offer.
journal 10: IF an offer sets a max payload size THEN the host MUST hold a max payload size AND the offer MUST refuse an append of a record whose size EXCEEDS the max payload size the host holds (Term max payload size), as the offer's own rules say.
journal 11: IF a journal need names a tamper other than `sealed` AND the offer that serves the need names the type opaque under tamper THEN the app MUST show, at each read (Term read) that answers a record the need appends, any change to EVERY record the read answers that the need appends, as the need names under tamper.
journal 13: A record's place MUST stay the place the record's append answered for as long as the offer keeps the record, the drop of another record changing no place.
journal 14: IF a journal need names `sealed` under tamper AND the offer that serves the need names the type opaque under tamper THEN the app MUST show, at each read (Term read) that answers a record the need appends, any change to EVERY record the read answers that the need appends and whose place, in the stream the offer keeps the record in, does not exceed the highest place the read of the latest checkpoint of the seal offer that serves the needing atom's seal need (the one seal 5 requires for the journal need) answers in the call of the needing atom's action that makes the read (seal 2, seal 3), AND to no other record, and to no record where that read of the latest checkpoint answers none or, where a rule of the needing atom names an answer for the no answer of the read of the latest checkpoint (seal 4), answers no answer (Term no answer).
journal 15: IF a journal need names `sealed` under tamper AND the offer that serves the need names the type opaque under tamper THEN EVERY action of the needing atom that makes a read (Term read) that answers a record the need appends MUST name, in the action's rules, the read of the latest checkpoint of the seal need seal 5 asks for the journal need (seal 2). The host MUST make that read of the latest checkpoint apart from the app action's transaction (seal 2), with EVERY journal read the host makes for that read of the latest checkpoint answering the records as the records stood at the commit made before the app action's one reading that Execution Contract Logic confinement 25 gives the action's reads or, where the run takes place outside every app action (Bond 15), at the latest commit made before the call of the needing atom's action that makes the read began, the call beginning again where a conflict retry reads again (Execution Contract Database 2, Logic confinement 20), or, where a reconciliation leg a sweep pairs with makes the call, at the latest commit made before the now the leg takes (Execution Contract Scheduled leg 2), without the writes of the action's earlier atom calls that rule adds, a commit already made (Execution Contract Database 5, Order 1), so the read of the latest checkpoint reads no write that has not committed and none of the app action's own earlier writes, and the highest place journal 14 reads is the one that commit stands at (seal 3). Where the run takes place outside every app action (Bond 15), the read of the needing atom's action that makes the read MUST answer the records as the records stood at that same commit, so the read answers no record the read of the latest checkpoint did not read.
```

