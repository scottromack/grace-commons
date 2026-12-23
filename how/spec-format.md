---
title: Spec Format
nav_order: 4
has_toc: true
toc: true
---

# Spec Format

<details markdown="block">
<summary>Table of contents</summary>
1. TOC
{:toc}
</details>

> The canonical reference for the shape of a Grace Commons spec. Every grounded atom in the library conforms to the shape enumerated here. This document is the authoritative source for what sections a spec must contain, what each section is for, and which sections are required versus optional. The drafter agent in the council reads from this document; future contributors — human or AI — derive a complete spec by following it.

---

## Three reading tiers

Every Grace Commons spec is written for three audiences simultaneously, and each section belongs to exactly one tier:

- **Tier 1 — Summary (anyone).** Plain language. Zero unexplained jargon. Every acronym spelled out and defined at first use, except the short common-acronym whitelist (see Authoring conventions). No assumed vocabulary. A non-engineer with domain knowledge (a compliance officer, a clinician, a product manager) should be able to read the Summary and understand what the pattern does, what it guarantees, and when they would use it. The formal layer carries the precision; the Summary carries the accessibility.
- **Tier 2 — Main text (technical readers).** Intent, state machine, action wiring, invariants, examples, edge cases. Can use domain and engineering terms, but every term that is not everyday English must be defined inline at its first appearance in the spec. Acronyms must be spelled out at first use globally — not just in the Summary, but anywhere they first appear in the document — except the short common-acronym whitelist (see Authoring conventions). "Emergent invariant" must be defined the first time it appears; so must GRID, EOS, HIPAA, PCI DSS, and every other initialisation or term-of-art. The main text is complete and defended; the formal layer can supersede it for precision but does not replace it for human communication.
- **Tier 3 — Formal models (experts only).** Rocq proofs, and the Alloy and TLA+ models still in the library. Dense and tight. Readers at this tier are expected to bring the vocabulary. These files are companions of the canonical spec, kept in its folder's models folder (`atoms/models/`), not sections within it.

This three-tier discipline reflects the library's core bridge principle: the same canonical artifact must serve the compliance officer and the formal-methods engineer. Tier 1 is the bridge to the first; Tier 3 is the bridge to the second; Tier 2 is the shared crossing.

---

## Purpose and scope

The Grace Commons library expresses every pattern in GRACE, a small domain-specific language in controlled English, with a fixed set of named sections in a fixed order. Section names are load-bearing — they signal to humans and AI readers what kind of content lives where, and they let the pressure-testing methodology (GRID structural completeness, EOS conceptual independence, Linus adversarial scrutiny) operate against predictable structure. Deviations from the canonical shape are review findings, not stylistic choices.

This document does not duplicate the methodology — see [`pressure-testing.md`](./pressure-testing.md) for what each pass checks. It enumerates the *containers*; the methodology checks the *contents*.

