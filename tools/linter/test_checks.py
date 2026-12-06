#!/usr/bin/env python3
"""Fixture tests for the linter's capability-provenance *use* checks (P, Q).

Why this file exists. P and Q were built by sweeping the corpus, and a check
built that way has a specific failure mode: it is easy to keep loosening the
trigger until the finding set matches the answer you already had in mind. That
is not verification, it is curve-fitting — and it costs the thing the linter
trades on, which is that a firing is worth reading.

So each check is pinned from both sides:

  * a NEGATIVE — the pattern that already does the right thing. If the check
    fires there, the check is wrong, because that pattern is the exemplar its
    own message points authors at. Chain of Custody Invariant 4 states the
    safety-plus-liveness split for P; Audit Trail states the rebuild's totality
    bound for Q.
  * POSITIVES — the patterns whose findings are routed open in their Lineage
    entries. If the check stops firing there, it has been loosened into
    uselessness or the finding was closed without updating this file. Either
    way someone should look.

This is the same discipline `tools/harness/isolate.mjs` applies to the formal
models: an invariant with no dedicated rejecting twin is not verified, it is
asserted. A check with no known-silent case is not precise, it is untested.

Run:  python3 tools/linter/test_checks.py [repo_root]
Exit: 0 all pinned expectations hold, 1 otherwise.
"""

from __future__ import annotations

import sys
from pathlib import Path


def _w(path: Path) -> Path:
    """A fixture page in a section folder (library/, how/, log/, ...): its folder made first."""
    path.parent.mkdir(parents=True, exist_ok=True)
    return path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lint import (  # noqa: E402
    check_retired_sign,
    check_page_citations,
    check_council_register,
    check_views_current,
    check_live_counts,
    check_audit_claim,
    check_term_kind,
    check_term_prose,
    TERM_PROSE_PENDING,
    check_pattern_not_page,
    check_part_order,
    check_standard_sentences,
    check_case_rows,
    check_term_registry,
    check_term_coverage,
    check_dead_anchors,
    load_patterns,
    check_unserved_links,
    heading_standard,
    check_migration_seam,
    check_heading_standard,
    check_range_form,
    check_stripped_links,
    check_contract_labels,
    check_section_titles,
    check_provenance_drift,
    check_composes_list,
    check_constituents_agree,
    check_invariant_numbers,
    invariant_numbers,
    Pattern,
    check_atomicity_over_audit,
    check_rebuild_bound,
    check_signature_alternation,
    check_step_reference,
    check_ledger,
    check_stale_census,
    check_acceptance_surface,
    check_orphan_forthcoming,
    check_counts,
    check_requirement_text,
    DECORATING_FORTHCOMING,
    load_patterns,
    check_models_present,
    check_formal_siblings,
    check_stray_directory,
)

# ── The motivating case, pinned SYNTHETICALLY ─────────────────────────────── #
# This started as a pin on two real corpus blocks and had to stop being one, and
# why is the useful part.
#
# P's first draft treated the word "modulo" as an acknowledgement marker.
# Resolve a Person's Data Rights carried a modulo-clause about a DIFFERENT
# boundary — its irreversible purge precursor — and that clause suppressed the
# finding on its Invariant 1, the claim the corpus survey had routed the day
# before. Capability-Backed Sharing lost a finding the same way. The check went
# silent on the two cases that motivated it, and a file-level pin would not have
# shown it: both patterns still fired at other sites, so the run looked healthy.
# A hedge word like "modulo" clusters around a pattern's most careful claims,
# because those are the ones an author qualifies — so a hedge-word suppressor is
# not randomly lossy, it is biased toward silencing the findings that matter
# most. Both sites it dropped were their pattern's declared formal-model subject.
#
# Both are now FIXED — restated 2026-08-27 — and that is the problem with pinning
# a regression to corpus text: the pin dies the moment the finding is repaired,
# which is the moment you most want the guard still standing. A perishable pin
# also creates a bad incentive, since the cheapest way to make it pass is to
# delete it. So the regression is pinned to a SYNTHETIC block instead, which
# encodes the bug rather than a victim of it and outlives every fix.
FIXTURE_MODULO_DECOY = """
## Composition-level invariants

- **Invariant 1 — Binding.** The record and its sealed Audit Trail event commit
  together or not at all. This holds *modulo* the inherited irreversible-purge
  contract, which governs a different boundary entirely.
"""
# The negative half: a block that does the real acknowledgement must stay silent.
FIXTURE_ACKNOWLEDGED = """
## Composition-level invariants

- **Invariant 1 — Binding.** The record and its sealed Audit Trail event commit
  together or not at all — except that they do not: an appended event cannot be
  withdrawn, so the honest claim therefore splits into safety and liveness.
"""


# Q's synthetic pair, added when its class was half-landed and its corpus floor
# set began emptying — the same perishability that forced P's pins synthetic.
# Written as SINGLE LINES on purpose. The check's trigger is line-scoped (see the
# REBUILD_CLAUSE comment in lint.py), which is a documented recall gap, and these
# fixtures follow the corpus's actual convention rather than papering over it.
# The gap was found BY this fixture — the first draft wrapped across lines and did
# not fire — which is the argument for synthetic fixtures in miniature: a
# corpus-only test cannot show you a shape the corpus does not happen to contain.
FIXTURE_Q_UNBOUNDED = (
    "- **`thing_to_other`** — a map. **Contract classification: derived index.** "
    "*Rebuild procedure:* traverse the Audit Trail for `thing.happened` events "
    "and take `{a, b}` from each payload, so the binding facts are immutable "
    "audit content and the rebuild is total.\n"
)
FIXTURE_Q_BOUNDED = (
    "- **`thing_to_other`** — a map. **Contract classification: derived index.** "
    "*Rebuild procedure:* traverse the Audit Trail for `thing.happened` events "
    "and take `{a, b}` from each payload — bounded by the audit instance's "
    "horizon, past which the payload is destroyed and these entries are not "
    "rebuildable.\n"
)


def check_q_synthetic(problems: list[str]) -> None:
    """Q must fire on an unbounded payload-sourced rebuild and stay silent on one
    that states its bound. Neither case depends on any corpus file, so the guard
    survives the class closing — which is the state a closed class reaches."""
    for name, text, want_fire in (
        ("FIXTURE_Q_UNBOUNDED", FIXTURE_Q_UNBOUNDED, True),
        ("FIXTURE_Q_BOUNDED", FIXTURE_Q_BOUNDED, False),
    ):
        pat = Pattern(path=Path(f"synthetic/{name}.md"), text=text,
                      invariant_count=1, done=False)
        fired = bool(check_rebuild_bound({pat.path: pat}))
        if fired != want_fire:
            problems.append(
                f"Q-rebuild-bound: {name} expected "
                f"{'a firing' if want_fire else 'silence'} and got the opposite. "
                + ("The trigger has been narrowed past usefulness."
                   if want_fire else
                   "A bound marker no longer suppresses — or, worse, a marker was "
                   "added that signals care rather than stating the bound, which "
                   "is the P-atomic-audit `modulo` failure in a new place.")
            )


def check_synthetic(problems: list[str]) -> None:
    """The check must fire on a hedge-word decoy and stay silent on a real
    acknowledgement. Neither case depends on any corpus file."""
    for name, text, want_fire in (
        ("FIXTURE_MODULO_DECOY", FIXTURE_MODULO_DECOY, True),
        ("FIXTURE_ACKNOWLEDGED", FIXTURE_ACKNOWLEDGED, False),
    ):
        pat = Pattern(path=Path(f"synthetic/{name}.md"), text=text,
                      invariant_count=1, done=False)
        fired = bool(check_atomicity_over_audit({pat.path: pat}))
        if fired != want_fire:
            problems.append(
                f"P-atomic-audit: {name} expected "
                f"{'a firing' if want_fire else 'silence'} and got the opposite. "
                + ("A suppressor has gone generic — check what the block is being "
                   "credited with acknowledging; a hedge word is not an "
                   "acknowledgement." if want_fire else
                   "The check no longer recognizes a genuine safety-plus-liveness "
                   "restatement, so it now fires on patterns that did the right "
                   "thing.")
            )


# ── Corpus pins ───────────────────────────────────────────────────────────── #
# Pinned by SITE, not by file, and this distinction is the whole reason the
# entry exists. P's first draft treated the word "modulo" as an acknowledgement
# marker. Resolve a Person's Data Rights carries a modulo-clause about a
# DIFFERENT boundary — its irreversible purge precursor — and that clause then
# suppressed the finding on Invariant 1, which is the claim the corpus survey
# had routed the day before. The check went silent on the case that motivated
# it, and a file-level pin would not have shown it: the pattern still fired at
# three other sites, so the run looked healthy.
#
# Pinning a substring of the enclosing block survives renumbering, which line
# numbers do not.
# BOTH sites the regression silenced are pinned, and which two they are is the
# point. A hedge word like "modulo" clusters around a pattern's most careful
# claims, because those are the ones an author qualifies — so a hedge-word
# suppressor is not randomly lossy, it is biased toward silencing the findings
# that matter most. The two it dropped here are each their pattern's declared
# formal-model subject.
# Empty by design, and it should stay empty: both motivating sites are repaired.
# The regression they exposed is guarded by check_synthetic() above, which no
# fix can retire.
P_MOTIVATING_SITES: list[tuple[str, str]] = []
# CLOSED 2026-08-27 — Resolve a Person's Data Rights. Its Invariant 1 was the
# other motivating site, and it is now restated in safety-plus-liveness form, so
# the check is correctly silent there and the pin is retired rather than
# weakened. Retiring a pin is the only legitimate reason a positive disappears,
# and it belongs in the same change as the fix: a pin removed without the
# corresponding restatement is how a baseline quietly rots.
P_RETIRED_SITES = [
    ("resolve-a-persons-data-rights", "Invariant 1 — Request", "restated 2026-08-27"),
    ("capability-backed-sharing", "Invariant 2 — Disclosure-accountability",
     "protocol repair 2026-08-27 — the append moved out of the host transaction"),
    ("propagate-consent-revocation-downstream", "Invariant 3 — Revocation propagation",
     "restated 2026-08-27 — class closed; P promoted to gating"),
]

# ── P-atomic-audit ─────────────────────────────────────────────────────────── #
# Silent: the exemplar. Chain of Custody's Invariant 4 splits the claim into
# safety ("no *unsurfaced* orphan") and liveness (detection plus compensation),
# having first said that synchronous rollback is unavailable and the orphan
# state is therefore reachable. Nothing to flag.
P_SILENT = {"chain-of-custody"}
# Firing: the three routed instances (roadmap.hist.md debt #19, pre-campaign survey).
# Resolve a Person's Data Rights was here until 2026-08-27; its four sites closed
# when Invariant 1 was restated (debt #19 step (iii), atomicity class). It must
# now stay OUT of this set — the `exact` comparison below turns that into a real
# assertion rather than a deletion, so a regression that reopened it would be
# reported as an unpinned firing.
# EMPTY, AND THAT IS THE ASSERTION. All three instances of the class closed on
# 2026-08-27 — Resolve a Person's Data Rights and Propagate Consent Revocation
# Downstream by restatement, Capability-Backed Sharing by protocol repair — and P
# now fires zero times corpus-wide, which is why it was promoted from advisory to
# gating in lint.py.
#
# The `exact` comparison below is what makes an empty set do work: ANY firing is
# now reported as an unpinned pattern, so a newly introduced instance fails this
# test rather than quietly joining a backlog. An empty pin set is not an absence
# of coverage here; the coverage moved to check_synthetic(), which does not depend
# on the corpus containing a broken pattern and therefore survives the class being
# clean — which is the state a closed class is supposed to reach.
P_FIRING: set[str] = set()

# ── Q-rebuild-bound ───────────────────────────────────────────────────────── #
# Silent: the exemplar. Audit Trail carries "Bound on the rebuild's totality,
# stated rather than assumed" and then states the bound and why it suffices —
# which is the right thing to do in the pattern that performs the destruction.
Q_SILENT = {"audit-trail"}
# The polarity false positive, pinned by SITE. Privileged Access Provisioning's
# `request_to_capability` rebuild reads the Capability store's own immutable
# records, not an event payload — it is outside this class. Q fired on it because
# the clause contains the phrase "audit event data" inside a sentence saying the
# raw token appears in NO audit event data: the check read a negation as an
# assertion. Fixed 2026-08-27 by the retention-horizon classification sweep.
#
# Pinned at the site rather than the file, and that distinction is the same one
# P-atomic-audit paid for: Privileged Access Provisioning has two OTHER genuine
# firings, so a file-level pin would pass whether or not this one is fixed, and
# the run would look healthy either way.
Q_NEGATED_SITES = [
    ("privileged-access-provisioning", "request_to_capability"),
]
# Firing: at least these. Not an exhaustive census — the check has a recorded
# recall gap (see the docblock in lint.py), so this set is a floor.
# Retired as their instances close (methodology debt #19, the retention-horizon
# class): Defensible Retention and Propagate Consent Revocation Downstream, both
# 2026-08-27. This is a FLOOR rather than an `exact` set, so a retirement is a
# deletion here — which is exactly the perishability that made P-atomic-audit's
# corpus pins untrustworthy, and Q will need the same synthetic treatment when
# its class closes and this set empties. Until then, keep the reason in the
# comment so a retirement cannot pass as a loosened check.
# EMPTY as of 2026-08-27: every site Q can see has been treated.
#
# THIS IS NOT THE CLASS CLOSING, and the distinction is the reason this comment
# exists rather than a promotion. Q's trigger keys on the literal
# `*Rebuild procedure:*` marker and is line-scoped (see lint.py), so it has a
# recorded recall gap — two known instances of this class are invisible to it:
# Preference-Aware Notification Fanout, found by the pre-campaign survey by
# reading, and Forensic Recovery's AP-F1, routed by a gate. **A check going
# silent measures the check's reach, not the corpus's health**, which is the same
# lesson the 2026-06-08 capability-provenance rescan taught when it found zero
# undeclared dependencies by sweeping the one surface the rule then named.
#
# So this set stays a floor rather than becoming `exact`, and Q stays advisory,
# until those two land. Promotion and the switch to `exact` happen together, as
# they did for P — at which point the synthetic fixtures above are what carries
# the regression coverage, since there will be no corpus positive left to pin.
Q_FIRING_AT_LEAST: set[str] = set()


def stems(findings) -> set[str]:
    return {f.path.stem for f in findings}


def _block_at(text: str, line: int) -> str:
    """The blank-line-delimited block containing a 1-indexed line."""
    lines = text.split("\n")
    i = max(0, line - 1)
    start = i
    while start > 0 and lines[start - 1].strip():
        start -= 1
    end = i
    while end + 1 < len(lines) and lines[end + 1].strip():
        end += 1
    return "\n".join(lines[start:end + 1])


def check_not_firing_at(patterns, findings, sites, code) -> list[str]:
    """A check must stay silent at these specific sites. Pinned by site, not by
    file, because a file with other genuine firings hides a site-level regression
    completely."""
    problems: list[str] = []
    for stem, marker in sites:
        pat = next((p for p in patterns.values() if p.path.stem == stem), None)
        if pat is None:
            continue
        for f in findings:
            if f.path.stem != stem:
                continue
            if marker in _block_at(pat.text, f.line):
                problems.append(
                    f"{code}: fires on the {stem} block containing {marker!r}, "
                    f"which is NOT an instance of this class — its rebuild reads a "
                    f"constituent's own records, and the phrase that matched sits "
                    f"inside a clause DENYING a payload read. The polarity guard "
                    f"has regressed; check what the match is being read as."
                )
    return problems


def check_motivating_sites(patterns, findings) -> list[str]:
    """P must fire on the specific blocks that motivated the check, not merely
    somewhere in those files."""
    problems: list[str] = []
    for stem, marker in P_MOTIVATING_SITES:
        pat = next((p for p in patterns.values() if p.path.stem == stem), None)
        hit = pat is not None and any(
            f.path.stem == stem and marker in _block_at(pat.text, f.line)
            for f in findings
        )
        if not hit:
            problems.append(
                f"P-atomic-audit: does not fire on the {stem} block containing "
                f"{marker!r} — one of the two cases the check was built for, and "
                f"that pattern's own formal-model subject. A suppressor has gone "
                f"generic again; check what the block is being credited with "
                f"acknowledging."
            )
    return problems


# --------------------------------------------------------------------------- #
# R-ledger synthetic fixtures — the grammar and the contradictions it refuses.
# One well-formed page must be silent; each malformed page must fire with the
# named code. None depends on any corpus file.
# --------------------------------------------------------------------------- #

def _ledger_page(status: str, ledger_status: str, open_lines: str,
                 decisions: str = "- **2026-08-26 — Title.** *Chose:* a. *Over:* b. *Because:* c.") -> str:
    return f"""# Synthetic

## Status

`{status}` — derived.

## Ledger

```
status: {ledger_status}
formal: verified — synthetic.tla + 1 twin, 2026-06-03
last gate: 2026-08-26 — fresh reader — clean

open:{open_lines}
```

## Decisions

{decisions}
"""


# Decisions folded into a <details>, as Cart's are (2026-10-28): the heading rides
# in the <summary> as an <h2> at the start of its line, the form LINEAGE_HEADING reads
FOLDED_DECISIONS = ('<details markdown="block">\n<summary>\n'
                    '    <h2 id="decisions" style="display: inline-block; margin-left: 1.5rem;">Decisions</h2>\n'
                    '</summary>\n\n{body}\n\n</details>\n')


def _fold(page: str) -> str:
    """The page with its Decisions section folded into a <details>."""
    head, _, body = page.partition("## Decisions\n\n")
    return head + FOLDED_DECISIONS.format(body=body.rstrip("\n"))


R_FIXTURES = [
    # name, page text, code expected (None = must be silent)
    ("R_CLEAN", _ledger_page(
        "doing", "doing",
        "\n- 2026-08-27-a · foundational · step 4 · x is unset → set it"), None),
    ("R_CLEAN_TODO", _ledger_page("todo", "todo", " none"), None),
    ("R_CLEAN_NONE", _ledger_page(
        "done — 2026-06-04",
        "done — 2026-06-04", " none"), None),
    ("R_DONE_NO_DATE", _ledger_page("done", "done", " none"), "R-ledger-grammar"),
    ("R_DONE_PINNED", _ledger_page(
        "done — 2026-06-04 at 1719092",
        "done — 2026-06-04 at 1719092", " none"), "R-ledger-grammar"),
    ("R_OLD_WORD", _ledger_page(
        "grounded on Final Critique 4 — 2026-06-04 at 1719092",
        "grounded on Final Critique 4 — 2026-06-04 at 1719092", " none"), "R-ledger-grammar"),
    ("R_OLD_DOING", _ledger_page(
        "partially resolved", "partially resolved", " none"), "R-ledger-grammar"),
    ("R_OLD_TODO", _ledger_page("draft", "draft", " none"), "R-ledger-grammar"),
    ("R_DONE_OPEN", _ledger_page(
        "done — 2026-06-04",
        "done — 2026-06-04",
        "\n- 2026-08-27-a · foundational · step 4 · x is unset → set it"),
     "R-ledger-done-open"),
    ("R_DONE_OPEN_REFINING", _ledger_page(
        "done — 2026-06-04",
        "done — 2026-06-04",
        "\n- 2026-08-27-a · refining · step 4 · x is loose → tighten it"),
     "R-ledger-done-open"),
    ("R_DONE_NOTE_OPEN", _ledger_page(
        "done — 2026-06-04",
        "done — 2026-06-04", " none").replace("derived.", "derived. NOTE: open 2026-08-27-a"),
     "R-ledger-done-open"),
    ("R_STATUS_MISMATCH", _ledger_page(
        "doing", "done — 2026-06-04", " none"),
     "R-ledger-status"),
    ("R_FOUR_FIELDS", _ledger_page(
        "doing", "doing",
        "\n- 2026-08-27-a · foundational · x is unset → set it"), "R-ledger-grammar"),
    ("R_NO_ARROW", _ledger_page(
        "doing", "doing",
        "\n- 2026-08-27-a · foundational · step 4 · x is unset, set it"), "R-ledger-grammar"),
    ("R_BAD_CLASS", _ledger_page(
        "doing", "doing",
        "\n- 2026-08-27-a · blocking · step 4 · x is unset → set it"), "R-ledger-grammar"),
    ("R_DUP_ID", _ledger_page(
        "doing", "doing",
        "\n- 2026-08-27-a · refining · step 4 · x → y\n- 2026-08-27-a · refining · step 5 · x → y"),
     "R-ledger-grammar"),
    ("R_GATE_ID", _ledger_page(
        "doing", "doing",
        "\n- FC7-F2 · foundational · step 4 · x is unset → set it"), "R-ledger-grammar"),
    ("R_EMPTY_OPEN", _ledger_page(
        "doing", "doing", ""), "R-ledger-grammar"),
    ("R_DECISION_FORM", _ledger_page(
        "doing", "doing", " none",
        decisions="- **2026-08-26 — Title.** We chose a because c."), "R-decisions-grammar"),
    ("R_DECISIONS_MISSING", _ledger_page(
        "doing", "doing", " none").split("## Decisions")[0],
     "R-decisions-missing"),
    ("R_DECISIONS_FOLDED", _fold(_ledger_page(
        "doing", "doing", " none")), None),
    ("R_DECISION_FORM_FOLDED", _fold(_ledger_page(
        "doing", "doing", " none",
        decisions="- **2026-08-26 — Title.** We chose a because c.")), "R-decisions-grammar"),
    ("R_LEDGER_MISSING", "# Synthetic\n\n## Status\n\n`doing` — see the Ledger.\n",
     "R-ledger-missing"),
]


# S-recording-step, T-seal-key and U-retry-bit were retired on 2026-11-13: their
# trigger shapes occur nowhere in the patterns, and their fixtures went with them
# (tools/linter/README.md, *Retired checks*).


# --- V-signature-alternation ------------------------------------------------
# Both directions, because a checker that only ever sees its own defect proves
# nothing: the wrapped and nested cases are the ones a naive rule breaks on.
_V_HEAD = "---\ntitle: T\n---\n\n## Composition logic\n\n#### `op`\n\n"

# fires: two alternatives on consecutive lines with no separator.
FIXTURE_V_UNSEPARATED = _V_HEAD + (
    "```\nop(a) →\n  v\n | rejected(\n   invalid-request\n"
    "   invalid-credential\n  | party-not-known\n  )\n```\n"
)
# silent: the same block, separated.
FIXTURE_V_SEPARATED = _V_HEAD + (
    "```\nop(a) →\n  v\n | rejected(\n   invalid-request\n"
    "  | invalid-credential\n  | party-not-known\n  )\n```\n"
)
# silent: one line, several alternatives.
FIXTURE_V_INLINE = _V_HEAD + (
    "```\nop(a) → v | rejected(not-open | recording-failure(outcome))\n```\n"
)
# silent: nested groups spanning lines — the case a depth-blind rule breaks on.
FIXTURE_V_NESTED = _V_HEAD + (
    "```\nop(a) →\n  v\n | rejected(\n      invalid-credential\n"
    "    | enrollment-failed(invalid-request | storage-failure)\n"
    "    | recording-failure(intent | outcome)\n    )\n```\n"
)
# silent, and this is the fixture that pins the depth logic: a nested group
# SPANNING lines, whose continuation does not start with `|`. A depth-blind
# rule flags `invalid-request` here; the earlier nested fixture does not catch
# that, because its groups each sit on one line and are separated anyway.
FIXTURE_V_NESTED_MULTILINE = _V_HEAD + (
    "```\nop(a) \u2192\n  v\n | rejected(\n      invalid-credential\n"
    "    | recording-failure(refusal,\n        constituent_code)\n"
    "    | not-open\n    )\n```\n"
)


# --- W-step-reference -------------------------------------------------------
_W_BODY = (
    "---\ntitle: T\n---\n\n## Composition logic\n\n"
    "#### `reconcile`\n\n1. One.\n2. Two.\n3. Three.\n\n"
    "#### `close`\n\n1. A.\n2. B.\n\n"
)
# silent: every reference resolves.
FIXTURE_W_RESOLVES = _W_BODY + "See [Reconcile] step 3 and step 2 of [Close].\n"
# fires: past the last step the action declares.
FIXTURE_W_DANGLING = _W_BODY + "See [Reconcile] step 5.\n"
# fires: the other reference form.
FIXTURE_W_DANGLING_OF = _W_BODY + "See step 9 of [Close].\n"
# silent: an action this page does not define is another page's business.
FIXTURE_W_FOREIGN = _W_BODY + "See [Some Other Thing] step 7.\n"


def check_w_synthetic(problems: list[str]) -> None:
    for name, text, want_fire in (
        ("FIXTURE_W_RESOLVES", FIXTURE_W_RESOLVES, False),
        ("FIXTURE_W_DANGLING", FIXTURE_W_DANGLING, True),
        ("FIXTURE_W_DANGLING_OF", FIXTURE_W_DANGLING_OF, True),
        ("FIXTURE_W_FOREIGN", FIXTURE_W_FOREIGN, False),
    ):
        pat = Pattern(path=Path(f"synthetic/compositions/{name}.md"), text=text,
                      invariant_count=1, done=False)
        fired = bool(check_step_reference({pat.path: pat}))
        if fired != want_fire:
            problems.append(
                f"W-step-reference: {name} expected "
                f"{'a firing' if want_fire else 'silence'} and got the opposite."
            )


def check_v_synthetic(problems: list[str]) -> None:
    for name, text, want_fire in (
        ("FIXTURE_V_UNSEPARATED", FIXTURE_V_UNSEPARATED, True),
        ("FIXTURE_V_SEPARATED", FIXTURE_V_SEPARATED, False),
        ("FIXTURE_V_INLINE", FIXTURE_V_INLINE, False),
        ("FIXTURE_V_NESTED", FIXTURE_V_NESTED, False),
        ("FIXTURE_V_NESTED_MULTILINE", FIXTURE_V_NESTED_MULTILINE, False),
    ):
        pat = Pattern(path=Path(f"synthetic/compositions/{name}.md"), text=text,
                      invariant_count=1, done=False)
        fired = bool(check_signature_alternation({pat.path: pat}))
        if fired != want_fire:
            problems.append(
                f"V-signature-alternation: {name} expected "
                f"{'a firing' if want_fire else 'silence'} and got the opposite."
            )


def check_r_synthetic(problems: list[str]) -> None:
    for name, text, want in R_FIXTURES:
        pat = Pattern(path=Path(f"synthetic/{name}.md"), text=text,
                      invariant_count=1, done=False)
        codes = {f.code for f in check_ledger({pat.path: pat})}
        if want is None and codes:
            problems.append(f"R-ledger: {name} should be silent; fired {sorted(codes)}")
        elif want is not None and want not in codes:
            problems.append(f"R-ledger: {name} should fire {want}; got {sorted(codes) or 'nothing'}")
    # the Decisions entries live in the history file (unit `library: the Decisions block moves to the
    # history file`): an entry there that says *Chose:* keeps the grammar; one that records a round or a
    # migration, in no fixed form, is no decision and stays silent
    import tempfile
    page = _ledger_page("doing", "doing", " none", decisions="Decisions are kept in [the pattern's history](./h.hist.md#decisions).")
    good = "- **2026-08-26 — Title.** *Chose:* a. *Over:* b. *Because:* c."
    for name, entry, want in (
        ("R_HIST_DECISION_OK", good, False),
        ("R_HIST_ROUND_ENTRY", "- **2026-11-02 — A migration.** The cascade left this page.", False),
        ("R_HIST_DECISION_FORM", "- **2026-08-26 — Title.** *Chose:* a because c.", True),
    ):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "library" / "atoms").mkdir(parents=True)
            f = Path(d) / "library" / "atoms" / "h.md"
            f.write_text(page, encoding="utf-8")
            (Path(d) / "library" / "atoms" / "h.hist.md").write_text(
                "# H — history\n\n## Decisions\n\n" + good + "\n\n" + entry + "\n\n## Ledger\n\nx\n", encoding="utf-8")
            pat = Pattern(path=f, text=page, invariant_count=1, done=False)
            fired = any(x.code == "R-decisions-grammar" and x.path.name == "h.hist.md" for x in check_ledger({f: pat}))
            if fired != want:
                problems.append(f"R-ledger: {name} should {'fire' if want else 'stay silent'} on the history file's Decisions")


# ── A spec's history file is no pattern ───────────────────────────────────── #
# The Database-contract rewrite moves a spec's dated history beside it, as
# `<spec name>.hist.md`; a walk that read it as a pattern would hold it to the
# spec checks it was moved out of the spec to escape.
def check_history_file_synthetic(problems: list[str]) -> None:
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        for sub in ("library/atoms", "library/compositions"):
            (root / sub).mkdir(parents=True)
            (root / sub / "x.md").write_text("# X\n", encoding="utf-8")
            (root / sub / "x.hist.md").write_text("# X — history\n", encoding="utf-8")
        loaded = sorted(p.relative_to(root).as_posix() for p in load_patterns(root))
        if loaded != ["library/atoms/x.md", "library/compositions/x.md"]:
            problems.append(f"history file: load_patterns read {loaded}, want the two specs alone")


# ── The models folder: a pattern's models, found where they sit ───────────── #
# Scott, 2026-11-13, ruling 6: the models (the model, its twins, their
# configurations) sit in one models folder inside atoms/ and one inside
# compositions/. C-model-missing, C-twin-missing, M-model-name, M-model-unnamed
# and M-model-misplaced read a spec's models there, and M-stray-directory lets
# `models/` alone inside a pattern folder.
MODEL_PAGE = ("# X\n\nThe model `x.tla` runs in tools/harness with its buggy twin.\n\n"
              "## Status\n\n`done — 2026-11-13` — see the Ledger.\n\n## Ledger\n\n"
              "formal: verified — x.tla + 1 twin, 2026-11-13\n")
X_TLA = "---- MODULE {name} ----\nVARIABLE v\nInit == v = 0\nNext == v' = v\n====\n"


