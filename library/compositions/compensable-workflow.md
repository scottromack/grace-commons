---
title: Compensable Workflow
id: 19
audience: common
nav_order: 12
---

# Compensable Workflow

<details markdown="block">
<summary>Table of contents</summary>
1. TOC
{:toc}
</details>

**Frozen** (2026-11-29): this pattern takes no more review rounds and dissolves into atoms and bonds after 1.0.0; where an atom's page differs, the atom is right.


## Summary

Compensable Workflow wires two building blocks — a workflow state machine (a process that moves through a declared sequence of steps, one step current at a time) and an event log (an add-only record of everything that happens) — so that a multi-step process can be undone *as a whole* even after some of its steps have already had real-world effects.

The trick is that each forward step is recorded together with a **compensating action**: a second step that reverses the first one's effect, the way a refund reverses a charge or a cancellation reverses a reservation. While everything is going well the compensable workflow just advances, step by step. If a step fails (or someone cancels), the compensable workflow runs the compensating actions for the steps that already finished, in reverse order — so the process ends up either fully done or fully undone — or, where a compensation cannot succeed, visibly halted for an operator — never silently stranded half-finished.

(A guarantee that appears only when the two building blocks are combined is called an *emergent guarantee*; here the headline one is **all-or-compensated** — no finished step's real-world effect is left standing after an abort.)

Because the engine that runs a compensable workflow normally *retries* steps that may have failed, every step and every compensation must be **idempotent** — safe to run more than once with the same result — which the composition secures with a per-effect key kept in two places: its own record of which effects it has written down, and the external system's declared promise to honour the key and not apply it twice.

This is the building block for order processing, travel and financial bookings, and supply-chain flows: anywhere a sequence of real, external actions needs to come out all-or-nothing without a single database transaction wrapping them.

---

## Intent

A great many business processes are a short sequence of local steps, each touching a different system and each producing a real effect in the world: an order-fulfillment flow reserves inventory, then charges a card, then schedules a shipment; a travel booking reserves a flight, then a hotel, then a car; a money transfer debits one account, then credits another. The steps are not in one database, so there is no single transaction spanning them. If a later step fails, the earlier steps have already happened — the card is charged, the inventory is held — and the process needs *all-or-nothing* semantics anyway: either the whole sequence commits, or its effects are undone.

A *distributed transaction* — a protocol that locks every participating system and commits or rolls back all of them atomically (two-phase commit and its kin) — is the textbook answer and the one real systems routinely refuse: it couples the services, holds locks across network boundaries, and fails badly under partition. The *compensable workflow* is the alternative. A compensable workflow runs the steps as independent local commits and, for each step, records a **compensating action** — a second forward operation that semantically reverses the first (a refund reverses a charge; a release reverses a reservation). On failure or cancel, the compensable workflow executes the compensating actions for the steps that already completed, in reverse order. The net effect is *eventual* all-or-nothing — the compensable workflow ends either committed or fully compensated — achieved without any distributed lock.

The two constituent atoms supply the halves this needs and neither supplies the whole. [State Machine](../atoms/state-machine.idd) governs the step sequence: a deployment-declared set of states and transitions, exactly one current state at all times, and every admitted fire appended to the app's journal as a fire record, the fire records replaying deterministically to the current state (its Invariants 2 and 7). But it only ever *advances or refuses* — it has no surface for reversing a transition that already fired, and it deliberately does not evaluate the conditions under which a step should be abandoned (its Invariant 8, guard-gating without evaluation). [Event Log](../atoms/event-log.idd) supplies the durable, append-only, total-ordered record of what actually happened (its Invariants 1, 3) but takes no action on it. This composition is the wiring that turns the two into a compensable workflow: each forward step, on completing, appends an event that registers its compensating action; the compensable workflow's progress is derived from that log, and the State Machine current state is the spine brought to it; and an emergent *advance-or-compensate* action drives the compensable workflow forward step by step or, once a step fails or the compensable workflow is cancelled, runs the registered compensations in reverse.

The sharpest way to locate this pattern is against the database's history. Every committed version of a record stays readable (Execution Contract Database 5), so a write inside the database is reversed by **restoring the version before it**: the record comes back as it stood. That works only when an action's entire effect lives inside the database, and it stops working exactly where an action sends email or charges a card, where restoring a record undoes nothing in the world. That boundary is the compensable workflow's whole reason to exist. A charge is not undone by restoring the record of the charge — the money has already moved — so the compensable workflow reverses it by recording and running an explicit compensating action (a refund), which is itself a real, recorded forward effect. **Restoring a version versus running a compensating action** is the line between the two.

This composition is **not a new primitive.** State Machine and Event Log are unchanged; the compensating action is a *particle*, a recorded closure — a captured operation-plus-arguments paired to a forward step — not an atom in its own right. The compensable workflow's progress carries no state that is not derivable from the step/compensation log. It is also, deliberately, **not a distributed-transaction protocol** and **not the durable-execution engine** that runs it. How the steps are driven and retried — a Temporal-style replay engine, a message queue, hand-rolled orchestration code — and whether the steps coordinate through a central orchestrator or by reacting to each other's events (*orchestration versus choreography*) are **realization choices below the contract**: a compensable workflow is one of the named realizations of the distributed-atomicity obligation (database transaction / compensable workflow / queue) the obligation-realization boundary sketched in [`working-ideas/outbound-contract-ports.md`](https://github.com/scottromack/grace-commons/blob/main/working-ideas/outbound-contract-ports.md), a working idea the Execution Contract does not yet carry. What this spec owns is the part that boundary does *not* capture — the step-to-compensation pairing, the reverse-order compensation discipline, and the two emergent invariants (all-or-compensated, and idempotency under retry). A refund is a domain-meaningful act with its own recorded effect, not the transparent rollback of a database transaction; that domain meaning is what earns this a composition spec rather than a single line in the realization registry.

---

## Composes

- **[State Machine](../atoms/state-machine.idd)** — the phase spine the progress is brought to.
- **[Event Log](../atoms/event-log.idd)** — the step log, the compensable workflow's one durable record.

```
Composes 1: EXACTLY ONE State Machine instance MUST serve the composition.
Composes 2: EXACTLY ONE State Machine workflow MUST serve a compensable workflow.
Composes 3: EXACTLY ONE Event Log instance MUST serve the composition.
Composes 4: The composition MUST change the spine through State Machine's fire alone.
Composes 5: The composition MUST record a compensable workflow's events through Event Log's append alone.
Composes 6: The composition MUST NOT reverse a fired transition.
Composes 7: The composition MUST NOT read the spine for a compensable workflow's progress.
Composes 8: The composition MUST decide EVERY compensation at the composition's own boundary.
Composes 9: The composition MUST NOT change a constituent's spec.
Composes 10: The composition MUST inherit a constituent's invariants PER Execution Contract Conformance 8.
Composes 11: A deployment MUST NOT fire a spine transition outside the composition.
Composes 12: A deployment MUST NOT append an event to the Event Log instance outside the composition.
Composes 13: EVERY event the composition appends MUST carry the compensable workflow id.
```

Term composition: this pattern's wiring of [State Machine](../atoms/state-machine.idd) and [Event Log](../atoms/event-log.idd) — the step log, the five actions and the replay.

Term constituents: [State Machine](../atoms/state-machine.idd), [Event Log](../atoms/event-log.idd).

Term compensable workflow: one run of the composition, from [Start Compensable Workflow] to a terminal outcome, served by one spine and one step log.

Term spine: the State Machine workflow serving a compensable workflow — the progress's follower, never the progress's source.

Term step log: a compensable workflow's events in the Event Log instance serving the composition — the events that carry the compensable workflow id, and the compensable workflow's sole truth.

Two neighbours, named here so the boundaries are explicit. [Execute Gated Workflow](./execute-gated-workflow.md) is the **sibling over the same spine**: it also wires State Machine, but for *human-approval gating of forward progress* (a transition fires only after a real Approval Step is Approved). This composition wires the same spine for *failure-compensation of completed steps*. The two are orthogonal — a regulated compensable workflow would compose both. The database's history is the **complement**, reversing a write inside the database by restoring the version before it (Execution Contract Database 5) where this composition reverses by compensating action (see Intent). The [Audit Trail](./audit-trail.md) regulated-audit substrate is deliberately *not* composed in this base shape (Non-goal 12).

---
## Composition logic

### Composition state

```
Composition state 1: The step log IS AUTHORITATIVE FOR a compensable workflow's progress.
Composition state 2: The composition MUST derive EVERY log projection from the step log PER the replay.
Composition state 3: The composition MUST NOT store a log projection.
Composition state 4: The composition MUST store EXACTLY ONE compensable workflow record PER compensable workflow.
Composition state 5: A compensable workflow record MUST carry the compensable workflow id, the definition reference, the subject reference AND the start instant.
Composition state 6: The composition MUST NOT change a compensable workflow record.
Composition state 7: IF a call that writes finds no compensable workflow record for the compensable workflow id THEN the call MUST rebuild the compensable workflow record from the start event alone.
Composition state 8: The composition MUST take the compensable workflow id from State Machine's instantiate.
Composition state 9: The composition MUST read the start instant from the start event's recording instant.
Composition state 10: The composition MUST NOT read a clock beyond the one reading Execution Contract Logic confinement 19 gives a composition action.
Composition state 11: The composition MUST derive a step's effect key from the compensable workflow id AND the step.
Composition state 12: The composition MUST derive a compensation's effect key from the compensable workflow id, the step AND the compensation reference.
Composition state 13: The composition MUST NOT mint an effect key PER attempt.
```

Term log projection: the progress, the completed steps, the unresolved attempts, the compensation registry and the applied effects — each a derived index by the section titled Composition state in `execution-contract.md`, rebuilt by the replay and stored nowhere; past the step log's own horizon each is derived and nothing more, since each is rebuilt from the step log alone and none carries a truth the step log does not, so none names an atom to extract (Non-goal 19, Non-goal 20).

Term progress: the phase, the current step and, once reached, the outcome — how far a compensable workflow has got.

Term current step: the step the newest attempt marker in the step log names, or no step where the step log carries no attempt marker.

Term compensable workflow records: every compensable workflow record the composition stores — a projection of the start events, never a second truth, which only the deployment's own index reads, since the composition enumerates none (Non-goal 15, Non-goal 16).

Term compensable workflow id: the State Machine instance id issued for the spine, which names the compensable workflow for the compensable workflow's whole life.

Term definition: the deployment-declared step and compensation sequence a [Start Compensable Workflow] call carries and the start event records, a structured value of a type of its own and never a string (Execution Contract Input 1) — for each step its name, its target action and that action's inputs, whether it is an effect step, its step marker where it has one, and its compensating action with that action's input envelope where it has one.

Term definition reference: the opaque reference to the definition the compensable workflow record keeps, which the caller supplies with the definition at [Start Compensable Workflow] and the start event records as the call carries it (Execution Contract Input 4).

Term start instant: the recording instant Event Log stamped on the start event.

Term completed steps: the steps whose step completion event landed and whose compensation run event has not, newest last.

Term unresolved attempts: the set of attempt markers no later resolving event resolves and whose effect key is not in the applied effects — a resume marker is a member beside the attempt marker it resumes, both under one effect key, and a halted advance appends one resume marker PER named step of a halt naming more than one step (Action wiring 15, Action wiring 49).

Term compensation registry: the map from a completed step to the step's compensation reference and captured inputs, as the step completion event recorded both.

Term applied effects: the set of effect keys a step completion event or a compensation run event carries — the effects already applied *and recorded*.

Term effect key: the at-most-once key an effect runs under; the same key on every attempt of one effect — an [Effect Key].

#### Replay

```
Replay 1: The replay MUST read EVERY event of the Event Log instance in sequence number order AND MUST derive the log projections from the events carrying the compensable workflow id alone.
Replay 2: IF no compensation onset event EXISTS AND no standing halt EXISTS THEN the replay MUST derive forward as the phase.
Replay 3: IF a compensation onset event EXISTS AND no standing halt EXISTS THEN the replay MUST derive compensating as the phase.
Replay 4: IF a standing halt EXISTS THEN the replay MUST derive halted as the phase.
Replay 5: IF a commit event EXISTS THEN the replay MUST derive committed as the outcome.
Replay 6: IF a compensation close event EXISTS THEN the replay MUST derive compensated as the outcome.
Replay 7: The replay MUST add a step completion event's step to the completed steps.
Replay 8: The replay MUST remove a compensation run event's step from the completed steps.
Replay 9: The replay MUST map a step completion event's step to the event's compensation reference AND captured inputs.
Replay 10: The replay MUST add the effect key of EVERY completion record to the applied effects.
Replay 11: The replay MUST hold an attempt marker in the unresolved attempts ONLY IF no resolving event EXISTS for the attempt marker AND the attempt marker's effect key IS NOT IN the applied effects.
Replay 12: The replay MUST NOT read a halt event as a resolving event.
Replay 13: The replay MUST read a step completion event as an applied effect.
Replay 14: The replay MUST produce one progress PER step log.
Replay 15: The replay MUST read the newest attempt marker's step as the current step.
```

Term replay: the named rebuild procedure Replay 1 through 15 state — the composition's only route from the step log to a log projection.

Term standing halt: the step log's newest halt event, where no resume marker follows the halt event.

Term named step: a step the standing halt names.

Term resolving event: an event following the attempt marker in sequence number order — a completion record or a compensation failure event carrying the attempt marker's effect key, or a compensation onset event naming the attempt marker's step.

### Capability requirement

```
Capability requirement 2: IF the compensation failure policy EQUALS blank THEN the composition MUST read the compensation failure policy as halt-and-surface.
Capability requirement 3: A deployment MUST set the step completion bound.
Capability requirement 4: IF the step completion bound EQUALS blank THEN the composition MUST refuse to start.
Capability requirement 5: The host MUST supply a critical section keyed by compensable workflow id.
Capability requirement 6: The host MUST exclude a second holder of one compensable workflow's critical section across EVERY node.
Capability requirement 7: The host MUST release a critical section on the holder's return.
Capability requirement 8: The host MUST release a critical section on the holder's death.
Capability requirement 11: IF the critical section EQUALS blank THEN the composition MUST refuse to start.
Capability requirement 15: A deployment MUST front EVERY target a definition names with the target key discipline.
Capability requirement 16: A deployment MUST set the effect key horizon.
Capability requirement 17: The longest attempt gap MUST NOT EXCEED the effect key horizon.
Capability requirement 18: IF the target key discipline EQUALS blank THEN the composition MUST refuse to start.
Capability requirement 19: IF the captured input cap EQUALS blank THEN the composition MUST read the definition's input envelopes as the cap.
Capability requirement 20: A deployment MUST supply the database PER Execution Contract Database 1 through 4.
Capability requirement 21: The deployment MUST supply the clock allowance at the seam PER Execution Contract Logic confinement 18.
Capability requirement 22: A deployment MUST set the halt bound.
Capability requirement 23: A deployment MUST NOT declare State Machine's string cap below the length in code points of the longest spelling the spine transitions carry (Execution Contract Input 2).
```

Term compensation order: the order a compensating phase unwinds the completed steps in — last-in-first-out, the newest completed step first.

Term compensation failure policy: halt-and-surface | continue — what a compensating phase does with a compensation the target definitely refused; halt-and-surface is the default.

Term step completion bound: the longest the attempts of one effect run under one effect key, from the bound start, before a failed roll-forward step or an unknown effect halts the compensable workflow. An invocation runs an effect once; the next [Advance]'s re-entry arm is the re-attempt, and a call observes the bound's elapsing at the call's own now, never inside one invocation (Execution Contract Logic confinement 19).

Term bound start: the recording instant of the earliest attempt marker carrying an effect key that no halt event follows.

Term bound deadline: `((bound start + step completion bound) + clock allowance)`.

Term elapsed keys: the effect keys whose bound deadline PRECEDES now.

Term now: the deployment's clock reading at the call, as Execution Contract Logic confinement 11 declares it.

Term clock allowance: the most two of the deployment's clocks may differ, as Execution Contract Logic confinement 18 declares it — spent where a call's now meets a recording instant an earlier call's reading stamped (Term elapsed keys, Term lapsed halt), and never inside one call (Execution Contract Logic confinement 19).

Term critical section: the host-supplied mutual exclusion keyed by compensable workflow id, taken by every section-taking action before the action's first read.

Term refused take: a take of the critical section the host answers with a failure in place of the critical section.

Term target: a system a step's effect or a compensating action reaches — a payment processor, an inventory service, a carrier.

Term target key discipline: a target's promise that a second call under an effect key the target applied is not applied again and answers the original result, the captured inputs included, for the effect key horizon from the first call.

Term effect key horizon: the duration the targets keep an effect key's result.

Term longest attempt gap: the longest interval from the first attempt of one effect key to a later attempt of that effect key, counting every rest inside that interval — a rest between two calls in the forward or compensating phase, which the deployment's own engine drives (Wiring decision 5), and a rest in the halted phase, which the halt bound caps (Primitive policy 28) — so Capability requirement 17 bounds the whole chain of attempts of one effect key, every rest in it included, by the effect key horizon, which the target key discipline counts from the first call.

Term halt bound: the longest a compensable workflow may rest in the halted phase and still be resumed, from the halt instant.

Term halt instant: the recording instant Event Log stamped on the standing halt.

Term halt deadline: `((halt instant + halt bound) - clock allowance)`, the allowance subtracted so that no resume follows a rest longer than the halt bound whichever of the two clocks reads the call (Capability requirement 17).

Term lapsed halt: a standing halt whose halt deadline PRECEDES now — past it no resume can follow the halt, so no attempt opens across a rest longer than the halt bound.

Term captured input cap: the largest input envelope a definition may declare for a compensating action — a byte bound over the envelope's declared fields.

### Primitive policy

```
Primitive policy 1: A section-taking action AND [Read Log] MUST answer invalid-request for a blank compensable workflow id.
Primitive policy 2: [Start Compensable Workflow] MUST answer invalid-request for a blank subject reference.
Primitive policy 3: [Start Compensable Workflow] MUST answer invalid-request for a blank definition.
Primitive policy 5: The composition MUST NOT run an effect under a blank effect key.
Primitive policy 6: The composition MUST answer invalid-request for a blank supplied reason.
Primitive policy 7: IF the phase EQUALS halted AND the horizon assertion DOES NOT EQUAL true THEN [Advance] MUST answer invalid-request.
Primitive policy 8: IF the phase DOES NOT EQUAL halted THEN [Advance] MUST ignore the horizon assertion.
Primitive policy 9: IF an overflow halt EXISTS AND the compensation inputs EQUALS blank THEN [Advance] MUST answer invalid-request.
Primitive policy 10: [Advance] MUST answer invalid-request for oversized inputs.
Primitive policy 11: IF no overflow halt EXISTS THEN [Advance] MUST ignore the compensation inputs.
Primitive policy 12: [Start Compensable Workflow] MUST answer invalid-definition for a definition carrying an unmarked irreversible step.
Primitive policy 13: A definition MUST declare an input envelope for EVERY compensating action.
Primitive policy 14: An input envelope MUST NOT EXCEED the captured input cap.
Primitive policy 15: [Start Compensable Workflow] MUST NOT instantiate the spine BEFORE sizing the largest admitted record against the payload cap.
Primitive policy 16: IF the largest admitted record EXCEEDS the payload cap THEN [Start Compensable Workflow] MUST answer invalid-payload.
Primitive policy 17: The composition MUST answer Event Log's invalid-payload at [Start Compensable Workflow] alone.
Primitive policy 18: The composition MUST NOT write captured inputs beyond the step's input envelope.
Primitive policy 19: IF a target answers oversized inputs THEN a forward advance MUST append the step completion event carrying the captured inputs truncated to the input envelope.
Primitive policy 20: IF a target answers oversized inputs THEN a forward advance MUST set the truncation mark to true.
Primitive policy 21: IF a target answers oversized inputs THEN a forward advance MUST append a halt event naming the forward phase AND the step.
Primitive policy 22: IF a target answers oversized inputs THEN a forward advance MUST answer `arguments-overflow`.
Primitive policy 23: A compensating advance MUST run an overflowed step's compensating action with the compensation inputs the step's resume marker carries.
Primitive policy 24: A compensation run event for an overflowed step MUST carry operator as the input source.
Primitive policy 25: The composition MUST NOT compensate an overflowed step from the truncated captured inputs.
Primitive policy 26: IF State Machine's instantiate answers invalid-request THEN [Start Compensable Workflow] MUST answer invalid-request.
Primitive policy 27: IF the standing halt carries a finding AND the horizon assertion EQUALS true THEN [Advance] MUST answer spine-fault.
Primitive policy 28: IF a lapsed halt EXISTS AND the standing halt carries no finding AND the horizon assertion EQUALS true THEN [Advance] MUST answer halt-lapsed.
Primitive policy 29: [Start Compensable Workflow] MUST answer invalid-definition for a definition carrying an effect step marked read-only.
Primitive policy 30: [Start Compensable Workflow] MUST answer invalid-request for a blank definition reference.
```

Term supplied reason: a reason the call carries, whatever the reason's content; an absent reason is not supplied.

Term horizon assertion: true | false — the operator's assertion, on an [Advance] from the halted phase, that a parked attempt's effect key is still inside the effect key horizon at the target.

Term compensation inputs: the reversal inputs an operator supplies on the [Advance] that resumes an overflow halt, kept on the overflowed step's resume marker.

Term overflowed step: a step whose step completion event carries the truncation mark set to true.

Term overflow halt: a standing halt carrying no finding that names the forward phase AND an overflowed step — the halt [Arguments Overflow] leaves.

Term oversized inputs: inputs carrying a field the step's input envelope does not declare, or a field over the field's byte bound.

Term input envelope: the fields a definition declares for a compensating action's captured inputs, with a byte bound on each.

Term captured inputs: the reversal inputs a target answered for a step's effect and the step completion event recorded — the `charge_id` a refund needs.

Term largest admitted record: the largest of a start event carrying the definition, a step completion event carrying the compensation reference, the full input envelope and the effect key, a resume marker carrying the full input envelope, the recorded horizon assertion and the effect key, a halt event naming every step and carrying a finding, and a compensation run event — the largest record the definition lets a compensable workflow write, an effect key counted at its longest: the compensable workflow id at State Machine's string cap (State Machine Operation 75, Execution Contract Input 2), four bytes to a code point, joined with the step AND the compensation reference as the definition spells them.

Term effect step: a declared step whose result escapes the compensable workflow's own step log — a charge, a shipment, an outbound message.

Term step marker: read-only | pivot — read-only for a step with no external effect to reverse, so never an effect step (Primitive policy 29); pivot for the commit point past which the compensable workflow only rolls forward.

Term unmarked irreversible step: an effect step declaring no compensating action and no step marker, a step following a step marked pivot excepted.

Term roll-forward step: a step marked pivot, or a step following a step marked pivot.

Term truncation mark: the step completion event's field saying the captured inputs were truncated to the input envelope.

Term input source: recorded | operator — whose inputs a compensation run reversed with: the step completion event's, or the compensation inputs an operator supplied.

### Action wiring

```
start_compensable_workflow(definition, definition_ref, subject_ref, optional reason)
  answers compensable_workflow_id
  refuses invalid-definition | invalid-payload | invalid-request | storage-failure

advance(compensable_workflow_id, optional within_horizon, optional compensation_arguments)
  answers advance result
  refuses not-known | already-terminal | invalid-request | step-failed | arguments-overflow | effect-indeterminate(indeterminate reason) | spine-fault | halt-lapsed | storage-failure(advance failure position)

cancel(compensable_workflow_id, optional reason)
  answers cancel result
  refuses not-known | already-terminal | invalid-request | step-unresolved | spine-fault | storage-failure(cancel failure position)

read_progress(compensable_workflow_id)
  answers progress
  refuses not-known | invalid-request | storage-failure

read_log(compensable_workflow_id, query)
  answers the matching events
  refuses not-known | invalid-query | invalid-request
```

Term advance result: the step the call acted on — blank where the call ran no step — and the progress the call left.

Term cancel result: compensating | halted | roll-forward — the phase a [Cancel] leaves the compensable workflow in, or roll-forward where the compensable workflow completed a roll-forward step.

Term indeterminate reason: no-verdict | target-unknown — no-verdict where no reply, a timeout or a transport failure left the effect's verdict unknown to the composition; target-unknown where the target recognized the effect key and had lost the effect's outcome.

Term advance failure position: none | effect-landed — where a storage-failure sat: none, nothing owed and no effect of the invocation stands unrecorded; effect-landed, an effect of the invocation may stand with no record the step log carries, and the attempt marker records that the effect may.

Term cancel failure position: none — the one position a [Cancel] can land, since a [Cancel] runs no effect.

```
Action wiring 1: A section-taking action MUST read the step log ONLY AFTER taking the compensable workflow's critical section.
Action wiring 2: An invocation MUST write ONLY IF the invocation holds the critical section.
Action wiring 3: An invocation whose critical section expired MUST NOT write.
Action wiring 4: An invocation whose critical section expired MUST NOT take the critical section again.
Action wiring 5: An invocation whose critical section expired MUST discard an effect reply still in flight.
Action wiring 6: An invocation MUST read a critical section lost to a host fault as an expired critical section.
Action wiring 93: IF now PRECEDES the start instant THEN [Advance] AND [Cancel] MUST answer invalid-request (State Machine Operation 20).
Action wiring 89: [Advance] MUST answer storage-failure naming none for a refused take (the section titled Step 3 failure in `execution-contract.md`).
Action wiring 90: [Cancel] MUST answer storage-failure naming none for a refused take (the section titled Step 3 failure in `execution-contract.md`).
Action wiring 91: [Read Progress] MUST answer storage-failure for a refused take (the section titled Step 3 failure in `execution-contract.md`).
Action wiring 8: The composition MUST fire a transition-bearing event's declared transition ONLY AFTER appending the transition-bearing event.
Action wiring 9: The composition MUST answer not-known for a compensable workflow id State Machine's current answers not-known for.
Action wiring 10: IF a terminal marker EXISTS THEN [Advance] MUST answer already-terminal.
Action wiring 11: [Advance] MUST NOT run an effect BEFORE running the re-entry arm.
Action wiring 15: The re-entry arm MUST re-run the effect of EVERY unresolved attempt under the attempt's own effect key EXACTLY ONE time PER re-entry arm execution PER effect key.
Action wiring 16: The re-entry arm MUST re-run the unresolved attempts PER the compensation order.
Action wiring 17: The re-entry arm MUST take a re-run's captured inputs from the target's answer to the re-run.
Action wiring 18: The re-entry arm MUST NOT take captured inputs from the invocation's memory.
Action wiring 19: A re-run MUST follow the verdict rules of the kind of the attempt marker of the attempt the re-run re-runs (Action wiring 25 through 30 AND Action wiring 60 for a step attempt event; Action wiring 36 through 38 AND Action wiring 61 for a compensation attempt event).
Action wiring 20: The composition MUST read a verdict as failed ONLY IF the target answered the failure.
Action wiring 21: The composition MUST append a step completion event ONLY IF the effect verdict EQUALS applied.
Action wiring 22: IF a next step EXISTS THEN a forward advance MUST append a step attempt event for the next step.
Action wiring 23: A forward advance MUST run the next step's effect ONLY AFTER appending the step attempt event.
Action wiring 24: IF a next step EXISTS THEN a forward advance MUST run the next step's target action with the target action's inputs under the step's effect key.
Action wiring 25: IF the effect verdict EQUALS applied THEN a forward advance MUST append a step completion event.
Action wiring 26: IF the effect verdict EQUALS failed AND the step IS NOT IN the roll-forward steps THEN a forward advance MUST append a compensation onset event naming the step.
Action wiring 28: IF the effect verdict EQUALS failed AND the step IS IN the roll-forward steps AND the step's effect key IS IN the elapsed keys THEN a forward advance MUST append a halt event naming the forward phase AND the step.
Action wiring 29: IF the effect verdict EQUALS failed THEN a forward advance MUST answer step-failed.
Action wiring 30: A forward advance MUST NOT append a compensation onset event for a roll-forward step.
Action wiring 31: IF no next step EXISTS THEN a forward advance MUST append a commit event.
Action wiring 32: A compensating advance MUST compensate EXACTLY ONE pending compensation, the compensation order's newest.
Action wiring 33: A compensating advance MUST append a compensation attempt event for the compensating action the compensating advance runs.
Action wiring 34: A compensating advance MUST run a compensating action ONLY AFTER appending the compensation attempt event.
Action wiring 35: A compensating advance MUST run a compensating action under the compensation's own effect key.
Action wiring 36: IF the effect verdict EQUALS applied THEN a compensating advance MUST append a compensation run event.
Action wiring 37: IF the effect verdict EQUALS failed AND the compensation failure policy EQUALS halt-and-surface THEN a compensating advance MUST append a halt event naming the compensating phase AND the step.
Action wiring 38: IF the effect verdict EQUALS failed AND the compensation failure policy EQUALS continue THEN a compensating advance MUST append a compensation failure event.
Action wiring 39: The composition MUST NOT skip a failed compensation.
Action wiring 40: IF no pending compensation EXISTS AND no unresolved attempt EXISTS AND no standing failure EXISTS THEN a compensating advance MUST append a compensation close event.
Action wiring 41: IF no pending compensation EXISTS AND no unresolved attempt EXISTS AND a standing failure EXISTS THEN a compensating advance MUST append a halt event naming the compensating phase AND EVERY step a standing failure names.
Action wiring 97: IF the compensation failure policy EQUALS continue THEN the composition MUST run the compensating action of a step a standing failure names ONLY IF no pending compensation EXISTS.
Action wiring 98: A forward advance AND a compensating advance MUST NOT read the conditions of Action wiring 22, 24, 28, 31, 40 AND 41 from a step log the advance appended an event to.
Action wiring 99: IF State Machine's fire answers a spine refusal for the transitions a halted advance's resume markers declare THEN the halted advance MUST append a fault halt carrying the finding AND naming the phase AND the steps the standing halt names, MUST append no resume marker, MUST NOT fire a further transition AND MUST answer spine-fault.
Action wiring 100: A call that runs the re-entry arm's re-run MUST run no next step AND no further compensation in the invocation.
Action wiring 101: A compensating advance landing a compensation failure event MUST answer the advance result.
Action wiring 102: A compensating advance landing a halt event naming the compensating phase MUST answer the advance result.
Action wiring 43: IF the effect verdict EQUALS indeterminate THEN the invocation MUST answer effect-indeterminate naming no-verdict.
Action wiring 44: The invocation MUST NOT append a resolving event for an indeterminate effect.
Action wiring 92: The invocation MUST NOT append a resolving event for an unknown effect.
Action wiring 45: The composition MUST NOT append a compensation onset event on an indeterminate verdict.
Action wiring 47: IF the effect verdict EQUALS unknown AND the effect's effect key IS IN the elapsed keys THEN the invocation MUST append a halt event naming the phase AND the step.
Action wiring 48: IF the effect verdict EQUALS unknown THEN the invocation MUST answer effect-indeterminate naming target-unknown.
Action wiring 49: A halted advance MUST append a resume marker for EVERY named step.
Action wiring 50: A halted advance MUST fire the transition back to the phase the halt event the halted advance found standing names ONLY AFTER appending the resume markers.
Action wiring 94: A halted advance MUST write the resume markers AND the transitions the resume markers declare as one transaction (Execution Contract Database 1).
Action wiring 85: IF the halt event a halted advance finds standing names the forward phase THEN the halted advance MUST append each resume marker as a step attempt event carrying the named step's effect key.
Action wiring 86: IF the halt event a halted advance finds standing names the compensating phase THEN the halted advance MUST append each resume marker as a compensation attempt event carrying the effect key of the named step's compensation.
Action wiring 53: IF Event Log's append answers storage-failure for a completion record THEN the invocation MUST answer storage-failure naming effect-landed.
Action wiring 54: IF Event Log's append answers storage-failure for a marker AND no unrecorded effect EXISTS THEN the invocation MUST answer storage-failure naming none (Execution Contract Constituent failure 1).
Action wiring 55: IF Event Log's append answers storage-failure for a marker AND an unrecorded effect EXISTS THEN the invocation MUST answer storage-failure naming effect-landed (Execution Contract Constituent failure 1).
Action wiring 95: IF State Machine's fire answers storage-failure AND an unrecorded effect EXISTS THEN the invocation MUST answer storage-failure naming effect-landed (Execution Contract Constituent failure 1).
Action wiring 96: IF State Machine's fire answers storage-failure AND no unrecorded effect EXISTS THEN the invocation MUST answer storage-failure naming none (Execution Contract Constituent failure 1).
Action wiring 57: IF State Machine's fire answers a spine refusal for a landed transition-bearing event THEN the invocation MUST append a fault halt carrying the finding AND naming the phase AND the step of the landed event.
Action wiring 58: IF State Machine's fire answers a spine refusal for a landed transition-bearing event THEN the invocation MUST NOT fire a further transition.
Action wiring 59: IF State Machine's fire answers a spine refusal for a landed transition-bearing event THEN the invocation MUST answer spine-fault.
Action wiring 60: A forward advance landing a step completion event MUST answer the advance result.
Action wiring 61: A compensating advance landing a compensation run event MUST answer the advance result.
Action wiring 62: A validated start MUST instantiate the spine with the phases AND the outcomes as the states, the outcomes as the terminal states AND the spine transitions as the declared transitions.
Action wiring 63: A validated start MUST instantiate the spine with forward as the initial state.
Action wiring 64: A validated start MUST append the start event ONLY AFTER State Machine's instantiate answers.
Action wiring 65: A validated start MUST write the compensable workflow record ONLY AFTER appending the start event.
Action wiring 67: IF [Start Compensable Workflow] answers storage-failure THEN [Start Compensable Workflow] MUST NOT answer a compensable workflow id.
Action wiring 68: An admitted start MUST answer the compensable workflow id State Machine's instantiate issued.
Action wiring 71: IF a terminal marker EXISTS THEN [Cancel] MUST answer already-terminal.
Action wiring 72: IF an unresolved attempt EXISTS THEN [Cancel] MUST answer step-unresolved.
Action wiring 73: IF a step completion event for a roll-forward step EXISTS THEN [Cancel] MUST answer roll-forward.
Action wiring 74: [Cancel] MUST append a compensation onset event ONLY IF the phase EQUALS forward.
Action wiring 75: IF the phase EQUALS compensating THEN [Cancel] MUST answer compensating.
Action wiring 76: IF the phase EQUALS halted THEN [Cancel] MUST answer halted.
Action wiring 77: An admitted cancel MUST answer compensating.
Action wiring 78: [Read Progress] MUST derive the progress from the step log PER the replay.
Action wiring 79: [Read Log] MUST answer the events of Event Log's read for the query that carry the compensable workflow id.
Action wiring 80: [Read Log] MUST NOT write.
Action wiring 83: An advance landing a terminal marker MUST answer the advance result.
Action wiring 84: A halted advance that answers no refusal MUST answer the advance result.
Action wiring 87: A [Cancel] call in the forward phase, with no terminal marker, no unresolved attempt and no completed roll-forward step, MUST append a compensation onset event.
Action wiring 88: A re-run MUST NOT append an attempt marker.
```

Term section-taking action: [Advance] | [Cancel] | [Read Progress].

Term invocation: one call of a section-taking action, from taking the critical section to the call's answer.

Term re-entry arm: the first thing an [Advance] does in the forward and compensating phases, and the first thing a halted advance does after the transition back — recognizing the invocation's own prior commits from the step log, never from process memory.

Term effect: the external act a step or a compensating action runs at a target.

Term compensation: one run of a compensating action for one completed step, under the compensation's own effect key.

Term attempt: one run of an effect under an effect key, opened by an attempt marker.

Term effect verdict: applied | failed | indeterminate | unknown — applied where the target applied the effect; failed where the target answered that the effect did not land; indeterminate where no reply, a timeout or a transport failure left the verdict open; unknown where the target recognized the effect key and answered that the target cannot say whether the effect applied.

Term forward advance: an [Advance] call finding the compensable workflow in the forward phase with no unresolved attempt.

Term compensating advance: an [Advance] call finding the compensable workflow in the compensating phase with no unresolved attempt.

Term next step: the first step the start event's definition declares that no step completion event names.

Term pending compensation: a completed step whose step completion event's compensation reference DOES NOT EQUAL blank and that no standing failure names. A blank compensation reference stands only on a step that is no effect step or on a roll-forward step, since Primitive policy 12 and Primitive policy 29 refuse every other effect step declaring no compensating action, so no effect step outside the roll-forward steps escapes the pending compensations.

Term standing failure: a compensation failure event whose step no later compensation run event names.

Term resumed attempt: an attempt a resume marker opened.

Term completion record: a step completion event or a compensation run event.

Term marker: an attempt marker, a phase marker or a terminal marker.

Term unrecorded effect: an effect the invocation ran whose verdict is not failed and whose completion record did not land.

Term spine refusal: invalid-transition | terminal | guard-not-satisfied | invalid-request — the State Machine fire refusals the spine transitions foreclose, so reaching one means the spine and the log disagree.

Term fault halt: a halt event carrying a finding.

Term finding: spine-fault naming the spine refusal State Machine's fire answered.

Term validated start: a [Start Compensable Workflow] call whose inputs and definition clear Primitive policy 1 through 16, Primitive policy 29 and Primitive policy 30.

Term admitted start: a validated start whose start event lands.

Term halted advance: an [Advance] call finding the compensable workflow in the halted phase whose horizon assertion EQUALS true, whose standing halt is no lapsed halt and, where an overflow halt EXISTS, whose compensation inputs clear Primitive policy 9 and Primitive policy 10.

Term admitted cancel: a [Cancel] call in the forward phase, with no terminal marker, no unresolved attempt and no completed roll-forward step, whose compensation onset event lands.

Term spine transitions: the ten unguarded declared transitions, each a from state, an action and a to state, whose action is the wire spelling of the type of the transition-bearing event that fires it — forward, `step_completed`, forward; forward, `compensation_begun`, compensating; forward, `compensable_workflow_halted`, halted; forward, `compensable_workflow_committed`, committed; compensating, `compensation_run`, compensating; compensating, `compensable_workflow_halted`, halted; compensating, `compensable_workflow_compensated`, compensated; compensating, `compensation_attempted`, compensating; halted, `step_attempted`, forward; halted, `compensation_attempted`, compensating. A transition-bearing event's declared transition is the one leaving the spine's current state under the event's wire spelling; the compensating self-loop under `compensation_attempted` serves the resume markers after the first.

#### Closure table

Every input an action takes, every answer a call to a constituent can meet and every verdict a target can return, with where each lands and the rule that owns the landing. A constituent call meets the answers its signature declares and the state-unavailable a failed read of the database gives every action (Execution Contract Read 1); a call that never answers is the lost answer of Execution Contract Error model 1, written no answer here. Each action is one transaction (Execution Contract Database 1), the state its guards decide on read inside it (Execution Contract Database 2); a constituent's storage-failure is the composing action's (Execution Contract Constituent failure 1), landed here as storage-failure naming a position (Term advance failure position, Term cancel failure position). A refused call writes nothing (Execution Contract Read 4).

**Inputs.**

| Action | Input | Lands | Owner |
|---|---|---|---|
| a section-taking action, [Read Log] | a blank compensable workflow id | invalid-request, nothing written | Primitive policy 1 |
| [Start Compensable Workflow] | a blank subject reference, definition or definition reference | invalid-request, nothing written | Primitive policy 2, 3, 30 |
| [Start Compensable Workflow], [Cancel] | a blank supplied reason | invalid-request, nothing written | Primitive policy 6 |
| [Start Compensable Workflow] | a definition carrying an unmarked irreversible step, or an effect step marked read-only | invalid-definition, nothing written | Primitive policy 12, 29 |
| [Start Compensable Workflow] | a definition declaring no input envelope for a compensating action, or one over the captured input cap | invalid-request, nothing written | Primitive policy 13, 14; Execution Contract Input 1, Input 2 |
| [Start Compensable Workflow] | a definition whose largest admitted record exceeds the payload cap | invalid-payload, the spine not instantiated | Primitive policy 15, 16, 17 |
| [Advance] | a horizon assertion that does not equal true, from the halted phase | invalid-request, nothing written | Primitive policy 7 |
| [Advance] | oversized compensation inputs, or none on an overflow halt | invalid-request, nothing written | Primitive policy 9, 10 |
| [Advance], [Cancel] | a now that precedes the start instant | invalid-request, nothing written | Action wiring 93 |
| [Read Log] | a query Event Log refuses | invalid-query, passed through | Action wiring 79 |

**State Machine's calls.**

| Call | Answer | Lands | Owner |
|---|---|---|---|
| instantiate, at [Start Compensable Workflow] | an instance id | the start event appended, then the compensable workflow record written, then the id answered | Action wiring 62 through 65, 68 |
| instantiate | invalid-request | invalid-request, nothing written | Primitive policy 26 |
| instantiate | invalid-declaration | not met: the string cap holds the spine's spellings | Capability requirement 23 |
| instantiate | storage-failure | storage-failure, no id answered | Action wiring 67; Execution Contract Constituent failure 1 |
| current, at every action taking an id | not-known | not-known | Action wiring 9 |
| fire, after a landed transition-bearing event | the new state | the invocation proceeds | Action wiring 8 |
| fire | storage-failure | storage-failure naming effect-landed where an unrecorded effect exists, none otherwise | Action wiring 95, 96 |
| fire | a spine refusal | a fault halt, no further transition, spine-fault | Action wiring 57, 58, 59 |
| fire, a halted advance's transition back | a spine refusal | a fault halt, no resume marker, spine-fault | Action wiring 99 |

**Event Log's calls.**

| Call | Answer | Lands | Owner |
|---|---|---|---|
| append, at [Start Compensable Workflow] | invalid-payload | invalid-payload | Primitive policy 16, 17 |
| append, elsewhere | invalid-payload | not met: the start sized the largest admitted record | Primitive policy 15, 16, Term largest admitted record |
| append, a completion record | storage-failure | storage-failure naming effect-landed | Action wiring 53 |
| append, a marker | storage-failure | storage-failure naming effect-landed where an unrecorded effect exists, none otherwise | Action wiring 54, 55 |
| append, the start event | storage-failure | storage-failure, no id answered | Action wiring 67 |
| read, at the replay | the events | the log projections | Replay 1; Action wiring 78 |
| read, at [Read Log] | the events | the events carrying the compensable workflow id | Action wiring 79 |

**The critical section.** A refused take lands storage-failure naming none at [Advance] and [Cancel] and storage-failure at [Read Progress], nothing written (Action wiring 89, 90, 91).

**A target's verdict**, at the effect a call runs.

| Verdict | Lands | Owner |
|---|---|---|
| applied | the completion record, then the advance result | Action wiring 21, 25, 36, 60, 61 |
| failed, a forward step before the pivot | a compensation onset event, step-failed | Action wiring 26, 29 |
| failed, a roll-forward step | the attempt stands for the next [Advance]; past the bound a halt event; step-failed | Action wiring 28, 29, 30 |
| failed, a compensation under halt-and-surface | a halt event, the advance result | Action wiring 37, 102 |
| failed, a compensation under continue | a compensation failure event, the advance result | Action wiring 38, 101 |
| indeterminate | effect-indeterminate naming no-verdict, no resolving event | Action wiring 43, 44, 45 |
| unknown | effect-indeterminate naming target-unknown, a halt event past the bound | Action wiring 47, 48, 92 |
| oversized inputs, a forward step | the completion record truncated, a halt event, arguments-overflow | Primitive policy 19, 20, 21, 22 |

### Wiring decision

```
Wiring decision 1: The composition MUST reverse a completed effect step by running the step's registered compensating action.
Wiring decision 2: The composition MUST NOT reverse a completed effect step by replay-skip.
Wiring decision 3: The composition MUST reverse a step from reversal inputs the step log carries for the step.
Wiring decision 4: The composition MUST NOT recompute a compensation's inputs from current state.
Wiring decision 5: The composition MUST NOT own the durable execution engine that drives AND retries the steps.
```

<details markdown="block">
<summary>WHY</summary>

The principle: when a compensable workflow aborts, each completed step that produced an external effect must be reversed by executing the specific compensating action recorded *at that step's completion* — a refund against the recorded charge, a release against the recorded reservation — run in reverse order of completion. Reversal is a new, recorded forward effect, not a deletion of history and not a recomputation of state.

The likely objection: *an event-sourced pattern already reverses a logged action by skipping its event and re-deriving state — why not event-source the compensable workflow the same way and avoid a second mechanism?* And, one level up: *if the guarantee is just "no partial visible state", isn't this merely the obligation-realization boundary — declare distributed atomicity, let the projector pick a database transaction, a compensable workflow or a queue — rather than a composition with content of its own?*

The mechanism: replay-skip reverses only effects that live entirely in the log. Re-deriving state as if an event never happened cannot un-charge a card or un-send a shipment, because those effects already left the system. The compensable workflow therefore reverses by an explicit compensating action, which is itself a real recorded effect — and *that* is content the obligation-realization boundary does not carry. The boundary promises an observable and lets a realization fulfil it; this composition additionally specifies the step-to-compensation *pairing*, the reverse-order discipline and the at-most-once obligation under retry — domain-meaningful structure, because a refund is a business act an auditor sees in the ledger, not the transparent rollback of a transaction. The compensating closure is captured at completion, with the inputs needed to reverse *that* step's specific effect, and replayed from the log, so the composition introduces no non-derivable state. The engine that drives and retries the steps stays below the contract (Wiring decision 5): its only requirement on the engine is the one Invariant 7 encodes — that it may retry, and therefore steps and compensations must be idempotent.

The result: all-or-compensated (Invariant 4) falls out of the wiring as an emergent property. In every terminal state each completed external effect is either part of a committed compensable workflow or has had its paired compensation executed, and the step log makes which of the two is true *provable*. The constituent atoms are unchanged; the guarantee lives entirely in the composition, bought with a reversal replay-skip cannot make, since an effect outside the log has no event to skip.

</details>

### Event schemas

```
{type: "compensable_workflow_started",     event_id, recorded_at, compensable_workflow_id, definition, definition_ref, subject_ref}
{type: "step_attempted",                   event_id, compensable_workflow_id, recorded_at, step, effect_key, within_horizon_asserted, compensation_arguments}
{type: "compensation_attempted",           event_id, compensable_workflow_id, recorded_at, step, effect_key, within_horizon_asserted}
{type: "step_completed",                   event_id, compensable_workflow_id, recorded_at, step, compensation_ref, captured_arguments, arguments_overflow, effect_key}
{type: "compensation_run",                 event_id, compensable_workflow_id, recorded_at, step, effect_key, arguments_source}
{type: "compensation_failed",              event_id, compensable_workflow_id, recorded_at, step, effect_key}
{type: "compensation_begun",               event_id, compensable_workflow_id, recorded_at, step}
{type: "compensable_workflow_halted",      event_id, compensable_workflow_id, recorded_at, phase, steps, finding}
{type: "compensable_workflow_committed",   event_id, compensable_workflow_id, recorded_at}
{type: "compensable_workflow_compensated", event_id, compensable_workflow_id, recorded_at}
```

```
Event schema 1: The composition MUST append an event carrying EXACTLY ONE OF the ten event types.
Event schema 2: The composition MUST NOT change an appended event.
Event schema 3: A start event MUST carry the compensable workflow id, the definition, the definition reference AND the subject reference.
Event schema 4: An attempt marker MUST carry the step AND the effect key.
Event schema 5: A step completion event MUST carry the step, the compensation reference, the captured inputs, the truncation mark AND the effect key, the compensation reference AND the captured inputs standing blank for a step declaring no compensating action.
Event schema 6: A resume marker MUST carry the recorded horizon assertion.
Event schema 7: A compensation run event MUST carry the step, the effect key AND the input source.
Event schema 8: A compensation failure event MUST carry the step AND the effect key.
Event schema 9: IF a failed effect begins the compensating phase THEN the compensation onset event MUST carry the failed step.
Event schema 10: A halt event MUST carry the phase the halt names for the resume AND the steps the halt event names.
Event schema 11: A fault halt MUST carry the finding.
Event schema 12: A resume marker for the overflowed step an overflow halt names MUST carry the compensation inputs.
Event schema 13: A compensation onset event a [Cancel] appends MUST carry no step.
Event schema 14: EVERY event MUST carry the compensable workflow id.
Event schema 15: An attempt marker a halted advance does not append MUST carry a blank within_horizon_asserted.
```

Term event type: start | step attempt | compensation attempt | step completion | compensation run | compensation failure | compensation onset | halt | commit | compensation close — the ten schemas, in the order the fence above writes the schemas' wire spellings.

Term attempt marker: a step attempt event or a compensation attempt event.

Term phase marker: a compensation onset event or a halt event.

Term terminal marker: a commit event or a compensation close event.

Term resume marker: an attempt marker a halted advance appends for a named step, the only attempt marker carrying the recorded horizon assertion.

Term recorded horizon assertion: the horizon assertion the resuming [Advance] carried, kept on the resume marker.

Term transition-bearing event: a completion record, a phase marker carrying no finding, a resume marker or a terminal marker — every event the composition follows with a `fire`.

---

## Composition-level invariants

These emerge from the composition; none belongs to a single constituent atom. Each is stated over the compensable workflow's reachable states.

- **Invariant 1 — Log faithfulness.**
  ```
  Invariant 1.1: The composition MUST append EXACTLY ONE event PER recorded act.
  Invariant 1.2: EVERY event of the step log MUST follow a recorded act.
  ```
- **Invariant 2 — Progress equivalence.**
  ```
  Invariant 2.1: IF no fault halt EXISTS THEN the spine's current state MUST equal the replayed state at EVERY quiescent point.
  ```
- **Invariant 3 — Compensation pairing.**
  ```
  Invariant 3.1: EVERY step completion event of an effect step that IS NOT IN the roll-forward steps MUST carry EXACTLY ONE compensation reference.
  ```
- **Invariant 4 — All-or-compensated.** *(The load-bearing claim.)*
  ```
  Invariant 4.1: A compensable workflow carrying a compensation close event MUST carry a compensation run event for EVERY step completion event whose compensation reference DOES NOT EQUAL blank.
  Invariant 4.2: A compensable workflow carrying a commit event MUST carry a step completion event for EVERY declared step.
  Invariant 4.3: A compensable workflow carrying a commit event MUST carry no compensation onset event.
  Invariant 4.4: The composition MUST carry EVERY open obligation in the step log.
  Invariant 4.5: The composition MUST append a terminal marker ONLY IF no unresolved attempt EXISTS.
  ```
  Term open obligation: a completed step whose compensation reference DOES NOT EQUAL blank and that no compensation run event names after a compensation onset event, or an unresolved attempt — an escaped effect the step log still owes; a completed step with a blank compensation reference owes none, being no effect step or a roll-forward step (Term pending compensation).
- **Invariant 5 — Reverse-order compensation.**
  ```
  Invariant 5.1: The composition MUST compensate the pending compensations newest first.
  ```
- **Invariant 6 — Single terminal outcome.**
  ```
  Invariant 6.1: A compensable workflow MUST NOT carry two terminal markers.
  Invariant 6.2: The composition MUST NOT read halted as an outcome.
  Invariant 6.3: A resume marker MUST return the compensable workflow to the phase the newest halt event the resume marker follows names.
  ```
- **Invariant 7 — Idempotency under retry.**
  ```
  Invariant 7.1: The composition MUST make the at-most-once claim ONLY IF the deployment declares the target key discipline AND the critical section.
  Invariant 7.2: The composition MUST NOT run an effect whose effect key IS IN the applied effects.
  ```
- **Invariant 8 — Forward-closed after abort.**
  ```
  Invariant 8.1: IF a compensation onset event EXISTS THEN the composition MUST NOT append a step completion event.
  ```

Term recorded act: a start, an attempt, a step completion, a compensation run, a definite compensation failure under the continue policy, a phase change or a terminal outcome.

Term quiescent point: an instant no invocation holds the compensable workflow's critical section.

Term replayed state: the outcome the replay derives or, where the replay derives none, the phase the replay derives — the spine state the step log fixes.

---

## Examples

### Walkthrough — order fulfillment

A compensable workflow with three external-effect steps — *reserve* inventory, *charge* the card, *ship* the order — and their compensations *release*, *refund*, and (for shipment) *recall*. The definition passes validation: every external-effect step names a compensation. Progress is written below by its current step, as Replay 15 derives it, and by the outcome once reached; the phase is the one the replay derives (Term progress).

1. `start_compensable_workflow(order_fulfillment, "order-fulfillment-v3", "order-9")` → `{compensable_workflow_id: s1}`. Log: `[compensable_workflow_started]`. Progress: no current step (forward phase).
2. `advance(s1)` → takes the compensable workflow's critical section; appends `step_attempted(reserve, e1)`; runs *reserve* under `effect_key e1`; inventory held. Appends `step_completed(reserve, comp=release, args={hold_id}, e1)`; fires forward. Progress: current step reserve (forward phase).
3. `advance(s1)` → appends `step_attempted(charge, e2)`; runs *charge* under `e2`; card charged. Appends `step_completed(charge, comp=refund, args={charge_id}, e2)`; fires. Progress: current step charge (forward phase).
4. `advance(s1)` → appends `step_attempted(ship, e3)`; runs *ship* under `e3`; **the shipping carrier rejects the request** — a definite verdict the carrier returned, not a timeout. No completion is recorded. The compensable workflow appends `compensation_begun` (which resolves the attempt) and flips to the compensating phase. Returns [Step Failed].
5. `advance(s1)` → compensating phase, reverse order: the most recent completed step is *charge*, so it appends `compensation_attempted(charge, e4)` and runs *refund* against the recorded `charge_id` under `effect_key e4`. Appends `compensation_run(charge, e4)`; fires, and the spine stays compensating.
6. `advance(s1)` → appends `compensation_attempted(reserve, e5)` and compensates *reserve* by running *release* against the recorded `hold_id` under `effect_key e5`. Appends `compensation_run(reserve, e5)`; fires, and the spine stays compensating. No completed-uncompensated step remains, and the call stops there: it read its conditions from the log it found (Action wiring 98), which still held a pending compensation.
7. `advance(s1)` → finds no completed-uncompensated step, no unresolved attempt and no standing failure; appends `compensable_workflow_compensated` and fires the terminal transition (Action wiring 40). Progress: current step reserve, outcome compensated (terminal).

Outcome: the charge was refunded and the reservation released — the order's external effects are all reversed. The card was charged and then refunded; both remain visible in the payment ledger (a *semantic* reversal, not a pretence the charge never happened — Non-goal 5). All-or-compensated holds: no completed effect survived the abort.

### Idempotency under retry

Run step 3 again with a realistic engine. `advance(s1)` appends `step_attempted(charge, e2)`, charges the card under `e2`, the charge succeeds, but the `step_completed` append fails; the invocation answers `storage-failure(effect-landed)` — the position telling the engine an effect exists that the log does not record — and the compensable workflow stays at *reserved* with `step_attempted(charge, e2)` standing as its unresolved attempt. A `cancel(s1)` here is refused [Step Unresolved]: a compensating phase begun now would refund nothing and leave the charge standing. The engine retries `advance(s1)`: the re-entry arm finds the unresolved attempt (Action wiring 15) and re-attempts *charge* under the **same `effect_key e2`**; the payment service — the deployment's target, which keeps the target key discipline — recognizes `e2` as already charged and returns the original result, `charge_id` included, without charging again; this time the append lands and the `fire` follows. The card is charged exactly once despite two [Advance] attempts. Note which half did the work: `applied_effects` was empty for `e2` throughout, because the record it is built from is the one that failed; the payment service's key discipline prevented the double-charge, and the attempt marker is what let [Cancel] refuse. Had the second delivery of `advance(s1)` arrived while the first still held the compensable workflow's critical section, the critical section would have held it until the first returned — two writers reading one empty ledger is the double-charge the section exists to prevent. Had the *charge* call instead timed out with no reply, the same marker would stand, the invocation would return [Effect Indeterminate] (no-verdict), each later `advance(s1)`, the deployment's engine driving it inside the effect key horizon of the first attempt under `e2` (Capability requirement 17), would re-attempt under `e2` until a verdict, and the run would not flip to compensating over a charge that may have landed. Had the payment service answered that it recognized `e2` but had lost its result, each `advance(s1)` would answer [Effect Indeterminate] (target-unknown) and re-ask under `e2`, and the first to find `step_completion_bound` elapsed since the marker's recording instant, the clock allowance added, would halt the run; then only an operator's `advance(s1, within_horizon = true)`, inside `halt_bound`, would re-ask it.

### Domain examples

- **Travel booking** — steps *book-flight*, *book-hotel*, *book-car* with compensations *cancel-flight*, *cancel-hotel*, *cancel-car*. If the car fails, the hotel and flight are cancelled in reverse order. The classic compensable workflow.
- **Money transfer** — *debit* source then *credit* destination, compensation *reverse-debit*. If the credit fails, the debit is reversed; the ledger shows debit-then-reversal, not a vanished debit.
- **Supply-chain fulfilment** — *allocate*, *pick*, *pack*, *dispatch* with a pivot at *dispatch*: once dispatched, the compensable workflow rolls forward (a recall is a new business process, not a compensation), so steps before the pivot are compensable and the pivot is the commit point.

### Rejection paths

- [Start Compensable Workflow] with a definition whose *charge* step declares no compensation and is not marked pivot → `rejected(invalid-definition)`; marking *charge* read-only is refused the same way, since a read-only step has no external effect to reverse (Primitive policy 29). The compensable workflow never starts; the composition refuses to promise all-or-compensated for an irreversible effect.
- A *refund* compensation fails — definitely, the payment service returned the failure — during the compensating phase with `on_compensation_failure = halt-and-surface` → the compensable workflow appends `compensable_workflow_halted(compensating, charge)` and enters the non-terminal [Halted] holding state, surfacing the outstanding refund as a records-visible obligation; it rests *visibly stalled*, not in a silent partial, and once the refund path is repaired an operator's `advance(s1, within_horizon = true)`, inside `halt_bound`, appends the resume marker `compensation_attempted(charge, e4)`, fires back to the compensating phase, and re-runs the refund under its same key (Action wiring 15) and the compensable workflow proceeds to [Compensated]. With continue, `compensation_failed(charge)` is recorded, the remaining compensations run, and the run ends in [Halted] carrying the failed refund — never in [Compensated], never dropped; the operator's resume re-runs the refund after the older steps' compensations, so its `compensation_run` follows theirs (Action wiring 97, Check 5.1).
- A post-pivot *dispatch* step keeps failing → each `advance(s1)` re-attempts it under its key and returns [Step Failed], and the first to find `step_completion_bound` elapsed since the step's attempt marker (Term elapsed keys) appends `compensable_workflow_halted(forward, dispatch)`, fires it, and returns [Step Failed]; the run rests in [Halted] in the forward phase, and the next [Advance] — with `within_horizon = true`, before the halt lapses — appends the resume marker and re-attempts. Past `halt_bound` the [Advance] answers [Halt Lapsed] and the run rests halted for the operator (Primitive policy 28, Non-goal 11).
- The *charge* target returns reversal arguments larger than the step's declared envelope → `step_completed(charge, …, arguments_overflow = true)` with the arguments truncated, `compensable_workflow_halted(forward, charge)`, [Arguments Overflow] returned; the operator's `advance(s1, within_horizon = true, compensation_arguments = {charge_id})` appends the resume marker `step_attempted(charge, e2, compensation_arguments = {charge_id})` — `e2` is already applied, so nothing re-runs — and resumes the run, and if it later compensates, `compensation_run(charge, e4, arguments_source = operator)` says whose arguments reversed it.
- A `fire` after a landed record returns invalid-transition → `compensable_workflow_halted(forward, charge, finding = spine-fault(invalid-transition))`, [Spine Fault] returned: the spine and the log disagree, which the spine transitions were meant to foreclose, and the run rests surfaced: no act of the composition clears a finding, so every later [Advance] answers [Spine Fault] (Primitive policy 27). Roll-forward is bounded by the step completion bound and surfaced past it, never an unbounded loop.

---

## Generation acceptance

An implementation is acceptable when the conformance checks below are provable to an auditor given the step log and the spine of each compensable workflow; the external checks name the deployment facts no record carries.

### Conformance checks

```
Check 1.1: An auditor MUST find EXACTLY ONE event PER recorded act in the step log (Invariant 1.1).
Check 1.2: An auditor MUST find a recorded act behind EVERY event of the step log (Invariant 1.2).
Check 2.1: An auditor MUST find the spine's current state equal to the replayed state of a fresh replay of the step log at a quiescent point of a compensable workflow carrying no fault halt (Invariant 2.1).
Check 2.2: An auditor MUST derive the progress from the step log AND NOT from the spine (Composes 7).
Check 3.1: An auditor MUST find EXACTLY ONE compensation reference on EVERY step completion event of an effect step that IS NOT IN the roll-forward steps (Invariant 3.1).
Check 4.1: An auditor MUST find a compensation run event for EVERY step completion event whose compensation reference DOES NOT EQUAL blank, of a compensable workflow carrying a compensation close event (Invariant 4.1).
Check 4.2: An auditor MUST find a step completion event for EVERY declared step of a compensable workflow carrying a commit event (Invariant 4.2).
Check 4.3: An auditor MUST find no compensation onset event in a compensable workflow carrying a commit event (Invariant 4.3).
Check 4.4: An auditor MUST find no terminal marker in a compensable workflow carrying an unresolved attempt (Invariant 4.5).
Check 4.5: An auditor MUST find the same unresolved attempts in the replay of a halt event's prefix AND in the replay of that prefix with the halt event (Replay 12).
Check 4.6: An auditor MUST find EVERY open obligation of the step log, each completed step owing a compensation AND each unresolved attempt, in the replay's completed steps AND unresolved attempts (Invariant 4.4).
Check 5.1: An auditor MUST find compensation run events in the reverse of the step completion order, save where a compensation failure event names the newer step (Invariant 5.1, Action wiring 97).
Check 6.1: An auditor MUST find no compensable workflow carrying two terminal markers (Invariant 6.1).
Check 6.2: An auditor MUST find a recorded horizon assertion on EVERY resume marker (Event schema 6).
Check 6.3: An auditor MUST find the compensable workflow, following EVERY resume marker, in the phase the newest halt event the resume marker follows names (Invariant 6.3).
Check 7.1: An auditor MUST find no two completion records carrying one effect key (Invariant 7.2).
Check 7.2: An auditor MUST find EVERY step's effect key derived from the compensable workflow id AND the step (Composition state 11).
Check 7.3: An auditor MUST find EVERY compensation's effect key derived from the compensable workflow id, the step AND the compensation reference (Composition state 12).
Check 8.1: An auditor MUST find no step completion event following a compensation onset event (Invariant 8.1).
Check 8.2: An auditor MUST find operator as the input source on EVERY compensation run event for an overflowed step (Primitive policy 24).
```

NOTE: EVERY check names the rule the check tests.

### External checks

```
External check 1: An auditor needing the target key discipline confirmed MUST read the deployment's own target declarations (Capability requirement 15).
External check 2: An auditor needing the longest attempt gap inside the effect key horizon confirmed MUST read the deployment's own effect key horizon AND the longest interval the deployment lets pass from the first attempt of one effect key to a later attempt of that effect key, the engine's rests AND the halted rests the halt bound caps included, AND MUST find that interval inside the effect key horizon (Capability requirement 17, Capability requirement 22, Primitive policy 28, Wiring decision 5).
External check 3: An auditor needing the critical section's cross-node exclusion confirmed MUST read the deployment's own host (Capability requirement 6).
External check 6: An auditor needing the at-most-once claim confirmed MUST read External check 1, External check 2 AND External check 3 (Invariant 7.1, Capability requirement 17).
External check 7: An auditor needing a constituent's own guarantee confirmed MUST read the constituent's own acceptance (Composes 10).
```

---

## Non-goals

```
Non-goal 1: The composition MUST NOT choose between orchestration AND choreography.
Non-goal 2: A deployment MUST choose the topology the steps coordinate by.
Non-goal 3: The composition MUST NOT isolate a compensable workflow's intermediate effects from a reader.
Non-goal 4: A deployment needing isolation MUST compose a semantic lock pattern.
Non-goal 5: The composition MUST NOT restore a prior state byte for byte.
Non-goal 6: A deployment needing a true rollback MUST compose a transaction pattern.
Non-goal 7: The composition MUST NOT re-run a compensated compensable workflow.
Non-goal 8: A deployment needing a business goal attempted again MUST start a new compensable workflow.
Non-goal 9: The composition MUST NOT compensate a roll-forward step.
Non-goal 10: The composition MUST NOT resolve a compensation that cannot succeed.
Non-goal 11: An operator MUST own a compensation that cannot succeed.
Non-goal 12: The composition MUST NOT record an act under an audit substrate.
Non-goal 13: A deployment needing a regulated compensable workflow MUST compose Audit Trail.
Non-goal 14: The composition MUST NOT promise a window for discharging an open obligation.
Non-goal 15: The composition MUST NOT enumerate the compensable workflow records.
Non-goal 16: A deployment needing a list of compensable workflows MUST supply the deployment's own index.
Non-goal 17: The composition MUST NOT decide who may call the composition's actions.
Non-goal 18: A deployment needing an authorization decision MUST compose Permissions.
Non-goal 19: The composition MUST NOT decide the retention of the step log, the spine's fire records in the app's journal AND the compensable workflow records.
Non-goal 20: A deployment needing a retention bound MUST compose Retention Window.
Non-goal 21: The composition MUST NOT record a supplied reason.
Non-goal 22: A calling system needing a recorded reason MUST store the reason.
Non-goal 23: The composition MUST NOT seal the spine's fire records in the app's journal.
Non-goal 24: A deployment needing a rewrite of the spine's fire records in the app's journal detected MUST compose Tamper Evidence.
```

NOTE: the owners — Semantic Lock *(forthcoming)* (Non-goal 3, Non-goal 4); a single transactional database (Non-goal 5, Non-goal 6); operational escalation (Non-goal 10, Non-goal 11); a regulated compensable workflow composing [Audit Trail](./audit-trail.md), a future composition (Non-goal 12, Non-goal 13); [Permissions](../atoms/permissions.idd) (Non-goal 17, Non-goal 18); [Retention Window](../atoms/retention-window.idd) (Non-goal 19, Non-goal 20); the calling system (Non-goal 21, Non-goal 22); [Tamper Evidence](../atoms/tamper-evidence.idd) (Non-goal 23, Non-goal 24).

NOTE: watch the adopter's policy note (State Machine Composition note 4 and note 7; Non-goal 17 through 20).

NOTE: watch the optional field no rule records (Primitive policy 6; Non-goal 21).

Where the composition breaks down: when a step's external effect is irreversible *and* not a markable pivot — nothing can compensate it and it cannot be retried to success; when step effects are not idempotent and the executor retries, which fails Invariant 7 at the root; and when the steps require true isolation rather than eventual all-or-nothing.

---

## Edge cases

### Concurrency

```
Concurrency 1: A compensable workflow's step log order MUST follow the order the compensable workflow's critical section gave the invocations.
Concurrency 2: The composition MUST order a compensable workflow's events by sequence number alone.
```

### Indeterminate outcome

```
Indeterminate outcome 1: An attempt marker MUST stand as an effect that may have happened.
Indeterminate outcome 2: The composition MUST NOT resolve an unresolved attempt without the target's answer.
```

### Cross-record consistency under partial failure

```
Cross-record consistency 1: IF a write of the step log, the spine OR the compensable workflow record fails THEN the call MUST write nothing beyond an attempt marker the call wrote ahead of the call's effect (Execution Contract Constituent failure 1, Database 3).
Cross-record consistency 2: IF a call's effect landed AND no completion record landed THEN the attempt marker MUST stand as an effect that may have happened (Indeterminate outcome 1, Action wiring 53).
```

---

## Terms

Each `[Term]` marker above links to its term entry here; a term entry states what the concept *is*, in plain English, and its **Kind**, and — for a Field, a Parameter or a wire Member — carries the one **Projection** line where the concrete name stays visible on the pattern. The composition's own concepts are the five actions it exposes, the [Compensating Action] it introduces, the fields and parameters of the records and calls it owns, its outcomes and holding state, and its own refusals. The deployment settings keep their wire spellings in configuration — `on_compensation_failure`, `step_completion_bound`, `halt_bound`, `clock_allowance` — and the compensable workflow records and derived indexes in an implementation — `compensable_workflow_store`, `step_log`, `completed_steps`, `unresolved_attempts`, `compensation_registry`, `applied_effects`; the pattern names each in English where it declares it. *(annotation.md Terms registry; representational only — it changes no guarantee, invariant, or behavior of the composition above.)*

### Vocabulary

Term actors: the composition; the constituents; the host; the replay; the re-entry arm; the spine; the step log; a deployment; a definition; an auditor; a caller; an operator; an invocation; a section-taking action; a forward advance; a compensating advance; a re-run; a resumed attempt; a target; a step; an event; an attempt marker; a resume marker; a start event; a step completion event; a compensation run event; a compensation failure event; a compensation onset event; a halt event; a fault halt; a compensable workflow; a compensable workflow record; an input envelope; an admitted start; an admitted cancel; the step completion bound; the halt bound; the clock allowance; the longest attempt gap.

Term records: compensable workflow record — one per compensable workflow, carrying compensable workflow id, definition reference, subject reference and start instant. event — one appended record in the step log, carrying event id, recording instant, an event type and the type's own fields.

Term record verbs: serve, change, record, seal, reverse, read, decide, inherit, derive, store, carry, rebuild, take, mint, add, remove, map, hold, produce, set, refuse, supply, exclude, release, front, answer, run, ignore, declare, instantiate, write, append, compensate, discard, fire, re-run, follow, re-attempt, skip, proceed, recompute, own, make, equal, return, find, choose, isolate, compose, restore, start, resolve, promise, enumerate, order, compare, stand.

Term value sets: phase = forward | compensating | halted. outcome = committed | compensated. The rest are declared where the section that owns each declares it: compensation failure policy, horizon assertion, step marker, input source, event type, effect verdict, indeterminate reason, advance failure position, cancel failure position, cancel result, spine refusal.

Term bounds: step completion bound (step_completion_bound), halt bound (halt_bound), clock allowance (clock_allowance), effect key horizon (effect_key_horizon), captured input cap (captured_argument_cap), longest attempt gap, input envelope.

Term cadences: empty.

Term qualifiers: migrated — rewritten in GRACE lang v0.61 (2026-09-23).

Term terms: composition, constituents, compensable workflow, spine, step log, log projection, progress, current step, compensable workflow records, compensable workflow id, definition, definition reference, start instant, completed steps, unresolved attempts, compensation registry, applied effects, effect key, replay, standing halt, named step, resolving event, compensation order, compensation failure policy, step completion bound, bound start, bound deadline, elapsed keys, now, clock allowance, critical section, refused take, target, target key discipline, effect key horizon, longest attempt gap, halt bound, halt instant, halt deadline, lapsed halt, captured input cap, supplied reason, horizon assertion, compensation inputs, overflowed step, overflow halt, oversized inputs, input envelope, captured inputs, largest admitted record, effect step, step marker, unmarked irreversible step, roll-forward step, truncation mark, input source, advance result, cancel result, indeterminate reason, advance failure position, cancel failure position, section-taking action, invocation, re-entry arm, effect, compensation, attempt, effect verdict, forward advance, compensating advance, next step, pending compensation, standing failure, resumed attempt, completion record, marker, unrecorded effect, spine refusal, fault halt, finding, validated start, admitted start, halted advance, admitted cancel, spine transitions, event type, attempt marker, phase marker, terminal marker, resume marker, recorded horizon assertion, transition-bearing event, open obligation, recorded act, quiescent point, replayed state.

Term cited: Execution Contract Conformance 8 — recursive conformance and the inherited guarantee. Execution Contract Logic confinement 11 — the clock reading at the call. Execution Contract Logic confinement 18 — the clock allowance and its default. Execution Contract Logic confinement 19 — a composition action reads the clock once. The section titled Step 3 failure in `execution-contract.md` — a failed write answers storage-failure. The section titled Composition state in `execution-contract.md` — the derived-index classification. workflow, instance id, subject reference, instantiate, fire, current: State Machine. append, read, query, event id, sequence number, recording instant, payload cap, landed: Event Log. Idempotent Reservation Invariant 8.1 — the peer's exactly-once claim and the claim's conditions.

#### Start Compensable Workflow

The action that begins a compensable workflow. It validates the definition — refusing [Invalid Definition] where a step with an external effect declares neither a [Compensating Action] nor a step marker, or carries the read-only marker, and Event Log's invalid-payload where the largest record the definition admits would exceed the payload cap — instantiates the spine over the spine transitions, and appends the start event. The start event's recording instant is the compensable workflow's [Start Instant]. Answers the compensable workflow id (Primitive policy 12 through 17, Primitive policy 29, Primitive policy 30, Action wiring 62 through 68).

Kind: Operation

#### Advance

The composition's emergent, load-bearing action — the *advance-or-compensate* verb neither constituent has. Under the critical section it re-enters from the step log — an unresolved attempt or a fresh step — and, from [Halted], first runs the halted arm under the operator's [Horizon Assertion], with [Compensation Inputs] for an overflowed step, and re-enters after the transition back. In the forward phase it appends an attempt marker, runs the next step under its [Effect Key] and records the completion; in the compensating phase it does the same for the next [Compensating Action]. Answers the step and the progress it left; refuses [Step Failed] when a step's effect definitely fails, [Arguments Overflow] when the target's reversal inputs exceed the envelope, [Effect Indeterminate] when the target answered no usable verdict, [Spine Fault] when a `fire` after a landed record, or a halted advance's transition back, is refused, [Halt Lapsed] when the halt it would resume has rested past the halt bound, and storage-failure naming where the failing write sat, a refused take of the critical section among them (Action wiring 9 through 11, Action wiring 15 through 55, Action wiring 57 through 61, Action wiring 89, Action wiring 97, Action wiring 99 through 102, Primitive policy 28).

Kind: Operation

#### Cancel

The action that requests abort of an in-flight compensable workflow. Under the critical section it appends a compensation onset event that moves a forward compensable workflow into the compensating phase, so later [Advance] calls run compensations. A compensable workflow carrying an unresolved attempt — a halt event parks one and does not resolve it — is refused [Step Unresolved] until an [Advance] resolves it; a terminal one refuses already-terminal; one past a pivot answers roll-forward; one already compensating or halted is answered its phase and is not written (Action wiring 71 through 77).

Kind: Operation

#### Read Progress

The read answering the phase, current step and outcome, derived from the step log under the critical section (Action wiring 78, Invariant 2.1); a refused take of the critical section answers storage-failure (Action wiring 91). The spine is not consulted.

Kind: Operation

#### Read Log

The read-only passthrough to Event Log's `read`, answering the compensable workflow's full step and compensation trail at any time (Action wiring 79).

Kind: Operation

#### Compensating Action

The composition's signature concept: a captured operation-plus-arguments paired to a forward step and recorded at that step's completion, which semantically reverses the step's external effect (a refund reverses a charge, a release reverses a reservation). Registered by a [Compensation Reference]. A particle — a recorded closure, not a freestanding atom. Run in reverse completion order on abort by default (Invariant 5.1).

Kind: Type

#### Effect Key

The at-most-once key each step effect and each compensation runs under. Stable across retries — derived from the compensable workflow id and the step, and the compensation, never minted per attempt (Composition state 11 through 13) — so a retried effect collides with its own prior key. Two halves key off it: the record-side applied effects, where a present key means the effect and its record both landed, and the effect-side target key discipline within the effect key horizon, which refuses to apply the key twice in the window the ledger cannot see and answers the original result (Invariant 7).

Kind:       Field
Field of:   the attempt marker and the completion record
Role:       the at-most-once dedup key
Projection: effect_key

#### Compensation Reference

The reference to a completed step's registered [Compensating Action], recorded on the step completion event beside the [Captured Inputs]. Read, in the compensation order, when the compensable workflow compensates (Replay 9, Wiring decision 3).

Kind:       Field
Field of:   the step completion event
Role:       the step's registered reversal
Projection: compensation_ref

#### Captured Inputs

The reversal inputs a target answered for a step's effect, recorded on the step completion event within the step's input envelope — the `charge_id` a refund needs. Taken from the target's answer, never from the invocation's memory (Action wiring 17 and 18).

Kind:       Field
Field of:   the step completion event
Projection: captured_arguments

#### Truncation Mark

The step completion event's flag saying the captured inputs were truncated to the input envelope because the target answered more than it holds (Primitive policy 19 through 22). A step carrying it is compensated only from the operator's [Compensation Inputs].

Kind:       Field
Field of:   the step completion event
Projection: arguments_overflow

#### Input Source

Whose inputs a compensation run reversed with — recorded, the step completion event's own, or operator, the [Compensation Inputs] an operator supplied (Primitive policy 24).

Kind:       Field
Field of:   the compensation run event
Projection: arguments_source

#### Horizon Assertion

The operator's assertion, on an [Advance] from [Halted], that a parked attempt's effect key is still inside the effect key horizon at the target — the operational act the composition does not vouch for, made explicit in the signature and kept on the resume marker as the [Recorded Horizon Assertion] (Primitive policy 7).

Kind:         Parameter
Parameter of: Advance
Projection:   within_horizon

#### Recorded Horizon Assertion

The [Horizon Assertion] kept on the resume marker, so the records say that an operator, not the composition, judged the key still honoured (Event schema 6).

Kind:       Field
Field of:   the resume marker
Projection: within_horizon_asserted

#### Compensation Inputs

The reversal inputs an operator supplies on the [Advance] that resumes a compensable workflow halted on an overflowed step, within the step's input envelope, kept on the step's resume marker, and recorded as operator in the [Input Source] of the compensation run that spends them (Primitive policy 9, 10 and 23, Event schema 12).

Kind:         Parameter
Parameter of: Advance
Projection:   compensation_arguments

#### Start Instant

The recording instant Event Log stamped on the start event, read back from the log and kept on the compensable workflow record; the composition reads no clock of its own (Composition state 9 and 10).

Kind:       Field
Field of:   the compensable workflow record
Projection: started_at

#### Committed

The terminal outcome in which every step completed and every effect is meant to stand. One of the two resting outcomes.

Kind:       Member
Member of:  the compensable workflow outcome
Role:       terminal outcome
Projection: committed

#### Compensated

The terminal outcome in which the compensable workflow aborted and every completed step's [Compensating Action] has run. The other of the two resting outcomes, beside [Committed].

Kind:       Member
Member of:  the compensable workflow outcome
Role:       terminal outcome
Projection: compensated

#### Halted

The explicitly surfaced, **non-terminal** holding state a stalled compensation enters under the halt-and-surface policy, or a failed roll-forward step past the step completion bound, an overflowed envelope, a target that lost the outcome, or a spine fault. The halt event resolves no attempt — an unresolved attempt it names stays **parked**, so [Cancel] stays refused [Step Unresolved]; an overflowed step or a standing failure it names carries none. Not a third terminal: outside a spine fault, an operator's [Advance] carrying the [Horizon Assertion] appends a resume marker per named step and returns the compensable workflow to the phase it left, until the halt bound runs out; past it every [Advance] answers [Halt Lapsed], and the open obligations the halt carries are the operator's (Primitive policy 28, Non-goal 11). Carries the outstanding compensation or step as a visible, routed obligation — never a silent partial.

Kind:       Member
Member of:  the compensable workflow phase
Role:       non-terminal holding state
Projection: halted

#### Invalid Definition

The composition's own refusal at [Start Compensable Workflow] for a definition with a step that has an external effect, no [Compensating Action] and no step marker, or a step that has an external effect and is marked read-only, the marker of a step with nothing to reverse. The compensable workflow never starts, because all-or-compensated cannot be promised for an irreversible effect (Primitive policy 12, Primitive policy 29).

Kind:       Member
Member of:  the start refusal
Role:       Rejection
Projection: invalid-definition

#### Step Failed

The composition's own refusal from [Advance] when a forward step's effect **definitely** fails — a verdict the target returned. No completion is recorded; before the pivot a compensation onset event moves the compensable workflow into the compensating phase, and past the pivot the attempt stands for the next [Advance] to re-run, and a halt event lands once the step completion bound has elapsed on the step's key (Action wiring 26, 28 through 30). An effect with no verdict is not this refusal — it is [Effect Indeterminate].

Kind:       Member
Member of:  the advance refusal
Role:       Outcome
Projection: step-failed

#### Effect Indeterminate

The composition's own refusal from [Advance] when a step's or a compensation's effect answered no usable verdict, carrying the indeterminate reason: no-verdict — no reply, a timeout, a transport failure; the attempt marker stands, the phase does not change, and the next [Advance] re-runs it under the same [Effect Key]; target-unknown — the target recognized the key and had lost the outcome; the attempt marker stands and the next [Advance] asks again, until the step completion bound has elapsed on the key, when the compensable workflow halts with the attempt parked and only an operator's [Advance] from [Halted] asks again (Action wiring 43 through 48, Action wiring 92). Distinguished from [Step Failed] because an effect that may have landed must never be treated as one that did not.

Kind:       Member
Member of:  the advance refusal
Role:       Outcome
Projection: effect-indeterminate

#### Arguments Overflow

The composition's own refusal from [Advance] when a step's effect applied and the target answered reversal inputs larger than the step's input envelope. The completion is recorded with the inputs truncated and the [Truncation Mark] set, the compensable workflow halts from the forward phase, and the compensation's inputs become the operator's [Compensation Inputs] on the resuming [Advance] (Primitive policy 19 through 25).

Kind:       Member
Member of:  the advance refusal
Role:       Outcome
Projection: arguments-overflow

#### Spine Fault

The composition's own refusal from [Advance] or [Cancel] when a `fire` after a landed record, or a halted advance's transition back, answers a spine refusal the spine transitions foreclose — meaning the spine and the log disagree. A conformance fault, not a position: the compensable workflow halts carrying the finding, fires nothing further, and rests surfaced; no act of the composition clears a finding, so every later [Advance] answers it again and the repair is the operator's (Action wiring 57 through 59, Action wiring 99, Primitive policy 27).

Kind:       Member
Member of:  the advance refusal
Role:       Rejection
Projection: spine-fault

#### Halt Lapsed

The composition's own refusal from [Advance] when the halt it would resume has rested past the halt bound, the clock allowance spent against it (Term lapsed halt). A target may have forgotten a parked effect key by then, so the composition opens no attempt across the rest: the compensable workflow stays in [Halted], writes nothing, and its open obligations are the operator's (Primitive policy 28, Non-goal 11).

Kind:       Member
Member of:  the advance refusal
Role:       Rejection
Projection: halt-lapsed

#### Step Unresolved

The composition's own refusal at [Cancel] when the compensable workflow carries an unresolved attempt — an effect whose outcome nobody recorded. A compensating phase begun over it would leave that effect standing, so the abort waits until an [Advance] resolves the attempt (Action wiring 72).

Kind:       Member
Member of:  the cancel refusal
Role:       Rejection
Projection: step-unresolved

<!-- Term registry — shortcut-reference definitions. These produce no visible
     output; each resolves a [Term] marker to its term entry heading above (kramdown
     auto-generates the heading anchors on GitHub Pages). Standard CommonMark /
     kramdown; no plugin required. -->

[Start Compensable Workflow]: #start-compensable-workflow
[Advance]: #advance
[Cancel]: #cancel
[Read Progress]: #read-progress
[Read Log]: #read-log
[Compensating Action]: #compensating-action
[Effect Key]: #effect-key
[Compensation Reference]: #compensation-reference
[Captured Inputs]: #captured-inputs
[Truncation Mark]: #truncation-mark
[Input Source]: #input-source
[Horizon Assertion]: #horizon-assertion
[Recorded Horizon Assertion]: #recorded-horizon-assertion
[Compensation Inputs]: #compensation-inputs
[Start Instant]: #start-instant
[Committed]: #committed
[Compensated]: #compensated
[Halted]: #halted
[Invalid Definition]: #invalid-definition
[Step Failed]: #step-failed
[Effect Indeterminate]: #effect-indeterminate
[Arguments Overflow]: #arguments-overflow
[Spine Fault]: #spine-fault
[Halt Lapsed]: #halt-lapsed
[Step Unresolved]: #step-unresolved

---

## Standards references

This composition draws on:

- **Sagas** (Hector Garcia-Molina and Kenneth Salem, *Sagas*, ACM SIGMOD — the Association for Computing Machinery's Special Interest Group on Management of Data — 1987) — the originating paper: a long-lived transaction expressed as a sequence of subtransactions, each with a compensating transaction that semantically undoes it, committing without holding locks for the whole duration.
- **Compensating-transaction pattern** — the enterprise-integration and cloud design-pattern formulation of reversal-by-compensation for operations that cannot share one atomic transaction.
- **Durable execution — Temporal** (`io.temporal.workflow.Saga`) — the crystallized software development kit form: an in-memory list of compensating closures registered as steps complete, run in reverse order on failure, durable only through workflow replay. The Temporal *server* carries no compensable workflow concept — the engine is domain-blind durable execution — which is the source-grounded basis for placing the engine below the contract.
- **Microservices saga** (Chris Richardson, microservices.io) — the orchestration-versus-choreography framing and the compensatable / pivot / retriable step taxonomy, named here as realization detail rather than concept.

It is positioned beside [Idempotent Reservation](./idempotent-reservation.md) (the idempotency-key discipline behind Invariant 7) and against the database's history (Execution Contract Database 5), the complement that reverses a write inside the database by restoring the version before it. The constituent atoms carry their own inheritance — State Machine (BPMN — Business Process Model and Notation; HL7 FHIR — Health Level Seven Fast Healthcare Interoperability Resources — Task lifecycle; 21 CFR Part 11 — US Code of Federal Regulations, Title 21, Part 11, electronic records) and Event Log (ISO/IEC 27001 — the international information-security standard; NIST SP 800-92 — National Institute of Standards and Technology log-management guidance).

---

## Status

`doing` — see the Ledger.

<details markdown="block">
<summary>
    <h2 id="ledger" style="display: inline-block; margin-left: 1.5rem;">Ledger</h2>
</summary>

```
status: doing
formal: verified — compensable-workflow.tla + 24 twins, re-derived 2026-11-08 (it was verified 2026-06-16 over a bare effect-then-record window): the attempt marker before every effect and the four-way verdict (applied, failed, indeterminate, unknown); the critical section as a second writer, with lease expiry as its terminus and the expired invocation's reply discarded; the halt that parks an attempt and the operator's resume under the horizon assertion, with the effect key lapsing while the run rests halted; both compensation failure policies; the pivot; the overflow landing; Invariants 2.1, 4, 4.1 to 4.5, 5.1, 6.3, 7.1, 7.2 and 8.1 checked, with Check 7.1, Replay 12, Primitive policy 23 through 25, Action wiring 30, 72 and 73 and Non-goal 9; the start and the reads are not modelled, and the bound is two steps because three ran past the WASM checker's depth cap of 40 when it was set (TLC, the harness's checker since 2026-11-09, has none, and a third step adds no arm two steps do not take); closes 2026-08-30-a; the cures of Final Critique 10 modelled 2026-11-22 (23,152 states): one Event Log instance shared with another run, every event carrying the compensable workflow id and a run's replay keeping its own (a single-log, two-run abstraction: Replay 1, Composes 3, 12 and 13, Event schema 14), Invariant 4.1 and Check 4.1 over a compensation reference that stands (a step declaring no compensating action completes with a blank reference, owes no compensation run and holds no close back: Action wiring 40 over Term pending compensation), Action wiring 93 (a call whose clock reads before the start instant refused before any write, so no fault halt lands; the spine fault is otherwise unreachable, every transition-bearing event committing with its fire), Action wiring 94 (the resume markers and the transition back one transaction, read as Invariant 2.1) and Action wiring 95 and 96 (the position a storage-failure names), each check broken by its own twin (merged-replay, blank-pending, clock-fault, resume-markers-first, fire-fail-names-none); compensable-workflow.als + 23 twins (the static data model, 2026-11-12, extended 2026-11-22 to the one Event Log instance holding two runs' events, each carrying its run's id, read by its own run's writers and replay alone: Invariant 2.1, 3.1, 4.1 to 4.3, 4.5, 5.1, 6.1 to 6.3, 7.2 and 8.1, Action wiring 30, 40, 72, 73 and 97, Non-goal 9, Check 5.1, Check 8.2, Composition state 13, Replay 1 and 12 checked on every definition, spine and log the writers can leave, each event as its writer's rules let it land over the replay of its own run's events before it, all but Invariant 3.1, 6.1, 6.2 and Composition state 13 a cross-check with the TLA+ model, Action wiring 94 read by Invariant 2.1 and 6.3 (twin resume-fire-apart); nothing testable in Alloy for Invariant 1.1 and 1.2 (an act is no record), 4.4 (an escaped effect is no record), 7.1 (the claim and the deployment's declarations are no records) and Action wiring 93, 95 and 96 (a refused call and an answer are no records); the models' findings are cured: that a completed step declaring no compensating action stayed a pending compensation, so the run could neither close nor halt (Final Critique 10, checked 2026-11-22), and, cured 2026-11-22 by the unit `compositions/compensable-workflow.md two model findings` and checked, that Primitive policy 12 admitted an effect step marked read-only with no compensating action, whose completion carried no compensation reference against Invariant 3.1 and whose effect survived an abort against Invariant 4 (Primitive policy 29 refuses an effect step marked read-only at the start: A_Invariant_3_1 reads every effect step outside the roll-forward steps, twin read-only-admitted, and the TLA+ model's Invariant 4 exempts no step, its start admitting by Primitive policy 12 and 29, twin read-only-effect, 75,088 states), and that under the continue policy an operator's resume runs a failed newer step's compensation after the older steps' against Check 5.1's run-event order (Check 5.1 reads that order, save where a compensation failure event names the newer step, and Action wiring 97 states it: A_Check_5_1, twin run-other-pending; A_Action_wiring_97 and Action_97_RerunAfterPending, twins halt-standing-early)); coverage 2026-11-10 (unit formal: more coverage for the yes votes): owed rows: 2a: Action wiring 15 — owed: as a PROPERTY (the standing attempt of a failed roll-forward, indeterminate or unknown effect is eventually re-run by a later [Advance]) with weak fairness on the engine's re-delivery stated in the header; twin: a re-entry arm that never re-runs, 2026-11-08; the open lines closed 2026-11-20 (the parallel compensation order and Capability requirement 1 retired, an effect run once per invocation and re-run by the next [Advance], Action wiring 27, 42, 46 and 52 and Capability requirement 9 retired, the step completion bound and the halt bound read at a call's own now with the clock allowance, Primitive policy 28, Composes 11 and 12) change no rule the models check: each change narrows the behaviours the TLA+ model already admits (its in-invocation re-ask and an expiry at any step stand for the next call's re-run, its bound steps fire at any point, and its operator who resumes only while every parked key is honoured stands for the halt bound with Capability requirement 17), so the checks hold over the page as it now reads; the comments name the over-approximation, and no twin is owed, 2026-11-20; the cures of Final Critique 15 change no rule a model checks beyond stating it: Action wiring 32 states the one compensation per compensating advance the TLA+ model's StartComp takes, Invariant 5.1 reads the pending compensations its Invariant_5_1 and Check 5.1 already read, Action wiring 94 states the resume markers' own fires as Action wiring 8 does, and Action wiring 99 through 102, Capability requirement 23, Primitive policy 30, the current step and the closure table govern the spine fault, the answers, the start and the progress, which the models leave out, so no twin is owed, 2026-11-23
last gate: 2026-11-23 — Final Critique 15, full, three fresh readers (GRID glm-5.3-flash, EOS qwen3.8-max, Linus minimax-m3), frozen at e057eb2c — foundational count 8 after the first triage (no blind second triage, the count was not zero), not clean, no sample (the progress's current step derived by no rule; a compensating advance told to compensate the pending compensations in the plural; the spine's tamper seal owned by no rule, against State Machine Composition note 6; the start's sizing blind to an effect key's length, so a later append could meet Event Log's invalid-payload with no outcome to land; the start event absent from the recorded acts, so Invariant 1.2 failed in every run; Invariant 5.1 stated over the completed steps against Action wiring 97; a definition reference with no input at the start; and the effect wait, which Recoverable Invocation owns, hand-rolled here, which waits under Needs Scott beside Scott's pause of the page on 2026-11-23 at 04:35Z; cured: Term current step with Replay 15, Action wiring 32 and 33, Non-goal 23 and 24, Term largest admitted record, Term recorded act, Invariant 5.1 and the definition reference input with Primitive policy 30; three reports were placed refuted, by Execution Contract Database 1, Read 4 and State Machine Operation 20; the refining cures are the closure table, Check 4.6 and Check 6.3, Term log projection's past-horizon sentence, Term unresolved attempts, Event schema 10, Action wiring 94 and 99 through 102, Composition state 7, Capability requirement 23, Term definition and the Cross-record consistency edge case); 2026-11-23 — Final Critique 14, a delta round, one reader (Linus opencode-go/minimax-m3), frozen at 3a38a35b — foundational count 1, not clean, no sample (Linus's two foundational reports were placed refuted, F1 by Term step completion bound and Action wiring 15, which put one engine rest between two consecutive attempts, and F2 by Term forward advance, Term compensating advance and Action wiring 15, which make a re-run no forward advance for Action wiring 98 to bind; his refining R5 was placed foundational by the first triage, an Opus call: Capability requirement 17 bounded each gap between two consecutive attempts, while the target key discipline keeps an effect key for the effect key horizon from the first call, so an attempt whose reply was lost, re-run under one key at every gap inside the horizon for longer than the horizon in all, could be applied twice while External check 2 and External check 6 confirmed at-most-once; cured: Term longest attempt gap measures from the first attempt of one effect key to a later attempt of it, External check 2 reads that interval, and the walkthrough's retry reads the horizon of the first attempt; the refining cures are External check 2, which carries no arithmetic, and the Term, which no longer says no rule caps the engine's rest); 2026-11-23 — Final Critique 13, a delta round, one reader (Linus opencode-go/minimax-m3), frozen at 20f9444f — foundational count 1, not clean, no sample (Linus's two foundational reports were one defect and merged: Term longest attempt gap said Capability requirement 17 holds each rest inside the effect key horizon, never the interval an engine rest and a halted rest make together between two attempts, so a deployment sizing the horizon to the larger rest broke the at-most-once claim, and External check 2's evidence left the same reading open; cured: the Term bounds the whole interval, every rest in it included, and External check 2 finds the engine's longest interval plus the halt bound inside the horizon; the refining cures are Action wiring 19, which reads the verdict rules by the kind of the attempt marker, Action wiring 98, which adds Action wiring 28 to the conditions read from the log the call found, and External check 2's citation of Primitive policy 28); 2026-11-23 — Final Critique 12, a delta round, one reader (Linus opencode-go/minimax-m3), frozen at 64298012 — foundational count 1 after the blind second triage, not clean, no sample (the foundational finding was Linus's refining R1, placed foundational by the blind triage: the page never said whether the commit event and the compensation close event land in the call that lands the last step completion or the last compensation run, or in the next call, which the formal model's Commit and Close take, so two builds differed in what [Cancel] and [Read Progress] answer between the two; cured: Action wiring 98 reads the conditions of Action wiring 22, 24, 31, 40 and 41 from the step log as the call found it, Action wiring 22 and 24 gain a next-step condition, and the walkthrough's closing compensation is two calls; Linus's three foundational reports were placed refuted, F1 by Action wiring 10 and Execution Contract Read 4 and F2 by Action wiring 19, and refining, F3 by Capability requirement 17 and Wiring decision 5; cured, refining: Term longest attempt gap, External check 2 and the Idempotency under retry example say the engine's rest between two calls is the deployment's to hold inside the effect key horizon, and Action wiring 19 names the verdict rules it carries to a re-run); 2026-11-22 — Final Critique 11, a delta round, one reader (Linus beam-free), frozen at 6e98e08e — foundational count 0 after the blind second triage, clean, one sample (Linus's one foundational report, that the effect key horizon can be set below the halt bound so a rest between them passes Term longest attempt gap and fails Capability requirement 17, was placed refining B by both triages: Primitive policy 7 and Primitive policy 28 fix what a halted advance does, a deployment that sets the horizon below the halt bound breaks Capability requirement 17 and fails External check 2, and Linus's fix, the shorter of the two capping the gap, would have made Capability requirement 17 hold by definition; cured, refining: Term longest attempt gap says Capability requirement 17 holds the halt bound inside the effect key horizon); 2026-11-22 — Final Critique 10, full, three fresh readers (GRID glm-5.3-flash, EOS gpt-6-luna, Linus beam-free), frozen at fbd975b6 — foundational count 4 (every event now carries the compensable workflow id and one Event Log instance serves the composition, as Scott ruled on 2026-11-21, closing 2026-11-03-b; a compensable workflow whose completed step declares no compensating action could never close; a fire refused for a clock behind the start instant was read as a spine fault; the resume markers and the transition back could commit apart), not clean, no sample (cured: Composes 3 and 13, Event schema 14, Replay 1 and Action wiring 79; Invariant 4.1, Check 4.1, Term pending compensation and Term open obligation; Action wiring 93; Action wiring 94 through 96; the refining cures are External check 2 and 6, Term resume marker with Event schema 15, Term definition with Action wiring 24, Term unmarked irreversible step and the halt deadline's reason); 2026-11-18 — Final Critique 9, a delta round, one reader (Linus longcat-2.0), frozen at 28224918 — foundational count 0 after the blind second triage, clean, one sample; 2026-11-06 — Final Critique 8, a delta round, frozen at ef1f25a — foundational count 0, clean, one sample; 2026-11-05 — Final Critique 7, a delta round, frozen at 82d4603 — foundational count 1, cured by the settle, not clean, no sample; 2026-11-05 — Final Critique 6, a delta round, frozen at de92f1e — foundational count 1, cured by the settle, not clean, no sample; 2026-11-03 — Final Critique 5, frozen at f0729b8 — foundational count 12, cured, not clean, no sample; Final Critique 4, 2026-06-16, fresh reader — clean

retired labels: 29, listed in [the history](compensable-workflow.hist.md)
open: none
```

</details>

<details markdown="block">
<summary>
    <h2 id="decisions" style="display: inline-block; margin-left: 1.5rem;">Decisions</h2>
</summary>

Decisions are kept in [the pattern's history](./compensable-workflow.hist.md#decisions), one dated entry for each turn the pattern took; everything smaller lives in the commit that made it: `git log -- compositions/compensable-workflow.md`.

</details>

NOTE: End of Compensable Workflow.
