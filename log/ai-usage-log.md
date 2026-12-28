---
title: AI Usage Log
nav_order: 5
search_exclude: true
---

# AI Usage Log

Grace's own rule is that a claim says where AI was used. This log says it for the project as a whole: the models, what each did, and what a person decided.

---

## Policy statement

Grace Commons uses AI assistance throughout its authoring process — for drafting specifications, running structured pressure-testing rounds, generating and checking formal models, and assisting with demo implementation. All AI-assisted work is **Human-In-The-Loop (HITL)**. Scott Romack is the named architectural vertex at every decision point: AI drafts and pressure-tests; the human author decides, edits, revises, and is solely responsible for everything published to this repository.

This log records the models used, the nature of AI assistance at each phase, and the human decisions made. It does not reproduce every prompt and unedited output verbatim — the volume across a multi-month project makes that impractical in a single file. Session-level detail is available on request. The grant proposal's own AI use was disclosed in its form (Phase 5).

From Phase 9 the log is brought current from the council's own ledgers (*Keeping it current*, below).

---

## Models

| Model | Role | Notes |
|---|---|---|
| Claude (Anthropic), to Phase 8 | Primary | Specification authoring, pressure-testing passes, formal model drafting, demo implementation, proposal writing. Model versions used: claude-opus-4 (clearance gates), claude-sonnet-4 (routine passes and implementation). |
| GPT-4 (OpenAI) | Tie-breaker | Used when a specification finding or architectural decision is contested and the author wants a second independent read with no prior context from the Claude session. Not used for primary authoring. |
| GLM (Zhipu AI) | Council reviewer, primary | The corpus's most-used reviewer by a wide margin: 27 of the 41 council reads recorded in [`governance.md`](../how/governance.md), including nearly every read of the GRACE lang migration. Reads a migrated spec cold against the grammar and the corpus, files ranked findings, and cross-receipts its own prior findings against later specs. Several instruments in `tools/linter/` and `tools/grace/` exist because a GLM read found the defect they now catch. Not used for primary authoring. |
| Gemini (Google) | Council reviewer | Independent spec reads with no prior context from the Claude session; 3 council reads recorded. Not used for primary authoring. |
| Kimi (Moonshot AI) | Council reviewer | Independent spec reads with no prior context from the Claude session; 2 council reads recorded. Not used for primary authoring. |
| Grok (xAI) | External reviewer | Used for independent technical review of the grant proposal, demo architecture, and methodology claims. Grok sessions are conducted with no prior context from Claude or GPT-4 sessions — its value is the genuinely independent read. Contributed to: proposal credibility review (six rounds), Beacon security review (scope guard finding, canonical JSON boundary documentation), Logic Confinement Principle formalization, Year 1 roadmap framing, and EU alignment narrative. Not used for primary authoring. |
| Claude Sonnet 5.5 and Claude Opus 5.5 (Anthropic), from Phase 9 | The council's mayor, officers and builders | The mayor (Sonnet 5.5, handing a hard call to Opus 5.5; on Opus 5.5 itself from 2026-11-25) plans units, applies each round's patch and is the only writer to this repository. The officers freeze each round, triage its reports and write its patch. A count of zero foundational findings is triaged a second time, blind to the threshold, on Opus 5.5. Builders on Opus 5.5 build the demos and apps from their pages. From 2026-11-26 a Claude Sonnet 5.5 reader sat beside the three seats while the budget allowed. |
| Reader models through OpenCode (Zen and Go), from Phase 9 | The council's three reader seats, GRID, EOS and Linus | Each seat reads the frozen page cold, on its own brief, and no two seats of a round share a model family. The models by seat and month are in *Reader models by month*, below; Nemotron, MiniMax, Beam, GLM, MiMo and GPT Luna carried most rounds. |
| GLM-5.3-Flash (Zhipu AI, through OpenCode Go), from 2026-11-30 | The officer of one slot | Freezes and triages slot e's rounds; a Claude Sonnet 5.5 officer triages each of them a second time, blind. |
| Jev (TypeSafe) | A calibrated judge, from 2026-11-04 | Asked at triage whether each finding rated foundational is foundational, with a probability. It decides nothing: its answers are kept beside the settled placement and scored as later rounds show who was right. |

---

## Methodology summary

The pressure-testing methodology (documented in full at [`pressure-testing.md`](../how/pressure-testing.md)) defines three structured passes applied to every atom and composition before it reaches `grounded` status:

- **Pass 1 — GRID (Generative):** AI generates the initial draft from an author-written intent summary. Author reviews and edits.
- **Pass 2 — EOS (Observational):** AI reads the drafted spec as a fresh reader and identifies gaps, internal contradictions, and missing invariants. Author adjudicates each finding.
- **Pass 3 — Linus (Adversarial):** AI stress-tests the spec against adversarial inputs and edge cases with no goodwill assumptions. Author adjudicates each finding.
- **Phase 4 — Opus clearance gate:** A higher-capability model (Opus) reads the spec after all Pass 3 findings are closed and applies a final adversarial round. Spec does not proceed to `grounded` until this gate is clean.

GPT-4 is occasionally used as a second voice in Phase 4 when findings are ambiguous — a "tie-breaker" read with no prior context from the Claude sessions.

From Phase 9 the passes run as the council's rounds ([`pressure-testing.md`](../how/pressure-testing.md)). A round freezes one page. Three readers, GRID, EOS and Linus, each a different model family, read it cold and report findings ranked foundational, refining or rhetorical. An officer triages every report against the page and the method, and writes the cures as one patch. A round that counts no foundational finding is triaged again by a fresh reader blind to the threshold, and the page is done only when that count holds. The mayor reviews the patch and commits it. The maintainer decides what no rule decides: a change of meaning, a design review a unit stops for, a ruling on the corpus.

---

## Session log

Sessions are grouped by project phase. Each entry identifies the date, the model(s) used, the nature of the AI assistance, and the human decision that resolved it.

---

### Phase 0 — Project inception and Spec Layer (2026-04-29 to 2026-05-08)

**2026-04-29**
Model: Claude (sonnet)
Work: Initial drafting of `the-spec-layer.md` — the architectural manifesto establishing atoms, compositions, and the projector thesis. AI generated candidate framing; author revised substantially to establish the "bridge not wall" principle and the information-management triad.
Human decision: Author established the canonical vocabulary (atom, composition, projector) and the principle that verbosity serves humans, not machines.

**2026-04-30**
Model: Claude (sonnet)
Work: Credibility pass on `the-spec-layer.md` — AI identified and softened overclaims in the initial draft. "Diagrams are views, not truth" principle added.
Human decision: Author accepted the softening and added the canonical-text-source principle as a load-bearing architectural commitment.

**2026-05-07 to 2026-05-08**
Model: Claude (sonnet)
Work: First pattern (`patterns/productivity/personal-todo.md`) authored through full three-pass methodology. `pressure-testing.md` and `contributing.md` drafted with AI assistance and author-edited into the discipline documents the library now runs on.
Human decision: Author established the foundational-density threshold and the lineage-notes discipline as non-negotiable quality gates.

---

### Phase 1 — Compliance and resource-lifecycle atom sprint (2026-05-11 to 2026-05-15)

**2026-05-13**
Model: Claude (sonnet + opus)
Work: Six atoms grounded in a single session: Legal Hold, Consent, Soft Delete, Approval Step, Selective Disclosure, and Provisional Commitment. Each went through the full three-pass methodology. AI ran all three passes; author adjudicated all findings. Opus clearance gate applied to each.
Human decision: Author established the sequencing principle — atoms are ordered by composition dependency, not by domain aesthetics.

**2026-05-13**
Model: Claude (opus)
Work: Three compositions grounded: Defensible Retention, Multi-Party Approval, Notification Fanout. Multi-Party Approval is the library's principal proof of concept — the Opus adversarial round (internally called "Super-Torvalds") generated 20+ findings across quorum algebra and trailing decision semantics; author adjudicated all findings before declaring `grounded`.
Human decision: Author established trailing decision semantics as the canonical resolution rule for simultaneous yes votes in one-of-N quorums — a compliance-critical design choice.

**2026-05-14**
Model: Claude (sonnet + opus)
Work: Party Identity atom grounded. Opus clearance gate found six findings; all closed in-pattern.
Human decision: Author clarified the Unverified/Verified/Suspended/Closed lifecycle as distinct from the auth-token surface — a library-level architectural boundary.

**2026-05-15**
Model: Claude (sonnet + opus)
Work: Capacity Constraint Enforcement atom grounded. Two Phase 4 Opus rounds required (round 1: 11 foundational findings; round 2: 3 foundational + 5 refining + 1 rhetorical). First atom grounded under the revised 92%-good threshold.
Human decision: Author made the call to require two clearance rounds rather than accept the spec after round 1 — the threshold held.

---

