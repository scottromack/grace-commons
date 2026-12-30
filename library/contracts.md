---
title: Contracts
nav_order: 5
---

# Contracts

## What it is

An outside-world contract is what an app asks of a system that is not Grace's: a database, a service, a device. It is stated once, here, and tested at the edge, where the outside system connects, never trusted: what Grace does not prove inside itself is named here and checked there. An atom states a contract need the way it states a bond need ([Bonds](./bonds.md)), by the contract's name and the words of [the shared vocabulary](./shared-vocabulary.md), and never names the outside system. No atom offers a contract. A Grace pattern an app composes is no outside system, and nor is the database the Execution Contract's Database rules already hold: neither is a contract.

## The contract line

Term contract need line: a `Term contract need <contract>:` declaration on an atom, under the atom's Needs, one for each contract the atom needs: each contract field as the field's name and the field's value, the fields separated by semicolons.

Term contract need: what an atom asks of an outside system, as the atom's contract need line states it.

Term contract fields: asks, what the atom asks of the outside system; answers, the answers the outside system may give, and the atom reads no other; bound, the bound the outside system must answer within, a bound the atom declares.

Term edge test: the rules of a contract that a connection runs against the outside system before an app trusts an answer of the outside system; each contract states its own.

Term variant: a declared way an outside system keeps a contract differently, which the contract lists and an app declares among its bindings.

Term app: the app that composes the atoms whose contract needs name the contract, and that declares the contract's variants and binds its outside system.

Term connection: the link over which an app reaches the outside system that keeps a contract; the edge test runs on it.

Term unanswered: an answer of an outside system that does not arrive within the bound the contract need declares, that is none of the arms or answers the outside system states, or that comes over a connection whose edge test has not passed, other than an answer the connection reads to run the edge test.

```
Contract 1: A contract MUST NOT name the outside system that keeps the contract.
Contract 2: An app MUST NOT trust an answer of an outside system BEFORE the contract's edge test has passed on the connection the answer came over.
Contract 3: An app MAY declare a variant of a contract ONLY IF the contract lists the variant.
Contract 4: An app MUST NOT rely on a need no contract and no variant states BEFORE the app records the need as a finding against the app or as evidence for the contract's next revision.
Contract 5: The contract a contract need names MUST state what the need asks AND EVERY answer the need names (Contract 6).
Contract 6: A contract need MAY name an answer ONLY IF the contract states the answer.
```

## Commit

Term commit contract: the call that makes an act in a database that is not Grace's, under an act key, answering on arms the database states.

Term commit variants: minted key — the commit mints the act's key.

