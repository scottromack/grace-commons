# Spec-corpus linter

The mechanical cross-reference checker for the Grace Commons spec layer — a
partial compiler for the prose. The three-pass review and the formal-model
harness verify *meaning*; this verifies the *bookkeeping* the prose has no
compiler to catch: dangling links, invariant-count drift, missing models, stale
forthcoming-markers, and dishonest counts.

It exists to move a class of "needs a careful human/Opus read" work down into
"runs in milliseconds, deterministic, exit 1 on any finding" — so the adversarial
review can spend its scarce attention on the EOS boundary judgment and the
hidden-decision hunt, not on counting invariants and resolving links.

## Run

```
python3 tools/linter/lint.py            # from repo root
python3 tools/linter/lint.py <repo>     # or point it at a checkout
```

Standard library only — no dependencies, no bootstrap, runs anywhere `python3`
does. Prints one finding per line (`path:line: [CODE] message`), a summary on
stderr, and exits `1` if any finding, `0` if clean. Suitable for a pre-commit
hook or CI gate — and as of 2026-06-11 it **is** the CI gate:
[`.github/workflows/lint.yml`](../../.github/workflows/lint.yml) runs it on
every push to `main` and every pull request.

**The built site's own link check.** `python3 tools/linter/site_links.py [_site]` reads the HTML `jekyll build` wrote and checks that every
internal link names a file the build wrote and that a `#fragment` on it is an `id` or a `name` of that page; it exits `1` and prints each dead link, and that no `id` is carried by two elements of one page (a script or a link that names it reaches the first: Live Status once filled its own heading); it exits `1` and prints each dead link and each such id.
[`.github/workflows/pages.yml`](../../.github/workflows/pages.yml) runs it after the build and before the artifact is uploaded, so a build with a
dead internal link does not deploy (unit `site: the links between pages work again`; the file-path links the site's own pages carry, `./method.md`,
were all dead for a few hours once the build stopped turning them into addresses). `test_site_links.py` pins it on a synthetic site.

**The weekly report of links to other sites.** `python3 tools/linter/external_links.py` asks each address a site page names once (a HEAD, a GET where a
host refuses it, redirects followed, one request a host a second, a plain user agent that names the project) and prints the ones that did not answer 200,
by file and line. [`.github/workflows/external-links.yml`](../../.github/workflows/external-links.yml) runs it every Monday and on request and puts the report in the
run's summary. It gates nothing, blocks no deploy, opens no issue and commits no file (unit `site: a weekly report of links to other sites`).

## Checks

