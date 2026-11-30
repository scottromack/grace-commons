---
title: Reserve from Pool
id: 9
audience: common
nav_order: 18
---

# Reserve from Pool

<details markdown="block">
<summary>Table of contents</summary>
1. TOC
{:toc}
</details>

**Frozen** (2026-11-29): this pattern takes no more review rounds and dissolves into atoms and bonds after 1.0.0; where an atom's page differs, the atom is right.

## Summary

Reserve from Pool is a composition (a spec that wires two or more atoms — freestanding, self-contained pattern specs — together) that solves a problem none of its constituents solves alone: managing the full life of a reservation against a finite pool so that the pool's free count is always exactly right.

A request takes a provisional hold on one unit of a bounded pool; the hold is confirmed into a firm booking, cancelled, or allowed to time out; and at every instant the pool's `allocated` total equals the number of reservations still live against it.

It wires five constituents: Provisional Commitment (the per-reservation Held → Confirmed | Released | Expired state machine with its confirm-within-window guarantee), Capacity Constraint Enforcement (the bounded pool whose running total never exceeds its declared capacity), Duplicate Prevention (the retry guard that makes every reservation action safely repeatable), Event Log (the durable journal of every state change), and Actor Identity (the attestation — a record, checkable later, that the acting party presented a valid credential for this very act — that binds every act to a verifiable actor).

The composition's defining emergent guarantee (a property that appears only when atoms are combined — no single atom carries it) is **allocation coherence**: the pool's `allocated` count stays in exact lockstep with the set of reservations in a slot-holding state (Held or Confirmed). Three consequences follow. Confirmed reservations never exceed pool capacity — every [Reserve] gates on `Capacity Constraint.allocate`, which refuses past `capacity`. A cancelled or expired reservation returns its slot to the pool *exactly once* — the terminal transition, the pool `release` and the journal entry are written in one transaction, so no slot is leaked (a cancellation whose unit is never returned) and none is double-released (a unit returned twice, driving the count below the truth). And no reservation is confirmed unless its hold is still live at confirmation time — Provisional Commitment's confirm-within-window guarantee, surfaced at the composition layer, prevents confirming a slot that has already lapsed and been returned.

Beyond coherence, the composition makes every reservation action idempotent under retry (safe to repeat — a retried call returns the first call's outcome instead of acting twice) (the Idempotent Reservation precursor's contract, extended over the pool-aware surface), and records every state change as a durable, attributed Event Log entry. Its most common uses are airline and hospitality booking, event ticketing, hospital bed and resource allocation, and warehouse and supply-chain inventory reservation. Any system that must guarantee, from the pool count alone, that it never oversells and never strands inventory across the reserve/confirm/cancel/expire arc is a candidate for this composition.

---

## Intent

Every system that reserves a unit of a finite resource faces the same arc, and it is the same whether the resource is an airline seat, a hotel room, a hospital bed, an event ticket, or a unit of warehouse inventory: a request encumbers one unit of a bounded pool provisionally; the encumbrance resolves into a firm booking, a cancellation, or a timed-out lapse; and the pool's free count must reflect, at every instant, exactly how many units are spoken for. Get the binding between the per-reservation lifecycle and the pool arithmetic wrong and the system either oversells (two reservations confirmed against one slot) or strands inventory (a cancelled reservation whose slot is never returned). The arc is constant; the failure modes are constant; and they live precisely at the seam between *the reservation* and *the pool*.

Neither Provisional Commitment nor Capacity Constraint Enforcement, alone, closes that seam. Provisional Commitment owns the per-reservation state machine — Held → Confirmed | Released | Expired, with the confirm-within-window guarantee (Invariant 7) that a hold cannot be confirmed after its window has elapsed — but it holds *one* resource per commitment and, by its own specification, *"does not opine on pool-level rules"*; it has no notion of a bounded pool or a running total. Capacity Constraint Enforcement owns the pool arithmetic — `allocated ≤ capacity` (Invariant 4) enforced by precondition on `allocate`, and `allocated ≥ 0` (Invariant 5) enforced on `release` — but units are *fungible* at its grain: it tracks a running count, not per-allocation identities, and by its own specification *"the composing pattern supplies the per-allocation identity; this atom owns only the pool's arithmetic."* Capacity Constraint even admits `release` against a Closed pool *expressly so that a composing pattern like Provisional Commitment can return slots when its holds reach terminal states* — naming the seam, and naming this composition as the thing that lives there, without filling it. The binding that keeps `allocated` in lockstep with the live-reservation set — allocate-on-hold, hold-the-slot-through-confirm, release-on-terminal — belongs to no single constituent. It belongs to the composition, and this composition is that binding.

This is a composition, not a new primitive. The five constituents are unchanged; the composition is the wiring that makes them coherent as a single reservation surface. It introduces emergent actions — [Reserve], [Confirm Reservation], [Cancel Reservation], [Expire Reservation] — that bind a Provisional Commitment to a Capacity Constraint pool slot, deduplicate retries through Duplicate Prevention, attribute every act through Actor Identity, and journal every state change through Event Log. The [Reserve] action, in particular, wraps a capacity gate (`Capacity Constraint.allocate`), a provisional hold (`Provisional Commitment.place_hold`), a duplicate check, and a journaled, attributed event into one named surface, so that taking a slot is one ordered, recorded act whose pool effect is bound to the reservation — not a `place_hold` whose pool consequences leak into whatever code remembers to decrement the counter.

What the composition is *not*: it is not the resource-availability oracle (whether a *specific* seat or room is bookable belongs to Provisional Commitment's registry, upstream of the pool count); it is not the overbooking-policy engine (a deployment that deliberately oversells by N sets the pool's `capacity` above the physical count — that is a capacity the deployment declares, not a composition behavior); it is not the pricing, waitlist, or fulfillment surface; and it is not the audit-substrate composition (it journals to Event Log and attributes via Actor Identity directly, the lighter pairing, rather than composing the full tamper-evident Audit Trail — a deployment needing seals composes Audit Trail as a peer). Each is named in Non-goals.

---

## Composes

- **[Provisional Commitment](../atoms/provisional-commitment.idd)** — the per-reservation hold lifecycle: Held, then Confirmed, Released or Expired, with the confirm-within-window guarantee and terminal absorption.
- **[Capacity Constraint Enforcement](../atoms/capacity-constraint-enforcement.idd)** — the bounded pool whose running total never exceeds its declared capacity and never falls below zero.
- **[Duplicate Prevention](../atoms/duplicate-prevention.idd)** — the time-bounded guard that makes every reservation action safe to repeat.
- **[Event Log](../atoms/event-log.idd)** — the durable, append-only, totally ordered journal of every reservation act.
- **[Actor Identity](../atoms/actor-identity.idd)** — the attestation that binds every act to a verifiable actor, and the composition's only credential check.

```
Composes 1: EXACTLY ONE Provisional Commitment instance MUST serve the composition.
Composes 2: EXACTLY ONE Capacity Constraint Enforcement instance MUST serve the composition.
Composes 3: EXACTLY ONE Duplicate Prevention instance MUST serve the composition.
Composes 4: EXACTLY ONE Event Log instance MUST serve the composition.
Composes 5: The composition MUST inherit a constituent's invariants PER Execution Contract Conformance 8.
Composes 6: EXACTLY ONE Actor Identity instance MUST serve the composition.
Composes 7: The composition MUST NOT change a constituent's spec.
Composes 8: The composition MUST make EVERY transition of the Provisional Commitment instance.
Composes 9: The composition MUST make EVERY allocate AND EVERY release against a pool the composition binds.
Composes 10: The composition MUST key a reservation by the reservation's commitment id.
Composes 11: The composition MUST configure the Duplicate Prevention instance with the idempotency window.
Composes 12: The composition MUST NOT verify a credential outside Actor Identity's attest.
Composes 13: The composition MUST read a pool's audit events through the pool event read.
Composes 14: The composition MUST NOT read a pool's audit events through Capacity Constraint Enforcement's query.
```

Term composition: this pattern's wiring of [Provisional Commitment](../atoms/provisional-commitment.idd), [Capacity Constraint Enforcement](../atoms/capacity-constraint-enforcement.idd), [Duplicate Prevention](../atoms/duplicate-prevention.idd), [Event Log](../atoms/event-log.idd) and [Actor Identity](../atoms/actor-identity.idd) — the five actions, the reservation-to-pool binding and the token results map.

Term constituents: [Provisional Commitment](../atoms/provisional-commitment.idd), [Capacity Constraint Enforcement](../atoms/capacity-constraint-enforcement.idd), [Duplicate Prevention](../atoms/duplicate-prevention.idd), [Event Log](../atoms/event-log.idd), [Actor Identity](../atoms/actor-identity.idd).

Term reservation: a Provisional Commitment the composition holds against one pool slot.

Term reservation id: the commitment id Provisional Commitment's place hold answers for a reservation.

Term journal: the Event Log instance's events, in sequence order, as the composition and an auditor read them.

Term journal entry: one event the composition appends to the journal.

---
## Composition logic

### Composition state