Term call limit: ((send instant + the bound the commit's contract need declares) - clock allowance) — the instant the app's commit call carries, after which the database makes no act.

Term send instant: the app's clock reading as the app sends the call (Execution Contract Logic confinement 11).

Term clock allowance: the most the app's clock and the database's clock may differ (Execution Contract Logic confinement 18).

Term under the act key: of a record, that its key is the act key or, where the commit mints the act's key, that a read finds it from the bound key.

Term one-act keys: the act keys under which two invocations are one act attempted twice, as the app binds them (Shared vocabulary Term act key); under every other act key two invocations are two acts, which the database holds side by side.

```
Commit 1: IF the commit's answer is not unanswered THEN the app MUST transcribe the arm the commit answers on as EXACTLY ONE OF pre-commit, committed, unknown, as the database states the arm.
Commit 2: An app MUST NOT write to the records the commit makes.
Commit 3: WHEN the commit mints the act's key:
    Commit 3a: The app MUST bind the key the app can name before the commit as the act key.
    Commit 3b: IF a read of the database finds the minted record from the bound key THEN the app MUST declare the act probe that finds the minted record from the bound key.
    Commit 3c: IF no read of the database finds the minted record from the bound key THEN the app MUST declare the act probe undecidable for EVERY act the commit makes.
    Commit 3d: The app MUST declare the minted key variant.
    Commit 3e: IF no read of the database finds the minted record from the bound key THEN the app MUST NOT bind the bound key as a one-act key.
Commit 4: IF the commit's answer is unanswered THEN the app MUST transcribe the commit as unknown.
Commit 5: IF the act key IS IN the one-act keys AND the database holds an act under the act key THEN the commit MUST answer on a pre-commit arm.
Commit 6: IF the pairing datum DOES NOT EQUAL none THEN the commit MUST record the pairing datum on the record the commit makes.
Commit 7: IF the act key IS IN the one-act keys THEN the commit MUST NOT make a second act under the act key.
Commit 8: IF the database's clock reading DOES NOT PRECEDE the call limit THEN the commit MUST NOT make an act.
Commit 9: The app MUST carry the call limit on EVERY commit call.
```

### Commit edge test

```
Commit edge 1: A connection MUST show, from the database's own declaration of the commit's arms, that EVERY arm lands in EXACTLY ONE of pre-commit, committed and unknown.
Commit edge 2: A connection MUST show, from the database's own declaration, that a commit the database answers on a pre-commit arm makes no act AND makes no record the act probe finds.
Commit edge 3: IF the app has not declared the act probe undecidable THEN a connection MUST show that a commit the database answers on a committed arm leaves a record the act probe finds.
Commit edge 4: A connection MUST show, from the database's own declaration, that a commit under a one-act key the database holds answers on a pre-commit arm.
Commit edge 5: A connection MUST show, from the database's own declaration, that two commits at once under one one-act key make at most one act.
Commit edge 6: A connection MUST show, from the database's own declaration, that a commit call carries the call limit AND that the database makes no act at a clock reading that DOES NOT PRECEDE the call limit.
Commit edge 7: A connection MUST show, from the database's own declaration, that a commit the database answers on a committed arm has made an act.
```

## Act probe

Term act probe contract: a read of the database the act was made in, keyed by act key and the pairing datum, that answers EXACTLY ONE OF committed (with the act's outcome), not-committed, undecidable (with the matching records, first to last in an order the connection states), unavailable.

Term pairing datum: the value an app binds beside the act key so that the act probe tells one invocation's act from another's: a seam-injected now, an app-minted value the database stores, or none.

Term matching record: a record under the act key that carries the pairing datum, or, where the pairing datum EQUALS none, any record under the act key.

```
Act probe 1: An app MAY bind a seam-injected now as the pairing datum ONLY IF no two invocations of one act key, at once or one after the other, carry the same reading on any node of the instance.
Act probe 2: An app MUST declare the condition Act probe 1 names where the pairing datum is a seam-injected now.
Act probe 10: An app MAY bind an app-minted value as the pairing datum ONLY IF no two invocations of one act key carry the same value.
Act probe 3: WHEN the pairing datum EQUALS none:
    Act probe 3a: The act probe MUST NOT answer committed.
Act probe 4: IF the database returns the records the act probe's read matches AND the act probe's read is not unanswered AND the pairing datum EQUALS none AND a matching record EXISTS THEN the act probe MUST answer undecidable.
Act probe 5: IF the act probe's read is unanswered OR the database refuses the act probe's read THEN the act probe MUST answer unavailable.
Act probe 6: IF the database returns the records the act probe's read matches AND the act probe's read is not unanswered AND more than one matching record EXISTS THEN the act probe MUST answer undecidable.
Act probe 7: IF the database returns the records the act probe's read matches AND the act probe's read is not unanswered AND the app has not declared the act probe undecidable AND the pairing datum DOES NOT EQUAL none AND EXACTLY ONE matching record EXISTS THEN the act probe MUST answer committed.
Act probe 8: IF the database returns the records the act probe's read matches AND the act probe's read is not unanswered AND the app has not declared the act probe undecidable AND no matching record EXISTS THEN the act probe MUST answer not-committed.
Act probe 9: IF the act probe's read is not unanswered AND the database returns the records the act probe's read matches AND the app has declared the act probe undecidable THEN the act probe MUST answer undecidable.
```

### Act probe edge test

```
Act probe edge 1: A connection MUST show that the act probe reads the database the commit writes to.
Act probe edge 2: A connection MUST show that the act probe answers unavailable, and never not-committed, to a read the database refuses.
Act probe edge 3: IF the app has not declared the act probe undecidable THEN a connection MUST show that the act probe's read finds the record of EVERY commit the database answered committed before the read began.
Act probe edge 4: A connection MUST show that the act probe answers undecidable, and never committed, where the database returns the records the read matches and the pairing datum EQUALS none and a matching record exists, and where more than one matching record exists.
Act probe edge 5: A connection MUST show, from the database's own declaration, the order in which the database lists the records an undecidable answer holds.
Act probe edge 6: IF the app has declared the act probe undecidable THEN a connection MUST show that the act probe answers undecidable, and never committed or not-committed, where the database returns the records the read matches.
```

## Status

`doing` — written by the unit `contracts: the outside world` (2026-11-24); passed its design review (2026-11-23). Final Critique 1 (2026-11-24), a full round of three readers in a scratch slot, frozen at ca124ecf, under the unit `pressure test: bonds, contracts, declarations, glue`: five foundational cured (the words the rules use declared, the act probe's four answers and undecidable with no pairing datum, an unanswered call landed, the edge tests made two-sided, a contract need met by the contract it names). Final Critique 2 (2026-12-30), a full round of three readers on claude-reader, frozen at 82fe0bc8: nine foundational cured (the act probe answered committed and not-committed by no rule, and the commit carried no pairing datum; the act probe's undecidable, unavailable and refused-read answers overlapped and counted records of the whole database; Commit 3b and 3c could not both be obeyed and the edge tests could not pass under 3c; Commit 1 and Commit 4 disagreed on a late committed arm; Contract 3 read as an obligation to declare every variant; a one-act key held under two commits at once; a commit that lands past its bound; Commit edge 2 against a held record; the edge test's own reads counted as unanswered), with the refining findings cured beside them; the next round is a delta round. Final Critique 3 (2026-12-30), a delta round of three readers on claude-reader, frozen at 991578af (diff base 82fe0bc8): foundational cured (a probe the app declared undecidable answered by no rule; the act probe's answered rules lacked the unanswered guard; the commit's limit anchored to the database's receipt, not the app's send, and its edge test passed a database that breaks it; two commits at once passed an edge test that read only their answers; the edge tests read through a probe that finds nothing under Commit 3c; two invocations at once or one app-minted value carried the same pairing datum; a record found from the bound key was no record under the act key), with the refining findings cured beside them.

NOTE: End of Contracts.
