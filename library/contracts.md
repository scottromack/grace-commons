---
title: Contracts
nav_order: 5
---

# Contracts

## What it is

An outside-world contract is what an app asks of a system that is not Grace's: a database, a service, a device. It is stated once, here, and tested at the edge, where the outside system connects: what Grace does not prove inside itself is named here and shown there from the outside system's own declaration, and no call is sent to the outside system and no answer of it is trusted before it is shown (Contract 2). An atom states a contract need the way it states a bond need ([Bonds](./bonds.md)), by the contract's name and the words of [the shared vocabulary](./shared-vocabulary.md), and never names the outside system. No atom offers a contract. A Grace pattern an app composes is no outside system, and nor is the database the Execution Contract's Database rules already hold: neither is a contract.

## The contract line

Term contract need line: a `Term contract need <contract>:` declaration on an atom, under the atom's Needs, one for each contract the atom needs: each contract field as the field's name and the field's value, the fields separated by semicolons.

Term contract need: what an atom asks of an outside system, as the atom's contract need line states it.

Term contract fields: asks, what the atom asks of the outside system; answers, the answers the contract states, and the atom reads no other; bound, the bound the outside system must answer within, a bound the atom declares.

Term edge test: what a connection shows of the outside system before an app calls the outside system or trusts an answer of it: every edge rule of the contract, in the way the contract states; it has passed only while the outside system's declaration it was shown from stands, and a changed declaration takes a new edge test, which has not passed until it is shown.

Term edge rule: a rule under a contract's own heading whose subject is neither the app nor the connection.

Term app: the app that composes the atoms whose contract needs name the contract, and that binds the contract's outside system.

Term connection: the link over which an app reaches the outside system that keeps a contract; the edge test runs on it.

Term unanswered: an answer of an outside system, other than an answer the connection reads to run the edge test, that does not arrive within the bound the contract need declares, counted from the instant the connection sent the call, that is none of the arms or answers the outside system states, or that comes over a connection whose edge test has not passed.

```
Contract 1: A contract MUST NOT name the outside system that keeps the contract.
Contract 2: An app MUST NOT call an outside system AND MUST NOT trust an answer of an outside system BEFORE the contract's edge test has passed on the connection.
Deleted: Contract 3. No contract lists a variant, and an outside system that fails the contract's edge test is Contract 2's.
Contract 4: An app MUST NOT rely on a need no contract states BEFORE the need is recorded as a finding against the app's page or as evidence for the contract's next revision.
Contract 5: The contract a contract need names MUST state what the need asks AND EVERY answer the need names (Contract 6).
Contract 6: A contract need MAY name an answer ONLY IF the contract states the answer.
Contract 7: A contract need MUST name EVERY answer the contract states.
Contract 8: A connection MAY send a call to an outside system ONLY IF the declaration the connection reads from the outside system when the call is due EQUALS the declaration the contract's edge test was shown from.
```

## Commit

Term commit contract: the call that makes an act in a database that is not Grace's, under an act key and the pairing datum, the call stating whether the act key is in the one-act keys, answering on arms the database states.

Term commit arms: the answers the database declares for the commit, each in one of three: pre-commit, where the database declares that the call made no act; committed, where the database declares that the call made exactly one act; unknown, every other.

Term under the act key: of a record, that the record carries the act key; of an act, that the record the commit made for the act does.

Term one-act keys: the act keys under which two invocations are one act attempted twice, as the app binds them (Shared vocabulary Term act key); under every other act key two invocations are two acts, which the database holds side by side.