def model_findings(files: dict[str, str]) -> list[tuple[str, str]]:
    """(code, file) of every model and stray-directory finding over a synthetic root."""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        for sub in ("library/atoms", "library/compositions"):
            (root / sub).mkdir(parents=True)
        for rel, text in files.items():
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_text(text, encoding="utf-8")
        pats = load_patterns(root)
        found = check_models_present(pats) + check_formal_siblings(root, pats) + check_stray_directory(root)
        return sorted((f.code, Path(f.path).relative_to(root).as_posix()) for f in found)


MODEL_FIXTURES = [
    # (what, files, the findings it must give)
    ("the model and its twin in atoms/models/", {
        "library/atoms/x.md": MODEL_PAGE, "library/atoms/models/x.tla": X_TLA.format(name="x"),
        "library/atoms/models/x-buggy.tla": X_TLA.format(name="x-buggy"), "library/atoms/models/x.cfg": "INIT Init\n"}, []),
    ("the same in compositions/models/", {
        "library/compositions/x.md": MODEL_PAGE, "library/compositions/models/x.tla": X_TLA.format(name="x"),
        "library/compositions/models/x-buggy.tla": X_TLA.format(name="x-buggy")}, []),
    ("no model anywhere", {"library/atoms/x.md": MODEL_PAGE},
     [("C-model-missing", "library/atoms/x.md"), ("M-model-misplaced", "library/atoms/x.md")]),
    ("a model with no twin in its folder", {
        "library/atoms/x.md": MODEL_PAGE, "library/atoms/models/x.tla": X_TLA.format(name="x")},
     [("C-twin-missing", "library/atoms/x.md")]),
    ("a model in another pattern folder's models folder", {
        "library/atoms/x.md": MODEL_PAGE, "library/compositions/models/x.tla": X_TLA.format(name="x"),
        "library/compositions/models/x-buggy.tla": X_TLA.format(name="x-buggy")},
     [("C-model-missing", "library/atoms/x.md"), ("M-model-misplaced", "library/atoms/x.md")]),
    ("a module name that is not its file's, and a model with none, in a models folder", {
        "library/atoms/models/y.tla": X_TLA.format(name="z"), "library/atoms/models/w.als": "sig A {}\n"},
     [("M-model-name", "library/atoms/models/y.tla"), ("M-model-unnamed", "library/atoms/models/w.als")]),
    ("a directory in a pattern folder other than models/", {
        "library/atoms/drafts/x.tla": X_TLA.format(name="x"), "library/compositions/models/keep.cfg": "INIT Init\n"},
     [("M-stray-directory", "library/atoms/drafts")]),
    ("the site's build directories at the top level", {
        "node_modules/p/index.js": "x\n", "_site/index.html": "x\n"}, []),
]
# A model file beside the patterns is misplaced, and is not read as the page's model.
MODEL_FIXTURES_BESIDE = [
    ("the model, its twin and its configuration beside the spec", {
        "library/atoms/x.md": MODEL_PAGE, "library/atoms/x.tla": X_TLA.format(name="x"),
        "library/atoms/x-buggy.tla": X_TLA.format(name="x-buggy"), "library/atoms/x.cfg": "INIT Init\n"},
     [("C-model-missing", "library/atoms/x.md"), ("M-model-misplaced", "library/atoms/x.md"), ("M-model-misplaced", "library/atoms/x.tla"),
      ("M-model-misplaced", "library/atoms/x-buggy.tla"), ("M-model-misplaced", "library/atoms/x.cfg")]),
    ("an Alloy model beside a composition, its name not read", {"library/compositions/y.als": "module z\n"},
     [("M-model-misplaced", "library/compositions/y.als")]),
]


def check_models_folder_synthetic(problems: list[str]) -> int:
    fixtures = MODEL_FIXTURES + MODEL_FIXTURES_BESIDE
    for what, files, want in fixtures:
        got = model_findings(files)
        if got != sorted(want):
            problems.append(f"models folder: {what}: got {got}, want {sorted(want)}")
    return len(fixtures)


# ── G-id: a permanent id for every pattern, pinned synthetically ──────────── #
# governance.md, *Permanent ids*: `id: N` in the front matter, listed once in
# _data/pattern-ids.yml with the file that holds it. Each failure the gate names
# fires on its own; the clean root, an index page and a history file stay silent.
ID_LIST = "patterns:\n  - id: 1\n    file: library/atoms/a.md\n  - id: 2\n    file: library/compositions/c.md\n  - id: 3\n    retired: true\n    last_name: Gone\n"


def check_pattern_ids_synthetic(problems: list[str]) -> int:
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import pattern_id_findings  # noqa: E402

    def run(pages: dict[str, str], listing: str = ID_LIST) -> set[str]:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "_data").mkdir(parents=True)
            (root / "_data" / "pattern-ids.yml").write_text(listing, encoding="utf-8")
            for sub in ("library/atoms", "library/compositions"):
                (root / sub).mkdir(parents=True)
            for name, text in pages.items():
                (root / name).write_text(text, encoding="utf-8")
            return {f.code for f in pattern_id_findings(root)}

    def page(n) -> str:
        return f"---\ntitle: T\n{'' if n is None else f'id: {n}' + chr(10)}parent: P\n---\n\n# T\n"

    clean = {"library/atoms/a.md": page(1), "library/compositions/c.md": page(2)}
    cases = [
        ("a clean root", clean, ID_LIST, set()),
        ("an index page and a history file carry no id", {**clean, "library/atoms/index.md": "# Index\n",
         "library/atoms/_TAXONOMY.md": "# T\n", "library/compositions/README.md": "# R\n", "library/atoms/a.hist.md": "# H\n"}, ID_LIST, set()),
        ("a pattern with no id", {**clean, "library/atoms/b.md": page(None)}, ID_LIST, {"G-id-missing"}),
        ("a pattern with no front matter", {**clean, "library/atoms/b.md": "# B\n"}, ID_LIST, {"G-id-missing"}),
        ("two files share an id", {**clean, "library/atoms/b.md": page(1)}, ID_LIST, {"G-id-shared", "G-id-moved"}),
        ("an id the list does not hold", {**clean, "library/atoms/b.md": page(4)}, ID_LIST, {"G-id-unlisted"}),
        ("an id listed under another file", {"library/atoms/a.md": page(2), "library/compositions/c.md": page(1)}, ID_LIST,
         {"G-id-moved"}),
        ("a retired id on a live file", {**clean, "library/atoms/b.md": page(3)}, ID_LIST, {"G-id-moved"}),
    ]
    for label, pages, listing, want in cases:
        got = run(pages, listing)
        if got != want:
            problems.append(f"G-id: {label}: fired {sorted(got)}, want {sorted(want)}")
    return len(cases)


# ── Y-pattern-not-page, pinned synthetically ──────────────────────────────── #
# A pattern is not a page (unit `library: a pattern is not a page`, Scott 2026-11-15): the
# check reports `page` said of a pattern in its prose, and passes a root page, a page of the
# site or of results, GitHub Pages, a screen in an example, the verb, and every dated entry.
def check_pattern_not_page_synthetic(problems: list[str]) -> int:
    import tempfile

    def run(text: str, name: str = "library/atoms/a.md") -> int:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for sub in ("library/atoms", "library/compositions"):
                (root / sub).mkdir(parents=True)
            (root / name).write_text(text, encoding="utf-8")
            return len(check_pattern_not_page(root, load_patterns(root)))

    cases = [
        ("a pattern said to be a page", "# A\n\n## Summary\n\nThe page says what it keeps.\n", 1),
        ("this page, in a pattern", "# A\n\n## Summary\n\nA rule of this page refuses it.\n", 1),
        ("a rule that says page for a pattern", "# A\n\n## Bindings\n\nBinding 1: EVERY rule of the page MUST hold.\n", 1),
        ("the same words as pattern", "# A\n\n## Summary\n\nThe pattern says what it keeps.\n", 0),
        ("GitHub Pages, a page size and a page at a time", "# A\n\n## Summary\n\nGitHub Pages renders it; the page size caps a page at a time.\n", 0),
        ("a screen in an example", "# A\n\n## Examples\n\nHer favorites page shows the list.\n", 0),
        ("the Ledger, the Decisions and a dated open note", "# A\n\n## Ledger\n\nThe page failed.\n\n## Decisions\n\nThe page changed.\n\n## Edge\n\nNOTE: open 2026-11-16-a — the page declares nothing.\n", 0),
        ("a history file is not read", "# A\n\nThe page says it.\n", 0),
    ]
    for label, text, want in cases:
        got = run(text, "library/atoms/a.hist.md" if label.startswith("a history") else "library/atoms/a.md")
        if got != want:
            problems.append(f"Y-pattern-not-page: {label}: {got} finding(s), want {want}")
    return len(cases)


# ── P-part-order, pinned synthetically ───────────────────────────────────── #
# The order of a sentence's parts (unit `format: the order of a sentence's parts`, Scott 2026-11-22): a sentence that opens
# with its reason fires, and so does a parenthesis naming a person and a date that stands mid-sentence; the same words in
# the fixed order, and a rule inside a fence, stay silent.
def check_part_order_synthetic(problems: list[str]) -> int:
    import tempfile

    def run(text: str) -> int:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for sub in ("library/atoms", "library/compositions"):
                (root / sub).mkdir(parents=True)
            (root / "library/atoms/a.md").write_text(text, encoding="utf-8")
            return len(check_part_order(load_patterns(root)))

    cases = [
        ("a reason first", "# A\n\n## Why\n\nBecause a retry repeats, the record keeps one entry.\n", 1),
        ("a reason first after a sentence", "# A\n\n## Why\n\nIt keeps one. Since a retry repeats, it writes once.\n", 1),
        ("the point first, then the reason", "# A\n\n## Why\n\nThe record keeps one entry because a retry repeats.\n", 0),
        ("a person and a date that close the sentence", "# A\n\n## Why\n\nThe record keeps one entry (Scott, 2026-11-20).\n", 0),
        ("a person and a date mid-sentence", "# A\n\n## Why\n\nThe record keeps one entry (Scott, 2026-11-20) and nothing else.\n", 1),
        ("a rule in a fence", "# A\n\n```\nRule 1: Since the call repeats, the atom MUST write once (Scott, 2026-11-20) now.\n```\n", 0),
    ]
    for label, text, want in cases:
        got = run(text)
        if got != want:
            problems.append(f"P-part-order: {label}: {got} finding(s), want {want}")
    return len(cases)


# ── The standard sentences, pinned synthetically ──────────────────────────── #
# Unit `method: the forms of the tree reorganisation and the standard sentences` (Scott 2026-11-19): a key, a key within an
# owner, a link and a range each have one sentence in GRACE-lang, and every record is a declared Type. Each advisory is
# pinned from both sides: the standard sentence is silent, and the variant the CQL trial found (or one of its kind) fires
# its own code once and no other.
STD_HEAD = """Term qualifiers: `migrated` — rewritten in GRACE lang v0.75 (2026-11-20).

Term positive count: a whole number, one or more.

#### Cart

Kind:       Type

#### Line

Kind:       Type

#### Cart Id

Kind:       Field
Field of:   Cart
Projection: cart_id

#### Item Reference

Kind:       Field
Field of:   Line
Projection: item_reference

#### Quantity

Kind:       Field
Field of:   Line
Projection: quantity

"""

STD_CASES = (
    # (what, the rule or entry, the code it fires, or None where the standard form is silent)
    ("a key in its sentence", "Invariant 1.1: Two carts MUST NOT share a cart id.", None),
    ("a key with a qualifier", "Invariant 1.1: Two distinct landed carts MUST NOT share a cart id.", "Y-key-sentence"),
    ("a key within an owner in its sentence", "Invariant 1.1: Two lines one cart carries MUST NOT share an item reference.", None),
    ("a key within an owner said with `in one`", "Invariant 1.1: Two lines in one cart MUST NOT share an item reference.", "Y-owner-key-sentence"),
    ("a link in its sentence", "Invariant 1.1: EVERY line's cart id MUST name a cart.", None),
    ("a link said with EXACTLY ONE", "Invariant 1.1: EVERY line MUST name EXACTLY ONE cart.", "Y-link-sentence"),
    ("a range in its sentence", "Invariant 1.1: EVERY line MUST carry a positive count as the line's quantity.", None),
    ("a range said with `stand as`", "Invariant 1.1: EVERY line's quantity MUST stand as a positive count.", "Y-range-sentence"),
    ("a field of a declared Type", "", None),
    ("a field of the pattern's own name", "#### Grant Id\n\nKind:       Field\nField of:   Permissions\nProjection: grant_id\n", "Y-record-type"),
)


def check_standard_sentences_synthetic(problems: list[str]) -> int:
    for what, line, want in STD_CASES:
        text = STD_HEAD + (line if line.startswith("#") else ("```\n" + line + "\n```\n" if line else ""))
        path = Path("synthetic/atoms/cart.md")
        got = sorted(f.code for f in check_standard_sentences({path: Pattern(path=path, text=text, invariant_count=1, done=False)}))
        if got != ([want] if want else []):
            problems.append(f"standard sentences: {what}: fired {got}, want {[want] if want else []}")
    return len(STD_CASES)


def check_case_rows_synthetic(problems: list[str]) -> int:
    head = "## Operations\n\n```\nOperation 1: [Stamp] MUST answer not-known.\n```\n\n| Call | Case | Answer | Effect on the punch cards |\n|---|---|---|---|\n"
    cases = (
        ("a row citing a rule that stands, answering what it names", "| [Stamp] | no code | [Not Known] | none (Operation 1) |\n", 0),
        ("a row citing a rule the page lacks", "| [Stamp] | no code | [Not Known] | none (Operation 9) |\n", 1),
        ("a row answering what its rule does not name", "| [Stamp] | full | [Full] | none (Operation 1) |\n", 1),
        ("a row citing the Execution Contract only", "| any call | read fails | `state-unavailable` | none (Execution Contract Read 1) |\n", 0),
    )
    for what, row, want in cases:
        path = Path("synthetic/atoms/cart.md")
        got = len(check_case_rows({path: Pattern(path=path, text=head + row, invariant_count=1, done=False)}))
        if got != want:
            problems.append(f"case rows: {what}: fired {got}, want {want}")
    return len(cases)


# ── The tree order, pinned on Tenure and its approved trial ──────────────── #
# spec-format.md, the section titled *The tree order*: a pattern whose first `##` is `What it is` is read against the tree
# rows of the heading table, its labels name their standard family wherever they stand (GRACE-lang Rule shape 7, Term label
# family), and its term entries are read by form. The fixed pair in tools/grace/testdata (Tenure as it stood, and the
# maintainer's trial of it in the tree order) passes the gate's label check and the linter's heading, registry and
# acceptance checks in both shapes; a tree with its order broken, or a non-standard family away from its heading, fires.
def check_tree_order_synthetic(problems: list[str]) -> int:
    import shutil
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    repo = Path(__file__).resolve().parents[2]
    data = repo / "tools" / "grace" / "testdata"
    tree = (data / "tenure.tree.md").read_text(encoding="utf-8")
    cases = (
        ("Tenure in the section shape", (data / "tenure.md").read_text(encoding="utf-8"), set()),
        ("Tenure in the tree order", tree, set()),
        ("the tree with Optional before While something is so",
         tree.replace("## While something is so\n", "## Optional placeholder\n", 1).replace("## Optional\n", "## While something is so\n", 1).replace("## Optional placeholder\n", "## Optional\n", 1),
         {"H-heading"}),
        ("the tree with the invariants under their old two headings",
         tree.replace("## What is and what should never be (Invariants)\n", "## Always true\n", 1), {"H-heading"}),
        ("the tree with a section heading left in it", tree.replace("## Source\n", "## Standards references\n", 1), {"H-heading"}),
        ("the tree with a non-standard family away from its heading",
         tree.replace("Identity 1: The atom MUST identify", "Tenure policy 1: The atom MUST identify", 1), {"R-label-heading"}),
    )
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        for sub in ("library/atoms", "library/compositions"):
            (root / sub).mkdir(parents=True)
        shutil.copy(repo / "how" / "spec-format.md", _w(root / "how" / "spec-format.md"))
        for what, text, want in cases:
            f = root / "library" / "atoms" / "tenure.md"
            f.write_text(text, encoding="utf-8")
            pats = load_patterns(root)
            got = {x.code for x in scan(f) if not x.code.startswith("W-")}
            for fn in (lambda: check_heading_standard(root, pats), lambda: check_term_registry(pats), lambda: check_term_coverage(pats),
                       lambda: check_dead_anchors(pats), lambda: check_acceptance_surface(pats), lambda: check_term_kind(root, pats)):
                got |= {x.code for x in fn()}
            if got != want:
                problems.append(f"tree order: {what}: fired {sorted(got)}, want {sorted(want)}")
    return len(cases)


# ── W-stale-census, both readings, pinned synthetically ───────────────────── #
# The count reading was built at council read 33 against hand-written family
# counts and compares only the counts somebody already wrote down. The list
# reading was added at council read 63, when `Reconciliation` crossed Standard
# label 4's threshold of three in silence because section 18 named it nowhere — the
# census list being the second hand-census, which is read 58's lesson one layer
# out. Pinned without a victim: a throwaway grammar, a throwaway watch list and
# two throwaway patterns, so the fixtures cannot die when a corpus family's count
# moves. The list is its own page, watch-list.md, since GRACE-lang v0.70; the
# standard set is spec-format.md's table *Rule families* since v0.72, and a
# grammar still carrying the old `Term standard label family` list is no
# longer read for it (fixture 5).
CENSUS_SPEC_FORMAT = """## Heading standard

### Rule families

| Family | Heading it labels | Shape | Meaning |
|---|---|---|---|
| Identity | Identity model | both | what identifies a record |
| Invariant | Invariants | both | a property of every reachable state |
| Promoted | Promoted | composition | a family the table promoted |

### Retired heading names
"""

CENSUS_GRAMMAR = """### 5. Core Rule Shape

Term standard label family: `Identity` (what identifies an instance) | `Invariant` (a property of every reachable state) | `Relic` (a family only the old grammar line listed).
"""

CENSUS_WATCH_LIST = """#### Watch list: repeated cures, counted until stated once

- **a label family recurring across specs outside the standard set**: {listing}.
"""

CENSUS_PATTERN = """Term qualifiers: `migrated` — rewritten in GRACE lang v0.40 (2026-09-14).

```
{family} 1: The composition MUST stand.
Invariant 1.1: The composition MUST stand.
```
"""


def check_census_synthetic(problems: list[str]) -> None:
    import tempfile

    def run(listing: str, families: list[tuple[str, str]]) -> set[str]:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            _w(root / "how" / "GRACE-lang.md").write_text(CENSUS_GRAMMAR, encoding="utf-8")
            _w(root / "how" / "spec-format.md").write_text(CENSUS_SPEC_FORMAT, encoding="utf-8")
            _w(root / "essays" / "watch-list.md").write_text(
                CENSUS_WATCH_LIST.format(listing=listing), encoding="utf-8")
            pats = {}
            for stem, fam in families:
                path = root / f"{stem}.md"
                text = CENSUS_PATTERN.format(family=fam)
                pats[path] = Pattern(path=path, text=text,
                                     invariant_count=1, done=False)
            return {f.code + "|" + f.message for f in check_stale_census(root, pats)}

    three = [("a", "Ghost"), ("b", "Ghost"), ("c", "Ghost")]
    # (1) a family at three the list does not name must fire
    got = run("", three)
    if not any("names no `Ghost`" in m for m in got):
        problems.append("W-stale-census: a family at three specs the watch list "
                        "does not name did not fire — the list reading is dead")
    # (2) the same family, named with the right count, must stay silent
    got = run("", [("a", "Ghost"), ("b", "Ghost")])
    got_named = {m for m in got if "Ghost" in m}
    if got_named:
        problems.append("W-stale-census: fired on a family at two specs — "
                        "below Standard label 4's threshold, so it is not a candidate")
    # (3) a standard family at three must stay silent: the table *Rule families*
    #     owns it and it is not a promotion candidate
    got = run("", [("a", "Identity"), ("b", "Identity"), ("c", "Identity")])
    if any("Identity" in m for m in got):
        problems.append("W-stale-census: fired on a standard label family — "
                        "the table *Rule families* owns those and they never stand as candidates")
    # (3b) a family the table promoted leaves the census: silent at three
    got = run("", [("a", "Promoted"), ("b", "Promoted"), ("c", "Promoted")])
    if any("Promoted" in m for m in got):
        problems.append("W-stale-census: fired on a family the table *Rule families* "
                        "lists — a promoted family leaves the census of candidates")
    # (5) the grammar's old Term line is no authority since v0.72: a family only
    #     it lists stands as a candidate at three, and fires unnamed
    got = run("", [("a", "Relic"), ("b", "Relic"), ("c", "Relic")])
    if not any("names no `Relic`" in m for m in got):
        problems.append("W-stale-census: a family only the grammar's old Term line "
                        "lists was read as standard — the table is the one list (v0.72)")
    # (4) the count reading still works: a listed family whose count is wrong
    got = run("`Wraith` (9)", [("a", "Wraith"), ("b", "Wraith")])
    if not any("`Wraith` is in 9 specs" in m for m in got):
        problems.append("W-stale-census: a listed family with a stale count did "
                        "not fire — the count reading is dead")


# ── M-orphan-forthcoming, pinned synthetically ─────────────────── #
# A migrated spec that delegates to a `*(forthcoming)*` pattern the roadmap does
# not carry is pointing at a home nobody has written down. Council read 68 found
# sixteen such names at once, so the shapes are pinned without a victim -- a
# corpus pin would go stale the moment one of them lands.

ORPHAN_SPEC = """# Ghost Pattern

{body}

## Terms

Term qualifiers: {qualifier}
"""


def check_orphan_synthetic(problems: list[str]) -> None:
    import tempfile

    def run(body: str, roadmap: str, qualifier: str = "`migrated` — rewritten in GRACE lang v0.41 (2026-09-15).") -> set[str]:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            _w(root / "log" / "roadmap.md").write_text(roadmap, encoding="utf-8")
            path = root / "ghost.md"
            text = ORPHAN_SPEC.format(body=body, qualifier=qualifier)
            pats = {path: Pattern(path=path, text=text,
                                  invariant_count=1, done=False)}
            return {f.message for f in check_orphan_forthcoming(root, pats)}

    # (1) a named forthcoming the roadmap does not carry must fire
    got = run("A **Spectre Ledger** *(forthcoming)* owns the rest.", "# Roadmap\n")
    if not any("Spectre Ledger" in m for m in got):
        problems.append("M-orphan-forthcoming: a named forthcoming with no roadmap "
                        "row did not fire — the roadmap reading is dead")
    # (2) the same name, carried by the roadmap, must stay silent
    got = run("A **Spectre Ledger** *(forthcoming)* owns the rest.",
              "# Roadmap\n\n- **Spectre Ledger** — a row.\n")
    if got:
        problems.append("M-orphan-forthcoming: fired on a name the roadmap carries "
                        "— a listed home is not an orphan")
    # (3) a *linked* forthcoming is D-stale-forthcoming's, never this check's
    got = run("See [Spectre Ledger](./atoms/spectre-ledger.md) *(forthcoming)*.",
              "# Roadmap\n")
    if got:
        problems.append("M-orphan-forthcoming: fired on a linked forthcoming — "
                        "those are check_stale_forthcoming's and would double-report")
    # (4) an unmigrated spec is exempt: the whitelist rule is the corpus's
    got = run("A **Spectre Ledger** *(forthcoming)* owns the rest.", "# Roadmap\n",
              qualifier="none declared.")
    if got:
        problems.append("M-orphan-forthcoming: fired on an unmigrated spec — "
                        "only a migrated spec is held to the language's rules")
    # (5) a bare single word before the marker is a fragment, not a pattern name
    got = run("An audit **Log** *(forthcoming)* owns the rest.", "# Roadmap\n")
    if got:
        problems.append("M-orphan-forthcoming: fired on a single-word fragment — "
                        "a pattern name carries a space or a hyphen")
    # (6) a pattern that exists has its row: roadmap.md's State table prints every
    # pattern from _data/patterns.json, so its title needs no hand-kept row
    got = run("A **Ghost Pattern** *(forthcoming)* owns the rest.", "# Roadmap\n")
    if got:
        problems.append("M-orphan-forthcoming: fired on the name of a pattern that "
                        "exists — the generated State table carries its row")
    # (7) roadmap.hist.md is record, not the planning surface: a name only it carries is an orphan
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        _w(root / "log" / "roadmap.md").write_text("# Roadmap\n", encoding="utf-8")
        _w(root / "log" / "roadmap.hist.md").write_text("- **Spectre Ledger** — a row.\n", encoding="utf-8")
        path = root / "ghost.md"
        text = ORPHAN_SPEC.format(body="A **Spectre Ledger** *(forthcoming)* owns the rest.",
                                  qualifier="`migrated` — rewritten in GRACE lang v0.41 (2026-09-15).")
        got = {f.message for f in check_orphan_forthcoming(
            root, {path: Pattern(path=path, text=text, invariant_count=1, done=False)})}
    if not any("Spectre Ledger" in m for m in got):
        problems.append("M-orphan-forthcoming: read roadmap.hist.md as the planning "
                        "surface — the record lists no home")
    # (8) E-count-drift reads readme.md and not roadmap.md, which prints its state
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        claim = "**9 done patterns (4 done compositions)**\n"
        _w(root / "log" / "roadmap.md").write_text(claim, encoding="utf-8")
        (root / "readme.md").write_text(claim, encoding="utf-8")
        path = root / "library" / "atoms" / "ghost.md"
        got = {f.path.name for f in check_counts(
            root, {path: Pattern(path=path, text="# Ghost\n", invariant_count=1, done=True)})}
    if got != {"readme.md"}:
        problems.append(f"E-count-drift: fired in {sorted(got)}, want readme.md only — "
                        "roadmap.md prints its state and is not read")


# ── D-stale-forthcoming's window, pinned synthetically ───────────────────── #
# The marker must decorate the link it follows. Reserve from Pool lists
# `[Audit Trail](./audit-trail.md); Reversal *(forthcoming)*`, and the day Audit
# Trail grounded the check read Reversal's marker as Audit Trail's (2026-10-04).

def check_stale_forthcoming_window(problems: list[str]) -> None:
    if not DECORATING_FORTHCOMING.search("See [Ghost](./ghost.md) *(forthcoming)*."):
        problems.append("D-stale-forthcoming: a marker directly after its link "
                        "is no longer read as decorating the link")
    if not DECORATING_FORTHCOMING.search("[Ghost](./ghost.md), an atom *(forthcoming)*"):
        problems.append("D-stale-forthcoming: a marker a few words after its "
                        "link is no longer read as decorating the link")
    if DECORATING_FORTHCOMING.search(
            "[Ghost](./ghost.md); Spectre Ledger *(forthcoming)*; [Wisp](./wisp.md)"):
        problems.append("D-stale-forthcoming: the next list item's marker is "
                        "read as decorating the link before the semicolon")


# ── Y-acceptance-surface, pinned synthetically ────────────────────────────── #
# Presence became mandatory at council read 65, after three atoms took the
# then-optional Generation acceptance section by saying nothing and eleven
# compositions rested checks on them. Two shapes satisfy it and the third is the
# defect, so all three are pinned without a victim -- a corpus pin here would
# die the day the three atoms gained their sections, which is the same
# perishability P-atomic-audit's pins had.
ACCEPT_HEAD = """Term qualifiers: `migrated` — rewritten in GRACE lang v0.41 (2026-09-14){decline}.

"""
ACCEPT_SECTION = """## Generation acceptance

### Conformance checks

```
Check 1.1: An auditor MUST find the thing (Operation 1).
```
"""
ACCEPT_EMPTY_SECTION = """## Generation acceptance

An implementation is acceptable when an auditor can read the store.
"""


def check_acceptance_synthetic(problems: list[str]) -> None:
    def run(name: str, text: str) -> set[str]:
        path = Path(f"synthetic/atoms/{name}.md")
        pat = Pattern(path=path, text=text, invariant_count=1, done=False)
        return {f.message for f in check_acceptance_surface({path: pat})}

    # (1) a section carrying a Check rule is the ordinary satisfying shape
    if run("has_section", ACCEPT_HEAD.format(decline="") + ACCEPT_SECTION):
        problems.append("Y-acceptance-surface: fired on a spec carrying a section "
                        "with a Check rule — the ordinary satisfying shape")
    # (2) a declared decline naming an owner is the other satisfying shape
    declined = ACCEPT_HEAD.format(
        decline="; `audit declined` — the audit surface is owned by Audit Trail")
    if run("declined", declined):
        problems.append("Y-acceptance-surface: fired on a declared decline that "
                        "names an owner — a decline by delegation is admitted")
    # (3) silence is the defect
    got = run("silent", ACCEPT_HEAD.format(decline=""))
    if not any("states no acceptance posture" in m for m in got):
        problems.append("Y-acceptance-surface: did not fire on a migrated spec "
                        "with no section and no decline — silence is the one "
                        "thing the rule outlaws")
    # (4) a section with no Check rule is silence wearing a heading
    got = run("empty", ACCEPT_HEAD.format(decline="") + ACCEPT_EMPTY_SECTION)
    if not any("no `Check` and no" in m for m in got):
        problems.append("Y-acceptance-surface: did not fire on a section carrying "
                        "no Check and no External check rule")
    # (5) a decline naming no owner is silence with a label on it
    got = run("ownerless", ACCEPT_HEAD.format(decline="; `audit declined` — "))
    if not any("names no owner" in m for m in got):
        problems.append("Y-acceptance-surface: did not fire on a decline naming "
                        "no owner — by delegation, never by silence")
    # (6) an unmigrated spec is not held to the rule at all
    if run("unmigrated", "Term qualifiers: none.\n"):
        problems.append("Y-acceptance-surface: fired on an unmigrated spec — the "
                        "rule reaches the migrated corpus only")


