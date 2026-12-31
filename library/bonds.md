---
title: Bonds
nav_order: 4
has_children: true
---

# Bonds

## What it is

A bond is how two atoms connect without either naming the other. A bond kind is stated once, here. Each atom states what it needs, on a Needs line, and what it offers, on an Offers line, each line of a bond kind this page states and typed in each typed field (Term typed field) by the words of [the shared vocabulary](./shared-vocabulary.md). Where an app picks two atoms and one's need meets exactly one offer, the bond forms and the app writes nothing; an app writes a bond only where a need meets more than one offer (Term ambiguous need). No bond instance lives outside an app, and no page stands between atoms as a container. An app's page states a need the same way, and never an offer. No need line names an atom (Bond 6).

Atoms are siblings on one plane. Each knows only its own joint: its needs and offers by bond kind. The route through them is the app's, and the app may call any atom of the app at any point of its flow, the same atom more than once. Bond kinds are the only doors between atoms. Direction 2 fails a cycle of needs, never an app calling an atom twice: the app's flow writes no edges.

It holds the bond kinds lines have landed on, and no others: lock and key, which the first fifty bond-candidate lines landed on, journal, permission, which the offer line of an atom that holds standings landed on, follow-up, which the to-do app's glue line accept grants landed on, outcome, which Contact Layer's no answer case landed on, and seal, which the Sealer draft's Seal call landed on. A bond kind is written here when a line lands on it, and not before, and only when a need cannot be said with the bond kinds that exist, shown in writing beside the bond kind. The law of the bonds: needs bind to bond kinds, offers stand on atoms, and no name crosses an edge.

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

Term per-action field: a field whose value names one or more actions, each as the action, a colon and the action's words as a list of one or more words, the actions separated by slashes.

Term one-action field: a field whose value is the name of one action, the needing or offering atom's own.

Term blank field: a field of a need line or an offer line that names nothing: no value, for a list field no word, for a per-call field no call, for a per-action field no action or an action with no word. Two lines agree on a field both leave blank and differ on a field one leaves blank and the other names (Bond 16, Bond 17).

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
| carries | typed list | | follow-up |
| calls | list | lock, journal, permission, outcome, seal | lock, key, journal, permission, outcome, seal |
| arms | list on a need, per-call on an offer | lock, journal, permission, seal | lock, journal, permission, seal |
| writes | list | lock | |
| records | list | journal | |
| pairs | list | key | |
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

Term optional field: a field a line may leave blank (Term blank field), and no other: a journal need's keep, tamper and stream, a key need's on end, a follow-up need's takes, a follow-up offer's carries, an outcome need's row, a seal need's stream, a key offer's ends and an outcome offer's controls, each the field its Term need fields or Term offer fields gives with a condition under which the line names it (Bond 18, Bond 19).

Term closed list: a need's calls, arms and actions, and an outcome need's calls, each of which states the whole of what it reaches where the need names it (Bond 22).

Term partial failure: a failure the Execution Contract answers, such as state-unavailable or storage-failure, which is none of a bond kind's answers: the app action that makes the call, for a seal call the call of the needing atom in which the host makes it (seal 2), that call standing in the app action's place whether or not an app action makes it (Bond 15), lands it as the Execution Contract says (Read 1, Partial failure 1 to Partial failure 3).

Term matches: two typed words match where the two name one word, the two name one declaration type, or one of the two names a declaration type and the other names a word of that type.

Term ambiguous need: of an app, a need that meets one offer of the app's atom instances and a second offer of the app's atom instances, the offers of two atoms, the offers of two instances of one atom and two offers of one instance alike, an atom the app lists more than once offering its one offer from each of its instances (Term atom instance).

Term meets: a need meets an offer where the two lines satisfy Bond 1, Bond 2 and Bond 3, and journal 9 where the bond kind is journal, Outcome 7 where it is outcome and seal 1 where it is seal.

Term parent key: of a need, the one offer that serves the need (Bond 7, Bond 8).

Term unmet need: of an app, a need of one of the app's atoms that meets no offer of the app's atoms, a follow-up need (Follow-up 6) and an outcome need (Outcome 3) excepted. A contract need is no bond need: the app meets it at the edge ([Contracts](./contracts.md), Contract 5).