```
Commit 1: IF the commit's answer is not unanswered THEN the app MUST transcribe the arm the commit answers on as EXACTLY ONE OF pre-commit, committed, unknown, as the database states the arm.
Commit 2: An app MUST NOT write to the records the commit makes.
Deleted: Commit 3. Commit 12 has the record carry the app's key whatever key the database mints, and a database that fails the edge test is Contract 2's.
Deleted: Commit 3a. It left with Commit 3.
Deleted: Commit 3b. It left with Commit 3.
Deleted: Commit 3c. It left with Commit 3.
Deleted: Commit 3d. It left with Commit 3.
Deleted: Commit 3e. It left with Commit 3.
Commit 4: IF the commit's answer is unanswered THEN the app MUST transcribe the commit as unknown.
Commit 5: IF the act key IS IN the one-act keys AND the database holds an act under the act key THEN the commit MUST answer on a pre-commit arm.
Commit 6: IF the pairing datum DOES NOT EQUAL none THEN the commit MUST record the pairing datum on the record the commit makes.
Commit 7: IF the act key IS IN the one-act keys THEN the commit MUST NOT make a second act under the act key.
Deleted: Commit 8. No outside system read for it promises an instant after which a call makes no act; Commit 13 and Commit 15 own the repeat such an act would double.
Deleted: Commit 9. It carried the limit of Commit 8.
Commit 10: IF the commit answers on a pre-commit arm THEN the commit MUST NOT make an act AND MUST NOT make a record under the act key.
Commit 11: IF the commit answers on a committed arm THEN the commit MUST make EXACTLY ONE act.
Commit 12: The commit MUST record the act key on the record the commit makes.
Commit 13: IF a call of the commit for the invocation is an unknown call AND the act key IS NOT IN the one-act keys THEN the app MUST NOT call the commit again for the invocation.
Commit 14: A connection MUST show EVERY edge rule of the commit from the database's own declaration.
Commit 15: A connection MUST NOT send a call of the commit to the database a second time for one call the app makes.
Commit 16: An app MUST state in EVERY call of the commit whether the act key IS IN the one-act keys, as the app binds the act key.
Deleted: Commit edge 1. Term commit arms puts each arm in one of three.
Deleted: Commit edge 2. Commit 10 owns it, shown by Commit 14.
Deleted: Commit edge 3. Commit 11 and Act probe 11 own it.
Deleted: Commit edge 4. Commit 5 owns it, shown by Commit 14.
Deleted: Commit edge 5. Commit 7 owns it, shown by Commit 14.
Deleted: Commit edge 6. It showed the limit of Commit 8.
Deleted: Commit edge 7. Commit 11 owns it, shown by Commit 14.
```

WHY: a repeat under a one-act key is refused with pre-commit and made no act, and the act that stands is the first call's, found by the first call's pairing datum, because each invocation carries a datum of its own (Execution Contract Logic confinement 16) and the read of a repeat's datum finds the record of no act of the repeat.

## Act probe