def check_doubled_section_synthetic(problems: list[str]) -> None:
    """M-section-doubled — widened at council read 72 from the one heading it
    was built on. Five fixtures: the two doubling shapes fire, and the three
    that look like doubling to a careless reader stay silent."""
    def run(name: str, text: str) -> set[str]:
        path = Path(f"synthetic/atoms/{name}.md")
        pat = Pattern(path=path, text=text, invariant_count=1, done=False)
        return {f.message for f in check_migration_seam({path: pat})}

    # (1) the specimen the narrow check was built on, still caught
    got = run("terms_twice", "## Terms\n\nx\n\n## Intent\n\ny\n\n## Terms\n\nz\n")
    if not any("## Terms` twice" in m for m in got):
        problems.append("M-section-doubled: did not fire on two `## Terms` "
                        "headings — council read 30's own specimen")
    # (2) the shape the narrow cut could not see
    got = run("accept_twice",
              "## Generation acceptance\n\nx\n\n## Standards references\n\ny\n"
              "\n## Generation acceptance\n\nz\n")
    if not any("## Generation acceptance` twice" in m for m in got):
        problems.append("M-section-doubled: did not fire on a doubled section "
                        "other than Terms — the narrowing this check was widened out of")
    # (3) a doubled subsection is the same defect one level down
    got = run("sub_twice",
              "## A\n\n### External checks\n\nx\n\n## B\n\n### External checks\n\ny\n")
    if not any("### External checks` twice" in m for m in got):
        problems.append("M-section-doubled: did not fire on a doubled `###` heading")
    # (4) distinct headings at one level are the ordinary shape
    if run("distinct", "## Terms\n\nx\n\n## Intent\n\ny\n\n## Status\n\nz\n"):
        problems.append("M-section-doubled: fired on a spec whose headings are "
                        "all distinct — the ordinary shape")
    # (5) one name at two levels is two different sections, not a doubling
    if run("two_levels", "## Examples\n\nx\n\n### Examples\n\ny\n"):
        problems.append("M-section-doubled: fired on one name at `##` and `###` — "
                        "a subsection is not a second copy of its parent")


def check_caps_synthetic(problems: list[str]) -> None:
    """R-caps (tools/grace/check.py) — landed at council read 79, when
    WHILE, WHERE and EXIST were found in three normative rules both checkers
    passed. Six fixtures, one per shape the split has to hold."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import unreserved_capitals  # noqa: E402
    cases = (
        ("a watched form", "A reader MUST NOT read x WHILE y = no.", ["WHILE"], []),
        ("an inflection of a reserved token", "IF the candidates EXIST THEN x MUST drop y.", ["EXIST"], []),
        ("a provisional form", "x DEGRADES TO y.", ["DEGRADES", "TO"], []),
        ("a proper noun in capitals", "A deployment under SOX MUST NOT set advisory.", [], ["SOX"]),
        ("reserved tokens only", "IF x EXISTS AND y EXCEEDS z THEN EVERY w MUST NOT EXCEED v ONLY AFTER u.", [], []),
        ("a code span quoting a form", "A spec MUST mark a `DEGRADES TO` pairing.", [], []),
    )
    for name, text, shaped, other in cases:
        got = unreserved_capitals(text)
        if got != (shaped, other):
            problems.append(f"R-caps: {name} read as {got}, expected {(shaped, other)}")


def check_heading_synthetic(problems: list[str]) -> None:
    """H-heading — landed at council read 80. Nine fixtures against the real
    standard: a conforming atom stays silent, and so does one whose Decisions
    are folded into a <details> (2026-10-28), and each of the seven defect
    shapes fires."""
    root = Path(__file__).resolve().parents[2]
    head = "Term qualifiers: `migrated` — rewritten in GRACE lang v0.44 (2026-09-15).\n\n"
    good = ["Summary", "Intent", "Structure", "### Identity model", "### State", "### Operations",
            "### Invariants", "### Store instance model", "Examples", "### Walkthrough",
            "Generation acceptance", "### Conformance checks", "Non-goals", "Edge cases",
            "### Clock semantics", "### Concurrency", "### The aggregate question",
            "Composition notes", "Terms", "### Vocabulary", "Standards references",
            "Status", "Ledger", "Decisions"]

    def page(names: list[str]) -> str:
        return head + "".join(("" if n.startswith("#") else "## ") + n + "\n\nx\n\n" for n in names)

    def run(name: str, names: list[str], text: str | None = None) -> set[str]:
        path = Path(f"synthetic/atoms/{name}.md")
        pat = Pattern(path=path, text=page(names) if text is None else text, invariant_count=1, done=False)
        return {f.message for f in check_heading_standard(root, {path: pat})}

    if run("good", good):
        problems.append(f"H-heading: fired on a conforming atom: {run('good', good)}")
    if run("folded", good, _fold(page(good))):
        problems.append(f"H-heading: fired on an atom whose Decisions are folded: "
                        f"{run('folded', good, _fold(page(good)))}")
    cases = (
        ("loose_family", [n if n != "### Clock semantics" else "## Clock semantics" for n in good], "is not a section"),
        ("wrong_parent", [n for n in good if n != "### Concurrency"][:6] + ["### Concurrency"] + [n for n in good if n != "### Concurrency"][6:], "belongs under"),
        ("out_of_order", ["Intent", "Summary"] + good[2:], "comes after"),
        ("unplaced_first", good[:3] + ["### Store instance model"] + [n for n in good[3:] if n != "### Store instance model"], "placed headings come first"),
        ("missing", [n for n in good if n != "### Vocabulary"], "requires"),
        ("retired_name", good[:7] + ["### Configuration"] + good[7:], "second name"),
        ("plural", [n if n != "### Operations" else "### Operation" for n in good], "second name"),
    )
    for name, names, needle in cases:
        if not any(needle in m for m in run(name, names)):
            problems.append(f"H-heading: {name} did not fire ({needle!r})")


def check_decl_form_synthetic(problems: list[str]) -> None:
    """D-decl-form (tools/grace/check.py) — landed with the `Term name:` form at
    council read 86. Five fixtures: the form stays silent, and the retired
    separator, a backticked name, a missing space and a missing period fire."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = "Term qualifiers: `migrated` — rewritten in GRACE lang v0.45 (2026-09-15).\n\n"
    cases = (
        ("the form", "Term clock offset allowance: the declared envelope.\n", False),
        ("the retired separator", "Terms \u203a `clock offset allowance`: the declared envelope.\n", True),
        ("a backticked name", "Term `clock offset allowance`: the declared envelope.\n", True),
        ("no space after the colon", "Term clock offset allowance:the declared envelope.\n", True),
        ("no closing period", "Term clock offset allowance: the declared envelope\n", True),
        ("a bullet heading over the form", "- **clock_offset_allowance**\n  Term clock_offset_allowance: the declared envelope.\n", False),
        ("a bold-bullet declaration", "- **clock_offset_allowance** — the declared envelope.\n", True),
        ("a backticked bold-bullet declaration", "- **`clock_offset_allowance`** — the declared envelope.\n", True),
    )
    with tempfile.TemporaryDirectory() as d:
        for name, line, fires in cases:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(head + line, encoding="utf-8")
            got = any(x.code == "D-decl-form" for x in scan(f))
            if got != fires:
                problems.append(f"D-decl-form: {name} {'did not fire' if fires else 'fired'}")


def check_tombstone_form_synthetic(problems: list[str]) -> None:
    """D-tombstone-form (tools/grace/check.py) — landed with `Deleted:` at council
    read 87. Five fixtures: a tombstone written first keeps the rules beneath it
    live, the retired NOTE shape and two malformed lines fire, and the form is silent."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: `migrated` — rewritten in GRACE lang v0.46 (2026-09-15).\n\n"
            "Term record verbs: read.\n\n## Structure\n\n### Operations\n\n")
    def run(block: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(head + "```\n" + block + "```\n", encoding="utf-8")
            return scan(f)
    # the rule beneath uses an undeclared verb, so C-verb firing proves the rule was read
    got = run("Deleted: Operation 1. Operation 3 owns it.\nOperation 2: The atom MUST write the store.\n")
    codes = {x.code for x in got}
    if codes & {"D-tombstone-form", "F-unlabelled", "F-fence-first"} or "C-verb" not in codes:
        problems.append(f"D-tombstone-form: a tombstone written first fired or demoted the block ({sorted(codes)})")
    for name, block in (
        ("the retired NOTE shape", "Operation 2: The atom MUST read the store.\nNOTE: Operation 1 deleted — Operation 3 owns it.\n"),
        ("no period after the label", "Operation 2: The atom MUST read the store.\nDeleted: Operation 1 Operation 3 owns it.\n"),
        ("no closing period", "Operation 2: The atom MUST read the store.\nDeleted: Operation 1. Operation 3 owns it\n"),
        ("no label", "Operation 2: The atom MUST read the store.\nDeleted: the old rule. Operation 3 owns it.\n"),
    ):
        if not any(x.code == "D-tombstone-form" for x in run(block)):
            problems.append(f"D-tombstone-form: {name} did not fire")


TOMB_PAGE = ("Term qualifiers: `migrated` — rewritten in GRACE lang v0.46 (2026-09-15).\n\n"
             "Term record verbs: read.\n\n## Structure\n\n### Operations\n\n```\n{page}```\n")
TOMB_HISTORY = "# Synthetic — history\n\n## {section}\n\n### Structure › Operations\n\n```\n{hist}```\n"


def check_tombstone_places_synthetic(problems: list[str]) -> int:
    """GRACE-lang Hard invariant 25 (v0.71): a tombstone reserves its label on
    the page, or from the section titled *Deleted rules* of the history file
    beside it whatever the pattern's status (v0.74), and every reader reads both places. In
    check.py: a citation of a moved label resolves; a rule reusing it, a line
    there not in the form, and a label tombstoned in both places fire; a
    tombstone in another section of the history file reserves nothing. In
    lint.py: F-invariant-ref counts a moved invariant tombstone as reserved, and
    the range form reads the same families in either place. In ir.py: the
    IR carries a moved tombstone with its file, and a check naming it is told the
    owner the tombstone names. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    import ir  # noqa: E402
    from lint import check_rests_on_refs, label_families  # noqa: E402

    def run(page: str, hist: str | None, section: str = "Deleted rules", status: str | None = None):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(TOMB_PAGE.format(page=page)
                         + (f"\n## Status\n\n`{status}` — see the Ledger.\n\n## Ledger\n\n```\nstatus: {status}\n```\n"
                            if status else ""), encoding="utf-8")
            if hist is not None:
                (Path(d) / "library" / "atoms" / "synthetic.hist.md").write_text(
                    TOMB_HISTORY.format(section=section, hist=hist), encoding="utf-8")
            return [(x.path.name, x.code, x.message) for x in scan(f)]

    cite = "Operation 2: The atom MUST read the store (Operation 1).\n"
    moved = "Deleted: Operation 1. Operation 2 owns it.\n"
    n = 0
    cases = [
        # (name, page, history, section, the codes that must fire, in which file)
        ("a citation of a tombstone on the page", "Deleted: Operation 1. Operation 2 owns it.\n" + cite,
         None, "Deleted rules", set()),
        ("a citation of a moved tombstone", cite, moved, "Deleted rules", set()),
        ("a rule reusing a moved label", cite + "Operation 1: The atom MUST read the log.\n", moved,
         "Deleted rules", {("synthetic.md", "L-tombstone-reuse")}),
        ("a line in the section not in the form", cite, moved + "Deleted: the old rule. Gone.\n",
         "Deleted rules", {("synthetic.hist.md", "D-tombstone-form")}),
        ("a label tombstoned in both places", "Deleted: Operation 1. Operation 2 owns it.\n" + cite, moved,
         "Deleted rules", {("synthetic.hist.md", "L-dup-tombstone")}),
        ("a tombstone in another section", cite, moved, "Decisions", {("synthetic.md", "X-ref")}),
        ("a rule reusing a moved label, the page doing", cite + "Operation 1: The atom MUST read the log.\n",
         moved, "Deleted rules", {("synthetic.md", "L-tombstone-reuse")}, "doing"),
        ("a citation of a moved tombstone, the page doing", cite, moved, "Deleted rules", set(), "doing"),
    ]
    gating = {"L-tombstone-reuse", "D-tombstone-form", "L-dup-tombstone", "X-ref", "F-unlabelled",
              "F-fence-first"}
    for name, page, hist, section, want, *status in cases:
        n += 1
        got = {(fn, code) for fn, code, _ in run(page, hist, section, *status) if code in gating}
        if got != want:
            problems.append(f"tombstone places: {name} gave {sorted(got)}, want {sorted(want)}")
    reuse = [m for fn, code, m in run(cite + "Operation 1: The atom MUST read the log.\n", moved)
             if code == "L-tombstone-reuse"]
    n += 1
    if not reuse or "synthetic.hist.md:" not in reuse[0]:
        problems.append(f"tombstone places: the reuse message names no history file: {reuse}")

    # lint.py: the reserved invariant numbers, and the families a tombstone alone names
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "library" / "atoms").mkdir(parents=True)
        page = root / "library" / "atoms" / "x.md"
        text = ("# X\n\n- **Invariant 1 — A.**\n  ```\n  Invariant 1.1: The atom MUST keep it.\n  ```\n")
        page.write_text(text, encoding="utf-8")
        _w(root / "library" / "atoms" / "x.hist.md").write_text(TOMB_HISTORY.format(
            section="Deleted rules", hist="Deleted: Invariant 3. Invariant 1 owns it.\n"
                                          "Deleted: Fence 2. Invariant 1 owns it.\n"), encoding="utf-8")
        citer = root / "library" / "atoms" / "y.md"
        citer.write_text("# Y\n\nRests on X Invariant 3 and on X Invariant 4.\n", encoding="utf-8")
        pats = {page: Pattern(path=page, text=text, invariant_count=1, done=True)}
        got = sorted(f.message for f in check_rests_on_refs(pats, [citer]))
        n += 2
        if got != ["cites X Invariant 4, but X declares 3"]:
            problems.append(f"F-invariant-ref: a moved tombstone read wrong: {got}")
        n += 1
        moved_fams = label_families(root)
        page.write_text(text + "```\nDeleted: Invariant 3. Invariant 1 owns it.\nDeleted: Fence 2. Invariant 1 "
                        "owns it.\n```\n", encoding="utf-8")
        (root / "library" / "atoms" / "x.hist.md").unlink()
        if label_families(root) != moved_fams:
            problems.append(f"F-range-form: the families differ with the tombstones moved: {sorted(moved_fams)}")

    # ir.py: the IR's tombstones and the proof's message
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        for sub in ("library/atoms", "library/compositions"):
            (root / sub).mkdir(parents=True)
        _w(root / "library" / "atoms" / "widget.md").write_text(
            IR_ATOM.format(dup="", bad="\nCheck 1.5: An auditor MUST find nothing (Operation 3).")
            .replace("Deleted: Operation 3. Execution Contract Read 4 owns it.\n", ""), encoding="utf-8")
        _w(root / "library" / "atoms" / "widget.hist.md").write_text(TOMB_HISTORY.format(
            section="Deleted rules", hist="Deleted: Operation 3. Execution Contract Read 4 owns it.\n"),
            encoding="utf-8")
        _w(root / "library" / "compositions" / "gadget-line.md").write_text(IR_COMPOSITION.format(link=""), encoding="utf-8")
        _w(root / "library" / "execution-contract.md").write_text("**Read 4:** A refused write writes nothing.\n",
                                                   encoding="utf-8")
        docs, findings = ir.build(root)
        findings += ir.prove(root, docs)
    widget = next(x for x in docs if x["spec"] == "library/atoms/widget.md")
    n += 2
    if widget["tombstones"] != [{"label": "Operation 3", "text": "Execution Contract Read 4 owns it.",
                                  "line": 8, "file": "library/atoms/widget.hist.md"}]:
        problems.append(f"IR: a moved tombstone read wrong: {widget['tombstones']}")
    if [f[3] for f in findings] != ["Check 1.5 names Operation 3, which the pattern tombstones "
                                    "(library/atoms/widget.hist.md:8: Execution Contract Read 4 owns it.)"]:
        problems.append(f"IR: a check naming a moved tombstone was told {findings}")
    return n


