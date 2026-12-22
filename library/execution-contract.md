---
title: Execution Contract
nav_order: 1
---

# Execution Contract

<details markdown="block">
<summary>Table of contents</summary>
1. TOC
{:toc}
</details>


> The deterministic compilation target for Grace Commons atoms and apps. Every atom is a state machine whose transitions execute via a fixed four-step pipeline over two effect channels and two pure-function boundaries. Nothing else is permitted at runtime.

This document is the contract between the Grace Commons spec layer and any runtime that claims to implement it. It names the three primitives, defines the pipeline, specifies the mapping from atom spec sections to compilation targets, and defines what conformance means. Beacon — the reference implementation — is the worked instantiation of the contract, not the contract itself. Any runtime that satisfies the contract is a conforming implementation.

---

## Core claim

Every Grace Commons atom compiles into a single explicit state machine. Every transition of that state machine executes through the same four-step pipeline — read current state, evaluate guards, write new state, project output — in that order, with no deviations and no additional steps. No runtime behavior exists outside this pipeline. That is the entire system.

---

## Logic Confinement Principle

The overwhelming majority of async, consistency, timing, and correctness problems in software originate from behavioral logic leaking into the wrong layers. Grace Commons enforces a strict confinement discipline across all conforming implementations. The three primitives and the four-step pipeline below are its concrete expression.

Each rule carries a label, and a specification citing one names it with the contract's name first — `Execution Contract Logic confinement 3` — as a cross-specification citation does (GRACE-lang Hard invariant 28).

**Logic confinement 1: Core is pure.** All atom and app logic is synchronous, deterministic, and side-effect-free. No IO, no time sources, no randomness, no cryptography inside core logic. If it feels like it should be async, it belongs outside core.

**Logic confinement 2: Single seam rule.** Every mutation crosses exactly one transactional boundary. No business logic is permitted in route handlers, middleware, or adapters. The app is the seam; handlers are plumbing.

**Logic confinement 3: Explicit inputs only.** Time (`clock_t`), identifiers (`id_t`), and cryptographic material are injected as explicit inputs — never generated inside G or T. A transition function that calls `Date.now()` or `crypto.randomUUID()` internally is non-deterministic by construction. The pipeline makes both reads explicit direct effects — the clock at the top of Step 2 (one reading per invocation, shared by G and T), entropy at the top of Step 3, before T runs. A specification that relies on this cites Logic confinement 3 by its label; it does not restate it, and a rule that its transition MUST NOT allocate an id restates it.

**Logic confinement 4: Behavior as data transformation.** Prefer explicit construction over hidden work inside transactional functions. The pattern is: construct the value outside the boundary, pass it in, append it. Hidden side effects inside transactions are where correctness guarantees degrade silently.

**Logic confinement 5: Local, checkable invariants.** Every critical rule is asserted in the smallest possible scope. Distributed or implicit assumptions — "appendEvent always ensures X" — are replaced with named invariants in the spec and named assertions in the compiled test suite.

**Logic confinement 6: Async at the edge only.** All asynchronous, network, storage, and external work is confined to adapters. The pipeline itself — Steps 1 through 4 — is synchronous. Async enters core and complexity grows nonlinearly; Grace Commons eliminates the category by construction.

**Logic confinement 7: The clock's guarantees are the deployment's.** A specification reads the clock once per invocation, as Logic confinement 3 says, and trusts nothing about it beyond that reading and Logic confinement 24. What the clock guarantees — that its readings never go backward (monotonicity), that no one has set them (honesty), that they agree across nodes (synchronization), how far two clocks may drift apart (skew), and the timezone a reading is taken in — the deployment owns, for every specification it runs, and it MUST keep the first on each instance (Logic confinement 24). A specification that relies on one of these cites Logic confinement 7 by its label; it does not restate it.

**Logic confinement 24: The clock never goes back.** The deployment MUST keep the clock it reads for an instance of a specification from going back: each reading taken for one instance, an app action's one reading among them (Logic confinement 19), is no earlier than every reading taken for that instance before it, on whichever node it is taken and across every restart of the instance (Scheduled leg 1). Two readings may be equal. So a reading taken after a call's database read is no earlier than every instant the read holds that a call of the instance stamped from its own reading, as a transition's reading at the top of Step 2 is taken after its Step 1 read (Logic confinement 3); an instant a caller supplied (Logic confinement 12) is no reading, and the rule says nothing of it. What the rule does not reach stays as Logic confinement 7 and 18 leave it: how far the clocks of two instances may differ where their readings meet, and a clock the deployment does not hold to its guarantees, as a device's offline clock (Offline 1). A specification that relies on this cites Logic confinement 24 by its label; it does not restate it.

**Logic confinement 8: A mechanism computes at the seam.** What a deployment's mechanism computes — a digest, a proof, a credential check or a seal check — the mechanism computes at the seam, outside core, and the host injects the result as an explicit input, as it injects the clock reading and the ids (Logic confinement 1 and 3). An atom or an app decides on what the seam injects, never on the mechanism's internals. A specification that relies on this names the mechanism and what it computes, and cites Logic confinement 8 by its label; it does not restate it.

**Logic confinement 9: Arithmetic is exact.** Arithmetic in a rule or a declaration is exact, and the deployment computes it without loss — no overflow, no truncation and no rounding but the one a declaration names for its division (GRACE-lang Closed vocabulary 32) — so every conforming build computes one value from the same operands. A specification that relies on this cites Logic confinement 9 by its label; it does not restate it.

**Logic confinement 10: A string's order is its code point order.** Where a specification orders strings and names no other order — ascending, rising or in byte order — two strings compare by Unicode code point: the first code point at which they differ decides, and where one string is the start of the other, the shorter comes first. It is the order of the strings' UTF-8 bytes, and no locale, collation or other encoding's byte order changes it, so every conforming build orders the same strings one way. A specification that relies on this cites Logic confinement 10 by its label; it does not restate it.

**Logic confinement 11: `now` is the clock reading at the call.** Where a specification names `now`, it means the deployment's clock reading at the call: the one reading Logic confinement 3 takes for each call, which the host injects at the seam and the call's guards, its transition and its answer share. Nothing inside the transition reads the clock, and no caller supplies `now`. A specification that relies on this declares `now` by citing Logic confinement 11 (GRACE-lang Closed vocabulary 15); it does not restate the rule, and it may name the reading in the words of this sentence beside the citation ("the deployment's clock reading at the call, as Execution Contract Logic confinement 11 declares it"), which adds no clause of its own. A specification whose `now` means another reading names that reading for itself.

**Logic confinement 12: An instant a call leaves blank is `now`.** Where a specification lets a caller supply the instant of the act a call records — when it took place or took effect — or the instant a read evaluates against, and the call leaves it blank, the instant resolves to `now` (Logic confinement 11): wherever a rule of the specification compares, records or answers that instant, the action compares, records or answers `now`, and a rule asking whether the call left the instant blank still reads the call as the caller made it. An instant a call sets for later, such as an expiry, is neither, and what a blank one means is its specification's. A specification that relies on this cites Logic confinement 12 by its label; it does not restate it, and one whose blank instant resolves otherwise states its own rule, which stands in place of this one.

**Logic confinement 23: A supplied instant takes a default floor.** Where a specification lets a call of a writing action supply the instant of the act the call records on a record the specification already keeps, when the act took place or took effect (Logic confinement 12), the instant has a floor: the instant the record carries as its creation; an approval step's submission instant, a hold's placement instant and a workflow's instantiation instant are each that instant under the name the record carries it. The comparison spends no clock allowance (Logic confinement 18): a specification that spends one declares its own floor. A supplied instant that PRECEDES its floor is malformed (Input 1), and the action answers it with the refusal its specification gives a malformed instant (Input 3). A call whose act creates the record takes no floor by this rule, since its instant is the record's creation, and an instant a call sets for later, such as an expiry, is not the instant of an act and takes no floor by this rule: its floor, or none, is its specification's. A specification that declares another floor for an instant this rule reaches, or declares that it takes none, says why, and its declaration stands in place of this rule for that instant; a floor is never left unstated for an instant this rule reaches, since a specification that makes no such declaration has this rule's floor (as a cap takes its default in Input 2 and a clock allowance its default in Logic confinement 18). A specification that relies on this cites Logic confinement 23 by its label; it does not restate it.

**Logic confinement 19: An app action reads the clock once.** An app action reads the clock once, and every atom call it makes takes that reading as its now. The host injects the app call's one reading (Logic confinement 3 and 11) at the seam of every atom call that call makes, in place of a reading of the atom's own, so the app and every atom it calls read one now, and a stamp an atom writes from now carries the instant the app's own stamps carry. A substrate a composition calls (the section titled Substrate composition invocation) takes the injected reading as its one reading, and the host injects that reading in turn at every call the substrate makes, so a call's whole chain carries one instant. An atom called alone, and not by an app action, reads its own clock (Logic confinement 11). A re-driven call, as Recoverable Invocation's resume or a sweep, is a new call and takes a reading of its own, a later one: the rule binds one call, never an act carried across a recovery. An instant an atom lets its caller supply stays the caller's, and a blank one resolves to the injected reading (Logic confinement 12). An answer an atom's host gives from a clock of its own, which is no reading of now, stays the host's, as Lease's host answers a remaining term (Lease Capability requirement 4). Logic confinement 7 and Logic confinement 18 stand wherever the readings of two calls meet, on one node or on two; inside one app call there is one reading, and no clock allowance is spent between the app's now and a stamp an atom wrote from it. A specification that relies on this cites Logic confinement 19 by its label; it does not restate it.

**Logic confinement 25: An app action reads what was committed before its reading.** An app action reads and writes against the commits made before its one clock reading (Logic confinement 19): every read the action makes, each atom call's Step 1 read among them, answers the records as they stood at a commit made before the reading, together with the writes the action's earlier atom calls made. Where a record the action would read or write was committed after the reading, the action meets a conflict and answers it as Database 2 answers one: it decides nothing on the earlier reading and is retried as a new call, with a reading of its own (Logic confinement 19). So every instant an app action stamps from its reading is no earlier than each instant a record it read carries from a reading taken for that instance (Logic confinement 24), as an atom called alone already takes its reading after its Step 1 read (Logic confinement 3). A specification that relies on this cites Logic confinement 25 by its label; it does not restate it.

**Logic confinement 13: A reference is canonicalized at the seam.** The deployment canonicalizes every reference a call carries, a filter's value on a reference among them, at the seam and in a form the deployment owns, before the transition compares or records it, so every record and every comparison carry one spelling of each reference. A specification declares which of its values are references, as most do by a Term reference. A specification that relies on this cites Logic confinement 13 by its label; it does not restate it. A specification that gives the canonical form another owner states its own rule, which stands in place of this one, as Notification's business caller owns a recipient reference's canonical form.

**Logic confinement 22: An id is stored as the seam carried it.** An id a record carries, allocated by the host or supplied by a caller, is stored as the seam carried it, compared code point for code point and never normalized. A specification that relies on this cites Logic confinement 22 by its label; it does not restate it.

**Logic confinement 14: The seam, the transition and the business caller.** The seam is an atom's or an app's input and output boundary, the one place a call enters and its answer leaves, where the host injects every explicit input (Logic confinement 3 and 8). The transition is the evaluation of one call against the specification's records, inside core (Logic confinement 1). The business caller is the party whose action the call carries, never the source of an injected value. A specification declares each by citing this section or Logic confinement 14 (GRACE-lang Closed vocabulary 15), adding what its host injects at its seam, or by a definition of its own, which stands for its rules; it does not restate this one.

The caller the seam authenticates is the business caller (Logic confinement 14), and the three sound answers to where that caller is authenticated before a transition relies on the caller's authority, those of the authentication rule in the section titled *Authentication precedence* in [`pressure-testing.md`](../how/pressure-testing.md), are owned by [Authenticated Actor](./compositions/authenticated-actor.md).