### Phase 2 — Auth and identity cluster (2026-05-19 to 2026-05-21)

**2026-05-19**
Model: Claude (sonnet)
Work: Credential and Session atoms grounded. Invitation atom grounded. All three went through the full three-pass methodology.
Human decision: Author confirmed the bearer-token / identity-binding distinction between Invitation and Capability as a first-class design boundary.

**2026-05-20**
Model: Claude (sonnet + opus)
Work: Login and Session-Gated Authorization compositions grounded. TLA+ model for Privileged Access Provisioning authored with AI assistance; bounded checker confirmed key temporal invariants.
Human decision: Author decided to formally verify the session lifecycle before implementation rather than after — a methodology-level decision about when formal tools add value.

**2026-05-20**
Model: Claude (sonnet)
Work: Privileged Access Provisioning composition authored and grounded. Included TLA+ model with author-supervised bounded verification.

**2026-05-21**
Model: Claude (sonnet + opus)
Work: External Onboarding grounded. Attributed Permissions Admin (APA) composition grounded — surfaced by implementation pressure on the demo. Session-Gated Authorization Alloy model authored.
Human decision: Author confirmed APA as a distinct, library-level composition rather than an implementation detail — it was originally an implementation artifact that earned promotion.

**2026-05-21**
Model: Claude (sonnet)
Work: Healthcare atoms — Clinical Observation and Medication Order — authored with AI assistance and grounded. These are worked examples of the methodology applied to HIPAA / 21 CFR Part 11 domain rather than the core compliance cluster. Two atoms in the productivity category (Assignment, Personal Todo) also grounded.
Human decision: Author decided healthcare atoms belong in a separate category rather than in compliance — they anchor a different regulatory surface.

---

### Phase 3 — Clinical trial portal demo (2026-05-21 to 2026-05-26)

**2026-05-21 to 2026-05-22**
Model: Claude (sonnet)
Work: Phases 1–6 of the Beacon clinical trial portal (`demos/clinical-trial-portal/`) implemented with AI assistance. Stack: Deno + Hono + SQLite + HTMX + Tailwind. Composition layer (`composition.ts`), atom helpers, hash-chain audit trail, all routes and views, and test suite (81 passing tests as of Phase 1 completion).
Human decision: Author held the composition boundary — mutations only through `composition.ts`, no state changes outside that surface. AI-generated code that violated this was rejected.

**2026-05-22**
Model: Claude (sonnet)
Work: Fly.io deploy config, GitHub Actions, and WALKTHROUGH.md authored. Alloy model for Attributed Permissions Admin composed at spec level.
Human decision: Author sized the Fly.io instance (shared-cpu-2x / 1 GB) based on Argon2id hashing cost analysis — a runtime decision that AI assisted with but did not determine.

**2026-05-22**
Model: Claude (sonnet)
Work: Login TLA+ model authored with AI assistance. Formal verification stack documentation expanded.

**2026-05-23**
Model: Claude (sonnet + opus), GPT-4 (tie-breaker)
Work: TLA+ models for Privileged Access Provisioning cleaned up for TLC 2.19 CLI compatibility. Round 5 and Round 6 Lineage entries for Session-Gated Authorization verification recorded. GPT-4 used as tie-breaker on one contested R5 finding about session revocation ordering.
Human decision: Author accepted the GPT-4 read on the contested finding and closed it as refining rather than foundational.

**2026-05-25**
Model: Claude (sonnet + opus)
Work: Preference / Personalization atom (`atoms/message-preference.md`) drafted and taken through Pass 1 (GRID), Pass 2 (EOS), Pass 3 (Linus), and one refinement round. Phase 4 Opus clearance gate run; 13 findings closed. Second gate run pending at end of session.
Human decision: Author did not declare `grounded` despite passing one Opus gate — second gate run discipline held. Atom is `partially resolved`.

**2026-05-25 to 2026-05-26**
Model: Claude (sonnet)
Work: Demo polish — `.env` wiring, Inks CSS integration, retention filter default (`enforce_on_read = true`), mailer log improvements. Phase 7 SMTP invite flow (Resend + ngrok tunnel) wired end-to-end and smoke-tested.
Human decision: Author confirmed the retention filter default as ON rather than OFF — a regulatory stance, not a UX preference.

---

### Phase 4 — Formal model coverage audit (2026-05-27)