def check_range_form_synthetic(problems: list[str]) -> int:
    """F-range-form, the range resolvers — landed with `Family N through M` at
    council read 88. The form, a quoted retired form, a label-shaped phrase from
    no family and a move stay silent; the four retired forms, a backward range,
    a one-label range and a shape change fire. check.py resolves a range's last
    label, and cites.py's range covers the minors of its majors and nothing past
    its end. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    from cites import in_range  # noqa: E402
    grammar = ("```\nOperation 1: x.\nInvariant 2.1: x.\nreconcile step 5.2: x.\n```\n")
    silent = ["Operation 3 through 7", "Invariant 2.1 through 2.4",
              "reconcile step 5.2 through 5.4", "the retired `Operation 3–7`",
              "GDPR Articles 5–6", "renumbered Operation 3 to Operation 7",
              "quoted `all Operation invariants (1–8)`"]
    firing = ["Operation 3–7", "Operation 3 through Operation 7", "Operations 3–7",
              "Operation 3 to 7", "Operation 7 through 3", "Operation 2 through 2",
              "Invariant 2.1 through 4", "all Operation invariants (1–8)",
              "EVERY Invariant (2.1–2.4)"]
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        _w(root / "how" / "GRACE-lang.md").write_text(grammar, encoding="utf-8")
        doc = root / "doc.md"
        doc.write_text("\n".join(silent + firing) + "\n", encoding="utf-8")
        lines = {f.line for f in check_range_form(root)}
    for i, case in enumerate(silent, start=1):
        if i in lines:
            problems.append(f"F-range-form: fired on {case!r}")
    for i, case in enumerate(firing, start=len(silent) + 1):
        if i not in lines:
            problems.append(f"F-range-form: did not fire on {case!r}")
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "library" / "atoms" / "synthetic.md"
        f.parent.mkdir(parents=True)
        f.write_text("Term qualifiers: `migrated` — rewritten in GRACE lang v0.47 (2026-09-15).\n\n"
                     "Term record verbs: read.\n\n## Structure\n\n### Operations\n\n```\n"
                     "Operation 1: The atom MUST read the store.\n"
                     "Operation 2: The atom MUST read the store (Operation 1 through 5).\n```\n",
                     encoding="utf-8")
        if not any(x.code == "X-ref" and "Operation 5" in x.message for x in scan(f)):
            problems.append("check.py X-ref: a range whose last label is missing resolved")
        f.write_text("Term qualifiers: `migrated` — rewritten in GRACE lang v0.47 (2026-09-15).\n\n"
                     "Term record verbs: read.\n\nSee [Ghost](./ghost.md).\n\n## Structure\n\n### Operations\n\n```\n"
                     "Operation 1: The atom MUST read the store (Ghost Operation 9c).\n"
                     "Operation 2: The atom MUST read the store (Wisp Operation 8).\n```\n",
                     encoding="utf-8")
        got = [x.message for x in scan(f) if x.code == "X-ref"]
        if any("Operation 9c" in m for m in got):
            problems.append("check.py X-ref: fired on a linked spec's label cited by the spec's name")
        if not any("Operation 8" in m for m in got):
            problems.append("check.py X-ref: a label after a name the file does not link resolved")
    # a citation of a label the Execution Contract or the grammar does not carry
    # fires X-contract-ref; one it carries, a range of them, and a quoted one do not
    contract_cases = [   # (the citation as written, the label the finding names, or None)
        ("Execution Contract Logic confinement 3", None),
        ("Execution Contract Logic confinement 99", "Execution Contract Logic confinement 99"),
        ("Execution Contract Read 1 through 4", None),
        ("Execution Contract Read 1 through 98", "Execution Contract Read 98"),
        ("Execution Contract Database 5", None), ("Execution Contract Conformance 1", None),
        ("GRACE-lang Hard invariant 28", None),
        ("GRACE-lang Hard invariant 997", "GRACE-lang Hard invariant 997"),
        ("GRACE-lang v0.69, Standard label 13", None),
        ("GRACE-lang v0.69, Standard label 996", "GRACE-lang Standard label 996"),
        ("`Execution Contract Logic confinement 995`", None),
        ("Execution Contract Fence 5", "Execution Contract Fence 5")]
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "library" / "atoms" / "synthetic.md"
        f.parent.mkdir(parents=True)
        body = [f"Operation {i}: The atom MUST read the store ({cite})." for i, (cite, _) in enumerate(contract_cases, 1)]
        f.write_text("Term qualifiers: `migrated` — rewritten in GRACE lang v0.47 (2026-09-15).\n\n"
                     "Term record verbs: read.\n\n## Structure\n\n### Operations\n\n```\n"
                     + "\n".join(body) + "\n```\n", encoding="utf-8")
        fired = {x.message.split(",")[0].removeprefix("reference to ") for x in scan(f) if x.code == "X-contract-ref"}
        want = {named for _, named in contract_cases if named}
        if fired != want:
            problems.append(f"check.py X-contract-ref: fired on {sorted(fired - want)}, missed {sorted(want - fired)}")
    covers = [("Invariant 4.2", True), ("Invariant 1", True), ("Invariant 5.1", False),
              ("Operation 2", False), ("Invariant step 2.1", False)]
    for label, want in covers:
        if in_range(label, "Invariant", " 1", "4") != want:
            problems.append(f"cites.py in_range: `Invariant 1 through 4` on {label} gave {not want}")
    return len(silent) + len(firing) + 1 + len(covers) + len(contract_cases)


def check_notation_synthetic(problems: list[str]) -> int:
    """N-retired-sign, X-page-citation and V-views-current — landed with the
    section sign's closing at council read 222. Each is shown to fire on its
    violation and stay silent on the lawful forms. Returns the fixture count."""
    import shutil
    import tempfile
    S = "\u00a7"
    n = 0
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "library" / "atoms").mkdir(parents=True)
        _w(root / "library" / "atoms" / "a.md").write_text(
            "## Examples\n\nsee " + S + "State here\n\nquoted `" + S + "State` here\n\n"
            "## Decisions\n\n- **2026-09-01 \u2014 x.** per " + S + "State\n", encoding="utf-8")
        (root / "log.md").write_text(
            "---\nparent: Project Log\n---\n\n### 2026-06-06 \u2014 entry\n\nsee " + S + "A\n\n"
            "### Standing\n\nlive " + S + "B\n\n## Undated\n\nlive " + S + "C\n", encoding="utf-8")
        (root / "tool.py").write_text("x = '" + S + "'  # hunts the form\ny = '" + S + "'\n", encoding="utf-8")
        # the grammar's Changes section, moved beside it at v0.66
        _w(root / "how" / "GRACE-lang.hist.md").write_text(
            "# h\n\n## Changes\n\nNOTE:\nv0.37 (2026-09-12): per " + S + "21\n\n"
            "## The Watch list at v0.65\n\nlive " + S + "D\n", encoding="utf-8")
        # the register, moved out of governance.md into its history file on 2026-11-13
        _w(root / "how" / "governance.hist.md").write_text(
            "# h\n\nopening " + S + "E\n\n### The register\n\n"
            "- **Council read 1 \u2014 x, 2026-09-10.** per " + S + "21\n  more " + S + "22\n", encoding="utf-8")
        _w(root / "how" / "governance.md").write_text(
            "- **Council read 1 \u2014 x, 2026-09-10.** per " + S + "21\n", encoding="utf-8")
        # the roadmap's dated record, moved whole out of roadmap.md on 2026-11-13
        _w(root / "log" / "roadmap.hist.md").write_text(
            "# h\n\nopening " + S + "F\n\n## Current state\n\nundated " + S + "G\n", encoding="utf-8")
        hits = {(f.path.name, f.line) for f in check_retired_sign(root)}
        want = {("a.md", 3), ("log.md", 15), ("tool.py", 2), ("GRACE-lang.hist.md", 10),
                ("governance.hist.md", 3), ("governance.md", 1)}
        quiet = {("a.md", 5), ("a.md", 9), ("log.md", 7), ("log.md", 11), ("GRACE-lang.hist.md", 6),
                 ("governance.hist.md", 7), ("governance.hist.md", 8),
                 ("roadmap.hist.md", 3), ("roadmap.hist.md", 7)}
        for w in want:
            if w not in hits:
                problems.append(f"N-retired-sign: did not fire at {w}")
        for q in quiet:
            if q in hits:
                problems.append(f"N-retired-sign: fired at {q}")
        n += len(want) + len(quiet)
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "t.md").write_text("## Real heading \u2014 sub\n\n**An entry (2026-01-01).** text\n", encoding="utf-8")
        (root / "p.md").write_text(
            "the section titled *Real heading* in `t.md`\n"
            "the entry *An entry* in [T](./t.md)\n"
            "the section titled *No such heading* in `t.md`\n"
            "the section titled *Moved heading* in `t.md`\n", encoding="utf-8")
        # t.md's history file: its sections are t.md's, and it cites t.md's own
        (root / "t.hist.md").write_text(
            "# h\n\n## Moved heading\n\nthe section titled *Real heading*\n"
            "the section titled *Nowhere at all*\n", encoding="utf-8")
        hits = {(f.path.name, f.line) for f in check_page_citations(root)}
        if hits != {("p.md", 3), ("t.hist.md", 6)}:
            problems.append(f"X-page-citation: fired at {sorted(hits)}, want p.md 3 and t.hist.md 6")
        n += 6
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        real = Path(__file__).resolve().parents[2]
        for sub in ("library", "tools/taxonomy", "tools/grace", "tools/linter", "_data"):
            shutil.copytree(real / sub, root / sub, ignore=shutil.ignore_patterns("__pycache__"))
        for f in real.glob("*.md"):
            shutil.copy(f, root / f.name)
        for sec in ("how", "evidence", "community", "log", "essays"):
            for f in (real / sec).glob("*.md"):
                _w(root / sec / f.name).write_bytes(f.read_bytes())
        ledger = real / "tools/harness/states.tsv"          # stats.json totals it
        if ledger.exists():
            (root / "tools/harness").mkdir(parents=True)
            shutil.copy(ledger, root / "tools/harness/states.tsv")
        if check_views_current(root):
            problems.append("V-views-current: fired on the current views")
        _w(root / "library" / "graph.md").write_text((root / "library" / "graph.md").read_text(encoding="utf-8") + "\nstale\n", encoding="utf-8")
        if not check_views_current(root):
            problems.append("V-views-current: did not fire on a stale view")
        _w(root / "library" / "graph.md").write_text((root / "library" / "graph.md").read_text(encoding="utf-8").replace("\nstale\n", ""), encoding="utf-8")
        import json
        stats = json.loads((root / "_data" / "stats.json").read_text(encoding="utf-8"))
        (root / "_data" / "stats.json").write_text(json.dumps({**stats, "commits": 1}), encoding="utf-8")
        if check_views_current(root):
            problems.append("V-views-current: fired on a stats.json that differs only in commits")
        (root / "_data" / "stats.json").write_text(json.dumps({**stats, "patterns": 1}), encoding="utf-8")
        if not check_views_current(root):
            problems.append("V-views-current: did not fire on a stale stats.json")
        n += 4
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "library" / "atoms").mkdir(parents=True)
        _w(root / "library" / "atoms" / "a.md").write_text("Fifty-plus specifications and 52 grounded.\n", encoding="utf-8")
        (root / "readme.md").write_text(
            "> Fifty-plus specifications are a lot.\n"
            "{{ site.data.stats.patterns }} patterns, {{ site.data.stats.done }} done.\n"
            "52 grounded patterns today.\n"
            "On 2026-11-06 the library held 58 patterns.\n"
            "the `58 patterns` form is quoted.\n"
            "```\n52 grounded\n```\n"
            "Three patterns share it.\n"
            "61 done today.\n", encoding="utf-8")
        # the roadmap's record is in roadmap.hist.md; roadmap.md prints its state
        _w(root / "log" / "roadmap.hist.md").write_text("A ledger: 52 grounded, 58 patterns.\n", encoding="utf-8")
        _w(root / "log" / "roadmap.md").write_text("State: 52 grounded patterns.\n", encoding="utf-8")
        _w(root / "how" / "open-questions.md").write_text("A register: thirty-seven grounded patterns.\n", encoding="utf-8")
        # the grammar's Watch list, its own page since GRACE-lang v0.70, counts at the read it names
        _w(root / "essays" / "watch-list.md").write_text("Fifty-three documents at council read 101; 12 patterns.\n", encoding="utf-8")
        # the register is record in governance.hist.md; governance.md keeps only rules
        _w(root / "how" / "governance.hist.md").write_text("A register: 41 grounded patterns.\n", encoding="utf-8")
        _w(root / "how" / "governance.md").write_text("Rules: 41 grounded patterns.\n", encoding="utf-8")
        hits = {(f.path.name, f.line) for f in check_live_counts(root)}
        if hits != {("readme.md", 1), ("readme.md", 3), ("readme.md", 10), ("governance.md", 1),
                    ("roadmap.md", 1)}:
            problems.append(f"N-live-count: fired at {sorted(hits)}, want readme.md lines 1, 3 and 10, "
                            "governance.md line 1 and roadmap.md line 1")
        n += 14
    with tempfile.TemporaryDirectory() as d:
        # S-audit-claim: why.md's "zero failures" holds only while the ledger's latest lines are green
        root = Path(d)
        (root / "tools" / "harness").mkdir(parents=True)
        head = "# date\tfile\trole\tengine\tstates\tcapped\tcommands\tholds\tsatisfiable\tcounterexamples\tvacuous\tverdict\tchecker\n"

        def line(day, f, role, verdict):
            return f"{day}\t{f}\t{role}\ttla\t9\t0\t-\t-\t-\t-\t-\t{verdict}\ttlc\n"

        def audit(*lines, claim=True):
            (root / "why.md").write_text("so far, zero failures.\n" if claim else "Nothing about failures here.\n", encoding="utf-8")
            (root / "tools" / "harness" / "states.tsv").write_text(head + "".join(lines), encoding="utf-8")
            return sorted((f.code, f.message.split(" is ")[0].split(", but ")[-1]) for f in check_audit_claim(root))

        green = [line("2026-11-13", "a.tla", "model", "HOLDS"), line("2026-11-13", "a-buggy.tla", "twin", "CAUGHT")]
        if audit(*green):
            problems.append("S-audit-claim: fired on a green ledger")
        if audit(*green, line("2026-11-14", "b.tla", "model", "COUNTEREXAMPLE")) != [("S-audit-claim", "b.tla (model)")]:
            problems.append("S-audit-claim: did not fire on a model that does not hold")
        if audit(*green, line("2026-11-14", "b-buggy.tla", "twin", "HOLDS")) != [("S-audit-claim", "b-buggy.tla (twin)")]:
            problems.append("S-audit-claim: did not fire on a twin that was not caught")
        if audit(line("2026-11-12", "a.tla", "model", "COUNTEREXAMPLE"), *green):
            problems.append("S-audit-claim: fired on a red line a later run of the same file replaced")
        if audit(*green, line("2026-11-14", "b.tla", "model", "ERROR")) != [("S-audit-claim", "b.tla (model)")]:
            problems.append("S-audit-claim: did not fire on a model whose latest run errored")
        if audit(*green, line("2026-11-14", "b.tla", "model", "COUNTEREXAMPLE"), claim=False):
            problems.append("S-audit-claim: fired on a page that makes no claim")
        (root / "why.md").unlink()
        if check_audit_claim(root):
            problems.append("S-audit-claim: fired with no why.md")
        n += 7
    with tempfile.TemporaryDirectory() as d:
        # O-term-kind reads the two tables of spec-format.md's section *The term entry*; heading_standard
        # reads the one table of shapes (unit `spec-format.md: the term entry, and the leftovers`)
        root = Path(d)
        _w(root / "how" / "spec-format.md").write_text(
            "## The term entry\n\n"
            "| Field | What it says | Required with | Also found with |\n|---|---|---|---|\n"
            "| `Kind` | the kind | every kind | |\n"
            "| `Field of` | the type | Field | |\n"
            "| `Projection` | the spelling | Field, Member | Type (1 of 4) |\n"
            "| `Role` | the role: one value of the closed value set of `Outcome` and `Scope` | | Member |\n\n"
            "| Kind | What it means | Entries |\n|---|---|---|\n"
            "| Type | a type | 4 |\n| Field | a field | 5 |\n| Member | a member | 3 |\n| Operation | an action | 9 |\n\n"
            "## Heading standard\n\n### Heading tables\n\n"
            "| Shape | Heading | Level | Inside | Required | Unplaced children |\n|---|---|---|---|---|---|\n"
            "| atom | Intent | 2 | | yes | no |\n| atom | State | 3 | Structure | yes | no |\n"
            "| composition | Composes | 2 | | yes | yes |\n\n### Rule families\n", encoding="utf-8")
        shapes = heading_standard((root / "how" / "spec-format.md").read_text(encoding="utf-8"))
        if [r["name"] for r in shapes["atom"]] != ["Intent", "State"] or [r["name"] for r in shapes["composition"]] != ["Composes"] \
                or shapes["atom"][1] != {"name": "State", "level": 3, "inside": "Structure", "required": "yes", "unplaced": "no"}:
            problems.append(f"H-heading: the one table of shapes read as {shapes}")

        def entries(*blocks):
            text = "Term qualifiers: migrated — rewritten in GRACE lang v0.72.\n\n## Terms\n\n" + "\n".join(blocks) + "\n## Status\n"
            path = root / "p.md"
            return sorted(f.message.split("`")[1] + " " + f.message.split("`")[-2] for f in
                          check_term_kind(root, {path: Pattern(path=path, text=text, invariant_count=1, done=False)}))
        good = ["#### A\n\nx\n\nKind: Field\nField of: T\nProjection: a\n", "#### B\n\nx\n\nKind: Member\nProjection: b\nRole: Outcome\n",
                "#### C\n\nx\n\nKind: Operation\n", "#### D\n\nx\n\nKind: Type\nProjection: d\n"]
        if entries(*good):
            problems.append(f"O-term-kind: fired on entries that keep the tables: {entries(*good)}")
        for name, block, want in (
            ("no Kind", "#### E\n\nx\n", ["E Kind"]),
            ("a kind outside the five", "#### E\n\nx\n\nKind: Widget\n", ["E Widget"]),
            ("a field the kind requires, missing", "#### E\n\nx\n\nKind: Field\nProjection: e\n", ["E Field of"]),
            ("a field the kind neither requires nor lists", "#### E\n\nx\n\nKind: Operation\nProjection: e\n", ["E Operation"]),
            ("a Role outside the closed value set", "#### E\n\nx\n\nKind: Member\nProjection: e\nRole: Verdict\n", ["E Verdict"]),
            ("a Role on a Field", "#### E\n\nx\n\nKind: Field\nField of: T\nProjection: e\nRole: Outcome\n", ["E Field"]),
            ("a field of another kind", "#### E\n\nx\n\nKind: Member\nField of: T\nProjection: e\nRole: Outcome\n", ["E Member"]),
        ):
            got = entries(*good, block)
            if len(got) != len(want):
                problems.append(f"O-term-kind: {name} read as {got}, wanted {want}")
        n += 9
        # O-term-prose (unit `method: a term entry carries no prose paragraph`, Scott 2026-12-06): a term
        # entry is its heading, its fields and its rules; a prose paragraph fails a page off the pending
        # list, is listed once on a page on it, and a pending page that reads clean fails
        def prose(text, rel="library/atoms/p.idd"):
            path = Path(rel)
            return [(f.code, f.line) for f in
                    check_term_prose(root, {path: Pattern(path=path, text=text, invariant_count=1, done=False)})]
        cut = ("# P\n\n## What it keeps\n\nTerm a: the a — an [A].\n\n#### A\n\nKind: Field\nField of: T\nProjection: a\n\n"
               "NOTE: why the a stands (Operation 2).\n\n`add(a1)` → ok.\n\n```\nOperation 1: The atom MUST keep the a.\n```\n\n"
               "Some sentence after the fence.\n\nTerm b: the b — a [B].\n\n#### B\n\nKind: Member\nMember of: R\nProjection: b\n\n"
               "The case space, and the rule that owns each case:\n\n| Call | Case |\n|---|---|\n| [X] | y |\n\n"
               "Where two cases hold, the first answers (Refusal 1).\n\n## Status\n\nprose under no entry.\n")
        if prose(cut):
            problems.append(f"O-term-prose: fired on a cut page: {prose(cut)}")
        uncut = cut.replace("#### A\n\n", "#### A\n\nThe a is what the page keeps.\n\n", 1)
        if prose(uncut) != [("O-term-prose", 9)]:
            problems.append(f"O-term-prose: a prose paragraph read as {prose(uncut)}, wanted one finding at line 9")
        pending = sorted(TERM_PROSE_PENDING)[0]
        if [c for c, _ in prose(uncut, pending)] != ["O-term-prose-pending"]:
            problems.append(f"O-term-prose: a pending page read as {prose(uncut, pending)}, wanted it listed once")
        if [c for c, _ in prose(cut, pending)] != ["O-term-prose"]:
            problems.append(f"O-term-prose: a pending page that reads clean read as {prose(cut, pending)}, wanted a finding")
        n += 4
    with tempfile.TemporaryDirectory() as d:
        # A-unserved-link and A-github-path (unit `site: no link leads where the site does not serve`)
        root = Path(d)
        (root / "_config.yml").write_text("title: x\nexclude:\n  - AGENTS.md\n  - demos/\n  - tools/\n  - working-ideas/\n", encoding="utf-8")
        for rel in ("tools/a.mjs", "demos/x/README.md", "working-ideas/n.md", "AGENTS.md", "served.md"):
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_text("x\n" if rel != "served.md" else "---\ntitle: s\n---\n", encoding="utf-8")
        gh = "https://github.com/scottromack/grace-commons"
        (root / "page.md").write_text(
            "---\ntitle: p\n---\n"
            "[a](./tools/a.mjs) [b](./demos/x/) [c](./working-ideas/n.md#sec) [d](./AGENTS.md)\n"   # 4
            "[ok](./served.md) [out](https://example.org/tools/a.mjs) [anchor](#top)\n"
            "`[code](./tools/a.mjs)`\n```\n[fenced](./tools/a.mjs)\n```\n"
            "[ref]: ./tools/a.mjs\n"                                                                   # 1
            f"[gh]({gh}/blob/main/tools/a.mjs) [ghtree]({gh}/tree/main/demos/x) [ghmissing]({gh}/blob/main/tools/nope.mjs) [ghwrong]({gh}/blob/main/demos/x)\n",  # 2 A-github-path
            encoding="utf-8")
        (root / "tools" / "t.md").write_text("---\ntitle: t\n---\n[x](./a.mjs)\n[y](../demos/x/)\n", encoding="utf-8")   # an excluded page is not a page
        got = sorted((f.code, f.line) for f in check_unserved_links(root))
        want = sorted([("A-unserved-link", 4)] * 4 + [("A-unserved-link", 10)] + [("A-github-path", 11)] * 2)
        if got != want:
            problems.append(f"A-unserved-link: fired at {got}, want {want}")
        n += 8
    with tempfile.TemporaryDirectory() as d:
        # .github/scripts/audit-guard.sh (unit `tooling: the nightly skips unless what it reads changed`): the
        # guard reads the workflow's own push paths; a site page alone is skipped, anything the audit reads is not
        import subprocess
        root = Path(d)
        script = Path(__file__).resolve().parents[2] / ".github" / "scripts" / "audit-guard.sh"
        wf = root / ".github" / "workflows" / "verify.yml"
        wf.parent.mkdir(parents=True)
        wf.write_text("on:\n  push:\n    branches:\n      - main\n    paths:\n      - 'library/atoms/**'\n      - 'library/compositions/models/probe-*'   # a prefix\n"
                      "      - 'tools/**'\n      - '.github/workflows/verify.yml'\n  schedule:\n    - cron: '0 8 * * *'\n", encoding="utf-8")

        def git(*a):
            return subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *a],
                                  capture_output=True, text=True).stdout.strip()

        def commit(files):
            for rel, text in files.items():
                p = root / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(text, encoding="utf-8")
            git("add", "-A")
            git("commit", "-q", "-m", "c")
            return git("rev-parse", "HEAD")

        git("init", "-q")
        base = commit({"library/atoms/a.md": "a", "site.md": "s", "library/compositions/models/probe-x.tla": "p"})
        site = commit({"site.md": "s2", "why.md": "w"})
        pattern = commit({"library/atoms/a.md": "a2"})
        model = commit({"library/compositions/models/probe-y.tla": "q"})
        other_model = commit({"library/compositions/models/iso-y.tla": "q"})
        tool = commit({"tools/t.py": "t"})
        flow = commit({".github/workflows/verify.yml": wf.read_text() + "# edited\n"})

        def verdict(last, head, workflow=wf):
            r = subprocess.run(["bash", str(script), str(workflow), last, head], capture_output=True, text=True, cwd=root)
            return r.stdout.split(":")[0]
        want = [("site pages only", verdict(base, site), "skip"), ("a pattern page", verdict(site, pattern), "audit"),
                ("a model under a listed prefix", verdict(pattern, model), "audit"),
                ("a model outside every listed prefix", verdict(model, other_model), "skip"),
                ("a file under tools", verdict(other_model, tool), "audit"), ("the workflow file", verdict(tool, flow), "audit"),
                ("a range that holds a pattern", verdict(base, pattern), "audit"), ("the same commit", verdict(flow, flow), "skip"),
                ("no run found", verdict("", flow), "audit"),
                ("a commit that is no ancestor", verdict(pattern, site), "audit"),
                ("a commit not in the clone", verdict("0" * 40, flow), "audit")]
        for name, got, expected in want:
            if got != expected:
                problems.append(f"audit-guard: {name} read as {got}, wanted {expected}")
        n += len(want)
    with tempfile.TemporaryDirectory() as d:
        # M-register-number and M-register-citation read the register in governance.hist.md
        root = Path(d)
        _w(root / "how" / "governance.hist.md").write_text(
            "### The register\n\n"
            "- **Council read 1 \u2014 x, 2026-09-10.** a\n"
            "- **Council read 2 \u2014 y, 2026-09-10.** b\n"
            "- **Council read 2 \u2014 z, 2026-09-11.** c\n", encoding="utf-8")
        _w(root / "how" / "governance.md").write_text("- **Council read 9 \u2014 w, 2026-09-12.** d\n", encoding="utf-8")
        (root / "p.md").write_text("per council read 1\nper council read 9\n", encoding="utf-8")
        hits = {(f.path.name, f.line, f.code) for f in check_council_register(root)}
        want = {("governance.hist.md", 5, "M-register-number"), ("p.md", 2, "M-register-citation")}
        if hits != want:
            problems.append(f"M-register: fired at {sorted(hits)}, want {sorted(want)}")
        n += 3
    return n


def check_signature_form_synthetic(problems: list[str]) -> int:
    """D-signature-form (tools/grace/check.py) — landed with the signature form at
    council read 89. The form, a record named by a term and an example call stay
    silent; each retired spelling and each misplaced line fires. Returns the
    fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: `migrated` — rewritten in GRACE lang v0.48 (2026-09-15).\n\n"
            "Term record verbs: read.\n\n## Structure\n\n### Operations\n\n")
    tail = ("\n```\nOperation 1: [Place] MUST read the store.\n"
            "Operation 2: [Read] MUST read the store.\n```\n")
    def run(block: str, after: str = ""):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + "```\n" + block + "```\n" + tail + after, encoding="utf-8")
            return [x for x in scan(f) if x.code == "D-signature-form"]
    good = ("place(item_ref, optional reason)\n  answers placement result\n"
            "  refuses invalid-request | recording-failure(position)\n\n"
            "read(filter)\n  answers the matching items | not-known\n")
    silent = [("the form", good),
              ("an example call", 'place(item_ref: "i-1")\n→ rejected(invalid-request)\n'),
              # a refusal whose name ends in rejected is an arm, not the wrapper (council read 182)
              ("a name ending in rejected", "place(item_ref)\n  answers ok\n  refuses journal-rejected(position)\n")]
    firing = [
        ("the arrow", "place(item_ref) → ok\n"),
        ("a trailing ?", "place(item_ref, reason?)\n  answers ok\n"),
        ("a braced record", "place(item_ref)\n  answers {ok, event_id}\n"),
        ("the rejected wrapper", "place(item_ref)\n  answers ok\n  refuses rejected(not-known)\n"),
        ("an arm holding an arm", "place(item_ref)\n  answers ok\n  refuses invalid(expired | revoked)\n"),
        ("two codes with no bar", "place(item_ref)\n  answers ok\n  refuses invalid-request not-known\n"),
        ("no answers line", "place(item_ref)\n  refuses not-known\n"),
        ("no blank line between", "place(item_ref)\n  answers ok\nread(filter)\n  answers ok\n"),
        ("a header over two lines", "place(item_ref,\n      reason)\n  answers ok\n"),
    ]
    # a value sets line naming a signed action restates the signature (council read 98)
    restated = "\nTerm value sets: place answers placement result. state = held | released.\n"
    unsigned = "\nTerm value sets: probe answers committed | unavailable. state = held | released.\n"
    if not run(good, restated):
        problems.append("D-signature-form: a value sets line restating a signature did not fire")
    got = run(good, unsigned)
    if got:
        problems.append(f"D-signature-form: fired on a value sets line naming no signed action: {got[0].message}")
    for name, block in silent:
        got = run(block)
        if got:
            problems.append(f"D-signature-form: fired on {name}: {got[0].message}")
    for name, block in firing:
        if not run(block):
            problems.append(f"D-signature-form: {name} did not fire")
    return len(silent) + len(firing) + 2


def check_condition_form_synthetic(problems: list[str]) -> int:
    """D-condition-form (tools/grace/check.py) — one condition operator, one
    sense, at GRACE-lang v0.52 (council read 99). The admitted forms stay
    silent; each retired spelling fires. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.52 (2026-09-16).\n\n"
            "Term record verbs: answer, read.\n\n## Structure\n\n### Operations\n\n"
            "```\nrelease(hold_id, reason)\n  answers released\n  refuses invalid-request | not-known\n```\n\n")
    def run(rule: str, decl: str = ""):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + "```\n" + rule + "\nOperation 9: [Release] MUST read the store.\n```\n"
                         + (decl and "\n" + decl + "\n"), encoding="utf-8")
            return [x for x in scan(f) if x.code == "D-condition-form"]
    silent = [
        ("a thing's absence", "Operation 1: IF no hold EXISTS for the hold_id THEN [Release] MUST answer not-known.", ""),
        ("a thing's presence", "Operation 1: IF an active hold EXISTS for the hold_id THEN [Release] MUST read the store.", ""),
        ("a missing value", "Operation 1: IF reason EQUALS blank THEN [Release] MUST answer invalid-request.", ""),
        ("a value that differs", "Operation 1: IF reason DOES NOT EQUAL blank THEN [Release] MUST read the store.", ""),
        ("membership", "Operation 1: IF the hold's state IS NOT IN the active states THEN [Release] MUST answer not-known.", ""),
        ("a quoted retired form", "Operation 1: IF reason EQUALS blank THEN [Release] MUST answer invalid-request, never `reason NOT EXISTS`.", ""),
        ("a value set", "Operation 1: [Release] MUST read the store.", "Term value sets: state = active | released."),
        ("stand as a write", "Operation 1: [Release] MUST stand the hold in released.", ""),
        ("a state as a value", "Operation 1: IF the hold's state EQUALS released THEN [Release] MUST answer not-known.", ""),
        ("DOES NOT EXCEED", "Operation 1: IF the count DOES NOT EXCEED zero THEN [Release] MUST answer not-known.", ""),
    ]
    firing = [
        ("NOT EXISTS on a value", "Operation 1: IF reason NOT EXISTS THEN [Release] MUST answer invalid-request.", ""),
        ("NOT EXISTS on a thing", "Operation 1: IF the hold NOT EXISTS THEN [Release] MUST answer not-known.", ""),
        ("EXISTS in a set", "Operation 1: IF the state NOT EXISTS in the active states THEN [Release] MUST answer not-known.", ""),
        ("an input tested with EXISTS", "Operation 1: [Release] MUST answer not-known ONLY IF hold_id EXISTS.", ""),
        ("is blank in a condition", "Operation 1: IF reason is blank THEN [Release] MUST answer invalid-request.", ""),
        ("stands in in a condition", "Operation 1: IF the hold stands in released THEN [Release] MUST answer not-known.", ""),
        ("NOT EXCEEDS in a condition", "Operation 1: IF the count NOT EXCEEDS zero THEN [Release] MUST answer not-known.", ""),
        ("= in a condition", "Operation 1: IF reason = blank THEN [Release] MUST answer invalid-request.", ""),
        ("!= in a condition", "Operation 1: IF reason != blank THEN [Release] MUST read the store.", ""),
        ("= in a write", "Operation 1: [Release] MUST read the store with cause = released.", ""),
        ("!= in a declaration", "Operation 1: [Release] MUST read the store.", "Term live: a hold whose state != released."),
    ]
    for name, rule, decl in silent:
        got = run(rule, decl)
        if got:
            problems.append(f"D-condition-form: fired on {name}: {got[0].message}")
    for name, rule, decl in firing:
        if not run(rule, decl):
            problems.append(f"D-condition-form: {name} did not fire")
    return len(silent) + len(firing)


def check_name_atomicity_synthetic(problems: list[str]) -> int:
    """A declared name's words are the name's, in every reader `check.py` has
    (council read 136): *allocated after* is no watch word, and *retention
    until* is one token to the duplicate detector. Returns the count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.60 (2026-09-18).\n\n"
            "Term record verbs: carry, derive.\n\n"
            "Term allocated after: the balance the event leaves.\n\n"
            "Term retention until: the instant the retention ends.\n\n"
            "## Structure\n\n### Operations\n\n")
    def run(rules: str, code: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + "```\n" + rules + "\n```\n", encoding="utf-8")
            return [x for x in scan(f) if x.code == code]
    n = 0
    if not run("State 1: An event MUST carry allocated after.", "W-watch-word"):
        n += 1
    else:
        problems.append("W-watch-word: fired on the declared name 'allocated after'")
    if run("State 1: An event MUST carry the count after the write.", "W-watch-word"):
        n += 1
    else:
        problems.append("W-watch-word: a bare 'after' did not fire")
    pair = ("Operation 1: A reader MUST derive purge eligible from retention until and the injected now.\n"
            "Invariant 1.1: A reader MUST derive purge eligible from the retention's state, retention "
            "until and the injected now.")
    if not run(pair, "W-duplicate-proposition"):
        n += 1
    else:
        problems.append("W-duplicate-proposition: fired on two rules differing by a declared name")
    return n


def check_wire_spelling_synthetic(problems: list[str]) -> int:
    """D-wire-spelling (tools/grace/check.py): a wire block carries the
    projection, never the term entry's English name (council read 138). A
    signature and a record shape fire; the Ledger and a rule block, fenced the
    same way, are prose and stay silent. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.60 (2026-09-18).\n\n"
            "Term record verbs: verify.\n\n## Terms\n\n"
            "#### Verification Result\n\nWhat the check found.\n\n"
            "Projection: verification_result\n\n## Structure\n\n")
    tail = "\n```\nOperation 1: A reader MUST verify the party.\n```\n"
    def run(block: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + "```\n" + block + "```\n" + tail, encoding="utf-8")
            return [x for x in scan(f) if x.code == "D-wire-spelling"]
    n = 0
    cases = [
        ("a signature answering English", "verify(party_id)\n  answers verification result\n", True),
        ("a signature answering the wire", "verify(party_id)\n  answers verification_result\n", False),
        ("a record shape in English", '{type: "verify", verification result}\n', True),
        ("a record shape on the wire", '{type: "verify", verification_result}\n', False),
        ("a braced shape inline in English", "Term row: {verification result, proof}.\n", True),
        ("a braced shape inline on the wire", "Term row: {verification_result, proof}.\n", False),
        ("a Ledger row naming the term entry",
         "- 2026-08-28-k · refining · Verification Result term entry · number the checks\n", False),
        ("a rule block naming the term entry",
         "Operation 2: A reader MUST carry the verification result.\n", False),
    ]
    for why, block, should_fire in cases:
        fired = bool(run(block))
        if fired == should_fire:
            n += 1
        else:
            problems.append(f"D-wire-spelling: {why} {'did not fire' if should_fire else 'fired'}")
    return n


def check_borrowed_names_synthetic(problems: list[str]) -> int:
    """A borrowed name's words are the name's too (council read 139): a name a
    constituent declares, and a name on this page's `Term cited:` line, are no
    more watch words than a local one. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.60 (2026-09-18).\n\n"
            "Term record verbs: read.\n\n")
    owner = ("Term qualifiers: migrated — rewritten in GRACE lang v0.60 (2026-09-18).\n\n"
             "Term record verbs: read.\n\n"
             "Term retention until: the instant the retention ends.\n\n")
    def run(extra: str, rule: str):
        with tempfile.TemporaryDirectory() as d:
            a = Path(d) / "library" / "atoms"; a.mkdir(parents=True)
            (a / "owner.md").write_text(owner, encoding="utf-8")
            f = a / "synthetic.md"
            f.write_text(head + extra + "## Structure\n\n```\n" + rule + "\n```\n", encoding="utf-8")
            return [x for x in scan(f) if x.code == "W-watch-word"]
    rule = "Operation 1: A reader MUST read the retention until."
    cases = [
        ("a constituent's name", "Term constituents: [Owner](./owner.md).\n\n", rule, False),
        ("a cited name", "Term cited: retention until: Owner.\n\n", rule, False),
        ("no declaration anywhere", "", rule, True),
        ("a bare watch word", "Term constituents: [Owner](./owner.md).\n\n",
         "Operation 1: A reader MUST read the record until the sweep runs.", True),
    ]
    n = 0
    for why, extra, r, should_fire in cases:
        if bool(run(extra, r)) == should_fire:
            n += 1
        else:
            problems.append(f"W-watch-word: {why} {'did not fire' if should_fire else 'fired'}")
    return n


def check_operand_type_synthetic(problems: list[str]) -> int:
    """One operator, one operand type (Earned vocabulary 18, Earned vocabulary 20, council read 146):
    EXCEEDS between instants fires, EXCEEDS between durations does not, and a
    lower-case *precedes* fires because PRECEDES is an operator. Returns the
    fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.61 (2026-09-21).\n\n"
            "Term record verbs: read.\n\n## Structure\n\n")
    def run(rule: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + "```\n" + rule + "\n```\n", encoding="utf-8")
            return [x for x in scan(f) if x.code == "D-condition-form"]
    cases = [
        ("EXCEEDS between instants",
         "Operation 1: IF the resolved placed at EXCEEDS now THEN a reader MUST read the store.", True),
        ("EXCEEDS between durations",
         "Operation 1: IF the session duration EXCEEDS the zero duration THEN a reader MUST read the store.", False),
        ("PRECEDES between instants",
         "Operation 1: IF now PRECEDES the resolved placed at THEN a reader MUST read the store.", False),
        ("lower-case precedes",
         "Operation 1: IF now precedes the resolved placed at THEN a reader MUST read the store.", True),
        ("DOES NOT PRECEDE",
         "Operation 1: IF now DOES NOT PRECEDE the resolved placed at THEN a reader MUST read the store.", False),
    ]
    n = 0
    for why, rule, should_fire in cases:
        if bool(run(rule)) == should_fire:
            n += 1
        else:
            problems.append(f"D-condition-form: {why} {'did not fire' if should_fire else 'fired'}")
    return n


def check_entry_heading_declares_synthetic(problems: list[str]) -> int:
    """A term entry's heading declares the name it names (Force 25, Force
    26; council read 160). The gap was flagged from council read 136 onward —
    an English name whose only home was a term entry was invisible to every
    reader in check.py. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.61 (2026-09-22).\n\n"
            "Term record verbs: carry, hold.\n\n## Terms\n\n#### Hold Instant\n\n"
            "The instant the hold was placed.\n\nKind: Field\n\n## Structure\n\n")
    def run(rule: str, code: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + "```\n" + rule + "\n```\n", encoding="utf-8")
            return [x for x in scan(f) if x.code == code]
    n = 0
    if not run("State 1: EVERY order MUST carry prior state and hold instant.", "W-two-obligations"):
        n += 1
    else:
        problems.append("W-two-obligations: fired on a name a term entry heading declares")
    if run("State 1: EVERY order MUST carry prior state and hold the lock.", "W-two-obligations"):
        n += 1
    else:
        problems.append("W-two-obligations: a real second obligation did not fire")
    return n


def check_code_token_synthetic(problems: list[str]) -> int:
    """D-code-token (tools/grace/check.py): a code span quotes one literal
    token, so an identifier with a space in it is a token a rename broke —
    `compensable workflow_id` (council read 164). The test is narrow on
    purpose: an expression, a form and a citation all carry spaces
    legitimately. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.61 (2026-09-22).\n\n"
            "Term record verbs: read.\n\n## Structure\n\n")
    def run(line: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + line + "\n\n```\nOperation 1: A reader MUST read the store.\n```\n",
                         encoding="utf-8")
            return [x for x in scan(f) if x.code == "D-code-token"]
    cases = [
        ("a broken identifier", "The record carries `compensable workflow_id` today.", True),
        ("a whole identifier", "The record carries `compensable_workflow_id` today.", False),
        ("an expression", "The bound is `run_floor MUST NOT EXCEED run_bound` here.", False),
        ("a quoted form", "The retired form is `step_id NOT EXISTS` here.", False),
        ("a label citation", "See `record_action step 3.2` for the rule.", False),
    ]
    n = 0
    for why, line, should_fire in cases:
        if bool(run(line)) == should_fire:
            n += 1
        else:
            problems.append(f"D-code-token: {why} {'did not fire' if should_fire else 'fired'}")
    return n


def check_two_obligations_synthetic(problems: list[str]) -> int:
    """W-two-obligations (tools/grace/check.py): a second declared record verb
    after *and* fires, and a declared name whose first word is a verb does not
    — *and hold reason* names a term (council read 135). Returns the count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.60 (2026-09-18).\n\n"
            "Term record verbs: find, hold, release.\n\n"
            "Term hold reason: the stated ground for the preservation.\n\n"
            "## Structure\n\n### Operations\n\n")
    def run(rule: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + "```\n" + rule + "\n```\n", encoding="utf-8")
            return [x for x in scan(f) if x.code == "W-two-obligations"]
    n = 0
    if run("Check 1.1: An auditor MUST find the hold reason and hold the record."):
        n += 1
    else:
        problems.append("W-two-obligations: a second record verb after 'and' did not fire")
    if not run("Check 1.2: An auditor MUST find placed by and hold reason not blank."):
        n += 1
    else:
        problems.append("W-two-obligations: fired on a declared name after 'and'")
    return n