| Code | What it catches |
|---|---|
| **A-dangling-link** | A relative `.md` link whose target file does not exist. |
| **B-invariant-count** | "all *N* invariants from [Pattern](path)" where *N* does not equal the real count of `**Invariant N —**` headers in Pattern. (The nine-vs-ten drift hazard.) |
| **C-model-missing / C-twin-missing** | A pattern whose Status claims a verified model (mentions `tools/harness` or a buggy twin) names a `.tla`/`.als` file that is absent from its folder's models folder, or has no `-buggy` twin there (the vacuity guard). |
| **D-stale-forthcoming** | A link whose own `*(forthcoming)*` marker decorates a pattern file that is already `done`. |
| **E-count-drift** | The latest "*NN* done patterns (*NN* done compositions)" claim in `readme.md` does not match the real file count. (Earlier dated claims are history and are allowed to be stale. `roadmap.md` is not read: it prints each pattern's state from `_data/patterns.json`.) |
| **F-invariant-ref** | A "*Pattern* Invariant *N*" cross-reference where *N* exceeds that pattern's real invariant count — the mechanical slice of the capability-provenance rule (`pressure-testing.md` section Capability provenance). Name/number *mismatches* within range stay fresh-reader Pass-2 work. A range, `Event Log Invariant 1 through 7`, is read to its last number. A tombstoned invariant still counts, wherever its tombstone stands on the page. |
| **F-range-form** | A run of labels, in any Markdown file in the repository, written other than `Family N through M` (GRACE-lang Hard invariant 29 through 31): a dash between the numbers, the family written twice or plural, *to*, a last number that does not follow the first, or a last number in another shape. The families are read from the labelled rules of the grammar and every spec, so a standard's `Articles 5–6` is not a label; code spans are scrubbed, and a repeated family after *to* is a move rather than a range. |
| **G-status-grammar** | A pattern with no `## Status` section, or whose status line does not start with one backticked token conforming to the pinned grammar: `todo`, `doing` or `done — YYYY-MM-DD` (`pressure-testing.md` section What DONE means). |
| **O-term-dangling / O-term-orphan** | On any page carrying an [`annotation.md`](../../working-ideas/annotation.md) `## Terms` registry, a `[Term]` shortcut-reference marker with no `[Term]: …` definition (dangling), or a definition no marker uses (orphan). **Opt-in by design:** pages with no Terms section are skipped, so the not-yet-converted patterns stay clean and recall grows as pages convert. Code spans and HTML comments are scrubbed; inline links `[x](…)`, reference labels `[x][y]`, footnotes `[^x]`, and definition lines are not markers. |
| **P-atomic-audit** *(advisory)* | An all-or-nothing claim (*"together or not at all"*, *"commits atomically"*) whose **same sentence** names an audit write, where the enclosing block does not acknowledge that an appended event cannot be withdrawn. The first check that polices a **use** of a constituent capability rather than a claim about one ([`pressure-testing.md`](../../how/pressure-testing.md) section Capability provenance, widened 2026-08-27). **The phrase alone is not the signal** — most uses of it are benign, over constituent-store writes only. Suppressed by any acknowledgement marker nearby, so a pattern that has already restated the claim honestly is silent; the exemplar is Chain of Custody Invariant 4. |
| **Q-rebuild-bound** *(advisory)* | A `*Rebuild procedure:*` clause that reads an event **payload** with no stated bound on its own totality in the enclosing block. The substrate's purge cascade destroys Event Log's `data` in its entirety at the retention horizon, so an unbounded rebuild claims something that stops being true on a schedule the composition does not control. Exemplar: Audit Trail's *"Bound on the rebuild's totality, stated rather than assumed"*. Carries a recorded recall gap (see the docblock in [`lint.py`](lint.py)) — the honest test is *does it read a field the cascade destroys*, which needs the surviving-field set subtracted, and until a check can do that subtraction this one stays tight. |
| **X-section-title** | A citation `the section titled X in \u0060file\u0060` — or `the row titled X` — in an atom or a composition whose title is no heading, bold-bullet heading or docket row of the file it names, or of its own page where it names none. A section carries no label, so nothing else resolves it (council read 126). |
| **X-page-citation** | The same resolution on every Markdown page outside the specifications: *the section titled X* or *the entry X* names a heading or bold entry of the file it names — adjacent, after *under …*, or earlier in the sentence — or of its own page. Records are skipped (council read 224). |
| **N-retired-sign** | The section sign in any text file git tracks, outside a historical record — a specification's Decisions section or Ledger `formal:` line, GRACE lang's Changes, the register's Council read entries, a dated entry on a Project Log page — a code span, a fenced block, or a tool line marked *hunts the form* (GRACE-lang Principle 12 through 14; closed at council read 222). |
| **V-views-current** | `graph.md`, `catalog.md`, `_data/patterns.json` and `_data/stats.json` differ from what their generators produce from the corpus now: the views are regenerated in a temporary copy and compared (council read 204). |
| **X-contract-label** | A citation `Execution Contract <Family> <N>` in an atom or a composition that names no label `execution-contract.md` carries (`**Logic confinement 3:**`, `**Conformance 2:**`). The contract's rules are labelled prose, so no rule block resolves them (council read 124). |
| **F-stripped-link** | A link whose brackets were stripped and whose text was lower-cased — `permissions(../atoms/permissions.md)` — outside a fence and a code span, in any Markdown file. It renders as its own source. |
| **F-composes-list** | A composition whose `## Composes` section lists no linked constituent, `- **[Name](path)** — role.` (`spec-format.md` section Composes). The generated catalogue, graph and pattern data read that list and nothing else. |
| **F-constituents** | A composition whose `Term constituents` declaration, or whose `Composes N: EXACTLY ONE X instance MUST serve` rules, name a different set of specifications than its Composes list. The list is the reader's copy and the one the generated views read; where the spec states its constituents again, the statements agree. |
| **F-renumber** | An invariant that changed its number or lost it, read from git: against the spec at HEAD when the working tree differs, and against the spec before the commit that migrated it. A number declared there is still declared or tombstoned, on the page or in the history file's *Deleted rules* (read from git too); a number tombstoned there is not declared again; an invariant's title does not reappear under another number (its content words overlap the other title by half or more, and by more than the title now at its own number). Hard invariant 26 and Hard invariant 27. |
| **H-heading** | A migrated spec's `##` / `###` headings against the section titled *Heading standard* in `spec-format.md`, which the check reads rather than copies: an unknown section, a known heading at the wrong level or under the wrong parent, headings out of table order (unplaced ones after the placed, alphabetically), a required heading missing, and a second name for a row — a name the section titled *Retired heading names* in `spec-format.md` lists, or a row's name with a plural. |
| **H-classification** | `execution-contract.md` section Section-name classification in both directions: every heading the standard names is classified, and every classified name is still named by `spec-format.md`. The check that section specified in June. |
| **Y-pattern-not-page** *(advisory)* | `page` said of a pattern (unit `library: a pattern is not a page`, Scott 2026-11-15): in a pattern's prose, in the four method pages, or in a message the checker, the reader, the linter or the coverage tool prints. A root page, a page of the site or of results, GitHub Pages, a screen in an example and the verb stay pages, and the Ledger, Decisions, Deleted rules, Status, the dated open notes and every history file are not read. Never a gate: it reports a line added by a later edit. |
| **Z-vague** *(advisory)* | INCOSE GtWR R7, vague terms: *adequate*, *appropriate*, *sufficient*, *fast*, *robust*, *user-friendly*, *significant* and their kin, in rule text. The Z checks read rule text only — every labelled rule in a normative block and every `Term` line above `## Status`, as [`ir.py`](../grace/ir.py) reads them, code spans scrubbed — never prose, a WHY, a NOTE or a Decisions entry. A word inside a name the page declares, or a value of a set it declares, is the name's (R4). *Effective*, on INCOSE's list, is left out: the corpus uses it only inside declared and cited names. |
| **Z-escape** | INCOSE GtWR R8, escape clauses: *if possible*, *as appropriate*, *where practical* and their kin. One followed by *by* or *under* names its authority and escapes nothing. |
| **Z-open-ended** | INCOSE GtWR R9, open-ended clauses: *including but not limited to*, *etc.*, *and so on* and their kin. |
| **Z-and-or** | INCOSE GtWR R17 (the oblique) and R19 (combinators): *and/or*. In a rule the gate's D-rule-symbol rejects the oblique as well; this reads Term lines too. |
| **Z-pronoun** *(advisory)* | INCOSE GtWR R24, a pronoun standing for a noun: *it*, *they* or *them* in a rule (the gate's P-pronoun rejects them as well), and *this* or *that* standing alone in a rule or a Term line — closing a sentence or a clause, or opening one, at its start or after a subordinating conjunction, before a verb (*where that is later*). A relative *that* and a *this* before a noun are no pronoun (GRACE-lang Term pronoun). On a Term line the personal pronouns are not read: there *it* is nearly always the declared term. |
| **Z-unit** *(advisory)* | INCOSE GtWR R6, common units: a `Term` declaring a length, size or width of data, or an amount of money, that names no unit — bytes, code points, the currency's minor unit, *the measure the deployment declares* — itself or through a Term of the page that does. A duration's measure is time and a count's the thing it counts, so neither is read. |
| **Y-key-sentence**, **Y-owner-key-sentence**, **Y-link-sentence**, **Y-range-sentence**, **Y-record-type** *(advisory)* | A data claim said another way than its one sentence (the section titled *Standard sentences* in [`GRACE-lang.md`](../../how/GRACE-lang.md); unit `method: the forms of the tree reorganisation and the standard sentences`, Scott 2026-11-19): a key not written `Two <Type>s MUST NOT share a <field>.`, a key within an owner not written `Two <Type>s one <Owner> carries MUST NOT share a <field>.`, a link not written `EVERY <Type>'s <field> MUST name a <Type>.`, a range not written `EVERY <Type> MUST carry a positive\|whole <Term> as the <Type>'s <field>.`, and a Field entry whose `Field of` names no Type entry of the pattern. The message says what departs from the form. The reading is `tools/grace/ir_data.py`'s, the IR's own. Advisory while the reorganisation sweep cures them pattern by pattern; a gate once the sweep is done. |
| **H-heading** in the tree order | A pattern whose first `##` heading is `What it is` is read against the rows of the heading table whose shape is `atom tree` or `composition tree` (spec-format.md, *The tree order*); its term entries are read by form (`###` or `####` with a `Kind:` line) by O-term-unreachable, O-term-anchor, O-term-kind and the registry check, and its Generation acceptance at `###` under `## Proof` by Y-acceptance-surface. `check.py`'s R-label-heading takes a label that names a standard label family wherever it stands on such a pattern (GRACE-lang Rule shape 7, Term label family). |

### Retired checks

Retired on 2026-11-13, when no pattern wrote the shape any of them reads (0 sites each); the property each defended is a pattern rule now.

- **S-recording-step** (a substrate arm transcribed without its step): no rule keeps its property now, which left with the compositions that named a substrate.
- **T-seal-key** (a seal presentation keyed by an identifier): Audit Trail Primitive policy 26, the presentation being the covering range in sequence-number order.
- **U-retry-bit** (one bare code on both sides of the commit): Recoverable Invocation Invariant 8.1 and Invariant 8.2.

## Design principles (this tool is meant to be maintained by a small/cheap model)

- **Standard library only.** Legibility and zero-friction execution beat cleverness.
- **High precision over high recall.** A false positive costs trust faster than a
  missed finding costs coverage. Each check fires only on a tight, well-understood
  pattern. Grow recall by *adding* checks, never by loosening an existing one.
- **One finding per line, greppable.** Machine- and human-readable.

## Adding a check

Every time the adversarial review (human or Opus) catches a *mechanical* class of
drift, ask: can this become a check here? If yes, add a `check_*` function that
returns `list[Finding]`, wire it into `main`, and give it a new code letter. That
is how the boundary between "needs judgment" and "runs deterministically" moves
down over time. **Advisory codes.** A check landed against an existing corpus starts non-gating: it prints, it is tagged *(advisory)*, and it does not fail the build. Turning the continuous-integration gate red before the findings a check names have been worked is how a check gets muted rather than fixed. `ADVISORY_CODES` in [`lint.py`](lint.py) holds the set; a code leaves it when its findings reach zero, which is the moment the check starts *defending* the property instead of *measuring* it. `P-atomic-audit` and `Q-rebuild-bound` landed 2026-08-27 with a baseline of 3 and 8 patterns; their propagation is [`roadmap.md`](../../log/roadmap.md) methodology debt #19 step (iii).

**Fixture tests.** [`test_checks.py`](test_checks.py) pins P and Q from both sides — the exemplar that must stay **silent**, and the routed instances that must keep **firing**. Both checks were built by sweeping the corpus, and a check built that way can be loosened until its output matches the answer its author already had; the negative case is what makes that visible. Run `python3 tools/linter/test_checks.py`. (This is the same discipline [`isolate.mjs`](../harness/isolate.mjs) applies to the formal models: an invariant with no dedicated rejecting twin is asserted, not verified.)

Candidate next checks: rejection-reason mapping consistency
(a composition's claimed constituent rejections exist in the constituent's action
signatures); anchor resolution on `#section` links; orphaned `*(forthcoming)*`
markers naming a pattern that now exists under a different filename.
