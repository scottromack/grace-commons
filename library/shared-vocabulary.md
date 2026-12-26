---
title: Shared vocabulary
nav_order: 2
---

# Shared vocabulary

## What it is

The shared vocabulary: the words two or more atoms use and every surrogate key, declared once and owned by no atom (Scott, 2026-11-23 5:23 PM Central: "I have no problems with some sort of global shared vocabulary"; 5:26 PM: "it is a pattern not a 'page'"). An atom may use a word declared here, as it uses a word the Execution Contract declares. Each declared word's declaration is a name, a type and one line of meaning, in the corpus's own `Term` form, and the gate reads this page as it reads a pattern (`tools/grace/check.py`). It holds the words the Needs and Offers lines of the atoms use as a field's value, every surrogate key ([Bonds](./bonds.md) Key 18), the kind types that say whether an id names an item or a party, so that a general atom's need keys on a kind and not on any value at all (Scott, 2026-12-08 10:16 AM Central), and the record types appended to a journal: each atom's events type, which that atom alone may append (Scott's to-do design, 2026-11-24 2:03 PM Central, "Declarations owed"), and the closing record, which the atom that closes an invocation appends; it holds too the words that say what a read found when it verifies a record against its attestation and its seal (Term verify outcome), the adverbs no rephrase keeps and the predicates that test an input. A word only a contract's rules use is that contract's, stated on [Contracts](./contracts.md), as the pairing datum is. It is not [the glossary](../how/glossary.md), which defines English words for readers.

## Shared vocabulary

```
Shared vocabulary 1: EVERY declared word's declaration MUST carry a name, a type the declaration type names and one line of meaning.
Shared vocabulary 2: A specification MAY use a declared word in a rule or as a field's value ONLY IF the specification's Term cited line names the word under Shared vocabulary.
Shared vocabulary 3: A specification other than this page MUST NOT use a declared word in a meaning of the specification's own.
Deleted: Shared vocabulary 4. Bonds Key 2 and Bonds Key 14 own it: one atom of an app offers a key and mints it, an ambiguous need's bond instance excepted (Bonds Bond 7).
Shared vocabulary 5: A specification MUST NOT declare a name for a nothing-holder.
Shared vocabulary 6: A specification MUST NOT cite a name for a nothing-holder.
```

The admission rule (Shared vocabulary 5 and Shared vocabulary 6; Scott, 2026-12-10 1:39 PM Central: "in Grace the only reasons for a thing to exist are behavior and connection — everything else is evil"): a thing gets a name a specification can cite only for behavior, an atom with its IO (input and output) sockets and the values its actions take and answer, or for connection, a bond kind or a bond instance and the words a typed field takes. It rejects the nothing-holder (Scott, 1:46 PM Central): a grouping, a registry, a category, a status or an index laid over Grace's own parts that adds nothing of its own (Term nothing-holder) gets no name a specification can cite. A value an atom keeps is behavior's, whatever it names, so a category id is no nothing-holder.

Term actors: a specification; a declared word's declaration.

Term records: empty.

Term record verbs: carry, name, use, declare, cite.

Term value sets: declaration type; kind type; verify outcome; credential failure (each declared once, at its own `Term` line below).

Term bounds: empty.

Term cadences: empty.

Term terms: declared word, cited line, nothing-holder, IO socket, declaration type, opaque, duration, adverb, predicate, kind type, item, party, and every word the section titled The words declares.

Term qualifiers: empty.

Term cited: typed field, matches, lock, acquire, journal, stream, need line, offer line, bond instance: Bonds. kind, state projection: Durable Intent. sequence number: Event Log. attestation: Actor Identity. seal: Tamper Evidence.

Term composing patterns: empty.

Term declared word: a word the section titled The words declares; a declaration type is no declared word, and a typed field's value is a declared word or a declaration type (Bonds Term typed field), the word or the type this page declares under that name, never a meaning a specification declares of its own under it.