def check_unstated_exception_synthetic(problems: list[str]) -> int:
    """W-unstated-exception (tools/grace/check.py), the exception sweep
    (2026-10-25): a rule written unconditionally beside a narrower rule of one
    subject that forbids its act in one state fires, matched on one verb over
    one object head, on a bare write beside a writing verb, and on a verb beside
    its nominalization under a light verb (*delegate destruction* beside *issue
    the delegation*, which a word match missed); the cured IF form, a stated
    exception, two manners of one act, two refusals, an enumeration of outcomes,
    a gate, a timing tail, two subjects and a page outside atoms/ and
    compositions/ stay silent. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.67 (2026-10-25).\n\n"
            "Term record verbs: answer, stamp, replace, write, delegate, issue, record, attest.\n\n"
            "## Structure\n\n### Operations\n\n"
            "```\nedit(id, description)\n  answers ok\n  refuses not-known | not-editable\n```\n\n")
    def run(rules: str, folder: str = "atoms"):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / folder / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + "```\n" + rules + "\n```\n", encoding="utf-8")
            return [x for x in scan(f) if x.code == "W-unstated-exception"]
    firing = [
        ("one verb over one object head",
         "Operation 1: [Edit] MUST stamp last edit instant from the injected now.\n"
         "Operation 2: [Edit] MUST NOT stamp last edit instant for an unchanged description."),
        ("a bare write beside a writing verb",
         "Operation 1: [Edit] MUST replace the description.\n"
         "Operation 2: IF the new description EQUALS the description THEN [Edit] MUST NOT write."),
        ("a verb beside its nominalization under a light verb",
         "Operation 1: The half MUST delegate destruction to the mechanism.\n"
         "Operation 2: IF a destroyed outcome EXISTS THEN the half MUST NOT issue the delegation."),
        ("a broad ban beside a narrower obligation",
         "Operation 1: [Edit] MUST NOT stamp last edit instant.\n"
         "Operation 2: IF the description EQUALS blank THEN [Edit] MUST stamp last edit instant."),
    ]
    silent = [
        ("the cured IF form",
         "Operation 1: IF the new description DOES NOT EQUAL the description THEN [Edit] MUST stamp last edit instant.\n"
         "Operation 2: IF the new description EQUALS the description THEN [Edit] MUST NOT stamp last edit instant.", "atoms"),
        ("a stated exception",
         "Operation 1: The half MUST delegate destruction to the mechanism, a half that reads a destroyed outcome excepted (Operation 2).\n"
         "Operation 2: IF a destroyed outcome EXISTS THEN the half MUST NOT issue the delegation.", "atoms"),
        ("two manners of one act",
         "Operation 1: The composition MUST attest the audit record under the service identity.\n"
         "Operation 2: The composition MUST NOT attest the audit record under a caller's credential.", "compositions"),
        ("two refusals",
         "Operation 1: [Edit] MUST NOT answer not-known for a known id.\n"
         "Operation 2: IF no unit EXISTS for the id THEN [Edit] MUST answer not-known.", "atoms"),
        ("an enumeration of outcomes",
         "Operation 1: [Edit] MUST answer EXACTLY ONE OF ok, not-known.\n"
         "Operation 2: [Edit] MUST NOT answer ok for an unknown id.", "atoms"),
        ("a gate",
         "Operation 1: [Edit] MUST NOT answer ok for a done unit.\n"
         "Operation 2: [Edit] MUST answer ok ONLY IF the unit stands pending.", "atoms"),
        ("a timing tail",
         "Operation 1: [Edit] MUST write the record ONLY AFTER the read lands.\n"
         "Operation 2: IF the read fails THEN [Edit] MUST NOT write.", "atoms"),
        ("two subjects",
         "Operation 1: [Edit] MUST stamp last edit instant.\n"
         "Operation 2: [Add] MUST NOT stamp last edit instant for a blank description.", "atoms"),
        ("a page outside atoms and compositions",
         "Operation 1: [Edit] MUST stamp last edit instant from the injected now.\n"
         "Operation 2: [Edit] MUST NOT stamp last edit instant for an unchanged description.", "notes"),
    ]
    for name, rules in firing:
        if not run(rules):
            problems.append(f"W-unstated-exception: {name} did not fire")
    for name, rules, folder in silent:
        got = run(rules, folder)
        if got:
            problems.append(f"W-unstated-exception: fired on {name}: {got[0].message}")
    return len(firing) + len(silent)


def check_rule_noun_synthetic(problems: list[str]) -> int:
    """D-rule-noun (tools/grace/check.py) — the rule nouns are the grammar's at
    GRACE-lang v0.53 (council read 100). Using one stays silent; declaring one,
    or writing *argument* for *input*, fires. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.53 (2026-09-16).\n\n"
            "Term record verbs: answer, read.\n\n## Structure\n\n### Operations\n\n")
    def run(rule: str, decl: str = ""):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + "```\n" + rule + "\n```\n" + (decl and "\n" + decl + "\n"),
                         encoding="utf-8")
            return [x for x in scan(f) if x.code == "D-rule-noun"]
    silent = [
        ("a rule noun used", "Operation 1: IF an input EQUALS blank THEN a call MUST answer invalid-request.", ""),
        ("a domain term declared", "Operation 1: A call MUST read the store.", "Term hold: one preservation obligation."),
        ("argument quoted", "Operation 1: A call MUST read the store, never `argument`.", ""),
    ]
    firing = [
        ("a rule noun declared", "Operation 1: A call MUST read the store.", "Term call: one request."),
        ("argument in a rule", "Operation 1: IF an argument EQUALS blank THEN a call MUST answer invalid-request.", ""),
        ("arguments in a declaration", "Operation 1: A call MUST read the store.", "Term admitted call: a call whose arguments cleared the check."),
    ]
    for name, rule, decl in silent:
        got = run(rule, decl)
        if got:
            problems.append(f"D-rule-noun: fired on {name}: {got[0].message}")
    for name, rule, decl in firing:
        if not run(rule, decl):
            problems.append(f"D-rule-noun: {name} did not fire")
    return len(silent) + len(firing)


def check_invariant_move_synthetic(problems: list[str]) -> int:
    """R-invariant-move (tools/grace/check.py) — the Invariant family claims what
    holds in every reachable state and obliges no act (GRACE-lang v0.69, Standard
    label 13 and 14). A forbidden move, where a record stands and an action's move
    stay silent; a move a record owes inside the Invariant family fires.
    Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.69 (2026-10-30).\n\n"
            "Term record verbs: move, stand.\n\n## Structure\n\n")
    def run(heading: str, rule: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + heading + "\n\n```\n" + rule + "\n```\n", encoding="utf-8")
            return [x for x in scan(f) if x.code == "R-invariant-move"]
    silent = [
        ("a forbidden move", "### Invariants", "Invariant 1.1: A cancelled status MUST NOT move to active."),
        ("where a record stands", "### State",
         "State 1: EVERY status MUST stand in EXACTLY ONE OF pending, delivered, failed."),
        ("an action's move", "### Operations", "Operation 1: The cancel MUST move the status to cancelled."),
    ]
    firing = [
        ("a status owing a move", "### Invariants",
         "Invariant 1.1: A status MUST move from pending to EXACTLY ONE OF delivered, failed."),
        ("a lapsed record owing a move", "### Invariants", "Invariant 1.2: A lapsed status MUST move to cancelled."),
    ]
    for name, heading, rule in silent:
        got = run(heading, rule)
        if got:
            problems.append(f"R-invariant-move: fired on {name}: {got[0].message}")
    for name, heading, rule in firing:
        if not run(heading, rule):
            problems.append(f"R-invariant-move: {name} did not fire")
    return len(silent) + len(firing)


def check_bare_after_synthetic(problems: list[str]) -> int:
    """B-after (tools/grace/check.py) — GRACE lang has no sugar since v0.79: `AFTER`
    stands only in `ONLY AFTER` (Hard invariant 10), so the short form `MUST run AFTER`
    is a finding like any sentence no form admits. The full form, a lower-case after
    in a phrase and an AFTER in a condition stay silent; a bare AFTER under MUST, MAY
    and MUST NOT fires. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan, ADVISORY  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.79 (2026-12-06).\n\n"
            "Term record verbs: run.\n\n## Structure\n\n### Operations\n\n")
    def run(rule: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + "```\n" + rule + "\n```\n", encoding="utf-8")
            return [x for x in scan(f) if x.code == "B-after"]
    silent = [
        ("the full form under MUST", "Operation 1: The sweep MUST run ONLY AFTER the edge."),
        ("the full form under MAY", "Operation 1: The sweep MAY run ONLY AFTER the edge."),
        ("a lower-case after in a phrase", "Operation 1: The sweep MUST run at a commit that comes after the edge."),
        ("an AFTER in a condition", "Operation 1: IF the edge AFTER the sweep EXISTS THEN the sweep MUST run."),
    ]
    firing = [
        ("the short form under MUST", "Operation 1: The sweep MUST run AFTER the edge."),
        ("the short form under MAY", "Operation 1: The sweep MAY run AFTER the edge."),
        ("AFTER under MUST NOT", "Operation 1: The sweep MUST NOT run AFTER the edge."),
        ("a bare AFTER beside a full one", "Operation 1: The sweep MUST run ONLY AFTER the edge AND AFTER the lease."),
    ]
    if "B-after" in ADVISORY:
        problems.append("B-after: advisory, so the short form would pass the gate")
    for name, rule in silent:
        got = run(rule)
        if got:
            problems.append(f"B-after: fired on {name}: {got[0].message}")
    for name, rule in firing:
        if not run(rule):
            problems.append(f"B-after: {name} did not fire")
    return len(silent) + len(firing)


def check_rule_symbol_synthetic(problems: list[str]) -> int:
    """D-rule-symbol (tools/grace/check.py) — symbols leave the rules at
    GRACE-lang v0.56 (council read 103). The English forms and a code span
    stay silent; each symbol fires. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.56 (2026-09-16).\n\n"
            "Term record verbs: answer, read, write, call.\n\n## Structure\n\n### Operations\n\n")
    def run(rule: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + "```\n" + rule + "\n```\n", encoding="utf-8")
            return [x for x in scan(f) if x.code == "D-rule-symbol"]
    silent = [
        ("a section in words", "Operation 1: A call MUST read the store PER the section titled Conformance in `execution-contract.md`."),
        ("a template in a code span", "Operation 1: A call MUST write `<kind>.intended`."),
        ("a record in words", "Operation 1: A call MUST answer invocation_id and intent_event_id."),
    ]
    firing = [
        ("a section sign", "Operation 1: A call MUST read the store PER §Conformance."),  # hunts the form
        ("an arrow", "Operation 1: A call MUST call Log.append → event_id."),
        ("a brace", "Operation 1: A call MUST answer {invocation_id, intent_event_id}."),
        ("a bar", "Operation 1: recording-failure(step-2 | step-3) MUST land recording-failure(intent)."),
        ("an angle bracket", "Operation 1: A call MUST write <kind>.intended."),
        ("an en dash", "Operation 1: A call MUST read steps 2–5."),
        ("a slash", "Operation 1: A call MUST NOT read the who / what from the payload."),
    ]
    for name, rule in silent:
        got = run(rule)
        if got:
            problems.append(f"D-rule-symbol: fired on {name}: {got[0].message}")
    for name, rule in firing:
        if not run(rule):
            problems.append(f"D-rule-symbol: {name} did not fire")
    return len(silent) + len(firing)


def check_inline_arithmetic_synthetic(problems: list[str]) -> int:
    """A-arith and D-rule-symbol (tools/grace/check.py) — arithmetic in a rule.
    Admitted as sugar at GRACE-lang v0.66 (Sugar 4 through 12, Hard invariant
    24) and deleted at v0.70 to declared arithmetic (Closed vocabulary 9, 31
    through 34, Hard invariant 35 through 37): a rule names a declared term, a
    parenthesized citation and an outcome's hyphen are no arithmetic and stay
    silent, and every arithmetic in a rule fires — the one-operator expression
    v0.66 admitted, `×` included, as well as arithmetic outside a pair, a nested
    pair, a function, a second operator, a division, a negative literal, another
    symbol and a clock. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.68 (2026-10-26).\n\n"
            "Term record verbs: answer, read, write.\n\n## Structure\n\n### Operations\n\n")
    def run(rule: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + "```\n" + rule + "\n```\n", encoding="utf-8")
            return [x for x in scan(f) if x.code in ("A-arith", "D-rule-symbol")]
    silent = [
        ("a named term", "Operation 1: A call MUST write balance set to the spent balance."),
        ("a named term in a condition", "Operation 1: IF the spent total EXCEEDS the cap THEN a call MUST answer over-cap."),
        ("a citation", "Operation 1: A call MUST read the store (Execution Contract Read 4)."),
        ("an outcome's hyphen", "Operation 1: A call MUST answer recording-failure(step-2)."),
    ]
    firing = [
        ("a difference", "Operation 1: A call MUST write balance set to (balance - input)."),
        ("a product", "Operation 1: A call MUST write total set to (unit price * quantity)."),
        ("a product written ×", "Operation 1: A call MUST write total set to (unit price × quantity)."),
        ("in a condition", "Operation 1: IF (spent + input) EXCEEDS the cap THEN a call MUST answer over-cap."),
        ("outside a pair", "Operation 1: A call MUST write balance set to balance - input."),
        ("an asterisk outside a pair", "Operation 1: A call MUST write total set to unit price * quantity."),
        ("a nested pair", "Operation 1: A call MUST write fee set to ((balance - input) * rate)."),
        ("a function", "Operation 1: A call MUST write deadline set to (max(a, b) + grace)."),
        ("a second operator", "Operation 1: A call MUST write total set to (subtotal + tax - discount)."),
        ("a quotient", "Operation 1: A call MUST write share set to (amount / 2)."),
        ("a negative literal", "Operation 1: A call MUST write balance set to (balance + -1)."),
        ("another symbol", "Operation 1: A call MUST write balance set to (balance − input)."),
        ("an operator with no spaces", "Operation 1: A call MUST write share set to (amount/2)."),
        ("a clock", "Operation 1: A call MUST write age set to (the clock reading - placed at)."),
    ]
    for name, rule in silent:
        got = run(rule)
        if got:
            problems.append(f"arithmetic in a rule: fired on {name}: {got[0].code} {got[0].message}")
    for name, rule in firing:
        if not run(rule):
            problems.append(f"arithmetic in a rule: {name} did not fire")
    return len(silent) + len(firing)


def check_declared_arithmetic_synthetic(problems: list[str]) -> int:
    """A-decl-arith (tools/grace/check.py) — declared arithmetic at GRACE-lang
    v0.68 (Closed vocabulary 31 through 34, Hard invariant 35 through 37):
    every operator in a pair of its own, pairs nested, a function enclosing
    such arithmetic, a division naming its rounding, a parenthesized product
    in prose, a comparison beside the arithmetic, `×` read as `*`, a quoted
    template and a codepoint stay silent; an operator outside a pair, two in
    one pair, a function's bare operator, a division naming no rounding, a
    negative literal, another symbol and an operator beside one operand fire.
    Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.68 (2026-10-26).\n\n"
            "Term record verbs: answer, read, write.\n\n## Structure\n\n")
    def run(decl: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + decl + "\n", encoding="utf-8")
            return [x for x in scan(f) if x.code == "A-decl-arith"]
    silent = [
        ("one operator", "Term window end: `(issued_at + duration)`."),
        ("nested pairs", "Term closure spend: `((read_bound + (2 * write_bound)) - margin)`."),
        ("a function", "Term hold bound: `max(completion_bound, (closure_latency + write_bound))`."),
        ("a division and its rounding", "Term average: `(total / count)`, rounded down."),
        ("a product in prose", "Term total: the sum, over every line, of (quantity * unit price)."),
        ("a comparison", "Term lost vectors: `(r + w) ≥ 1`."),
        ("a product written ×", "Term read spend: `(2 × read_bound)`."),
        ("a template", 'Term reason: `"trigger:" + trigger_type`.'),
        ("a codepoint", "Term zero-width character: a codepoint in `U+200B` to `U+200D`."),
    ]
    firing = [
        ("outside a pair", "Term window end: `issued_at + duration`."),
        ("two in one pair", "Term window end: `(issued_at + duration + margin)`."),
        ("a function's bare operator", "Term hold bound: `max(completion_bound, closure_latency + write_bound)`."),
        ("a division naming no rounding", "Term average: `(total / count)`."),
        ("a negative literal", "Term floor: `(balance + -1)`."),
        ("another symbol", "Term available: `(capacity − allocated)`."),
        ("one operand", "Term aged instant: an instant that `(+ audit horizon)` PRECEDES now."),
        ("two in a prose pair", "Term total: the sum of (quantity * unit price + tax)."),
    ]
    for name, decl in silent:
        got = run(decl)
        if got:
            problems.append(f"declared arithmetic: fired on {name}: {got[0].message}")
    for name, decl in firing:
        if not run(decl):
            problems.append(f"declared arithmetic: {name} did not fire")
    return len(silent) + len(firing)


def check_ge_form_synthetic(problems: list[str]) -> int:
    """W-ge-disjunction (tools/grace/check.py), gating since GRACE-lang v0.57
    (council read 104): `x EXCEEDS y OR x EQUALS y` has the one-arm cure
    `y DOES NOT EXCEED x`. The cure and a two-proposition OR stay silent; the
    disjunction fires. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.57 (2026-09-17).\n\n"
            "Term record verbs: answer, read.\n\n## Structure\n\n### Operations\n\n")
    def run(rule: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + "```\n" + rule + "\n```\n", encoding="utf-8")
            return [x for x in scan(f) if x.code == "W-ge-disjunction"]
    silent = [
        ("the cure", "Operation 1: IF the threshold DOES NOT EXCEED the age THEN a call MUST answer late."),
        ("two propositions", "Operation 1: IF the bound EXCEEDS remaining OR remaining EQUALS none THEN a call MUST answer late."),
    ]
    firing = [("the disjunction", "Operation 1: IF the age EXCEEDS the threshold OR the age EQUALS the threshold THEN a call MUST answer late.")]
    for name, rule in silent:
        got = run(rule)
        if got:
            problems.append(f"W-ge-disjunction: fired on {name}: {got[0].message}")
    for name, rule in firing:
        if not run(rule):
            problems.append(f"W-ge-disjunction: {name} did not fire")
    return len(silent) + len(firing)


def check_nouns_synthetic(problems: list[str]) -> int | None:
    """tools/grace/nouns.py — Closed vocabulary 4's reader (council read 105).
    A declared noun, a rule noun and a constituent's name resolve; an undeclared
    one does not, and a name beside an owner in a cited list or a value set's own
    name is declared.
    Returns the fixture count, or None when nltk is absent (the
    tool is advisory and its dependency optional)."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    try:
        import nltk
        nltk.pos_tag(["probe"])
    except Exception:
        return None
    import nouns  # noqa: E402
    root = Path(__file__).resolve().parents[2]
    with tempfile.TemporaryDirectory() as d:
        atoms = Path(d) / "library" / "atoms"
        atoms.mkdir(parents=True)
        (atoms / "hold.md").write_text("Term qualifiers: migrated — rewritten in GRACE lang v0.57 (2026-09-17).\n\n"
                                       "Term hold: one preservation obligation.\n", encoding="utf-8")
        page = atoms / "synthetic.md"
        page.write_text(
            "Term qualifiers: migrated — rewritten in GRACE lang v0.57 (2026-09-17).\n\n"
            "Term constituents: [Hold](./hold.md).\n\n"
            "Term record verbs: read, answer.\n\n"
            "Term ledger: the store of receipts.\n\n"
            "```\n"
            "Operation 1: The atom MUST read the ledger.\n"
            "Operation 2: A call MUST read the hold.\n"
            "Operation 3: The atom MUST read the widget.\n"
            "Operation 4: A call MUST read the acts.\n"
            "Operation 5: The atom MUST read the representative acting.\n"
            "```\n", encoding="utf-8")
        rep = nouns.read([page], root / "how" / "GRACE-lang.md", nltk.pos_tag)
    misses = set(rep["specs"]["synthetic"]["misses"])
    for noun in ("ledger", "call", "hold"):
        if noun in misses:
            problems.append(f"nouns.py: '{noun}' is declared (own, rule noun, constituent) and read as unresolved")
    if "widget" not in misses:
        problems.append("nouns.py: the undeclared 'widget' resolved")
    # a rule noun matches its plural, never a stem (council read 118)
    if "act" in misses:
        problems.append("nouns.py: the rule noun 'act' in its plural read as unresolved")
    if "representative acting" not in misses:
        problems.append("nouns.py: 'acting' resolved to the rule noun 'act' by its stem")
    # a cited list names its owner after each run of names (council read 112)
    cited = nouns.names_of("Term cited: take, expires_at: Lease. record_action, read_record: Audit Trail.\n")
    for name in ("expires_at", "record_action"):
        if name not in cited:
            problems.append(f"nouns.py: '{name}' beside an owner in a cited list is not read as declared")
    # a declared name running through a preposition reads whole (council read 132)
    with tempfile.TemporaryDirectory() as d2:
        a2 = Path(d2) / "library" / "atoms"
        a2.mkdir(parents=True)
        page2 = a2 / "prep.md"
        page2.write_text(
            "Term qualifiers: migrated — rewritten in GRACE lang v0.60 (2026-09-18).\n\n"
            "Term record verbs: carry.\n\n"
            "Term revoked by ref: the actor that cancelled the capability.\n\n"
            "```\n"
            "State 1: A revoked capability MUST carry revoked by ref.\n"
            "```\n", encoding="utf-8")
        rep2 = nouns.read([page2], root / "how" / "GRACE-lang.md", nltk.pos_tag)
    if "ref" in rep2["specs"]["prep"]["misses"]:
        problems.append("nouns.py: 'revoked by ref' read as the bare 'ref'")
    # a declared name's words belong to the name, whatever the tagger makes of
    # the middle one (council read 136)
    with tempfile.TemporaryDirectory() as d3:
        a3 = Path(d3) / "library" / "atoms"
        a3.mkdir(parents=True)
        page3 = a3 / "gap.md"
        page3.write_text(
            "Term qualifiers: migrated — rewritten in GRACE lang v0.60 (2026-09-18).\n\n"
            "Term record verbs: declare.\n\n"
            "Term clock offset allowance: the margin the deployment declares.\n\n"
            "```\n"
            "Capability requirement 1: The deployment MUST declare the clock offset allowance.\n"
            "```\n", encoding="utf-8")
        rep3 = nouns.read([page3], root / "how" / "GRACE-lang.md", nltk.pos_tag)
    if "allowance" in rep3["specs"]["gap"]["misses"]:
        problems.append("nouns.py: 'clock offset allowance' read as the bare 'allowance'")
    # a value set's own name is declared by the value sets line (council read 112)
    vs = nouns.names_of("Term value sets: landed_by = a | b. enrollment_path = direct | external.\n")
    if not {"landed_by", "enrollment_path"} <= vs:
        problems.append("nouns.py: a value set named in the value sets line, first or later, is not read as declared")
    return 11


def check_fence_form_synthetic(problems: list[str]) -> int:
    """D-fence-form and Force 19 after the fence kinds merged (council read 90).
    A bare fence of rules, a Ledger-shaped block, another language's code and a
    labelled rule quoted under a NOTE stay silent; a fence marked `text` fires
    D-fence-form, and a labelled rule under a first line that opens nothing fires
    F-fence-first. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: `migrated` — rewritten in GRACE lang v0.49 (2026-09-16).\n\n"
            "Term record verbs: read.\n\n## Structure\n\n### Operations\n\n")
    def run(body: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + body, encoding="utf-8")
            return {x.code for x in scan(f)}
    rules = "```\nOperation 1: The atom MUST read the store.\n```\n"
    silent = [
        ("a bare fence of rules", rules),
        ("a Ledger-shaped block", rules + "```\nstatus: todo\nopen:\n- none\n```\n"),
        ("another language's code", rules + "```bash\nOperation 1: echo not a rule\n```\n"),
        ("a rule quoted under a NOTE", rules + "```\nNOTE: an exemplar\nOperation 9: The atom MUST read.\n```\n"),
    ]
    firing = [
        ("a fence marked text", "D-fence-form", "```text\nOperation 1: The atom MUST read the store.\n```\n"),
        ("a rule under a first line that opens nothing", "F-fence-first",
         rules + "```\nThe rules below.\nOperation 2: The atom MUST read the store.\n```\n"),
    ]
    for name, body in silent:
        got = run(body) & {"D-fence-form", "F-fence-first", "F-unlabelled", "X-ref"}
        if got:
            problems.append(f"fence form: fired on {name} ({sorted(got)})")
    for name, code, body in firing:
        if code not in run(body):
            problems.append(f"fence form: {name} did not fire {code}")
    return len(silent) + len(firing)


def check_bracket_synthetic(problems: list[str]) -> int:
    """F-bracket after brackets were kept for actions and terms (council read 91).
    A marker with a link line, a specification named bare and a link in a Term
    line stay silent; a link in a rule, in a condition or under a WHEN, and a
    marker with no link line fire. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan  # noqa: E402
    head = ("Term qualifiers: `migrated` — rewritten in GRACE lang v0.50 (2026-09-16).\n\n"
            "Term record verbs: read, compose.\n\n"
            "Term composing pattern: [Permissions](./permissions.md).\n\n"
            "## Structure\n\n### Operations\n\n")
    tail = "\n[Read]: #read\n"
    def run(rules: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + "```\n" + rules + "```\n" + tail, encoding="utf-8")
            return [x for x in scan(f) if x.code == "F-bracket"]
    silent = [
        ("a marker with a link line", "Operation 1: [Read] MUST read the store.\n"),
        ("a specification named bare", "Operation 1: A deployment MUST compose Permissions.\n"),
    ]
    firing = [
        ("a link in a rule", "Operation 1: A deployment MUST compose [Permissions](./permissions.md).\n"),
        ("a link in a condition", "Operation 1: IF [Permissions](./permissions.md) EXISTS THEN [Read] MUST read the store.\n"),
        ("a link under a WHEN", "Operation 1: WHEN [Permissions](./permissions.md) EXISTS:\n    Operation 1a: [Read] MUST read the store.\n"),
        ("a marker with no link line", "Operation 1: [Purge] MUST read the store.\n"),
        ("a stripped link in a rule", "Operation 1: A deployment MUST compose permissions(./permissions.md).\n"),
    ]
    for name, rules in silent:
        got = run(rules)
        if got:
            problems.append(f"F-bracket: fired on {name}: {got[0].message}")
    for name, rules in firing:
        if not run(rules):
            problems.append(f"F-bracket: {name} did not fire")
    return len(silent) + len(firing)


def check_code_span_synthetic(problems: list[str]) -> int:
    """D-code-span and the bare-name readers (council read 92). A name written
    bare, a code spelling, a file name, a wire token on a Projection line and a
    name quoted inside the Ledger stay silent; a declared Term name, a value-set
    member, a signature arm and an input in backticks fire. The grammar's
    category set, reserved tokens and standard families still read with their
    names bare. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    from check import scan, VOCABULARY_CATEGORIES, reserved_capitals  # noqa: E402
    from cites import STANDARD_FAMILIES  # noqa: E402
    head = ("Term qualifiers: migrated — rewritten in GRACE lang v0.51 (2026-09-16).\n\n"
            "Term record verbs: read.\n\nTerm position: intent | outcome — the record a write lands.\n\n"
            "Term fence margin: the headroom a fence keeps.\n\n## Structure\n\n### Operations\n\n"
            "```\nplace(item_ref, optional reason)\n  answers ok\n  refuses not-known | recording-failure(position)\n```\n\n"
            "```\nOperation 1: [Place] MUST read the store.\n```\n\n")
    def run(body: str):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "library" / "atoms" / "synthetic.md"
            f.parent.mkdir(parents=True)
            f.write_text(head + body + "\n[Place]: #place\n", encoding="utf-8")
            return [x for x in scan(f) if x.code == "D-code-span"]
    silent = [
        ("a name written bare", "A write lands intent, then the fence margin holds.\n"),
        ("a code spelling", "The payload names `audit.compensation` and `max(a, b)`.\n"),
        ("a file name", "See `execution-contract.md`.\n"),
        ("a Projection line", "Projection: `not-known`\n"),
        ("the Ledger", "## Ledger\n\n- `intent` stays quoted in history.\n"),
    ]
    firing = [
        ("a Term name", "The `fence margin` holds.\n"),
        ("a value-set member", "A write lands `outcome`.\n"),
        ("a signature arm", "The call answers `not-known`.\n"),
        ("a signature input", "A blank `item_ref` is refused.\n"),
    ]
    for name, body in silent:
        got = run(body)
        if got:
            problems.append(f"D-code-span: fired on {name}: {got[0].message}")
    for name, body in firing:
        if not run(body):
            problems.append(f"D-code-span: {name} did not fire")
    readers = 0
    for want, have, what in (
        ({"actors", "records", "record verbs", "value sets", "terms", "qualifiers"},
         VOCABULARY_CATEGORIES, "category set"),
        ({"MUST", "NOT", "MAY", "EVERY", "EXISTS", "IF", "WHEN"}, reserved_capitals()[0], "reserved tokens"),
        ({"Identity", "Invariant", "External check", "Housekeeping", "Action wiring",
          "Composition state", "Concurrency", "String"}, STANDARD_FAMILIES, "standard families"),
    ):
        readers += 1
        if not want <= set(have):
            problems.append(f"bare-name reader: the grammar's {what} lost {sorted(want - set(have))}")
    return len(silent) + len(firing) + readers


def check_contract_labels_synthetic(problems: list[str]) -> int:
    """X-contract-label (council read 124): a spec citing the contract by a
    label it carries is silent; a label it does not carry fires, and a code
    span is ignored. A label a tombstone in the section titled *Deleted rules*
    of execution-contract.hist.md reserves is carried (unit `execution-contract.md:
    history and stale names go to the record`); a `Deleted:` line elsewhere in
    that file reserves nothing. Returns the fixture count."""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "library" / "atoms").mkdir(parents=True)
        _w(root / "library" / "execution-contract.md").write_text(
            "**Logic confinement 3: Explicit inputs only.** Time is injected.\n", encoding="utf-8")
        _w(root / "library" / "execution-contract.hist.md").write_text(
            "# H\n\n## Moved\n\n```\nDeleted: Store 9. Nothing.\n```\n\n"
            "## Deleted rules\n\n### The Database contract\n\n```\nDeleted: Store 1. Database 1 owns it.\n```\n",
            encoding="utf-8")
        _w(root / "library" / "atoms" / "a.md").write_text(
            "Deleted: Operation 4. Execution Contract Logic confinement 3 owns it.\n"
            "Deleted: Operation 5. Execution Contract Logic confinement 9 owns it.\n"
            "A quoted `Execution Contract Logic confinement 8` is text.\n"
            "Chose: the store supplied under Execution Contract Store 1.\n"
            "Chose: the store supplied under Execution Contract Store 9.\n", encoding="utf-8")
        lines = {f.line for f in check_contract_labels(root)}
    if lines != {2, 5}:
        problems.append(f"X-contract-label: fired on lines {sorted(lines)}, wanted [2, 5]")
    return 5