**Logic confinement 15: A setting with no default is required at start.** Where a specification declares a deployment setting that a rule or a start condition of the specification reads, and states no default for the setting, the setting is a required setting. The deployment MUST set every required setting, and an instance MUST NOT start while a required setting is blank (GRACE-lang Term blank), as an instance whose starter is absent does not start (Scheduled leg 1). A setting the specification states with a default, a cap under Input 2 among them, is never blank, since the default holds wherever the deployment declares none. A specification that states what a blank setting answers or resolves to keeps its own answer in place of this one. It may do so by a declaration admitting the setting blank, by a rule reading the setting where the setting is blank, or by a rule setting the setting from another, as Audit Trail's reconciliation cadence takes the seal cadence's time arm and Gift Card's accepted currencies read blank as the empty set. A specification that relies on this cites Logic confinement 15 by its label and does not restate it.

**Logic confinement 16: An id the host allocates is supplied to one call.** The host MUST NOT supply one id it allocates to two calls of one instance of a specification (Database 7), whether the two calls are in flight together or one follows the other, and whether either is admitted or refused. An id the host allocates is a value it injects at the seam (Logic confinement 3 and 14) by which a call names or finds a record, an entry or an event the call may write, or from which the transition assigns such an id, as Credential's id material and Gift Card's card code are; the bounds Input 2 sets on an allocated id hold beside this rule. An id the host injects to name what an earlier call wrote, as Actor Suspension's host injects an actor's session tokens, is not allocated, and an id a call carries onward, on a later call's input or into an atom call its app action makes, is not supplied again. The rule takes the stronger of the two readings the corpus wrote: an id distinct only from the ids the records already hold is not enough, since it may be supplied to two calls in flight, each judged before either commits, or twice by a counter that restarts with the process, so two records share it; a specification's own rule that an id names no record already held stands beside this one, as Credential's and Gift Card's do. A specification that relies on this cites Logic confinement 16 by its label; it does not restate it.

**Logic confinement 17: A setting is read at start and holds until the next start.** Where a specification declares a deployment setting that a rule or a start condition of the specification reads, an instance reads the setting at its start, the first start and every restart (Scheduled leg 1), and every rule and every run of the instance reads that reading until the next start. A change to the setting after a start takes effect at the next start, or, for a cap Input 2 holds out of effect, at the start Input 2 names: no call or scheduled run of the running instance reads the changed value, and the start conditions are judged once, at the start, on the reading the instance then holds. A specification that states its own answer for a setting, as a configuration version retained for the audit horizon answers for the interpretation configuration, keeps it. Without this rule one build reads a setting once and another reads it live, so a start condition that held at the start (the audit horizon exceeding the escalation reach) is read again at a later run by one build and not by another. A specification that relies on this cites Logic confinement 17 by its label and does not restate it.

