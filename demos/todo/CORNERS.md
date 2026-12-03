# CORNERS — Shared to-do list, the first SpecDD render

The render's corners (Execution Contract Conformance 10). A **finding** names a contradiction or a gap inside the patterns and goes to the review channel; a **preference** is a choice where the patterns leave room, with the reading the render took (the section titled *Implementation-discovered findings* in `how/pressure-testing.md`). A **stand-in** is a ready-made piece that keeps an atom's rules, or does a layer's job, one line each (assets/design/stack.md, *Stand-ins*):

    stand-in: <atom>, <atom> ← <piece> <version> · passes N of M atom tests · replace when: <condition>

An **AI-built** piece is code built under its `.sdd` contract where its form has no lowering yet (the build is by form, Scott 2026-11-28), one line each:

    ai-built: <file> · form: <the form that would replace it> · replace when: its lowering exists

The render has not run, so no finding or preference yet; they come with the build (release 0.3). The AI-built lines below are Task's, the first atom the build lowers (unit `build: Task lowers by form`, step 5): the shared runtime pieces, written once for the target, one line each, printed by tools/grace/emit_demo.py. One stand-in line is the contract layer's (Scott, 2026-11-28 12:59 PM Central: "SDD should be marked for 'maybe replace' now that we see how light it is"). The generator's line is Hydra's, with the upstream head the build was checked on (unit `tooling: Hydra at upstream head in a copy, Task built again`, 2026-11-30). The store's lines are the first database unit's (unit `build: the store contract, two stores and the runner, Task on XTDB`, 2026-11-30): the store contract, both stores, the runner and their tests, each AI-built once for every atom; Task's table and read plans are generated (tools/grace/lower_store.py) and carry no line.

---

## Findings

## Preferences

