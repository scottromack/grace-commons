---
title: Shared vocabulary
nav_order: 2
---

# Shared vocabulary

## What it is

The shared vocabulary: the words two or more atoms use, declared once and owned by no atom (Scott, 2026-11-23 5:23 PM Central: "I have no problems with some sort of global shared vocabulary"; 5:26 PM: "it is a pattern not a 'page'"). An atom may use a word declared here, as it uses a word the Execution Contract declares; it may not use another atom's term. Each declaration is a name, a type and one line of meaning, in the corpus's own `Term` form, and the gate reads this page as it reads a pattern (`tools/grace/check.py`). It holds the words the Needs and Offers lines of the atoms use as a field's value, every id an atom mints ([Bonds](./bonds.md) Key 18), the kind types that say what kind of record an id names, so that a general atom's need keys on a kind and not on any value at all (Scott, 2026-12-08 10:16 AM Central), and the record types an atom appends to a journal, which one atom alone may append (Scott's to-do design, 2026-11-24 2:03 PM Central, "Declarations owed"). A word only a contract's rules use is that contract's, stated on [Contracts](./contracts.md), as the pairing datum is. It is not [the glossary](../how/glossary.md), which defines English words for readers.

## Shared vocabulary

```
Shared vocabulary 1: EVERY declaration of a word MUST carry a name, a type and one line of meaning.
Shared vocabulary 2: A specification MAY use a declared word ONLY IF the specification's Term cited line names the word under Shared vocabulary.
Shared vocabulary 3: A specification MUST NOT declare a word this page declares.
Shared vocabulary 4: A declared word that a key offer names as the offer's key MUST name ONE key in an app AND ONE atom of the app MUST mint the key (Bonds Key 2).
```

Term declaration type: opaque | duration | adverb | predicate | item | party.

Term opaque: a value compared by byte identity and never read for meaning.

Term duration: a length of time.

Term adverb: a manner word, saying how an act is done or how a claim holds, that no rephrase in the grammar's words keeps (GRACE-lang v0.76, the maintainer's ruling of 2026-11-27, 8:06 AM Central).

Term predicate: a word that tests an input of a call and answers whether the test holds, read as a condition's clause (GRACE-lang Earned vocabulary 23); its words are malformed and omitted.

Term kind type: item | party — a declaration type that narrows opaque to the kind of record a value names: a word of a kind type is a word of opaque too, compared by byte identity and never read for meaning, so a field that names opaque matches it, and a field that names one kind type matches no word of another (Bonds Term matches; Scott, 2026-12-08 10:16 AM Central: "Give every reference a kind (item, party, etc.)").

Term item: a value naming a thing a person acts on, such as a task.

Term party: a value naming who acts or is told, such as a person.

### The words

Term sealed: opaque — the tamper evidence a record carries when a seal covers it, so that a change to the record shows when the seal is checked.

Term closing record: opaque — the record type of a record that closes an invocation: an outcome record, a `<kind>.refused`, a `<kind>.abandoned` or a `<kind>.escalated`; a `<kind>.recovery_intended` is none.

Term invocation journal: opaque — the stream of a journal that holds every record of an invocation's act, its intent and every closing of it, whoever writes them.

Term invocation id: opaque — injected at the adopter's seam alongside now, fresh per invocation, unique across every node of the instance for the journal's lifetime; every record written for the invocation carries it.

Term act key: opaque — the key an adopter gives an act, adopter-typed: the field or tuple under which two invocations are one act attempted twice where repeatable is no, and two acts where repeatable is yes; the critical section is keyed by it, the pre-check reads by it, and a finding names it.

Term critical section key: opaque — the act's kind and its act key as one key of a guard, in an encoding that gives two different pairs two different values, the same on every node of the instance.

Term critical section holder: opaque — the value naming one take of an act's critical section, so that no two takes carry one value: the invocation id for an invocation, the run id together with the examined intent's invocation id for a sweep run's take, and the operator run id for an operator's closing.

Term actor id: party — the one value naming a party who acts, the same in every record that names that party.

Term task id: item — the one value naming a task, minted when the task is made and never reused.

Term session id: opaque — the one value naming one session, minted by the host when the session opens; it grants nothing.

Term credential id: opaque — the one value naming one credential, minted by the host when a register or a rotate makes the credential and never reused; it grants nothing.

Term action scope: opaque — the value naming what a grant covers, matched exactly, in the vocabulary the composing app owns.

Term list id: opaque — the one value naming a list of tasks, minted when the list is made and never reused.

Term workflow id: opaque — the one value naming one running workflow, minted when the workflow is made and never reused.

Term party id: party — the one value naming one external party, minted when the party is enrolled and never reused.

Term chain id: opaque — the one value naming one custody chain, minted when the chain is originated and never reused.

Term preference id: opaque — the one value naming one preference record, minted when the record is set and never reused in one database instance.

Term place id: opaque — the one value naming one place where dates are read, minted when the place is opened and never reused.

Term holding id: opaque — the one value naming one person's holding of one role, minted when the role is granted and never reused.

Term comment id: item — the one value naming one comment, minted when the comment is added or replied and never reused.

Term pool id: opaque — the one value naming one bounded pool, minted when the pool is declared and never reused.

Term retention id: opaque — the one value naming one retention of one record under one policy, minted when the record is placed under retention and never reused.

Term subscription id: opaque — the one value naming one standing interest, minted when the subscription is made and never reused.

Term disclosure id: opaque — the one value naming one recorded disclosure, minted when the disclosure is recorded and never reused.