```
Composition state 1: The composition MUST store the reservation-to-pool binding.
Composition state 2: The composition MUST key the reservation-to-pool binding by reservation id.
Composition state 3: A binding entry MUST carry the pool id.
Composition state 4: The composition MUST write a binding entry ONLY AFTER the reservation's reserve outcome entry lands.
Composition state 6: The composition MUST NOT remove a binding entry.
Composition state 7: The composition MUST NOT change a binding entry's pool id.
Composition state 10: The composition MUST rebuild a missing binding entry from the journal.
Composition state 11: The rebuild MUST take a binding entry's pool id from the reservation's reserve outcome entry.
Composition state 15: The rebuild MUST leave standing a binding entry whose reserve outcome entry is an aged entry.
Composition state 16: The composition MUST store the token results map.
Composition state 17: The composition MUST key the token results map by idempotency token.
Composition state 18: A token results entry MUST carry an action type, a parameters digest AND a result.
Composition state 19: The composition MUST take the parameters digest from the seam (Execution Contract Logic confinement 8).
Composition state 20: The parameters digest MUST NOT take the actor reference.
Composition state 21: The parameters digest MUST NOT take the credential.
Composition state 22: The composition MUST NOT evict a token results entry BEFORE Duplicate Prevention's check answers not-seen for the entry's token.
```

Term reservation-to-pool binding: the composition's map from a reservation id to the pool whose slot the reservation holds — the binding the composition exists to keep.

Term binding entry: one reservation's entry in the reservation-to-pool binding.

Term aged entry: a journal entry for which now DOES NOT PRECEDE `((recording instant + audit horizon) - clock allowance)` — past which the entry's payload may be lawfully destroyed, the allowance taken at the reading so an entry reads aged no later than its payload may go (Execution Contract Logic confinement 18), a reserve outcome entry's once the reservation's binding entry stands (Capability requirement 48), a slot-returning outcome entry's never while the reservation's binding entry stands (Capability requirement 49).

Term token results map: the composition's own map from an idempotency token to the answer recorded against the token.

Term action type: reserve | confirm_reservation | cancel_reservation | expire_reservation.

Term parameters digest: the collision-resistant digest of a call's business parameters, computed at the seam by the digest function — a [Parameters Digest].

Term business parameter: the pool id, the resource, the requester and the duration at [Reserve]; the reservation id at a resolving action — the inputs that decide an answer.

NOTE: Contract classification, per the section titled Composition state in `execution-contract.md` — the reservation-to-pool binding: derived index over the journal's reserve outcome entries (Composition state 10, Composition state 11), a reserve outcome entry's payload retained until the entry's binding entry stands (Capability requirement 48), a reservation's slot-returning outcome entries retained while its binding entry stands (Capability requirement 49), its entries whose reserve outcome entry is an aged entry extraction-pending against [Erasure Tombstone](../atoms/erasure-tombstone.idd) (Composition state 15); the token results map: extraction-pending, the proposed atom an *Idempotency Result Memo* (token → result, write-once, window-governed eviction), opened as a roadmap proposal (Composition state 16).

### Capability requirement

```
Capability requirement 1: A deployment MUST set the idempotency window.
Capability requirement 2: A deployment MUST declare a pool's capacity through Capacity Constraint Enforcement's declare pool.
Capability requirement 3: A deployment MUST declare the expiry sweep.
Capability requirement 15: The composition MUST find a journal entry by the idempotency token, the reservation id, the pool id AND the action among the events Event Log's read answers.
Capability requirement 17: A deployment MUST supply the pool event read.
Capability requirement 19: The pool event read MUST address an audit event by the event id the call answered.
Capability requirement 27: A deployment MUST set the token max length.
Capability requirement 28: A deployment MUST set the digest function.
Capability requirement 29: The retention floor MUST NOT EXCEED the audit horizon.
Capability requirement 31: A deployment MUST set the digest function alike across EVERY instance sharing the token results map.
Capability requirement 35: A deployment MUST resolve Duplicate Prevention's check fail-closed.
Capability requirement 37: A deployment MUST retain the actor registry's historical public material.
Capability requirement 41: The composition MUST stamp EVERY journal entry an invocation writes from the invocation's now (Execution Contract Logic confinement 3).
Capability requirement 44: The composition MUST NOT store a clock-derived flag.
Capability requirement 45: The composition MUST NOT derive a hold's deadline.
Capability requirement 46: The composition MUST order reservation events by the journal's sequence numbers.
Capability requirement 47: The deployment MUST supply the database PER Execution Contract Database 1 through 4.
Capability requirement 48: IF no binding entry EXISTS for a reserve outcome entry's reservation id THEN the deployment MUST retain the reserve outcome entry's payload.
Capability requirement 49: IF a reservation's binding entry EXISTS THEN the deployment MUST retain the slot-returning outcome entries naming the reservation.
Capability requirement 50: The deployment MAY supply the clock allowance at the seam PER Execution Contract Logic confinement 18 (Term clock allowance).
Capability requirement 51: A deployment MUST set the audit horizon.
Capability requirement 52: A deployment MUST set the coherence proof period.
Capability requirement 53: A deployment MUST set the longest reservation lifetime.
Capability requirement 54: A deployment MUST NOT remove a pool's record while a reservation bound to the pool stands in a slot-holding state.
Capability requirement 55: A deployment MUST supply storage for the binding entry AND the slot-returning outcome entries of EVERY reservation the composition has admitted.
```

Term idempotency window: the duration the Duplicate Prevention instance guards a token — chosen to cover the slowest legitimate retry of the most critical action.

Term expiry sweep: eager | lazy — the deployment's strategy for calling [Expire Reservation] on a lapsed hold: a scheduled call at the hold's expiry instant, or a call on the hold's next observation.

Term pool event read: the deployment-supplied read of a pool's persisted record — an audit event addressable by the event id a call answered.

Term token max length: the byte cap on an idempotency token, sized against the journal's payload cap.

Term digest function: the hash function and serialization convention computing the parameters digest.

Term audit horizon: the duration past a journal entry's recording instant after which the deployment may destroy the entry's payload — the deployment's own setting (Capability requirement 51), since the declared journal is the bare Event Log, which declares no retention (Event Log Non-goal 2), and this composition purges nothing (Non-goal 17), and the retention the deployment composes around the journal where it has one (Non-goal 19); the substrate's purge horizon where the deployment composes Audit Trail as a peer.

Term retention floor: `(longest reservation lifetime + coherence proof period)`.

Term longest reservation lifetime: the duration, in whole seconds, the deployment sets (Capability requirement 53) for the longest a reservation the deployment admits stands Held, the lapse of a hold under the lazy expiry sweep until its next observation included, from [Reserve] to the reservation's confirm outcome entry or slot-returning outcome entry — a reservation standing longer, a Confirmed one among them, is tolerated and counted past the audit horizon from its binding entry (Composition state 15, Check 1.1, Expiry sweep 5).

Term coherence proof period: the duration, in whole seconds, over which allocation coherence must be provable from the journal — the deployment's setting (Capability requirement 52), taken from the regulation or contract the deployment answers to, and the one term of the retention floor an auditor cannot recompute from the page's other settings (External check 16).

Term seam: the composition's input and output boundary — the one place the host reads the clock and hands the reading and the clock allowance to the composition, per the section titled Logic Confinement Principle in `execution-contract.md`.

Term now: the deployment's clock reading at the call, as Execution Contract Logic confinement 11 declares it.

Term clock allowance: the most two of the deployment's clocks may differ, as Execution Contract Logic confinement 18 declares it. *Default:* 1 second (Execution Contract Logic confinement 18); the deployment overrides it at the seam.

### Primitive policy

```
Primitive policy 1: IF the idempotency token EQUALS blank THEN the action MUST answer invalid-request.
Primitive policy 2: IF the idempotency token EXCEEDS the token max length THEN the action MUST answer invalid-request.
Primitive policy 3: The composition MUST compare an idempotency token byte-exact.
Primitive policy 4: The composition MUST NOT normalize an idempotency token.
Primitive policy 5: IF the credential EQUALS blank THEN the action MUST answer invalid-request.
Primitive policy 6: The composition MUST NOT read the credential's content.
Primitive policy 7: The composition MUST validate EVERY field an action passes to a constituent PER the constituent's own field rules.
Primitive policy 8: IF the action's envelope EXCEEDS the payload cap THEN the action MUST answer invalid-request.
Primitive policy 9: An action MUST NOT record the action's intent entry BEFORE validating the action's inputs.
Primitive policy 10: An action refused under Primitive policy 1 through 8 MUST NOT write.
```

Term envelope: the largest journal entry an act can cause.

### Action wiring

```
reserve(pool_id, resource, requester, duration, actor_ref, credential, idempotency_token)
  answers reservation_id | not-known | pool-closed | pool-capacity-exceeded
  refuses invalid-request | invalid-credential | registry-unavailable | mechanism-unavailable | token-collision | resource-unavailable | recording-failure(position)

confirm_reservation(reservation_id, actor_ref, credential, idempotency_token)
  answers ok | not-held | window-elapsed
  refuses invalid-request | invalid-credential | registry-unavailable | mechanism-unavailable | token-collision | not-known | recording-failure(position)

cancel_reservation(reservation_id, actor_ref, credential, idempotency_token)
  answers ok | not-held | window-elapsed
  refuses invalid-request | invalid-credential | registry-unavailable | mechanism-unavailable | token-collision | not-known | recording-failure(position)

expire_reservation(reservation_id, actor_ref, credential, idempotency_token)
  answers ok | not-held | window-not-elapsed
  refuses invalid-request | invalid-credential | registry-unavailable | mechanism-unavailable | token-collision | not-known | recording-failure(position)

query_reservation(reservation_id)
  answers reservation reading
  refuses not-known
```

Term position: intent | outcome | inconsistency — the retry bit a recording-failure carries: nothing committed and the act may run again; an act under the token reached or may have reached the act's commit and must not run again; or the composition's own records disagree with a constituent's, which no retry cures.

Term reservation reading: the reservation's state, the binding entry's pool id and the slot-held reading.

Term slot-held reading: true | false — whether the reservation holds a pool slot now.

#### Closure table