**2026-05-27**
Model: Claude (sonnet)
Work: `roadmap.md` updated with new "Formal model coverage" section inventorying six shipped formal-model artifacts (Alloy, TLA+, or both) across one atom and five compositions. `demos/clinical-trial-portal/CORNERS.md` updated to record deferred formal-model follow-up items.
Human decision: Author established the convention for moving a pattern from Deferred to Shipped in the formal-model registry.

---

### Phase 5 — NLnet grant proposal and pre-submission hardening (2026-05-27 to 2026-05-29)

**2026-05-27**
Model: Claude (sonnet)
Work: NLnet NGI Zero Commons Fund application drafted with AI assistance across multiple sessions. AI generated candidate text for all form fields; author reviewed, edited, and approved each section. Final review pass (finding and fixing factual claims, budget arithmetic, atom counts, jargon) conducted with AI assistance under author's direction.
Human decision: Author made all editorial decisions including budget structure (7 sprints at €60/hr × 60 hrs), atom count corrections, removal of overclaimed second-stack demo, and GenAI disclosure wording.

**2026-05-27 to 2026-05-29**
Model: Grok (xAI) — external reviewer; Claude (sonnet) — implementation
Work: Grok conducted six independent review rounds on the grant proposal (form fields and work plan attachment), each producing scored findings the author adjudicated. Grok also conducted a technical security review of the Beacon demo — surfacing the `/subjects/:id` own-scope gap (no detail-view guard matching the list-view filter), the CSV export attestation boundary, and the canonical JSON `undefined` edge case. Claude implemented the own-scope fix, wrote a regression test (107 passing), documented the remaining findings in `demos/clinical-trial-portal/CORNERS.md`. Grok contributed the Logic Confinement Principle formalization (six rules, now in `execution-contract.md`), the Year 1 roadmap framing (~100 atoms, tag-based ontology), and the EU alignment narrative ("the upper layer Europe's open digital ecosystems have been missing") now in `readme.md`. FAIR/EOSC/digital sovereignty paragraph added to Technical Challenges field. Backdated `study.registered` audit event seeded to Beacon live DB to make retention filter demonstrable.
Human decision: Author accepted the own-scope fix as a pre-submission blocker and shipped it. Author accepted the Logic Confinement Principle as a first-class architectural commitment. Author set the ~100 atom Year 1 target as directional. Author approved all EU alignment language.

### Phase 6 — Formal-layer completion, pattern sprint, and the conformance loop (2026-06-02 to 2026-06-07)

**2026-06-02 to 2026-06-04**
Model: Claude (opus — orchestration, gating, formal models; sonnet — drafting subagents)
Work: The entire formal-model backlog landed — 18 TLA+ models and 4 Alloy structural models, each with a buggy twin the checker rejects; the formal-layer vote sweep, bar reconsideration, and inaugural coverage cross-check (6 genuine coverage GAPs surfaced and labeled). Net-new patterns grounded in an Opus-plan → Sonnet-draft → Opus-gate pipeline: Provenance, Workflow / State Machine, Chain of Custody, Stateful Workflow Execution, Forensic Recovery, Consent & Preference Management, Reservation Lifecycle, KYC / Customer Onboarding. Token spend per chunk recorded in `measurement.md` (drafter-side floors).
Human decision: Author set the gating bar (foundational findings block; refining/rhetorical recorded), adjudicated every Final Critique finding, approved each grounding, and made the bar-reconsideration call returning three clock/precedence patterns to English-only.

**2026-06-05 to 2026-06-06**
Model: Claude (opus)
Work: The conformance validator (`tools/conformance/`) built end-to-end: hand-authored manifest off the Generation-acceptance prose, render-agnostic evaluators, per-render adapters, scoring kernel, defect injection, regen-fix loop, derive-from-prose reconcile, ghost-flow scenario engine, and multi-render agreement (`agree.mjs`). Renders 2–5 authored (two by isolated-context agents); the validator's first run against render 1 caught a real genesis-hash audit bug (fixed in the demo; retained as an injectable defect). Render 2 of the portal (Next.js + Postgres) completed and validated as render 6 — the real app's store. Findings logged in `discoveries.md` (2026-06-05 ×3, 2026-06-06).
Human decision: Author approved the denominator rule (record-clearable, in-scope, equal-weight), the catch-and-fix handling of the genesis bug (spec unchanged; demo patched through review), and the six-render agreement claim wording.

