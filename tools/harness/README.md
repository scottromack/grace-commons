# Formal-model harness

One reproducible checker for both formal-model flavors in the library:

- **TLA+** (`.tla` + `.cfg`) via TLC, the TLA+ Foundation's model checker (`tools/tlc/tla2tools.jar`, v1.7.4 / TLC 2.19, committed like the Alloy jar), under the same JRE 17. The [`tla-checker`](https://www.npmjs.com/package/tla-checker) WASM checker stays behind `--engine wasm`, for comparison only: it runs one thread and stops at 200,000 states.
- **Alloy** (`.als`) via the `org.alloytools.alloy.dist` jar running headless (`exec`) under a JRE 17.
- **TLAPS** (`tlapm`), the TLA+ Proof System, for a correct `.tla` model that holds a `THEOREM` with a `PROOF`: a law that must hold at every size, where TLC can only check the sizes it is given. `audit.mjs` hands each such model to `tlapm --strict` (`tlapm.mjs`); every obligation proved, or the audit is red. No page holds a proof yet, so the audit reports `0 proofs, 0 failures`, and tlapm need not be installed to run it.

A pattern's models sit in its folder's models folder, `library/atoms/models/` or `library/compositions/models/` (Scott, 2026-11-13): the model, its `-buggy` twins and probes, and each `.tla`'s same-name `.cfg` beside it. A twin belongs to the model in the same folder whose name it extends (`twins.mjs`). `audit.mjs --only` and `--except` take a model's path or its page's (`--only atoms/gift-card` picks `library/atoms/models/gift-card*`).

The JRE and the WASM checker are provisioned **from the npm registry only** — no Adoptium / GitHub / Maven downloads, which are blocked in the sandbox. The Alloy jar at `tools/alloy/alloy.jar` and the TLC jar at `tools/tlc/tla2tools.jar` are committed, not downloaded.

## Setup (once per session)

```bash
cd tools/harness
bash bootstrap.sh
```

This installs `tla-checker` into `tools/harness/node_modules` and the JRE 17 into `/tmp/javajre`. The JRE must live on the native `/tmp` FS: unpacking it into the mounted repo drops `libjli.so` and the launcher dies with exit 127. `node_modules` is git-ignored; the jar and JRE are never committed.

`bootstrap.sh` also unpacks **tlapm 1.6.0-pre** outside the repo, into `$TLAPM_HOME` (default `~/.local/share/tlapm/1.6.0-pre-bf665f4`; no sudo, nothing under `/usr/local`). The build is pinned by sha256 for macOS arm64 and Linux x86_64 and fetched from the tlaplus/tlapm release (the one GitHub download in the setup, a named exception to "only stable versions": the last stable TLAPS, 1.5.0, is an Intel-only installer; Scott, 2026-11-10). The release is rolling, so the script tries the upstream archive first and installs it only if its bytes match the pin; when they no longer do, it tries our own copy (the grace-commons release `tlapm-bf665f4`: the same two archives and the upstream BSD-2-Clause licence), again by checksum, and stops if neither matches. The build is commit `bf665f4` (`tlapm --version`); it moved from `ff40755` on 2026-11-16 (three upstream commits, all in the quotient and remainder typing of the arithmetic encoding), with Money's proof, the one proof in the corpus, proved by both builds, 714 obligations. The macOS archive's bundled `z3` is x86_64 and needs Rosetta; without it, `bootstrap.sh` links Homebrew's native `z3` (`brew install z3`) in its place. `TLAPM=<path>` points the audit at another `tlapm`. Smoke test: tlapm proves the tlaplus/tlapm repo's `examples/Euclid.tla`, "All 37 obligations proved".

## Use

```bash
# A correct model must hold (TLA+) / have all checks UNSAT and all runs SAT (Alloy):
node check.mjs ../../atoms/models/party-identity.tla
node check.mjs ../../compositions/models/session-gated-authorization.als

# A buggy twin must be REJECTED (the vacuity guard):
node check.mjs ../../atoms/models/party-identity-buggy.tla --buggy

# Run every model in the repo, and ask which twin breaks each check:
node audit.mjs
```