Every action, every constituent call it makes, and for each call its answer, its refusals, a failed read and a call that never answers, each with the rule that lands it. On every row a failed read lands under Execution Contract Read 1 and a call that never answers under Execution Contract Error model 1, so those two columns are stated here once and left out. A constituent's storage-failure is Execution Contract Constituent failure 1: it fails the whole action, no write of it commits (Execution Contract Database 1, Read 4), and the page lands it as recording-failure carrying intent where the rule named on the row says so. A constituent's registry-unavailable and mechanism-unavailable are answered unchanged (Execution Contract Constituent failure 2).

| Action | Call | Answer | Refusals |
|---|---|---|---|
| every action | Duplicate Prevention's check | seen: the token results entry's result is answered, a replay (Action wiring 5, 8, 9); not-seen: the journal is read for the token (Action wiring 12) | seen with no token results entry: recording-failure carrying outcome (Action wiring 10, 11) |
| every state-changing action | the journal read for the token | an outcome entry of the action with an equal digest: its result is settled (Action wiring 14); an intent entry with an equal digest and no outcome entry: Action wiring 19; no entry: the action goes on to the attestation (Action wiring 20, 119) | an entry for the token that is not the action's own: token-collision (Action wiring 15); an equal token with a different digest: token-collision (Action wiring 125) |
| every state-changing action | Actor Identity's attest | the attestation id (Action wiring 21); no call where the journal holds an entry for the token (Action wiring 126) | invalid-credential: Action wiring 22; invalid-request: Action wiring 23; storage-failure: Action wiring 24; registry-unavailable and mechanism-unavailable: Execution Contract Constituent failure 2 |
| every state-changing action | Event Log's append, the intent entry | the entry lands (Action wiring 26, 27) | storage-failure: Action wiring 29; invalid-payload: Action wiring 31, alerted by Action wiring 32 |
| [Reserve] | Capacity Constraint Enforcement's allocate | the allocation event id (Action wiring 45, 53) | not-known: Action wiring 46; over-capacity: Action wiring 47; suspended and closed: Action wiring 48, 49; invalid-request: Action wiring 50; storage-failure: Action wiring 51 |
| [Reserve] | Provisional Commitment's place hold | the reservation id (Action wiring 53, 62) | invalid-request: Action wiring 54; resource-unavailable: Action wiring 55, a refusal that undoes the allocate (Execution Contract Read 7); storage-failure: Action wiring 56; registry-unavailable: Execution Contract Constituent failure 2 |
| [Reserve] | the pool event read | the pool event balances an outcome entry copies (Action wiring 64) | a failed read: Execution Contract Read 1 |
| [Reserve] | Event Log's append, the reserve outcome entry | the entry lands (Action wiring 62, 63) | storage-failure: Execution Contract Constituent failure 1 (the whole action fails) |
| [Reserve] | the binding entry's write | the entry stands (Action wiring 78) | storage-failure: Execution Contract Constituent failure 1 (the whole action fails) |
| every state-changing action | Duplicate Prevention's record | the answer is settled (Term settling) | storage-failure: Action wiring 122 |
| every resolving action | the binding entry's read | the pool id (Action wiring 117 reads the same entry for [Query Reservation]); no entry, after the rebuild: not-known (Action wiring 80, 81, Execution Contract Derived index 1) | — |
| every resolving action | Provisional Commitment's transition | ok: the action goes on (Action wiring 90, 97, 98); not-held: Action wiring 85, 89; window-elapsed: Action wiring 86, 89; window-not-elapsed: Action wiring 87, 89 | not-known: recording-failure carrying inconsistency (Action wiring 82, 84); storage-failure: Action wiring 88 |
| [Confirm Reservation] | Capacity Constraint Enforcement's query, the witness balance | the witness balance (Action wiring 123) | not-known: recording-failure carrying inconsistency (Action wiring 124) |
| [Confirm Reservation] | Event Log's append, the confirm outcome entry | the entry lands (Action wiring 92, 93) | storage-failure: Execution Contract Constituent failure 1 (the whole action fails) |
| every slot-returning action | Capacity Constraint Enforcement's release | the release event id (Action wiring 106, 110, 113) | not-known, invalid-request and over-release: recording-failure carrying inconsistency (Action wiring 120); storage-failure: Action wiring 121 |
| every slot-returning action | Event Log's append, the slot-returning outcome entry | the entry lands (Action wiring 110, 111) | storage-failure: Execution Contract Constituent failure 1 (the whole action fails) |
| [Query Reservation] | Provisional Commitment's read | the reservation's state (Action wiring 117) | — |

