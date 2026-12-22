---
title: Demos
nav_order: 1
has_toc: false
---

# Demos

> Reference implementations — real software, hosted until 2026-12-08 and kept in `demos/` for local runs, that faithfully renders the grounded specifications in this library. The spec is the canonical artifact; the renders honor it (hand-written today, with mechanical generation the direction we're building toward). Each demo's **RECIPE** is generated from its own code by [`tools/recipe/generate_recipe.py`](https://github.com/scottromack/grace-commons/blob/main/tools/recipe/generate_recipe.py), so a demo's *description* can't drift from what the code actually contains. Click any demo, then read its RECIPE to see the exact tree of atoms and compositions it is built from.

| Demo | What it demonstrates | Tests | Hosting | Built from |
|---|---|---|---|---|
| **Beacon Clinical Research Portal** | External onboarding (invitation → party → credential), login, session-gated authorization, who may do what and who gave it, and subject / study / visit management — over a sealed, tamper-evident audit trail. Rendered again from the library on 2026-11-18; the demo restarts from its two seeded accounts whenever the machine restarts. | 454 (450 pass, 3 skipped, 1 intermittent failure, named) | Retired from hosting 2026-12-08; source kept for local runs; running proof: [todo.gracecommons.dev](https://todo.gracecommons.dev/) | [its specification](https://github.com/scottromack/grace-commons/blob/main/demos/clinical-trial-portal-bun/SPEC.md), [what is and is not tested](https://github.com/scottromack/grace-commons/blob/main/demos/clinical-trial-portal-bun/TESTED.md) |
| **Multi-Party Approval** | N-approver approval chains with all-of-N / M-of-N / one-of-N quorum rules and trailing-decision semantics, an approver in-tray, and a tamper-evident audit log. | 67 | Retired from hosting 2026-12-08; source kept for local runs; running proof: [todo.gracecommons.dev](https://todo.gracecommons.dev/) | [RECIPE](https://github.com/scottromack/grace-commons/blob/main/demos/multi-party-approval/RECIPE.md) |
| **Attributed Permissions Admin** | Attributed grant / revoke administration pairing Permissions with Actor Identity; ships a dynamic Alloy model verifying its load-bearing temporal claims. | 35 | Retired from hosting 2026-12-08; source kept for local runs; running proof: [todo.gracecommons.dev](https://todo.gracecommons.dev/) | [RECIPE](https://github.com/scottromack/grace-commons/blob/main/demos/attributed-permissions-admin/RECIPE.md) |

The Multi-Party Approval and Attributed Permissions Admin demos run on a minimal Deno / Hono / SQLite stack. The Beacon portal goes further: the *same* specs are rendered on four very different stacks — the sharpest evidence that the meaning lives in the spec, not in any one implementation. See **Beacon — one spec, four renders** below.

The **RECIPE** beside each demo is the authoritative answer to *"what is this built from?"* — generated from the code and validated against the library, so any claim about a demo (which atoms, which compositions) is falsifiable against its tree rather than taken on trust. None of these demos contains a capability its RECIPE does not list; a demo's RECIPE also names, explicitly, the compositions it does **not** contain.

---

## Beacon — one spec, four renders

The Beacon Clinical Research Portal is rendered four ways from the *same* Grace Commons specs — same compositions, same action codes, same hash-chain contract. Only the stack changes. (The four below are the demo-grade renders; the conformance validator tracks a broader inventory that also includes headless ghost renders — [`tools/conformance`](https://github.com/scottromack/grace-commons/tree/1edfe20cf63389b1f3cd9c247c61be8077d7f953/tools/conformance), retired 2026-12-22 and kept in git, owns that list, and its `agree.mjs` run enumerates the current set. Render counts cited anywhere else defer to it.)

| Render | Stack | Status |
|---|---|---|
| 1 | Bun · Hono · XTDB | **Retired from hosting 2026-12-08** (kept for local runs; running proof: [todo.gracecommons.dev](https://todo.gracecommons.dev/)) · [source](https://github.com/scottromack/grace-commons/tree/main/demos/clinical-trial-portal-bun) — rendered again from the library on 2026-11-18, and outside the byte-for-byte chain comparison below, since its audit trail seals slices of events and keeps no hash on each event. The earlier Deno · Hono · SQLite render, live at this address until then, is [retired](https://github.com/scottromack/grace-commons/tree/main/demos/clinical-trial-portal) |
| 2 | Next.js 15 · PostgreSQL · React Server Components | **Retired from hosting 2026-12-08** (kept for local runs; running proof: [todo.gracecommons.dev](https://todo.gracecommons.dev/)) · [source](https://github.com/scottromack/grace-commons/tree/main/demos/clinical-trial-portal-next) |
| 3 | Go (headless) · Python verification twin | [source](https://github.com/scottromack/grace-commons/tree/main/demos/clinical-trial-portal-go) — cross-language chain proof |
| 4 | MongoDB (headless) · mongodb-memory-server | [source](https://github.com/scottromack/grace-commons/tree/main/demos/clinical-trial-portal-mongo) — document-store proof: where Postgres-carried invariants go when the declarative layer disappears |

The payoff is the part with no shared code: a Go-produced audit chain verifies **byte-for-byte** under render 2's TypeScript canonical contract. Three languages, one canonical contract — and render 4 shows the same chain surviving an engine swap in the other direction: stored in BSON documents, re-keyed, it re-verifies under the same verifier. The total ordering that chain requires is satisfied four different ways — SQLite's single-writer lock, PostgreSQL's advisory lock, a Go mutex, and a MongoDB replica-set transaction with a unique-index fork guard — for the one invariant the [Event Log](https://github.com/scottromack/grace-commons/blob/main/library/atoms/event-log.idd) spec already states: the mechanism is per-stack, the invariant is canonical. Render 4 also carries the sharpest enforcement question — MongoDB has no foreign keys, no CHECKs, no schema-level delete discipline — and answers it with an explicit invariant → enforcer table in its [README](https://github.com/scottromack/grace-commons/blob/main/demos/clinical-trial-portal-mongo/README.md): every spec invariant survived; only the enforcement locus moved.

That byte-for-byte result is reproducible from the Go render's own verifier ([`verify.mjs`](https://github.com/scottromack/grace-commons/blob/main/demos/clinical-trial-portal-go/verify.mjs)); a separate, broader agreement check across the library's conformance renders — the Mongo render included — is a re-runnable number in [`tools/conformance`](https://github.com/scottromack/grace-commons/tree/1edfe20cf63389b1f3cd9c247c61be8077d7f953/tools/conformance) (retired 2026-12-22; git keeps it). Both are written up in [DISCOVERIES](https://github.com/scottromack/grace-commons/blob/main/log/discoveries.md).