Term call timeout: of a need other than an outcome need (Term outcome call), the longest time, measured by the host at the seam the call is made through, outside the app action's one reading (Execution Contract Logic confinement 19), from the issue of one call of the need's bond kind, an owed call (Term owed call) included, to the call's answer, the wait of an acquire while the key is held not counted against the call timeout, an acquire being allowed the call timeout plus the lock wait timeout: one setting of the needing atom for each of its needs, the need named as a bond instance names it (Term bond instance), of the app for an app page need, default 1 second, which the deployment overrides at the seam and which is read at the start of the needing atom's instance, at the build of the app (Term build) for an app page need, and holds until the next start or build (Execution Contract Logic confinement 17, the build standing in an app page need's start), every call of the need's bond kind being measured against that one reading, whoever issues the call. A needing atom that names the bound its own way, such as Durable Intent's pause bound, names that value as the default of its one setting, which the deployment overrides at the seam, and no needing atom owes a declaration of the bound.

Term no answer: a call of a need's bond kind, an outcome call (Term outcome call) excepted, or a confirm of Key 33 (its call timeout that of the key need whose pairs name the child row), that returns neither the call's answers nor a refusal within the call timeout, plus the lock wait timeout for an acquire, or whose answer is lost (Execution Contract Error model 1), or that returns an answer or a refusal that the arms of the need leave out, where the need names arms, a partial failure excepted (Term closed list, Term partial failure). It stands from the first instant past the call timeout, plus the lock wait timeout for an acquire, a lost answer's included, and for such an answer or refusal from the instant it reaches the call's caller, the app for an owed call (Term owed call) and for a confirm of Key 33, the host for a seal call (seal 2), and the needing atom for every other call; an answer or a refusal that reaches the call's caller later changes nothing: the call stays no answer, and the answer or refusal is read as the answer of no call.

Term owed call: a call of a need's bond kind that the app makes for another call, the owing call, and no step of an atom makes: the referential integrity check, owed by the call of an action of the needing atom that takes a key (Term referential integrity check); the on end call, owed by the call of an action the parent key's ends names that ends a value (Term on end call); and the follow-up call, owed by the call of the followed action that answers an answer the parent key names (Term follow-up call). A referential integrity check is made before the owing call is made, whether the owing call is a call of the app action's own flow or an owed call, so before the owing call writes, reads or acts on the record that carries the key; an on end call and a follow-up call are made after the owing call answers and before the next call of the owing call's app action's own flow, or before the app action answers where no call of that flow follows, a referential integrity check and a confirm of Key 33 that the call owes made before it. The app makes the referential integrity checks and the confirms of Key 33 that one owing call owes in this order: every check ahead of every confirm, and each kind in the order the owing action's signature lists the inputs that carry the keys, the keys one input carries in code-point order of their values (Execution Contract Logic confinement 10). The app decides from the call's inputs, and the declared types and caps of the owing action's inputs, before it makes the first of them, whether a refusal of a blank or malformed input applies to the owing call (Execution Contract Input 1, Input 8), and where one applies the app action answers the first such refusal the owing action's refuses line lists (Execution Contract Refusal 1) and makes none of them. The first of them that finds no record, finds the child row without the key or answers no answer is the last one made: the app action answers as Key 24, Key 34 or Bond 20 says, and the owing call, which is then not made, owes no other. Where one owing call owes on end calls or follow-up calls of atom instances, the app makes them instance by instance in the order it lists the atom instances, all the calls owed to one instance before any call owed to the next, and the app makes every call other than a referential integrity check that an owed call itself owes, those calls' own owed calls included, after that owed call answers and before the next call owed by its owing call.

Term deployment action: a run of calls that the app's page names as one action of the deployment, in one transaction, which every rule on this page that names an app action reads as an app action, and which takes the one clock reading and reads the commits made before it that Execution Contract Logic confinement 19 and Logic confinement 25 give an app action, the page's rule naming it standing for its row (Follow-up 8).

Term build: of an app, the making of the app from its page and the atoms its page lists; an app whose build fails is not made.

Term app page need: a need line on an app's page, which every rule on this page reads as a need of the app's page alone, no atom of the app owning it, the app's page standing as a needing atom the app lists once (Term layer), so every rule on this page that names a needing atom, or a need of one, reads the page as that atom, an app action that makes a read or a seal call for the page's need standing as that atom's action in journal 15 and seal 2.

Term atom instance: of an app, one copy of an atom the app lists, keeping records of its own; an app that lists an atom twice holds two instances of it, each need of the atom is a need of each instance, and each offer of the atom is an offer of each instance.

Term instance name: of an atom an app lists more than once, the name the app gives each of its instances, no two instances of the app sharing one name: the atom's name after one or more words of the app's own, written as the link text of the instance's line in the app's list of atoms, such as `task Ordering`.

Term bond instance: the line an app writes naming an ambiguous need, the atom instance whose need it is where the app lists the needing atom more than once, and the one offer, of the offers the need meets, that serves it, with the atom instance whose offer it is where the app lists the offering atom more than once.

A bond instance names its need as `<atom>'s <kind> need [of <words>] [that pairs <records>]` and the serving offer as `<atom>'s <kind> offer [of <words>]`, each written by these steps, which `derive_bonds.describe` follows and its test holds to this form:

1. `<atom>` is the instance name where the app lists the atom more than once (Term instance name), so two instances' lines read apart, and `the app` where the need stands on the app's page (Term app page need). `<kind>` is the bond kind.
2. Where the atom declares more than one need of the kind, or makes more than one offer of the kind, the line is named further: `that pairs <records>` names a need's records under pairs, where it names any, and alone names two key needs that pair different records, which take no `of <words>`.
3. Where `that pairs` does not alone name the line, `of <words>` names it: the line's values of the fields in which the lines of that kind do not all agree, taken in the order of the bond kind's Term need fields, or of its Term offer fields for an offer, separated by semicolons, until the values taken name the line alone; a field the line leaves blank is written `no <field>`, a list field's value as its line writes it, the words separated by commas, and a per-call field's value as Term per-call field writes it, and a per-action field's value as Term per-action field writes it.
4. Since key is the first field of a key need and of a key offer, two key needs that pair the same records and name different keys are named by the key word, and a key offer by the key it mints where no other key offer of the atom names the same key; lines that name the same key take the fields after it, as step 3 says.

```
Bond 1: A need MAY meet an offer ONLY IF the two lines name one bond kind AND the two lines stand on two atoms, the instances of one atom being one atom (Term atom instance).
Bond 2: A need MAY meet an offer ONLY IF, for EVERY typed field of the need the need does not leave blank, the need's field and the offer's field of the same name match, a keep for which the need and the offer each name a length excepted (journal 9).
Bond 3: A need MAY meet an offer ONLY IF (a) EVERY word of the need's calls IS IN the offer's calls AND (b) EVERY word of the need's arms IS IN the arms the offer names for one or more of the calls the need's calls name AND (c) the number of words of the need's takes DOES NOT EXCEED the number of words of the offer's carries AND (d) EVERY word of the need's takes matches the word in the same place of the offer's carries AND (e) EVERY scope the need's actions name matches the offer's scope.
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
Bond 15: IF a run of an action an offer names under ends or under after, or of an action of the needing atom that writes or appends under the need, takes place outside every app action of the app (Term deployment action), alone or as a scheduled leg, THEN the app MUST make no owed call (Term owed call) for that run, and the needing atom's rules own what the needing atom's writes and appends under the need come to, a call of the need's bond kind that answers no answer included, and what the needing atom's records then read for that run (Bond 5, Bond 11).
Bond 16: An atom MUST NOT declare two need lines of one bond kind that agree on EVERY field of the bond kind.
Bond 17: An atom MUST NOT make two offer lines of one bond kind that agree on EVERY field of the bond kind.
Bond 18: A need line MUST NOT leave blank a field that is no optional field of the need's bond kind (Term optional field).
Bond 19: An offer line MUST NOT leave blank a field that is no optional field of the offer's bond kind (Term optional field).
Bond 20: IF a lock call, a journal call other than a journal read the host makes for a seal call (journal 15), a permission check, an owed call (Term owed call) or a confirm of Key 33 answers no answer (Term no answer) AND the call is made in an app action AND no rule of the needing atom names an answer for the call's no answer THEN the app action that makes the call MUST answer state-unavailable (Execution Contract Read 3).
Bond 21: The app MUST make EVERY owed call and EVERY confirm of Key 33 in the app action in which the owed call's owing call is made AND in the transaction of that app action (Execution Contract Database 1).
Bond 22: IF a need names calls, arms or actions (Term closed list) THEN (a) the app MUST make for the need, other than an outcome need or a seal need, no call the need's calls leave out, AND the host MUST make for a seal need no seal call the need's calls leave out (seal 2), a call a rule obliges excepted, whether or not the need's calls name the call (Key 3, Key 22, Key 33, Follow-up 1) AND (b) the app MUST gate through the need no action the need's actions leave out AND (c) the needing atom, where the need names arms (a lock, a journal, a permission and a seal need name arms, Bond 18; the other needs name none), MUST read an answer the need's arms leave out, a refusal included, a partial failure excepted (Term partial failure), as no answer (Term no answer) AND (d) an outcome need MUST leave no case of a call the need's calls do not name.
Bond 23: An app's page MUST NOT carry a need of a bond kind other than permission, journal and seal (Term app page need).
```

An owed call (Term owed call) and a confirm of Key 33 are the app's own, which no step of the needing atom makes, so no rule of the needing atom names an answer for them and Bond 20 states the app action's answer. A lock, a journal and a permission call are made as the needing atom's rules call for them, so those rules may name another answer first. A seal call is the host's, made at the needing atom's seam (seal 2), and seal 4 states its answer where no rule of the needing atom names one. What else a no answer stops is each kind's own: lock 2 and lock 4 for a lock call, permission 5 for a permission check, journal 14 for the read of the latest checkpoint. A refusal or an answer the need's arms leave out is a no answer too (Bond 22(c)), so Bond 20 states the app action's answer for it as for a timeout, whether a retry would cure it or not.

## Direction

Needs reach down; offers never look up. An offering atom never learns which atom needs it: the only thing that ever pointed backwards was a name, and Bond 6 forbids it. A follow-up stays one-way: its need names the bond kind and never the followed atom, and its edge runs from the following atom to the followed one, as every need's edge runs (Direction 1).

Term layer: of an atom instance in an app (Term atom instance), or of the app's page as its one instance (Term app page need), a whole number: `layer(a) = 0` where `a` has no need of a layered bond kind, and otherwise `layer(a) = (1 + max { layer(b) : a need of a of a layered bond kind is served by an offer of b })`, `a` and `b` atom instances. A layered need that meets no offer is an unmet need (Bond 10): the build fails and no layer is computed. An atom instance sits at its layer by what it needs and never by what it offers.

Term layered bond kind: lock, journal and permission, the middle bond kinds, each one a need on another atom's offer for something the needing atom cannot keep itself. A key is data a record carries and sets no layer, so an atom's key need and key offer never move it; a follow-up is the app's call and sets none either; an outcome shows and its controls call only a read (Outcome 4), and a seal is the host's call at the needing atom's seam (seal 2), so neither sets a layer.

Term admission check: an offering atom's own check of whether a call may happen.

A check whose answer lives inside the offering atom is a rule of its offer (Direction 4), and knowledge it needs from outside the atom is a parameter of the offer, never a need; a check on another atom's action that needs knowledge another atom owns, a policy that changes without a redeploy or a decision another atom makes, is a permission need and crosses the edge.

```
Direction 1: The edges that run from a needing atom instance to EVERY atom instance whose offer serves a need, of any bond kind, of the needing atom instance (Term parent key) MUST form no cycle in an app.
Direction 2: IF the edges of an app form a cycle THEN the app's build MUST fail.
Direction 3: An app's build that does not fail MUST compute the layer of EVERY atom instance and of the app's page from the needs of the layered bond kinds the atom instance or the page has ONLY.
Direction 4: An offering atom MUST state EVERY admission check of the atom as a rule of the atom's offer AND MUST NOT declare an admission check as a need.
```

## Status

`doing` — reopened 2026-12-14 by the unit `bonds: the three churning ideas stated once` (204c87ac), which restated three ideas once and wrote the seal kind. The units and rounds that made the page are in git (`git log -- library/bonds.hist.md`). The last round: Final Critique 52 (2026-12-31), a delta round, frozen at 863b9439, three passes counted (GRID, EOS and Linus, each on claude-sonnet-5-5; the Claude reader is off): foundational count 3, cured: the app decides from the call's inputs and the declared types and caps whether a refusal of a blank or malformed input applies before it makes the first check or confirm, and answers it in not-known's place (Term owed call, Execution Contract Refusal 3), a no answer of a lock call, a time left included, bars a read of the lease as left and a write in that app action and no other, a run Bond 15 names standing in its place (lock 2, lock 4, Term time left), and a journal read the host makes for a seal call is the seal call's no answer, which seal 4 answers (Bond 20, seal 4); refining findings cured in the round: the keys one input carries are checked in code-point order (Term owed call), the host is the caller of a seal call (Term no answer), and Bond 21 reaches the confirm of Key 33; the rest placed no defect in triage.md; a delta round is next.

```
Deleted: guard 6. Bond 20 owns it: a guard call that answers no answer, made in an app action with no rule of the needing atom naming another answer, makes that app action answer state-unavailable.
Deleted: Key 28. Bond 20 owns it: a key check that answers no answer makes the app action whose call writes the key answer state-unavailable; the key check is an owed call, so no rule of the needing atom names another answer.
Deleted: Key 30. Bond 20 owns it: an on end call that answers no answer makes the ending action's app action answer state-unavailable.
Deleted: journal 12. Bond 20 owns it: a journal call that answers no answer, made in an app action with no rule of the needing atom naming another answer, makes that app action answer state-unavailable.
Deleted: permission 9. Bond 20 owns it: a permission check that answers no answer, with no rule of the needing atom naming another answer, makes the app action that asks the check answer state-unavailable.
Deleted: Follow-up 10. Bond 20 owns it: a follow-up call that answers no answer makes the followed action's app action answer state-unavailable.
Deleted: Direction 5. Term layer owns it: a needing atom instance's layer is one above the highest layer of the atom instances that serve it, so every server stands below its needer.
Deleted: Direction 6. Direction 2 owns it: with Term layer, a server never stands at or above its needer, so the build fails only on a cycle.
```

NOTE: End of Bonds.