```
Action wiring 1: EVERY state-changing action MUST take an idempotency token.
Action wiring 5: IF Duplicate Prevention's check answers seen AND a matching token results entry EXISTS THEN the action MUST answer the entry's result.
Action wiring 6: IF a token results entry's action type DOES NOT EQUAL the call's action type THEN the action MUST answer token-collision.
Action wiring 7: IF a token results entry's parameters digest DOES NOT EQUAL the call's parameters digest THEN the action MUST answer token-collision.
Action wiring 8: A replay MUST NOT call a constituent.
Action wiring 9: A replay MUST NOT write a journal entry.
Action wiring 10: IF Duplicate Prevention's check answers seen AND no token results entry EXISTS for the token THEN the action MUST answer recording-failure carrying outcome.
Action wiring 11: The composition MUST NOT settle an answer for a seen token carrying no token results entry.
Action wiring 12: IF Duplicate Prevention's check answers not-seen THEN the action MUST read the journal for the token.
Action wiring 13: An action MUST NOT call Actor Identity's attest BEFORE reading the journal for a not-seen token.
Action wiring 14: IF the journal holds the action's outcome entry for the token AND the journaled digest EQUALS the call's parameters digest THEN the action MUST settle the outcome entry's result.
Action wiring 15: IF the journal holds an entry for the token that IS NOT an own entry THEN the action MUST answer token-collision.
Action wiring 18: IF the journal holds a reserve outcome entry for the token AND the journaled digest EQUALS the call's parameters digest AND no binding entry EXISTS for the entry's reservation id THEN [Reserve] MUST write the binding entry from the outcome entry.
Action wiring 19: IF the journal holds the action's intent entry for the token AND the journaled digest EQUALS the call's parameters digest AND no outcome entry names the token THEN the action MUST answer recording-failure carrying outcome.
Action wiring 20: IF Duplicate Prevention's check answers not-seen AND the journal holds no entry for the token THEN [Reserve] MUST call Actor Identity's attest with the action reference, the actor reference AND the credential.
Action wiring 21: A state-changing action MUST NOT call a constituent write BEFORE Actor Identity's attest answers the attestation id.
Action wiring 22: IF Actor Identity answers invalid-credential THEN the action MUST answer invalid-credential.
Action wiring 23: IF Actor Identity answers invalid-request THEN the action MUST answer invalid-request.
Action wiring 24: IF Actor Identity answers storage-failure THEN the action MUST answer recording-failure carrying intent (Execution Contract Constituent failure 1).
Action wiring 25: The composition MUST NOT settle an attest refusal.
Action wiring 26: A state-changing action MUST record the action's intent entry ONLY AFTER Actor Identity answers the attestation id.
Action wiring 27: An intent entry MUST carry the action, the idempotency token, the attestation id, the actor reference, the now AND the action's business parameters.
Action wiring 28: A resolving action's intent entry MUST carry the binding entry's pool id.
Action wiring 29: IF Event Log answers storage-failure at an intent entry THEN the action MUST answer recording-failure carrying intent (Execution Contract Constituent failure 1).
Action wiring 30: The composition MUST NOT settle an intent entry whose recording was refused.
Action wiring 31: IF Event Log answers invalid-payload THEN the composition MUST answer recording-failure carrying the entry's position.
Action wiring 32: The deployment MUST alert on an invalid-payload as the composition's own defect.
Action wiring 45: An admitted reserve MUST call Capacity Constraint Enforcement's allocate with the pool id, a count of one AND the actor reference ONLY AFTER the intent entry lands.
Action wiring 46: IF Capacity Constraint Enforcement answers not-known for an allocate THEN [Reserve] MUST answer not-known.
Action wiring 47: IF Capacity Constraint Enforcement answers over-capacity THEN [Reserve] MUST answer pool-capacity-exceeded.
Action wiring 48: IF Capacity Constraint Enforcement answers suspended THEN [Reserve] MUST answer pool-closed.
Action wiring 49: IF Capacity Constraint Enforcement answers closed THEN [Reserve] MUST answer pool-closed.
Action wiring 50: IF Capacity Constraint Enforcement answers invalid-request for an allocate THEN [Reserve] MUST answer invalid-request.
Action wiring 51: IF Capacity Constraint Enforcement answers storage-failure for an allocate THEN [Reserve] MUST answer recording-failure carrying intent (Execution Contract Constituent failure 1).
Action wiring 52: IF an admitted reserve answers not-known OR pool-closed OR pool-capacity-exceeded THEN [Reserve] MUST settle the answer.
Action wiring 53: An admitted reserve MUST call Provisional Commitment's place hold with the resource, the requester AND the duration ONLY AFTER allocate answers the allocation event id.
Action wiring 54: IF Provisional Commitment answers invalid-request for a place hold THEN [Reserve] MUST answer invalid-request.
Action wiring 55: IF Provisional Commitment answers resource-unavailable THEN [Reserve] MUST answer resource-unavailable.
Action wiring 56: IF Provisional Commitment answers storage-failure for a place hold THEN [Reserve] MUST answer recording-failure carrying intent (Execution Contract Constituent failure 1).
Action wiring 62: An admitted reserve MUST record the reserve outcome entry ONLY AFTER place hold answers the reservation id.
Action wiring 63: A reserve outcome entry MUST carry the idempotency token, the reservation id, the pool id, Held as the new state, the pool event balances, the allocation event id, the attestation id, the actor reference AND the parameters digest.
Action wiring 64: An outcome entry citing a pool event MUST copy the pool event balances from the pool event through the pool event read.
Action wiring 78: An admitted reserve MUST write the binding entry carrying the pool id ONLY AFTER the reserve outcome entry lands.
Action wiring 79: An admitted reserve MUST settle the reservation id ONLY AFTER place hold answers the reservation id.
Action wiring 80: IF a resolving action's reservation id names no binding entry AND the rebuild (Composition state 10) finds no reserve outcome entry for the reservation id THEN the action MUST answer not-known (Execution Contract Derived index 1).
Action wiring 81: A resolving action MUST NOT write for a reservation id naming no binding entry AND no reserve outcome entry the rebuild finds.
Action wiring 82: IF Provisional Commitment answers not-known to a resolving action's transition THEN the action MUST answer recording-failure carrying inconsistency.
Action wiring 84: The deployment MUST alert on a recording-failure carrying inconsistency as the composition's own defect.
Action wiring 85: IF Provisional Commitment answers not-held to a resolving action's transition THEN the action MUST answer not-held.
Action wiring 86: IF Provisional Commitment answers window-elapsed to a resolving action's transition THEN the action MUST answer window-elapsed.
Action wiring 87: IF Provisional Commitment answers window-not-elapsed to a resolving action's transition THEN the action MUST answer window-not-elapsed.
Action wiring 88: IF Provisional Commitment answers storage-failure to a resolving action's transition THEN the action MUST answer recording-failure carrying intent (Execution Contract Constituent failure 1).
Action wiring 89: IF a resolving action answers not-held OR window-elapsed OR window-not-elapsed THEN the action MUST settle the answer.
Action wiring 90: [Confirm Reservation] MUST call Provisional Commitment's confirm with the reservation id ONLY AFTER the intent entry lands.
Action wiring 91: [Confirm Reservation] MUST NOT call a Capacity Constraint Enforcement write.
Action wiring 92: [Confirm Reservation] MUST record the confirm outcome entry ONLY AFTER confirm answers ok.
Action wiring 93: A confirm outcome entry MUST carry the idempotency token, the reservation id, the pool id, Held as the prior state, Confirmed as the new state, the witness balance, the attestation id, the actor reference AND the parameters digest.
Action wiring 95: The composition MUST NOT compensate a confirm.
Action wiring 96: [Confirm Reservation] MUST settle ok ONLY AFTER confirm answers ok.
Action wiring 97: [Cancel Reservation] MUST call Provisional Commitment's release with the reservation id ONLY AFTER the intent entry lands.
Action wiring 98: [Expire Reservation] MUST call Provisional Commitment's expire with the reservation id ONLY AFTER the intent entry lands.
Action wiring 106: A slot-returning action MUST call Capacity Constraint Enforcement's release with the pool id, a count of one AND the actor reference ONLY AFTER the action's transition answers ok.
Action wiring 110: A slot-returning action MUST record the action's outcome entry ONLY AFTER Capacity Constraint Enforcement's release answers the release event id.
Action wiring 111: A slot-returning outcome entry MUST carry the idempotency token, the reservation id, the pool id, Held as the prior state, the terminal state, the pool event balances, the release event id, the attestation id, the actor reference AND the parameters digest.
Action wiring 113: A slot-returning action MUST settle ok ONLY AFTER Capacity Constraint Enforcement's release answers the release event id.
Action wiring 114: [Query Reservation] MUST NOT take an idempotency token.
Action wiring 115: [Query Reservation] MUST NOT write.
Action wiring 116: IF the reservation id names no binding entry AND the rebuild (Composition state 10) finds no reserve outcome entry for the reservation id THEN [Query Reservation] MUST answer not-known (Execution Contract Derived index 1).
Action wiring 117: [Query Reservation] MUST answer the reservation's state from the commitment Provisional Commitment's read answers for the reservation id, the pool id of the binding entry, the rebuilt entry's pool id where the rebuild supplied the entry, AND the slot-held reading.
Action wiring 118: The slot-held reading MUST read true ONLY IF the reservation's state IS IN the slot-holding states.
Action wiring 119: IF a resolving action's reservation id names a binding entry AND Duplicate Prevention's check answers not-seen AND the journal holds no entry for the token THEN the resolving action MUST call Actor Identity's attest with the action reference, the actor reference AND the credential.
Action wiring 120: IF Capacity Constraint Enforcement answers not-known OR invalid-request OR over-release for a release THEN the slot-returning action MUST answer recording-failure carrying inconsistency.
Action wiring 121: IF Capacity Constraint Enforcement answers storage-failure for a release THEN the slot-returning action MUST answer recording-failure carrying intent (Execution Contract Constituent failure 1).
Action wiring 122: IF Duplicate Prevention's record answers storage-failure THEN the action MUST answer recording-failure carrying intent (Execution Contract Constituent failure 1).
Action wiring 123: [Confirm Reservation] MUST read the witness balance ONLY AFTER confirm answers ok.
Action wiring 124: IF Capacity Constraint Enforcement's query answers not-known for the witness balance THEN [Confirm Reservation] MUST answer recording-failure carrying inconsistency.
Action wiring 125: IF the journal holds an own entry for the token AND the journaled digest DOES NOT EQUAL the call's parameters digest THEN the action MUST answer token-collision.
Action wiring 126: IF the journal holds an entry for the token THEN the action MUST NOT call Actor Identity's attest.
Action wiring 127: IF the reservation's state IS IN the slot-holding states THEN the slot-held reading MUST read true.
```

Term state-changing action: [Reserve] | [Confirm Reservation] | [Cancel Reservation] | [Expire Reservation].

Term resolving action: [Confirm Reservation] | [Cancel Reservation] | [Expire Reservation].

Term slot-returning action: [Cancel Reservation] | [Expire Reservation].

NOTE: watch the attempt a refusal erases (Term settling, Action wiring 52, Action wiring 89).

Term settling: writing an answer to the token results map against the token, calling Duplicate Prevention's record, and answering the caller — an answer a constituent's refusal decides is settled exactly as one its success decides.

Term replay: a call answered from a matching token results entry.

Term matching token results entry: a token results entry whose action type AND parameters digest equal the call's.

Term action reference: `<action type>:<idempotency token>` — the per-invocation reference Actor Identity binds an attestation to; an [Action Reference].

Term journaled digest: an intent entry's is the parameters digest the seam recomputes from its business parameters; an outcome entry's is the parameters digest it carries.

Term own entry: the action's intent entry for a token OR the action's outcome entry for the token.

Term intent entry: a reserve intent, a confirm intent, a cancel intent or an expire intent — the journal entry an action appends before any constituent call that commits.

Term outcome entry: a reserve outcome entry, a confirm outcome entry or a slot-returning outcome entry — the journal entry an action appends after the action's act.

Term slot-returning outcome entry: a cancel outcome entry or an expire outcome entry.

Term admitted reserve: a [Reserve] call whose attest answered the attestation id and whose reserve intent landed.

Term pool event balances: the opening balance and closing balance of the pool event an outcome entry cites.

Term witness balance: one reading of the pool's allocated through Capacity Constraint Enforcement's query, carried as both balances on a confirm outcome entry — a witness that the slot stayed counted, never a chain link.

Term terminal state: Released for [Cancel Reservation]; Expired for [Expire Reservation].

### Wiring decision

```
Wiring decision 1: The composition MUST record the reservation holding a pool slot in the reservation-to-pool binding.
Wiring decision 2: The composition MUST NOT place a hold BEFORE allocating the hold's slot.
Wiring decision 3: The composition MUST NOT release a Confirmed reservation's slot.
Wiring decision 6: The composition MUST release a slot ONLY IF a slot-returning transition owes the slot.
```

Term slot-holding state: Held | Confirmed — a reservation in either state counts against the pool's allocated.

Term slot-returning state: Released | Expired — the two constituent-terminal states that give the slot back.

Term constituent-terminal state: Confirmed | Released | Expired — Provisional Commitment's absorbing states; Confirmed among them keeps the slot.

<details markdown="block">
<summary>WHY</summary>

*Principle.* A reservation system must, from the pool count alone, never confirm more reservations than capacity and never lose a freed slot. Structurally the pool's running total and the live-reservation set must move together: a reservation enters the live set exactly when it takes a slot and leaves exactly when its slot is returned.

*Likely objection.* Capacity Constraint Enforcement already bounds allocated by capacity, and Provisional Commitment already owns the reservation state machine. Why not let the caller allocate on place hold and release on the terminal transition?

*Mechanism.* Neither constituent knows the other, and the seam between them is exactly where coherence breaks. The pool keeps a fungible count with no per-allocation identity, so it cannot know that *this* release corresponds to *that* lapsed hold, or refuse a slot released twice for one reservation. The commitment has per-reservation identity and no notion of a pool — its release and expire decrement nothing. A caller wiring the two by hand re-implements the binding at every call site, and the first site that releases a slot for a reservation already lapsed (double release, count below the truth), transitions a hold terminal without releasing (leak, count above the truth), or confirms a hold whose slot an expiry sweep already returned (oversell) breaks coherence silently. The composition owns the binding (Wiring decision 1): [Reserve] allocates, then holds (Wiring decision 2); [Confirm Reservation] keeps the slot (Wiring decision 3); [Cancel Reservation] and [Expire Reservation] resolve the commitment and then release the slot. And the confirm-within-window guarantee — Provisional Commitment's, surfaced as window-elapsed — forecloses confirming a slot an expiry already returned.