def check_provenance_drift_synthetic(problems: list[str]) -> int:
    """R-provenance-drift, in a throwaway git repository: the rewrite of the
    status words (`grounded on Final Critique N — D at <sha>` to `done — D`, with
    `, frozen at <sha>` written into round N's `last gate:` entry, or round N's
    entry restored as git last held it) is silent; a moved date, any other gate
    change and a restored entry git never held fire. Returns the fixture count."""
    import subprocess
    import tempfile

    def page(status, gate):
        return f"# X\n\n## Ledger\n\n```\nstatus: {status}\nformal: pending — x\nlast gate: {gate}\nopen: none\n```\n"

    def sh(d, *args):
        subprocess.run(args, cwd=d, check=True, capture_output=True)

    old = "grounded on Final Critique 4 — 2026-06-04 at abcdef1"
    g4 = "2026-06-04 — Final Critique 4 — clean, one sample"
    g5 = "2026-06-09 — Final Critique 5 (delta) — clean, no sample"
    head = {"rewrite": [page(old, g4)], "date": [page(old, g4)], "gate": [page(old, g4)],
            "restored": [page(old, g4), page(old, g5)], "invented": [page(old, g4), page(old, g5)]}
    now = {
        "rewrite": page("done — 2026-06-04", "2026-06-04 — Final Critique 4, frozen at abcdef1 — clean, one sample"),
        "date": page("done — 2026-06-05", "2026-06-04 — Final Critique 4, frozen at abcdef1 — clean, one sample"),
        "gate": page("done — 2026-06-04", "2026-06-04 — Final Critique 4, frozen at abcdef1 — clean, confirmed"),
        "restored": page("done — 2026-06-04", g5 + "; 2026-06-04 — Final Critique 4, frozen at abcdef1 — clean, one sample"),
        "invented": page("done — 2026-06-04", g5 + "; 2026-06-04 — Final Critique 4, frozen at abcdef1 — clean, confirmed"),
    }
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "library" / "atoms").mkdir(parents=True)
        sh(d, "git", "init", "-q")
        sh(d, "git", "config", "user.email", "t@t")
        sh(d, "git", "config", "user.name", "t")
        for stage in (0, 1):
            for name, texts in head.items():
                _w(root / "library" / "atoms" / f"{name}.md").write_text(texts[min(stage, len(texts) - 1)], encoding="utf-8")
            sh(d, "git", "add", "-A")
            sh(d, "git", "commit", "-q", "--allow-empty", "-m", f"stage {stage}")
        pats = {}
        for name, text in now.items():
            f = root / "library" / "atoms" / f"{name}.md"
            f.write_text(text, encoding="utf-8")
            pats[f] = Pattern(path=f, text=text, invariant_count=0, done=True)
        got = {(x.path.stem, x.message.split("`")[1]) for x in check_provenance_drift(root, pats)}
    want = {("date", "status:"), ("gate", "last gate:"), ("invented", "last gate:")}
    if got != want:
        problems.append(f"R-provenance-drift: fired at {sorted(got)}, want {sorted(want)}")
    return len(now)


def check_section_titles_synthetic(problems: list[str]) -> int:
    """X-section-title (council read 126): a citation naming a heading of the
    file it names, a heading of its own page, or the start of a long heading is
    silent; a title no file carries fires. Returns the fixture count."""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "library" / "atoms").mkdir(parents=True)
        _w(root / "how" / "pressure-testing.md").write_text(
            "## A compensator is exclusive — one writer per act\n", encoding="utf-8")
        # a section moved whole to the page's history file is still the page's
        _w(root / "how" / "pressure-testing.hist.md").write_text(
            "# h\n\n## What \"grounded\" means\n", encoding="utf-8")
        _w(root / "library" / "atoms" / "a.md").write_text(
            "## Which closing stands\n\n"
            "Read the section titled Which closing stands for both keys.\n"
            "Per the section titled *A compensator is exclusive* in `pressure-testing.md`.\n"
            "Per the section titled Where the money goes in `pressure-testing.md`.\n"
            "Per the section titled Which opening stands.\n"
            "Per the section titled *What \"grounded\" means* in `pressure-testing.md`.\n", encoding="utf-8")
        lines = {f.line for f in check_section_titles(root)}
    if lines != {5, 6}:
        problems.append(f"X-section-title: fired on lines {sorted(lines)}, wanted [5, 6]")
    return 5


def check_generated_views_synthetic(problems: list[str]) -> int:
    """The links the generated views read (council read 93). F-stripped-link
    fires on a bracket-stripped link and is silent on a link and a code span;
    F-composes-list fires on a Composes section with no linked list; the
    taxonomy reader counts list items only, once each; a migrated spec's
    invariants are counted from rule labels. Returns the fixture count."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "taxonomy"))
    from reverse_index import parse_composition  # noqa: E402
    n = 0
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "a.md").write_text(
            "Wiring of permissions(../atoms/permissions.md) here.\n"
            "A [Permissions](../atoms/permissions.md) link and `x(./y.md)` code.\n", encoding="utf-8")
        lines = {f.line for f in check_stripped_links(root)}
        n += 2
        if lines != {1}:
            problems.append(f"F-stripped-link: fired on lines {sorted(lines)}, wanted [1]")
    listed = ("# X\n\n## Composes\n\n- **[Permissions](../atoms/permissions.md)** — the grants.\n"
              "- **[Session](../atoms/session.md)** *(optional)* — the sessions.\n\n"
              "Term composition: wiring of [Permissions](../atoms/permissions.md) — the gate.\n\n## Next\n")
    bare = "# X\n\n## Composes\n\n```\nComposes 1: EXACTLY ONE Session instance MUST serve.\n```\n\n## Next\n"
    with tempfile.TemporaryDirectory() as d:
        comp = Path(d) / "library" / "compositions"
        comp.mkdir(parents=True)
        pats = {}
        for name, text in (("listed", listed), ("bare", bare)):
            f = comp / f"{name}.md"
            f.write_text(text, encoding="utf-8")
            pats[f] = Pattern(path=f, text=text, invariant_count=0, done=False)
        got = {f.path.stem for f in check_composes_list(pats)}
        n += 2
        if got != {"bare"}:
            problems.append(f"F-composes-list: fired on {sorted(got)}, wanted ['bare']")
        atoms = parse_composition(comp / "listed.md")["atoms"]
        n += 1
        if atoms != ["permissions", "session"]:
            problems.append(f"taxonomy reader: read {atoms}, wanted the two list items once each")
    n += 1
    rules = "- **Invariant 1 — A.**\n```\nInvariant 1.1: x.\nInvariant 2.1: y.\nDeleted: Invariant 3. Gone.\n```\n"
    if invariant_numbers(rules) != {1, 2}:
        problems.append(f"invariant_numbers: read {sorted(invariant_numbers(rules))}, wanted [1, 2]")
    return n


def check_constituents_synthetic(problems: list[str]) -> int:
    """F-constituents (council read 94). Three homes that agree stay silent; a
    list item the declaration omits, a declaration naming a spec the list omits,
    and a serve rule naming a spec the list omits each fire; a composition with
    no second home is not compared. Returns the fixture count."""
    import tempfile
    head = "# {t}\n\nTerm qualifiers: migrated.\n\n"
    def comp(title, items, term, serve):
        body = head.format(t=title) + "## Composes\n\n"
        body += "".join(f"- **[{n}](../atoms/{s}.md)** — a role.\n" for n, s in items) + "\n"
        if serve:
            body += "```\n" + "".join(f"Composes {i}: EXACTLY ONE {n} instance MUST serve the composition.\n"
                                        for i, n in enumerate(serve, 1)) + "```\n\n"
        if term is not None:
            body += "Term constituents: " + ", ".join(f"[{n}](../atoms/{s}.md)" for n, s in term) + ".\n\n"
        return body + "## Next\n"
    P, S = ("Permissions", "permissions"), ("Session", "session")
    cases = [
        ("agree", comp("Agree", [P, S], [P, S], ["Permissions", "Session"]), False),
        ("no second home", comp("Alone", [P, S], None, []), False),
        ("a list item the declaration omits", comp("Extra", [P, S], [P], []), True),
        ("a declaration naming a spec the list omits", comp("Short", [P], [P, S], []), True),
        ("a serve rule naming a spec the list omits", comp("Serve", [P], None, ["Permissions", "Session"]), True),
    ]
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "library" / "atoms").mkdir(parents=True)
        (root / "library" / "compositions").mkdir(parents=True)
        pats = {}
        for n, stem in (P, S):
            f = root / "library" / "atoms" / f"{stem}.md"
            f.write_text(f"# {n}\n", encoding="utf-8")
            pats[f] = Pattern(path=f, text=f"# {n}\n", invariant_count=0, done=False)
        for name, text, _ in cases:
            f = root / "library" / "compositions" / (name.replace(" ", "-") + ".md")
            f.write_text(text, encoding="utf-8")
            pats[f] = Pattern(path=f, text=text, invariant_count=0, done=False)
        fired = {f.path.stem.replace("-", " ") for f in check_constituents_agree(pats)}
    for name, _, should in cases:
        if (name in fired) != should:
            problems.append(f"F-constituents: {name} {'did not fire' if should else 'fired'}")
    return len(cases)


def check_renumber_synthetic(problems: list[str]) -> int:
    """F-renumber (council read 96), in a throwaway git repository. A migration
    that tombstones what it removes stays silent; one that drops an invariant
    and moves another into the freed number fires twice; a working-tree edit
    that declares a tombstoned number again fires. Returns the fixture count."""
    import subprocess
    import tempfile

    def inv(pairs, migrated=False, tomb=()):
        head = "# X\n\n" + ("Term qualifiers: migrated — rewritten in GRACE lang v0.51.\n\n" if migrated else "")
        body = "".join(f"- **Invariant {n} — {t}.**\n" + (f"  ```\n  Invariant {n}.1: A store MUST keep it.\n  ```\n" if migrated else "")
                       for n, t in pairs)
        body += "".join(f"```\nDeleted: Invariant {n}. Identity 1 owns it.\n```\n" for n in tomb)
        return head + body

    def hist(tomb):
        # a pattern's tombstones, in its history file (Hard invariant 25, v0.74)
        return ("# X — history\n\n## Deleted rules\n\n### Invariants\n\n```\n"
                + "".join(f"Deleted: Invariant {n}. Identity 1 owns it.\n" for n in tomb) + "```\n")

    def sh(d, *args):
        subprocess.run(args, cwd=d, check=True, capture_output=True)

    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "library" / "atoms").mkdir(parents=True)
        sh(d, "git", "init", "-q")
        sh(d, "git", "config", "user.email", "t@t")
        sh(d, "git", "config", "user.name", "t")
        files = {
            "moved": [inv([(1, "Entry immutability"), (2, "No id reuse"), (3, "Chain and store durability")]),
                      inv([(1, "Entry immutability"), (2, "Chain durability")], migrated=True)],
            "kept": [inv([(1, "Entry immutability"), (2, "No id reuse"), (3, "Chain and store durability")]),
                     inv([(1, "Entry immutability"), (3, "Chain durability")], migrated=True, tomb=(2,))],
            "reused": [inv([(1, "Entry immutability")], migrated=True, tomb=(2,)),
                       inv([(1, "Entry immutability")], migrated=True, tomb=(2,))],
        }
        # the tombstones moved to the history file: at the migration for one, at
        # HEAD for the other, whose working tree then declares the number again
        files["kept-moved"] = [inv([(1, "Entry immutability"), (2, "No id reuse"), (3, "Chain and store durability")]),
                               inv([(1, "Entry immutability"), (3, "Chain durability")], migrated=True)]
        files["reused-moved"] = [inv([(1, "Entry immutability")], migrated=True),
                                 inv([(1, "Entry immutability")], migrated=True)]
        histories = {"kept-moved": [None, hist((2,))], "reused-moved": [hist((2,)), hist((2,))]}
        for stage in (0, 1):
            for name, texts in files.items():
                _w(root / "library" / "atoms" / f"{name}.md").write_text(texts[stage], encoding="utf-8")
                if name in histories and histories[name][stage] is not None:
                    _w(root / "library" / "atoms" / f"{name}.hist.md").write_text(histories[name][stage], encoding="utf-8")
            sh(d, "git", "add", "-A")
            sh(d, "git", "commit", "-q", "-m", f"stage {stage}")
        # a spec migrated under one name and renamed afterwards is read at its old name
        _w(root / "library" / "atoms" / "old-name.md").write_text(files["moved"][0], encoding="utf-8")
        sh(d, "git", "add", "-A")
        sh(d, "git", "commit", "-q", "-m", "an unmigrated spec under its old name")
        _w(root / "library" / "atoms" / "old-name.md").write_text(files["moved"][1], encoding="utf-8")
        sh(d, "git", "add", "-A")
        sh(d, "git", "commit", "-q", "-m", "migrate it")
        sh(d, "git", "mv", "library/atoms/old-name.md", "library/atoms/renamed.md")
        sh(d, "git", "commit", "-q", "-m", "rename it")
        files["renamed"] = files["moved"]
        # the working tree declares the tombstoned number again
        _w(root / "library" / "atoms" / "reused.md").write_text(
            inv([(1, "Entry immutability"), (2, "Order density")], migrated=True), encoding="utf-8")
        _w(root / "library" / "atoms" / "reused-moved.md").write_text(
            inv([(1, "Entry immutability"), (2, "Order density")], migrated=True), encoding="utf-8")
        pats = {}
        for name in files:
            f = root / "library" / "atoms" / f"{name}.md"
            pats[f] = Pattern(path=f, text=f.read_text(encoding="utf-8"), invariant_count=0, done=False)
        got: dict[str, list[str]] = {}
        for x in check_invariant_numbers(root, pats):
            got.setdefault(x.path.stem, []).append(x.message)
    wants = [("kept", 0, ""), ("moved", 2, "now stands at Invariant 2"), ("reused", 1, "tombstoned at HEAD"),
             ("renamed", 2, "now stands at Invariant 2"), ("kept-moved", 0, ""),
             ("reused-moved", 1, "tombstoned at HEAD")]
    for name, count, needle in wants:
        msgs = got.get(name, [])
        if len(msgs) != count or (needle and not any(needle in m for m in msgs)):
            problems.append(f"F-renumber: {name} gave {msgs}")
    return len(wants)



# ── Requirement text (Z), INCOSE's mechanical rules, pinned synthetically ─── #
# The Z checks landed 2026-10-29. Each was tuned on the corpus (the first run's
# 494 personal pronouns on Term lines, 71 uses of "effective" inside declared
# names, 308 durations and counts), so each is pinned from both sides: the
# correct text a tuning made silent stays silent, and every form fires. The
# exemplars on the corpus are pinned silent too.
REQ_PAGE = """# Gizmo

## Summary

A gizmo holds a reading, as appropriate, etc. — prose, which Z never reads.

## Structure

```
Operation 1: The atom MUST answer within an appropriate interval.
Operation 2: The atom MUST record the reason where possible.
Operation 3: The atom MUST record it.
Operation 4: IF the reading EQUALS several THEN the atom MUST answer ambiguous.
Operation 5: The atom MUST record the sufficient evidence.
Operation 6: The atom MUST place an identity that is not under guard under guard.
Operation 7: The atom MUST store the record as required by Execution Contract Database 1.
Operation 8: The atom MUST refuse a set that is empty, that repeats a name, OR that carries a blank name.
Operation 9: The atom MUST answer `etc.` as a literal code.
Operation 10: This atom MUST record the reading.
Operation 11: The atom MUST record the reading; that MUST carry the gizmo id.
```

WHY: and/or, if possible, it — a WHY is no rule text.

Term reading: none | sole | several — how many gizmos a lookup found.

Term sufficient evidence: the evidence a ruling rests on.

Term seam: the atom's boundary, as Execution Contract Logic confinement 11 declares it.

Term channel: email, sms, push, etc.

Term contact: an email and/or a phone number.

Term edge: the later of two outages, the first where that is later.

Term relay: the record a hop forwards, and the hop that forwards this.

Term name cap: the maximum length of a name, in Unicode code points.

Term length bound: the maximum length the deployment declares for a string input.

Term whole amount: a whole number of the currency's minor unit.

Term unit price: the price of one gizmo — a whole amount.

Term hold window: the length of time a hold stands.

Term integer width: the largest count the deployment's integers carry without loss.

## Status

`todo`

```
Operation 12: The atom MUST answer as appropriate.
```

Term late: and/or, below Status, which Z never reads.
"""

REQ_FIRING = sorted([
    ("Z-vague", "Operation 1"), ("Z-escape", "Operation 2"), ("Z-pronoun", "Operation 3"),
    ("Z-pronoun", "Operation 11"), ("Z-open-ended", "Term channel"), ("Z-and-or", "Term contact"),
    ("Z-pronoun", "Term edge"), ("Z-pronoun", "Term relay"), ("Z-unit", "Term length bound"),
])

# a declared value, a declared name, two relatives, a named authority, a code
# span, a determiner, a Term's own `it`, a unit, a unit through a Term, a
# duration and a count; prose, a WHY and what lies below Status
REQ_SILENT = ("Operation 4", "Operation 5", "Operation 6", "Operation 7", "Operation 8",
              "Operation 9", "Operation 10", "Operation 12", "Term reading",
              "Term sufficient evidence", "Term seam", "Term name cap", "Term whole amount",
              "Term unit price", "Term hold window", "Term integer width", "Term late")

# the exemplars: Cart and Permissions name their units, Duplicate Prevention
# writes a relative `that` in six rules, Credential's effective-active
# credential is the declared name that kept "effective" off the list
REQ_SILENT_PAGES = {("Z-unit", "cart"), ("Z-unit", "permissions"),
                    ("Z-pronoun", "duplicate-prevention"), ("Z-vague", "credential")}


def check_requirement_text_synthetic(problems: list[str], patterns) -> int:
    """Z: the synthetic page fires each form exactly once where it should and
    nowhere else, and the corpus exemplars stay silent. Returns the fixture
    count."""
    pat = Pattern(path=Path("synthetic/atoms/gizmo.md"), text=REQ_PAGE,
                  invariant_count=0, done=False)
    found = [(f.code, f.message.split(": ", 1)[0]) for f in check_requirement_text({pat.path: pat})]
    if sorted(found) != REQ_FIRING:
        problems.append(f"Z: the synthetic page fired {sorted(found)}, want {REQ_FIRING}")
    for label in REQ_SILENT:
        if any(lab == label for _, lab in found):
            problems.append(f"Z: fired on {label}, which is correct text the tuning made silent")
    got = {(f.code, f.path.stem) for f in check_requirement_text(patterns)}
    for code, stem in sorted(REQ_SILENT_PAGES & got):
        problems.append(f"{code}: fired on {stem}, the exemplar this check was tuned against "
                        f"— the check has lost precision, or the page has a new site to read")
    return len(REQ_FIRING) + len(REQ_SILENT) + len(REQ_SILENT_PAGES)


# ── The IR (tools/grace/ir.py), pinned synthetically and on the corpus ───── #
# The parser landed 2026-10-29 with its proof: every spec parses, each
# document's rule count equals cites.py's, every label is unique on its page,
# every rule a Check names exists, every Composes entry resolves to a spec. The
# synthetic pair pins the reading and each finding from both sides, which owner
# of a Non-goal is forthcoming among them, and read again from a folder outside
# the repo it pins one-spec mode on a draft (the Grace connector's,
# 2026-10-30); the corpus pin holds the findings the proof
# makes on the specs as they stand, exactly, so a new finding or a cured one
# both send someone to look.
IR_ATOM = """# Widget

## Summary

A widget holds a count.

## Structure

### Operations

```
make(name, optional size)
  answers widget_id
  refuses invalid-name | storage-failure
```

```
Operation 1: [Make] MUST record EXACTLY ONE widget.
Operation 2: WHEN the name EQUALS blank:
  Operation 2a: [Make] MUST answer invalid-name.
Deleted: Operation 3. Execution Contract Read 4 owns it.{dup}
```

| Call | Case | Answer | Effect |
|---|---|---|---|
| [Make] | name given | the widget id | one widget lands (Operation 1, Execution Contract Read 4) |

### Invariants

- **Invariant 1 — One count.**
  ```
  Invariant 1.1: EVERY widget MUST carry a count.
  ```

## Generation acceptance

### Conformance checks

```
Check 1.1: An auditor MUST find EVERY widget carrying a count (Invariant 1.1).
Check 1.2: An auditor MUST find no refused make recorded (Operation 2, Execution Contract Read 4).
Check 1.3: An auditor MUST find EVERY widget made once (Invariant 1).{bad}
```

## Non-goals

```
Non-goal 1: The atom MUST NOT price a widget.
Non-goal 2: The atom MUST NOT ship a widget.
Non-goal 3: The atom MUST NOT paint a widget.
```

NOTE: the owners — a pricing and discount pattern *(forthcoming)* (Non-goal 1); [Gadget Line and Rail](../compositions/gadget-line.md), the deployment and Widget Shipping *(not yet in the library)* (Non-goal 2); [Gadget Line](../compositions/gadget-line.md) and the deployment, a painting layer (Non-goal 3).

## Terms

Term widget: one thing made — a [Widget].

Term actors: the atom.

### Vocabulary

#### Widget

One thing made.

Kind:       Type

## Status

`todo` — see the Ledger.
"""

IR_COMPOSITION = """# Gadget Line

## Composes

- **[Widget](../atoms/widget.md)** — the thing made.{link}

```
Composes 1: EXACTLY ONE Widget instance MUST serve the composition.
```

## Generation acceptance

```
Check 1.1: An auditor MUST find the widget (Widget Invariant 1.1).
```
"""

IR_BROKEN = {
    "dup": "\nOperation 1: [Make] MUST record a widget.",
    "bad": ("\nCheck 1.4: An auditor MUST find nothing (Invariant 9.9)."
            "\nCheck 1.5: An auditor MUST find nothing (Operation 3)."
            "\nCheck 1.6: An auditor MUST find nothing (Execution Contract Read 9)."),
    "link": "\n- **[Sprocket](../atoms/sprocket.md)** — a part no spec defines.",
}

IR_FIRING: set[tuple[str, str, str]] = set()


def check_ir_synthetic(problems: list[str]) -> None:
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    import ir

    def run(broken: bool) -> tuple[list[dict], list[tuple]]:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for sub in ("library/atoms", "library/compositions"):
                (root / sub).mkdir(parents=True)
            fill = IR_BROKEN if broken else {k: "" for k in IR_BROKEN}
            _w(root / "library" / "atoms" / "widget.md").write_text(
                IR_ATOM.format(dup=fill["dup"], bad=fill["bad"]), encoding="utf-8")
            _w(root / "library" / "compositions" / "gadget-line.md").write_text(
                IR_COMPOSITION.format(link=fill["link"]), encoding="utf-8")
            _w(root / "library" / "execution-contract.md").write_text(
                "**Read 4:** A refused write writes nothing.\n", encoding="utf-8")
            if broken:
                (root / "library" / "atoms" / "garbled.md").write_bytes(b"# Garbled\n\xff\xfe\n")
            docs, findings = ir.build(root)
            return docs, findings + ir.prove(root, docs)

    docs, findings = run(False)
    if findings:
        problems.append(f"IR: the clean pair made findings: {findings}")
    widget = next((x for x in docs if x["spec"] == "library/atoms/widget.md"), None)
    if widget is None:
        problems.append("IR: the clean atom made no document")
        return
    rules = {r["label"]: r for r in widget["rules"]}
    want = {
        "rules": len(rules) == 10 and rules["Operation 2a"]["parent"] == "Operation 2",
        "section": rules["Invariant 1.1"]["section"] == ["Structure", "Invariants", "Invariant 1 — One count."],
        "tombstone": [t["label"] for t in widget["tombstones"]] == ["Operation 3"],
        "signature": widget["signatures"] == [{
            "action": "make", "inputs": [{"name": "name", "optional": False, "type": None}, {"name": "size", "optional": True, "type": None}],
            "answers": ["widget_id"], "refuses": ["invalid-name", "storage-failure"], "line": 12}],
        "row": widget["case_tables"][0]["rows"][0]["rules"] == ["Operation 1", "Execution Contract Read 4"],
        "tests": [c["tests"] for c in widget["checks"]] == [
            ["Invariant 1.1"], ["Operation 2", "Execution Contract Read 4"], ["Invariant 1"]],
        "owners": [(n["label"], [(o["owner"], o["forthcoming"], o["links"]) for o in n["owners"]])
                   for n in widget["non_goals"]] == [
            ("Non-goal 1", [("a pricing and discount pattern *(forthcoming)*", True, [])]),
            ("Non-goal 2", [("[Gadget Line and Rail](../compositions/gadget-line.md)", False,
                             ["library/compositions/gadget-line.md"]),
                            ("the deployment", False, []),
                            ("Widget Shipping *(not yet in the library)*", True, [])]),
            ("Non-goal 3", [("[Gadget Line](../compositions/gadget-line.md) and the deployment, a painting layer",
                             False, ["library/compositions/gadget-line.md"])])],
        "terms": [(t["name"], t["entry"], t["kind"]) for t in widget["terms"]] == [("widget", "Widget", {"Kind": "Type"})]
        and list(widget["vocabulary"]) == ["actors"],
        "composes": [e["path"] for x in docs if x["spec"] == "library/compositions/gadget-line.md"
                     for e in x["composes"]] == ["library/atoms/widget.md"],
        "status": [x["status"] for x in docs] == ["todo", None],
    }
    for what, held in want.items():
        if not held:
            problems.append(f"IR: the clean atom's {what} read wrong")

    with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as away:
        atom, composition = Path(away) / "widget.md", Path(away) / "gadget-line.md"
        atom.write_text(IR_ATOM.format(dup="", bad=""), encoding="utf-8")
        composition.write_text(IR_COMPOSITION.format(link=""), encoding="utf-8")
        drafts = [ir.parse(p, Path(root)) for p in (atom, composition)]
    read = [(x["spec"], x["kind"]) for x in drafts] + [
        [lk for n in drafts[0]["non_goals"] for o in n["owners"] for lk in o["links"]],
        [e["path"] for e in drafts[1]["composes"]]]
    if read != [(atom.as_posix(), "atom"), (composition.as_posix(), "composition"),
                ["library/compositions/gadget-line.md"] * 2, ["library/atoms/widget.md"]]:
        problems.append(f"IR: a draft outside the repo read wrong: {read}")

    _, findings = run(True)
    got = sorted(f"{Path(f[0]).name}:{f[2]}" for f in findings)
    expect = sorted(["garbled.md:IR-unreadable", "widget.md:IR-count", "widget.md:IR-label",
                     "widget.md:IR-check", "widget.md:IR-check", "widget.md:IR-check",
                     "gadget-line.md:IR-composes"])
    if got != expect:
        problems.append(f"IR: the broken pair made {got}, want {expect}")

    # the proof's other findings (unit `tooling: the reader says what the projector may take`): a term entry declared twice on a page, the arms the
    # reader takes the Execution Contract's Read 3 to give every read, and a projectable table that is not one entry for each rule
    twice = IR_ATOM.format(dup="", bad="").replace("#### Widget\n\nOne thing made.\n\nKind:       Type\n", "#### Widget\n\nOne thing made.\n\nKind:       Type\n\n#### Widget\n\nAgain.\n\nKind:       Type\n")
    with tempfile.TemporaryDirectory() as root:
        (Path(root) / "library" / "atoms").mkdir(parents=True)
        (Path(root) / "library" / "atoms" / "widget.md").write_text(twice, encoding="utf-8")
        (Path(root) / "library" / "execution-contract.md").write_text("**Read 3: A failed read writes nothing.** An action that fails to read writes nothing.\n", encoding="utf-8")
        docs, _ = ir.build(Path(root))
        found = sorted(f[2] for f in ir.prove(Path(root), docs) if f[2] in ("IR-entry", "IR-contract-arms"))
        docs[0]["projectable"] = docs[0]["projectable"][:-1]
        found += sorted(f[2] for f in ir.prove(Path(root), docs) if f[2] == "IR-projectable")
    if found != ["IR-contract-arms", "IR-entry", "IR-projectable"]:
        problems.append(f"IR: a twin entry, a Read 3 without its arm and a short projectable table made {found}")


# What the reader carries beside the rules (unit `tooling: the reader carries what the projector lacked`,
# 2026-11-15): the key an Identity rule names as the fields of its Term, the Execution Contract rule a
# predicate rests on (and the rule its word is sent on to), and the term entries that give the rest of a
# rule stating only a necessary condition. Pinned on a small atom, and a twin whose key is named no way
# the reader can read says so in reader_gaps and carries no key.
IR_READER = """# Pin

## Structure

### Identity model

```
Identity 1: The atom MUST identify a pin by the pin's slot.
```

Term pin: one mark on a board — a [Pin].

Term slot: the board and the number a pin carries, or a call names.

Term board: the string naming a board — a [Board].

Term number: the string naming a place on a board — a [Number].

### Operations

```
look(board, number)
  answers set | clear

show(board)
  answers pins(place)
```

```
Operation 1: [Look] MUST answer EXACTLY ONE OF set, clear.
Operation 2: [Look] MUST answer set ONLY IF a set pin EXISTS for the slot.
Operation 3: IF the board is malformed THEN [Look] MUST answer clear (Execution Contract Query 5).
Operation 4: [Show] MUST answer EVERY lit pin carrying the board.
Operation 5: [Show] MUST answer a pin's number AND status.
Operation 6: [Show] MUST answer an empty list for a board no lit pin carries.
Operation 7: [Show] MUST answer pins by number, latest first, then by board (Execution Contract Query 5).
Operation 8: [Show] MUST answer the glow of EVERY status.
```

## Terms

#### Look

Answers whether a place on a board holds a pin, [Set] or [Clear]; a slot with no pin answers clear.

Kind: Operation

#### Pin

One mark on a board.

Kind:       Type

#### Board

Names the board.

Kind:       Field
Field of:   Pin
Projection: board

#### Number

Names the place.

Kind:       Field
Field of:   Pin
Projection: place

#### Status

Where a pin stands: [Lit] or dark.

Kind:       Field
Field of:   Pin
Projection: status

#### Lit