Term nothing-holder: a thing that holds neither behavior, an atom's with the atom's IO sockets, nor connection, a bond kind's or a bond instance's: a grouping, a registry, a category, a status or an index of atoms, bond kinds, bond instances, rules, pages, apps or findings that states no rule, action, state or field of its own and that no rule of an atom or of Bonds reads.

Term IO socket: a need or an offer an atom states, on its Needs line or its Offers line (Bonds Term need line, Term offer line).

Term cited line: a specification's line `Term cited:`, the line its vocabulary carries for GRACE-lang's category cited (GRACE-lang Term category, Closed vocabulary 2), which lists each word the specification borrows and closes each list with the name of the words' owner and a period, the next list following on the same line, as `Term cited: task id, actor id: Shared vocabulary. pairing datum: Contracts.` does.

Term declaration type: opaque | duration | adverb | predicate | item | party.

Term opaque: a value compared by byte identity and never read for meaning.

Term duration: a length of time.

Term adverb: a manner word, saying how an act is done or how a claim holds, that no rephrase in the grammar's words keeps (GRACE-lang v0.76, the maintainer's ruling of 2026-11-27, 8:06 AM Central).

Term predicate: a word that tests an input of a call and answers whether the test holds, written as a test clause (GRACE-lang Term predicate), as `IF data is omitted OR data is malformed`; its words are malformed and omitted; predicate here names a declaration type of this page's, not GRACE-lang's Term predicate.

Term kind type: item | party — the two declaration types that narrow opaque to whether a value names an item or a party: a word of a kind type is a word of opaque too, compared by byte identity and never read for meaning, so a field that names opaque matches it, and a field that names one kind type matches no word of another (Bonds Term matches; Scott, 2026-12-08 10:16 AM Central: "Give every reference a kind (item, party, etc.)"); a word is of a kind type only where its own line below names that type, and a word whose line names opaque is of no kind type, whatever it names.

Term item: a value naming a thing a person acts on, such as a task.

Term party: a value naming who acts or is told, such as a person.

### The words

An id below whose line says it is minted and never reused is supplied fresh at the minting atom's seam (Bonds Key 15) and never reused by that atom (Bonds Key 16), within one instance of it (Execution Contract Logic confinement 16).

Term sealed: opaque — the tamper evidence a record carries when a seal covers it, so that a change to the record shows when the seal is checked.

Term closing record: opaque — the record type of a record that closes an invocation: an outcome record `<kind>.<outcome>` (Durable Intent Term state projection), a `<kind>.refused`, a `<kind>.abandoned` or a `<kind>.escalated`, where `<kind>` is the act's kind (Durable Intent Term kind); a `<kind>.recovery_intended` is no closing record, and a closing record is of no atom's events type.

Term invocation journal: opaque — the one stream of a journal that holds every record of the act each invocation runs, each invocation's intent and every closing of it, whoever writes them; two invocations of one act share the stream, and the invocation id every record carries (Term invocation id) tells their records apart.

Term invocation id: opaque — injected by the host at the seam (Execution Contract Logic confinement 14) alongside now (Logic confinement 11) at the call that opens an invocation, and never supplied to two invocations of the instance, on any node (Logic confinement 16); every record written for the invocation carries it, a record a later call writes for the invocation among them, that call carrying the id as given and taking none of its own.

Term act key: opaque — the key an app gives an act: the app's own field or tuple, in an encoding that gives two different fields or tuples two different values, by which the atom holding the act tells two invocations of one act from invocations of two acts; the lock key carries it.

Term lock key: opaque — the act's kind (Durable Intent Term kind) and its act key as one key of a lock (Bonds Term lock), in an encoding that gives two different pairs two different values, the same on every node of the instance.

Term lock holder: opaque — the value naming one acquire (Bonds Term acquire) of an act's critical section, so that no two acquires carry one value; which value an acquire carries is the acquiring atom's.

Term actor id: party — the one value naming one actor, a party who acts, minted by the host when the actor is made and never reused, the same in every record that names that actor.

Term task id: item — the one value naming a task, minted when the task is made and never reused.

Term session id: opaque — the one value naming one session, minted by the host when the session opens and never reused; it grants nothing.