*Result.* Allocation coherence is structural. An auditor, or the pool's own query, reads allocated and can trust it equals the live reservations against the pool. The three failure modes that define reservation bugs — oversell, leak, double release — are each foreclosed by a named mechanism: every [Reserve] gated on allocate, every slot-returning transition releasing exactly once, and the window guard. No other path releases a slot (Wiring decision 6).

</details>

### Reconciliation

Term bound slot-holding count: the count of a pool's bound reservations in a slot-holding state.

---

## Composition-level invariants

These emerge from the composition; none belongs to one constituent.

- **Invariant 1 — Allocation coherence.**
  ```
  Invariant 1.1: At quiescence a pool's allocated MUST NOT EXCEED the pool's bound slot-holding count.
  Invariant 1.5: At quiescence a pool's bound slot-holding count MUST NOT EXCEED the pool's allocated.
  ```
  Term quiescence: a pool state in which no [Reserve] against the pool is in flight.

  Term divergence: `(allocated - bound slot-holding count)` for one pool.

- **Invariant 2 — Slot returned at most once.**
  ```
  Invariant 2.1: The composition MUST NOT commit two pool releases for one reservation.
  ```
- **Invariant 3 — Confirmed reservations never exceed capacity.**
  ```
  Invariant 3.1: A pool's Confirmed reservations MUST NOT EXCEED the pool's capacity.
  ```
- **Invariant 4 — No confirmation of a lapsed hold.**
  ```
  Invariant 4.1: The composition MUST NOT confirm a reservation whose window reading EQUALS lapsed (Composes 5).
  Invariant 4.2: A lapsed hold MUST resolve ONLY through [Expire Reservation].
  ```
- **Invariant 5 — Idempotent reservation actions.**
  ```
  Invariant 5.1: IF the composition settles a call's answer THEN a later call carrying the call's idempotency token AND parameters digest MUST answer alike inside the idempotency window.
  Invariant 5.2: The composition MUST NOT call a constituent write twice for one idempotency token inside the idempotency window.
  Invariant 5.3: A call reusing an idempotency token across action types MUST answer token-collision.
  Invariant 5.4: The composition MUST make the idempotency claim ONLY IF the deployment declares Duplicate Prevention's database obligations.
  ```
- **Invariant 6 — Every state change is attributed and journaled.**
  ```
  Invariant 6.1: EVERY committed state change MUST carry EXACTLY ONE outcome entry at quiescence.
  Invariant 6.2: An outcome entry MUST carry the attestation id the invocation's attest answered.
  Invariant 6.3: The sequence number of the intent entry carrying an outcome entry's attestation id MUST NOT EXCEED the outcome entry's sequence number.
  Invariant 6.4: A read-only query MUST NOT write a journal entry.
  ```
- **Invariant 8 — Authentication precedes commitment.**
  ```
  Invariant 8.1: The composition MUST NOT reach a constituent call that commits BEFORE Actor Identity's attest answers the attestation id.
  Invariant 8.2: An attestation MUST bind the action reference of one invocation.
  ```

Allocation coherence with slot-returned-at-most-once gives the *no leak, no double release* property — the pool count is a faithful image of the live set. Never-exceed-capacity with no-confirmation-of-a-lapsed-hold gives the *no oversell* property across the confirm and expire race. Idempotency makes both hold under retry; attribution and journaling make the whole arc provable.

---

## Examples

### Walkthrough — event ticketing against a bounded pool

A venue sells a 2-seat VIP (very important person — premium) tier as a Capacity Constraint pool `pool_vip` with `capacity = 2`. The composition runs with a 5-minute idempotency window and an eager expiry sweep.

1. **Reserve (buyer A).** `reserve(pool_vip, resource="vip-tier", requester="buyer_a", duration=10m, actor_ref="checkout_svc", credential=<checkout_svc>, idempotency_token=tok_a1) → reservation_id = rsv_001`. Internally: `Capacity Constraint.allocate(pool_vip, 1, ...)` → `allocated: 0 → 1`; `Provisional Commitment.place_hold("vip-tier", "buyer_a", 10m)` → `rsv_001` (Held); Event Log records [Reserve]; `reservation_to_pool[rsv_001] = pool_vip`. `query(pool_vip).allocated = 1`.
2. **Reserve (buyer B).** `reserve(pool_vip, ..., requester="buyer_b", ..., idempotency_token=tok_b1) → rsv_002`. `allocated: 1 → 2`. The pool is now full.
3. **Reserve (buyer C) — capacity gate fires.** `reserve(pool_vip, ..., requester="buyer_c", ..., idempotency_token=tok_c1)` → `Capacity Constraint.allocate(pool_vip, 1, ...)` → `over-capacity` → answers pool-capacity-exceeded, settled against `tok_c1`. No hold is placed; `allocated` stays 2. Buyer C is not oversold. (Invariant 3.)
4. **Retry buyer A's reserve (network drop).** `reserve(pool_vip, ..., idempotency_token=tok_a1)` → `DuplicatePrevention.check(tok_a1) → seen`; cached `(reserve, digest_a, rsv_001)` replayed → returns `rsv_001`. No second `allocate`; `allocated` stays 2. (Invariant 5.)
5. **Confirm (buyer A).** `confirm_reservation(rsv_001, actor_ref="checkout_svc", credential=<…>, idempotency_token=tok_a2) → ok`. `Provisional Commitment.confirm(rsv_001)` → Confirmed (within window); the slot is *kept* — no pool `release`. `allocated` stays 2. (Confirmed consumes the unit.)
6. **Expiry (buyer B lets the hold lapse).** Ten minutes pass; the sweep fires `expire_reservation(rsv_002, actor_ref="sweeper", credential=<sweeper>, idempotency_token=tok_sweep_b) → ok`. `Provisional Commitment.expire(rsv_002)` → Expired; `Capacity Constraint.release(pool_vip, 1, ...)` → `allocated: 2 → 1`; Event Log records [Expire Reservation]. The slot is returned exactly once. (Invariants 1, 2.)
7. **Reserve (buyer C, retry with a fresh token).** Now `reserve(pool_vip, ..., requester="buyer_c", idempotency_token=tok_c2)` → `allocate` → `allocated: 1 → 2` → `rsv_003` Held. Buyer C gets the slot buyer B let lapse. The pool count tracked the truth throughout.

### Cancellation returns the slot

Buyer A cancels before confirming (in a variant where rsv_001 is still Held): `cancel_reservation(rsv_001, ..., idempotency_token=tok_cancel_a) → ok`. `Provisional Commitment.release(rsv_001)` → Released; `Capacity Constraint.release(pool_vip, 1, ...)` → `allocated` decrements. The slot returns to the pool in order with the cancellation. (Invariants 1, 2.)

### Refused hold after the capacity gate

A [Reserve] passes the capacity gate (`allocate` answers an allocation event id) but `Provisional Commitment.place_hold` then returns resource-unavailable (the specific resource was taken between the capacity gate and the hold). resource-unavailable is a refusal, so the call writes nothing (Execution Contract Read 4): the allocate, the reserve intent and the attestation do not commit, `allocated` stays 1, and nothing is cached against the token — a retry under it runs afresh. Coherence is preserved across the failed reserve — no slot was taken. (Action wiring 55.)

### Rejection path — confirming a lapsed hold

A buyer's checkout stalls; by the time `confirm_reservation(rsv_002, ...)` arrives, `rsv_002`'s 10-minute window has elapsed. `Provisional Commitment.confirm(rsv_002)` → window-elapsed → answers window-elapsed, settled against the token. The reservation is not confirmed; its slot is the expiry sweeper's to return. The buyer must reserve afresh. (Invariant 4 — no confirmation of a lapsed hold; this is the confirm/expire race resolved in the pool's favor.)

### Regulated adversarial scenarios

**Regulator/operator audit — "prove you never oversold the pool."** An auditor reads the pool's `query(pool_id).allocated` and the Event Log and confirms that at no point did the count of Confirmed reservations exceed `capacity` (Invariant 3), and that `allocated` at every event equals the live-reservation set reconstructed from the Event Log and, for a reservation whose [Reserve] entry is an aged entry, its binding entry (Invariant 1, Check 1.1). The pool event balances on every reservation entry — the opening and closing balances copied from the pool's own events, whose ids the entries cite — make the arithmetic chain replayable against the pool's audit log (Check 7.1); a state in which Confirmed reservations outnumber `capacity`, or `allocated` diverges from the live set, is a conformance failure. The auditor consults no source code — the pool count, the journal and the binding are sufficient.