Term category id: opaque — the one value naming one category of a tree, minted when the category is created and never reused.

Term cart id: opaque — the one value naming one cart, minted when the cart is opened and never reused.

Term line id: opaque — the one value naming one line on a cart, minted when the line is added and never reused.

Term standing id: opaque — the one value naming one span of a standing condition, minted by the host when the standing record opens and never reused.

Term notification id: opaque — the one value naming one delivery record, minted when the notification is created and never reused.

Term tenure id: opaque — the one value naming one person's time in one role, minted by the host when the tenure begins and never reused.

Term hold id: opaque — the one value naming one legal hold, minted when the hold is placed and never reused.

Term waitlist id: opaque — the one value naming one waitlist, minted when the waitlist is started and never reused.

Term spot id: opaque — the one value naming one place on a waitlist, minted when the person joins and never reused.

Term evidence id: opaque — the one value naming one sealed evidence, minted when the record set is sealed and never reused.

Term communication id: opaque — the one value naming one recorded exchange, minted by the host when the communication is recorded and never reused.

Term commitment id: opaque — the one value naming one provisional commitment, minted when the hold is placed and never reused in one database instance.

Term series id: opaque — the one value naming one repeat over calendar dates, minted when the series is opened and never reused.

Term capability id: opaque — the one value naming one capability, minted by the host when the capability is allocated and never reused.

Term observation id: opaque — the one value naming one recorded observation, minted when the observation is recorded and never reused in one database instance.

Term step id: opaque — the one value naming one approval step, minted when the step is submitted and never reused in one database instance.

Term consent id: opaque — the one value naming one consent record, minted when the consent is granted and never reused in one database instance.

Term order id: item — the one value naming one medication order, minted when the order is placed or amended and never reused.

Term assignment id: opaque — the one value naming one assignment of a unit of work to an actor, minted when the assignment is made and never reused.

Term grant id: opaque — the one value naming one grant of an action scope to a subject, minted when the grant is recorded and never reused; the handle a revoke takes.

Term event id: opaque — the one value naming one event of an event log, minted when the event is appended and never reused, one event in the log's whole instance whatever its stream; it carries no order, the event's sequence number does.

Term attestation id: opaque — the one value naming one attestation binding an action to the actor who authorized it, minted when the attestation is recorded and never reused.

Term invitation id: opaque — the one value naming one invitation, minted by the host when the invitation is initiated and never reused.

Term task events: opaque — the record type of the journal records a to-do app appends for a task's actions; plain, carrying no seal.

Term assignment events: opaque — the record type of the journal records a to-do app appends for an assignment's actions; plain, carrying no seal.

Term invitation events: opaque — the record type of the journal records a to-do app appends for an invitation's actions; plain, carrying no seal.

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

Term idempotency key: opaque — the value a caller sends with a request so that a repeat of the request carrying the same value is answered as the first was and never acted on twice.

Term malformed: predicate — of an input a call carries, holding a value of a type other than the one its specification declares for it, or no string where it declares none (Execution Contract Input 1, Input 3); a blank input is not malformed.

Term omitted: predicate — of an input of a call, absent from the call; an optional input the call leaves blank reads as omitted (GRACE-lang Earned vocabulary 22).

## Status

`todo` — written by the unit `bonds: the fifty` (2026-11-23); passed Scott's design review with the bond shape (2026-11-23 6:39 and 6:40 PM Central). Final Critique 1 (2026-11-24), a full round of three readers in a scratch slot, frozen at ca124ecf, under the unit `pressure test: bonds, contracts, declarations, glue`: three foundational cured (Declaration 1 binds a word's declaration, Declaration 2 and 3 bind every specification, the critical section key's encoding keeps two pairs apart), one held for Scott (the meanings use words the page does not declare). The unit `bonds: the fixes` (2026-11-25, ruled by Scott 10:48 AM Central) declared `closing record` and `invocation journal`, which three atoms' need lines use. The unit `bonds: every atom mints its id` (2026-11-25, ruled by Scott 3:22 PM Central) made the page hold every id an atom mints (Bonds Key 18); the scope line owes a delta round. The unit `composition: Login dissolved, the first dissolve` (2026-11-28) declared credential id, the key Credential offers and Session pairs on, and action scope, the value Invitation's accept carries and Permissions' grant takes, so the two follow-up bonds of the to-do app meet only their own offers. The unit `vocabulary: every reference gets a kind — item and party` (2026-12-08, ruled by Scott 10:16 AM Central: "YES ... Give every reference a kind (item, party, etc.)", option 2 of the bonds-derived report) turned the page's direction: it declared the kind types item and party, each narrowing opaque, and gave the task id, the comment id and the order id the kind item and the actor id and the party id the kind party, so that Ordering's, Due Date's and Favorite's item needs and Notification's recipient need key on a kind and meet the one offer of that kind in an app that holds one; the general atoms keep their reuse, a need keyed on opaque still meets every id, and where an app holds two things of one kind the choice stays the app's, written as a bond instance (Bonds Bond 4). The other ids carry no kind, none fitting item or party as the page defines them; the list id among them names where items stand and is no item, as Ordering's two needs keep a list and its items apart.

retired labels: Declaration 1 to Declaration 4, retired 2026-11-30 for Shared vocabulary 1 to Shared vocabulary 4 when the page took its name (Scott, 2026-11-28 10:50 AM Central: "Declaration to 'Shared vocabulary'").

NOTE: End of Shared vocabulary.