Term credential id: opaque — the one value naming one credential, minted by the host when a register or a rotate makes the credential and never reused; it grants nothing.

Term credential failure: opaque — the reason Credential's [Verify] gives for a failed verification, exactly one of two, material-mismatch | no-active-credential: material-mismatch, the presented material did not match the credential's recorded verifier or its check refused the material; no-active-credential, the pair had no effective-active credential to check against, one answer for every cause (Credential Operation 18, Operation 19, Operation 22, Operation 68). Credential's failed-verification answer carries it, and a follow-up of that answer takes it.

Term action scope: opaque — the value naming what a grant covers, matched exactly, in the vocabulary the composing app owns.

Term list id: item — the one value naming a list of tasks, minted when the list is made and never reused.

Term workflow id: opaque — the one value naming one running workflow, minted when the workflow is made and never reused.

Term party id: party — the one value naming one external party, minted when the party is enrolled and never reused.

Term chain id: opaque — the one value naming one custody chain, minted when the chain is originated and never reused.

Term preference id: opaque — the one value naming one preference record, minted when the record is set and never reused.

Term place id: opaque — the one value naming one place where dates are read, minted when the place is opened and never reused.

Term holding id: opaque — the one value naming one person's holding of one role, minted when the role is granted and never reused.

Term comment id: item — the one value naming one comment, minted when the comment is added or replied and never reused.

Term pool id: opaque — the one value naming one bounded pool, minted when the pool is declared and never reused.

Term retention id: opaque — the one value naming one retention of one record under one policy, minted when the record is placed under retention and never reused.

Term subscription id: opaque — the one value naming one standing interest, minted when the subscription is made and never reused.

Term disclosure id: opaque — the one value naming one recorded disclosure, minted when the disclosure is recorded and never reused.

Term owed id: opaque — the one value naming one owed record, minted when the owed record is recorded and never reused.

Term category id: opaque — the one value naming one category of a tree, minted when the category is created and never reused.

Term tag id: opaque — the one value naming one tag, minted when the tag is created and never reused.

Term cart id: opaque — the one value naming one cart, minted when the cart is opened and never reused.

Term shipping zone id: opaque — the one value naming one shipping zone, minted when the zone is made and never reused.

Term shipping option id: opaque — the one value naming one way of shipping, minted when the option is made and never reused.

Term line id: opaque — the one value naming one line on a cart, minted when the line is added and never reused.

Term standing id: opaque — the one value naming one span of a standing condition, minted by the host when the standing record opens and never reused.

Term notification id: opaque — the one value naming one delivery record, minted when the notification is created and never reused.

Term tenure id: opaque — the one value naming one person's time in one role, minted by the host when the tenure begins and never reused.

Term hold id: opaque — the one value naming one legal hold, minted when the legal hold is placed and never reused.

Term waitlist id: opaque — the one value naming one waitlist, minted when the waitlist is started and never reused.

Term spot id: opaque — the one value naming one place on a waitlist, minted when the person joins and never reused.

Term evidence id: opaque — the one value naming one sealed evidence, minted when the record set is sealed and never reused.

Term communication id: opaque — the one value naming one recorded exchange, minted by the host when the communication is recorded and never reused.

Term commitment id: opaque — the one value naming one provisional commitment, minted when the provisional commitment's hold is placed and never reused.

Term series id: opaque — the one value naming one repeat over calendar dates, minted when the series is opened and never reused.

Term capability id: opaque — the one value naming one capability, minted by the host when the capability is allocated and never reused.

Term observation id: opaque — the one value naming one recorded observation, minted when the observation is recorded and never reused.

Term step id: opaque — the one value naming one approval step, minted when the step is submitted and never reused.

Term consent id: opaque — the one value naming one consent record, minted when the consent is granted and never reused.

Term order id: item — the one value naming one medication order, minted when the order is placed, or when an amendment makes it as the successor of another, and never reused.

Term assignment id: opaque — the one value naming one assignment of a unit of work to an actor, minted when the assignment is made and never reused.