The status of a pin that burns, and [Look]'s answer for one and for a slot with no pin.

Kind:       Member
Member of:  the status
Projection: lit

#### Set

The answer for a place that holds a pin.

Kind:       Member
Member of:  the answer

## Status

`todo` — see the Ledger.
"""

IR_READER_CONTRACT = (
    "**Query 1: A filter carries a value of its axis.** A filter carrying anything else is malformed.\n\n"
    "**Query 5: A filter value is held to the cap.** A value over the cap is malformed (Query 1).\n\n"
    "**Input 2: A bound is a cap.** A value over it is malformed.\n")


def check_ir_reader_carries(problems: list[str]) -> None:
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    import ir

    def read(text: str):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "library" / "atoms").mkdir(parents=True)
            _w(root / "library" / "execution-contract.md").write_text(IR_READER_CONTRACT, encoding="utf-8")
            _w(root / "library" / "atoms" / "pin.md").write_text(text, encoding="utf-8")
            return ir.parse(root / "library" / "atoms" / "pin.md", root)

    doc = read(IR_READER)
    rules = {r["label"]: r for r in doc["rules"]}
    want = {
        "key": doc["keys"] == [{"rule": "Identity 1", "line": 8, "thing": "pin", "term": "slot",
                                "names": ["board", "number"], "fields": ["board", "place"]}],
        "cited meaning": [(c["label"], c["via"]) for c in rules["Operation 3"].get("cited_meaning", [])] == [
            ("Execution Contract Query 5", None), ("Execution Contract Query 1", "Execution Contract Query 5")],
        "its text": rules["Operation 3"]["cited_meaning"][1]["text"].startswith("A filter carrying anything else"),
        "completed by": [(c["entry"], c["kind"]) for c in rules["Operation 2"].get("completed_by", [])] == [
            ("Look", "Operation"), ("Set", "Member")],
        "shapes": {l: rules[l].get("answer_shape", {}).get("shape") for l in ("Operation 4", "Operation 5", "Operation 6", "Operation 7")}
        == {"Operation 4": "every", "Operation 5": "fields", "Operation 6": "empty", "Operation 7": "order"},
        "every, resolved": {k: rules["Operation 4"]["answer_shape"][k] for k in ("where", "carrying", "arm", "arm_fields")}
        == {"where": [{"field": "status", "value": "lit"}], "carrying": ["board"], "arm": "pins", "arm_fields": ["place"]},
        "empty, for": rules["Operation 6"]["answer_shape"]["carrying"] == ["board"],
        "order": rules["Operation 7"]["answer_shape"]["by"] == [{"field": "place", "direction": "descending"},
                                                                {"field": "board", "direction": None}],
        "order cites": [c["label"] for c in rules["Operation 7"]["answer_shape"]["cited"]] == ["Execution Contract Query 5"],
        "a member's answers": [(e["name"], e["answers"][0]["operation"], e["answers"][0]["for"])
                               for e in doc["term_entries"] if e.get("answers")]
        == [("Lit", "Look", ["a record standing in the member", "no record"])],
        "a shape the reader cannot read is a gap, not a guess": "answer_shape" not in rules["Operation 8"]
        and [g["rule"] for g in doc["reader_gaps"]] == ["Operation 8"],
        "a rule needing neither carries neither": "completed_by" not in rules["Operation 3"]
        and "cited_meaning" not in rules["Operation 2"] and "cited_meaning" not in rules["Operation 1"],
    }
    for what, held in want.items():
        if not held:
            problems.append(f"IR reader: {what} read wrong: {doc['keys']} {doc['reader_gaps']}")
    twin = read(IR_READER.replace("the pin's slot", "its id"))
    if twin["keys"] or [g["rule"] for g in twin["reader_gaps"]] != ["Identity 1", "Operation 8"]:
        problems.append(f"IR reader: a key named no way the reader reads gave {twin['keys']} {twin['reader_gaps']}")
    bare = read(IR_READER.replace("#### Number\n\nNames the place.\n\nKind:       Field\nField of:   Pin\n"
                                  "Projection: place\n\n", ""))
    if bare["keys"] or "Identity 1" not in [g["rule"] for g in bare["reader_gaps"]]:
        problems.append(f"IR reader: a list naming a thing that is no Field entry gave {bare['keys']}, not a gap")


# A composition and its constituent, for what the reader carries of a composition's wiring:
# a call's arguments bound to the callee's inputs through the callee's term entries, the tests
# on a constituent's answer, the composition's own records and their keys, and the writes of
# one transaction. A phrase that binds to no input, an answer that is no arm, a record with no
# key: each is a reader gap, and nothing is guessed.
IR_WIRING_LAMP = """# Lamp

## Structure

```
turn(switch_ref, level)
  answers lit
  refuses jammed
```

## Terms

#### Switch Reference

Names the switch.

Kind:       Field
Field of:   Lamp
Projection: switch_ref

#### Level

How bright.

Kind:       Parameter
Parameter of: Turn
Projection: level

## Status

`todo` — see the Ledger.
"""

IR_WIRING_ROOM = """# Room

## Composes

- [Lamp](../atoms/lamp.md) — the light.

## Structure

```
Action wiring 1: An admitted switch MUST call Lamp's turn with the switch reference, the level AND the colour.
Action wiring 2: IF Lamp's turn answers jammed OR dim THEN an admitted switch MUST answer fault.
Action wiring 3: An admitted switch MUST write the lamp entry AND the lamp event in one transaction (Execution Contract Database 1).
Action wiring 4: IF Lamp's turn answers lit THEN an admitted switch MUST write the lamp record in the transaction of Action wiring 3.
Action wiring 5: An admitted switch MUST call Lamp's snuff.
Composition state 1: The composition MUST store a lamp log.
Composition state 2: The composition MUST key the lamp log by switch reference.
Composition state 3: The composition MUST store the strict inverse of the lamp log.
```

## Status

`todo` — see the Ledger.
"""


def check_ir_wiring(problems: list[str]) -> None:
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    import ir
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "library" / "atoms").mkdir(parents=True)
        (root / "library" / "compositions").mkdir(parents=True)
        _w(root / "library" / "execution-contract.md").write_text(IR_READER_CONTRACT, encoding="utf-8")
        _w(root / "library" / "atoms" / "lamp.md").write_text(IR_WIRING_LAMP, encoding="utf-8")
        _w(root / "library" / "compositions" / "room.md").write_text(IR_WIRING_ROOM, encoding="utf-8")
        doc = ir.parse(root / "library" / "compositions" / "room.md", root)
        atom = ir.parse(root / "library" / "atoms" / "lamp.md", root)
    calls = {c["rule"]: c for c in doc["calls"]}
    want = {
        "a call, bound through the callee's entries": [(a["phrase"], a["binds"]) for a in calls["Action wiring 1"]["args"]]
        == [("the switch reference", "switch_ref"), ("the level", "level"), ("the colour", None)],
        "the callee as its signature names it": (calls["Action wiring 1"]["constituent"], calls["Action wiring 1"]["action"],
                                                 calls["Action wiring 1"]["path"]) == ("Lamp", "turn", "library/atoms/lamp.md"),
        "a modal": calls["Action wiring 1"]["modal"] == "MUST",
        "a test on an answer": [(t["rule"], t["arms"]) for t in doc["answer_tests"]]
        == [("Action wiring 2", ["jammed"]), ("Action wiring 4", ["lit"])],
        "a record and its key": [(r["name"], r["key"], r.get("key_rule")) for r in doc["records"]]
        == [("lamp log", "switch reference", "Composition state 2"), ("inverse of lamp log", None, None)],
        "a transaction and what joins it": [(t["rule"], t["writes"], t.get("joins")) for t in doc["transactions"]]
        == [("Action wiring 3", ["lamp entry", "lamp event"], None), ("Action wiring 4", ["lamp record"], "Action wiring 3")],
        "a gap for each thing the reader cannot bind": sorted((g["rule"], " ".join(g["what"].split(" ")[:3])) for g in doc["reader_gaps"])
        == [("Action wiring 1", "the reader bound"), ("Action wiring 2", "the reader read"), ("Action wiring 5", "the reader found"),
            ("Composition state 3", "no key read")],
        "an atom carries none": not (atom["calls"] or atom["answer_tests"] or atom["records"] or atom["transactions"]),
    }
    for what, held in want.items():
        if not held:
            problems.append(f"IR wiring: {what} read wrong: {doc['calls']} {doc['answer_tests']} {doc['records']} {doc['transactions']} {doc['reader_gaps']}")


# An atom whose key is an id the system makes (`identify a pin by the pin id`): carried with the Field entry named for the id and the
# rule that says the host allocates it at the seam; an id no rule allocates is a reader gap, and so is one with no Field entry. A case
# row whose Owner cell gives a family once and bare numbers after it (`Operation 2, 3`) names every label in it.
IR_ID_KEY = """# Tag

## Structure

### Identity model

```
Identity 1: The atom MUST identify a tag by the tag id.
Identity 2: The host MUST allocate a tag id at the atom's seam.
```

### Operations

```
stick(label)
  answers tag_id
```

```
Operation 1: [Stick] MUST record EXACTLY ONE tag.
Operation 2: [Stick] MUST answer tag_id.
Operation 3: [Stick] MUST stamp placed instant from the injected now.
```

| Call | Case | Answer | Effect |
|---|---|---|---|
| [Stick] | label present | tag id | one tag lands (Operation 1, 2, 3) |

## Terms

#### Tag

One mark.

Kind:       Type

#### Tag Id

Names the tag.

Kind:       Field
Field of:   Tag
Projection: tag_id

## Status

`todo` — see the Ledger.
"""


def check_ir_id_key(problems: list[str]) -> None:
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    import ir

    def read(text: str):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "library" / "atoms").mkdir(parents=True)
            _w(root / "library" / "execution-contract.md").write_text(IR_READER_CONTRACT, encoding="utf-8")
            _w(root / "library" / "atoms" / "tag.md").write_text(text, encoding="utf-8")
            return ir.parse(root / "library" / "atoms" / "tag.md", root)

    doc = read(IR_ID_KEY)
    want = {
        "the id key": doc["keys"] == [{"rule": "Identity 1", "line": 8, "thing": "tag", "term": "tag id", "names": ["tag id"],
                                       "fields": ["tag_id"], "id": True, "source": {"how": "fresh", "rule": "Identity 2", "line": 9}}],
        "a row names every label of its list": doc["case_tables"][0]["rows"][0]["rules"] == ["Operation 1", "Operation 2", "Operation 3"],
        "no gap": not [g for g in doc["reader_gaps"] if g["rule"] == "Identity 1"],
    }
    for what, held in want.items():
        if not held:
            problems.append(f"IR id key: {what} read wrong: {doc['keys']} {doc['case_tables'][0]['rows'][0]['rules']} {doc['reader_gaps']}")
    nosrc = read(IR_ID_KEY.replace("Identity 2: The host MUST allocate a tag id at the atom's seam.\n", ""))
    nofield = read(IR_ID_KEY.replace("#### Tag Id\n\nNames the tag.\n\nKind:       Field\nField of:   Tag\nProjection: tag_id\n\n", ""))
    for what, twin in (("an id no rule allocates", nosrc), ("an id with no Field entry", nofield)):
        if twin["keys"] or "Identity 1" not in [g["rule"] for g in twin["reader_gaps"]]:
            problems.append(f"IR id key: {what} gave {twin['keys']}, not a gap")


IR_TRANSITION = """# Tag

## Structure

### Identity model

```
Identity 1: The atom MUST identify a tag by the tag id.
Identity 2: The host MUST allocate a tag id at the atom's seam.
```

Term terminal call: a [Retire] or a [Lapse] call — the two that end a tag.

### Operations

```
retire(tag_id)
  answers ok
  refuses not-known | not-live

lapse(tag_id)
  answers ok
  refuses not-known | not-live
```

```
Operation 1: [Retire] MUST stand the tag in retired.
Operation 2: IF no tag EXISTS for the tag id THEN a terminal call MUST answer not-known.
Operation 3: IF the tag's status DOES NOT EQUAL live THEN a terminal call MUST answer not-live.
Operation 4: [Lapse] MUST stand the tag in lapsed.
State 1: A terminal call MUST stamp the call's end stamp from the injected now.
Invariant 1.1: A tag carrying retired instant MUST stand in retired.
Invariant 1.2: A tag carrying lapse instant MUST stand in lapsed.
```

Term end stamp: retired instant | lapse instant — the one stamp an ended tag carries.

## Terms

#### Tag Id

Names the tag.

Kind:       Field
Field of:   the tag record
Projection: tag_id

#### Status

The tag's state.

Kind:       Field
Field of:   the tag record
Projection: status

#### Retired Instant

When it was retired.

Kind:       Field
Field of:   the tag record
Projection: retired_at

#### Lapse Instant

When it lapsed.

Kind:       Field
Field of:   the tag record
Projection: lapsed_at

#### Live

Kind:       Member
Member of:  the tag status
Role:       Outcome

#### Retired

Kind:       Member
Member of:  the tag status
Role:       Outcome

#### Lapsed

Kind:       Member
Member of:  the tag status
Role:       Outcome

## Status

`todo` — see the Ledger.
"""


def check_ir_transitions(problems: list[str]) -> None:
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    import ir

    def read(text: str):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "library" / "atoms").mkdir(parents=True)
            _w(root / "library" / "execution-contract.md").write_text(IR_READER_CONTRACT, encoding="utf-8")
            _w(root / "library" / "atoms" / "tag.md").write_text(text, encoding="utf-8")
            return ir.parse(root / "library" / "atoms" / "tag.md", root)

    doc = read(IR_TRANSITION)
    got = {t["action"]: t for t in doc["transitions"]}
    want = {
        "two transitions, one for each action": sorted(got) == ["lapse", "retire"],
        "the state it stands and the field": got.get("retire", {}).get("stands") == {"rule": "Operation 1", "line": 27, "value": "retired", "field": "status"},
        "the state it may stand from": got.get("lapse", {}).get("from", {}).get("values") == ["live"] and got["lapse"]["from"]["answer"] == "not-live",
        "the answer where no record carries the id": got.get("retire", {}).get("absent", {}).get("answer") == "not-known",
        "the stamp paired with its state by an Invariant": [got.get(a, {}).get("stamp", {}).get("field") for a in ("retire", "lapse")] == ["retired_at", "lapsed_at"]
                                                          and got["lapse"]["stamp"]["paired_by"] == "Invariant 1.2",
        "the subject a Term lists names every action": doc["rules"][[r["label"] for r in doc["rules"]].index("Operation 2")]["actions"] == ["retire", "lapse"],
        "the record's fields": got.get("retire", {}).get("record_fields") == ["tag_id", "status", "retired_at", "lapsed_at"],
        "no gap": not [g for g in doc["reader_gaps"] if g["what"].startswith("no transition read")],
    }
    for what, held in want.items():
        if not held:
            problems.append(f"IR transitions: {what} read wrong: {doc['transitions']} {doc['reader_gaps']}")
    twins = {
        "no rule for the state it may stand from": IR_TRANSITION.replace("Operation 3: IF the tag's status DOES NOT EQUAL live THEN a terminal call MUST answer not-live.\n", ""),
        "no rule for the answer where no record carries the id": IR_TRANSITION.replace("Operation 2: IF no tag EXISTS for the tag id THEN a terminal call MUST answer not-known.\n", ""),
        "a stamp no Invariant pairs with its state": IR_TRANSITION.replace("Invariant 1.2: A tag carrying lapse instant MUST stand in lapsed.\n", ""),
        "a state that is no Member entry": IR_TRANSITION.replace("#### Lapsed\n\nKind:       Member\nMember of:  the tag status\nRole:       Outcome\n\n", ""),
    }
    for what, text in twins.items():
        twin = read(text)
        bad = [g for g in twin["reader_gaps"] if g["what"].startswith("no transition read")]
        if not bad or len(twin["transitions"]) == 2:
            problems.append(f"IR transitions: {what} gave {[t['action'] for t in twin['transitions']]} and gaps {bad}, not a gap for the action")


IR_RECORD_TYPE = """# Tag

## Structure

### Identity model

```
Identity 1: The atom MUST identify a tag by the tag id.
Identity 2: The host MUST allocate a tag id at the atom's seam.
```

### Operations

```
show(tag_id)
  answers tag | not-known

live_for(owner_ref)
  answers tag_ids
```

```
Operation 1: [Show] MUST answer the tag's stored fields.
Operation 2: [Live For] MUST answer the tag id of EVERY live tag carrying the owner reference.
Operation 3: [Show] MUST NOT write.
Operation 4: [Live For] MUST NOT write.
```

## Terms

#### Tag Id

Names the tag.

Kind:       Field
Field of:   the tag record
Projection: tag_id

#### Live For

The read-only query returning the ids of all live tags of an owner (in the order Execution Contract Read 5 states).

Kind: Operation

#### Creation Instant

When the tag was made.

Kind:       Field
Field of:   the tag record
Projection: made_at

#### Owner Reference

Whose the tag is.

Kind:       Field
Field of:   the tag record
Projection: owner_ref

#### Status

The tag's state.

Kind:       Field
Field of:   the tag record
Projection: status

#### Live

Kind:       Member
Member of:  the tag status
Role:       Outcome

## Status

`todo` — see the Ledger.
"""


def check_ir_record_type(problems: list[str]) -> None:
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    import ir

    def read(text: str):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "library" / "atoms").mkdir(parents=True)
            _w(root / "library" / "execution-contract.md").write_text(IR_READER_CONTRACT + "\n**Read 5: A read answering many records answers them in one order.** Where a specification's read answers more than one record and names no order, it answers them by each record's creation instant, earliest first, then by id ascending (Logic confinement 10).\n", encoding="utf-8")
            _w(root / "library" / "atoms" / "tag.md").write_text(text, encoding="utf-8")
            return ir.parse(root / "library" / "atoms" / "tag.md", root)

    def shapes(doc):
        return {r["label"]: r.get("answer_shape") for r in doc["rules"] if r["label"] in ("Operation 1", "Operation 2")}

    doc = read(IR_RECORD_TYPE)
    got = shapes(doc)
    one, two = got.get("Operation 1") or {}, got.get("Operation 2") or {}
    want = {
        "the record type from `Field of: the tag record`": one.get("thing") == "tag" and two.get("thing") == "tag",
        "`stored fields` is every Field entry of the record, in page order": one.get("fields") == ["tag_id", "made_at", "owner_ref", "status"] and one.get("shape") == "record",
        "the arm it answers under is the one named for the record": one.get("arm") == "tag",
        "a status test through `Member of: the tag status`": two.get("where") == [{"field": "status", "value": "live"}],
        "the ids of every record carrying the call's field": two.get("shape") == "every" and two.get("of") == ["tag_id"] and two.get("carrying") == ["owner_ref"],
        "the order Read 5 states, by the creation instant and then the id": two.get("order_default") == {
            "rule": "Execution Contract Read 5", "by": [{"field": "made_at", "direction": "ascending"}, {"field": "tag_id", "direction": "ascending"}]},
        "no gap": not [g for g in doc["reader_gaps"] if g["kind"] != "no-input-type"],
    }
    for what, held in want.items():
        if not held:
            problems.append(f"IR record type: {what} read wrong: {got} {doc['reader_gaps']}")
    twins = {
        "two record types named by the Field entries": IR_RECORD_TYPE.replace(
            "#### Status\n\nThe tag's state.\n\nKind:       Field\nField of:   the tag record", "#### Status\n\nThe tag's state.\n\nKind:       Field\nField of:   the lamp record"),
        "no answer arm named for the record": IR_RECORD_TYPE.replace("answers tag | not-known", "answers fields | not-known"),
        "a Member of a field that is no Field entry": IR_RECORD_TYPE.replace("Member of:  the tag status", "Member of:  the tag colour"),
    }
    for what, text in twins.items():
        twin = read(text)
        if not any(g["rule"] in ("Operation 1", "Operation 2") for g in twin["reader_gaps"]) or not any(v is None for v in shapes(twin).values()):
            problems.append(f"IR record type: {what} gave {shapes(twin)} and gaps {twin['reader_gaps']}, not a gap")
    nocite = shapes(read(IR_RECORD_TYPE.replace("(in the order Execution Contract Read 5 states)", "")))["Operation 2"]
    nofield = read(IR_RECORD_TYPE.replace("#### Creation Instant\n\nWhen the tag was made.\n\nKind:       Field\nField of:   the tag record\nProjection: made_at\n\n", ""))
    if "order_default" in nocite or "order_default" in (shapes(nofield)["Operation 2"] or {}) or not [g for g in nofield["reader_gaps"] if "Read 5" in g["what"]]:
        problems.append(f"IR record type: a read whose page does not cite Read 5 got an order, or one with no creation instant got no gap: {nocite} {nofield['reader_gaps']}")


IR_READ_ANSWERS = """# Gift

## Structure

### Identity model

```
Identity 1: The atom MUST identify a gift by the gift id.
Identity 2: The host MUST allocate a gift id at the atom's seam.
```

### Operations

```
open(owner_ref)
  answers gift_id

show(gift_id)
  answers gift | not-known

read()
  answers gifts

page()
  answers gift_ids
```

Term query: what a read asks for.

Term matching gift: a gift the query matches.

Term listing key: a gift's creation instant paired with its gift id.

Term page size: 100 gifts.

```
Operation 1: [Open] MUST answer the gift id.
Operation 2: [Show] MUST answer the gift's gift id, owner reference AND status.
Operation 3: [Show] MUST answer a gift's stored fields.
Operation 4: [Read] MUST answer EVERY gift the query matches.
Operation 5: [Read] MUST answer an empty sequence for a well-formed query matching nothing.
Operation 6: IF the query is blank THEN [Read] MUST answer no gift.
Operation 7: [Page] MUST answer the matching gifts with the earliest listing keys, up to the page size.
Operation 8: [Show] MUST NOT write.
Operation 9: [Read] MUST NOT write.
```

## Terms

#### Gift Id

Names the gift.

Kind:       Field
Field of:   the gift record
Projection: gift_id

#### Owner Reference

Whose the gift is.

Kind:       Field
Field of:   the gift record
Projection: owner_ref

#### Status

The gift's state.

Kind:       Field
Field of:   the gift record
Projection: status

## Status

`todo` — see the Ledger.
"""


def check_ir_read_answers(problems: list[str]) -> None:
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    import ir

    def read(text: str):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "library" / "atoms").mkdir(parents=True)
            _w(root / "library" / "execution-contract.md").write_text(IR_READER_CONTRACT, encoding="utf-8")
            _w(root / "library" / "atoms" / "gift.md").write_text(text, encoding="utf-8")
            return ir.parse(root / "library" / "atoms" / "gift.md", root)

    def shapes(doc):
        return {r["label"]: r.get("answer_shape") for r in doc["rules"] if r["label"] in tuple(f"Operation {n}" for n in range(1, 8))}

    doc = read(IR_READ_ANSWERS)
    got = shapes(doc)
    g = lambda n: got.get(f"Operation {n}") or {}
    want = {
        "an answer that is an arm in another spelling is no shape and no gap": got.get("Operation 1") is None and not any(x["rule"] == "Operation 1" for x in doc["reader_gaps"]),
        "the fields of a record, joined by commas and AND": g(2).get("shape") == "fields" and g(2).get("thing") == "gift" and g(2).get("fields") == ["gift_id", "owner_ref", "status"],
        "`a gift's stored fields`": g(3).get("shape") == "record" and g(3).get("arm") == "gift" and g(3).get("fields") == ["gift_id", "owner_ref", "status"],
        "every record a Term of the page selects": g(4) .get("shape") == "matching" and g(4).get("thing") == "gift" and g(4).get("by") == "query",
        "an empty sequence for a well-formed query matching nothing": g(5).get("shape") == "empty" and g(5).get("query") == "query",
        "no record": g(6).get("shape") == "none" and g(6).get("thing") == "gift",
        "a page of the matching records by the listing key, up to the page size": g(7).get("shape") == "page" and g(7).get("matching") == "matching gift"
        and g(7).get("order") == "listing key" and g(7).get("limit") == "page size",
        "no gap": not [g for g in doc["reader_gaps"] if g["kind"] != "no-input-type"],
    }
    for what, held in want.items():
        if not held:
            problems.append(f"IR read answers: {what} read wrong: {got} {doc['reader_gaps']}")
    twins = {
        "a record the page names no type for": (IR_READ_ANSWERS.replace("Operation 2: [Show] MUST answer the gift's", "Operation 2: [Show] MUST answer the present's"), "Operation 2"),
        "a field of another record": (IR_READ_ANSWERS.replace("Field of:   the gift record\nProjection: status", "Field of:   the lamp record\nProjection: status"), "Operation 2"),
        "a query the page declares no Term for": (IR_READ_ANSWERS.replace("Term query: what a read asks for.\n\n", ""), "Operation 5"),
        "a filter the page declares no Term for": (IR_READ_ANSWERS.replace("EVERY gift the query matches", "EVERY gift the filter matches"), "Operation 4"),
        "a page with no listing key Term": (IR_READ_ANSWERS.replace("Term listing key: a gift's creation instant paired with its gift id.\n\n", ""), "Operation 7"),
        "no gift of a type the page does not name": (IR_READ_ANSWERS.replace("MUST answer no gift", "MUST answer no present"), "Operation 6"),
    }
    for what, (text, rule) in twins.items():
        twin = read(text)
        if shapes(twin)[rule] is not None or not any(x["rule"] == rule for x in twin["reader_gaps"]):
            problems.append(f"IR read answers: {what} gave {shapes(twin)[rule]} and gaps {twin['reader_gaps']}, not a gap on {rule}")


IR_GUARDS = """# Tag

## Structure

### Identity model

```
Identity 1: The atom MUST identify a tag by the tag id.
Identity 2: The host MUST allocate a tag id at the atom's seam.
```

### Operations

```
retire(tag_id, retired_by)
  answers ok
  refuses invalid-request | not-live | stale | storage-failure | verdict-held
```

Term stale: a tag whose live instant the clock reading has passed.

Term verdict: held | failed — what the outside gives a retiring call for a tag.

```
Operation 1: IF retired by EQUALS blank THEN [Retire] MUST answer invalid-request.
Operation 2: IF the tag is not live THEN [Retire] MUST answer not-live.
Operation 3: IF the database refuses the write THEN [Retire] MUST answer storage-failure.
Operation 4: IF a tag EXISTS for the tag id AND retired by EQUALS blank THEN [Retire] MUST answer invalid-request.
Operation 5: IF the tag is stale THEN [Retire] MUST answer stale.
Operation 6: IF verdict EQUALS held THEN [Retire] MUST answer verdict-held.
Operation 7: IF retired by EQUALS blank THEN [Retire] MUST answer ok.
```

## Terms

#### Tag Id

Names the tag.

Kind:       Field
Field of:   the tag record
Projection: tag_id

#### Retired By

Who retired it.

Kind:       Field
Field of:   the tag record
Projection: retired_by

#### Status

The tag's state.

Kind:       Field
Field of:   the tag record
Projection: status

#### Live

Kind:       Member
Member of:  the tag status
Role:       Outcome

## Status

`todo` \u2014 see the Ledger.
"""


IR_ADMITTED = """# Tag

## Structure

### Identity model

```
Identity 1: The atom MUST identify a tag by the tag id.
Identity 2: The host MUST allocate a tag id at the atom's seam.
```

### Operations

```
retire(tag_id)
  answers ok
  refuses not-known

purge(tag_id)
  answers ok
  refuses not-known
```

Term admitted retire: a [Retire] call the action admits (Execution Contract Read 4).

Term admitted purge: a [Purge] call whose tag id names a tag that is retired.

Term admitted rotate: a [Purge] call the action admits.

```
Operation 1: An admitted retire MUST stand the tag in retired.
Operation 2: An admitted purge MUST answer ok.
Operation 3: An admitted rotate MUST answer ok.
Operation 4: An admitted gone MUST answer ok.
Operation 5: [Retire] MUST answer ok.
```

## Terms

#### Tag Id

Names the tag.

Kind:       Field
Field of:   the tag record
Projection: tag_id

## Status

`todo` \u2014 see the Ledger.
"""


def check_ir_admitted(problems: list[str]) -> None:
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    import ir

    def read(text: str):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "library" / "atoms").mkdir(parents=True)
            _w(root / "library" / "execution-contract.md").write_text(IR_READER_CONTRACT, encoding="utf-8")
            _w(root / "library" / "atoms" / "tag.md").write_text(text, encoding="utf-8")
            return ir.parse(root / "library" / "atoms" / "tag.md", root)

    got = {r["label"]: r.get("actions", []) for r in read(IR_ADMITTED)["rules"]}
    want = {
        "an admitted call the action admits is the call of its action": got.get("Operation 1") == ["retire"],
        "a call narrowed by a clause names no action": got.get("Operation 2", []) == [],
        "a Term whose bracket is another action than its name names none": got.get("Operation 3", []) == [],
        "an admitted word with no Term names none": got.get("Operation 4", []) == [],
        "a bracketed action is still read": got.get("Operation 5") == ["retire"],
    }
    for what, held in want.items():
        if not held:
            problems.append(f"IR admitted action: {what} read wrong: {got}")


IR_ACTION_SET = """# Tag

## Structure

### Identity model

```
Identity 1: The atom MUST identify a tag by the tag id.
Identity 2: The host MUST allocate a tag id at the atom's seam.
```

### Operations

```
mint(note)
  answers ok
  refuses invalid-request

retire(tag_id)
  answers ok
  refuses not-known

purge(tag_id)
  answers ok
  refuses not-known
```

Term writing action: [Retire] | [Purge].

Term addressed action: any action carrying a tag id \u2014 every action but [Mint].

Term kept action: every action but [Retire].

Term lost action: every action but [Vanish].

Term odd action: any action carrying a colour.

Term mixed action: [Retire] | a purge that a rule refused.

```
Operation 1: A writing action MUST answer ok.
Operation 2: An addressed action MUST answer not-known ONLY IF the tag id names no tag.
Operation 3: A kept action MUST answer ok.
Operation 4: A lost action MUST answer ok.
Operation 5: An odd action MUST answer ok.
Operation 6: A mixed action MUST answer ok.
Operation 7: A writing word MUST answer ok.
```