Every run appends one line to `states.tsv` (written by `ledger.mjs`; columns in its header comment): the date, the model, whether it is a model or a twin, the states explored and whether the 200,000-state cap stopped it (TLA+), or the commands and their verdicts (Alloy). `_data/stats.json` totals each file's latest line (`states_models`, `states_twins`, `alloy_commands`), so the count of what the corpus's models have been checked over is kept. `GRACE_STATES_LEDGER=off` writes no line; `node --test test_states.mjs` tests the ledger.

Each model ends in one verdict word: **HOLDS** (a correct model held), **CAUGHT** (a buggy model was rejected), **BROKEN** (a correct model was violated), **MISSED** (a buggy model was not rejected), or **ERROR** (the model was never checked — no Java, no `.cfg`, a parse or type error). HOLDS and CAUGHT exit `0`; BROKEN and MISSED exit `1`; ERROR exits `2`. `audit.mjs` counts each and exits non-zero on any problem.

A model run outside the repository (a scratch copy in `../mx/`, say) writes no ledger line, so `states.tsv` holds the corpus's runs only and a sum of its latest lines is the corpus's number.

## Every check has a twin that breaks it

`audit.mjs` then asks the same of every check of every correct model (unit `tooling: every check has a twin that breaks it`, 2026-11-10): it must hold in the model and fail in at least one of the model's twins. A check is each `INVARIANT` and `PROPERTY` the `.cfg` names — an operator that is only a conjunction of operators (`Safety == TypeOK /\ Inv_A /\ Inv_B`) counts as its conjuncts, and `TypeOK`, the model's typing, is not counted — or each Alloy `check`. A model's twins are the `-buggy` files beside it whose names extend its own (the longest such model owns a twin); a model that is another's module in another configuration says `\* @twins-of <model>` in its header and takes that model's twins. `twins.mjs` holds these definitions.

Which twin breaks which check comes from the runs: Alloy reports every `check` of a twin, and TLC names the one invariant a twin violates first. A TLA+ check no run named is asked of the twins, side by side: each twin runs against the checks still unbroken (its own constants, the checks listed one by one) until it violates none of them, and a check goes to the twin that first reports it. A twin that breaks nothing explores its whole space, which can far exceed its model's, so such a run stops at `--twin-limit-min` (10 minutes) and a check it leaves undecided stays red. The summary's **TWIN PER CHECK** section names the twin for every check; the coverage matrices cite it row by row.

A check is **RED**, and the audit fails, when

- no twin breaks it;
- it restates its model: the same expression, once comments and whitespace are gone, as a `fact`, an `ASSUME`, a `CONSTRAINT` or an `ACTION_CONSTRAINT` of the same model (or `[][K]_v` over a constraint `K`), so no twin of that model can break it;
- it is a `CONSTRAINT` or `ACTION_CONSTRAINT` the correct model never violates. The audit runs the model with the constraint taken out and stated as a check (an invariant, or `[][K]_vars` for an action); if that holds, the constraint prunes nothing the model reaches, and what it states is a property no twin can break. A bound (`now <= MaxTime`) is violated without itself and is not red.

The cure is the model's: a fact that should be an action's guard becomes one, a constraint that should be a check becomes a check, a check with no twin gets one. Where the page has no rule a twin could break, the check goes, and its matrix row says why. `node --test test_audit.mjs` holds a fixture for each red.

## The coverage figure

`python3 coverage.py --summary` prints one line from the matrices in `coverage/`: the rules, how many a check of a model that holds states, how many another page's model checks, how many are owed, how many no model can state, and how many are the deployment's to meet. Each matrix row opens its Verdict cell with one word in backticks — `checked`, `elsewhere`, `owed`, `unstatable`, `deployment`, or `retired` for a deleted rule, which is not counted — and a `checked` row names the twin that breaks its check. `python3 coverage.py` prints each page's counts and every row with no word or a `checked` row with no twin, and exits `1` on any.

## The closure enumerator