**Logic confinement 18: The clock allowance takes a default.** Where a specification compares a reading taken from one clock with a stamp or an instant minted from another, it spends the clock allowance: one setting, the most the two clocks may differ, held until the next start (Logic confinement 17). The specification states the setting with a default of 1 second, and the deployment overrides it at the seam; since the setting has a default it is never blank (Logic confinement 15), and the specification's start check refuses an override that breaks one of its start conditions. A specification names where the allowance is spent. A specification that compares a reading of now with an instant another call stamped, and spends no allowance on the comparison, says so in its Term now and names the operations that compare; whether the clocks of the two calls agree across nodes is then the deployment's (Logic confinement 7). The name is the owner's: Recoverable Invocation's term is "clock allowance" (decided by Scott's standing rules: one name for one thing, and one word where one serves). A specification that relies on this cites Logic confinement 18 by its label and does not restate it.

**Logic confinement 20: A read takes its one clock reading before its database read, and a retry reads again.** A read that answers against `now` takes its one clock reading (Logic confinement 11) before its database read, as Logic confinement 3 places a transition's at the top of Step 2. A conflict retry under Database 2 reads the clock again as it reads the database again, so the retried call decides on a reading no earlier than the state it reads. A specification that relies on this cites Logic confinement 20; it does not restate it.

**Logic confinement 21: A record carries a digest of a bearer token, never the live token.** A record, an event and an intent carry a digest of a bearer token or a secret, never the live value, the digest computed at the seam (Logic confinement 8); where a rule keys by the token, the digest is the key. A bearer token is a value whose presentation alone grants an authority or proves an identity, as a capability, session or invitation token does; a secret is a value the deployment keeps from the parties that read its records. A value a caller chooses to name or deduplicate its own call, as an idempotency token does, is neither, and a record carries it as its specification says. The digest the seam computes for a bearer token or a secret is a one-way, collision-resistant function of the value as supplied or presented, the same function for every call naming one record and for every record one instance holds; where one instance holds a record carrying a digest, a deployment MUST NOT change the function. The value's entropy is the min-entropy in bits of the process that allocated or generated the value as supplied or presented, the negative base-two logarithm of the greatest probability that process gives any one output; the digest's output bits are the count of bits of the digest itself, never the length of any encoding of it; the value's entropy MUST NOT EXCEED the digest's output bits. The function's identity and, where the deployment does not bind the process that generates the value, the value's entropy are each an external check, read from the deployment's declaration, as Conformance 9 reads a deployment's wiring. A write that would give a record a digest another record of its type already carries does not commit, and the action answers `storage-failure`, as a write that fails does. A specification that relies on this cites Logic confinement 21; it does not restate it.

---

## The three primitives

### State Machine (SM)

A state machine is defined as a six-tuple:

```
SM = (S, E, T, G, I, Q)
```

- **S** — the finite set of named states. Maps to the atom's State section (state names only).
- **E** — the set of typed events, one per action. Maps to the atom's action signatures.
- **T** — the transition function: `S × E × Params × clock_t × id_t → S`. The body of T is a direct effect (a database write); T itself is deterministic given its inputs. `clock_t` and `id_t` are injected — see Pipeline below.
- **G** — the guard function: `S × E × Params × clock_t → pass | typed_failure(reason)`. G is a pure function. It takes `state_t` (read in Step 1), the event parameters, and the injected clock reading `clock_t` (read as a direct effect at the top of Step 2 — see Pipeline below); it returns either pass or a typed rejection. `clock_t` is what temporal guards evaluate against: a reject-future-timestamp bound or an ordering check against a stored timestamp is a comparison between explicit inputs, never an internal clock read. The typed failure space is exactly the set of rejection reasons named on the refuses lines of the atom's Operations.
- **I** — the invariant set. Each named invariant in the atom's Invariants section maps to a member of I. Invariants are not assertions run on every read; they are correctness conditions the compiler must prove T preserves. Two classes: *single-state invariants* (hold over the new state after each write — assertable as a post-write pure function) and *sequence-safety invariants* (hold over any history of states — the compiler must prove T never produces a violating state, not assert at runtime).
- **Q** — the query surface: the named read queries the SM exposes without triggering a transition. Maps to the read actions in the atom's Operations signature block — the actions that read a record and answer without writing. Each query is a direct effect (DB read) followed by a pure projection. An action that reads no record and answers from the call's inputs alone makes no read, and Read 1 does not reach it. Q does not modify state.

Action return values — the `id` returned by `assign`, the `ok` returned by `confirm` — are a separate surface **R**: a pure projection function over `state_{t+1}` and the event, emitted as part of Step 4. R is not part of the SM tuple. A bare `ok`, an answer that acknowledges the call and carries no value, means the same in every specification and is stated here once: a specification that answers it needs no term entry and no `Term` line for it.

**Key rule.** A state machine is the only construct permitted to mutate persistent state. All mutation happens inside T, expressed as a database write. Pure functions and queries never mutate state.

---

### Pure Function (PF)

A pure function takes typed inputs and returns typed outputs with no IO, no state mutation, and no side effects. Pure functions are deterministic: same input, same output, always. They are used for guard evaluation, input validation, description normalization (as in Task's description policy — NFC normalization, trim, length check), invariant assertion, and projection formatting. A pure function may not invoke a direct effect.

---

### Direct Effect (DE)

A direct effect is an explicit, observable IO operation: a database read, a database write, a clock read, an entropy read (for ID generation), or an external API call. Direct effects are never hidden inside pure functions or inside the SM definition. Every direct effect is named at its call site and appears in exactly one step of the pipeline, or at the seam where a deployment's mechanism runs it (Logic confinement 8), as the injection paragraph below places it.

---

## The execution pipeline

Every state machine transition executes this exact sequence. No deviations. No additional steps.

```
Step 1.  READ STATE          DE   state_t  = database.read(entity_id)
Step 2.  EVALUATE GUARDS     PF   clock_t  = clock.now()              (DE)
                                  result   = G(state_t, event, params, clock_t)
         if typed_failure:        return typed_failure(reason)   → caller
Step 3.  TRANSITION + WRITE  DE   if pass:
                                    id_t        = entropy.generate()   (DE, if needed)
                                    state_{t+1} = T(state_t, event, params, clock_t, id_t)
                                    database.write(state_{t+1})
Step 4.  PROJECT OUTPUT      PF   output = R(state_{t+1}, event)
                                  return output   → caller
```

**Clock and ID are injected, never called from within G or T.** The clock is read once per invocation — an explicit direct effect at the top of Step 2 — and the same `clock_t` is passed first to G and then to T; the entropy read is an explicit direct effect at the top of Step 3, before T runs. G and T receive `clock_t` (and T additionally `id_t`) as parameters; neither reads the clock or generates IDs internally. A G or T that calls `now()` or `uuid()` inside itself is non-deterministic — it cannot be given fixed inputs to produce a predictable output, which means it cannot be tested deterministically and cannot be treated as a compilation target. Injection discipline is what makes both functions deterministic in their inputs. The single shared reading also removes guard/stamp skew: the value a temporal guard validated is byte-identical to the value T stamps into the record. What a deployment's mechanism computes (Logic confinement 8) is injected the same way: the host runs the mechanism at the seam on what the call carries before Step 1 where the result names the record the Step 1 read takes, and where the mechanism compares against a stored value, on what the call carries and on what Step 1 read of it, after Step 1 and before the guards of Step 2, and G and T receive the result as a parameter and run no mechanism. A mechanism that supplies no result answers `state-unavailable`, as a failed read answers it (Read 1), and writes nothing (Read 3). A specification that states its own answer for such a mechanism keeps it in place of this one, as Actor Identity keeps `mechanism-unavailable` (Constituent failure 2). The entropy a mechanism itself consumes is the mechanism's own, drawn at the seam with it, and is not the Step 3 read that supplies `id_t`.

**The record a rule names is the one the call's key names.** In a rule about an action, the atom's record named with no other qualifier, *the task* or *the session's status*, is the record Step 1 reads: the one the call's key (`entity_id`) names. So `IF the session's status EQUALS revoked` in Session Operation 23 reads the session the call's session id names. A rule that means another record names it by its own key or qualifier, as *another task* or *a task in the active set* do (GRACE lang v0.77, the maintainer's ruling of 2026-11-28, 2:44 PM Central).

**ID generation is conditional.** `id_t` is generated only for transitions that create new records — `place_hold` in Provisional Commitment, `assign` in Assignment, `add` in Task. Transitions that mutate existing records (confirm, release, expire, recall, edit, complete) do not generate an id.

---

### Step 1 failure

If the database read fails, the pipeline aborts before Step 2. The guard never evaluates; no transition fires. The caller receives `state-unavailable`. This is an infrastructure failure, not a guard failure. Read 1 through 3, in the section titled The Database contract, are the rules a specification cites for it.

---

### Step 3 failure

If the database write fails after Step 2 returns pass, the pipeline aborts. The caller receives `storage-failure`. The state at `entity_id` is unchanged — `state_t` remains the durable state. This is a critical distinction from Step 1 failure: in Step 3, the guard already passed. A caller who retries on `storage-failure` must understand that the transition may have partially executed — and whether partial execution is recoverable depends on the atom. (In Permissions, a `storage-failure` on `revoke` means the grant remains Active; the caller must not assume it is revoked and must retry. That atom states the caller's reading as Operation 15, and its Revoke persistence failure edge case requires the retry and, in a high-assurance deployment, a security alert.)

---

### Multi-write atomicity

Some transitions make two writes (reassign in Assignment: mark old assignment Transferred, create new Active assignment), and an app action that calls two atoms' writing actions makes two. Both writes are part of a single Step 3. The atomicity contract: both writes commit or both are rolled back. A partial state — one write committed, the other not — violates the atom's or app's invariants and must not be observable. The implementation provides the transactional boundary, and Database 1 (the section titled The Database contract) is the contract it meets, written once: a specification cites it rather than restating it.

---

## Atom compilation rules

The Grace Commons atom spec maps to the execution model through a direct section-to-target mapping:

| Atom section | Compilation target |
|---|---|
| State (the declared states) | S — the named state set |
| Operations (the signature block's inputs) | E — typed event set per action |
| Operations (the signature block's refuses lines) | Typed failure space of G, in the order G answers it (Refusal 1) |
| Operations (each rule that answers a refusal) | G — guard function per event, evaluating over state_t and clock_t |
| Operations (each rule that records or changes a unit) | T — transition function body (DB write per transition) |
| Invariants (single-state) | Post-write PF assertions; compiler emits checks after database.write |
| Invariants (sequence-safety) | Compiler correctness obligations on T; runtime serialization guarantees |
| Operations (the read actions) | Q — named read queries; DE reads + PF projection |
| Operations (the signature block's answers lines) | R — per-event return projection; PF over state_{t+1} |
| A policy family — String policy, or a spec's own, such as Task's Description policy | PF normalization functions, called inside G before guard evaluation |
| Identity model | id_t injection rule: generate once per creation event, inject into T |

**Atom budget 1: An atom carries at most one of failure or concurrency.** An atom carries its records' create, read, update and delete, time, and who acts, and at most one of two harder things: failure, the outside world breaking part way through an action, or concurrency, two actors on one thing at once. An atom carries one where its own rules answer, record or recover it beyond what every action gets from this contract (Read 1, Step 3 failure, Database 2); a need or a contract need it states names what another pattern or an outside system carries, and adds nothing to the atom's own. An atom that carries both is a split candidate: a round's triage flags it, and it is never split without a design review before the split (Scott, 2026-11-23 4:54 PM Central).

**Invariant classes matter for code generation.** Single-state invariants (Invariant 7 timestamp ordering in Task, Invariant 2 event immutability in Event Log) compile to post-write assertions — pure functions the compiler emits immediately after `database.write` to check the new state satisfies the invariant before returning. Sequence-safety invariants (Invariant 1 membership exclusivity in Task, Invariant 7 reassign atomicity in Assignment) cannot be checked in isolation after a single write; the compiler must prove that no execution of T starting from a valid state can produce an invalid state, and the runtime must serialize transitions to prevent concurrent races from bypassing this guarantee.

---

### Section-name classification — the mapping tables are the SSOT

The two section-mapping tables in this document — the atom-section → compilation-target table above, and the spec-section → test-type table in the Testing model — together with the classification below are the **canonical record** of the correspondence between [`spec-format.md`](../how/spec-format.md)'s section names and the runtime. spec-format owns the containers (which sections exist, their order, their tiers — see the section titled Ownership seam with the Execution Contract in it); this document owns what those sections mean when lowered. The tables are keyed to spec-format's section names, which makes them the seam where the two documents can silently drift: a section renamed or added in spec-format with no entry here leaves the compiler's contract speaking about a container that no longer exists — the same failure class as a mirrored library-state count. The classification plus the lint check below make that drift mechanically catchable instead of reader-dependent.

**Every section name spec-format requires is classified exactly once** — either *compiling* (a mapping-table row or a named section of this document specifies its lowering) or *non-compiling* (its content is human-tier, scope-declaring, or evidence-bearing — consumed by readers and the methodology, not by the compiler):

- **Compiling — atom shape:** Identity model; State; Capability requirement (lowers to the host seam's injected inputs); Operations (the signature block, the guard and transition rules and the decision table beside them); Invariants; Examples. (Rows in the two mapping tables, keyed by the prose names they were written against.)
- **Compiling — composition shape:** Composes (lowers to the constituent interface bindings and the declared instance topology — see the section titled Substrate composition invocation); Composition state (lowers per the section titled App state — each derived index compiles to a rebuildable projection with its named rebuild procedure); Capability requirement (lowers to the deployment's named knob surface and the host seam's injected inputs); Primitive policy (lowers to PF validation/normalization functions — the composition-boundary instance of the atom's validation rules); Identity (lowers to the id injection rule, as the atom's Identity model does); Audit arm (lowers to the substrate-rejection mapping of the section titled Substrate composition invocation — one branch per declared arm, plus the read-back that decides a landed record from an owed one); Action wiring (lowers to the app's flow, plus one app test per named action); Reconciliation (lowers to a scheduled leg with its own entry point, started as the section titled Scheduled legs says, its two edges as guards, and its writes under the declared service identity); Housekeeping (lowers to a scheduled read-and-report leg with its edges as guards and no constituent write — the compile-time distinction from Reconciliation being that it emits findings rather than records, and carries no window); Scope vocabulary (lowers to the scope constants the Permissions instance is provisioned with and the gate each named action calls); Verdict (lowers to the verification read's answer function — a total decision over the evidence the read gathered, one branch per class or outcome); Composition-level invariants (post-wiring assertions).
- **Compiling — regulated overlay:** Generation acceptance (a grouping header whose Conformance checks compile to named read queries); Conformance checks (named read queries); Regulated adversarial scenarios (acceptance tests).
- **Compiling — app shape:** Jobs (each job's check lowers to one acceptance test of the app, the check its assertion); Atoms (lowers to the app's atom interface bindings, one for each atom the section names — see the section titled The atom interface contract); Bonds (each bond instance lowers to its wiring, the one offer it names serving the ambiguous need, Bonds Bond 7; a bond the atoms' own lines form lowers from those lines, Bond 8, and the section's prose lowers nothing); The app's permission need (lowers to its row-level rule: each action the need names asks the permission offer's check, of the caller and of the scope its App permission rule gives, ahead of the action's flow, Bonds permission 2, and an action no rule gates asks none); The app's checks and answers (each App check lowers to its read in the action's one transaction, ahead of the atom call it guards, Bonds Key 22, and to its refusal where the app's refusal order places it, Refusal 1; each App answer lowers to the answer or refusal of the actions it names; the section's prose lowers nothing); Glue (each line lowers to the action wiring of the app action it names: the step it adds to that action's flow, in that action's one transaction, the section titled The pipeline applies to app actions); Actions (lowers to the app's flow, each row one app action calling its atoms' actions in the order the row gives, plus one app test for each action, as Action wiring does); Connector (lowers to the app's connector: one tool for each row of its table, calling the action the row names with that action's inputs and answering its answer, under the session the app's permission rules open; the section's prose lowers nothing).
- **Non-compiling (named):** Frontmatter; Title; Intent; Summary; Non-goals (scope declarations naming composing patterns, which do not lower); Edge cases (a grouping header: the rule families under it — Atomic writes, Clock dependence, Clock semantics, Concurrency, Indeterminate outcome, Retention asymmetry and String policy — lower by their own rules, and its prose cases do not); Wiring decision (the defended decision for the human tier, whose rules restate no lowering the Action wiring does not carry); External checks (questions needing evidence the records do not carry); Composition notes; Needs; Offers (an atom's bond lines, which the gate matches by type and which lower nothing until an app wires two atoms); Terms; Vocabulary; Standards references; Status; Ledger; Decisions.

*Composition logic* and *Structure* are **grouping headers**, not leaf sections: neither has a lowering of its own, and each is classified through its subsections — Structure through Identity model, State, Capability requirement, Operations and Invariants; Composition logic through Composition state, Capability requirement, Primitive policy, Identity, Audit arm, Action wiring, Reconciliation, Housekeeping, Scope vocabulary and Verdict (compiling, above) plus Wiring decision (non-compiling, above). It is named here so that every required section name spec-format enumerates appears in the classification, per lint check (1) below. The headings of the tree order (the section titled *The tree order* in `spec-format.md`) are grouping headers in the same way: *What it is*, *What it keeps*, *What people do*, *Every action*, *What is and what should never be (Invariants)*, *When something happens*, *While something is so*, *Optional*, *Left to others*, *Example*, *Source* and *Proof* have no lowering of their own, and each is classified through what it carries, a rule by its family and a subsection by its own name above, so a rule lowers the same in either shape. An app's *What it is* carries only prose and lowers nothing, and *Status* is non-compiling, as above.

**The section-name lint check (specified; sibling of the dangling-link check).** A linter pass in the same family as [`tools/linter/lint.py`](https://github.com/scottromack/grace-commons/blob/main/tools/linter/lint.py)'s dangling-link check and the planned dangling-capability check enforces the classification bidirectionally: (1) every required section name enumerated in spec-format's three shapes appears in the classification above, and (2) every name in the classification is still a section spec-format requires. A name failing (1) is an unclassified new or renamed section — this document has not decided what it means at runtime. A name failing (2) is a stale classification entry — this document speaks about a container that no longer exists. Either is a finding routed through the standard channel against the edit that broke the correspondence. `lint.py`'s `H-classification` runs it, reading the section titled Heading standard in `spec-format.md` for direction (1) and the whole of spec-format for direction (2); any edit to either document still names the other in the same change.

---

### Regulated atoms

Atoms carrying the regulated overlay, and any atom whose examples invoke regulated domains, compile with two additional outputs beyond the standard set:

**Generation acceptance checks.** Each check in the atom's Generation acceptance section compiles to a named read query over the record set — a SQL query an external auditor can run to verify the invariant holds without recourse to source code. These checks are first-class outputs of the compiler, not tests.

**Generation acceptance 1: A check comparing a record with an earlier state reads its committed versions.** Where a conformance check compares a record with an earlier state of it — that a field stands unchanged, that a record left no terminal state, that a list grew no shorter, that no record left the database — it reads the record's committed versions, each the record as it stood at the commit that wrote it, which Database 5 keeps readable, and never an auditor's earlier read, which no record holds. The check holds across every commit since the record was first written, so a deployment that changed a record before an auditor's first read fails it as one that changed the record after does. A specification that relies on this cites Generation acceptance 1 by its label; it does not restate it.

**Regulated adversarial scenario tests.** Each of the three canonical adversarial scenarios (regulator audit, disputed transaction or data-subject request, breach investigation) compiles to a named test that seeds the record set to a known state, runs the adversarial query, and asserts the expected result. These tests are executable specifications of the invariants the atom claims to provide to an external evaluator.

---

## App model

An app is chosen atoms, the bond instances it declares and a little counted glue (Scott, 2026-11-22), and an app may be of any shape (2026-11-23). It is not a merged state machine and owns no records of its own, save the one table the section titled App state names: it is a **stateless flow over its atoms**, a function that, within one call of one of its actions, runs its atoms' actions in the order it states. What looks like an app's state (the answer one atom gave, the branch taken) lives on the call stack for that one call and is gone when the call returns. A state of the app's own would have no atom page, no identity model, no durability contract and no invariants, so the app keeps none: where it must remember that a sequence ran, the memory is an atom's records, read through a journal offer (the section titled Two kinds). The one state an app may carry is a derived index, and the one table an app may own is Shared Todo's registered clients (the section titled App state).

An atom that holds no records, such as Money, is a recordless atom (the section titled Two kinds): it is called by the app's glue, and an atom bonds only where the atom declares a need or an offer, Money declaring none.

A composition not yet dissolved into an app is held to every rule of this contract said of an app: its actions are app actions, its constituents are the app's atoms, and its wiring layer is the app's flow, so each label below keeps its meaning for it, no composition loses its meaning and no sweep runs.

### App state — the derived-index rule and the extraction rule

This section is the single owner of what an app's state means; the section titled Composition state in [`spec-format.md`](../how/spec-format.md) is the container that documents each element against it.

One question is asked of every state element an app carries: **is every fact in it derivable, at any time, from its atoms' records through their declared queries?**

**Derivable: a derived index.** A derived index is a cache over the atoms' records, every fact of which a named rebuild regenerates from empty; it is permitted because it carries no truth. Three obligations attach:

1. **Named derivation.** The page names the records the index derives from and the rebuild procedure: the queries that regenerate it from empty.
2. **Outside the atomicity surface.** The index lies outside its action's multi-write atomicity: an entry is evidence that the truth-bearing writes committed, never a peer write the compensation must handle. A missing or lost entry is a rebuild trigger, not data loss, and a formal model of the action omits the index.
3. **No consistency claim.** The index claims no transactional consistency across atoms (the section titled Boundary rules). A projection that must be consistent with its sources, or readable under a guarantee a rebuild cannot honor, is a materialized-projection atom, not an index.

**Derived index 1: A missing entry is rebuilt before an action decides on it.** Where an action reads a derived index and finds no entry for a key, the action does not answer, admit or refuse on the missing entry before rebuilding the key's entry from the records the index derives from, by the rebuild procedure obligation 1 names; it decides on the rebuilt entry, and a key the rebuild finds no fact for carries no entry. A specification that relies on this cites it by its label, `Execution Contract Derived index 1`, and does not restate it.

The worked example is Immutable Ledger's `disclosure_to_event`: the binding already lives in the substrate ledger's `ledger.disclosed` events (`data.disclosure_id`), and both orphan checks run by reading the substrate's Event Log without the map.

**Not derivable: an extracted atom (the extraction rule).** Marked prose is promoted to an atom (Scott, 2026-11-22): state that carries truth no replay of the atoms' records reproduces is an atom not yet extracted, and the repair is to extract it, not to bless the omission. Idempotent Reservation's `token_results` is the worked case: which result was returned for a token is truth that Duplicate Prevention's membership answer does not hold, and the extraction it forces, an **Idempotency Result Memo** atom, is a roadmap proposal ([`roadmap.md`](../log/roadmap.md)).

**Until an extraction lands, the exception is named, never normalized.** An element carrying such truth is declared *extraction-pending* in Composition state or, in an app, whose shape has no such section, in the Term of its page that names the element, naming the proposed atom. An unflagged truth-bearing element is a conformance finding; a flagged one is recorded debt riding the extraction's schedule, and since extractions touch reviewed patterns and their models, they ride touch-triggered rounds.

**The one app table: Shared Todo's registered clients (Scott, 2026-12-21 9:02 AM Central).** Shared Todo keeps the OAuth clients its connector registers, each with its client id, its name, its redirect addresses and the agent made for each person who signed in from it, in a table of its own in the database, supplied PER Database 1 through 7 as an atom's records are and declared in the Term of its page that names it. The table carries truth no replay of the atoms' records reproduces, and it carries no extraction-pending mark: it is the app's own, by Scott's ruling, and no extraction is owed for it. No other app keeps a table of its own, and every other element an app carries is a derived index or is extraction-pending, as above.

### What the app does

An app does three things:

1. **Its actions.** The surface people and the API call: an add, a claim, a complete.
2. **Its flow.** For each of its actions, which atom actions run, and in what order. A flow takes three shapes. *Sequential*: one atom's answer is an input of the next call, a local value passed on, as a duplicate check runs before a hold is placed. *Conditional*: a pure function over what the atoms answered chooses the next call, or no call, and no routing decision is stored. *Parallel*: calls independent of each other, whose answers the action may join into one projection, under the rule for parallel calls in the section titled Boundary rules. The app may call any of its atoms at any point of its flow, the same atom more than once.
3. **Its counted glue.** What no atom and no bond carries yet, each line counted on the app's page and tagged with how it leaves: promoted to an atom, demoted to a bond, or dying.

What atoms need of each other goes by bonds ([`bonds.md`](./bonds.md)), never by the flow: the flow writes no edges, and a need that meets exactly one offer forms its bond with nothing written (Bond 8). A permission gate is the permission bond, asked ahead of the gated action (permission 2), and not a branch the flow writes. An invariant over two atoms' records that no atom and no bond carries is glue, counted, until one does.

### The atom interface contract

An app reaches each of its atoms through a fixed interface: **accept an event, receive a projection.**

```
AtomInterface = {
  accept(event, params) → output | typed_failure(reason)
  query(name, params)   → result_set
}
```

The interface is a **gray box** (Scott, 2026-11-25 3:23 PM Central: "I think I would call it gray boxes. Black boxes for convenience but with summaries"): an app wires an atom only by its needs, offers, actions and queries, never by its insides. It reads no atom's state directly, joins nothing against an atom's tables outside its queries, inspects no atom's state set and calls no atom's G or T, which the atom's own pipeline runs when `accept` is called. A reader sees inside through the atom's summary, which is generated from its rules and never written by hand (Scott, 2026-11-17: "our summaries are strictly generated").

**Atom interface 1: An app changes an atom's records only through the atom's declared actions.** An app writes an atom's records only by calling the atom's own declared actions, each through the atom's pipeline, never by a write of its own. Reading the records keeps an app from no such call: an app action reads, guards and then makes its atom calls in its Step 3 (the section titled The pipeline applies to app actions), and a rule of an atom that forbids an app reading its records to write them forbids only a write outside the atom's declared actions. A specification that relies on this cites it by its label, `Execution Contract Atom interface 1`, and does not restate it.

**No cross-atom DB joins.** A join across two atoms' tables outside their queries is governed by neither atom's page, has no guards or refusals, and breaks silently when either atom's schema changes. A read that needs two atoms' data joins their queries in a pure function, `join(AtomA.query(name), AtomB.query(name))`: the two reads are the direct effects, and the join has no IO.

### An app and its atoms in conflict

An app never requires what one of its atoms forbids (Scott, 2026-11-28 1:04 PM Central, "yes to all recommendations", on the comparison of SpecDD and GRACE lang, its section 6). Atom interface 1 already holds this at run time: an app changes an atom's records only through the atom's own actions, and an action refuses what its atom's rules forbid. The two rules below state it, so the conflict is found when the app is read and not when a call is refused.

Term app line: a glue line, an App check or a bond instance of an app.

Term record verbs: require, hold.

```
App conflict 1: An app line MUST NOT require an act that a rule of an atom of the app forbids.
App conflict 2: IF a rule of an app applies to an act AND a rule of an atom of the app applies to the act AND the two rules differ in strictness THEN the stricter of the two rules MUST hold.
NOTE: A pair of rules either rule meets is a finding of the app. It is settled by changing one of the two patterns, never by choosing either rule. The one stated exception is Database 6: a purge or scrub that another specification declares under Database 4 removes what an atom's no-removal rules keep, and it is answered by that specification's records, so it is no conflict. check.py gates the half a form reader decides, B-app-forbids: a glue line or an App check that requires an atom's action in a state whose rule refuses it.
```

### The pipeline applies to app actions

An app action runs the full four-step pipeline at the app's level: its Step 3 holds the atom calls in the flow's order, and the multi-write atomicity obligation spans every atom's records it writes. An app's read is its atoms' queries, direct effects, followed by a pure join: the app owns no records, save the one table the section titled App state names, and it derives.

### Mapping an atom's answers

Every rejection an atom answers to an app's call is mapped at the app's boundary, **propagated** (passed through unchanged) or **renamed** (re-coded, including surfaced under a code of the app's own), and a rejection that decides an action's outcome always surfaces in one of the two forms, never silently absorbed. An idempotent replay returns a cached outcome by not calling the atom again, a query branch on a duplicate-token check as in Idempotent Reservation, not by swallowing a rejection the atom raised. This is the one rejection-mapping rule, for an atom's answers and a substrate's alike; spec-format's *Action wiring* container lists the mapping and defers here for what it means.

**Constituent failure 1: An atom's storage-failure is the app action's.** Where an atom answers `storage-failure` to a call an app action makes, Database 1 fails the whole app action: none of its writes commits, its atoms' included, except a record the app action's protocol has already had acknowledged under Database 3, which that protocol closes by its own refusal and which stays committed (Recoverable Invocation commit 2, commit 3, Non-goal 1). The app action answers `storage-failure`, as Read 4 answers a call whose own write fails, unless the app lands the atom's answer as a code of its own that commits nothing, such as recording-failure carrying intent or a code naming the step that failed, by a rule that cites this label.

**Constituent failure 2: An atom's registry-unavailable is the app action's.** Where an atom answers `registry-unavailable` to a call an app action makes — the host could not read, at the seam, the registry the atom decides on, as Actor Identity's attest and Retention Window's place under retention answer it — the app action answers `registry-unavailable` unchanged, as a propagated rejection, unless the app lands it as a code of its own by a rule that cites this label. An atom's `mechanism-unavailable`, which Actor Identity's attest answers where the deployment's credential mechanism supplies no credential check, is the app action's on the same terms: the app action answers `mechanism-unavailable` unchanged, as a propagated rejection, unless the app lands it as a code of its own by a rule that cites this label.

**Constituent failure 3: An atom's state-unavailable is the app action's.** Where an atom answers `state-unavailable` to a call an app action makes, the atom wrote nothing (Read 3), and the app action commits nothing (Database 1) and answers `state-unavailable` unchanged, as a propagated rejection (Read 1), unless the app lands it, by a rule of its own, as a code of its own that commits nothing, as one landing it where it lands the atom's storage-failure does, or resolves it, by a rule of its own that cites the atom's rule giving the app the response (Duplicate Prevention Non-goal 1), as the answer that rule names, the app action then deciding on its own guards. A specification that relies on this cites it by its label, `Execution Contract Constituent failure 3`, and does not restate it.

---

### Scheduled legs

A Reconciliation lowers to a scheduled leg with its own entry point, and a Housekeeping section to a scheduled read-and-report leg (the section titled Section-name classification); a sweep, scan or other run a specification starts on a cadence, rather than on a caller's call, is a scheduled leg too. What starts a scheduled leg is the same for every specification, so it is written once, here: a specification that relies on it cites it by its label, `Execution Contract Scheduled leg 1`, and does not restate it.

**Scheduled leg 1: The deployment supplies a scheduled leg's starter.** The deployment supplies each scheduled leg's starter: a facility that starts the leg whenever a process serving the instance starts — the instance's first start and every restart — and on the leg's cadence, and that survives the loss of any one process serving the instance, so a run the cadence charges starts though the process that ran the previous run has died. An instance whose starter is absent does not start. When a run starts — its cadence, and the bound it starts within after an earlier run — is the specification's, and the starter keeps it. A starter is a deployment facility that no record carries, so whether a deployment supplies one is an external check, read from the deployment's own declaration as Conformance 9 reads its wiring.

**Scheduled leg 2: A reconciliation leg a sweep pairs with runs once per run of the sweep, on that run's now.** Where a specification pairs a reconciliation leg with a sweep, the leg starts one run per run of the sweep, reads the now the sweep read for that run (the sweep reads now once per run at its own seam, Recoverable Invocation Primitive policy 18), and takes no clock reading of its own; the host injects that now at the leg's seam once per run. A leg that starts on a cadence of its own, or reads a second reading at its seam, judges a record at the edge of an examine window or a horizon young on one run and aged on another, and two builds disagree. Whether a deployment starts the leg with the sweep's run is an external check, read from the declaration of the starters (Scheduled leg 1). A specification that relies on it cites it by its label, `Execution Contract Scheduled leg 2`, and does not restate it.

---

### Substrate composition invocation

Apps do not nest: atoms are siblings on one plane ([`bonds.md`](./bonds.md)), and an app names atoms, never another app. This section holds only for a composition that names another composition as a constituent, a **substrate**, until the two dissolve into apps: Defensible Retention names Audit Trail; Resolve a Person's Data Rights names Defensible Retention; Privileged Access Provisioning names Multi-Party Approval and Audit Trail at once. The section titled Compositions of compositions in [`spec-format.md`](../how/spec-format.md) owns how the Composes section names a substrate; this section owns what the naming means at runtime.

A substrate is reached through exactly the surface its own page declares, the atom interface one level up:

```
CompositionInterface = {
  invoke(action, params) → output | typed_failure(reason)
  query(name, params)    → result_set
}
```

Every gray-box clause carries over: the composing layer reads none of the substrate's constituent records directly, joins nothing outside its declared read surfaces, and neither re-derives nor polices the substrate's wiring. A substrate's rejections are mapped as an atom's are (the section titled Mapping an atom's answers).

**Constituent failure 4: A substrate's recording-failure lands whatever step it carries.** Where a substrate answers a code that commits nothing and carries the step that failed, as Audit Trail's [Record Action] answers recording-failure carrying step-2, step-3 or step-4, a rule of the composing action that lands that code at a call lands it whatever step it carries, the retention step's included, unless a rule of the composition lands that step otherwise. A specification that relies on this cites it by its label, `Execution Contract Constituent failure 4`, and does not restate it.

**Pipelines nest whole; they do not flatten.** A substrate action called in a composing action's Step 3 runs its own whole four-step pipeline inside the call, exactly as it would alone: one pipeline per call, each whole, at every depth. The composing action's Step 2 guards only its own preconditions; a substrate guard's failure surfaces during Step 3 as the call's typed failure, handled by the composing action's declared failure path, never reclassified as a Step 2 outcome.

**Atomicity layers; it does not flatten.** Each layer owns the atomicity of the writes it sequences. A substrate action that writes several records (Audit Trail's `record_action` commits an event append, an attestation and a retention record) discharges its own multi-write atomicity inside its own Step 3, and the composing layer treats the call as **one atomic call, modulo the substrate's declared partial-failure surface**, inheriting its recovery by reference and never re-deriving it (a composing action that opens a Durable Intent around its commit holds *modulo* the partials Durable Intent's *Cross-record consistency under partial failure* names, each of which its sweep closes). Where every write in the composing sequence, the substrate call's included, is a recoverable database write, one transactional boundary around the whole composing Step 3 may discharge an all-or-nothing claim (Actor Suspension's all-or-nothing multi-surface revocation). Where an irreversible write precedes further writes, rollback is unavailable by construction, and the composing page names the orphan state and its compensation in a *Cross-record consistency under partial failure* edge case (Immutable Ledger's `disclose_subset`). Two flattening reads are forbidden: claiming the composing action is atomic *because* the substrate's action is, and requiring rollback across a write the constituent's own page declares irreversible.

**Instance topology is declared; instance unity is the default.** Exactly one instance of each constituent reached through a substrate exists, the one the substrate carries, and the composing layer keeps no undeclared duplicate (an app's atoms are held the same way, Bond 9). Two consequences:

1. **Declared direct invocation of a substrate constituent is permitted.** A composing layer may call a substrate constituent's own declared action or query directly on the instance the substrate carries — Multi-Party Approval and Resolve a Person's Data Rights record their events by calling `AuditTrail.record_action` on the Audit Trail their substrate carries — when the capability is the constituent's own declared one (never an ambient "the substrate can…"), the instance is the substrate's, and the path is named in the Composes section. It holds at any depth, and for declared surfaces only, never records.
2. **Deliberate multi-instance topologies are declared as such.** Where one atom legitimately appears twice — a business-record Retention Window beside the audit-event Retention Window inside an Audit Trail substrate (Defensible Retention, Customer Onboarding) — the page declares both instances and their policies. Undeclared duplication is a conformance failure. A composition naming two substrates that share a constituent declares whether the instances coincide (Privileged Access Provisioning: one Audit Trail serving its own events and its Multi-Party Approval substrate's chain events).

**Transitive reads go through declared read surfaces.** A composing layer reads a substrate's state only through the substrate's declared read surface, or through a reached constituent's declared queries on the substrate's instance by the direct-invocation rule, as Immutable Ledger checks disclosed-subset membership by reading the substrate's Event Log, filtered by `action_ref`, through Audit Trail's read surface. A raw join against a substrate constituent's tables is the cross-atom join the section titled The atom interface contract forbids, one level up.

**Mechanism capability invocation is the named residual.** One call fits neither an action nor a query: a surface the composition introduces that consumes a constituent's *deployment-declared mechanism capability*, as Immutable Ledger's `verification_bundle` invokes the configured Tamper Evidence mechanism's inclusion-proof capability. It is permitted under the capability-provenance discipline (the section titled Capability provenance in [`pressure-testing.md`](../how/pressure-testing.md)): the capability is a named deployment obligation with an externally clearable check, the surface is specified at the composition, and the mechanism runs at a named step, never inside core logic. A recurring one signals an atom not yet extracted (Immutable Ledger names the forthcoming Subset Proof atom), so this is a bridge with a named exit, not a third interface.

---

### Boundary rules

These are where the app model holds, or quietly lets hidden machinery back in: coordination trying to move into the app's flow. The flow must not take it.

**Fan-out is a decomposition boundary, not a transition.** No atom makes a non-atomic fan-out. An action that delivers to N recipients is two jobs for two atoms: recording the intent (one write, atomic, one atom) and delivering to each recipient (N independent state machines, each retried on its own). One transition with N side effects leaves some delivered and some not, and no consistency domain. The decomposition: an intent atom records the trigger; the app creates one delivery per recipient from the intent; each delivery owns its own state, retry and failure.

**Parallel calls carry no rollback guarantee.** If A succeeds and B fails, A's write stands, and the app does not roll it back. Where A must be undone when B fails, that is not the flow's job: it is a new atom, a compensating state machine with its own states (Pending, Compensated, Unrecoverable), guards and invariants, which the app calls.

**Atoms may carry opaque references to records they do not own.** An Approval Step carries a subject reference for the thing awaiting approval; it does not own that thing's state machine. An atom's correctness never depends on the referenced record still existing. A dangling reference produces no invariant violation and no refusal of its own: the decision state machine answers a call carrying one exactly as it answers a call carrying a live one, since none of its guards consults the referenced record (Approval Step never confirms that a subject reference names a known subject, its Identity 12), and whether the subject still exists is the caller's to check. The lifecycle of the decision stays apart from the lifecycle of the thing decided about.

**App queries are best-effort projections over independent consistency domains.** A join across two atoms' queries is two sequential reads, and between them another writer may commit to either atom's records. That is correct where each atom owns its own consistency. A read that must reflect every write atomically is its own atom, a materialized projection with its own records and invariants, not a cache: a cache's consistency depends on invalidation, an atom's holds by invariant.

**The meta-rule.** Anything that needs coordination, consistency, fan-out or lifecycle guarantees is an atom or a bond, never the app's flow. An app is a system of invocation, not of control.

---

### Two kinds

The model has two kinds of runtime entity, and no third.

| Entity | Kind | Owns state? | Owns history? |
|---|---|---|---|
| **Atom** | Persistent state machine | Yes — its own records | Its own records' only |
| **App** | Stateless flow over atoms | No — the call stack only, save Shared Todo's one table (the section titled App state) | No |

An atom that holds no records is a recordless atom: it is still an atom, no third kind, and the app's glue calls it.

Event Log is an atom, not a third kind: its offer is the journal ([`bonds.md`](./bonds.md), the section titled Journal), and an app that must remember what happened reads an atom's journal, governed by that atom's invariants. A derived index (the section titled App state) is no kind either: a rebuildable projection that owns neither state nor history. Nor is a page's view state (the section titled UI projection contract): the render's own, it holds no record and no truth. Anything truth-bearing is an atom, save Shared Todo's registered clients (the section titled App state).

---

## UI projection contract

```
UI = render(Q(state))
```

The UI is a pure function of projected state. Q is the query surface — the named read queries that execute as direct effects and return typed result sets. `render` is a pure function from typed result sets to UI elements.

The rulebook of `render` is [Contact Layer](./atoms/contact-layer.idd), a recordless atom (the section titled Two kinds), beside this contract.

Rules:
- UI components have no direct database access. All data arrives through Q.
- UI components have no local state that is not derivable from Q, a page's view state aside. Hidden component state, any other, is a violation of the contract.
- A page's view state is the render's own, kept for the page the render shows and written to no record of an atom or an action of the app: the values a person entered in a form, until the render shows the success of a call of the form's action; whether a call from the page waits for its answer and whether a warned tap stands (Contact Layer Term busy, Term warned tap); the answer or the no answer the last call from the page met, and the message the render shows for it; the message the render shows for each other call that met no answer, and whether the page is unconfirmed (Dropped Connection Term unconfirmed, Term no answer message); and the timer of a call that waits for its answer, one for each call in flight, and an id the render mints for a form's sends and keeps with the form (Dropped Connection Composition note 2). Beside these stands a drawing choice a person made on a page, such as which section of the page the person opened last, which the render may keep for that person alone across loads of the page, in no record an atom of the app holds and none an action of the app reads or writes; where the render has lost it, the page is drawn as a first visit draws it. It holds no record, and no fact of one that Q answers.
- Subscriptions, reactive bindings, and implicit update triggers are not permitted. When state changes (after a successful Step 3), Q is re-invoked and render is called with the new result. The mechanism that re-invokes Q is explicit and named — it is not a framework lifecycle.
- A UI component that caches a result and displays stale state after a transition has violated the contract.
- Every word the UI shows a person is the plainest wording that keeps the meaning: the render words each answer from what the specification names and each refusal as the app's copy of Contact Layer words its message, and a specification other than Contact Layer carries no wording for people.
- Where a call is refused or fails, what the UI tells the person is worded by Contact Layer's rules (Contact Layer Message 2, Message 3, Message 7, Message 8), an answer that comes once the person has left the page the call was made from aside (Contact Layer Operation 41).

---

## The Database contract

Every specification keeps records, and every deployment keeps them in a database. What the database guarantees is the same for every specification, so it is written once, here, as Logic confinement 7 writes the clock's guarantees once: a specification that relies on one of these rules cites it by its label, `Execution Contract Database 2`, and does not restate it. The contract was derived from the specifications, not from a product: a rule-by-rule census of what the corpus obliges of the database, kept where every specification needed it and set aside where only some did. XTDB supplies all of it natively and is the default render target; a relational database is a valid target, with the parts it lacks supplied by generated code. The database's own clocks, valid time and transaction time, are the render's business; no specification names either.

**Database 1: One transaction per action.** Every write an admitted action makes, to any of the records its specification names, commits together or not at all. No reader ever sees some of an action's writes without the rest.

**Database 2: Guards read inside the transaction.** The state an action's guards decide on is read inside the transaction that writes the action's effects, so no write commits against a state its guards did not see. Two actions on one record are serialized: the later one reads what the earlier one committed, and a conflict is answered by reading again and deciding again, never by overwriting.

**Database 3: Committed means kept.** The database acknowledges a write only once it has committed, and a committed write survives a restart of the process and of the database. A write that did not commit leaves nothing any reader can see.

**Database 4: The database never edits.** No committed record changes or disappears except by an action a specification declares. The database runs no trigger, default, cascade, expiry or compaction that alters or removes a committed record; erasure and purge happen only as the specification that owns them says.

**Database 5: Every committed version stays readable.** A record's earlier versions remain readable after it changes, each as it stood at the commit that wrote it, so a reader can ask what a record was as of any past commit. An erasure or purge a specification declares removes every version of what it erases, not only the current one. A [shred](../how/glossary.md), which destroys the keys that decrypt a record's content, is not an erasure: it removes no version.

**Database 6: An atom's no-removal rules bind the atom's own actions.** An atom's rules that no record leaves the database, or that no field of a record changes, bind the atom's own actions. A purge or scrub another specification declares under Database 4 is answered by that specification's records, not by a check over the atom's records.

**Database 7: Every call goes to the same database instance.** The deployment routes every call of one instance of a specification to the same database instance, so every read answers over all the records the instance's calls wrote. A deployment that runs several instances of one specification gives each its own database instance.

**Database 8: A check of one state holds at every commit.** Where a conformance check tests a property of one state of the records, such as that no two records share a name or an id, or that a record carries a field, it holds at every commit, not at head alone: each commit's state is read from the committed versions Database 5 keeps readable, so a deployment that broke the property at one commit and repaired it later fails the check as one that breaks it now does. A specification that relies on this cites Database 8 by its label; it does not restate it.

### A family for every commit: Order

Which of two commits came first, and which of two writes wins, is the same for every specification, so it is written once, here, and holds for every specification as the Database rules do: a specification that relies on one of these rules cites it by its label, `Execution Contract Order 1`, and does not restate it. Until 2026-11-24 the family was one only some specifications cited, and a specification that did not cite it could not assume it (Scott, 2026-11-23 4:54 PM Central: order is not optional).

**Order 1: Commits have one order.** Every commit carries a position in a single order, one position for each commit and no two commits sharing one, that only ever increases and that every reader reads the same way, and no commit takes a position below one any reader has read, so two records' commits can always be compared.

**Order 2: The commit order decides; a clock reading is only a stamp.** Where two writes compete, for one record, one key or one place in a line, the write whose commit has the lower position in the order Order 1 gives every commit wins the record, the key or the place, and never by a clock reading; the later write is decided again on what the earlier committed (Database 2). A clock reading a write carries is a stamp: it says when the writer read its clock, and it decides nothing between two writes.

On a database with no native version history, Database 5 is rendered as generated append-only version tables; on a database with no native commit order, Order 1 is rendered as a position taken inside the commit and held, under one lock, until the commit ends (Database 1, Database 2). Neither is a second database.

### Offline time

A device that works offline writes while it cannot reach the instance, and its writes reach the database later, when it syncs. Its clock is one the deployment does not hold to its guarantees (Logic confinement 7), so what its readings may decide is written once, here.

**Offline 1: A device's offline time is a claim.** A device working offline may stamp its writes with its own clock, as a provisional claim. On sync each write takes its position in the commit order (Order 1), and the device's reading is kept only as the write's claimed time, checked as a specification checks an instant a caller supplies: a claimed time later than now plus the declared clock allowance (Logic confinement 18) is answered with the specification's own refusal of an instant in the future, and an earlier one is kept, since an offline write reaches the database late by nature. A device's clock never decides order (Order 2): the device sends its writes one at a time in the order it made them, and sends the next only after the answer to the one before, or to its retry (Error model 1). The atom stays pure: the claimed time reaches it as an injected input like any other (Logic confinement 3), and it reads no device clock.

### A family for every action: Read

What an action answers when a read of the database fails is the same for every specification, so it is written once, here, and holds for every specification as the Database rules do: a specification that relies on one of these rules cites it by its label, `Execution Contract Read 1`, and does not restate it. The section titled Step 1 failure is the pipeline's view of the same rules. An app's atoms answer their own failed reads by these rules, and an app maps that answer as it maps any rejection of an atom (the section titled Mapping an atom's answers).

**Read 1: A failed read answers state-unavailable.** Where a read an action makes of the database fails, the action answers `state-unavailable`, ahead of every refusal that read would have decided: every guard that runs after the read, which in an atom is every guard, since the read is Step 1. A specification whose domain answers a failed read otherwise states its own answer, and that answer stands in place of this one.

**Read 2: Guards decide only on an answered read.** An action's guards decide only on a read the database answered. A rule of a specification saying what an action answers or writes holds only for a call whose read answered, and a rule comparing calls compares only such calls; where a call's read fails, Read 1 answers it.

**Read 4: A rule saying what an action does holds only for a call the action admits.** An action admits a call that passes every precondition its specification states and whose database writes commit. A rule of a specification saying what an action does, or what it answers other than a refusal, holds only for a call the action admits, whatever the rule names as its subject: a refused call writes nothing and answers its refusal, and a call whose write fails answers storage-failure (the section titled Step 3 failure).

**Read 3: A state-unavailable answer writes nothing.** An action that answers `state-unavailable` writes nothing, and its answer says nothing about the records it could not read: whether a record exists, matches or stands in a state. The call may be retried.

**Read 5: A read answering many records answers them in one order.** Where a specification's read answers more than one record and names no order, it answers them by each record's creation instant, earliest first, then by id ascending (Logic confinement 10). A specification that names its own order keeps it.

**Read 6: A read answers the whole match.** A read answers every record its filter matches, and a specification sets no cap on it. A deployment may deliver the answer in pages, provided the pages together answer every record the read's filter matches at one commit, the same commit for every page, in Read 5's order, each as it stood at that commit (Database 5). Where an erasure or purge committed after that commit has removed a version a page not yet delivered would answer, or the read of any page fails, the read has failed (Read 1), and no page delivered before the failure is any part of the action's answer. A specification whose domain needs a cap states its own, and that cap stands in place of this rule.

**Read 7: A failed attempt a rule records is answered, not refused.** Where a specification obliges a record of a failed attempt of an action, the action lists that failure on its answers line and not on its refuses line, so the call is admitted and its record commits with it; a record a refusal is obliged to keep is erased, since a refused call writes nothing (Read 4). A failure whose call must write nothing stays a refusal, and the specification obliges no record of it: an atom's storage-failure at an app's call (Constituent failure 1), and a refusal that undoes a write the same call made earlier (Reserve from Pool's resource-unavailable, a place hold refused after the allocate took its slot, which moving to the answers line would commit with the allocate).

### A family for every action: Refusal

Which refusal an action answers when more than one applies to one call is the same question for every specification, so it is answered once, here, and holds for every specification as the Read rules do: a refuses line lists an action's refusals in the order they answer, and a specification that relies on the order cites it by its label, `Execution Contract Refusal 1`, and does not restate it.

**Refusal 1: The refusal listed first answers.** Where more than one refusal applies to one call of an action, the action answers the one listed first on its refuses line, and a rule obliging a refusal listed later holds only for a call to which no refusal listed before it applies. A refusal applies to a call where a rule of the action's specification obliges the action to answer it on that call, and not where a rule of the specification keeps the action from answering it there, which a rule does only where it names that refusal or the ground the refusal answers on, so a rule that bans refusing and names neither keeps the action from no refusal; that is how a specification states an order a fixed line cannot express, such as one refusal answering ahead of another for one input and after it for the rest. A failed read still answers state-unavailable ahead of every refusal the read would have decided (Read 1).

**Refusal 2: A blank id meets not-known unless a rule holds not-known off it.** Where no record carries a blank id, as no id the host allocates is blank (Input 2), a rule obliging not-known for an id that names no record reaches a call that leaves blank an input naming a record by its id or by any part of its key (GRACE-lang Term blank). Where the refuses line lists not-known ahead of the refusal its specification answers a blank input with (Input 1), not-known answers that call (Refusal 1). A specification whose blank id answers ahead of a not-known listed first holds not-known off it in one of two ways. Either its not-known rule reaches only an id that is not blank, or a rule names not-known and keeps the action from answering it on a blank id (Refusal 1). The call then answers the first refusal on the line that still applies: the blank-input refusal, unless one listed before it applies. Only a blank id, or a blank part of a key, is held off this way. An id over the cap or malformed answers invalid-request, the refusal Input 2 and Input 3 name, even where the refuses line lists not-known ahead of it, unless a rule of its specification names that id over the cap or malformed and states its own answer (Input 3); a blank id as a read's filter value is Query 5's. Which refusal a blank id answers stays its specification's (Input 1). A specification that relies on this cites Refusal 2 by its label and keeps the rule that holds not-known off, which is its declaration and not a restatement.

**Refusal 3: A key the key check finds missing answers not-known in its input refusals' place.** Where an app action refuses a write because the key check finds no record carrying a written key ([`bonds.md`](./bonds.md), Key 21 to 26), it answers `not-known` and commits nothing, and its refuses line lists that not-known among the refusals of its inputs: after the refusal a malformed input answers (Input 1) and before every refusal decided on the records the write would change. Where the line already lists not-known ahead of that place, for an id the action's own specification decides, not-known keeps that place for that id, and the key check's not-known answers only a call to which no refusal of a blank or malformed input applies: Refusal 2 does not carry it ahead of the refusal its specification answers a blank key with. A record the key names that does not stand is never answered `storage-failure`. A specification that relies on this cites Refusal 3 by its label and does not restate it.

### A family for every read: Query

What a read's query asks for is the same for every specification whose read takes one, so it is written once, here, and holds for every specification as the Read rules do: a specification that relies on one of these rules cites it by its label, `Execution Contract Query 1`, and does not restate it. A specification declares its read's filter axes, which of them carry a range, and what its read answers to a malformed query; these rules say what a filter carries and which records a query matches. A specification whose read asks otherwise states its own rule, which stands in place of these where the two differ, as Event Log's range carrying no upper end does.

**Query 1: A filter carries one value of its axis, or a range.** A filter on an axis its specification declares to carry a range carries a range, whose filter values are its start and its end, each a value of the axis; a filter on any other axis carries one value of the axis. A filter carrying anything else is malformed, a range missing its start or its end among them, and so is the query that carries it. A query that is not a selection of filters, a number or a list among them, is malformed and matches no record: it is not a query carrying no filter (Query 4).

**Query 2: A range holds both its ends.** A value lies inside a range where it does not precede the range's start and the range's end does not precede it, so a value at either end lies inside the range.

**Query 3: A record without the filtered value fails the filter.** A record matches a filter where the record's value on the filter's axis is the filter's value or, for a range, lies inside the range. A record carrying no value on the axis fails the filter: a pending approval step, which carries no decision instant, fails every range on decision instant.

**Query 4: Filters combine as all-of.** A record matches a query where it matches every filter the query carries, so a query carrying no filter matches every record.

**Query 5: A filter's value is held to the cap and is not blank.** A filter on an axis whose values are strings carries a value that is not blank and does not exceed the cap on that axis's length (Input 2), counted on the value as the filter carries it, once, and not again on the value as the seam leaves it (Input 2 counts a write input in both forms; a filter value over the cap in the second form only matches no record, and the read answers as it does for a value that matches none); a filter carrying a blank value, a blank id among them, or a value over the cap is malformed (Query 1), and so is the query that carries it, and the read answers it with the refusal its specification answers a malformed query with. A specification that relies on this cites Query 5 by its label; it does not restate it, and one that states its own answer for a filter value keeps it in place of this one.

### A family for every write: Input

What a write's input carries is the same for every specification whose writing action takes one, so it is written once, here, and holds for every specification as the Query rules do for a read's filter: a specification that relies on one of these rules cites it by its label, `Execution Contract Input 1`, and does not restate it. A specification declares each input's type — an instant, a whole count, a window length — and the refusal each writing action answers a malformed input with.

**Input 1: An input carries a value of its declared type.** An input a call of a writing action supplies carries a value of the type its specification declares for that input, as Query 1 holds a filter to its axis. A call whose input carries a value of another type is malformed, and the action answers the refusal its specification answers a malformed input with. An input the call leaves blank carries no value of another type: what a blank input answers or resolves to is its specification's, and a blank instant's is Logic confinement 12's.

**Input 2: A bound is a default cap.** Where a specification bounds an input, as the length of a string in Unicode code points, or bounds what a call can make a record hold, as the count of lines on a cart, it states the bound as a cap with a default value, and a deployment may override the default by declaring its own cap. A cap is never left unstated, and a deployment never has to supply one. A cap is counted on the value as the call carries it, before any canonicalization at the seam (Logic confinement 13), and again on the value as the seam leaves it, so a value over the cap in either count is over it whatever the other measures. A call that would exceed a cap is malformed (Input 1), and every action answers an input over a cap with invalid-request, the refusal the corpus's specifications give a malformed input (Input 1); a deployment MUST NOT declare a cap that a value a record of the specification already holds EXCEEDS, counted on the value as the record holds it (Logic confinement 13); a change to a cap after a start, a return to its default among them, does not take effect at a later start at which a value a record holds EXCEEDS the new cap, and the instance reads at that start the cap it held before that start, until a start that reads the records finds no value over the new cap (Logic confinement 17); that read and every action's write are serialized as Database 2 serializes two actions on one record, and a call whose guards read the cap before a start and whose write would commit after that start's read is decided again on that start's reading, so no override leaves an existing record unaddressable or unreachable by the actions that name it; the cap the instance holds in that case is the cap it read at that start, which no record carries, so a check of it is an external check read from the instance, as Conformance 9 reads a deployment's wiring from its declaration, and never a conformance check over the records; a deployment MUST NOT declare, and a specification MUST NOT state as the default, a cap of zero on the length of a string, which refuses every string a caller supplies; the host allocates an id that is not blank and does not exceed the cap of every input of the specification that names a record by the record's id, counted on the id as the host allocates it, since an action or a read that names a record by its id refuses one outside either end (Query 5) and an id outside either end leaves its record unaddressable; where no id within those bounds remains that Logic confinement 16 lets the host supply, the entropy read at Step 3 fails and the call answers `storage-failure`, writing nothing (Read 4); no specification owes a restatement of the measure, of the refusal, of these floors or of the allocated id's bounds, and one that states its own answer for an input keeps it in place of this one.

**Input 6: A changed limit applies from then on.** Every bound, cap or value constraint a specification or a deployment declares judges a write as the limit stands at the call (for a setting, as the instance read it at its last start, Logic confinement 17), and no record is judged again when the limit changes: a record admitted under a limit stands as recorded. A deployment MUST NOT withdraw a declared limit while a record admitted under it stands; it may change the limit, or close it to new records, and a call that would admit a new record under a closed limit is malformed (Input 1). An action that corrects or amends a record is a write and is judged the same way, against the limit as it stands at the call, or, under a limit closed to new records, against the limit as it last stood. For a cap, Input 2's own floors on a changed cap hold beside this rule. Moving records already made onto a changed limit is a migration, which this contract does not state. A specification that relies on this cites Input 6 by its label; it does not restate it.

**Input 3: An input with no declared type is a string.** Where a specification declares no type for an input a call of its writing action supplies, and no rule or declaration of the specification, and no rule of this contract the specification cites (Logic confinement 23 among them), makes the input an operand (GRACE-lang Term operand), compares it with EXCEEDS, DOES NOT EXCEED, PRECEDES or DOES NOT PRECEDE, or declares it opaque content of any value, the input carries a string, and a call whose input carries anything else is malformed (Input 1). An action answers a malformed input, by its declared type or by this rule, with invalid-request, the refusal Input 2 names, unless the specification states its own answer for that input, which stands in place of this one, as a terminal transition answering not-known for a malformed id does. An instant a call supplies, which a rule compares with PRECEDES or DOES NOT PRECEDE and so this rule does not default, is held to the type instant (Input 1): a value that is not an instant is malformed and is answered with invalid-request, the refusal Input 2 names, unless the specification states its own answer for that instant, and no specification owes a rule restating it. An input this rule neither defaults nor types above owes its type to its specification, as Input 1 says. A specification that relies on this cites Input 3 by its label; it does not restate it.

**Input 4: An admitted call records the inputs its record keeps.** Where a call of a writing action supplies an input its signature does not mark optional, and the specification ties that input to a field a rule makes the action's record carry, the input and the field sharing a name or a term saying the record keeps the input as that field, an action that admits the call sets the field to the input's value as the call carries it, a reference in the canonical form Logic confinement 13 gives it, unless a rule of the specification sets the field otherwise. An input the signature marks optional is set the same way where the call carries it not blank, and where the call leaves it blank (GRACE-lang Term blank) the action sets no value on the field, unless a rule of the specification sets the field otherwise. A specification that relies on this cites Input 4 by its label; it does not restate it.

**Input 5: A string input a specification says nothing more of is held as the call carries it.** Where a call of a writing action supplies a string input, and the specification states nothing of how that input is held, the action holds the input as the call carries it (Input 4): the action neither takes white space off either end of the input nor puts the input in a normal form. The input's cap (Input 2) counts Unicode code points, and two values of the input compare code point for code point. A blank input is still blank (GRACE-lang Term blank), and a reference is still canonicalized at the seam (Logic confinement 13). A specification that holds an input otherwise states so for that input, and the statement stands in place of this rule for that input, as Task's description is normalized before any comparison and Profile's email is held as the normalized email. A specification that relies on this cites Input 5 by its label; it does not restate it.

**Input 7: Every value fits the limit of the place it is stored.** A value an action stores in a record does not exceed the cap of the place that stores it (Input 2), whichever part of the deployment supplies it: a caller, the host, an app's flow, or a bond, which carries an id from the atom that offers its key to every atom whose need the offer serves ([`bonds.md`](./bonds.md), Bond 8). So the cap the offering atom holds the key to (Input 2), which bounds an id it lets the host allocate, does not exceed the cap each atom needing the key holds it to, each cap as it stands, a default or a deployment's override. A deployment MUST NOT declare a cap that a value stored in its place EXCEEDS, and MUST NOT declare a cap on the offering atom's key above the cap an atom needing the key holds it to. The build checks the defaults from the declared caps and the bond lines, one check in place of one rule for each value: for each key bond an app's atoms form, `check.py` compares the cap the offering atom holds the key to with the cap the needing atom holds it to, each at the default its pattern states, and a needing atom's cap below the offering atom's is its finding `L-value-fits`. The caps a deployment declares are an external check, read from the deployment's own declaration, as Conformance 9 reads a deployment's wiring. A specification that relies on this cites Input 7 by its label; it does not restate it for a value the check reaches.

### A family for every write: Undo

Which writes cannot be undone, what a caller is told before one runs, and what a specification says of the rest is the same for every specification, so it is written once, here, and holds for every specification as the Input rules do: a specification that relies on one of these rules cites it by its label, `Execution Contract Undo 1`, and does not restate it.

**Undo 1: An action that erases or discloses is irreversible.** An action is irreversible where it erases, purges or shreds a record or a value, or hands a value to a party outside the deployment, unless a named action of the specification ends what the handed value opens, as an action that revokes a mailed one-use link does.

**Undo 2: A pattern names its irreversible actions.** A specification names each irreversible action it declares, in that action's own rules.

**Undo 3: An irreversible action runs on a confirmed warning.** Where a business caller starts an irreversible action, the surface that takes the call warns the caller, naming what cannot be undone, and passes the call only on the caller's confirmation of that warning. A scheduled leg has no caller to warn (Scheduled leg 1) and its starter needs none.

Undo 3 binds the surface, so no action gains an input and no pattern's signature changes.

**Undo 4: A pattern says how each write is undone.** For each writing action Undo 1 does not make irreversible, a specification says in one sentence what undoes it: the action that reverses it, or the record that offsets it, or the rule that keeps the record or makes the state final, so that no undo is owed. A specification whose writing actions share one answer says it once. No specification gains an action to meet this rule.

### A family for every pattern: Standard

Where the library relies on a published standard, the standard says it, and it is named once, here, with its link (Scott, 2026-12-22 8:33 AM Central: anything a published standard already says is named, not repeated). A specification that relies on one of these rules cites it by its label, `Execution Contract Standard 2`, and does not restate the standard.

**Standard 1: A pattern writes a rule only where it differs from the standard.** A specification that relies on a standard this family names writes a rule of its own only where it differs from the standard, as a stricter or a looser bound does, and says so in that rule; what the standard says it names by the rule of this family, never by restating it. A standard only one pattern relies on, as the calendar standard Recurrence follows, is named in that pattern's own Standards references ([`spec-format.md`](../how/spec-format.md)).

**Standard 2: A bearer token is drawn as OAuth 2.0 draws a token no person types.** A bearer token the host draws at the seam (Logic confinement 21), as a link token, a key token, an invitation's token material, a session token and a capability token are, and which no person types, is drawn from a cryptographically secure random source so that the chance of guessing it is no more than one in 2 to the 128th, at least 128 bits of entropy, as [RFC 6749 (Request for Comments 6749, The OAuth 2.0 Authorization Framework, OAuth being Open Authorization), section 10.10](https://www.rfc-editor.org/rfc/rfc6749#section-10.10) obliges of a token not meant for a person to handle. A code a person types or reads out, as a gift card's code, is outside that section, and its specification states its own floor (Standard 1).

**Standard 3: A password is held to NIST SP 800-63B-4.** A password a specification takes is held to the minimum length of [NIST SP 800-63B-4 (the US National Institute of Standards and Technology's Special Publication 800-63B, authentication and authenticator management, revision 4), section 3.1.1.2](https://pages.nist.gov/800-63-4/sp800-63b.html): at least 15 Unicode code points where the password is the only factor, that is, where the specification takes no other factor of the same sign-in beside it, each code point counted as one character. This rule holds a password to that minimum alone: no other obligation of that section binds a specification or a deployment by it. A specification MAY state a longer floor for such a password, a stricter bound (Standard 1), and MUST NOT state a shorter one. A password that carries fewer code points is malformed (Input 1), and the action answers it with invalid-request, the refusal Input 2 names, unless the specification states its own answer for that password, which stands in place of this one. A deployment MUST NOT declare, and a specification MUST NOT state as the default, a cap on the length of a password that is the only factor below 15 Unicode code points, which refuses every password the floor admits, as a cap of zero refuses every string (Input 2).

**Standard 4: A provider's sign-in is checked by the provider's standard.** Where a person signs in by a provider, the host checks the provider's answer at the seam (Logic confinement 8) by the standard the provider answers by, whatever form its answer takes: an ID token by [OpenID Connect Core 1.0, section 3.1.3.7](https://openid.net/specs/openid-connect-core-1_0.html#IDTokenValidation), as Google's is; an authorization code by the authorization code grant of [RFC 6749, section 4.1](https://www.rfc-editor.org/rfc/rfc6749#section-4.1), as GitHub's is; an answer of any other form by the standard its provider answers by for that form.

**Standard 5: An assistant signs in by the Model Context Protocol's authorization specification.** An assistant's connector MUST sign the assistant in by [the Model Context Protocol's authorization specification](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization), which rests on [OAuth 2.1](https://datatracker.ietf.org/doc/draft-ietf-oauth-v2-1/) (an Internet Engineering Task Force draft), and MUST be built with the authorization module of the Model Context Protocol's software development kit, as Shared Todo's connector is (Shared Todo App permission 106); that the connector is so built is an external check, read from the deployment's own declaration, as Conformance 9 reads a deployment's wiring.

---


## Data layer contract

The schema is derived from the SM definition. Specifically:
- One table per atom (or per distinct record type where an atom's spec names several). An app's derived index (the section titled App state) may compile to a table, but a rebuildable one — droppable and regenerated from its atoms' records by its named rebuild procedure, never migrated as truth. A table an app carries that *cannot* be regenerated that way is the schema-level symptom of a not-yet-extracted atom (Idempotent Reservation's `token_results` is the worked case — *extraction-pending* per the section titled App state), save Shared Todo's registered clients, the one app table that section allows, migrated as truth.
- One column per field named in the atom's State section.
- One enum (or constrained varchar) per S for the status column.
- Timestamp columns are nullable where the atom's spec says the field is absent until a specific transition.
- No column exists in the schema that does not correspond to a field named in the atom's spec.

**Permitted tooling.** Explicit parameterized SQL; a query builder that compiles to visible, predictable SQL (Drizzle in query-builder mode). Schema declarations (table and column definitions). Explicit migration scripts.

**Not permitted.** ORM relations that trigger implicit joins or lazy loading. Active Record patterns that embed guard or projection logic in model objects. Any tool that generates SQL at runtime through reflection, magic method dispatch, or relationship traversal.

The `next_sequence_number` counter in Event Log requires atomic increment-and-append semantics — the counter increment and the event record write are a single Step 3 operation committed atomically. This is not two writes; it is a database operation that atomically increments the counter and inserts the row in one transaction.

That atomicity, and the total order it protects (Event Log Invariant 3; the operational clause *"appends never fail for ordering or contention reasons — the underlying implementation must serialize them"*), is a **runtime serialization guarantee**, not portable code. The contract names the obligation; each target supplies the mechanism. Observed across four reference renders of the same Event Log spec: SQLite's single-writer lock (the storage engine provides it for free), PostgreSQL's `pg_advisory_xact_lock` held for the transaction body, a Go process's `sync.Mutex`, and MongoDB's replica-set transaction with the unique chain-position index as fork guard and optimistic retry absorbing the conflict. One invariant, four mechanisms — a worked instance of the general rule that the runtime owns serialization while the spec owns the invariant. The mechanism is the non-portable seam; the clause it satisfies is canonical. Database 2 and Order 1 are the general form of that clause. (Renders: `demos/clinical-trial-portal`, `-next`, `-go`, `-mongo`; findings logged in `discoveries.md`, 2026-06-06 and 2026-06-07.)

---

## Error model

Three failure classes, and one answer that never arrives. No others.

**Guard failure.** G returns `typed_failure(reason)` in Step 2. The reason is one of the reasons named on the action's refuses line in the atom's Operations; where more than one applies, it is the one Refusal 1 picks. The database is unchanged. The caller receives the typed rejection. Guard failures are the normal operational outcome of preconditions not being met — they are not error conditions and must not be logged as errors. Every named rejection reason must be reachable by a conforming caller in a well-specified scenario.

**Effect failure.** The database read fails (Step 1), the database write fails (Step 3), or the seam's mechanism supplies no result. These are infrastructure failures.
- Step 1, or a seam mechanism that supplies no result: the caller receives `state-unavailable`. No guard ran. No transition fired. Retry is safe. A specification that states its own answer for a seam mechanism that supplies no result keeps it: the host injects the result as unavailable, and the specification's rules answer it.
- Step 3: the caller receives `storage-failure`. The guard passed. The database write failed. The state is unchanged. Retry may be safe depending on the atom — but the caller must not assume the transition did not fire. Where partial execution is security-critical (Permissions `revoke`), the atom's spec says so explicitly.

**Invariant violation.** An illegal state is produced that violates a member of I. This condition has three causes: a compiler bug (T was generated incorrectly), a spec violation (T was implemented in deviation from the spec), or a serialization failure (two concurrent transitions both passed their guards against the same `state_t` before either write committed). None of these is a recoverable caller error. The implementation must surface this as a fatal condition for investigation, not as a typed rejection the caller handles.

**Error model 1: A lost answer is none of the three.** An action's answer can fail to reach its caller: the transport loses it, or the database never answers the action's write and the action, unable to tell whether the write committed, has no answer to give. The caller then cannot tell whether the call landed, and what it holds is no refusal, no `state-unavailable` and no `storage-failure`. A retry is a second call, which the action admits or refuses on the records as the retry finds them (Read 4): where the first call landed, the retry meets what that call left, a refusal the landing causes or, where the action admits the call again, a second effect beside the first. What the caller does next is the app's, unless the specification states it, as one does that names the record its caller reads before retrying. A specification that relies on this rule cites it by its label, `Execution Contract Error model 1`, and does not restate it.

---

## Testing model

Testing in Grace Commons is not a separate layer. It is a second view over the same state machine semantics — state machine replays with assertions over projection functions, compiled from the spec rather than authored independently. The Examples section of every atom is already a test specification; the Regulated adversarial scenarios are already acceptance tests; the refuses lines and the rules that answer them are already guard test specifications. The compiler emits the test suite; there is no test authoring step.

**The core rule.** Every test is a declared traversal of the state machine graph. Not unit tests, integration tests, or mocks as separate concepts — just state transitions and assertions over projections. Same pipeline. Different inputs.

---

### Test types

**Guard test.** Exercises G directly — no database, no pipeline, no IO. Inputs: a known `state_t`, event parameters, and a fixed `clock_t`. Execution: call `G(state_t, event, params, clock_t)` as a pure function. Temporal guards (future-timestamp bounds, ordering checks against stored timestamps) are exercised by varying the fixed `clock_t`; the test stays deterministic because the clock is an input, not a read. Assertion: result is the expected `pass` or `typed_failure(reason)`. One guard test per reason named on a refuses line in the atom's Operations, plus one for the pass case per transition. These are the fastest tests in the suite and the ones that cover the entire guard logic surface in isolation.

**Transition test.** Runs the full four-step pipeline against a real database seeded to a known state. Inputs: seed data in the database (derived from the atom's Examples section) + event + params. Execution: full pipeline (Read → Guard → Transition+Write → Project). Assertions: (a) R returns the expected output; (b) Q returns results consistent with the new state; (c) single-state invariants hold over `state_{t+1}`. One transition test per named transition in the atom's State section, covering both the happy path and each guard-failure path.

**Sequence test.** Runs multiple pipeline steps in sequence from a known starting state. Inputs: starting state in the database + ordered event sequence. Execution: N pipeline runs, one per event. Assertions: (a) intermediate states match expected; (b) final state matches expected; (c) sequence-safety invariants hold over the full history. Compiles from the atom's Examples (walkthrough scenarios) and from the sequence-safety invariant class. The rejection-path example in Task (eleven events, four rejection reasons, one sequence) is a sequence test.

**App test.** Runs an app action — its flow over the app's atoms — against every atom's records seeded to a known joint state. Assertions: (a) every atom's records are in the expected state after the action; (b) the app's invariants hold over the joint record set. Compiles from the app's actions and flow, and from a composition's action wiring and composition-level invariants. One app test per named app action, plus tests for cascades (the on end calls a delete sets off, a storage-failure that aborts the action).

**Acceptance test (regulated atoms only).** Seeds the record set to a state matching a regulated adversarial scenario, runs the Generation acceptance checks as read queries, and asserts the expected results. Compiles from the Generation acceptance section (the check queries) and the Regulated adversarial scenarios (the seed data and expected outcomes). These tests are the machine-executable form of "what an external auditor can verify from the records alone."

---

### The seeding rule — not mocking

Tests that need a database do not use mocks. They use a real in-memory database (or a test transaction rolled back after each test) seeded with concrete data derived from the atom's Examples section. The distinction matters: mocks replace a dependency with a fake implementation and introduce divergence between what the test exercises and what production executes. Seeding populates the real implementation — the same database, the same SQL, the same schema — with known state before the test runs. If a transition test passes against a seeded in-memory database, it will pass against a production database given identical initial state. This is the determinism guarantee; mocking destroys it.

The seed data is not authored separately. It is derived from the atom's Examples section — the concrete values the spec already provides. Task's rejection-path example seeds: one unit in Pending with description "buy milk." The test sequence follows the example exactly. If the spec changes the example, the seed data changes with it; there is no diverging test fixture to maintain.

---

### Spec section to test type mapping

| Spec section | Test type compiled |
|---|---|
| Operations (each reason on a refuses line) | Guard test — one per named reason, plus pass case |
| Operations (each rule that records or changes a unit, happy path) | Transition test — one per named transition |
| Invariants (single-state class) | Post-write assertions within each Transition test |
| Invariants (sequence-safety class) | Sequence tests targeting each invariant's boundary conditions |
| Examples (happy-path scenarios) | Seed data + expected outcomes for Transition and Sequence tests |
| Examples (rejection-path scenarios) | Seed data + expected guard-failure outcomes |
| Action wiring (each action) | App test — one per named app action |
| Composition-level invariants | Post-flow assertions within each App test |
| Generation acceptance (regulated) | Acceptance test check queries |
| Regulated adversarial scenarios | Acceptance test seed data + expected query results |

Every row in the table is a compilation rule. No test is authored that does not correspond to a row. No spec section exists that does not compile to at least one test type. The test suite is a complete projection of the spec — and if the spec is complete (all three pressure-testing passes clean), the test suite is complete by construction.

---

### What this removes

There is no separate testing infrastructure. There is no mocking framework. There is no test-doubles ontology. There is no CI configuration that encodes test semantics not present in the spec. The test runner executes the same pipeline the production runtime executes. The only difference between a test run and a production run is the database — in-memory and seeded vs. durable and production.

There is also no divergence path. A test cannot encode behavior the spec does not declare, because the test is compiled from the spec. A spec change propagates to the test suite at compile time, not at the next test-authoring session. The spec is the single source of truth for both production behavior and test expectations.

---

## Conformance

A runtime implementation of a Grace Commons atom is conforming when all of the following hold:

- **Conformance 1:** Every transition executes the four-step pipeline in order (Read → Guard → Transition+Write → Project) with no additional steps and no reordering.
- **Conformance 2:** `clock_t` is read as a direct effect at the top of Step 2 and injected into both G and T as a parameter; `id_t` is read as a direct effect at Step 3 and injected into T. Neither G nor T calls the clock or entropy source internally.
- **Conformance 3:** No persistent state mutation occurs outside Step 3's `database.write`.
- **Conformance 4:** Every rejection reason named on a refuses line in the atom's Operations is reachable and typed. No rejection reason exists that is not named in the spec or in this contract.
- **Conformance 5:** Every named invariant in I holds over the record set after any valid sequence of transitions, including sequences interleaved by other conforming callers under the implementation's serialization guarantees.
- **Conformance 6:** Q returns results consistent with the record set produced by the state machine's transition history. A query that disagrees with the durable record set is a conformance failure.
- **Conformance 7:** For regulated atoms: the Generation acceptance checks pass against the record set produced by any conforming run.

**Conformance 8:** An app is conforming when all of its atoms — and, for a composition, its substrate compositions, recursively (the section titled Substrate composition invocation) — are conforming and the app's invariants hold over the joint record set its flow produces. An app inherits an atom's guarantees by this condition, and a composing layer a substrate's, and neither restates them nor re-verifies them.

**Conformance 9:** Which apps a deployment wired in, a composing pattern among them, is an external check, read from the deployment's own declaration, and never a conformance check over the records, since no record carries the wiring. Every deployment declares which apps it wired in, a composing pattern among them, for every specification it runs, declaring none where it wired none; a specification that relies on the declaration cites Conformance 9 by its label and does not restate it.

**Conformance 10:** Every render states its target and keeps its corners, in two files of the render's own folder. TARGET.md states, under three headings, the render's output stack, its UX, and the existing systems it sits beside. A render laid out with SpecDD keeps the target in its root spec in place of TARGET.md: the `.sdd` file named after the render's folder, at that folder's root, its Platform line the output stack, which every spec below it inherits, and its Must entries the UX and the existing systems, each beside its source (the to-do render's `demos/todo/todo.sdd` is the first). CORNERS.md holds the builder's preferences, where the section titled *Implementation-discovered findings* in [`pressure-testing.md`](../how/pressure-testing.md) sends them, each with the reading the render took. Both are the render's and not the app's page, since one app may have several renders (the clinical trial portal has five). The shape is stated here once, and each render fills it; no template is copied into an app. A render built before this rule gains its TARGET.md when it is rendered again, and none is swept. A stack this page names is an example and binds no render, and a CORNERS line moves into this contract only once every render needs it.

Any runtime that satisfies Conformance 1 through 7 against the Grace Commons atom specs is conforming, regardless of language, database, or UI technology.

### What a render assumes of its language

A pattern may be rendered in any language, and conformance (above) does not depend on the choice. The contract does assume three things of the language, and strongly advises one that enforces them rather than one where they hold by discipline alone: static types, a functional core and explicit effects. Static types means every input, output and record is typed, as the signatures of the [atom compilation rules](#atom-compilation-rules) already are. A functional core means the [Pure Function](#pure-function-pf) as written above: no IO, no mutation, the same input giving the same output, with values not changed in place. Explicit effects means every [Direct Effect](#direct-effect-de) is visible at its call, never hidden inside a pure function. The default path is generated through [Hydra](https://github.com/CategoricalData/hydra), whose targets (TypeScript today) meet all three.

---

---

*The Execution Contract is a methodology document. It is subject to the same three-pass review as any Grace Commons pattern: structural completeness (all nine MUSE nodes have a corresponding contract clause), conceptual independence (no primitive absorbs another primitive's responsibility), and adversarial scrutiny (no hidden runtime behavior exists that the contract does not name). The contract itself is pressure-testable. If a conforming implementation exhibits behavior this document does not predict, that is a Pass 3 finding against the contract.*