**Disputed double-booking — two customers claim the same unit.** An investigator inspects the Event Log for the pool: every [Reserve] carries the allocation event id and the pool event balances; every terminal action carries the `release_event_id`. If two Confirmed reservations exist against a 1-capacity pool, either `capacity` was raised by an `adjust_capacity` (an overbooking choice the pool's audit log records) or coherence was violated — and the Event Log shows which. Idempotency (Invariant 5) forecloses the retry-induced double-reserve; the dispute resolves to a recorded `adjust_capacity`, a client token-discipline failure, or a genuine finding, each provably distinct.

**Inventory-leak forensics — "free count is wrong; find the stranded slot."** An operator observes `allocated` higher than the visible live reservations. The investigator replays the Event Log: every [Reserve] (slot taken) must have either a matching terminal [Cancel Reservation]/[Expire Reservation] (slot returned) or a live Held/Confirmed reservation — and a pool allocation inside the audit horizon with no [Reserve] entry at all is the stranded slot, a leak whose precise pool and allocation event the records name. Invariant 2 (slot returned at most once) and Invariant 6 (every change journaled) are what make the leak locatable rather than a mystery in an aggregate counter.

---

## Generation acceptance

An implementation is acceptable when the checks below are provable to an external auditor given the reservation-to-pool binding and the token results map plus the Provisional Commitment, Capacity Constraint Enforcement, Duplicate Prevention, Event Log and Actor Identity instances.

### Conformance checks

```
Check 1.1: An auditor MUST count a pool's slot-holding reservations among the reservations reached by traversing the journal's reserve outcome entries for the pool AND the reservations the pool's binding entries name that the traversal does not reach, counting a reservation ONLY IF no slot-returning outcome entry names the reservation with a slot-returning state (Invariant 1.1, Composition state 15).
Check 1.2: An auditor MUST resolve EVERY traversed reservation id through the binding as a keyed lookup, rebuilding on a miss (Composition state 10).
Check 1.3: An auditor MUST NOT count binding entries in place of the traversal (Invariant 1.1).
Check 1.4: An auditor MUST report a divergence the rebuild closes as an index gap (Composition state 10).
Check 1.6: An auditor MUST report a divergence the rebuild does not close as a coherence finding (Invariant 1.1).
Check 2.1: An auditor MUST find a pool's Confirmed reservations not exceeding the pool's capacity at quiescence (Invariant 3.1).
Check 2.2: An auditor MUST take a pool's allocated not exceeding the pool's capacity from Capacity Constraint Enforcement's own acceptance (Composes 5).
Check 3.1: An auditor MUST NOT find two slot-returning outcome entries naming one reservation (Invariant 2.1).
Check 4.1: An auditor MUST read a Confirmed reservation's in-window admission from the Provisional Commitment record (Invariant 4.1).
Check 5.1: An auditor MUST find EVERY idempotency token inside the idempotency window bound to one answer (Invariant 5.1).
Check 5.2: An auditor MUST find no two outcome entries of one action carrying one idempotency token inside the idempotency window (Invariant 5.2).
Check 5.3: An auditor MUST report a window miss traceable to a violated obligation against the obligation (Invariant 5.4).
Check 6.1: An auditor MUST call Actor Identity's verify on EVERY outcome entry's attestation id (Invariant 6.2).
Check 6.2: An auditor MUST recompose the action reference from the entry's own action AND idempotency token (Invariant 8.2).
Check 6.3: An auditor MUST read verified against the recomposed action reference as the passing answer (Invariant 6.2).
Check 6.4: An auditor MUST re-run a verification answering a registry condition (Capability requirement 37).
Check 6.5: An auditor MUST report an attestation verifying against another action reference as a conformance failure (Invariant 8.2).
Check 6.6: An auditor MUST report an outcome entry carrying no attestation id as a conformance failure (Invariant 6.2).
Check 6.7: An auditor MUST report an attestation id Actor Identity answers not-known for as a conformance failure (Invariant 6.2).
Check 6.8: An auditor MUST find the intent entry carrying an outcome entry's attestation id earlier in sequence order than the outcome entry (Invariant 6.3).
Check 6.9: An auditor MUST NOT report an intent entry carrying no outcome entry as a failure (Invariant 6.1).
Check 7.1: An auditor MUST chain ONLY outcome entries citing a pool event (Action wiring 64).
Check 7.2: An auditor MUST find EVERY chained entry's pool event balances equal to the cited pool event's (Action wiring 64).
Check 8.1: An auditor MUST read the destroyed payload of an aged entry as lawful destruction AND run Check 6.1 through 6.9, Check 7.1 AND Check 7.2 over the entries whose payload stands (Capability requirement 51).
```

NOTE: EVERY check names the rule the check tests.

NOTE: watch the check over a derived index (Check 1.1).

Term registry condition: actor-unknown-in-registry | registry-unavailable — a verification answer that is the registry's state, not the composition's conformance.

### External checks

```
External check 1: An auditor needing whether a pool's capacity reflects the physical unit count MUST read the pool's declaration AND adjustment history (Capability requirement 2).
External check 2: An auditor needing the resource-availability determination confirmed MUST read Provisional Commitment's registry (Non-goal 1).
External check 6: An auditor needing Duplicate Prevention's obligations confirmed MUST read the deployment's own configuration (Capability requirement 35).
External check 7: An auditor needing the actor registry's historical material confirmed MUST read the registry (Capability requirement 37).
External check 8: An auditor needing a constituent's own guarantee confirmed MUST read the constituent's own acceptance (Composes 5).
External check 9: An auditor needing the idempotency window confirmed MUST read the deployment's own configuration (Capability requirement 1).
External check 10: An auditor needing the token max length confirmed MUST read the deployment's own configuration (Capability requirement 27).
External check 11: An auditor needing the digest function confirmed MUST read the deployment's own configuration (Capability requirement 28).
External check 12: An auditor needing the expiry sweep confirmed MUST read the deployment's own configuration (Capability requirement 3).
External check 13: An auditor needing the pool event read confirmed MUST read the deployment's own configuration (Capability requirement 17).
External check 14: An auditor needing the clock allowance confirmed MUST read the deployment's own configuration (Capability requirement 50), and the default of Term clock allowance where the configuration declares none.
External check 15: An auditor needing the audit horizon confirmed MUST read the deployment's own configuration (Capability requirement 51).
External check 16: An auditor needing the retention floor confirmed MUST read the deployment's own configuration (Capability requirement 52, Capability requirement 53).
External check 17: An auditor needing a pool's removal confirmed after the reservations bound to the pool MUST read the deployment's own configuration (Capability requirement 54).
```

---

## Non-goals

```
Non-goal 1: The composition MUST NOT decide whether a specific resource is bookable.
Non-goal 2: The composition MUST NOT model overbooking.
Non-goal 3: A deployment overbooking a pool MUST declare the pool's capacity above the physical unit count.
Non-goal 4: The composition MUST NOT seal a journal entry.
Non-goal 5: A deployment needing sealed reservation events MUST compose Audit Trail as a peer.
Non-goal 6: The composition MUST NOT schedule the expiry sweep.
Non-goal 7: The composition MUST NOT cancel a Confirmed reservation.
Non-goal 8: A deployment needing a Confirmed reservation undone MUST compose Reversal.
Non-goal 9: The composition MUST hold EXACTLY ONE slot per reservation.
Non-goal 10: The composition MUST NOT gate a reservation on authorization.
Non-goal 11: A deployment needing an authorized reservation MUST compose Permissions.
Non-goal 12: The composition MUST NOT record who replayed an idempotency token.
Non-goal 13: The composition MUST NOT authenticate a replay.
Non-goal 14: The composition MUST NOT journal a pre-attest refusal.
Non-goal 15: A deployment needing attempt-level visibility MUST compose Event Log around the call surface.
Non-goal 16: The composition MUST NOT own a downstream surface.
Non-goal 17: The composition MUST NOT remove a journal entry.
Non-goal 18: The composition MUST NOT remove a pool.
Non-goal 19: A deployment needing a journal entry's payload destroyed at the audit horizon MUST compose Retention Window.
```

Term pre-attest refusal: a refusal answered ahead of the attestation — a malformed input, a token collision, a replay.

Term downstream surface: pricing, waitlisting or fulfilment of a reservation.

NOTE: the owners — an expiry sweep outside the composition (Non-goal 6, Expiry sweep 1); a group-booking composing extension (Non-goal 9); [Retention Window](../atoms/retention-window.idd), whose purge a deployment composes around the journal (Non-goal 17, Non-goal 19).

---

## Edge cases

### Clock semantics

```
Clock semantics 2: A deployment needing a verifiable wall-time anchor MUST compose Trusted Timestamping.
Clock semantics 3: IF no Trusted Timestamping anchor EXISTS THEN the composition MUST read Event Log insertion order as authoritative.
```

### Concurrency

```
Concurrency 1: The composition MUST rest a race between two resolving actions on one reservation on Provisional Commitment's single resolution.
Concurrency 4: The composition MUST NOT serialize a single pool call of the composition's own.
```

### Expiry sweep

```
Expiry sweep 1: An expiry sweep MUST call [Expire Reservation] for a reservation whose window reading EQUALS lapsed.
Expiry sweep 4: A deployment needing a tight free count MUST declare the eager expiry sweep.
Expiry sweep 5: A reservation held past the longest reservation lifetime MUST NOT count as a coherence finding.
```

---

## Composition notes

These are adjacent compositions, **not** constituents of this composition:

- **[Idempotent Reservation](./idempotent-reservation.md)** — the precursor: Provisional Commitment and Duplicate Prevention, the idempotency surface without pool arithmetic. This composition is its pool-aware superset; a deployment that needs retry-safe holds but no bounded pool uses Idempotent Reservation directly.
- **[Audit Trail](./audit-trail.md)** (substrate, peer) — a deployment whose reservation events require tamper-evident seals composes Audit Trail as a peer, beside the bare Event Log and Actor Identity pairing (Non-goal 4 and 5).
- **Reversal** *(forthcoming)* — produces a compensating action that un-books a Confirmed reservation and, where the slot should re-open, returns it to the pool. This composition deliberately excludes un-booking a firm reservation; Reversal is the composing pattern that adds it.
- **Trusted Timestamping** *(forthcoming)* — binds Event Log insertion order to verifiable wall-time where reservation or settlement timestamps have legal force.

---

## Terms

Each `[Term]` marker above links to its term entry here; a term entry states what the concept *is*, in plain English, and its **Kind**, and — for a Field, a Parameter or a wire Member — carries the one **Projection** line where the concrete name stays visible on the pattern. The composition's own concepts are the four state-changing actions it exposes and the read-only query, the per-invocation action reference, the parameters digest it keys retries by, and its own pool answers. Allocation coherence itself (Invariant 1) is a structural property, not a datum. The deployment settings keep their wire spellings in configuration — `idempotency_window`, `expiry_sweep`, `pool_event_read`, `journal_retention_ordering`, `token_max_length`, `digest_function` — and the two maps theirs in an implementation, `reservation_to_pool` and `token_results`; the pattern names each in English where it declares it. *(annotation.md Terms registry; representational only — it changes no guarantee, invariant, or behavior of the composition above.)*

### Vocabulary

Term actors: the composition; the constituents; the host; the transition; a deployment; an auditor; a caller; an operator; an investigator; an invocation; an action; a state-changing action; a resolving action; a slot-returning action; a read-only query; a replay; an expiry sweep; the rebuild; a reservation; a hold; a pool; a slot; a binding entry; a token results entry; an intent entry; an outcome entry.

Term records: the intent entries and outcome entries the composition appends to the journal — each an Event Log event carrying one action below — and the binding and token results entries.

Term record verbs: address, alert, allocate, answer, authenticate, bind, call, cancel, carry, chain, change, close, commit, compare, compensate, compose, configure, confirm, copy, count, decide, declare, derive, evict, find, gate, hold, inherit, inject, journal, key, leave, make, mint, model, name, normalize, order, own, place, re-run, reach, read, rebuild, recompose, record, release, remove, report, resolve, rest, retain, schedule, seal, serialize, serve, set, settle, stamp, store, supply, take, validate, verify, write.

Term value sets: action = reserve_intended | reserve | confirm_intended | confirm_reservation | cancel_intended | cancel_reservation | expire_intended | expire_reservation. The rest are declared where the section that owns each declares it: action type, position, slot-holding state, slot-returning state, constituent-terminal state, expiry sweep.

Term bounds: audit horizon (journal_retention_ordering), clock allowance, coherence proof period, longest reservation lifetime, token max length (token_max_length), idempotency window (idempotency_window).

Term cadences: empty.

Term qualifiers: migrated — rewritten in GRACE lang v0.61 (2026-09-23).

Term terms: composition, constituents, reservation, reservation id, journal, journal entry, reservation-to-pool binding, binding entry, aged entry, clock allowance, token results map, action type, parameters digest, business parameter, idempotency window, expiry sweep, pool event read, token max length, digest function, audit horizon, retention floor, longest reservation lifetime, coherence proof period, seam, now, envelope, position, reservation reading, slot-held reading, state-changing action, resolving action, slot-returning action, settling, replay, matching token results entry, action reference, journaled digest, own entry, intent entry, outcome entry, slot-returning outcome entry, admitted reserve, pool event balances, witness balance, terminal state, slot-holding state, slot-returning state, constituent-terminal state, bound slot-holding count, quiescence, divergence, registry condition, pre-attest refusal, downstream surface, reserve intent, reserve outcome entry, confirm intent, confirm outcome entry, cancel intent, cancel outcome entry, expire intent, expire outcome entry.

Term cited: Execution Contract Conformance 8 — the recursive inheritance of a constituent's guarantees. The section titled Composition state in `execution-contract.md` — the derived-index, truth-bearing and extraction-pending classifications. The section titled Logic Confinement Principle in `execution-contract.md` — the seam. Execution Contract Logic confinement 7 — the clock's guarantees are the deployment's. Execution Contract Logic confinement 18 — the clock allowance and its default. commitment id, place hold, confirm, release, expire, resource, requester, duration, window reading, open, lapsed, Held, Confirmed, Released, Expired, not-held, window-elapsed, window-not-elapsed, resource-unavailable: Provisional Commitment. pool id, capacity, allocated, allocate, declare pool, query, audit log, audit event, allocation event, release event, allocation event id, release event id, opening balance, closing balance, over-capacity, suspended, closed: Capacity Constraint Enforcement. check, record, seen, not-seen: Duplicate Prevention. append, event id, sequence number, recording instant, payload cap, invalid-payload: Event Log. attest, verify, attestation id, actor reference, credential, actor registry, invalid-credential, actor-unknown-in-registry, registry-unavailable: Actor Identity.

Term composing patterns: [Idempotent Reservation](./idempotent-reservation.md); [Audit Trail](./audit-trail.md); Reversal *(forthcoming)*; Trusted Timestamping *(forthcoming)*; [Erasure Tombstone](../atoms/erasure-tombstone.idd); [Permissions](../atoms/permissions.idd).

Term reserve intent: the reserve_intended entry.

Term reserve outcome entry: the reserve entry — the [Reserve] outcome.

Term confirm intent: the confirm_intended entry.

Term confirm outcome entry: the confirm_reservation entry — the [Confirm Reservation] outcome.

Term cancel intent: the cancel_intended entry.

Term cancel outcome entry: the cancel_reservation entry — the [Cancel Reservation] outcome.

Term expire intent: the expire_intended entry.

Term expire outcome entry: the expire_reservation entry — the [Expire Reservation] outcome.

#### Reserve

The composition's core action: it takes one slot of a pool and opens a provisional hold bound to it — the capacity gate and the hold are bound, so the slot is allocated only if the hold is taken (Action wiring 45 through 56, Action wiring 62 through 64, Action wiring 78 and Action wiring 79). Answers the reservation id, [Pool Closed], [Pool Capacity Exceeded] or a relayed refusal. Idempotent under retry.

Kind: Operation

#### Confirm Reservation

The action that confirms a held reservation into a firm booking. **The slot is not released** — a Confirmed reservation keeps its unit, so allocated is unchanged. Answers window-elapsed for a lapsed hold, the *no confirmation of a lapsed hold* guarantee (Invariant 4).

Kind: Operation

#### Cancel Reservation

The action that cancels a held reservation and **returns its slot to the pool, in order, exactly once** — Provisional Commitment's release, the pool release and the outcome entry, written in one transaction (Invariant 1 and 2).

Kind: Operation

#### Expire Reservation

The action an expiry sweep calls on a held reservation whose window has lapsed: it drives Provisional Commitment's expire and returns the slot in the same order and under the same exactly-once discipline as [Cancel Reservation], differing only in the transition and the window-not-elapsed guard.

Kind: Operation

#### Query Reservation

The read-only query answering a reservation's state, its pool and whether it holds a slot now (Action wiring 114 through 118). Writes no journal entry.

Kind: Operation

#### Action Reference

The per-invocation reference an attestation binds to: the action type and the idempotency token joined by a colon, `reserve:tok_a1`. Actor Identity verifies a proof against its recorded action reference, so a reference shared by every act of a kind would make every such attestation substitutable; this one binds the proof to one act, and an auditor recomposes it from the entry's own fields (Check 6.2).

Kind:       Field
Field of:   the attestation
Role:       the act the proof binds to
Projection: action_ref

#### Parameters Digest

The collision-resistant digest of a call's business parameters, computed at the seam by the digest function and injected — never the actor reference, never the credential, so a retry presenting freshly minted credential material still matches and no secret persists in digest form (Composition state 19 through 21).

Kind:       Field
Field of:   the token results entry
Role:       the retry key's parameter check
Projection: parameters_digest

#### Pool Closed

The composition's own answer from [Reserve], answered and not refused, when the pool is Closed or Suspended to new reservations. It maps Capacity Constraint Enforcement's closed and suspended allocate refusals to one code — a deliberate collapse that discards the retry-once-resumed signal suspended carries; a caller needing the distinction reads the pool's own query, and this boundary reports only that no new reservation is admitted now.

Kind:       Member
Member of:  the reserve answer
Role:       Outcome
Projection: pool-closed

#### Pool Capacity Exceeded

The composition's own answer from [Reserve], answered and not refused, when the pool is full: Capacity Constraint Enforcement's allocate refuses past capacity. The observable form of the *no oversell* guarantee (Invariant 3) at the capacity gate.

Kind:       Member
Member of:  the reserve answer
Role:       Outcome
Projection: pool-capacity-exceeded

<!-- Term registry — shortcut-reference definitions. These produce no visible
     output; each resolves a [Term] marker to its term entry heading above (kramdown
     auto-generates the heading anchors on GitHub Pages). Standard CommonMark /
     kramdown; no plugin required. -->

[Reserve]: #reserve
[Confirm Reservation]: #confirm-reservation
[Cancel Reservation]: #cancel-reservation
[Expire Reservation]: #expire-reservation
[Query Reservation]: #query-reservation
[Action Reference]: #action-reference
[Parameters Digest]: #parameters-digest
[Pool Closed]: #pool-closed
[Pool Capacity Exceeded]: #pool-capacity-exceeded

---


## Standards references

- **ISO (International Organization for Standardization) 9001 clause 8.5.2 / clause 8.5.4 (identification, traceability, preservation of outputs)** — the reservation lifecycle's traceable per-unit arc inherits from Provisional Commitment.
- **PCI DSS (Payment Card Industry Data Security Standard) Requirement 10 (logging and monitoring)** — the Event Log journal plus Actor Identity attribution on every reservation event produce the audit evidence for payment-adjacent holds (credit-limit and authorization holds are Provisional Commitments against a credit pool).
- **IATA (International Air Transport Association) Resolution 830a / NDC (New Distribution Capability — IATA's airline retailing standard) (airline reservation and distribution)** — seat-inventory holds against a bounded cabin are the canonical Reserve from Pool case: a pool per cabin class, a hold per booking, confirm/cancel/expire returning inventory.
- **Joint Commission care-coordination standards** — hospital bed and resource allocation as a bounded pool with attributed, journaled holds; the no-oversell guarantee is the patient-safety form of allocation coherence.
- **GS1 (the global supply-chain standards organization) / supply-chain inventory-reservation conventions** — warehouse unit reservation against available-to-promise pools; allocation coherence is the available-to-promise accuracy guarantee.
- **IETF (Internet Engineering Task Force) draft-ietf-httpapi-idempotency-key-header; ISO 20022 (the financial-industry messaging standard) message uniqueness** — the idempotency surface inherited from the Idempotent Reservation precursor.

The five constituents carry their own deep standards inheritance — see each constituent's Standards references.

---

## Status

`doing` — see the Ledger.

<details markdown="block">
<summary>
    <h2 id="ledger" style="display: inline-block; margin-left: 1.5rem;">Ledger</h2>
</summary>

```
status: doing
formal: verified — reserve-from-pool.tla + 23 twins and reserve-from-pool-retry.tla + 14 twins, re-derived 2026-11-09 (it was verified 2026-06-04 over four atomic steps and the retired atomic trio): one pool and its reservations as Provisional Commitment keeps them, the hold's window, the pool's allocated count, the binding entry outside the transaction with its rebuild, the journal's reserve and slot-returning outcome entries with their retention (Capability requirement 48, 49), and the order of the writes inside each action (the attestation, the intent entry, the allocate before the hold, the transition before the release, the outcome entry last); the retry layer as its own model: Duplicate Prevention's window, the token results map, the journal read on a token the guard has not seen, the attestation and the outcome entry; Invariants 1.1, 1.5, 2.1, 3.1, 4.1, 4.2, 5.1, 5.2, 5.3, 6.1, 6.3, 6.4, 8.1 and 8.2 checked, with Check 1.1, Wiring decision 2, 3 and 6, Action wiring 7, 18, 26, 45, 62, 80, 81, 87, 91, 106, 110, 125 and 126, Composition state 6 and 22, and Capability requirement 48 and 49; settled answers and every refusal leave the reservation and the pool as they were, and the pool's own answers, the entries' fields, the clock and the seam, the auditor's reads and the deployment's configuration are not modelled; the arc and the retry layer are two models because the tokens' states times the arc's pass the checker's 200,000-state cap, and the arc holds two reservations because a third passes its depth cap of 40; reserve-from-pool.als + 17 twins (the static data model, 2026-11-12: Invariant 1.1, 1.5, 2.1, 3.1, 4.1, 4.2, 5.1 through 5.3, 6.1 through 6.4, 8.1 and 8.2, Check 1.1, Wiring decision 1, 3 and 6 and Non-goal 9, 12, 13 and 14 checked on every state of the pools with their allocation and release events, the reservations, the binding, the journal's intent and outcome entries with their attestation ids and sequence numbers, the token results map and the attestations, and on every answer a call gives against what it read, a cross-check with the TLA+ models but for Invariant 6.2 and the Non-goal rows; nothing testable in Alloy for Invariant 5.4 (a deployment condition), Non-goal 1 through 6, 8, 10, 11, 15 and 16, Clock semantics 1 through 3, Concurrency 4 and Expiry sweep 4 (another pattern's or the deployment's, an absence no record holds), and Expiry sweep 1 left to TLA+ (liveness); the model found that Invariant 5.1 as written does not hold beside Invariant 5.3, since a confirm and a cancel of one reservation carry one parameters digest, the reservation id being their only business parameter, so under one token Action wiring 6 answers the second token-collision where the first answered ok, and it is checked under one action type); coverage 2026-11-10 (unit formal: more coverage for the yes votes), 2026-11-12: owed rows: Expiry sweep 1, 2026-11-09
last gate: 2026-11-29 — Final Critique 18, a delta round (diff base 6e98e08e, 14 labels: Composes 5, Composition state 19, Capability requirement 50, Action wiring 24, 29, 51, 56, 80, 88, 116, 121 and 122, Check 7.2 and External check 2, the reach of the grammar batch, the .idd renames and Execution Contract Logic confinement 18's default, with the closure-table rows and the entries that cite them), one reader (Linus opencode-go/beam-free; GRID and EOS not run; the Claude reader off), frozen at 88139153 — foundational count 1, not clean, no sample (the settle's own, which no reader and neither triage drew: Capability requirement 50 made the deployment MUST supply the clock allowance, where Execution Contract Logic confinement 18 now has a specification state a default of 1 second, never blank (Logic confinement 15), so a deployment that declares none meets one build that refuses to start and one that starts on the default, and both conform to the Execution Contract; cured: Capability requirement 50 says MAY supply, Term clock allowance states the default of 1 second where a deployment declares none, and External check 14 names that default where the configuration declares none, as Communication, Medication Order, Observation, Selective Disclosure and Authenticated Actor state it; Linus's five foundational findings, none a defect, placed so by both triages: each assumed that an atom's storage-failure at the app's call, or a refusal after the allocate, leaves the action's earlier writes committed, when Execution Contract Constituent failure 1, Database 1 and Read 4 commit none of them, and recording-failure carrying intent is the code that commits nothing, Term position naming it the retry bit, the act may run again; its refining finding, that Duplicate Prevention's record comes last, refuted by the same rules and by Action wiring 12, 14, 19 and 122; and the checker's hits, false or no defect: constituents' codes passed through, the page's own token-collision landed by Action wiring 6, 7 and 15, and the Intent's citation of Provisional Commitment's Invariant 7); 2026-11-22 — Final Critique 17, a delta round (the reach of Final Critique 16's cure, 5 rules: Action wiring 80, 81, 116 and 117, Check 5.2, with the closure table's rows that cite them), one reader (Linus opencode/minimax-m3), frozen at 6e98e08e — foundational count 0 after the blind second triage, clean, one sample; Linus's one foundational claim (two concurrent resolving actions on one reservation carrying one token each write an outcome entry, so Check 5.2 breaks, no rule consulting the token results map) refuted by both triages: Action wiring 5, 8, 9, 10 and 12 through 15 consult the token results map and the journal for the token and Action wiring 125 and 126 close the different-digest and attested cases, Execution Contract Database 2 serializes two actions on one record so the later reads what the earlier committed, and Concurrency 1 rests the race on Provisional Commitment's single resolution where a confirm outcome entry follows only an ok transition (Action wiring 92); its refining R1 and rhetorical H1 are one phrasing fault ("the rebuild Composition state 10 states finds" in Action wiring 80 and 116), cured by writing the citation as the corpus does, "the rebuild (Composition state 10) finds" (placed refining by the first triage, rhetorical by the blind second); its refining R2 (Composition state 11 undefined in the delta set) refuted, Composition state 11 stands on the page; 2026-11-22 — Final Critique 16, a full round, three passes (GRID glm-5.3-flash, its first read on nemotron-3.5-super-vl-free lapsed on a spent allowance after its report, EOS gpt-6-luna, Linus beam-free), frozen at 132f19c — foundational count 1, not clean, no sample (Linus's one: Action wiring 80 and 116 answered not-known on a binding entry the derived index lacked, where Execution Contract Derived index 1 obliges the rebuild first, so one build answered not-known for a reservation Provisional Commitment holds and another rebuilt: cured, both rules read after the rebuild Composition state 10 states, Action wiring 81 and 117 with them; GRID's four and EOS's one refuted or placed lower: a refused place hold leaves no slot taken (Execution Contract Read 4, 7 and Database 1 name the case), a release's storage-failure fails the whole action (Constituent failure 1), Term position's intent arm is true because the intent entry is erased with the refused action's transaction (placed by Opus), the pool event read, refuted again as in Final Critique 15; the live idempotency token in records placed refining by Opus, the ambiguity being Logic confinement 21's word token, its cure held for the Execution Contract; refining cured: the closure table spec-format requires, Check 5.2 names the outcome entries, Action wiring 117 selects the commitment by the reservation id; refuted: Invariant 7 in the Intent (Provisional Commitment's own), the token results map's eviction (Composition state 16 and 22), the slot-held reading's two rules, the NOTE on the attempt a refusal erases (Read 7)); 2026-11-18 — Final Critique 15, a delta round, one reader (Linus minimax-m3), frozen at 978cf49 — foundational count 0 after the blind second triage, clean, one sample; Linus's report claimed 2 foundational (the pool event read has no source in Capacity Constraint Enforcement's declared surfaces, refuted by Capability requirement 17 and 19, Composes 13 and 14 and External check 13, the read being a deployment-supplied capability keyed on the atom's addressable event id; Check 4.2's retirement against Logic confinement 19, refuted: no two conforming builds differ, Check 4.1 reads the window from the record, and the restoring cure breaks Term aged entry), 7 refining (cured: Action wiring 127 states the slot-held reading's converse, Capability requirement 39, 40 and 43 and Clock semantics 1 deleted for Logic confinement 3 and 7, Logic confinement 3 cited in Capability requirement 41; open line 2026-11-18-a for the clock allowance; refuted: the attestation left by a failed action) and 3 rhetorical; 2026-11-06 — Final Critique 14, a delta round, frozen at a896453 — foundational count 0, clean, one sample; 2026-11-06 — Final Critique 13, full, three passes (GRID, EOS, Linus) — 2 foundational (a reserve or other own outcome entry journaled under a different digest met no rule, cured by widening Action wiring 125 and the digest condition of Action wiring 18; a slot-returning outcome entry could be destroyed while its binding entry stood, cured by Capability requirement 49), GRID's one foundational refuted (Execution Contract Database 1 and Read 4), not clean, no sample

retired labels: 147, listed in [the history](reserve-from-pool.hist.md)
open: none
```

</details>

<details markdown="block">
<summary>
    <h2 id="decisions" style="display: inline-block; margin-left: 1.5rem;">Decisions</h2>
</summary>

Decisions are kept in [the pattern's history](./reserve-from-pool.hist.md#decisions), one dated entry for each turn the pattern took; everything smaller lives in the commit that made it: `git log -- compositions/reserve-from-pool.md`.

</details>

NOTE: End of Reserve from Pool.