**2026-06-07**
Model: Claude (opus — Cowork agent session)
Work: Mongo ghost render built and verified in-sandbox (`demos/clinical-trial-portal-mongo`): spec-derived core on the mongodb driver, replica-set transactions, the fourth serialize-clause mechanism (unique chain-position index + optimistic retry, measured by `prove-serialization.mjs`), the invariant → enforcer discovery table, validator + ghost adapters; 20/20 conformance, seven-render agreement at 100%, chain byte-identical under the JS canonical contract. Go render compiled and verified against its golden in-sandbox. Public docs updated (demos.md, discoveries.md 2026-06-07 entry); root-doc currency sweep (readme tree, CHANGELOG, EXECUTION_CONTRACT fourth mechanism, PRESSURE_TESTING round-structure canonicalization, linter TAXONOMY exclusion).
Human decision: Author directed the render's discovery framing (findings vs CORNERS routing), committed the render after reviewing the proposed message, approved adding ghost renders to the public docs ("more evidence"), and commissioned the root-doc sweep.

### Phase 7 — Refactor 1: core-doc constitutional cluster (2026-06-10)

**2026-06-10**
Model: Claude (fable — Cowork agent session)
Work: Refactor 1, session 1, against the 2026-06-10 review handoff (`internal/refactor-1-findings.md`): the A7 ownership seam between spec-format.md and execution-contract.md (containers vs. section-content semantics; mapping tables declared SSOT; section-name lint check specified); the A3 composition-state adjudication (derived-index rule + extraction rule in the Contract's new §Composition state; spec-format §Application state deferring; Idempotency Result Memo atom proposal and methodology debt #9 opened in ROADMAP; provisional classification matrix staged at `internal/composition-state-audit.md`); the A2 §Substrate composition invocation section, pressure-tested against the fourteen substrate-using compositions; the A1 no-snapshot rule (stated once in CLAUDE.md) with the drifted snapshots removed from spec-format and the Contract. Resolved findings struck from the handoff doc.
Human decision: Author scoped the session to the constitutional cluster only (A7+A3 → A2 → A1; no A4/A5/A6, no pattern edits), fixed the adjudication order, and adjudicated the proposed commit series.

**2026-06-10 (Refactor 1, session 3 — A4: rescan automation + the first council-run rescan batch)**
Model: Claude Fable 5 (conducting session, triage, folds); claude-sonnet-4-6 (council Pass 1 / Pass 2 agents); claude-opus-4-8 (council Pass 3 strict fresh-reader agents).
Work: Canonicalized the automated council as the default scheduled-rescan executor in `pressure-testing.md` §Scheduled rescan (parameterized cost model: deployment-set weekly rescan budget; risk-weighted ordering — oldest rescan date first, tie-broken by composition fan-in; no corpus-size arithmetic per the no-snapshot rule). Ran the first real council-run rescan batch on the risk-weighted top three — Credential (fan-in 5), Session (4), Capability (2), all last rounded 2026-05-19. All three closed clean with `grounded` retained; findings folded per pattern (see each Lineage §Scheduled rescan 2026-06-10). The formal-layer portion re-verified `credential.tla` + both twins with a `MaxC` 3→4 saturation bump, surfaced and closed Capability's missing-buggy-twin model-present-bar violation (`capability-buggy.als` authored, rejected on the three expected counterexamples), and emitted/updated coverage matrices (`coverage/capability.md` new; `coverage/credential.md` updated).
**Measured cost — the cost model's first data point:** Credential 13 agent invocations (8 Sonnet, 5 Opus) over 5 rounds, ≈850k subagent tokens; Session 9 (6S/3O) over 3 rounds, ≈470k; Capability 9 (6S/3O) over 3 rounds, ≈520k (plus twin authoring + 3 harness runs). Batch total: 31 agent invocations, ≈1.84M subagent tokens, wall time ≈25–220s per agent run in parallel batches. Rule of thumb pending more data: a clean-ish rescan ≈3 rounds / 9 agents / ≈0.5M subagent tokens; each round of folded findings adds ≈1–2 rounds. Round count, not pattern size, dominated cost. Council false positives occurred (Round-1 Pass 1 validated C-numbers against nav_order instead of the ROADMAP SSOT) — caught in triage and corrected in subsequent council prompts; triage is where human/conductor attention earned its keep, exactly as the new canon predicts.
Human decision: Author scoped the session to A4 only (doc edit + proof batch; exclusions Immutable Ledger/Chain of Custody/Forensic Recovery; hard stops on A5/A6, the pressure-testing split, and the linter) and set the convention that prompts and review outputs stay out of the repo. Commit pending author approval.

**2026-06-12 (Alloy Round 4 + issue #1)**
Model: Claude Fable 5 (Cowork session).
Work: Round 4 refactor of `compositions/attributed-permissions-admin.als` per the same-day EOS forum review (dnj): unified Alloy 6 temporal model replacing the Dyn\* namespace split; spec invariants as initial-state facts with preservation *proven* under `always` rather than assumed (deliberate `1..2 steps` inductive bound, justification recorded in-file; Invariant 7's temporal half promoted by-construction → covered); `Pairing_Map_Range_Valid` fact → assert + check; `enum` GrantStatus; new buggy twin `attributed-permissions-admin-buggy.als` committing the Invariant-7 regression gate as the model's vacuity guard (model-present bar criterion 2 — previously undischarged on the Alloy artifact). Ran the gate in the sandbox harness: canonical PASS (13 checks hold / 5 runs satisfiable); twin correctly rejected on exactly the four expected counterexamples. Wrote the Round 4 Formal-model Lineage entry in the pattern file. Second thread: drafted the author's reply to issue #1 (why composition models don't reference constituent models) and canonicalized the answer as `pressure-testing.md` §Why composition models do not import constituent models. Drafted commit messages and the EOS follow-up post.
Human decision: Author ran the regression gate locally, reviewed the diffs, and approved/landed the Round 4 commit (8c4b1e5). Pressure-testing §-addition commit, the issue #1 reply, the EOS post, and touch-triggered re-pass scheduling remain the author's calls.

**2026-07-06 (external verification sweep + site sprint)**
Model: Claude Fable 5 (Cowork session); Grok and GPT (external fresh-reader reviews of the positioning page, no drafting context, per the Models table roles).
Work: Full external verification sweep of the corpus's falsifiable claims from a cold sandbox — conformance 20/20 reproduced, five-render agreement 100%, the genesis-hash negative control (19/20, defect localized), 93/93 formal models green with all buggy twins rejected, twin isolation spot-checked. Two doc-drift findings surfaced and fixed (roadmap's stale formal-model registry, replaced with the derive-don't-mirror rule; contributing's superseded TLA+ camelCase filename rule, rewritten as a supersession record). Three forward-looking artifacts: the generation-trust open question (check surface as the effective contract; generation coverage matrix), the backend-swappable-generation adoption note on methodology debt #8, and the Augment brownfield prior-art note + debt #16. Site sprint per the new `working-ideas/site-improvement-plan.md`: `verify.md` (copy-paste reproduction trail with the negative control), `start-here.md` (four-stop reading trail), `tools/taxonomy/generate_graph.py` + `graph.md` + derived pattern cards on all 52 pages (zero edits to canonical files; resolves the substrate-overlay open question), `.github/workflows/verify.yml` (conformance + formal-model CI gates with the negative control as a CI step) + `status.md` (renders GitHub's record, never a hand-written mirror; lint.yml stage-2 filter retired per its own instruction), and `positioning.md` ("Earning Source of Truth", promoted from the prior-art staging note). Both external reviews returned zero foundational findings; seven refining findings folded (tone density, scale concession, headline softening, formal-methods row nuance, meaning-free gloss, early proof teaser, correctness diagram).
Human decision: Author adjudicated and pushed each change set individually; restyled the pattern cards (flex layout, label padding) and set the card link text; directed the Claude for Open Source application framing (independent of grant status); chose the Claude Agent SDK as first projector backend with the swappability requirement; commissioned and sequenced the site plan; ran both external review rounds and supplied the feedback for classification.

**2026-07-10 to 2026-07-11**
Model: Claude Fable 5 (Cowork session)
Work: Cold-clone read of every root page; mapped the Gas City spec-council integration against the corpus's operational disciplines (council-run rescans, the grounding pipeline, the rescan-budget parameters) and against the gascity source itself (`gc rig add` footprint; the upstream/auth axes — the orchestrator makes no AI API calls of its own). Drafted [`working-ideas/grace-desk-brief.md`](https://github.com/scottromack/grace-commons/blob/main/working-ideas/grace-desk-brief.md) — the Grace Desk proposal: a shared plan board / triage desk as the clone-and-go child project. RECIPE over grounded patterns (Shared Todo, Undo History, Audit Trail substrate); two to-be-grounded surfaces (Undo Across Actors, retiring Undo History's multi-actor edge case; Scenario Workspace, witness-first per the Attributed Permissions Admin promotion precedent); the draft/record boundary stated as the human-in-the-loop trust seam; seed backlog drawn from the open methodology debts and open questions; phased effort estimate calibrated to measurement.md baselines (10–16 sessions, 3–7M tokens all-in, 12–20 adjudication hours — estimates, labeled). Filed the brief at staging tier and registered the witness pointer on the roadmap's Branching Undo candidate entry. Also assessed Google's Open Knowledge Format (2026-06-12) as prior art: validates the portable-canonical-context premise, meets none of the three earned-source-of-truth conditions; the one cheap adoption candidate is a derived OKF emitter pass riding the taxonomy generator's generated-index plan.
Human decision: Author judged the plan solid and directed that all work products land in the repo; the brief's five adjudication asks — adoption, names (Grace Desk / Undo Across Actors), desk repo placement, stack, Scenario Workspace route — remain pending.