Term grant id: opaque — the one value naming one grant of an action scope to a subject, minted when the grant is recorded and never reused; the handle a revoke takes.

Term event id: opaque — the one value naming one event of an event log, minted when the event is appended and never reused, one event in the log's whole instance whatever its stream; it carries no order, the event's sequence number does.

Term attestation id: opaque — the one value naming one attestation binding an action to the actor who authorized it, minted when the attestation is recorded and never reused.

Term invitation id: opaque — the one value naming one invitation, minted by the host when the invitation is initiated and never reused.

Term delegation id: opaque — the one value naming one delegation, minted by the host when the delegation is granted and never reused; it grants nothing.

Term client id: opaque — the one value naming one registered client, allocated by the host when the client registers and never reused; it grants nothing.

Term quorum id: opaque — the one value naming one quorum, minted by the host when the quorum is opened and never reused.

Term saga id: opaque — the one value naming one saga, minted by the host when the saga is begun and never reused.

Term memo id: opaque — the one value naming one memo, minted by the host when the memo is recorded and never reused.

Term delivery id: opaque — the one value naming one delivery, minted by the host when the delivery is enqueued and never reused; the same on every attempt of the delivery.

Term product id: item — the one value naming a product a shop sells, minted by the host when the product is added and never reused.

Term variant id: item — the one value naming one variant of a product, the version a person buys, minted by the host when the variant is added and never reused.

Term event type id: opaque — the one value naming one event type, allocated by the host when the event type is made and never reused.

Term span id: opaque — the one value naming one span of a subject's taken time, minted by the host when the span is taken and never reused.

Term task events: opaque — the record type of the journal records Task's admitted actions append; plain, carrying no seal.

Term assignment events: opaque — the record type of the journal records Assignment's admitted actions append; plain, carrying no seal.

Term invitation events: opaque — the record type of the journal records Invitation's admitted actions append; plain, carrying no seal.

Term workflow events: opaque — the record type of the journal records State Machine's admitted actions append; plain, carrying no seal.

Term party events: opaque — the record type of the journal records Party Identity's admitted actions append; plain, carrying no seal.

Term commitment events: opaque — the record type of the journal records Provisional Commitment's admitted actions append; plain, carrying no seal.

Term order events: opaque — the record type of the journal records Medication Order's admitted actions append; plain, carrying no seal.

Term pool events: opaque — the record type of the journal records Capacity Constraint Enforcement's admitted actions append; plain, carrying no seal.

Term transitively: adverb — through every link of a chain in turn, so that what a link reaches through the links after it counts as reached.

Term directly: adverb — by the actor's own act, with no pattern, call or record between the actor and what the act touches.

Term separately: adverb — once for each of the things named, no act serving two of them.

Term independently: adverb — with no value, record or act of one taken from or shared with another.

Term provably: adverb — in a way an auditor can check from the records alone, with no word of the actor's.