## Terms

#### Tag Id

Names the tag.

Kind:       Field
Field of:   the tag record
Projection: tag_id

## Status

`todo` \u2014 see the Ledger.
"""


def check_ir_action_set(problems: list[str]) -> None:
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    import ir

    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "library" / "atoms").mkdir(parents=True)
        _w(root / "library" / "execution-contract.md").write_text(IR_READER_CONTRACT, encoding="utf-8")
        _w(root / "library" / "atoms" / "tag.md").write_text(IR_ACTION_SET, encoding="utf-8")
        doc = ir.parse(root / "library" / "atoms" / "tag.md", root)
    got = {r["label"]: r.get("actions", []) for r in doc["rules"]}
    gaps = {g["rule"] for g in doc["reader_gaps"] if g["what"].startswith("no action read")}
    want = {
        "a bar list names the actions it lists": got.get("Operation 1") == ["retire", "purge"],
        "`any action carrying <an input>` names the signatures that take it": got.get("Operation 2") == ["retire", "purge"],
        "`every action but <a list>` names the other signatures": got.get("Operation 3") == ["mint", "purge"],
        "a complement of an action no signature has names none, and is a reader gap": got.get("Operation 4", []) == [] and "Operation 4" in gaps,
        "an input no signature takes names none, and is a reader gap": got.get("Operation 5", []) == [] and "Operation 5" in gaps,
        "a bar list with other words is no list: none named, no gap": got.get("Operation 6", []) == [] and "Operation 6" not in gaps,
        "a word with no Term names none, no gap": got.get("Operation 7", []) == [] and "Operation 7" not in gaps,
    }
    for what, held in want.items():
        if not held:
            problems.append(f"IR action set: {what} read wrong: {got} {sorted(gaps)}")


def check_ir_guards(problems: list[str]) -> None:
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    import ir

    def read(text: str):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "library" / "atoms").mkdir(parents=True)
            _w(root / "library" / "execution-contract.md").write_text(IR_READER_CONTRACT, encoding="utf-8")
            _w(root / "library" / "atoms" / "tag.md").write_text(text, encoding="utf-8")
            return ir.parse(root / "library" / "atoms" / "tag.md", root)

    doc = read(IR_GUARDS)
    got = {g["rule"]: g for g in doc.get("guards", [])}
    reads = lambda n: [t["reads"] for t in got.get(f"Operation {n}", {}).get("tests", [])]
    want = {
        "a call's input that is blank": reads(1) == ["input"] and got["Operation 1"]["tests"][0].get("input") == "retired_by" and got["Operation 1"]["tests"][0].get("test") == "blank",
        "the record standing in a Member entry's value, negated": reads(2) == ["record_state"] and got["Operation 2"]["tests"][0].get("value") == "live" and got["Operation 2"]["tests"][0].get("negated") is True,
        "the database's refusal of the write": reads(3) == ["database_refusal"],
        "the record by its id, then an input": reads(4) == ["record_by_id", "input"] and got["Operation 4"]["tests"][0].get("present") is True,
        "a Term's sentence is prose and the guard is not whole": reads(5) == ["prose"] and got["Operation 5"]["whole"] is False,
        "a value the outside supplies, from a Term that lists values": reads(6) == ["seam_value"] and got["Operation 6"]["tests"][0].get("value") == "held",
        "an answer that is no refusal is a guard but no refusal": "Operation 7" in got and got["Operation 7"]["refusal"] is False,
        "refusals carried whole: every test is read": [n for n, g in got.items() if g["refusal"] and g["whole"]] == ["Operation 1", "Operation 2", "Operation 3", "Operation 4", "Operation 6"],
    }
    for what, held in want.items():
        if not held:
            problems.append(f"IR guards: {what} read wrong: {got}")
    twin = read(IR_GUARDS.replace("IF retired by EQUALS blank THEN [Retire] MUST answer invalid-request.\nOperation 2", "IF the maker EQUALS blank THEN [Retire] MUST answer invalid-request.\nOperation 2"))
    if {g["rule"]: g for g in twin["guards"]}["Operation 1"]["whole"] is not False:
        problems.append("IR guards: a test on a word that is no Field entry of an input read whole")


def check_ir_corpus(root: Path, problems: list[str]) -> tuple[int, int]:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "grace"))
    import ir
    if ir.specs(root) != sorted(load_patterns(root)):
        problems.append("IR: ir.specs and lint.py's load_patterns disagree on the spec set")
    docs, findings = ir.build(root)
    got = {(f[0], f[2], f[3]) for f in findings + ir.prove(root, docs)}
    for f in sorted(got - IR_FIRING):
        problems.append(f"IR: a new finding on the corpus, {f}")
    for f in sorted(IR_FIRING - got):
        problems.append(f"IR: the pinned finding {f} no longer fires — cured, so unpin it")
    for d in docs:   # a gap says what the reader did, never what the page lacks (unit `tooling: every page finding of the trials, read on the page`)
        for g in d["reader_gaps"]:
            if "reader" not in g["what"]:
                problems.append(f"IR: the gap on {d['name']} {g['rule']} states something about the page, not what the reader did: {g['what']!r}")
    return len(docs), sum(len(x["rules"]) for x in docs)


def main(argv: list[str]) -> int:
    root = Path(argv[1]).resolve() if len(argv) > 1 else Path(__file__).resolve().parents[2]
    patterns = load_patterns(root)

    failures: list[str] = []
    for code, fn, silent, firing, exact in (
        ("P-atomic-audit", check_atomicity_over_audit, P_SILENT, P_FIRING, True),
        # `exact` since 2026-08-27, when the class closed and Q was promoted to
        # gating: with an empty pin set, exactness is what makes the emptiness an
        # assertion — any firing is reported as an unpinned pattern rather than
        # quietly joining a backlog. The regression coverage lives in
        # check_q_synthetic(), which needs no corpus positive to exist.
        ("Q-rebuild-bound", check_rebuild_bound, Q_SILENT, Q_FIRING_AT_LEAST, True),
    ):
        got = stems(fn(patterns))
        for s in sorted(silent):
            if s in got:
                failures.append(
                    f"{code}: fired on {s}, which is the exemplar this check's own "
                    f"message points authors at — the check has lost precision"
                )
        missing = sorted(firing - got)
        if missing:
            failures.append(
                f"{code}: did not fire on {', '.join(missing)} — either the check "
                f"was loosened past usefulness, or the finding closed and this "
                f"file was not updated"
            )
        if exact:
            extra = sorted(got - firing)
            if extra:
                failures.append(
                    f"{code}: fired on unpinned pattern(s) {', '.join(extra)} — "
                    f"a genuinely new instance (route it, then pin it here) or a "
                    f"false positive (tighten the check)"
                )
        print(f"{code}: {len(got)} pattern(s) firing — {', '.join(sorted(got)) or 'none'}")
        if code == "Q-rebuild-bound":
            problems = check_not_firing_at(patterns, fn(patterns),
                                           Q_NEGATED_SITES, code)
            check_q_synthetic(problems)
            failures.extend(problems)
            if not problems:
                for stem, marker in Q_NEGATED_SITES:
                    print(f"{code}: polarity site silent — {stem} / {marker!r} \u2713")
                print(f"{code}: synthetic fixtures hold "
                      f"(unbounded rebuild fires, bounded one silent) \u2713")
        if code == "P-atomic-audit":
            problems = check_motivating_sites(patterns, fn(patterns))
            check_synthetic(problems)
            failures.extend(problems)
            if not problems:
                print(f"{code}: synthetic regression fixtures hold "
                      f"(hedge-word decoy fires, real acknowledgement silent) ✓")
            if not problems:
                for stem, marker in P_MOTIVATING_SITES:
                    print(f"{code}: motivating site pinned — {stem} / {marker!r} ✓")

    st_problems: list[str] = []
    check_v_synthetic(st_problems)
    check_w_synthetic(st_problems)
    print("V-signature-alternation: 5 synthetic fixtures hold (an unseparated "
          "alternation fires; separated, inline, nested and multi-line-nested "
          "blocks silent) \u2713")
    print("W-step-reference: 4 synthetic fixtures hold (both dangling forms "
          "fire; resolving references and foreign actions silent) \u2713")
    failures.extend(st_problems)

    accept_problems: list[str] = []
    check_acceptance_synthetic(accept_problems)
    failures.extend(accept_problems)
    if not accept_problems:
        print("Y-acceptance-surface: 6 synthetic fixtures hold (a section with a "
              "check and a decline naming an owner silent; silence, an empty "
              "section and an ownerless decline fire; an unmigrated spec exempt) \u2713")

    orphan_problems: list[str] = []
    check_orphan_synthetic(orphan_problems)
    failures.extend(orphan_problems)
    if not orphan_problems:
        print("M-orphan-forthcoming / E-count-drift: 8 synthetic fixtures hold (an unlisted "
              "forthcoming fires, and so does one only roadmap.hist.md lists; a listed one, a "
              "linked one, an unmigrated spec, a single-word fragment and a pattern that exists "
              "stay silent; a count claim fires in readme.md and not in roadmap.md) \u2713")

    window_problems: list[str] = []
    check_stale_forthcoming_window(window_problems)
    failures.extend(window_problems)
    if not window_problems:
        print("D-stale-forthcoming: 3 synthetic fixtures hold (a marker after "
              "its link and one a few words on fire; the next list item's "
              "marker stays silent) \u2713")

    doubled_problems: list[str] = []
    check_doubled_section_synthetic(doubled_problems)
    failures.extend(doubled_problems)
    if not doubled_problems:
        print("M-section-doubled: 5 synthetic fixtures hold (a doubled `##` "
              "and a doubled `###` fire; distinct headings and one name at two "
              "levels stay silent) \u2713")

    census_problems: list[str] = []
    check_census_synthetic(census_problems)
    failures.extend(census_problems)
    if not census_problems:
        print("W-stale-census: 6 synthetic fixtures hold (an unlisted family at "
              "three fires; the same family at two, a standard family at three, "
              "a promoted family at three and a correct listing silent; a stale "
              "listed count fires; the grammar's old family line is no authority) \u2713")

    heading_problems: list[str] = []
    check_heading_synthetic(heading_problems)
    failures.extend(heading_problems)
    if not heading_problems:
        print("H-heading: 9 synthetic fixtures hold (a conforming atom and one with its "
              "Decisions folded silent; a loose "
              "family, a wrong parent, a wrong order, an unplaced heading first, a "
              "missing required heading, a retired name and a plural variant fire) \u2713")

    tomb_problems: list[str] = []
    check_tombstone_form_synthetic(tomb_problems)
    failures.extend(tomb_problems)
    if not tomb_problems:
        print("D-tombstone-form: 5 synthetic fixtures hold (a tombstone written first keeps "
              "its block live; the retired shape, a missing period, a missing close and "
              "a missing label fire) \u2713")

    place_problems: list[str] = []
    n_place = check_tombstone_places_synthetic(place_problems)
    failures.extend(place_problems)
    if not place_problems:
        print(f"Tombstone places: {n_place} synthetic fixtures hold (a tombstone on the page and one in the "
              "history file's Deleted rules each reserve their label: a citation resolves, a reuse, a line "
              "out of form and a label tombstoned twice fire, another section reserves nothing; "
              "F-invariant-ref, the range families and the IR read the history file too, and the IR names "
              "the owner the tombstone names) \u2713")

    renumber_problems: list[str] = []
    n_renumber = check_renumber_synthetic(renumber_problems)
    failures.extend(renumber_problems)
    if not renumber_problems:
        print(f"F-renumber: {n_renumber} synthetic repositories hold (a migration that tombstones what it "
              "removes silent; one that drops an invariant and moves another into its number fires "
              "twice, and again after a rename; a working-tree edit declaring a tombstoned number fires; "
              "the same two with the tombstones in the history file) \u2713")

    constituent_problems: list[str] = []
    n_const = check_constituents_synthetic(constituent_problems)
    failures.extend(constituent_problems)
    if not constituent_problems:
        print(f"F-constituents: {n_const} synthetic fixtures hold (three agreeing homes and a lone list "
              "silent; an extra list item, a declaration naming more, and a serve rule naming more "
              "fire) \u2713")

    drift_problems: list[str] = []
    n_drift = check_provenance_drift_synthetic(drift_problems)
    failures.extend(drift_problems)
    if not drift_problems:
        print(f"R-provenance-drift: {n_drift} synthetic pages hold (the status-word rewrite and a "
              "restored gate entry git held silent; a moved date, another gate change and an "
              "invented entry fire) \u2713")

    title_problems: list[str] = []
    n_title = check_section_titles_synthetic(title_problems)
    failures.extend(title_problems)
    if not title_problems:
        print(f"X-section-title: {n_title} synthetic fixtures hold (a named file's heading, an own "
              "page's heading, a long heading's opening and a heading of the named file's history "
              "silent; a title no file carries fires) \u2713")

    contract_problems: list[str] = []
    n_contract = check_contract_labels_synthetic(contract_problems)
    failures.extend(contract_problems)
    if not contract_problems:
        print(f"X-contract-label: {n_contract} synthetic fixtures hold (a carried contract label "
              "silent, a missing one fires, a code span ignored, a label the history file's "
              "Deleted rules reserve silent and a Deleted: line outside it reserving nothing) \u2713")

    view_problems: list[str] = []
    n_view = check_generated_views_synthetic(view_problems)
    failures.extend(view_problems)
    if not view_problems:
        print(f"F-stripped-link / F-composes-list / taxonomy reader: {n_view} synthetic fixtures hold "
              "(a stripped link fires, a link and a code span silent; a Composes section with no "
              "list fires; list items read once each, a Term line not; invariants read from rule "
              "labels, a tombstone not) \u2713")

    span_problems: list[str] = []
    n_span = check_code_span_synthetic(span_problems)
    failures.extend(span_problems)
    if not span_problems:
        print(f"D-code-span: {n_span} synthetic fixtures hold (a bare name, a code spelling, a file "
              "name, a Projection line and the Ledger silent; a Term name, a value-set member, a "
              "signature arm and an input in backticks fire; the grammar's category set, reserved "
              "tokens and standard families read bare) \u2713")

    bracket_problems: list[str] = []
    n_bracket = check_bracket_synthetic(bracket_problems)
    failures.extend(bracket_problems)
    if not bracket_problems:
        print(f"F-bracket: {n_bracket} synthetic fixtures hold (a linked marker and a bare "
              "specification name silent; a link in a rule, in a condition and under a WHEN, "
              "a marker with no link line and a stripped link fire) \u2713")

    fence_problems: list[str] = []
    n_fence = check_fence_form_synthetic(fence_problems)
    failures.extend(fence_problems)
    if not fence_problems:
        print(f"D-fence-form / F-fence-first: {n_fence} synthetic fixtures hold (a bare fence of "
              "rules, a Ledger block, another language's code and a quoted exemplar silent; a "
              "fence marked `text` and a rule under a first line that opens nothing fire) \u2713")

    sig_problems: list[str] = []
    n_sig = check_signature_form_synthetic(sig_problems)
    failures.extend(sig_problems)
    if not sig_problems:
        print(f"D-signature-form: {n_sig} synthetic fixtures hold (the form, an example "
              "call and a name ending in rejected silent, and a value sets line naming no signed action; the arrow, a `?`, a braced record, the `rejected(…)` wrapper, "
              "a nested arm, two codes with no bar, a missing answers line, a missing blank "
              "line, a split header and a value sets line restating a signature fire) \u2713")

    cond_problems: list[str] = []
    n_cond = check_condition_form_synthetic(cond_problems)
    failures.extend(cond_problems)
    if not cond_problems:
        print(f"D-condition-form: {n_cond} synthetic fixtures hold (a thing's absence and "
              "presence, a missing value, a differing value, membership, a quoted retired form, "
              "a value set, a write with *stand*, a state tested as a value and DOES NOT EXCEED silent; NOT EXISTS on a value and on a thing, `is blank`, *stands in* and NOT EXCEEDS in a condition, EXISTS in a set, an "
              "input tested with EXISTS, = and != in a condition, = in a write and != in a "
              "declaration fire) \u2713")

    atomicity_problems: list[str] = []
    n_atom = check_name_atomicity_synthetic(atomicity_problems)
    failures.extend(atomicity_problems)
    if not atomicity_problems:
        print(f"name atomicity in check.py: {n_atom} synthetic fixtures hold (a declared name is no "
              "watch word and counts as one token; a bare watch word still fires) \u2713")

    wire_problems: list[str] = []
    n_wire = check_wire_spelling_synthetic(wire_problems)
    failures.extend(wire_problems)
    if not wire_problems:
        print(f"D-wire-spelling: {n_wire} synthetic fixtures hold (an English name in a signature, a record shape and a braced shape inline "
              "fire; the wire spelling in each, a Ledger row and a rule block "
              "stay silent) \u2713")

    borrowed_problems: list[str] = []
    n_borrowed = check_borrowed_names_synthetic(borrowed_problems)
    failures.extend(borrowed_problems)
    if not borrowed_problems:
        print(f"borrowed names in check.py: {n_borrowed} synthetic fixtures hold (a constituent's "
              "name and a cited name are no watch words; the same words undeclared, and a bare watch "
              "word, still fire) \u2713")

    operand_problems: list[str] = []
    n_operand = check_operand_type_synthetic(operand_problems)
    failures.extend(operand_problems)
    if not operand_problems:
        print(f"operand type in check.py: {n_operand} synthetic fixtures hold (EXCEEDS between instants "
              "and a lower-case precedes fire; EXCEEDS between durations, PRECEDES and DOES NOT PRECEDE "
              "stay silent) \u2713")

    heading_problems: list[str] = []
    n_heading = check_entry_heading_declares_synthetic(heading_problems)
    failures.extend(heading_problems)
    if not heading_problems:
        print(f"term entry heading declares: {n_heading} synthetic fixtures hold (a name a heading "
              "declares is no second obligation; a real one still fires) \u2713")

    token_problems: list[str] = []
    n_token = check_code_token_synthetic(token_problems)
    failures.extend(token_problems)
    if not token_problems:
        print(f"D-code-token: {n_token} synthetic fixtures hold (an identifier with a space fires; "
              "the whole identifier, an expression, a quoted form and a label citation stay silent) \u2713")

    two_ob_problems: list[str] = []
    n_two = check_two_obligations_synthetic(two_ob_problems)
    failures.extend(two_ob_problems)
    if not two_ob_problems:
        print(f"W-two-obligations: {n_two} synthetic fixtures hold (a second record verb after "
              "'and' fires; a declared name whose first word is a verb does not) \u2713")

    exc_problems: list[str] = []
    n_exc = check_unstated_exception_synthetic(exc_problems)
    failures.extend(exc_problems)
    if not exc_problems:
        print(f"W-unstated-exception: {n_exc} synthetic fixtures hold (one verb over one object head, a bare "
              "write and a nominalization under a light verb fire, both polarities; the cured IF form, a stated "
              "exception, two manners, two refusals, an enumeration, a gate, a timing tail, two subjects and a "
              "page outside the specifications stay silent) \u2713")

    noun_problems: list[str] = []
    n_noun = check_rule_noun_synthetic(noun_problems)
    failures.extend(noun_problems)
    if not noun_problems:
        print(f"D-rule-noun: {n_noun} synthetic fixtures hold (a rule noun used, a domain term "
              "declared and a quoted *argument* silent; a rule noun declared and *argument* in a "
              "rule and in a declaration fire) \u2713")

    inv_problems: list[str] = []
    n_inv = check_invariant_move_synthetic(inv_problems)
    failures.extend(inv_problems)
    if not inv_problems:
        print(f"R-invariant-move: {n_inv} synthetic fixtures hold (a forbidden move, where a record "
              "stands and an action's move silent; a status owing a move and a lapsed record owing "
              "a move inside the Invariant family fire) ✓")

    after_problems: list[str] = []
    n_after = check_bare_after_synthetic(after_problems)
    failures.extend(after_problems)
    if not after_problems:
        print(f"B-after: {n_after} synthetic fixtures hold (no sugar since GRACE-lang v0.79: `MUST run ONLY "
              "AFTER` and `MAY run ONLY AFTER`, a lower-case after in a phrase and an AFTER in a condition "
              "silent; `MUST run AFTER`, `MAY run AFTER`, AFTER under MUST NOT and a bare AFTER beside a full "
              "one fire) \u2713")

    sym_problems: list[str] = []
    n_sym = check_rule_symbol_synthetic(sym_problems)
    failures.extend(sym_problems)
    if not sym_problems:
        print(f"D-rule-symbol: {n_sym} synthetic fixtures hold (a section, a record and a code-span "
              "template silent; a section sign, an arrow, a brace, a bar, an angle bracket, an en "
              "dash and a slash fire) \u2713")

    arith_problems: list[str] = []
    n_arith = check_inline_arithmetic_synthetic(arith_problems)
    failures.extend(arith_problems)
    if not arith_problems:
        print(f"arithmetic in a rule: {n_arith} synthetic fixtures hold (a named term, in a "
              "condition too, a citation and an outcome's hyphen silent; a difference, a product, a "
              "product written \u00d7 and a condition inside one pair, arithmetic and an asterisk "
              "outside a pair, a nested pair, a function, a second operator, a quotient, a negative "
              "literal, another symbol, an operator with no spaces and a clock fire) \u2713")

    decl_arith_problems: list[str] = []
    n_decl_arith = check_declared_arithmetic_synthetic(decl_arith_problems)
    failures.extend(decl_arith_problems)
    if not decl_arith_problems:
        print(f"declared arithmetic: {n_decl_arith} synthetic fixtures hold (one operator, nested "
              "pairs, a function, a division and its rounding, a product in prose, a comparison, a "
              "product written \u00d7, a template and a codepoint silent; an operator outside a pair, "
              "two in one pair, a function's bare operator, a division naming no rounding, a "
              "negative literal, another symbol, one operand and two in a prose pair fire) \u2713")

    ge_problems: list[str] = []
    n_ge = check_ge_form_synthetic(ge_problems)
    failures.extend(ge_problems)
    if not ge_problems:
        print(f"W-ge-disjunction: {n_ge} synthetic fixtures hold (DOES NOT EXCEED and a "
              "two-proposition OR silent; the two-arm disjunction fires, gating) \u2713")

    noun_read_problems: list[str] = []
    n_nr = check_nouns_synthetic(noun_read_problems)
    failures.extend(noun_read_problems)
    if n_nr is None:
        print("nouns.py: skipped — nltk and its tagger model are not installed (advisory tool)")
    elif not noun_read_problems:
        print(f"nouns.py: {n_nr} synthetic fixtures hold (the spec's own noun, a rule noun and a "
              "constituent's noun resolve; an undeclared noun does not; two names beside owners in a "
              "cited list and a value set's own name are declared; a rule noun matches its plural, not its stem;"
              " a name running through a preposition or a tagger's verb reads whole) \u2713")

    range_problems: list[str] = []
    n_range = check_range_form_synthetic(range_problems)
    failures.extend(range_problems)
    if not range_problems:
        print(f"F-range-form: {n_range} synthetic fixtures hold (the form, a quoted retired "
              "form, a phrase from no family and a move silent; the dash, the repeated and "
              "plural family, *to*, a backward, a one-label and a reshaped range fire; "
              "check.py resolves the last label; cites.py covers minors and stops at the end) \u2713")

    notation_problems: list[str] = []
    n_notation = check_notation_synthetic(notation_problems)
    failures.extend(notation_problems)
    if not notation_problems:
        print(f"N-retired-sign, X-page-citation, V-views-current: {n_notation} synthetic fixtures hold "
              "(a live sign, a sign under an undated section, a sign outside the grammar history's "
              "Changes and an unmarked tool line fire; a span, a Decisions entry, a dated entry and its "
              "continuing heading, an entry in the grammar history's Changes and a marked tool line "
              "stay silent; a missing heading fires where a heading and an entry resolve; the current "
              "views pass and a stale one fires) \u2713")

    decl_problems: list[str] = []
    check_decl_form_synthetic(decl_problems)
    failures.extend(decl_problems)
    if not decl_problems:
        print("D-decl-form: 8 synthetic fixtures hold (the form and a bullet heading over it silent; "
              "the retired separator, a backticked name, a missing space, a missing period and "
              "the bold-bullet declaration, backticked or not, fire) \u2713")

    caps_problems: list[str] = []
    check_caps_synthetic(caps_problems)
    failures.extend(caps_problems)
    if not caps_problems:
        print("R-caps: 6 synthetic fixtures hold (a watched form, an "
              "inflection and a provisional form gate; a capitalized proper noun is "
              "sorted apart, both gating; reserved tokens and a quoted form stay silent) \u2713")

    r_problems: list[str] = []
    check_r_synthetic(r_problems)
    failures.extend(r_problems)
    if not r_problems:
        print(f"R-ledger: {len(R_FIXTURES)} synthetic fixtures hold "
              f"(four clean pages silent, nineteen malformed pages fire their code (a done page with an open refining line or a `NOTE: open` fires R-ledger-done-open)) \u2713")

    hist_problems: list[str] = []
    check_history_file_synthetic(hist_problems)
    failures.extend(hist_problems)
    if not hist_problems:
        print("History file: 2 synthetic fixtures hold (a `.hist.md` beside an atom and beside "
              "a composition is no pattern) \u2713")

    model_problems: list[str] = []
    n_model = check_models_folder_synthetic(model_problems)
    failures.extend(model_problems)
    if not model_problems:
        print(f"Models folder: {n_model} synthetic fixtures hold (a model and its twin in atoms/models/ "
              "or compositions/models/ stay silent; a missing model, a missing twin, a model in the "
              "other folder, a wrong or missing module name, a stray directory and a model file "
              "beside the patterns each fire) \u2713")

    id_problems: list[str] = []
    n_id = check_pattern_ids_synthetic(id_problems)
    failures.extend(id_problems)
    if not id_problems:
        print(f"G-id: {n_id} synthetic fixtures hold (a clean root, an index page and a history file stay "
              "silent; a missing id, a shared id, an unlisted id, an id under another file and a retired "
              "id on a live file each fire) \u2713")

    page_problems: list[str] = []
    n_page = check_pattern_not_page_synthetic(page_problems)
    failures.extend(page_problems)
    if not page_problems:
        print(f"Y-pattern-not-page: {n_page} synthetic fixtures hold (a pattern, a rule and this pattern said to be a "
              "page each fire; GitHub Pages, a page size, a screen in an example, the Ledger, Decisions, "
              "a dated open note and a history file stay silent) \u2713")

    order_problems: list[str] = []
    n_order = check_part_order_synthetic(order_problems)
    failures.extend(order_problems)
    if not order_problems:
        print(f"P-part-order: {n_order} synthetic fixtures hold (a sentence opening with its reason and a person-and-date "
              "parenthesis mid-sentence each fire; the point first, a closing parenthesis and a rule in a fence stay silent) \u2713")

    std_problems: list[str] = []
    n_std = check_standard_sentences_synthetic(std_problems)
    failures.extend(std_problems)
    if not std_problems:
        print(f"Y-key-sentence / Y-owner-key-sentence / Y-link-sentence / Y-range-sentence / Y-record-type: {n_std} synthetic "
              "fixtures hold (each standard sentence and a field of a declared Type silent; a qualified key, an owner said "
              "with `in one`, a link with EXACTLY ONE, a range with `stand as` and `Field of` naming the pattern each fire "
              "its own code once) \u2713")

    row_problems: list[str] = []
    n_row = check_case_rows_synthetic(row_problems)
    failures.extend(row_problems)
    if not row_problems:
        print(f"Y-case-row: {n_row} synthetic fixtures hold (a row citing a rule that stands and answering what it names and "
              "a row citing the Execution Contract stay silent; a rule the page lacks and an answer no cited rule names each "
              "fire) \u2713")

    tree_problems: list[str] = []
    n_tree = check_tree_order_synthetic(tree_problems)
    failures.extend(tree_problems)
    if not tree_problems:
        print(f"tree order: {n_tree} fixtures hold (Tenure in the section shape and in the tree order pass the gate's labels "
              "and the linter's headings, registry and acceptance; a tree out of order, a section heading left in a tree, and "
              "a non-standard family away from its heading fire) \u2713")

    req_problems: list[str] = []
    n_req = check_requirement_text_synthetic(req_problems, patterns)
    failures.extend(req_problems)
    if not req_problems:
        print(f"Z-vague / Z-escape / Z-open-ended / Z-and-or / Z-pronoun / Z-unit: {n_req} "
              "fixtures hold (each INCOSE form fires once; a declared name and value, two "
              "relatives, a named authority, a code span, a determiner, a Term's own `it`, a "
              "unit, a unit through a Term, a duration, a count, prose, a WHY and what lies "
              "below Status stay silent; the corpus exemplars stay silent) ✓")

    ir_problems: list[str] = []
    check_ir_synthetic(ir_problems)
    check_ir_reader_carries(ir_problems)
    check_ir_wiring(ir_problems)
    check_ir_id_key(ir_problems)
    check_ir_transitions(ir_problems)
    check_ir_record_type(ir_problems)
    check_ir_read_answers(ir_problems)
    check_ir_guards(ir_problems)
    check_ir_admitted(ir_problems)
    check_ir_action_set(ir_problems)
    n_specs, n_rules = check_ir_corpus(root, ir_problems)
    failures.extend(ir_problems)
    if not ir_problems:
        print(f"IR: the synthetic pair reads clean, as drafts outside the repo too, and its broken twin "
              f"fires every finding, and the reader's key, cited meaning, completed-by, a composition's wiring an id key and a transition read from a pin, the record type read from its Field entries; "
              f"the corpus parses, {n_specs} specs and {n_rules} rules, with its "
              f"{len(IR_FIRING)} pinned finding(s) \u2713")

    for f in failures:
        print(f"FAIL  {f}", file=sys.stderr)
    print(
        f"\n— {'all pinned expectations hold' if not failures else str(len(failures)) + ' pinned expectation(s) broken'}",
        file=sys.stderr,
    )
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