### Phase 8 — GRACE lang migration and the council read cycle (2026-09-08 to 2026-09-13)

**2026-09-08 to 2026-09-13**
Model: Claude (opus-5, Cowork session) for the migration; GLM for the council reads.
Work: Rewriting the corpus's 54 specs from prose into GRACE lang — a controlled language whose obligations are labelled, parser-readable rules. Nine atoms migrated in this window (Provenance, Selective Disclosure, State Machine, Approval Step, Soft Delete, Observation, Provisional Commitment, Invitation, Credential), each followed by a GLM council read filed in [`governance.md`](../how/governance.md) as a numbered entry. The migrations are language-only by rule; where one found a substantive defect — an unimplementable store constraint, a rule quantifying over an empty set, an undeclared seam input — the defect is stated in the spec's Decisions section and, where unresolved, as an open Ledger line. Seven instruments were added to `tools/linter/lint.py` and `tools/grace/check.py` in the same window, each paid for by a specific failure a read or a census exposed.
Human decision: Author set the migration's governing constraints — language only, no logic rewritten; radical density reduction; never commit without the author's review; the top-level directory set is closed — and adjudicated each council read's findings before any repair landed. Author ruled that atoms stay as neutral as possible without being cryptic and that compositions carry the domain coupling, which is what renamed Clinical Observation to Observation. Author ruled that roughly 30% of each spec being non-goals, checks and edge cases is not bloat.