The [Glossary](./glossary.md#atom-bond-app-ground-rules) says what an atom, a bond and an app are. The shapes:

1. **Atom shape** — a freestanding concept's specification. Specification does not name another atom. Files live flat in `atoms/` (`atoms/<name>.idd`); classification is derived, not a folder (see [`atoms/_TAXONOMY.md`](../library/atoms/_TAXONOMY.md)). A file in a pattern folder whose name starts with `_` is a helper, not a pattern; `index.md` is the folder's page, as `index.html` is; a pattern's `.hist.md` is the pattern's own; and a folder, such as `models/`, needs no `_`.

The regulated overlay is no third shape: every pattern carries Generation acceptance, regulated or not. The overlay adds one optional Examples subsection, *Regulated adversarial scenarios*, owed by a pattern whose acceptance bar an external evaluator sets (the section titled *Regulated-pattern conventions* in [`pressure-testing.md`](./pressure-testing.md)).

### Atoms are stored flat; classification is derived

*The axes question — resolved (2026-06-08).* The Grace Commons categories began as folders that deliberately mixed conceptual axes — some behavioral (temporal), some regulatory (compliance), some tier-of-difficulty (productivity primitives), some structural (resource-lifecycle). That mixing is now resolved structurally rather than by re-cutting folders: atoms are stored flat, cross-cutting classification (regulated, security, standards) is **derived** from the bond graph as overlays, and `domain` is the single intrinsic, EOS-gated axis. The earlier discipline — defer the structural cut until content forces it, rather than relocate the same confusion under new labels — is exactly what made the derivation trustworthy when the cut finally came: the usage-derived taxonomy ([`atoms/_TAXONOMY.md`](../library/atoms/_TAXONOMY.md)) reads classification off a reviewed substrate (the bond graph) instead of guessing one folder per atom. The same posture pressure-testing applies to atoms holds one level up — and here it paid off as a derivation that needed no relabeling.

---

## Every visual has a plain text source

**Every visual representation has a plain text source. The text is canonical. The visual is a view.** Diagrams, models, entity maps, flow charts — all are generated from the spec, not maintained alongside it. A diagram that exists independently of its plain text source is an artifact waiting to drift. The failure mode is familiar: a Lucidchart box-and-arrow drawing becomes the de facto spec, nobody knows if the system still matches it, and the drawing is too far from the code to verify. In the Spec Layer, diagrams are rendered from text the same way code is compiled from spec — on demand, from the canonical source, never hand-maintained in parallel.

Exploration can be multimodal. Truth must be textual. Sketch in anything. Canonize in text.

---

## Ownership seam with the Execution Contract

Two core documents describe a Grace Commons spec, and every rule about specs lives in exactly one of them. **This document owns the containers**: which sections exist, what each is for, their required order, the shapes, and the three reading tiers. **The Execution Contract owns the runtime semantics of section contents**: what each section means to a conforming implementation — how it compiles, what it obligates at runtime, and what state an app may carry ([`execution-contract.md`](../library/execution-contract.md)). Where a subsection here states what content must be present (a container question), the Contract states what that content means when lowered (a semantics question). No rule is stated in both documents. A rule that appears in both is a finding against whichever statement is not the owner's — this seam was assigned 2026-06-10 precisely because app-state semantics had come to be claimed by both documents at once, and the two claims had diverged.

**The Contract's mapping tables are the SSOT bridge.** The Contract's two section-mapping tables — atom section → compilation target, and spec section → test type — are the canonical record of the correspondence between this document's section names and the runtime, together with the section-name classification that accompanies them there (the section titled *Section-name classification* in `execution-contract.md`). This document never restates that correspondence. A section renamed or added here without a corresponding classification entry there is silent drift — the same failure class as a mirrored library-state count — and the section-name lint check specified alongside the Contract's classification exists to catch it mechanically.

**Merge the view, not the source.** If a single unified "language reference" spanning containers and semantics is ever wanted, it is generated as a projection of this document and the Contract — text-canonical / views-derived, the library's own diagram discipline (the section titled *Every visual has a plain text source* above) applied to its own documentation. The two sources do not merge: they serve different audiences (drafters versus implementers) and change at different rates, and a merged source would bury the human-bridge material in runtime semantics.

### Where a rule lives

A pattern's rule has two homes. A rule only that pattern needs, its own seams among them, stays on its pattern. A form that repeats across patterns is flagged and counted on the [Watch list](../essays/watch-list.md), under the rule in [`GRACE-lang.md`](./GRACE-lang.md) Section 18; at five patterns (the table titled *Thresholds* in [`method.md`](./method.md)) it is stated once in the Execution Contract, and every pattern that carries it cites it and deletes its copy. An app is its picks, its own seams and its citations: the sharing is by relocation into the one shared contract, never by minting a new atom or component. The three entries that say the parts are the paragraph *One home for a shared obligation*, moved to [`execution-contract.hist.md`](../library/execution-contract.hist.md) with the contract's history, the Watch list note in [`GRACE-lang.md`](./GRACE-lang.md), and the entry *No abstraction without recurrence* in [`pressure-testing.md`](./pressure-testing.md); none of their rules is restated here.

```
  a rule in a pattern
          |
          v
  only this pattern needs it? --yes--> stays on its pattern
          |                            (its own rules, its seams)
          no: it repeats
          v
  Watch list counts it   1 . 2 . 3 . 4 . 5
                                         | at five (method.md, Thresholds)
                                         v
  +------------------------------------------+
  |  EXECUTION CONTRACT: stated once         |
  |  one rulebook, shared by every pattern   |
  +------------------------------------------+
     ^ cites  ^ cites  ^ cites  ^ cites  ^ cites
     atom     atom     comp     comp     ... (300+)

```

---

## Atom shape

Reference examples: [`atoms/task.idd`](../library/atoms/task.idd) for the simplest shape; [`atoms/actor-identity.idd`](../library/atoms/actor-identity.idd) for a regulated atom, with the overlay's Examples subsection.

### Required sections, in order

The table titled *Heading tables* owns each heading's name, level, order and requirement, in the rows whose shape is atom; this list says what each holds.

1. **Frontmatter** (Jekyll: `title`, `id`, `audience`, and `recordless: true` on an atom that holds no records, which the taxonomy reads: the Execution Contract, the section titled Two kinds). Drives site rendering. No `nav_order` is required: the site lists patterns by its own index.

2. **Title.** The atom's name as an H1. No summary blockquote follows it: the Summary (item 3) is the one-paragraph summary of what the atom is, what responsibility it isolates and what its load-bearing contribution to a composing system is, and a blockquote above it would say it twice.

3. **Summary.** *(Done specs only — write the Summary as part of grounding confirmation, when the spec is stable enough to anchor from.)* **Tier 1 — plain language for anyone.** 3–6 sentences answering: what is this, what does it do, and what does it guarantee? Zero unexplained jargon. Every acronym spelled out and defined inline at first use, except the short common-acronym whitelist (see Authoring conventions). Every technical term that is not everyday English — including "invariant", "state machine", "bond", "atom" — defined in plain language the first time it appears in the Summary. The formal layer and the main text carry the precision; the Summary carries the accessibility. A Summary that a non-engineer with domain knowledge cannot read without a glossary is a Pass 1 finding.

4. **Intent.** Several paragraphs of prose explaining the business or regulatory problem the atom addresses, why that problem recurs across domains, and what the atom does and does not commit to. The Intent must be testable — falsifiable by observable behavior of an implementation. This is GRID's Intent node.

5. **Structure.** The atom's obligations, as rules, in these subsections:

   - **Identity model** — what identifies an instance of the atom's primary record. State explicitly whether identity is an opaque system-generated id (the usual answer) and which fields are immutable properties set on the creating action. Never use a content field (description, name, reason) as identity. Identity model precision is the single most common Pass 3 finding when missing.

   - **State** — the declared states and the rules over them: every state named, the terminal states named, what each record carries in each state. What changes a state, and under what condition, is stated by the Operations rules that change it. This is GRID's State node.

   - **Capability requirement** — what the deployment supplies, such as the clock reading at the seam, an id source, a database or a settable bound, each with the rule the deployment sets it by.

   - **Operations** — a signature block, one signature per action: its inputs, an `answers` line and a `refuses` line naming every rejection reason, in the signature form [`GRACE-lang.md`](./GRACE-lang.md) declares. Then the `Operation` rules: which condition answers which refusal, what each action records or changes, and what it answers. A decision table may stand beside the rules as a reader's aid, each row citing the rule that owns it — a table is a completeness argument, which a list of rules does not make on its own. This is GRID's Flow, Decision, Behavior and Feedback nodes.

   - **Invariants** — each `- **Invariant N — Descriptive name.**`, then a fence of its `Invariant N.M` rules. Named descriptively first, then numbered; never letter-prefix codes (no Invariant A.1, B.2). A deleted invariant keeps its number through a `Deleted:` line naming the owner, in the pattern's file until the pattern is done and then under *Deleted rules* in its history file (GRACE-lang Hard invariant 25). Each invariant holds across every reachable state of the atom; together they are what an implementation must produce records to prove. This is GRID's Proof node.

   - A policy family the atom's inputs need, as an unplaced heading after the placed ones — Task's *Description policy* is the worked example.

6. **Examples.** A happy-path walkthrough and at least one rejection-path walkthrough using concrete values. Examples expose what the actions actually look like in use; happy-path-only examples are a Pass 3 finding.

7. **Generation acceptance.** What a derived implementation must produce, in *Conformance checks* and, where the atom has them, *External checks* — the structure and the records-alone bar the section titled *Regulated-pattern conventions* in [`pressure-testing.md`](./pressure-testing.md) owns, which every spec carries.

8. **Non-goals.** Out-of-scope responsibilities named explicitly, each pointing at the composing pattern or external mechanism that owns it, by link, with `*(forthcoming)*` if the referenced pattern hasn't landed yet.

9. **Edge cases.** The hard cases the atom handles — in scope, each with the rules that handle it. Omitted when there are none. The families the table places come first, in its order; a case the table does not place is an unplaced heading after them.

10. **Composition notes.** The obligations this atom puts on a composing pattern, one labelled rule each (`Composition note 1`). The patterns that compose it are the Roadmap's and the graph's to list, not this section's.

10a. **Needs** and **Offers** *(optional)*. What the atom needs of another atom and what it offers one, each a `Term need <kind>:` or `Term offer <kind>:` line of a bond kind [`bonds.md`](../library/bonds.md) states, its fields typed by the words of [`shared-vocabulary.md`](../library/shared-vocabulary.md); a line names a kind and never the atom that meets it, so an atom names no other atom (Scott, 2026-11-23 5:17 and 5:19 PM Central; unit `bonds: the fifty`). [`bonds.md`](../library/bonds.md) owns the line form and when a need meets an offer; `tools/grace/check.py` reads both sections. A contract an atom needs of a system that is not Grace's stands under Needs too, as a `Term contract need <contract>:` line naming a contract [`contracts.md`](../library/contracts.md) states. An atom with a journal need names what each record it appends carries.

11. **Terms.** The spec's registry — the `Term` lines listing its actors, records, record verbs, value sets, bounds, cadences, qualifiers and terms — and *Vocabulary*, one `####` term entry per name a bracket marker lands on: the reader's copy of that name's declaration (the section titled *The term entry* below).

12. **Standards references.** The regulatory or industry standards the atom's invariants satisfy or contribute toward, with section anchors where applicable. Cite only standards that genuinely apply at this layer; frame standards that belong to a composing pattern as the composing pattern's obligation.

13. **Status.** One line: exactly one token of the canonical status grammar, then `— see the Ledger.` The section titled *What DONE means* in [`pressure-testing.md`](./pressure-testing.md) owns the token forms and their semantics; this document requires only the container (`## Status` section, token-first line). The token is derived from the Ledger and the linter refuses disagreement.

14. **Ledger.** The countable record of the pattern's health, in a fenced block with a fixed grammar the linter parses (the section titled *Where the journey gets recorded* in [`pressure-testing.md`](./pressure-testing.md)): `status:` (identical to the Status token), `formal:` (the model files and their verification date, or why none applies), `last gate:` (the last round's date, its name, kind and frozen commit, and its foundational count), one `foundational:` line for each foundational finding of that round (its date, the round's name and the finding), `retired labels:` (how many labels the page has retired, counted from the `Deleted:` lines of its history and its page, with the history linked), and `open:` — one line per open finding, `id · class · where · defect → fix`, ids date-based, or `open: none`. A closed finding's line is deleted; that it existed is in git.

15. **Decisions.** Directional changes only — the turns a future reader must know the pattern took, each `- **date — title.** *Chose:* … *Over:* … *Because:* …`. The test is whether the pattern would be a different pattern had it gone the other way. Everything smaller lives in the commit that made it; the section may have no entries. The entries live in the pattern's history file (`<name>.hist.md`, under its `## Decisions` heading), and the pattern's own `## Decisions` section is that heading and one line pointing there, so a reader of the pattern does not read them (unit `library: the Decisions block moves to the history file`, Scott 2026-11-16 7:08 AM Central, "YY"). The narrative history these two sections replaced — the per-round Lineage notes — lives in `git log -- <file>`.

---

## The term entry

Every term the registry declares has an entry under `## Terms`: a `####` heading, then fields, one to a line, written `Name: value`, then the rules that stand with the term. The `Term` declaration owns the definition and the entry is the reader's copy of it ([`GRACE-lang.md`](./GRACE-lang.md) Force 25 through 27); an entry that states an obligation the declaration does not is a defect in the card. `Kind` says which of five things the entry is, and the other fields say what it belongs to and how it is spelled. Counted on 2026-11-14 over the 62 patterns: 1,305 entries, 1,304 of them with a `Kind`.

What the word names is said once, in its `Term` line, so a term entry carries no prose paragraph (the maintainer, 2026-12-06, 12:04 AM and 1:38 PM Central, on Task's term-entry cut: "WHY, examples, and NOTEs are fine"). A WHY, an example and a `NOTE:` that says why or points to another rule stay where the method already allows them; a sentence that says what a rule does is a rule, written in the term's family. `tools/linter/lint.py` reads a prose paragraph in a term entry as `O-term-prose`, on a new page and on a changed one; a page whose term cut has not yet landed is listed once by `O-term-prose-pending` (advisory) until its cut takes it off the list.

| Field | What it says | Required with | Also found with |
|---|---|---|---|
| `Kind` | which of the five kinds the entry is | every kind | |
| `Field of` | the Type the field belongs to | Field | |
| `Parameter of` | the operation, or the operations, the parameter belongs to | Parameter | |
| `Member of` | the value set the member belongs to | Member | |
| `Projection` | the spelling the term takes where a record or a call carries it: a field's name, a parameter's name, a member's token | Field, Parameter, Member | Type (11 of 40) |
| `Role` | what a member is in the pattern's answers, one value of the closed value set of `Outcome`, `Rejection` and `Scope`; a Member that is not something in the pattern's answers, such as an audit event kind, a quorum rule or a holding state, carries none | | Member |
| `Wire` | `pinned`: the Projection is a literal the wire fixes | | Member (1 of 472) |

| Kind | What it means | Entries |
|---|---|---|
| Type | a record or a value the pattern declares | 40 |
| Field | a field of a Type, whether the database stores it or the pattern computes it at each read; an entry whose value is computed says so in its definition and takes no other kind | 410 |
| Member | one member of a value set the pattern declares, such as an outcome or a rejection | 472 |
| Operation | an action or a query the pattern declares; it carries no field beside `Kind` | 296 |
| Parameter | an input an operation takes | 86 |

Where the patterns differed and no rule decided, the maintainer ruled (2026-11-14): a Member carries a Projection, and Role stands with a Member only and takes one of three values; the patterns that do not yet keep to it are cured as each next reopens. The linter's `O-term-kind` advisory reads these two tables and reports an entry with no `Kind`, a kind outside the five, or a field the entry's kind neither requires nor lists; it is advisory because a done pattern is not edited for it.

---

## Heading standard

A spec's headings are its structure. Each heading is an element and its level is its nesting, so a reader — or a tool — knows the address of a fact before opening the spec: the section, the family inside it, the rule. The table titled *Heading tables* is the one owner of every heading name, level, parent, order and requirement for a spec rewritten in GRACE lang, and the table titled *Rule families* the one owner of the standard label families; the numbered lists above describe what each container holds. `tools/linter/lint.py` reads these tables directly (`H-heading`, and `W-stale-census` for the families), as `tools/grace/cites.py` reads *Rule families*, so a heading renamed or a family promoted here is renamed or promoted for the instrument in the same edit.

**Levels.** `#` is the spec's name, once. `##` is a row of the table with no parent. `###` is a row whose parent is the `##` above it, or an *unplaced* heading where that parent admits one. `####` is free: it nests under a `###` and carries whatever that `###` holds — a term entry under `Vocabulary`, a step block under `Action wiring`, a scenario under a worked example. No other level carries meaning.

**Order.** Rows appear in table order. Inside a parent, the unplaced headings follow every placed one, in alphabetical order — compared case-insensitively, letter by letter, punctuation ignored and a space sorting before any letter. Alphabetical is the interim order for what the table does not place; ordering them by importance is the stated upgrade, and it changes this paragraph and nothing else. `Examples` is the one parent whose children keep the author's order, because a walkthrough reads first. Order carries no normative meaning (`GRACE-lang.md` Timing 13).

**Required.** `yes` — the heading is present. `when done` — present once the Status token is `done`. `no` — present only when the spec has something to put there. A required heading that the spec cannot fill is a finding against the spec, never a reason to drop the row.

### Heading tables

One table, one row a heading, the shape that carries it first. A heading a row names for both shapes is two rows, one a shape. The rows whose shape is `atom tree` are the tree order's (the section titled *The tree order* below); a pattern whose first `##` heading is `What it is` is read against them, and every other pattern against the rows of its section shape. The rows whose shape is `app` are an app's headings (`library/apps/<app>/index.md`, the section titled *App model* in `execution-contract.md`); the Execution Contract classifies each of them in its section titled *Section-name classification*, and no pattern is read against them.

| Shape | Heading | Level | Inside | Required | Unplaced children |
|---|---|---|---|---|---|
| atom | Summary | 2 | | when done | no |
| atom | Intent | 2 | | yes | no |
| atom | Structure | 2 | | yes | yes |
| atom | Identity model | 3 | Structure | yes | no |
| atom | State | 3 | Structure | yes | no |
| atom | Capability requirement | 3 | Structure | no | no |
| atom | Operations | 3 | Structure | yes | no |
| atom | Invariants | 3 | Structure | yes | no |
| atom | Examples | 2 | | yes | any order |
| atom | Generation acceptance | 2 | | yes | yes |
| atom | Conformance checks | 3 | Generation acceptance | yes | no |
| atom | External checks | 3 | Generation acceptance | no | no |
| atom | Non-goals | 2 | | yes | yes |
| atom | Edge cases | 2 | | no | yes |
| atom | Atomic writes | 3 | Edge cases | no | no |
| atom | Clock dependence | 3 | Edge cases | no | no |
| atom | Clock semantics | 3 | Edge cases | no | no |
| atom | Concurrency | 3 | Edge cases | no | no |
| atom | Indeterminate outcome | 3 | Edge cases | no | no |
| atom | Retention asymmetry | 3 | Edge cases | no | no |
| atom | String policy | 3 | Edge cases | no | no |
| atom | Composition notes | 2 | | yes | no |
| atom | Needs | 2 | | no | no |
| atom | Offers | 2 | | no | no |
| atom | Terms | 2 | | yes | no |
| atom | Vocabulary | 3 | Terms | yes | no |
| atom | Standards references | 2 | | yes | no |
| atom | Status | 2 | | yes | no |
| atom | Ledger | 2 | | yes | no |
| atom | Decisions | 2 | | yes | no |
| atom tree | What it is | 2 | | yes | no |
| atom tree | What it keeps | 2 | | yes | any order |
| atom tree | What people do | 2 | | yes | any order |
| atom tree | Every action | 3 | What people do | no | no |
| atom tree | What is and what should never be (Invariants) | 2 | | yes | any order |
| atom tree | When something happens | 2 | | no | any order |
| atom tree | Atomic writes | 3 | When something happens | no | no |
| atom tree | Concurrency | 3 | When something happens | no | no |
| atom tree | Indeterminate outcome | 3 | When something happens | no | no |
| atom tree | While something is so | 2 | | no | any order |
| atom tree | Clock dependence | 3 | While something is so | no | no |
| atom tree | Clock semantics | 3 | While something is so | no | no |
| atom tree | Retention asymmetry | 3 | While something is so | no | no |
| atom tree | String policy | 3 | While something is so | no | no |
| atom tree | Optional | 2 | | no | any order |
| atom tree | Needs | 2 | | no | no |
| atom tree | Offers | 2 | | no | no |
| atom tree | Left to others | 2 | | yes | any order |
| atom tree | Example | 2 | | yes | any order |
| atom tree | Source | 2 | | yes | no |
| atom tree | Proof | 2 | | yes | no |
| atom tree | Generation acceptance | 3 | Proof | yes | no |
| atom tree | Vocabulary | 3 | Proof | yes | no |
| atom tree | Status | 2 | | yes | no |
| atom tree | Ledger | 2 | | yes | no |
| atom tree | Decisions | 2 | | yes | no |
| app | What it is | 2 | | yes | no |
| app | Jobs | 2 | | yes | no |
| app | Atoms | 2 | | yes | no |
| app | Bonds | 2 | | yes | no |
| app | The app's permission need | 3 | Bonds | no | no |
| app | The app's checks and answers | 3 | Bonds | no | no |
| app | Glue | 2 | | no | no |
| app | Actions | 2 | | yes | no |
| app | Connector | 2 | | no | no |
| app | Status | 2 | | yes | no |

The rule families the corpus files as edge cases — `Atomic writes`, `Clock dependence`, `Clock semantics`, `Concurrency`, `Indeterminate outcome`, `Retention asymmetry`, `String policy` — are rows under `Edge cases` in both shapes, so one family has one address whichever shape carries it; a prose edge case is an unplaced heading after them. A heading that names the same thing as a row takes the row's name. Which of them are standard label families, and what each of those means, is the table titled *Rule families* below; the rest are promotion candidates (`GRACE-lang.md` Standard label 4), and each carries the meaning of its heading (Standard label 3).

- `Clock dependence`: *whether, and under what condition, a guard's decision may depend on the current clock reading* (the maintainer's ruling of 2026-09-15, council read 75).
- `Clock semantics`: the family `Clock dependence` was cut out of on 2026-09-15; it "answers at least five questions", and `Clock dependence` is "the first" (council read 75).

### Rule families

A rule's label names its family, which is the heading's own words where they agree and the family's where they differ: the heading *Identity model* carries the label `Identity 1`.

The standard label families: a rule's label names its family, the family names the heading the rule sits under, and the family carries the meaning below, stated here once (`GRACE-lang.md` Standard label 1, Standard label 8). A specification does not redeclare one (Standard label 2). A family missing from this table is not standard: it carries the meaning of its heading (Standard label 3), and at three specifications (the table titled *Thresholds* in [`method.md`](./method.md)) it stands as a promotion candidate, which `tools/grace/cites.py --drift` counts and the maintainer decides (Standard label 4 through 7). The shape is the heading table that places the heading; a row's order carries nothing, since a family's position is its heading's row in the table above (Standard label 9, Standard label 10). The first seventeen rows moved from the grammar's `Term standard label family` line at GRACE-lang v0.72.

| Family | Heading it labels | Shape | Meaning |
|---|---|---|---|
| Identity | Identity model | atom | what identifies a record |
| State | State | atom | what the spec holds |
| Operation | Operations | atom | one action's rules |
| Invariant | Invariants | atom | a property of every reachable state |
| Check | Conformance checks | both | an acceptance check |
| External check | External checks | both | a check needing evidence the records do not carry |
| Non-goal | Non-goals | both | what the spec does not do, and who owns it instead |
| Composition note | Composition notes | both | an obligation on a composing pattern |
| Capability requirement | Capability requirement | both | what the deployment supplies |
| Retention asymmetry | Retention asymmetry | both | how a spec answers where a record outlives the audit events that attest it |
| Concurrency | Concurrency | both | the hard case of calls that overlap, and the rules that handle it |
| Action wiring | Action wiring | both | the flow of an action that calls other atoms |
| Composition state | Composition state | both | state that belongs to no single atom |
| Housekeeping | Housekeeping | both | the leg running outside every invocation whose output nothing awaits |
| Verdict | Verdict | both | how a verification read resolves the evidence it reads into its answer |
| Composes | Composes | both | an atom's role in a bond |
| Wiring decision | Wiring decision | both | the decision a wiring exists to make, and the wiring the decision rejects |
| Audit arm | Audit arm | both | how a pattern maps the audit substrate's rejection taxonomy at its own boundary |
| Reconciliation | Reconciliation | both | the leg running outside every invocation whose output something awaits within a promised window |
| Scope vocabulary | Scope vocabulary | both | the scopes a pattern defines for its Permissions instance, and which action each gates |
| String | String policy | both | how a spec compares, reads and bounds a string input |

### Retired heading names

A name below is the row's name under an older spelling or an older shape. A migrated spec that carries one carries a second name for one thing, and `H-heading` reports it; so does a heading that differs from a row's name only by a plural. The list grows when a ruling renames a heading, and a synonym nobody has ruled on is a reader's finding, not the instrument's.

| Retired name | Row |
|---|---|
| Capability requirements | Capability requirement |
| Configuration | Capability requirement |
| Instance capability requirement | Capability requirement |
| Instance capability requirements | Capability requirement |
| Primitive policies | Primitive policy |
| Record checks | Conformance checks |
| The load-bearing wiring decision | Wiring decision |
| String input policy | String policy |
| Indeterminate outcomes | Indeterminate outcome |
| Standards | Standards references |

---

## The tree order

Every pattern moves, one at a time, from the section shape above to the tree order: the rough draft's headings ([`rough-draft.md`](../essays/rough-draft.md)) filled out, one branch for each action, and each name declared where it is first used. The maintainer approved the shape on 2026-11-18 on a trial layout of Tenure ("Yes this is WAY better"; "mirror the rough draft we started with just filled out"), and `working-ideas/tenure-tree.md` in the repository, which the site does not publish, is the model. The order of the headings, both shapes:

**What it is**, **What it keeps**, **What people do** (an `### Every action` branch, then one `###` branch for each action), **What is and what should never be (Invariants)**, **When something happens**, **While something is so**, **Optional**, **Left to others**, **Example**, **Source**, **Proof**, then **Status**, **Ledger** and **Decisions**, the Ledger and the Decisions each folded (below).

The rows of the table titled *Heading tables* whose shape is `atom tree` own each heading's level, parent, order and requirement. A pattern is in the tree order when its first `##` heading is `What it is`; until its reorganisation it keeps the section shape, and both shapes are canonical while the sweep runs. A pattern changes shape only by the unit that reorganises it, and that unit changes the order and the sentences of the standard forms ([`GRACE-lang.md`](./GRACE-lang.md), the section titled *Standard sentences*) and nothing of the meaning: every label, every rule's obligation, every term entry, every signature and every case stays.

### The jobs each section does

Each fact about a pattern is stated once, in the section whose job it is (the maintainer, 2026-11-21, "you must now remove 90% of the overlap"; "What is and what should never be (Invariants)", "This reads well to ALL and puts Invariants and negative Invariants together"; "Yes good idea about history collapse").

- **What it is** says what the pattern is and does, in plain sentences. **WHY**, the folded block under it (folded by default), says only why the shape recurs, why each load-bearing decision is so, and what the pattern leaves to others; it restates no effect What it is states. A sentence of the WHY that says again what a stamp, a hold or a refusal does is cut.
- A **`Term` line** defines the name. Its **term entry** carries its fields and its rules and no prose paragraph; an example, or a `NOTE:` that says why, is all it adds, and it repeats nothing the line states (the section titled *The term entry*).
- A **case table** is the action's rendering of its rules, one row for each case, and stays; a check keeps its rows true to the rules they cite (`tools/linter/lint.py`, `Y-case-row`).
- An action's **example bullets** show one call each. The **Example** section is one short story that repeats no bullet.
- **What is and what should never be (Invariants)** is one `##` section, in both tree shapes: first the invariants that say what the records hold in every reachable state, then those that forbid an act. A rule keeps its number and its text.
- The **Ledger** and the **Decisions** are each folded the way the WHY is: `<details markdown="block">` around the section, its `<summary>` holding the heading as an `<h2>`, `<h2 id="ledger" style="display: inline-block; margin-left: 1.5rem;">Ledger</h2>` and `<h2 id="decisions" style="display: inline-block; margin-left: 1.5rem;">Decisions</h2>`, the fenced block unchanged inside. A reader of the pattern sees a closed fold; the tools find the section by either form of the heading.
- **The order of a sentence's parts.** The words of free text stay free; the order of a sentence's parts is fixed (the maintainer, 2026-11-22, "for the 10% prose we can't lock down or we will loose flexibility for the uncommon cases but we can enforce strict ordering that will help AI knowing where to looks"; "Yes — adopt that order"). A WHY sentence says its point first, then its reason (`because …`), then who decided it and when, in a parenthesis that closes the sentence. A `NOTE:` or `UX:` line names what it is about first, then what it says. The rules already keep this order (GRACE-lang.md, Term statement shape); this rule says so once for free text. `tools/linter/lint.py` reads two signals as `P-part-order`, advisory: a sentence that opens with its reason, and a parenthesis naming a person and a date that stands mid-sentence; the NOTE's order is not read, since nothing measures it yet. The warning becomes a finding when it reads clean across the corpus.

### Where each section goes

Nothing is dropped: every line of a pattern in the section shape lands in one row below.

| In the section shape | In the tree order | How |
|---|---|---|
| Frontmatter, Title | the same | unchanged |
| Summary | What it is | the opening prose, the same Tier 1 rule |
| Intent | What it is | after the Summary, in a folded block whose summary line is WHY |
| Identity model | What it keeps | each Identity rule after the term entry of the field the rule rules over, or of the record where the rule rules over the record |
| State | What it keeps | each record's Type entry, then the record's Field entries, then the State rules |
| A `Term` line and its term entry | where the name is first used | a record's and a field's under What it keeps, an action's and its answers' in the action's branch, a setting's under Optional, any other where its first rule stands |
| Operations | What people do | one `###` branch for each action, in the order of the signature blocks: the action's term entry (`Kind: Operation`) under the branch's heading, then its signature, its Operation rules, its rows of the decision table and its answers' term entries at `####`, then the action's own examples; the rules and rows that cover several actions go under `### Every action` |
| Invariants | What is and what should never be (Invariants) | one section: the invariants that say what the records hold in every reachable state first, then those that forbid an act (`MUST NOT change`, `MUST NOT remove`, `MUST NOT reuse`); numbers and rule text unchanged |
| Edge cases | When something happens, While something is so, or Optional | a case an event sets off (Atomic writes, Concurrency, Indeterminate outcome, a handover) under When something happens; a case of a standing condition (Clock dependence, Clock semantics, Retention asymmetry, String policy) under While something is so; a case of a setting under Optional; each keeps its heading at `###` |
| Capability requirement | Optional | the rules, then the settings' Terms and their NOTE lines |
| Non-goals | Left to others | the block, then its owners' NOTE line |
| Composition notes | Left to others | after the Non-goals |
| Needs, Offers | the same | unchanged, before Left to others |
| Examples | Example | the scenes in the author's order; an action's rejection paths go to that action's branch; *Regulated adversarial scenarios* stays a `###` here |
| Standards references | Source | with what the pattern inherits from |
| Generation acceptance, Conformance checks, External checks | Proof, `### Generation acceptance`, then `#### Conformance checks` and `#### External checks` | unchanged |
| Terms: the category lines (`Term actors:` and the rest) and the registry's link lines | Proof, `### Vocabulary` | unchanged |
| Status, Ledger, Decisions | the same, last | Status unchanged; the Ledger and the Decisions each folded, as the section titled *The jobs each section does* gives |

A family the table titled *Rule families* does not list (a policy family such as Task's *Description policy*, or a step block) keeps its own heading at `###` under the tree heading its rules answer to: a policy on a stored string under While something is so, a policy on an input under the action's branch.

### The parser reads by form

The parser reads each entry by its form, not its position (the maintainer, 2026-11-18: "should the parser be that brittle?"; `GRACE-lang.md` Timing 13 and Hard invariant 15 already forbid reading meaning from order). A rule is read by its label and its fence, a term entry by its heading and its `Kind:` line wherever the entry stands, a signature by its form, a Check by its label, a Non-goal's owners by the line `NOTE: the owners —`, a case by its table row, and the Summary by the opening prose of What it is. A label names its family ([`GRACE-lang.md`](./GRACE-lang.md), Term label family): on a pattern in the section shape that family is the heading the rule sits under, and on a pattern in the tree order a family the table titled *Rule families* lists names the rule wherever the rule stands, so an Identity rule after a field's term entry is still `Identity 3`. `tools/grace/ir.py` reads a pattern in either shape to the same rules, terms, term entries, signatures, checks, Non-goals with their owners, and case rows, with only their order and their line numbers changed; that equality is the receipt of every reorganisation.

---

## Cross-cutting authoring conventions — and what's not in this document

This document enumerates sections — and, as of 2026-06-11, it **owns the cross-cutting authoring conventions** every section must honor (ownership moved here from the session-bootstrap index — now `AGENTS.md`, reached via the `CLAUDE.md` shim — which carries only a pointer). [`pressure-testing.md`](./pressure-testing.md) enforces these conventions through its Pass 1 and Pass 3 questions without restating them, with one named exception: the defended-in-line *rubric* (Principle / Likely objection / Mechanism / Result) is methodology and stays owned by the section titled *Defending each claim in-line* in [`pressure-testing.md`](./pressure-testing.md) — the bullet below points there. The conventions, regardless of which shape:

- **Labels are words.** A rule's label is the name of the heading it sits under plus a number — `Non-goal 4`, `Invariant 2.3`, `record_action step 3.2` — so a reader knows where to look; never an abbreviation ([`GRACE-lang.md`](./GRACE-lang.md) Rule shape 7 and 8).
- **Three reading tiers, always.** The section *Three reading tiers* above states them once.
- **Audience.** Every pattern's front matter carries `audience: common` (a pattern for anyone's software) or `audience: internal` (a pattern Grace runs on itself); a new pattern takes `common` unless it governs Grace's own machinery, and the site's catalogs list internal patterns apart, under "How Grace runs itself".
- **Abbreviations only for named standards — and the common-acronym whitelist.** Scott, 2026-11-28 8:12 AM Central: "Yes, I would prefer to only use them for standard standards documents. They save a few bytes on a page but cost untold lookup costs." An abbreviation may appear only as the name of a published standard, law or regulation (HIPAA, GDPR, PCI DSS, ISO 8601, SHA-256, BSA), and there it is spelled out and briefly glossed the first time it appears in the document, in any section, not just the Summary. Every other abbreviation is written out in full, a standard one included: no term, heading, field or parameter is named with one, and none stands in plain prose (know your customer, not KYC; likewise anti-money laundering for AML, customer due diligence for CDD, Normalization Form C for NFC, time to live for TTL). A reader who meets an abbreviation has hit a wall, and the library's bridge principle requires a door instead. **The one other exception is a short whitelist of universally-known acronyms,** fixed by an external test rather than a reviewer's taste: an acronym is exempt only if it is a headword in a general English dictionary (equivalently, one a general-audience publication leaves undefined on first use), since those are words. The seed list is **SMS, GPS, URL, HTML, US/USA, ID, PDF, FAQ**; it grows only by amending this line under the same test, never case-by-case inside a pattern. Conversely, *glossing* a whitelisted acronym (`SMS (Short Message Service…)`) is redundant noise and is itself a finding (the linter flags it). `check.py` flags any other all-capitals token in an atom or an app as `A-abbreviation`, and keeps the list of named standards beside the whitelist.
- **Defaults, not decisions.** Every parameter, knob and binding a pattern exposes carries a sensible default that a deployment or an app may override (Scott, 2026-11-28 7:57 AM Central: "Decisions are waste, sensible overridable defaults for everything"; 8:00 AM: "Defaults removes decision points but also removes a failure point"). `*Default:* none` is not written. A default sits inside every bound the pattern states, so leaving it alone is always safe. Where safety depends on other values (retention above its floor, say), the default is chosen well clear of the bound, and the pattern's start check still refuses an override that breaks it. The clock allowance is no exception: it takes the Execution Contract's default of 1 second, which the deployment overrides at the seam (Logic confinement 18). `check.py` flags `*Default:* none` in an atom as `A-default-none`.
- **Never mint an acronym.** Never coin an acronym, initialism or short-code for a concept. Names are for humans and ids are for machines; there is nothing in between. A homegrown sigil is write-once and read-never: it saves the author three seconds and taxes every later reader with a lookup. If you find yourself reaching for initials, the name is carrying too much: fix the name, do not abbreviate it. The exceptions are the two cases the bullet above admits and no others (the name of a published standard, law or regulation, and the whitelist), and the stable id of a registry, which a machine reads and which is never a token written in prose. When in doubt, write the name out in full.
- **Complete over concise (main text).** In the main text, a section is done when it fully conveys its intent — not when it hits a line count. Brevity that loses meaning is a defect; length that preserves it is a feature. This rule does *not* apply to the Summary, where concision is the discipline.
- **Assume intelligence, not vocabulary.** Write for a smart reader who may not share your specific technical vocabulary. Define key terms inline at first use — in the Summary, in the Intent, and anywhere a term is load-bearing. The spec should teach the reader the vocabulary it needs them to know, not assume they already have it. This is the mechanism by which the library teaches itself: each spec that defines its terms consistently builds the reader's vocabulary without requiring them to look anything up elsewhere.
- Invariants named descriptively first, then numbered (never letter-prefix codes)
- Identity model explicit, opaque-id over content-field
- Action signatures explicit, with every rejection reason named. Queries with multiple legitimate outcomes use first-class result tags rather than a success-or-reject pair; the tag set is per-query — two outcomes (`permitted | denied`), three (`verified | failed-verification(reason) | not-known`), or more (`granted | revoked | expired | not-known`) — no arm or arity is mandatory beyond fitting the query's real outcome space
- **All references explicit in all directions.** Any step, invariant, or claim that depends on content defined elsewhere must name that section explicitly. Any section that defines a mechanism used elsewhere must be named by those users. Implicit "you know where to look" cross-references are a Pass 3 finding.
- **Structural-relation invariants.** When a spec declares a relation — across atoms or self-referential — its required invariants are drawn from a fixed canonical set (referential integrity, orphan-freedom, inverse consistency, acyclicity / well-foundedness), surfaced with plain-language descriptions and precise forms in the section titled *Structural-relation invariant templates* below. The governing semantics remain the methodology's Relations line (the entry *Relations* under Pass 3 in [`pressure-testing.md`](./pressure-testing.md)).
- Defended-in-line: every architectural claim follows the four-step rubric (principle, likely objection, mechanism, result) owned by the section titled *Defending each claim in-line* in [`pressure-testing.md`](./pressure-testing.md)
- Edge cases name composing patterns by link
- Standards inheritance is selective (cite what genuinely applies at this layer)

This document also does not enumerate the *content* expected at each pass. That is the methodology's job — Pass 1's GRID completeness rules, Pass 2's EOS extraction questions, Pass 3's adversarial question set. See [`pressure-testing.md`](./pressure-testing.md).

Nor does it state the runtime semantics of any section's contents — those belong to the Execution Contract per the ownership seam above (see *Ownership seam with the Execution Contract*).

---

## Structural-relation invariant templates

Most of a spec describes one record's lifecycle. But the moment a record *points at another* — a bond joining two atoms, or a record referencing its own kind — the **pointing itself** has to stay honest, and keeping it honest is no single record's own invariant. These are the small, fixed set of truth-conditions that do it: the relation-integrity primitives of the spec layer. When a spec declares a relation — its cardinality and modality, per the entry *Relations* under Pass 3 in [`pressure-testing.md`](./pressure-testing.md) — it draws its required invariants from this set rather than each author re-inventing the phrasing.

The property that defines the whole family — and the reason they live here as templates rather than as atoms — is that **a relation invariant owns no state of its own.** It is always a constraint *on a relation that some atom already declares*, so it always has a host concept. (That is the exact line that kept *acyclicity* from becoming an atom: it constrains state owned elsewhere; it owns none itself.)

| Template | What it keeps honest | When it applies | Owns state? |
|---|---|---|---|
| **Referential integrity** | Every pointer leads somewhere real — no reference to a record that isn't there. | Any reference between records. | No |
| **Orphan-freedom** | A required link is never silently left dangling; if a failure breaks it, that is surfaced and repaired within the compensation window, not ignored. | Only where a side of the relation is *mandatory*. | No |
| **Inverse consistency** | "What points at me" agrees with "what I point at" — the relation reads the same from both ends. | Any relation read from both directions. | No — the inverse is a derived index |
| **Acyclicity / well-foundedness** | A thing can't contain itself, directly or down a chain — so the structure bottoms out and can be fully expanded. | Only where the relation is *self-referential* (a record related to its own kind: hierarchies, bills-of-materials, groupings). | No — the expanded view is a derived index |

**Precise forms — the verification surface under the plain language above.** *Referential integrity:* every reference resolves to an existing record of the named atom. *Orphan-freedom* (only where a side is mandatory), stated **at quiescence** — safety (no action of this atom leaves a mandatory side unbound) plus liveness (a binding orphaned by partial failure is surfaced and reconciled within the declared compensation window), modulo declared compensation and the retention horizon — never a static "always both sides." *Inverse consistency:* the inverse direction agrees with the forward references, classified per the section titled *Composition state* in [`execution-contract.md`](../library/execution-contract.md) (derived index by default). *Acyclicity / well-foundedness* (only where the relation is self-referential — a constituent related to its own kind, directly or transitively): no record is its own ancestor under the relation's transitive closure, so the closure is well-founded and finite (a forest where single-parent, a DAG where multi-parent); the flattened / exploded view is a derived index per the section titled *Composition state* in [`execution-contract.md`](../library/execution-contract.md), and where edges carry quantities the rollup sums diamond-correctly.

These are **owned here so tooling that auto-inserts them cites one home rather than minting phrasing; the governing semantics remain the methodology's Relations line** (the entry *Relations* under Pass 3 in [`pressure-testing.md`](./pressure-testing.md)). The set is fixed but extensible: referential integrity, orphan-freedom, and inverse consistency landed 2026-06-11 (guided-tool design review, F4); *acyclicity / well-foundedness* landed 2026-06-13, routed here by the concept-recovery exercise rather than promoted to a new atom precisely because it owns no state — the State Machine atom precedent was weighed and declined (see the section titled *Concept-recovery atom backlog* in [`roadmap.md`](../log/roadmap.md)). A fifth member earns its place the same way: a relation-wide truth-condition that recurs and owns no state.

---

## When to deviate

The canonical shape is the default. A pattern may legitimately omit a section if the section is *not applicable*. A pattern may *not* legitimately omit a section because the author hasn't thought through what would go there; that's a draft-quality issue and a Pass 1 finding once the spec enters review.

A pattern in `draft` or `partially resolved` status may carry a section labeled explicitly `not-yet-drafted` so the pressure-testing rounds can act on the gap as a finding rather than missing it as silent omission. This is the discipline the drafter agent in the council uses: produce every required section or mark the section's content `not-yet-drafted`.

---

## Workflow for adding a new pattern

*(Ownership moved here 2026-06-11 from the session-bootstrap index — now `AGENTS.md`, reached via the `CLAUDE.md` shim.)*

1. **Triage.** Apply the freestanding test (does the specification name another pattern?) and confirm against EOS Pass 2. The deeper criterion: does the responsibility have its own state machine, recur across many domains, deserve its own atom?
2. **Identify the closest existing pattern.** Read it carefully; mirror its shape, vocabulary, and conventions. [Actor Identity](../library/atoms/actor-identity.idd) and [Retention Window](../library/atoms/retention-window.idd) are the references for new regulated atoms; [Task](../library/atoms/task.idd) is the reference for productivity primitives; Idempotent Reservation and Audit Trail are the references for compositions.
3. **Draft.** For regulated atoms, bake in *Regulated adversarial scenarios* and *Generation acceptance* from the first draft, and honor the cross-cutting authoring conventions owned by the section titled *Cross-cutting authoring conventions* in [`spec-format.md`](./spec-format.md) (identity model and action signatures explicit; invariants named descriptively then numbered; the rest of that list).
4. **Run the three passes in order and iterate** — GRID, then EOS, then Linus — until a complete round surfaces no new findings, per the section titled *Order and iteration* in [`pressure-testing.md`](./pressure-testing.md), which owns the round structure. The commit that lands each round records what the pass found and how it was resolved; the Ledger carries what is still open.
5. **Resolve forthcoming-links.** Any existing pattern that names the new one as `*(forthcoming)*` gets the marker removed and the reference linked. (Discovery method: search the corpus for `(forthcoming)` near your pattern's name; the commit that lands the new pattern lists what it retires.)
6. **Update the catalog surfaces — three different mechanisms.** (a) Add nothing to [`roadmap.md`](../log/roadmap.md) by hand: the pattern's own Status line is the source of its state, and the Roadmap prints it from `_data/patterns.json`, which `python3 tools/taxonomy/generate_graph.py .` regenerates. (b) Regenerate the browse-by-overlay catalog: `python3 tools/taxonomy/generate_views.py .` — this rewrites `atoms/index.md` and nothing else; atom classification is derived, never hand-edited. (`readme.md` carries no library-state snapshot by rule — see the section titled *The no-snapshot rule* in [`pressure-testing.md`](./pressure-testing.md); there is nothing to update there.)

---

## Reference: canonical examples by shape

| Shape | Canonical example | Why it's the reference |
|-------|-------------------|-----------------------|
| Atom — simplest | [`Task`](../library/atoms/task.idd) | Smallest atom |
| Atom — regulated | [`Actor Identity`](../library/atoms/actor-identity.idd) | Carries both regulated-overlay conventions |

When drafting a new pattern, additionally read the most structurally adjacent existing pattern — mirror its shape. The canonical examples above are the references for *new* patterns; existing patterns in the same category are the references for *extensions* of an established pattern family.

---

## Status.

`grounded — 2026-05-20` — first version of the canonical spec format reference. Enumerates the shapes as exercised across the grounded corpus — [`roadmap.md`](../log/roadmap.md) is the single source of truth for the corpus's current contents and counts; this document states no library-state snapshot.