Term act probe contract: a read of the database the act was made in, keyed by act key and the pairing datum, that answers EXACTLY ONE OF committed (with the matching record as the act's outcome), not-committed, undecidable (with the matching records, first to last in an order the database states), unavailable.

Term pairing datum: the value an app binds beside the act key so that the act probe tells one invocation's act from another's: an id the host allocates for the invocation (Execution Contract Logic confinement 16), or none.

Term matching record: a record under the act key that carries the pairing datum, or, where the pairing datum EQUALS none, any record under the act key.

Term answered read: a run of the act probe's read in which the database returns the records the read matches and the return is not unanswered.

Term unknown call: a call of the commit for an invocation whose answer is unanswered or is on an unknown arm.
Term not-committed: the act probe's answer that no matching record stood when the read ran; a commit call that is still unanswered, or that answered on an unknown arm, may make its act after the read (Commit 13).

```
Deleted: Act probe 1. Execution Contract Logic confinement 16 owns it: the pairing datum is an id the host supplies to one call.
Deleted: Act probe 2. Execution Contract Logic confinement 16 binds the app with or without a declaration.
Act probe 3: WHEN the pairing datum EQUALS none:
    Act probe 3a: The act probe MUST NOT answer committed.
Act probe 4: IF the act probe's read is an answered read AND the pairing datum EQUALS none AND a matching record EXISTS THEN the act probe MUST answer undecidable.
Act probe 5: IF the act probe's read is not an answered read THEN the connection MUST answer unavailable.
Act probe 6: IF the act probe's read is an answered read AND more than one matching record EXISTS THEN the act probe MUST answer undecidable.
Act probe 7: IF the act probe's read is an answered read AND the pairing datum DOES NOT EQUAL none AND EXACTLY ONE matching record EXISTS THEN the act probe MUST answer committed.
Act probe 8: IF the act probe's read is an answered read AND no matching record EXISTS THEN the act probe MUST answer not-committed.
Deleted: Act probe 9. No app declares the act probe undecidable, since Commit 12 has every record carry the app's key.
Deleted: Act probe 10. Execution Contract Logic confinement 16 owns it, for a value from any source.
Act probe 11: IF the database answered a commit on a committed arm AND the instant the connection sent the act probe's read DOES NOT PRECEDE the instant the connection received the answer AND the act probe's read is an answered read AND the act probe's read is keyed by the commit's act key and pairing datum THEN the act probe's read MUST find the record the commit made.
Act probe 12: A connection MUST show EVERY edge rule of the act probe from the database's own declaration.
Act probe 13: An app MUST bind the act probe contract to the database the commit makes the act in.
Deleted: Act probe edge 1. Term act probe contract owns it: the read is of the database the act was made in.
Deleted: Act probe edge 2. Act probe 5 owns it, and the connection answers it.
Deleted: Act probe edge 3. Act probe 11 owns it, shown by Act probe 12.
Deleted: Act probe edge 4. Act probe 4 and Act probe 6 own it, shown by Act probe 12.
Deleted: Act probe edge 5. Term act probe contract owns the order.
Deleted: Act probe edge 6. It showed Act probe 9.
```

## Status

`doing` — written by the unit `contracts: the outside world` (2026-11-24); passed its design review (2026-11-23). Final Critique 1 (2026-11-24), a full round of three readers in a scratch slot, frozen at ca124ecf, under the unit `pressure test: bonds, contracts, declarations, glue`: five foundational cured (the words the rules use declared, the act probe's four answers and undecidable with no pairing datum, an unanswered call landed, the edge tests made two-sided, a contract need met by the contract it names). Final Critique 2 (2026-12-30), a full round of three readers on claude-reader, frozen at 82fe0bc8: nine foundational cured (the act probe answered committed and not-committed by no rule, and the commit carried no pairing datum; the act probe's undecidable, unavailable and refused-read answers overlapped and counted records of the whole database; Commit 3b and 3c could not both be obeyed and the edge tests could not pass under 3c; Commit 1 and Commit 4 disagreed on a late committed arm; Contract 3 read as an obligation to declare every variant; a one-act key held under two commits at once; a commit that lands past its bound; Commit edge 2 against a held record; the edge test's own reads counted as unanswered), with the refining findings cured beside them; the next round is a delta round. Final Critique 3 (2026-12-30), a delta round of three readers on claude-reader, frozen at 991578af (diff base 82fe0bc8): foundational cured (a probe the app declared undecidable answered by no rule; the act probe's answered rules lacked the unanswered guard; the commit's limit anchored to the database's receipt, not the app's send, and its edge test passed a database that breaks it; two commits at once passed an edge test that read only their answers; the edge tests read through a probe that finds nothing under Commit 3c; two invocations at once or one app-minted value carried the same pairing datum; a record found from the bound key was no record under the act key), with the refining findings cured beside them. Cut on 2026-12-30: what an outside system keeps is said once, as the rules of its contract, and a connection shows each of them; the variant for a key the database mints, and the instant after which a call makes no act, leave. Final Critique 4 (2026-12-30), a full round of three readers on claude-reader, frozen at c9b0cb37: five foundational cured (a seam-injected now served as the pairing datum, which two invocations may share; the act probe's rules shown by reads that no fresh database can answer, and its unavailable answered by the database that never answered; a call sent before the edge test had passed; a connection that resends a call and makes a second act; a need that need not name every answer the contract states), with the refining findings cured beside them; the next round is a delta round. Final Critique 5 (2026-12-30), a delta round of three readers on claude-reader, frozen at 96f8f431 (diff base c9b0cb37): foundational cured (the commit's call carried no pairing datum and no rule had the app state its key's kind; a connection's one send read per call or per invocation; the edge test's life had no one to see a changed declaration; the act probe read a database the app was not bound to; the instants of the answer and the read could be equal; the bound's start was unsaid), with the refining findings cured beside them; Act probe 1 left, since the host's id (Logic confinement 16) is distinct per call.

NOTE: End of Contracts.