### Phase 9 — The council's rounds and the Database contract (2026-09-14 to 2026-10-31)

**2026-09-14 to 2026-10-31**
Model: Claude (Cowork sessions, then the Gas City mayor) for the migration, the rewrites and the triage; reader seats through OpenCode for the rounds (*Reader models by month*).
Work: The GRACE lang migration finished, and every specification was rewritten onto the Store contract, renamed the Database contract: rules a specification only restated about the database left it, cited once. The council's Final Critique rounds began on 2026-10-10 (Verified Repair, Final Critique 1): a frozen page, three reader seats, a triage of every finding, one commit of cures. From 2026-10-22 a round that counted no foundational finding was triaged a second time, blind to the threshold.
Human decision: Basic history for every record became the contract's Database 5 (2026-10-20). Each commit is pushed (2026-10-21). A cure the rounds keep making is stated once, in its owner (2026-10-21). Drift is judged on what the readers read, not on whole files (2026-10-28). The maintainer's own drafts through the hosted connector are admitted when seen (2026-10-30).

### Phase 10 — The council at scale (2026-11-01 to 2026-11-22)

**2026-11-01 to 2026-11-22**
Model: Claude Sonnet 5.5 (the mayor) and Claude Opus 5.5 (hard calls, builders, blind triage); officers on Claude; reader seats through OpenCode; Jev as a judge from 2026-11-04.
Work: The council became a city of agents: a mayor who settles and commits, officers who freeze and triage each round (one pool, from 2026-11-09), slots running rounds in parallel (five from 2026-11-19). Ledgers began: every decision, every finding and its finder, every round's timing. Every pattern gained formal models where they could be stated (TLA+ and Alloy, from 2026-11-11). Builders on Opus 5.5 rebuilt demos from their pages.
Human decision: Officers take the freeze and the triage (2026-11-02, "make it so"). Grounded stays grounded (2026-11-02). A change reopens what it reaches, not the page (2026-11-03). The formal layer is not optional (2026-11-08). No hand patches to built code, and no faked demos (2026-11-16: "We don't hack code ever", "we don't fake demos"). Five slots (2026-11-19: "Crank up the multiple readers").

### Phase 11 — Bonds, apps and dissolving compositions (2026-11-23 to 2026-11-30)