Term idempotency key: opaque — the value a caller sends with a request so that a repeat of the request carrying the same value is answered as the first was and never acted on twice: Duplicate Prevention answers seen for the repeat while its identity is under guard (Duplicate Prevention Operation 6), and the containing pattern answers the repeat as the first was, returning the first outcome without calling the atom again (Execution Contract, the section titled Mapping an atom's answers), the outcome Idempotency Result Memo keeps for the key (Idempotency Result Memo Operation 3, Operation 10).

Term malformed: predicate — of an input a call carries, malformed as the Execution Contract judges an input: holding a value of a type other than the one its specification declares for it (Execution Contract Input 1, Input 3), over a cap (Input 2), or as another rule of the Execution Contract calls malformed, as Query 5 and Logic confinement 23 do; a blank input a call of a writing action carries is not malformed (Input 1).

Term verify outcome: opaque — the outcome of a read that verifies one record against its attestation and its seal, exactly one of three, verified | failed-verification | unverifiable: verified, nothing found wrong; failed-verification, carrying unsealed, purged, attestation-not-known, seal-not-known, a reason the attestation's own verify answers other than registry-unavailable, prefixed `attestation-`, or a reason the seal's own verify answers other than mechanism-verification-unavailable, prefixed `seal-`, attestation-mechanism-unavailable and seal-mechanism-verification-failure among them; or unverifiable, carrying attestation-registry-unavailable, seal-mechanism-verification-unavailable or partially-purged-coverage and no other reason; each may carry the compensation-window qualifier beside it; verified and failed-verification are no declared words, since each atom's own verify answers them in a meaning of that atom's own (Shared vocabulary 3).

Term unverifiable: opaque — the unverifiable arm of the verify outcome, carrying one of the three reasons Term verify outcome names under it; nothing is known to be wrong with the record, and a later verification may answer otherwise.

Term compensation-window: opaque — a qualifier beside a verify outcome, on a separate channel, never folded into the reason and never an outcome of its own, with no content of its own; a verify outcome carries it where, and only where, the verifying read's first read of the retention found no retention record over a record that stands in its log with its content readable, whatever outcome the read then lands.

Term omitted: predicate — of an input of a call, required or optional, absent from the call or left blank by it, which a rule writes as `the input is omitted` (Term predicate) and tests as `the input EQUALS blank` (GRACE-lang Earned vocabulary 7, Earned vocabulary 22).

## Status

`done — 2026-12-14` — written by the unit `bonds: the fifty` (2026-11-23); passed Scott's design review with the bond shape (2026-11-23 6:39 and 6:40 PM Central). Final Critique 1 (2026-11-24), a full round of three readers in a scratch slot, frozen at ca124ecf, under the unit `pressure test: bonds, contracts, declarations, glue`: three foundational cured (Declaration 1 binds a word's declaration, Declaration 2 and 3 bind every specification, the critical section key's encoding keeps two pairs apart), one held for Scott (the meanings use words the page does not declare). The unit `bonds: the fixes` (2026-11-25, ruled by Scott 10:48 AM Central) declared `closing record` and `invocation journal`, which three atoms' need lines use. The unit `bonds: every atom mints its id` (2026-11-25, ruled by Scott 3:22 PM Central) made the page hold every id an atom mints (Bonds Key 18); the scope line owes a delta round. The unit `composition: Login dissolved, the first dissolve` (2026-11-28) declared credential id, the key Credential offers and Session pairs on, and action scope, the value Invitation's accept carries and Permissions' grant takes, so the two follow-up bonds of the to-do app meet only their own offers. The unit `vocabulary: every reference gets a kind — item and party` (2026-12-08, ruled by Scott 10:16 AM Central: "YES ... Give every reference a kind (item, party, etc.)", option 2 of the bonds-derived report) turned the page's direction: it declared the kind types item and party, each narrowing opaque, and gave the task id, the comment id and the order id the kind item and the actor id and the party id the kind party, so that Ordering's, Due Date's and Favorite's item needs and Notification's recipient need key on a kind and meet the one offer of that kind in an app that holds one; the general atoms keep their reuse, a need keyed on opaque still meets every id, and where an app holds two things of one kind the choice stays the app's, written as a bond instance (Bonds Bond 4). The other ids carry no kind, none fitting item or party as the page defines them. The list id took the kind item in the unit `app: lists keep the person's order, a new list at the bottom` (2026-12-08, on Scott's ruling A of 3:48 PM Central): a person's lists stand in an order as items, and Ordering names its sequence by its own sequence key, so its two needs no longer rest on list id carrying no kind. Final Critique 2 (2026-12-08), a delta round of three readers, frozen at 7cf5be21: seven foundational cured (a declared word is a word the section titled The words declares, so Shared vocabulary 1 to 3 bind those words and no declaration type; Shared vocabulary 2 names where a word is used; Shared vocabulary 3 binds every specification but this page; the key-offer rule retired, Bonds Key 2 and Key 14 holding its obligation with the bond-instance exception it lacked; malformed is the Execution Contract's; the critical section key carries the act key; act key and critical section holder trimmed to what is true across atoms, as Scott ruled 2026-11-24 7:10 AM Central), the page `doing` and its next round a delta round. Final Critique 3 (2026-12-08), a delta round of three readers, frozen at 5a9fa173: one foundational cured (omitted read two ways for a required input left blank, so Event Log's append could refuse a blank data or record it; omitted now reaches a required input and an optional one alike), with refining cures (the cited line declared; a typed field's value named as Bonds names it; the id line reaches the ids whose lines say they are minted, and the actor, hold, commitment and order ids say when each is minted; act key trimmed to what is true across atoms; the journal record types' appenders named), the page `doing` and its next round a delta round. Final Critique 4 (2026-12-08), a delta round of three readers, frozen at 503df16c: one foundational cured (a declaration type stood under neither Shared vocabulary 2 nor 3, so a specification that declares its own party or item and types a field with it left the field read two ways, as this page's kind type or as the specification's own word; a typed field's value is now the word or the type this page declares under that name, whatever a specification declares of its own), with refining cures (the cited line's run form shown with two owners; a word is of a kind type only where its own line names that type; a closing record is of no atom's events type, and a recovery_intended record is no closing record; act key no longer says adopter-typed), the page `doing` and its next round a full round, the third delta round running to count a foundational finding. Final Critique 5 (2026-12-09), a full round of three readers, frozen at eadae716: one foundational cured (the page's three rules carried record verbs the page never declared, against GRACE-lang Closed vocabulary 6 and 8, which the gate does not check on a page with no record-verbs line; the page now declares its own closed vocabulary in GRACE-lang's form, and Shared vocabulary 3 says `use` where it said `give`, which Closed vocabulary 35 reads as setting a field), with refining cures (the invocation id injected by the host at the call that opens an invocation, never supplied to two invocations (Execution Contract Logic confinement 16), and carried as given by every later call that writes for it; the act key's field or tuple in an encoding that keeps two apart; the predicate's form shown in a condition; the guard and the take cited to Bonds; the adopter named as the host and the app), the page `doing` and its next round a delta round. Final Critique 6 (2026-12-09), a delta round of three readers, frozen at 3bd47a76: one foundational cured, found by two readers (the invocation journal's stream was unpinned, one stream per invocation or per act or one for the instance; it is the one stream the closing atoms name, holding every act's records, two invocations of one act sharing it and the invocation id each record carries telling them apart), with refining cures (`name` declared among the record verbs; the omitted word written `the input is omitted` and tested as `the input EQUALS blank`; a typed field's value never a meaning a specification declares of its own; journal and stream cited to Bonds; the predicate word kind told from GRACE-lang's Term predicate), the page `doing` and its next round a delta round. Final Critique 7 (2026-12-09), a delta round of three readers, frozen at 69e79218: foundational count 0 after the blind second triage, clean, with two refining cures (the predicate word kind said not to be GRACE-lang's Term predicate, whose clause the line had claimed to name; sequence number cited to Event Log), the page `done`. The unit `audit trail: the residue` (2026-12-09, on Scott's answers of 1:39 PM Central) declared verify outcome, unverifiable and compensation-window, the words a read answers that verifies one record against its attestation and its seal, moved here from Audit Trail so that Audit Trail as an app, Chain of Custody and Immutable Ledger cite one owner; verified, failed-verification and purged stay undeclared, since Credential, Actor Identity, Tamper Evidence and Retention Window answer them in meanings of their own (Shared vocabulary 3). Final Critique 8 (2026-12-10), a delta round of three readers, frozen at ab272f08: one foundational cured (the unit `audit trail: the residue` dropped Audit Trail's exception when it moved the words here, so attestation-registry-unavailable and seal-mechanism-verification-unavailable read as both failed-verification and unverifiable, and the other two could-not-check reasons read either way; the failed arm now excepts the two the unverifiable arm names, places attestation-mechanism-unavailable and seal-mechanism-verification-failure under failed-verification as Audit Trail's verify record steps 3.2 and 5.2 land them, and the unverifiable arm is closed at three reasons), with refining cures (the three verify outcomes written as a value set, Closed vocabulary 13; the compensation-window qualifier said to carry no value of its own; the declaration type predicate told apart from GRACE-lang's Term predicate, a condition's clause), the page `doing` and its next round a delta round. The unit `shared vocabulary: the admission rule` (2026-12-10, Scott's 1:39 and 1:45 PM Central rulings, the word nothing-holder his of 1:46 PM) wrote Shared vocabulary 5 and 6 and Term nothing-holder and IO socket; its delta round is owed. Final Critique 9 (2026-12-10), a delta round of three readers, frozen at a829d5c3: one foundational cured, found by all three (Term nothing-holder gave no decidable class, since an id, a record or an answer holds neither behavior nor connection by itself, so the page's own words read as refused; the five shapes are now said to be of atoms, bond kinds, bond instances, rules, pages, apps or findings, stating nothing of their own and read by no rule of an atom or of Bonds, and Shared vocabulary 6 refuses a name for one, as Shared vocabulary 5 does), with refining cures (verify outcome called the outcome of the read, verified and failed-verification said to be no declared words, and verify outcome listed as a value set; compensation-window said to have no content of its own and to be carried where the verifying read found the record unretained; the predicate declaration type no longer restating GRACE-lang's Term predicate; need line, offer line and bond instance cited to Bonds; IO glossed; What it is naming the verify words), the page `doing` and its next round a delta round. Final Critique 10 (2026-12-11), a delta round of three readers, frozen at eebe1091: two foundational cured, both in the one line of the compensation-window qualifier (it was said where the qualifier is carried and not that it is carried nowhere else, so a retained record's outcome could carry it; and "standing in its log" with no retention "yet" named neither which read of the retention decides nor whether unreadable content counts; it is now carried where, and only where, the first read of the retention found no retention record over a record that stands in its log with its content readable), the page `doing` and its next round a full round, the third delta round running to count a foundational finding. Final Critique 11 (2026-12-11), a full round of three readers, frozen at f333f9da: one foundational, placed by the blind second triage, its cure held for GRACE-lang (the clauses `is malformed` and `is omitted` that Term predicate writes are a form GRACE-lang's Term predicate, reserved grammar verbs and Earned vocabulary 7 do not admit), with two refining cures (the opening sentence names the minted ids beside the shared words; attestation cited to Actor Identity), the page `doing` and its next round a delta round. Final Critique 12 (2026-12-11), a delta round of three readers, frozen at ee186847: no foundational finding (the four EOS rated foundational were placed refining or refuted; the blind second triage's placements stand in the round's triage), with three refining cures (the opening sentence and the sentence naming what the page holds say every minted id, as Bonds Key 18 does, since the host mints eight of them; Term predicate cites GRACE-lang's Term predicate for the test clause's copulas and no longer restates `is` alone; seal cited to Tamper Evidence, whose Seal and Verify the verify outcome's seal reasons come from, as attestation is cited to Actor Identity), the page `doing` and its next round a delta round. Final Critique 13 (2026-12-14), a delta round of three readers, frozen at 840273d8: no foundational finding (Linus's one, that Term idempotency key's answered-as-the-first-was and Duplicate Prevention's seen answered one retry two ways, was placed refining by both triages: the sentence's own main clause fixes the answer, and Duplicate Prevention leaves what seen means to the containing pattern), with one refining cure (the line gives each half its owner: Duplicate Prevention answers seen while the identity is under guard, Duplicate Prevention Operation 6, and the containing pattern answers the repeat as the first was, as the Execution Contract's Mapping an atom's answers has it), the page `done`.

retired labels: Declaration 1 to Declaration 4, retired 2026-11-30 for Shared vocabulary 1 to Shared vocabulary 4 when the page took its name (Scott, 2026-11-28 10:50 AM Central: "Declaration to 'Shared vocabulary'"); Shared vocabulary 4, retired 2026-12-08 at Final Critique 2: Bonds Key 2 and Key 14 hold its obligation, with the bond-instance exception (Bonds Bond 7) it lacked.

NOTE: End of Shared vocabulary.