## Stand-ins

    stand-in: the contract layer ← SpecDD 1.6 (the .sdd format, its spec types, specdd lint) · replace when: a contract form of our own says the same and our gate checks every line
    stand-in: the mail transport (the app's App answer 6; Notification's Non-goal 5, Non-goal 6 and Composition note 4) ← a mail-sending library, named when the build picks it · passes none yet, not built · replace when: a pattern sends mail and records each notification's outcome by Deliver, Fail or Expire
    stand-in: the Google check (the app's App permission 15; the check function of Credential's type `google`) ← Google's own library for checking a signed sign-in answer, named when the build picks it · passes none yet, not built · replace when: a pattern of our own checks a signed answer from an identity provider
    stand-in: the database (Execution Contract Database 1 to 8, Order 1 and 2, Read 1 to 7) ← XTDB 2.2.1, the standalone image (ghcr.io/xtdb/xtdb, digest 9d16fd47), one node with its log and storage on local disk · passes 102 of 102 atom tests (Task) and 21 of 21 store tests · replace when: the app needs more than one machine, then XTDB's shared log and object storage
    stand-in: the database's wire driver ← postgres (npm) 4.1.1 over XTDB's Postgres wire port · passes 102 of 102 atom tests (Task) · replace when: a driver of our own speaks the store contract, or XTDB's own client does
    stand-in: Task's journal need (Operation 48, Operation 53) ← a journal table the store keeps (`tasks_journal`), each record appended in the action's own commit · passes 102 of 102 atom tests (Task) · replace when: Event Log is wired to the store and its offer takes the append
    stand-in: the generator (Hydra modules to TypeScript) ← Hydra at upstream main 1ad7c1b (2026-11-28), its kernel and TypeScript coder generated from its own dist/json; npm 0.18.1 prints Task byte for byte the same · passes 102 of 102 atom tests (Task) · replace when: a later head builds every atom with its tests passing, which moves the pin
    stand-in: the page's partial update (a piece of the page asked for and swapped in its place, no whole page loaded again) ← fixi.js 0.9.4 (3,473 bytes, no build step) · passes 11 of 11 screen tests and the browser drive of the trial · replace when: the browser does a partial swap from HTML attributes alone, or a piece of our own lowered from Contact Layer does it
    stand-in: the redrawn piece's morph (screen.sdd: a row's change, and a confirm's opening and closing, keep the person's place: focus, words typed and not yet sent, a confirm that is open) ← paxi 0.0.1 (@bigskysoftware/paxi-js, paxi.js, 1,528 bytes, the fixi project's own, unedited), with the confirm the server's state, rendered open only where the request names it, so paxi's attribute sync keeps it (Scott, 2026-12-02 9:22 and 9:23 AM Central, the polarity reversed); idiomorph 0.8.0 with a callback keeping what the browser set (7286bea0) is removed, and screen/morph.js with it · passes 5 of 5 browser tests of the screen (morph.test.tsx) and 15 of 15 screen tests · replace when: the browser morphs a piece from HTML alone, or a piece of our own lowered from Contact Layer does it
    stand-in: the printer to Rocq (the proof trial, 45 of Task's 55 code-bearing rules by four forms, and Complete's write: demos/todo/task/proof/; 15 of List's 16 by the same forms and shared proofs: demos/todo/list/proof/) ← Hydra's Coq coder at upstream main 1ad7c1b with a patch not yet in Hydra (demos/todo/task/proof/hydra-coq.patch), the printed files unedited; the statements generated (the four *_statements.v, tools/grace/rocq_statements.py); Read's rules not proved, its printed function being Hydra's hydra_fix, from which Rocq proves False, the proofs resting on three statements (equality.v: equality on strings, the order of whole numbers; task_equality.v: equality on task states) and on Hydra's Coq library, trusted · proved in Rocq 9.3.0, every Print Assumptions naming only hydra_eq, hydra_compare and those three; tools/grace/rocq-check.sh prints and checks them again · replace when: Hydra's coder takes the patch and the pin moves past it

## AI-built

    ai-built: runtime/runtime.ts rt.isBlank (GRACE-lang Term blank) · form: a lowering of GRACE-lang's Term blank (White_Space code points) to a predicate · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.isMalformed (Execution Contract Input 1) · form: a lowering of Input 1's well-formed text to a predicate · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.normalize (Term description; Description 1, 2, 3, 8 (the description policy)) · form: a lowering of the description policy: trim by Term blank, then normal form C (Term normal form C, Unicode 16.0) · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.descriptionCap (Term description cap; Capability requirement 5) · form: a bound read from the deployment's declarations · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.stringCap (List: Term string cap; Capability requirement 3) · form: a bound read from the deployment's declarations · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.defaultWindow (Term default window) · form: a duration constant lowered from the Term's text · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.isMalformedWindow (Term window) · form: a lowering of Term window's malformed clause (not blank and not a duration, or below zero) · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.instantKey (Execution Contract Logic confinement 10; PRECEDES) · form: the runtime layer's instant type and its order · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.instantMinus (Term window start (now - the window)) · form: the runtime layer's declared instant arithmetic · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.payloadCap (Event Log: Term payload cap; Operation 5) · form: a bound read from the deployment's declarations · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.isMalformedSuppliedStream (Event Log: Term supplied stream; Operation 25) · form: a lowering of Term supplied stream's malformed clause (none, empty, or not bytes) to a predicate · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.isOmittedBytes (Shared vocabulary: Term omitted, of bytes; Event Log Operation 22) · form: a lowering of Term omitted to the target's absent value · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.isMalformedBytes (Shared vocabulary: Term malformed, of bytes; Event Log Operation 22) · form: a lowering of the binary type's well-formedness (integers 0 to 255) to a predicate · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.isMalformedInt (Ordering: Term place (a whole number); Operation 4; Execution Contract Input 1) · form: a lowering of the whole-number type's well-formedness to a predicate · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.byteLength (Event Log: Term payload cap (a count of bytes); Operation 5) · form: the binary type's length in the runtime layer · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.isMalformedQuery (Event Log: Term query's malformed clause; Operation 15) · form: a lowering of Term query: a record type of its ranges and a predicate over them · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.queryMatches (Event Log: Term query; Invariant 5.1; Execution Contract Query 2) · form: a lowering of Term query's ranges to a predicate on the event, both ends inside · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.instantPlusSeconds (Session: Term expiry deadline (issued_at + session_duration); Operation 10) · form: the runtime layer's declared instant arithmetic, an instant plus whole seconds · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.isBlankInt (Session: GRACE-lang Term blank, of a whole number; Operation 6, 8, 55) · form: a lowering of Term blank to the whole-number type's absent value · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.filterMatches (Session: Term filter; Operation 37, 53, 61) · form: a lowering of Term filter's cases to a record type and a predicate on the session · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.defaultSessionDuration (Session: Term default session duration; Capability requirement 2) · form: a bound read from the deployment's declarations, at the page's default (12 hours) · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.tokenEntropy (Session: Term token entropy) · form: a bound read from the deployment's declarations · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.zeroDuration (Session: Term zero duration) · form: a constant lowered from the Term's text (no length) · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.maximumLength (Session: Term bounds, maximum length; String 6) · form: a bound read from the deployment's declarations · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.trim (Profile: Term trimmed user name (GRACE-lang Term blank); Operation 3, 7, 8, 11, 12, 13, 23) · form: a string primitive in Hydra's library taking off GRACE-lang Term blank's White_Space · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.normalizeEmail (Profile: Term normalized email; Profile 1; Operation 2, 5, 18, 19) · form: a lowering of the Term's two steps (trim, A to Z lowered) to Hydra's string primitives · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.inValidEmails (Profile: Term valid emails; Operation 2) · form: a matcher generated from the HTML Living Standard's valid email address grammar · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.emailCap (Profile: Term email cap; Operation 2) · form: a bound read from the deployment's declarations, at the page's default (254 code points) · replace when: its lowering exists
    ai-built: runtime/runtime.ts rt.userNameCap (Profile: Term user name cap; Operation 3) · form: a bound read from the deployment's declarations, at the page's default (64 code points) · replace when: its lowering exists
    ai-built: store/store.ts (the store contract: Database 1 to 8, Order 1 and 2, Read 1 to 7) · form: the contract's own types, lowered from the Execution Contract's Database, Order and Read families · replace when: its lowering exists
    ai-built: store/memory.ts (the memory store) · form: none: a test stand-in, kept to the same store tests · replace when: the rule tests run on XTDB as fast
    ai-built: store/xtdb.ts, store/xtdb.sh, store/proof/ (the XTDB store and its proofs) · form: a lowering of the store contract to XTDB's SQL · replace when: its lowering exists
    ai-built: store/runner.ts (read, decide, commit; the design's Rules of the runner) · form: the pipeline's four steps, lowered once for every atom · replace when: its lowering exists
    ai-built: store/stored.ts, store/swap.mjs, store/swap-hooks.mjs (the generated tests run through the runner) · form: the test generator's own harness taking a store · replace when: its lowering exists
    ai-built: store/store.test.ts, store/runner.test.ts, store/fixtures.ts (the store's and the runner's tests) · form: tests generated from the store contract's Must lines · replace when: its lowering exists
    ai-built: screen/screen.tsx, screen/serve.ts, screen/guard.js, screen/screen.css, screen/manifest.webmanifest and its icons (the list page rendered thin, a trial) · form: a lowering of Contact Layer's page map and message table to server-rendered HTML · replace when: its lowering exists
    ai-built: screen/screen.test.tsx, screen/morph.test.tsx, screen/browser.ts (the list page's tests, on the server and in a browser) · form: tests generated from Contact Layer's Checks · replace when: its lowering exists