**2026-11-23 to 2026-11-30**
Model: as Phase 10, the mayor on Claude Opus 5.5 from 2026-11-25; a Claude Sonnet 5.5 reader in every round from 2026-11-26; GLM-5.3-Flash as slot e's officer from 2026-11-30.
Work: Bonds: atoms wire themselves by need and offer, with no code between them. The first app pages, Todo and Shared Todo, were written from atoms. Compositions dissolved into bonds and apps, Login first (2026-11-27), and the rest were frozen until they dissolve (2026-11-29).
Human decision: The bond shape passed design review (2026-11-23). New formal modelling paused, the prover to replace it (2026-11-23: "pause throwaway formals"). Never wait for a go (2026-11-24). The to-do app's open questions answered (2026-11-25). A Claude reader joins every round for the crunch (2026-11-26).

### Phase 12 — The prover and the live app (2026-12-01 to 2026-12-06)

**2026-12-01 to 2026-12-06**
Model: as Phase 11; a second lane of Opus 5.5 builders from 2026-12-01.
Work: Rocq became the prover, with proof trials on the atoms. A builder lane took units in scratch copies while the rounds ran. Todo's rules were written in GRACE lang and held to the grammar, and the to-do app went live (2026-12-05), built from its page. Contact Layer became a contract. A round was cut toward ten minutes.
Human decision: Rocq is the prover, Lean the fallback (2026-12-01). "Throw compute at what we can" (2026-12-01). Contact Layer is its own thing (2026-12-06). Rounds of ten minutes or less (2026-12-06).

### Phase 13 — Shared Todo 1.1 (2026-12-07 to 2026-12-10)

**2026-12-07 to 2026-12-10**
Model: as Phase 12.
Work: Shared Todo grew from Todo in modules: sharing, sign-in with Google and GitHub, your account, due dates and the completed view, and an AI as a member of a list. Each module was drafted, read in rounds and built; sharing reached a staging copy of the live app.
Human decision: 1.1 in modules, "Shared is the key" (2026-12-07). An AI can be a member of a list (2026-12-07). A person's lists keep their own order (2026-12-08). Sharing works on staging (2026-12-09). No screen work without a detailed text comp, approved first (2026-12-10).

### Reader models by month

The models that read in the council's three seats, each with the number of rounds it read in. Rows before 2026-12-05 are read from each round's triage record, which names each seat's model in prose; from 2026-12-05 every settle writes its passes' models to the council's pass ledger, which the table reads where it covers a round.

| Month | Rounds | GRID | EOS | Linus | Source |
|---|---|---|---|---|---|
| 2026-10 | 7 | nemotron-3-ultra-free (2), beam-free (2), glm-5.3-flash (1), nemotron-3.5-super-vl-free (1), 1 more | beam-free (4), gpt-6-luna (2), minimax-m3 (1) | glm-5.3-flash (2), glm-5.3-flash-free (1), gpt-6-luna (1) | the triage records |
| 2026-11 | 285 | minimax-m3 (29), beam-free (25), nemotron-3.5-super-vl-free (20), glm-5.3-flash (16), 22 more | minimax-m3 (31), beam-free (29), nemotron-3.5-super-vl-free (17), mimo-v2.6-pro (15), 24 more | minimax-m3 (71), beam-free (64), nemotron-3.5-super-vl-free (37), mimo-v2.6-pro (34), 10 more | the triage records |
| 2026-12 | 199 | glm-5.3-flash (33), nemotron-3.5-super-vl-free (29), minimax-m3 (26), gpt-6-luna (14), 6 more | glm-5.3-flash (57), minimax-m3 (28), nemotron-3.5-super-vl-free (18), mimo-v2.6-pro (9), 5 more | mimo-v2.6-pro (81), nemotron-3.5-super-vl-free (56), minimax-m3 (32), glm-5.3-flash (21), 4 more | the triage records, the pass ledger for 85 rounds |

## Keeping it current

Every round's settle writes the models of its passes to the council's pass ledger, so the log is not retyped: the council's `ai-log.py` prints the table above from that ledger and the round records, and the table is pasted in at each update. The phases are written by hand from the council's decision log, one phase per stretch of work.

---

## Ongoing log format

Each new session should be appended in this format:

```
**YYYY-MM-DD**
Model: [model name and variant]
Work: [what AI generated or assisted with — be specific]
Human decision: [what the architectural vertex decided, accepted, rejected, or changed]
```

If a session involved contested findings resolved by GPT-4 tie-breaker, note that explicitly.

---

*Maintained by Scott Romack (Mus.llc). Questions about any specific session: scott.romack@gmail.com.*
