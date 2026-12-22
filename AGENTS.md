# AGENTS.md — Grace Commons session bootstrap

> Do not cut corners unless you have VERY good reasons and in that case ask.

> **Tooling rules (Scott, 2026-12-21, 9:06 to 9:08 AM Central), for every tool decision:**
> - Use as few tools as possible.
> - Use the tools how they want to be used.
> - Write as little custom code as possible.
> - And the custom code should be as easy as possible.
> - Before you say a tool "does not fit", park a job as blocked, or ask Scott about a tool, search the stack already in use for the fit: the framework's own package for that tool (the todo runs on Hono, so `@hono/mcp`) and the tool's docs for the framework, opening the package itself and not only its readme. Name what the search found in the report. (Scott, 2026-12-22 03:02Z.)
> - A tool is kept for something it caught or made. One that nothing runs, or that has caught nothing since the last app shipped, retires at the next look. A look happens when an app ships, not on a timer. A new tool names the one it replaces, or says why none can do the job. (Scott, 2026-12-22; assets/design/tool-audit.md in the council.)

> Standing instructions for any AI agent session working on Grace Commons, regardless of vendor or tool. (`CLAUDE.md` is a one-line shim pointing here, so Claude tooling and AGENTS.md-reading tools share this single source.) **This file is an agent-operational index and nothing more**: it points at the canonical documents and records environment quirks. It deliberately carries no canonical content — no vocabulary mirrors, no convention restatements, no library-state snapshots. Every rule it once mirrored now lives in exactly one canonical home, linked below. (The lesson that shaped this: every mirrored sentence in this file's CLAUDE.md-era predecessor eventually drifted from its source — stale counts, stale open-question lists, stale convention text. On 2026-06-11 the file was cut to pointers; the sections below that look like content are one-line redirects kept so historical `per CLAUDE.md §…` references in commit history still resolve — via the shim, they land here.)

---

<!-- grace-map:start -->
## Small pieces self-joined:

- Atoms own behavior and IO sockets.
- Bonds own connections.
- Nothing else.

In Grace, a thing exists only for behavior and connection (over time). 
An atom holds behavior; a bond holds connection. 
Anything that holds neither (a grouping, a registry, etc.) gets no name a spec can cite.

([Shared vocabulary](./library/shared-vocabulary.md), its admission rule.) An atom's IO sockets are its Needs and Offers.

## The map of Grace's parts

Every kind of part Grace is made of, the whole tree first, then each part once with its one real example. A part marked *(planned)* does not exist yet.

```
Grace
├─ Grammar              the controlled English every part is written in
├─ Sub-atomic           what every atom stands on: three primitives, a pipeline, the database contract
├─ Atoms                one idea each: its state, its actions, its rules
├─ Bonds                how atoms connect: key, guard, follow-up, journal, permission, outcome, and more planned
├─ Glue                 the few lines that belong to no atom or bond yet, each with a birth tag
├─ Data (planned)       typed tables the checkers read
├─ Outside-world contracts what an app asks of systems that are not Grace's, tested at the edge
└─ Apps                 atoms + bond instances + marked glue
   └─ code by form · generated tests · Rocq statements · proofs (three atoms so far)
```

- **Grammar** — the controlled English the specs are written in. Example: [GRACE-lang](./how/GRACE-lang.md). A formal grammar in GF reads each rule and says whether it parses as one tree: [GraceCore](https://github.com/scottromack/grace-commons/blob/main/tools/grammar/GraceCore.gf).
- **Sub-atomic** — the three primitives (state machine, pure function, direct effect), the four-step pipeline every action runs, and the database contract's families (Database, Order, Read, Refusal, Query, Input, Undo). Example: [Execution Contract](./library/execution-contract.md).
- **Atoms** — one freestanding idea with its state, its actions and its rules; today a model checks each one and a status says how far it is (`todo`, `doing`, `done`). Example: [Task](./library/atoms/task.idd). A proof tag on each rule (proven, tested or assumed) *(planned)*.
- **Bonds** — the few kinds of connection between atoms, each stated once on one page, [Bonds](./library/bonds.md), so that no atom names another: an atom says what it needs and what it offers by kind, its fields typed by the words of [the shared vocabulary](./library/shared-vocabulary.md). Example: [Lease](./library/atoms/lease.idd) offers a guard. Key, guard, follow-up, journal, permission and outcome are written; owner key, link, range and priority are written when a line lands on one *(planned)*.
- **Glue** — what is left that belongs to no atom or bond yet, kept at the end of an app's page, every line tagged bond candidate, atom candidate, data or dead; each leaves by promoting, demoting or dying.
- **Data** *(planned)* — typed tables the checkers read, outside the prose of atoms and glue; Medication Order's clinical tables are planned as the first.
- **Outside-world contracts** — what an app asks of a system that is not Grace's, stated once on one page, [Contracts](./library/contracts.md), and tested at the edge where that system connects, never trusted. Example: the adopter's commit and its act probe, which [Durable Intent](./library/atoms/durable-intent.idd) and [Sweep](./library/atoms/sweep.idd) need.
- **Apps** — atoms, bond instances and marked glue, wired for one job. The first whole app is the to-do app for one person (1.0; the shared to-do app is 1.1). Each of its atoms carries code generated by form, which Hydra prints from the atom's page, and tests generated from its rules: [Task's](https://github.com/scottromack/grace-commons/blob/main/demos/todo/task/gen/task.test.ts). Each of its fifteen atoms has Rocq statements for you to review, and three have finished proofs, Task, List and Event Log: [Task's](https://github.com/scottromack/grace-commons/tree/main/demos/todo/task/proof). The models stay as they are until a Rocq statement covers a rule.
<!-- grace-map:end -->

---

## What Grace Commons is

A public library of **atoms** and **compositions** written in [GRACE](./how/GRACE-lang.md), a small domain-specific language in controlled English: the spec is canonical, code is a derived build artifact. The thesis, philosophy, and inheritance are in [`the-spec-layer.md`](./essays/the-spec-layer.md); the architecture overview is in [`why.md`](./why.md) (the vision page; `readme.md` is the site's Start Here landing/tour). Named for Grace Hopper, who first argued that business logic should be readable by the people who understand the business.

---

## Reading order for a fresh session

If you have no prior context, read in this order:

1. **[`why.md`](./why.md)** — the front door's argument, in five minutes: why Grace exists and what it checks. (Atoms, compositions and the three layers: [`spec-format.md`](./how/spec-format.md) and the [Roadmap](./log/roadmap.md).) (`readme.md` is the Start Here landing/tour — orientation for humans, not canon.)
2. **[`the-spec-layer.md`](./essays/the-spec-layer.md)** — the manifesto, a dated essay: the argument, which owns no rule. The rules it once owned are on [`method.md`](./how/method.md) (the information-management triad and the bridge test), [`pressure-testing.md`](./how/pressure-testing.md) (the minimum-formalism principle and the three-tier formal verification stack) and [`spec-format.md`](./how/spec-format.md) (every visual has a plain text source; atoms are stored flat).
3. **[`pressure-testing.md`](./how/pressure-testing.md)** — the three-pass methodology, round structure and grounding semantics, formal-layer machinery, regulated-pattern conventions, capability provenance, the no-snapshot rule.
4. **[`spec-format.md`](./how/spec-format.md)** — the three spec shapes, required sections in order, and the cross-cutting authoring conventions (owned there as of 2026-06-11).
5. **[`contributing.md`](./community/contributing.md)** — contribution shape, the three perspectives, quality bar, lifecycle, the workflow for adding a new pattern, and the implementation-discovered-findings discipline.
6. **[`execution-contract.md`](./library/execution-contract.md)** — the deterministic compilation target: three primitives, four-step pipeline, atom-to-runtime mapping, conformance.
7. **An example atom.** [`library/atoms/task.md`](./library/atoms/task.idd) (simplest shape); [`library/atoms/actor-identity.md`](./library/atoms/actor-identity.idd) (regulated shape).
8. **An example application.** [`library/compositions/idempotent-reservation.md`](./library/compositions/idempotent-reservation.md) (two-atom); [`library/compositions/audit-trail.md`](./library/compositions/audit-trail.md) (the canonical regulated-audit stack).

When drafting a new pattern, additionally read the most structurally adjacent existing pattern — mirror its shape.

---

## Canonical documents — where every rule lives

- [`why.md`](./why.md) — the front door's argument, cut to about 300 words on 2026-11-14 (the atom and composition vocabulary lives in [`spec-format.md`](./how/spec-format.md)). [`readme.md`](./readme.md) — the Start Here landing/tour at the site root.
- [`the-spec-layer.md`](./essays/the-spec-layer.md) — the architectural manifesto, a dated essay that owns no rule. [`method.md`](./how/method.md) — the method's loops and its principles: the information-management triad and the bridge test.
- [`pressure-testing.md`](./how/pressure-testing.md) — three-pass methodology; the section titled *What DONE means* (the round and the status words); formal models (every pattern carries both), the coverage cross-check; capability provenance; regulated-pattern conventions; the no-snapshot rule.
- [`spec-format.md`](./how/spec-format.md) — the two spec shapes, required sections, reading tiers, authoring conventions, the term entry, the workflow for adding a new pattern.
- [`contributing.md`](./community/contributing.md) — contribution lifecycle, and where each kind of contribution goes; the workflow, the findings rule and the model conventions it once held are in `spec-format.md` and `pressure-testing.md`.
- [`marketing.md`](./essays/marketing.md) — the rules for anything said in Grace's name outside the library; read before writing or changing a front-door page.
- [`execution-contract.md`](./library/execution-contract.md) — runtime semantics; composition state; substrate invocation; testing model; conformance.
- [`roadmap.md`](./log/roadmap.md) — the library's state, printed: a pattern's own Status line is the source of its state and roadmap.md prints it, beside the retired names, the forthcoming patterns and the open method work.
- [`open-questions.md`](./how/open-questions.md) — only what is open: the deliberately-deferred decisions and the classes the grammar is still accumulating, each with what would decide it; the answered ones are in [`open-questions.hist.md`](./how/open-questions.hist.md). Read before touching anything it names.
- [`discoveries.md`](./log/discoveries.md) — dated findings log (the mirror of open-questions: found things vs. open things).
- [`risks.md`](./log/risks.md) — the risk register and dated maturity estimate; owned, re-assessed on dated markers.
- [`changelog.md`](./log/changelog.md) — dated change records through 2026-07-12; closed 2026-10-07. What changed since is in the commit that made it and in each pattern's Decisions.
- [`governance.md`](./how/governance.md) — draft admission/sealing proposal. [`measurement.md`](./evidence/measurement.md) — token-cost ledger. [`demos.md`](./evidence/demos.md) — live renders. [`glossary.md`](./how/glossary.md) — strict definitions for load-bearing English. [`ai-usage-log.md`](./log/ai-usage-log.md) — AI-assistance disclosure.
- [`library/catalog.md`](./library/catalog.md) — generated, one entry per atom and app (what it is, the ids it mints, its needs and offers by bond kind and declared word, its length), small enough to load whole: read it first and open a page only for its rules (regenerated with the views by `python3 tools/taxonomy/generate_graph.py .`; the bond graph heads [`graph.md`](./library/graph.md)).
- [`library/atoms/index.md`](./library/atoms/index.md) — generated browse-by-overlay catalog (regenerate via `python3 tools/taxonomy/generate_views.py .`). [`library/compositions/README.md`](./library/compositions/README.md) — compositions catalog.

---

## Vocabulary — load-bearing terms

Moved — no mirror kept. Atom (atomic concept), composition and freestanding are defined in [`glossary.md`](./how/glossary.md), emergent invariant in [`spec-format.md`](./how/spec-format.md); GRID, the three passes, `grounded`, and the Ledger in [`pressure-testing.md`](./how/pressure-testing.md); the three shapes and regulated overlay in [`spec-format.md`](./how/spec-format.md); strict spec-language terms in [`glossary.md`](./how/glossary.md).

## Authoring conventions

Moved — owned by the section titled *Cross-cutting authoring conventions* in [`spec-format.md`](./how/spec-format.md) (as of 2026-06-11). Deviations are review findings, not stylistic choices.

## The three-pass review

Moved — owned by [`pressure-testing.md`](./how/pressure-testing.md): pass definitions, and the section titled *What DONE means* (the round, the rule that makes a pattern done, and the status words `todo`, `doing`, `done`).

## Regulated-pattern conventions

Moved — owned by the section titled *Regulated-pattern conventions* in [`pressure-testing.md`](./how/pressure-testing.md) (the two required sections and when they apply); the overlay's one Examples subsection sits in the shapes of [`spec-format.md`](./how/spec-format.md).

## Current state of the library

Moved — a pattern's own Status line is the source of its state, and [`roadmap.md`](./log/roadmap.md) prints it. The no-snapshot rule that used to live here is owned by the section titled *The no-snapshot rule* in [`pressure-testing.md`](./how/pressure-testing.md).

Whole systems already run from these patterns. [`demos.md`](./evidence/demos.md) lists them: the Beacon Clinical Research Portal (118 tests), Multi-Party Approval (67) and Attributed Permissions Admin (35), each live; the counts are as `demos.md` states them. Beacon is rendered on four different stacks from the same patterns, and an audit chain written by one render verifies byte for byte under another. Before saying what Grace has not built, read `demos.md`. The one true limit: those renders were written to the patterns, by hand and by AI, and are not yet produced mechanically from a pattern.

Built code changes only by changing what it is built from and building again (Scott, 2026-11-16: "We don't hack code ever"). No hand patches, demos included: a demo's code is a render of the patterns and its own written specification, and an edit to the render alone is a defect, not a fix. A fix that cannot be made by building again names what is missing from the patterns or the specification, writes it there first, and then builds.

## Workflow for adding a new pattern

Moved — owned by the section titled *Workflow for adding a new pattern* in [`spec-format.md`](./how/spec-format.md) (as of 2026-11-14; before that, [`contributing.md`](./community/contributing.md)).

## Open architectural questions

Moved — [`open-questions.md`](./how/open-questions.md) lists what is open, and [`open-questions.hist.md`](./how/open-questions.hist.md) what was answered. No list is mirrored here: the last mirrored list in this file went stale (it carried two questions as open after they were resolved and executed on 2026-06-08).

## Implementation-discovered findings

Moved — owned by the section titled *Implementation-discovered findings* in [`pressure-testing.md`](./how/pressure-testing.md) (as of 2026-11-14; before that, [`contributing.md`](./community/contributing.md)). The one-line form: a **finding** names a contradiction inside the spec and routes through the review channel; everything else is a **preference** and belongs in the build's own tracker; builds proceed against the spec as written.

## Tone

Moved — the bridges-over-walls principle (the bridge test) and the information-management triad are owned by the section titled *Principles* in [`method.md`](./how/method.md); complete-over-concise and the reading tiers by [`spec-format.md`](./how/spec-format.md). The verbosity-preserves-meaning argument is in the essay [`the-spec-layer.md`](./essays/the-spec-layer.md) (the section titled *The Architecture*), which owns no rule. The litmus test for any addition: *does this build a bridge, or does it build a wall?*

---

## Session hygiene

**The session commits its own unit (2026-10-10).** A unit whose receipts are green — the corpus gate (`python3 tools/grace/check.py --gate`), the linter, and the review it owes where one is owed — is committed by the session that did it: one unit, one commit, the message signed `Co-Authored-By: Claude, GLM, others`. `git status` is clean before any unit starts, so no commit carries two units. A session never pushes, and runs no other git command that writes — no stash, reset, checkout, branch or rebase. (Until 2026-10-10 a session never committed: it wrote the message in the chat and the maintainer committed. The change is the maintainer's: work has to move while people sleep.)

**Easy decisions go to whoever they are easy for (2026-10-10).** A decision an AI can settle from the corpus's own rules is the AI's: it decides, and says which rule decided. A decision that is easy for a person and not derivable from a rule goes to the maintainer, asked in one line.

**Prompts go in chat, not files.** When asked for a prompt — for an AI adversarial review pass, a kickoff, a handoff, a sub-agent brief, anything — write it inline in the chat reply, as short as the task permits. Do **not** create prompt files in the repo. Prompts are ephemeral scaffolding; they carry no review pass, no Ledger, no authoring discipline, and they clutter the repo as content structurally indistinguishable from canonical patterns to any future reader (human or AI). Past sessions have written Round 3 / Final Critique review prompts as standalone files at the repo root; that was a mistake. The review's findings land in the pattern's Ledger as open lines, and the fixes in a commit whose message carries the reasoning; the prompt that drove the review stays in the chat where it was issued and is not committed.

The same rule applies to review *outputs*: a review's findings go into the pattern's Ledger as open lines (or are fixed, with the reasoning in the commit message), not into a standalone review file alongside the pattern.

**Never create a directory.** The repo's top level is a closed set — `library/apps` (an app's page and its marked glue, one folder each: Scott, 2026-11-23, ruling of 05:35Z), `library/atoms`, `library/compositions`, `demos`, `grants`, `internal`, `tools`, `working-ideas`, `build-terms`, `build` (the derived IR, ignored by git), `node_modules` and `_site` (the site's own build, ignored by git), and the Jekyll `_data` / `_includes` / `_layouts` / `_sass` — and inside the two pattern folders there is one directory each, `library/atoms/models` and `library/compositions/models`, which hold the formal models (Scott, 2026-11-13). A file belongs in one of those or it does not belong in the repo; a new directory is never the answer to *where does this go*, because the answer is either an existing home or the chat. `lint.py`'s `M-stray-directory` enforces it, the two models folders included, and adding a directory means changing that rule deliberately rather than discovering the directory months later.

The directory named `Claude outputs/` is what this rule exists to prevent. A past session created it and then filed real work inside it — Recoverable Invocation's formal models and their configurations, gate review records, verification scripts — where no instrument read them, no reading order named them, and the composition's own Ledger pointed at a model sitting outside the corpus tree. It is being emptied of anything meaningful and then deleted. A formal model belongs in its folder's models folder (`library/atoms/models/` or `library/compositions/models/`), with its twins and configurations; a gate record belongs in the Ledger or the commit; a verification script belongs in `tools/`; a draft belongs in the chat.

The only prompt-shaped content that belongs in the repo is methodology — the three-pass question sets and authoring rubric in [`pressure-testing.md`](./how/pressure-testing.md). That content is canonical, reviewed, and edited like any other library document. Everything else is chat.

---

## Building the site

`npm ci && bundle install`, then `npm run dev` serves the site on port 4001 and rebuilds its stylesheet and its pages on every change (`PORT=` names another port; `JEKYLL_FLAGS=--incremental` rebuilds faster, and leaves other pages' navigation stale after a title edit until the next restart); one Ctrl-C stops both. `.github/workflows/pages.yml` builds the same way and deploys; `tailwind.css` is the stylesheet's entry, and the theme is pinned in `package.json`.

---

## Sandbox notes (environment-specific — not Grace Commons content)

Operational quirks of running this repo from a sandboxed or bridged session. These are environment facts, not canonical content, and do not apply to a local machine / Claude Code. Recorded so a session need not rediscover them. Two shapes exist, and they differ: the **Cowork Linux sandbox** (the repo mounted into the agent's own filesystem) and a **bridged cloud session** (the agent runs in a cloud container, the repo stays on the user's machine and is reached through a device shell). The notes below are marked where they diverge.

- **The formal harness needs Java 17, and the bootstrap must finish.** `node tools/harness/audit.mjs` checks `.tla` models with TLC (`tools/tlc/tla2tools.jar`; the WASM checker stays behind `--engine wasm`) and `.als` (Alloy) models with `tools/alloy/alloy.jar`, both of which need **Java 17** — the sandbox's system Java is 11, too old for Alloy 6. `tools/harness/bootstrap.sh` installs a JRE 17 to `/tmp/javajre` via npm; the unpack is large and **overruns a ~45-second command window**, and if it is cut off it leaves `jre/` without `lib/` (no `libjli.so`), so *every* `.als` fails with `libjli.so: cannot open shared object file` while every `.tla` fails too, since TLC needs the same Java (`--engine wasm` runs without it). Fix: re-run the install until `/tmp/javajre/node_modules/javajre-linux-64/jre/lib/libjli.so` exists (it finishes even when the foreground call times out). Each Alloy model takes ~5–40s, so the full 74-model audit will not complete in one window — run `.als` in small batches.

- **Always pass `--no-optional-locks` to git.** Use `git --no-optional-locks status`, `git --no-optional-locks diff`, etc. on *every* git invocation. Any index-refreshing git command otherwise writes `.git/index.lock`, which the mount cannot `unlink` (see below), leaving a stale lock that blocks the user's next `git commit`. `--no-optional-locks` tells git not to take the optional index lock, so none is created in the first place. Prefer the Read/Grep/Glob file tools over git for inspecting changes when you can.

- **The mount blocks `unlink`.** `rm`, `git rm`, and any delete fail with *Operation not permitted* until the cowork delete-permission tool (`allow_cowork_file_delete`) is invoked once for the folder. Do **not** try to move a stuck `.git/index.lock` aside — `rename` "works" but only produces a second orphan you also can't remove, and it does not clear the real `.git/index.lock` (git just recreates it on the next index-touching call). The fix is to not create the lock at all (`--no-optional-locks`, above); if one already exists, clear it with `allow_cowork_file_delete` or have the user `rm` it locally. Separately, every `sed -i` / `perl -i` leaves a `.fuse_hiddenXXXX` orphan of the pre-edit file (these get swept into `git add -A` and corrupt rename detection — delete them before staging). `git mv` (rename) is unaffected.

- **~45 seconds per command, and background work does not reliably survive between calls.** Chunk long operations (npm installs, the full audit) rather than backgrounding them. *(Bridged session: the device shell allows longer — currently ~180 seconds — and each call is a fresh shell, so no working directory, variable or background job survives between calls. The full linter and the surface checker each finish inside one call; the conformance suite needs file globs, not directory arguments, under Node 22: `node --test tests/*.test.mjs ghost/tests/*.test.mjs`.)*

- **Bridged session: the repo is on the user's machine, and the cloud container is a different filesystem.** Work in the device shell, in place. Copying a spec into the cloud container to edit it and copying it back is how two versions of one file come to exist, and the user's own edits get overwritten by the stale copy. Cross the seam only for something the device cannot do — reading an image or a PDF page, a library that will not install there — and write the result straight back beside its source.

- **Bridged session: `git` writes locks the mount cannot always clean up, and the rule above still applies.** `--no-optional-locks` on every read. Delete permission for the repo folder can be requested once per session (the remote-devices delete-permission tool), after which `rm -f .git/index.lock .git/HEAD.lock` works — but the lock is best not created. A commit cannot avoid its locks: a bridged session requests delete permission for the repo folder before its first commit, or the commit leaves `.git/index.lock` behind and the next git command fails.