`python3 audit-trail-closure.py` checks Audit Trail's closure arithmetic at conforming constants, which the TLA+ models cannot reach inside the checker's depth cap. It reads the term formulas from `library/compositions/audit-trail.md` (closure sum and closure floor with their conditional parts, closure spend, re-drive spend, record edge, purge edge), enumerates the parameter tuples Instance start admits, walks each scan leg's timeline as the page's rules state it, and reports any admitted tuple on which a conforming leg cannot finish or a finding outlives closure sum with one dead run and, where Legal Hold is composed, one hold placement. Its twins each override one formula and must breach; a twin that holds fails the run. Every rule the timeline transcribes is listed in the script with its label, and a label or a formula the page no longer carries stops the run with *page changed*. `AUDIT_TRAIL_PAGE=<path>` points it at another copy of the page. About a minute.

## Conventions

- **TLA+ constants** come from a sibling `<base>.constants.json` (e.g. `{ "Actors": ["a1","a2","a3"], "K": 2 }`) when the `.cfg` does not inline them.
- **Buggy twins** are deliberately-wrong variants the checker *must* reject — the guard against a vacuously-passing model. A buggy `.tla` must produce an invariant violation; a buggy `.als` must produce at least one `check` counterexample (SAT).
- **Reachability probes** check a deliberate falsehood — *the operator never writes* — so that an invariant is known to be reachable before it is trusted. The checker must reject them too. `audit.mjs` finds them by a second line reading `\* EXPECT: violation`, since their names start `probe-` or `reach-` and some models with those names are meant to hold.
- **A model that does not typecheck is an ERROR, never a pass.** An assertion that never typechecks was never actually checked — see the `capability.als` finding (a `no (boolean)` type error that hid an unchecked assertion behind a `grounded` status).

## What the harness checks (Alloy)

- `check C` → **UNSAT** means the asserted guarantee `C` holds (no counterexample in scope).
- `run P` → **SAT** means `P`'s configuration space is non-empty (the predicate is not vacuously satisfied).

A correct model needs every `check` UNSAT and every `run` SAT. A vacuous `run` (UNSAT) is a finding: the example demonstrates nothing.

## Pitfalls & checker dialect

The *authoring* pitfalls — vacuity, store-scoping transitions, deriving idealizations instead of lagging them with a flag, saturating the bound, and the "model present" bar — are methodology and live in the section titled *Formal-model authoring pitfalls* in [`pressure-testing.md`](../../how/pressure-testing.md) and section "The formal-layer vote → the model-present bar". Read those before authoring. What follows is purely operational — the harness/checker quirks that cost real time:

**Checker dialect.** The models run on TLC (standard TLA+) and, for comparison, on the WASM `tla-checker`, so a model must mean the same on both: TLC refuses a comparison across types (a string against an integer or a tuple, in `=`, `\in` or a set that mixes them), a function applied outside its domain (TLC evaluates both sides of a `\/` in an action, so guard the second with the first's negation: `s = 1 \/ (s > 1 /\ st[s - 1] ...)`), an action that leaves a variable out of its `UNCHANGED`, a negative number in a `.cfg` (write the magnitude and negate in the module), and a precedence conflict between `\/` and `/\` in one list (parenthesize). A `.cfg` constant written bare (`Ty = {R, C}`) is a TLC model value, never equal to the string `"R"` a module compares it with; write it quoted. The notes that follow describe the WASM checker's own dialect:

- **Junction lists must be column-aligned.** Every `/\` (or `\/`) in a bulleted conjunction/disjunction list must start at the same column, or the parser errors. A multi-line `Next == A \/ B` continued on the next line at a different indent will fail (caught on `medication-order.tla`). Write each disjunct on its own line, all `\/` aligned.
- **Avoid the `Sequences` module.** The checker handles `Naturals` / `FiniteSets` / functions reliably; the existing models avoid `Sequences`. Model an ordered log as an indexed function `1..MaxLen -> Elem` with a `len` counter, not a sequence.
- **`ACTION_CONSTRAINT` is supported**, but a non-deterministic *function choice* in `Init` (`f \in [D -> R]`) and empty-set assignments are also fine — if you get `NoInitialStates`, suspect a **variable declared in `vars` but never assigned in `Init`** before blaming a construct (that was the real cause of the `privileged-access-provisioning.tla` `NoInitialStates`, not the `ACTION_CONSTRAINT` it superficially resembled).
- **An existential over a function value in `Init` is not supported.** `/\ \E b \in 1..N : f = [s \in S |-> …b…]` returns `NoInitialStates`; write the same choice as a set comprehension, `/\ f \in {[s \in S |-> …b…] : b \in 1..N}`, or as scalar variables per element (caught on `recoverable-invocation.tla`).
- **A primed variable an action neither assigns nor lists in `UNCHANGED` is silently treated as unchanged.** No error, no warning, and the state count does not move: a variable added to `VARIABLES` and missed in thirteen of twenty-one actions produced byte-identical results before and after the omission was fixed (`recoverable-invocation.tla` v2). Standard TLC would flag it. **Audit every action for full variable coverage** — each variable assigned exactly once or named in `UNCHANGED` exactly once — rather than trusting a passing run; a dozen lines of Python over the module does it, and it is worth running before believing any result you intend to write into a spec.
- **`x \/ (cond)` on the right of a primed assignment silently never sets `x'` (2026-09-30).** `flag' = flag \/ (holder # "inv")` left `flag` FALSE in every reachable state and a twin that should have violated it passed; `flag' = IF holder # "inv" THEN TRUE ELSE flag` behaves. Found on `audit-trail-buggy.tla`, whose twin held until the sticky-flag update was rewritten; confirm a flag-setting update by probing that the flag is reachable.
- **An invariant whose antecedent cannot fire inside the horizon passes vacuously.** Checking a window bound with `Window = 9` against `MaxTime = 8` reports "all invariants hold" while testing nothing, because `now >= intentAt + Window` is never reachable. This is the vacuity trap of the methodology page in its arithmetic form: whenever an invariant names a bound, assert that the horizon exceeds it, and confirm the pass by watching the bound *fail* one tick lower.
- **A disjunction of primed branches inside a parameterized action is slow** — about five times the cost per successor, measured: `recoverable-invocation.tla` took 36 s with `SweepClose(s) == … \/ … \/ …` and 8 s once split into `SweepSeen(s)`, `SweepOutcome(s)`, `SweepNotCommitted(s)`, one conjunctive body each, at the same 19,032 states. Parameterized actions themselves cost nothing extra; the branch is what does. Split by finding, not by node.

- **`A => B /\ C` reads as `(A => B) /\ C` (2026-10-17).** The checker binds `=>` tighter than `/\`, the reverse of TLA+: `1 = 2 => 1 = 1 /\ 2 = 3` is reported violated. And inside a parenthesized quantifier whose body is a bullet list, a bullet item holding a mid-line `\/` is split at it: a probe written `~(\E r \in S :` with the items `/\ r = 1 \/ r = 2` and `/\ r = 3` on their own lines failed in the initial state (`verified-repair.tla`). Parenthesize the right side of every implication and every infix junction inside a bullet item.
- **Most of a run's time is building successors (2026-10-17).** Each successor costs about 0.2 ms, more as the state grows, and a `LET` around several disjuncts of `Next` is evaluated again in every branch of the enumeration. Keep derived values out of the state, or update one only in the step that changes it, and fold a value over the whole history inside the invariant that reads it: `verified-repair-settle.tla` went from 581 s to 203 s over the same 94,031 states.

**`NoInitialStates` / typecheck errors are HARD FAILS, not skips.** A TLA+ model the checker can't find an initial state for, or an Alloy model that doesn't typecheck, has verified *nothing*. `check.mjs` treats both as failures; never wave one past as "the checker doesn't support this." Diagnose it.

**Operational gotchas in this sandbox.**

- **Provision from npm only.** apt (no sudo), Maven, Adoptium, and GitHub release downloads are all blocked; the npm registry is the one reachable source. The JRE comes from the `javajre-linux-64` npm package, the Alloy jar is committed at `tools/alloy/alloy.jar` (`org.alloytools.alloy.dist.jar` from the AlloyTools releases), not downloaded.
- **The JRE must live on native `/tmp`, not the mounted repo FS.** Unpacking it into the mount drops `libjli.so` and the launcher dies with exit 127 (`bootstrap.sh` installs it to `/tmp/javajre`).
- **Alloy writes its per-command `SAT`/`UNSAT` results to stderr**, not stdout — capture both streams (`check.mjs` uses `spawnSync` for this reason).
- **Background jobs don't survive across independent shell calls.** A long `node audit.mjs &` started in one shell invocation is killed before the next; run long jobs inline and poll, or break the audit into per-model calls.
