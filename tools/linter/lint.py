#!/usr/bin/env python3
"""
Grace Commons spec-corpus linter — the mechanical cross-reference checker.

The spec layer has no compiler. This is a partial one: a dependency-free static
pass over the atoms/ and compositions/ markdown that catches the classes of drift
the three-pass review otherwise has to catch by eye —

  A. Dangling links        — every relative .md/.tla/.als/.cfg link resolves to
                              a real file (a renamed model leaving a spec→.tla
                              link dangling is the class this caught).
  B. Invariant-count refs   — "all N invariants from <Pattern>" matches the
                              actual count of `**Invariant N —**` headers in
                              <Pattern>. (The nine-vs-ten drift hazard.)
  C. Model-present bar      — a Status line that names a `.tla`/`.als` model has
                              that file present in its folder's models folder AND
                              a `-buggy` twin there.
  D. Stale forthcoming      — a `*(forthcoming)*` marker in a list item that also
                              links to a file which is already `done`.
  E. Count honesty          — a "NN done patterns / NN compositions" claim in
                              readme.md matches the real file counts (roadmap.md
                              prints its state from the patterns and is not read).
  F. Rests-on refs          — a "<Pattern> Invariant N" cross-reference (as used in
                              invariant *Rests on:* clauses) resolves: N <= the cited
                              pattern's real invariant count. The tractable mechanical
                              slice of the capability-provenance rule (pressure-testing.md
                              section Capability provenance); the broader "is this capability
                              actually declared by that constituent" check stays
                              fresh-reader Pass-2 work (paraphrased names defeat a regex).
                              A range, `Event Log Invariant 1 through 7`, is read to its
                              last number.
  F. Stripped link          — a link written `name(path.md)`, brackets stripped.
                              F-stripped-link.
  F. Composes list          — a composition's Composes section lists its linked
                              constituents. F-composes-list.
  F. Constituents agree     — a composition's Composes list, `Term constituents`
                              and `EXACTLY ONE … MUST serve` rules name the same
                              specifications. F-constituents.
  F. Renumber               — an invariant keeps its number and a tombstoned
                              number stays retired, against HEAD and against the
                              spec before its migration. F-renumber.
  F. Range form             — every run of labels, in every Markdown file, is
                              written `Family N through M`: no dash, no repeated or
                              plural family, no *to*, and the last number follows the
                              first in the first number's shape (GRACE-lang Hard
                              invariant 29 through 31). F-range-form.
  G. Status grammar         — every pattern has a `## Status` section whose first
                              line starts with exactly one backticked status token
                              conforming to the pinned grammar (pressure-testing.md
                              section What DONE means).
  J. Banned working noun    — "concern" (any case, any inflection) is banned
                              corpus-wide as working vocabulary (vocabulary
                              directive 2026-06-11: the unit of separation is the
                              *concept*; pre-triage items in the guided tool are
                              *candidate concepts*). The single permitted form is
                              the title-case proper noun "Separation of Concerns"
                              naming the ancestor principle (inheritance map,
                              glossary tombstone) — mention of the ancestor,
                              never working use. Scans the whole corpus, not just
                              the pattern dirs.
  K. Output-level noun      — "application(s)" is output-level vocabulary (a
                              deployed build output) and is banned in the
                              canonical layer: atoms/, compositions/, the core
                              docs, and tools/guide. The canonical layer has
                              exactly two artifact kinds — atomic concepts and
                              compositions thereof. Not scanned: execution-
                              contract.md (the output level is its domain),
                              glossary.md (the definition site). Inline code spans and the API
                              acronym's canonical expansion are scrubbed first
                              (naming an external project's literal
                              `applications/` directory, or glossing API, is
                              mention, not use).
  L. Bare C-number          — no bare composition C-number (C1–C19) survives in an
                              atom/composition live body; the name carries the
                              meaning, the C-number is a registry key (debt #14).
                              Example `credential Cn` IDs are scrubbed; root policy
                              docs that cite `Cn` as an example are out of scope.
  M. Internal sigils        — no coined finding-ID sigil (FCn, FC-Fn, MC-Cn-N,
                              Rn-Fn, Cn-N, OG-n) survives in an atom/composition
                              live body (debt #15, spec-format.md *Never mint an acronym*). High
                              precision: these shapes have no legitimate collision.
  P. Atomicity over audit   — an all-or-nothing claim ("together or not at all")
                              whose member set names an audit write, with no
                              acknowledgement in the enclosing block that an
                              appended event cannot be withdrawn. The first
                              mechanical slice that polices a *use* of a
                              constituent capability rather than a claim about
                              one (pressure-testing.md section Capability provenance,
                              widened 2026-08-27). The phrase alone is not the
                              signal — most uses of it are benign, over
                              constituent-store writes only.
  Q. Rebuild totality bound — a `*Rebuild procedure:*` that reads an event
                              payload with no stated bound on its own totality.
                              The substrate's purge cascade destroys Event Log's
                              `data` in its entirety at the retention horizon, so
                              an unbounded rebuild claims something that stops
                              being true on a schedule the composition does not
                              control. Exemplar: Audit Trail's "Bound on the
                              rebuild's totality, stated rather than assumed".
  S, T, U.                  — retired 2026-11-13: the recording-failure step,
                              the seal presentation key and the retry bit at the
                              boundary. Their trigger shapes occur nowhere in the
                              patterns; tools/linter/README.md names the pattern
                              rule that holds each property now.
  O. Term registry resolver — on any page carrying an annotation.md `## Terms`
                              registry, every `[Term]` shortcut-reference marker
                              resolves to a `[Term]: …` definition (no dangling)
                              and every definition is used (no orphan). OPT-IN:
                              pages with no Terms section are skipped, so the
                              not-yet-converted patterns stay at 0 and recall
                              grows as pages convert. The safety net for the
                              annotation.md bulk rollout. (Whitelist gloss is N.)
  Z. Requirement text       — the mechanical rules of the INCOSE Guide to
                              Writing Requirements, on rule text only (every
                              labelled rule in a normative block and every Term
                              line above Status, as tools/grace/ir.py reads them):
                              a vague term (INCOSE R7, Z-vague), an escape clause
                              (R8, Z-escape), an open-ended clause (R9,
                              Z-open-ended), and/or (R17 and R19, Z-and-or), a
                              pronoun standing for a noun (R24, Z-pronoun), and a
                              length, size, width or amount Term that names no
                              unit (R6, Z-unit).
  Y. Standard sentences     — a data claim said another way than its one
                              sentence in GRACE-lang (the section titled
                              *Standard sentences*): a key (Y-key-sentence), a
                              key within an owner (Y-owner-key-sentence), a link
                              (Y-link-sentence), a range (Y-range-sentence), and
                              a Field entry whose `Field of` names no declared
                              Type (Y-record-type). Advisory until the
                              reorganisation sweep is done; the forms are read
                              by tools/grace/ir_data.py, the IR's own reader.
  H. The tree order         — H-heading reads a pattern whose first `##` is
                              `What it is` against the tree rows of the heading
                              table (spec-format.md, *The tree order*), the one
                              shape; any other pattern is out of shape, one
                              finding.

Design notes (this tool is meant to be maintained by a small/cheap model):
  - Standard library only. No deps. Runs anywhere `python3` does.
  - High precision over high recall: a false positive costs trust, so each check
    fires only on a tight, well-understood pattern. Recall grows by adding
    checks, not by loosening existing ones.
  - One finding per line, machine-greppable. Exit 1 if any finding, 0 if clean.

Usage:  python3 tools/linter/lint.py [repo_root]
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

# --------------------------------------------------------------------------- #
# Corpus model
# --------------------------------------------------------------------------- #

PATTERN_DIRS = ("library/atoms", "library/compositions")
# the folders the site's sections live in since `library: the files match the tree` (2026-11-23):
# a check that read "the root pages" reads these too, the same pages in their new folders
SECTION_DIRS = ("library", "how", "evidence", "community", "log", "essays")


def root_pages(root: Path) -> list[Path]:
    """The pages that sat at the root before the move: the root's own and each section folder's."""
    out = sorted([*root.glob("*.md"), *root.glob("*.idd")])
    for d in SECTION_DIRS:
        out += sorted([*(root / d).glob("*.md"), *(root / d).glob("*.idd")])
    return out
# a pattern's formal models (the model, its twins, their configurations) sit in
# its folder's models folder, `atoms/models/` or `compositions/models/` (Scott,
# 2026-11-13, ruling 6), and nowhere else: a model file beside the patterns is
# M-model-misplaced
MODELS_DIR = "models"
MODEL_EXTS = (".als", ".tla", ".cfg")


def model_homes(spec_dir: Path) -> list[Path]:
    """The folders a spec's models are read from: its folder's models folder."""
    return [spec_dir / MODELS_DIR]


def find_model(spec_dir: Path, name: str) -> Path | None:
    """The model file `name` of a spec in `spec_dir`, where it sits, else None."""
    return next((h / name for h in model_homes(spec_dir) if (h / name).exists()), None)


# a section heading is `## Name`, or the HTML `<h2>` that a section folded into a
# <details> carries at the start of its line (Cart's Decisions, 2026-10-28; the
# form LINEAGE_HEADING below reads), and every check that finds a section by its
# heading takes both
H2_FOLDED = re.compile(r"^\s*<h2\b[^>]*>\s*(.*?)\s*</h2>\s*$")


def h2_name(line: str) -> str | None:
    """The name of the section a `##` heading line opens, in either form, else None."""
    if line.startswith("## "):
        return line[3:].rstrip()
    m = H2_FOLDED.match(line)
    return m.group(1) if m else None


TREE_FIRST = "What it is"


def is_tree(text: str) -> bool:
    """A pattern in the tree order: its first `##` heading outside a fence is `What it is` (spec-format.md, the section
    titled *The tree order*). Its term entries stand where each name is first used, an action's at `###`, and its
    Generation acceptance and Vocabulary at `###` under `## Proof`."""
    fence = False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        elif not fence and h2_name(line) is not None:
            return h2_name(line).strip() == TREE_FIRST
    return False


def entry_heading(tree: bool) -> str:
    """The heading a term entry takes: `####` on a pattern in the section shape, `###` or `####` in the tree order."""
    return r"#{3,4}" if tree else r"####"


INVARIANT_HEADER = re.compile(r"^\s*-?\s*\*\*Invariant\s+(\d+)\s+[—-]", re.M)
# a migrated spec states an invariant as rules labelled `Invariant N.M`, and
# some carry no bold bullet heading above them (council read 93)
INVARIANT_RULE = re.compile(r"^\s*Invariant\s+(\d+)(?:\.\d+)?[a-z]?:", re.M)


def invariant_numbers(text: str) -> set[int]:
    """The invariants a spec declares: bold bullet headings and rule labels."""
    return {int(n) for n in INVARIANT_HEADER.findall(text)} | \
        {int(n) for n in INVARIANT_RULE.findall(text)}
# markdown links to a relative path ending in .md/.tla/.als/.cfg (opt. #anchor).
# Model extensions are included so a renamed .tla/.als leaving a spec→model link
# dangling is caught — the original .md-only form missed it (debt #14 lint gap).
MD_LINK = re.compile(r"\[[^\]]+\]\((\.{1,2}/[^)]+?\.(?:md|tla|als|cfg))(#[^)]*)?\)")
# model files named in a Status / Lineage line, e.g. `provenance.als`, `kyc.tla`
MODEL_REF = re.compile(r"`([\w\-/]+\.(?:tla|als))`")
# "all ten invariants from [Name](link)" / "[Name](link)'s ten checks" etc.
NUMBER_WORDS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11,
    "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
}
# "<count> invariants from [Name](path)"  — count is a word or digit
INV_COUNT_REF = re.compile(
    r"(?:all\s+)?(\b\w+\b)\s+invariants?\s+(?:from|of)\s+"
    r"\[[^\]]+\]\((\.{1,2}/[^)]+?\.md)(?:#[^)]*)?\)",
    re.I,
)
# the pattern's display name, read from its H1 title (trailing " (Cxx)" stripped)
H1_TITLE = re.compile(r"^#\s+(.+?)\s*$", re.M)
TRAILING_PAREN = re.compile(r"\s*\([^)]*\)\s*$")


# Checks that REPORT but do not fail the build. A new check landed against an
# existing corpus starts here: it is worth reading from the day it lands, and
# turning the continuous-integration gate red before the findings it names have
# been worked is how a check gets muted rather than fixed. A code leaves this
# set when its findings reach zero — that is the moment the check starts
# defending the property instead of measuring it.
#
# P-atomic-audit and Q-rebuild-bound landed 2026-08-27 with a recorded baseline
# (methodology debt #19, in git's log/roadmap.hist.md): 3 patterns and 8 patterns respectively.
# Their propagation is debt #19 step (iii); they become gating when it closes.
# EMPTY as of 2026-08-27: both checks are gating. Q-rebuild-bound was promoted
# when the retention-horizon class closed on every known instance — including the
# two its own trigger cannot see (Preference-Aware Notification Fanout and
# Forensic Recovery's AP-F1), which is the distinction the promotion waited on.
# A check going silent measures the check's reach, not the corpus's health, so
# silence alone was never the bar; the bar was the class.
#
# P-atomic-audit was promoted to GATING on 2026-08-27, when the last of its three
# instances closed and it fired zero times corpus-wide. That is the condition
# the roadmap's record (debt #19, in git) set for promotion: a check becomes gating at the moment it stops
# measuring a backlog and starts defending a property. From here a firing means a
# NEW instance has been introduced, which is exactly the event that should stop a
# build — the class took three rounds and one protocol repair to clear, and
# re-acquiring it silently is the failure mode worth spending a red build on.
#
# S-recording-step and T-seal-key landed 2026-08-29 ADVISORY with a recorded
# baseline (23 sites across 6 patterns; 1 site) — the same discipline P and Q
# followed: a check measuring a backlog is advisory, and becomes gating at the
# moment the sweep under its rule empties it. The rules they police were frozen
# on the day the checks landed (pressure-testing.md, the six sections stated
# 2026-08-29), so the sweep's findings are attributable to a rule that already
# covered them. Promotion is the removal of the code from this set, in the same
# change as the last site's fix, with test_checks.py's pin set switched to exact.
#
# T-seal-key was promoted to GATING on 2026-08-29, the same day it landed: its
# one site (Immutable Transaction Ledger's [Verify Ledger], now Immutable Ledger's) closed under the
# sweep and it fires zero times corpus-wide. S-recording-step followed the same
# day: its baseline of 22 sites across five patterns (23 before the peer-arm
# correction) closed under the sweep — External Onboarding, Propagate Consent
# Revocation Downstream, Immutable Transaction Ledger (now Immutable Ledger), Capability-Backed
# Sharing, Actor Suspension — and it fires zero times corpus-wide.
# EMPTY as of 2026-08-29: every check is gating.
#
# U-retry-bit landed 2026-08-30 ADVISORY with a recorded baseline of 10 actions
# across 5 patterns (Capability-Backed Sharing, Chain of Custody, Customer
# Onboarding, Forensic Recovery, Immutable Transaction Ledger, now Immutable Ledger) — two of them
# patterns the second gates had already closed. Same promotion discipline: it
# becomes gating in the change that closes the last site.
#
# U-retry-bit was promoted to GATING on 2026-08-30, the same day it landed: the
# three third-gated sites closed under the sweep and the two second-gated ones
# (Capability-Backed Sharing, Customer Onboarding) in the change after, and it
# fires zero times corpus-wide.
# EMPTY as of 2026-08-30: every check is gating.
#
# S-recording-step, T-seal-key and U-retry-bit were RETIRED on 2026-11-13, not
# demoted: their trigger shapes occur nowhere in the patterns, and the rules
# they defended are Recoverable Invocation's and Audit Trail's and the Execution
# Contract's (tools/linter/README.md, *Retired checks*).
#
# The requirement-text checks (Z) landed 2026-10-29. Z-escape, Z-open-ended and
# Z-and-or fired zero times and are gating from the day they landed. Z-vague,
# Z-unit and Z-pronoun landed ADVISORY with a recorded baseline of 15 sites on 10
# patterns, 16 on 15, and 1 on Audit Trail. They are not swept: each site is a
# finding for its page's next round, and a code leaves this set in the change
# that cures its last site.
ADVISORY_CODES: frozenset[str] = frozenset({"Z-vague", "Z-unit", "Z-pronoun", "O-term-kind", "Y-pattern-not-page",
                                            # a page whose term cut has not landed (unit `method: a term entry carries no prose paragraph`)
                                            "O-term-prose-pending",
                                            # the order of a sentence's parts: advisory until it reads clean across the corpus
                                            # (unit `format: the order of a sentence's parts`, 2026-11-23)
                                            "P-part-order",
                                            # the standard sentences: advisory until the reorganisation sweep is done, then a gate
                                            # (unit `method: the forms of the tree reorganisation and the standard sentences`)
                                            "Y-key-sentence", "Y-owner-key-sentence", "Y-link-sentence", "Y-range-sentence",
                                            "Y-record-type",
                                            # a case table's rows true to the rules they cite: advisory until it reads clean across the corpus
                                            # (unit `format: the last reorganisation rules`, 2026-11-21)
                                            "Y-case-row",
                                            # a count typed by hand: advisory until the pages that fail are cured
                                            # (unit `lint: a typed count is written ~N`, part (2); docs are paused)
                                            "N-typed-count"})


@dataclass
class Finding:
    path: Path
    line: int
    code: str
    message: str


@dataclass
class Pattern:
    path: Path
    text: str
    invariant_count: int
    done: bool


def rule_contracts(root: Path) -> list[Path]:
    """The contract pages written in a pattern's form (tools/grace/layout.py RULE_CONTRACTS: Contact Layer, a contract
    since 2026-12-06), each that exists under `root`. The page checks read each as they read a pattern's page; no
    atom count, model check or catalogue counts it, since none reads a page outside atoms/ and compositions/."""
    grace = str(Path(__file__).resolve().parents[1] / "grace")
    if grace not in sys.path:
        sys.path.insert(0, grace)
    import layout
    return [root / c for c in layout.RULE_CONTRACTS if (root / c).exists()]


# a page is held to the migration's checks as check.py's gate admits it (tools/grace/check.py, the gate's paths:
# `p.suffix == ".idd" or MIGRATED.search(...)`, copied): every atom's page, since an atom drafted `new` (and Registered
# Client and Sealer) carries no `migrated` qualifier, and a `.md` page only where it declares itself migrated (unit
# `tooling: lint.py reads every atom page as the gate does`, 2026-12-26)
MIGRATED = re.compile(r"^Term qualifiers:[^\n]*\bmigrated\b", re.M)


def gated(p: "Pattern") -> bool:
    return p.path.suffix == ".idd" or bool(MIGRATED.search(p.text))


def load_patterns(root: Path) -> dict[Path, Pattern]:
    out: dict[Path, Pattern] = {}
    for d in PATTERN_DIRS:
        for md in sorted([*(root / d).rglob("*.md"), *(root / d).rglob("*.idd")]):
            name = md.name.lower()
            # readme/index are catalogs; a file whose name starts with `_` is a
            # helper (spec-format.md, Atom shape) — none are patterns.
            if name in ("readme.md", "index.md", "taxonomy.md") or name.startswith("_"):
                continue
            text = md.read_text(encoding="utf-8")
            out[md] = Pattern(
                path=md,
                text=text,
                invariant_count=len(invariant_numbers(text)),
                done=is_done(status_token_of(text)[0]),
            )
    for md in rule_contracts(root):
        text = md.read_text(encoding="utf-8")
        out[md] = Pattern(path=md, text=text, invariant_count=len(invariant_numbers(text)),
                          done=is_done(status_token_of(text)[0]))
    return out


def line_of(text: str, idx: int) -> int:
    return text.count("\n", 0, idx) + 1


def deleted_text(hist_text: str) -> str:
    """The lines of the section titled *Deleted rules* in a history file's text,
    as git shows one: until 2026-12-23 a done pattern kept its tombstones there,
    so a reference read from git before that date carries them there."""
    grace = str(Path(__file__).resolve().parents[1] / "grace")
    if grace not in sys.path:
        sys.path.insert(0, grace)
    import cites
    return "\n".join(raw for _, raw in cites.deleted_rules_of(hist_text))


# --------------------------------------------------------------------------- #
# Checks
# --------------------------------------------------------------------------- #

def check_links(root: Path, md_files: list[Path]) -> list[Finding]:
    """A. Every relative .md link resolves to an existing file."""
    findings: list[Finding] = []
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        for m in MD_LINK.finditer(text):
            target = (md.parent / m.group(1)).resolve()
            if not target.exists():
                findings.append(Finding(
                    md, line_of(text, m.start()), "A-dangling-link",
                    f"link target does not exist: {m.group(1)}",
                ))
    return findings


_PAGE_LINK = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|^\[[^\]]+\]:[ \t]*(\S+)", re.M)
_OWN_GITHUB = re.compile(r"^https://github\.com/[^/]+/grace-commons/(blob|tree)/main/([^#?]+)")


def config_excludes(root: Path) -> list[str]:
    """The paths `_config.yml` keeps out of the built site, as it lists them under
    `exclude:`; a trailing slash marks a folder."""
    try:
        text = (root / "_config.yml").read_text(encoding="utf-8")
    except OSError:
        return []
    m = re.search(r"^exclude:[ \t]*\n((?:[ \t]+- .*\n?)+)", text, re.M)
    return [ln.strip()[2:].strip() for ln in m.group(1).splitlines()] if m else []


def _is_excluded(rel: str, excl: list[str]) -> bool:
    for e in excl:
        if e.endswith("/"):
            if rel.startswith(e) or rel + "/" == e:
                return True
        elif rel == e:
            return True
    return False


def published_pages(root: Path) -> list[Path]:
    """The Markdown files the site builds into pages: a front matter, no hidden or
    underscore path, nothing `_config.yml` excludes."""
    excl = config_excludes(root)
    out = []
    for p in sorted([*root.rglob("*.md"), *root.rglob("*.idd")]):
        rel = p.relative_to(root).as_posix()
        if any(part.startswith((".", "_")) or part in ("node_modules", "build") for part in rel.split("/")):
            continue
        if _is_excluded(rel, excl):
            continue
        try:
            if p.read_text(encoding="utf-8").startswith("---"):
                out.append(p)
        except (OSError, UnicodeDecodeError):
            continue
    return out


def page_links(text: str):
    """(line, start, target) of every link and link definition outside a code fence or a code span."""
    fence = False
    for ln, line in enumerate(text.split("\n"), 1):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        masked = re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), line)
        for m in _PAGE_LINK.finditer(masked):
            g = 1 if m.group(1) else 2
            yield ln, m.start(g), line[m.start(g): m.end(g)]


def check_unserved_links(root: Path) -> list[Finding]:
    """A-unserved-link: a relative link on a published page whose target falls under a
    path `_config.yml` excludes from the site, so the link is dead for a visitor (unit
    `site: no link leads where the site does not serve`, Scott 2026-11-14: 66 such
    links on 24 pages while check A, which asks only that the file exist in the
    repository, passed). The cure is the address a reader can open, the file's page
    on GitHub. A-github-path: a link to this repository's own GitHub address whose
    path does not exist at HEAD, so the cure cannot rot unseen."""
    excl = config_excludes(root)
    out: list[Finding] = []
    for md in published_pages(root):
        text = md.read_text(encoding="utf-8")
        for ln, _, target in page_links(text):
            gh = _OWN_GITHUB.match(target)
            if gh:
                kind, path = gh.groups()
                at = root / path.rstrip("/")
                if not (at.is_dir() if kind == "tree" else at.is_file()):
                    out.append(Finding(md, ln, "A-github-path",
                        f"the GitHub address names {path}, which is not a {'folder' if kind == 'tree' else 'file'} of this repository"))
                continue
            if re.match(r"[a-z][a-z0-9+.-]*:|#|//|\{\{", target):
                continue
            path = target.split("#")[0].split("?")[0]
            if not path:
                continue
            try:
                rel = (md.parent / path).resolve().relative_to(root.resolve()).as_posix()
            except ValueError:
                continue
            if _is_excluded(rel, excl) or _is_excluded(rel + "/", excl):
                out.append(Finding(md, ln, "A-unserved-link",
                    f"link target {target} falls under a path _config.yml excludes from the site; link its page on GitHub instead"))
    return out


def check_invariant_counts(patterns: dict[Path, Pattern], md_files: list[Path]) -> list[Finding]:
    """B. 'N invariants from [Pattern](path)' matches Pattern's real count."""
    findings: list[Finding] = []
    by_resolved = {p.path.resolve(): p for p in patterns.values()}
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        for m in INV_COUNT_REF.finditer(text):
            word, rel = m.group(1), m.group(2)
            claimed = NUMBER_WORDS.get(word.lower())
            if claimed is None:
                if word.isdigit():
                    claimed = int(word)
                else:
                    continue  # not a count word ("its invariants from") — skip
            target = (md.parent / rel).resolve()
            tgt = by_resolved.get(target)
            if tgt is None:
                continue  # link resolution handled by check A
            if tgt.invariant_count != claimed:
                findings.append(Finding(
                    md, line_of(text, m.start()), "B-invariant-count",
                    f"claims {claimed} invariants from {Path(rel).name}, "
                    f"but it declares {tgt.invariant_count}",
                ))
    return findings


def check_models_present(patterns: dict[Path, Pattern]) -> list[Finding]:
    """C. A named `.tla`/`.als` model in a done pattern exists, with a twin.

    Fires only when the pattern actually CLAIMS a verified model (its Status zone
    mentions the harness or a buggy twin) — so an incidental prose mention of a
    hypothetical `.als` ("don't put Alloy on Task") is not a finding.
    """
    findings: list[Finding] = []
    for p in patterns.values():
        if not p.done:
            continue
        # only inspect the Status section's first ~3000 chars to avoid Lineage
        # back-references to other patterns' models
        status_zone = p.text[:3000]
        claims_model = ("tools/harness" in status_zone) or ("buggy twin" in status_zone)
        if not claims_model:
            continue
        for m in MODEL_REF.finditer(status_zone):
            ref = m.group(1)
            if "buggy" in ref:
                continue
            # a path resolves from the pattern file's directory; a bare name is
            # read in the pattern's models folder
            model = (p.path.parent / ref).resolve() if "/" in ref else find_model(p.path.parent, ref)
            if model is None or not model.exists():
                findings.append(Finding(
                    p.path, line_of(p.text, m.start()), "C-model-missing",
                    f"Status names model {ref} but file is absent",
                ))
                continue
            stem = model.stem
            ext = model.suffix
            twins = list(model.parent.glob(f"{stem}-buggy*{ext}"))
            if not twins:
                findings.append(Finding(
                    p.path, line_of(p.text, m.start()), "C-twin-missing",
                    f"model {ref} has no -buggy twin in its folder (vacuity guard)",
                ))
    return findings


# a forthcoming marker that DECORATES a link: `](path)` then, within a short
# window, a `(forthcoming...)` marker — meaning the linked pattern itself is
# being called forthcoming. (Not merely the word appearing elsewhere on the line.)
# A semicolon ends a list item, so the window stops at one: in
# `[A](./a.md); B *(forthcoming)*` the marker is B's, not A's.
DECORATING_FORTHCOMING = re.compile(
    r"\]\((\.{1,2}/[^)]+?\.md)(?:#[^)]*)?\)[^.;\n]{0,40}?\(forthcoming",
    re.I,
)


def check_stale_forthcoming(root: Path, patterns: dict[Path, Pattern], md_files: list[Path]) -> list[Finding]:
    """D. A link whose own '(forthcoming)' marker decorates an already-done file.

    High precision: the marker must immediately decorate the link (within ~40
    chars after it), not merely appear somewhere on the line — so prose that
    *retires* forthcoming-links, or lists a done pattern beside a different
    forthcoming one, does not false-positive.
    """
    findings: list[Finding] = []
    by_resolved = {p.path.resolve(): p for p in patterns.values()}
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        for m in DECORATING_FORTHCOMING.finditer(text):
            target = (md.parent / m.group(1)).resolve()
            tgt = by_resolved.get(target)
            if tgt and tgt.done:
                findings.append(Finding(
                    md, line_of(text, m.start()), "D-stale-forthcoming",
                    f"link marked '(forthcoming)' but {Path(m.group(1)).name} "
                    f"is done",
                ))
    return findings


ORPHAN_FORTHCOMING = re.compile(
    r"(?:\[(?P<linked>[^\]\n]{2,60})\]\([^)\n]+\)"
    r"|\*\*(?P<bold>[A-Z][^*\n]{2,60}?)\*\*"
    r"|(?P<plain>[A-Z][A-Za-z\u2019'-]*(?:[ /](?:[a-z]{1,3} )?[A-Z][A-Za-z\u2019'-]*){0,4}))"
    r"(?:\u2019s|'s)?\s*\*\(forthcoming\)\*"
)


def check_orphan_forthcoming(root: Path, patterns: dict[Path, Pattern]) -> list[Finding]:
    """M. A migrated spec names a `*(forthcoming)*` pattern roadmap.md does not carry.

    The sibling of D-stale-forthcoming, which reads *linked* markers that have
    since landed. This one reads the *named* markers — the ones an extraction
    flag, a declined delegation or a Non-goal points at — and asks whether the
    home exists on the planning surface at all. `roadmap.md`'s
    *Forthcoming-pattern backlog* is where such a home is listed, so a name it
    does not carry is a pointer into nothing: the spec says *someone else owns
    this* and no one is listed. Linked markers are skipped; they are D's.
    """
    findings: list[Finding] = []
    roadmap = root / "log" / "roadmap.md"
    if not roadmap.exists():
        return findings
    # A *row* on the planning surface, not a passing mention: a name that
    # appears only inside a prose paragraph is discussed, not listed, and the
    # roadmap's rows are what a drafter reads. Table rows and list entries
    # count; everything else does not.
    road = "\n".join(
        ln.lower() for ln in roadmap.read_text(encoding="utf-8").splitlines()
        if ln.lstrip().startswith(("|", "- ", "* ", "#"))
    )
    # its State table prints a row for every pattern in the library from
    # _data/patterns.json, so a pattern that exists has its row by construction
    for p in patterns.values():
        m = H1_TITLE.search(p.text)
        if m:
            road += "\n" + TRAILING_PAREN.sub("", m.group(1).strip()).strip().lower()
    for p in patterns.values():
        if not gated(p):
            continue  # a `.md` page not migrated is not held to this
        seen: set[str] = set()
        for m in ORPHAN_FORTHCOMING.finditer(p.text):
            if m.group("linked"):
                continue  # a linked forthcoming is check_stale_forthcoming's
            name = (m.group("bold") or m.group("plain") or "").strip()
            name = re.sub(r"[\u2019']s$", "", name).strip()
            if len(name) < 6 or (" " not in name and "-" not in name):
                continue  # a bare single word is a fragment, not a pattern name
            key = name.lower()
            if key in seen:
                continue
            seen.add(key)
            head = key.split(" / ")[0].strip()
            if key in road or head in road:
                continue
            findings.append(Finding(
                p.path, line_of(p.text, m.start()), "M-orphan-forthcoming",
                f"names `{name}` *(forthcoming)* and roadmap.md carries no row "
                f"for it \u2014 a delegation pointing at a home the planning "
                f"surface does not list",
            ))
    return findings


def check_counts(root: Path, patterns: dict[Path, Pattern]) -> list[Finding]:
    """E. A 'NN done patterns / NN compositions' claim in readme.md matches reality.
    roadmap.md is not read: its state is printed from the patterns
    (unit `roadmap.md: state is generated, history goes to the record`)."""
    findings: list[Finding] = []
    atoms = [p for p in patterns.values() if "/atoms/" in p.path.as_posix()]
    comps = [p for p in patterns.values() if "/compositions/" in p.path.as_posix()]
    real_total = len(atoms) + len(comps)
    real_comps = len(comps)

    claim = re.compile(r"\*\*(\d+)\s+done\s+patterns\s*\(\s*(\d+)\s+done\s+compositions?\)\*\*")
    for fname in ("readme.md",):
        f = root / fname
        if not f.exists():
            continue
        text = f.read_text(encoding="utf-8")
        # Only check the most-recent (last) claim in the file — earlier ones are
        # dated history and are allowed to be stale.
        matches = list(claim.finditer(text))
        if not matches:
            continue
        last = matches[-1]
        tot, cmp = int(last.group(1)), int(last.group(2))
        if tot != real_total or cmp != real_comps:
            findings.append(Finding(
                f, line_of(text, last.start()), "E-count-drift",
                f"latest claim says {tot} patterns / {cmp} compositions; "
                f"corpus has {real_total} patterns / {real_comps} compositions",
            ))
    return findings


def check_rests_on_refs(patterns: dict[Path, Pattern], md_files: list[Path]) -> list[Finding]:
    """F. A '<Pattern> Invariant N' reference resolves: N <= that pattern's count.

    The tractable mechanical slice of the capability-provenance rule
    (pressure-testing.md section Capability provenance): it catches a cross-reference to an
    invariant *number* a pattern does not have (the dangling-number class). It
    deliberately does NOT verify that the cited capability is the *right* one —
    paraphrased parenthetical names ("Invariant 4 (cross-store atomicity)" for a
    header named "Cascade-on-purge") are legitimate and would false-positive a name
    match — so the broader "is this capability actually declared by that constituent"
    check stays a Pass-2 fresh-reader concern. High precision: fires only when an
    exact known pattern name is immediately followed by "Invariant(s) <n>".
    """
    # The ceiling is the RESERVED label space, not the count of live families: a
    # tombstoned invariant keeps its number forever (GRACE-lang Hard invariant 25,
    # Hard invariant 27), so a spec that tombstones Invariant 9 and 10 still has a
    # legitimate Invariant 11 and a citation to it is not dangling. Counting live
    # headers alone reported Party Identity's own Decisions entry as a dangling
    # citation the moment two duplicated invariants became tombstones (council
    # read 42).
    TOMBSTONED_INV = re.compile(r"^\s*Deleted:\s*Invariant\s+(\d+)\b", re.M)
    by_name: dict[str, int] = {}
    for p in patterns.values():
        m = H1_TITLE.search(p.text)
        if not m or not p.invariant_count:
            continue
        live = sorted(invariant_numbers(p.text))
        reserved = live + [int(n) for n in TOMBSTONED_INV.findall(p.text)]
        name = TRAILING_PAREN.sub("", m.group(1).strip()).strip()
        if name and reserved:
            by_name[name] = max(reserved)
    findings: list[Finding] = []
    if not by_name:
        return findings
    # One alternation over every pattern name rather than one regex per name.
    # The per-name form scanned each file once per pattern — 54 files by 28
    # names over ~60 KB each — and cost 20 of the linter's 39 seconds, which a
    # profile found and a guess did not (council read 46). Longest name first so
    # the alternation prefers `Party Identity` over any shorter name inside it.
    names = sorted(by_name, key=len, reverse=True)
    rx = re.compile(r"(?<![A-Za-z])(" + "|".join(re.escape(n) for n in names)
                    + r")\s+Invariants?\s+([0-9][0-9,\s]*(?:(?:and|through)\s+[0-9]+)?)")
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        for m in rx.finditer(text):
            nm = m.group(1)
            count = by_name[nm]
            for n in (int(x) for x in re.findall(r"\d+", m.group(2))):
                if n > count:
                    findings.append(Finding(
                        md, line_of(text, m.start()), "F-invariant-ref",
                        f"cites {nm} Invariant {n}, but {nm} declares {count}",
                    ))
    return findings


# --------------------------------------------------------------------------- #
# F-constituent-call — composition call sites vs. constituent contracts
# --------------------------------------------------------------------------- #
# The second mechanical slice of the capability-provenance rule (the first is
# F-invariant-ref above): a composition's qualified constituent call —
# `Constituent.action(args)` — must name an action the constituent actually
# declares, and any keyword argument it passes must appear in that action's
# declared contract. This is the drift class that produced the 2026-08-24
# findings (calls to a removed `Capability.expire`; `allocated_by_ref=` /
# `resource_ref=` against `allocate(allocator_ref, scope, max_redemptions,
# ttl)`; a phantom `retention_policy=` on `record_action`): an atom re-grounds,
# its contract moves, and nothing mechanical re-checked the composers.
#
# Precision over recall, per the linter's division of labor:
#   - action existence is checked against a BROAD set (every backticked
#     `name(` in the constituent, plus declared contracts), so an action
#     declared in an unrecognized format never false-positives;
#   - keyword arguments are checked only where a STRICT contract declaration
#     was parsed ("Projected contract: `f(a, b)`" or a bold-inline signature
#     "**`f(a, b) → ...`**"), with `optional`, `?`-optional and [bracket]-optional
#     markers stripped;
#   - positional-arity drift, renamed rejection reasons, and semantic drift
#     stay fresh-reader concerns.
# Call sites are scanned only ABOVE the "## Status" heading — Lineage notes
# legitimately quote superseded signatures as history.

CONSTITUENT_CALL = re.compile(
    r"\b((?:[A-Z][A-Za-z]+ )?[A-Z][A-Za-z]+)\.([a-z_][a-z0-9_]*)\(")
CONTRACT_PROJECTED = re.compile(
    r"Projected contract:\s*`([a-z_][a-z0-9_]*)\(([^)]*)\)")
CONTRACT_BOLD = re.compile(
    r"^\s*(?:[-*]\s*)?\*\*`([a-z_][a-z0-9_]*)\(([^)]*)\)", re.M)
BACKTICKED_ACTION = re.compile(r"`([a-z_][a-z0-9_]*)\(")
# A GRACE lang signature: `name(param, optional param)` over an answers line
# (GRACE-lang Term signature form, v0.48). An unmigrated spec still writes
# `name(param, param?) -> outcome | rejected(...)`, and both are contracts.
CONTRACT_SIGNATURE = re.compile(
    r"^([a-z_][a-z0-9_]*)\(([^)]*)\)(?:\s*(?:\u2192|->)|\n  answers )", re.M)
KWARG = re.compile(r"^\s*([a-z_][a-z0-9_]*)\s*=[^=]")
HANDLE_ALIASES = {"workflow-state-machine": "state-machine"}


def _handle_to_kebab(handle: str) -> str:
    s = handle.replace(" ", "")
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "-", s).lower()


def _resolve_handle(handle: str, stems: dict[str, Path]) -> Path | None:
    """Map a call-site handle to a pattern file: exact kebab, alias, unique
    prefix (Capacity Constraint -> capacity-constraint-enforcement), then a
    retry on the last word alone (a sentence capital glued to a one-word
    handle: 'The LegalHold' -> 'LegalHold')."""
    for candidate in (handle, handle.split(" ")[-1] if " " in handle else None):
        if not candidate:
            continue
        kebab = _handle_to_kebab(candidate)
        kebab = HANDLE_ALIASES.get(kebab, kebab)
        if kebab in stems:
            return stems[kebab]
        prefixed = [p for s, p in stems.items() if s.startswith(kebab + "-")]
        if len(prefixed) == 1:
            return prefixed[0]
    return None


def _declared_contracts(text: str) -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for rx in (CONTRACT_PROJECTED, CONTRACT_BOLD, CONTRACT_SIGNATURE):
        for name, params in rx.findall(text):
            cleaned = set()
            for piece in params.split(","):
                piece = piece.strip().strip("?").strip("[]").strip("?").strip()
                piece = piece.removeprefix("optional ")
                if re.fullmatch(r"[a-z_][a-z0-9_]*", piece):
                    cleaned.add(piece)
            out.setdefault(name, set()).update(cleaned)
    return out


def _top_level_kwargs(text: str, open_paren: int) -> list[str]:
    """Keyword-argument names at depth 0 of the call, best-effort to end of
    line if the paren never closes there."""
    depth, start, pieces = 0, open_paren + 1, []
    i = open_paren + 1
    while i < len(text) and text[i] != "\n":
        c = text[i]
        if c in "({[":
            depth += 1
        elif c in ")}]":
            if c == ")" and depth == 0:
                break
            depth -= 1
        elif c == "," and depth == 0:
            pieces.append(text[start:i])
            start = i + 1
        i += 1
    pieces.append(text[start:i])
    kwargs = []
    for piece in pieces:
        m = KWARG.match(piece)
        if m:
            kwargs.append(m.group(1))
    return kwargs


def check_constituent_calls(patterns: dict[Path, Pattern]) -> list[Finding]:
    stems = {p.path.stem: p.path for p in patterns.values()}
    # per-constituent caches
    contracts_cache: dict[Path, dict[str, set[str]]] = {}
    broad_cache: dict[Path, set[str]] = {}

    def contracts_of(path: Path) -> dict[str, set[str]]:
        if path not in contracts_cache:
            contracts_cache[path] = _declared_contracts(patterns[path].text)
        return contracts_cache[path]

    def broad_actions_of(path: Path) -> set[str]:
        if path not in broad_cache:
            broad_cache[path] = set(BACKTICKED_ACTION.findall(patterns[path].text)) \
                                | set(contracts_of(path))
        return broad_cache[path]

    findings: list[Finding] = []
    for p in patterns.values():
        if "/compositions/" not in p.path.as_posix():
            continue
        cut = p.text.find("\n## Status")
        body = p.text if cut == -1 else p.text[:cut]
        for m in CONSTITUENT_CALL.finditer(body):
            handle, action = m.group(1), m.group(2)
            target = _resolve_handle(handle, stems)
            if target is None or target == p.path:
                continue
            tname = target.stem
            if action not in broad_actions_of(target):
                findings.append(Finding(
                    p.path, line_of(body, m.start()), "F-constituent-call",
                    f"calls {handle}.{action}(...) but {tname} declares no "
                    f"such action",
                ))
                continue
            declared = contracts_of(target).get(action)
            if not declared:
                continue  # action exists but no strict contract parsed — skip kwargs
            open_paren = m.end() - 1
            for k in _top_level_kwargs(body, open_paren):
                if k not in declared:
                    findings.append(Finding(
                        p.path, line_of(body, m.start()), "F-constituent-call",
                        f"{handle}.{action}(... {k}= ...) — parameter `{k}` is "
                        f"not in {tname}'s contract "
                        f"`{action}({', '.join(sorted(declared))})`",
                    ))
    return findings


# --------------------------------------------------------------------------- #
# P-atomic-audit — all-or-nothing claimed over a write the substrate cannot
#                  withdraw
# --------------------------------------------------------------------------- #
# The third mechanical slice of the capability-provenance rule, and the first
# that polices a *use* rather than a claim (pressure-testing.md section Capability
# provenance, widened 2026-08-27). A composition that says a write set "commits
# together or not at all" is claiming a withdrawal capability over every member
# of that set. Where a member is an Audit Trail write, the substrate declares
# the opposite: an appended event cannot be withdrawn and synchronous rollback
# is unavailable to it. The claim is then an undeclared dependency of exactly
# the kind the rule forbids — invisible because nothing on the page announces it.
#
# Precision over recall, per the linter's division of labor:
#   - the phrase alone is NOT the signal. Nine patterns use "together or not at
#     all" and most do so benignly, over constituent-store writes only. The
#     check fires only where the SAME SENTENCE also names an audit write.
#   - a pattern that has already done the honest restatement is not flagged.
#     Chain of Custody's Invariant 4 states the safety-plus-liveness split
#     outright ("synchronous rollback is unavailable … the orphan state *is*
#     reachable … The honest claim therefore splits"), and Resolve a Person's
#     Data Rights carries a modulo-clause for its irreversible precursor. Any
#     acknowledgement marker in the enclosing block suppresses the finding —
#     the check asks "is the un-withdrawable half acknowledged anywhere near
#     this claim", not "is the wording ideal".
#   - the fix a firing asks for is a restatement, never a rewiring: order the
#     un-withdrawable write last, claim "no sealed event without its record" as
#     safety and "no record without its sealed event, within a declared
#     compensation window" as liveness. The in-corpus exemplar is Chain of
#     Custody Invariant 4.

ALL_OR_NOTHING = re.compile(
    r"together or not at all"
    r"|commits? (?:them |the \w+ )?atomically"
    r"|commit \*?\*?atomically",
    re.I,
)
# an audit write named inside the same sentence
AUDIT_WRITE = re.compile(
    r"record_action|[Aa]udit [Tt]rail event|audit event|sealed event|sealed \w+ event",
)
# the un-withdrawable half acknowledged anywhere in the enclosing block
ATOMICITY_ACKNOWLEDGED = re.compile(
    r"synchronous rollback is (?:not available|unavailable)"
    r"|cannot be (?:rolled back|withdrawn|un-appended|unappended)"
    r"|safety ?\+ ?liveness|safety-plus-liveness"
    r"|compensation window"
    r"|honest claim therefore splits",
    re.I,
)


# A line that starts a new TOP-LEVEL list item, at column 0. Sibling bullets sit
# on adjacent lines with no blank line between them, so a purely blank-line-
# delimited block runs across all of them.
_TOP_ITEM = re.compile(r"^(?:[-*+] |\d+\. )", re.M)


def _enclosing_block(text: str, idx: int) -> str:
    """The block containing idx: blank-line-delimited, plus any immediately
    following indented continuation lines (an invariant's sub-bullets), but
    NEVER crossing into a sibling top-level list item.

    The sibling clamp was added 2026-08-27 after it was caught suppressing a real
    finding: multi-party-approval's `chain_store` went silent not because its own
    entry stated a retention bound but because the NEXT BULLET did, two entries
    down in the same blank-line-delimited run. The corpus count fell and looked
    like progress, which is the failure mode these checks keep producing and the
    reason each one is pinned.

    Tightening a suppressor is safe in a way widening a trigger is not, and the
    asymmetry is worth stating: a narrower suppressor can only REVEAL findings,
    and a false positive is visible and cheap to fix, where a false negative is
    neither. Trigger changes move the set the other way and are held to a higher
    bar (see the REBUILD_CLAUSE comment)."""
    start = text.rfind("\n\n", 0, idx)
    start = 0 if start == -1 else start + 2
    end = idx
    while True:
        nxt = text.find("\n\n", end)
        if nxt == -1:
            nxt = len(text)
            break
        # keep going while the paragraph after the break is an indented
        # continuation of the same item
        after = text[nxt + 2: nxt + 6]
        if after.startswith("  ") or after.startswith("\t"):
            end = nxt + 2
            continue
        break
    block_start, block_end = start, nxt
    # clamp to the sibling list item containing idx, where there is one
    for m in _TOP_ITEM.finditer(text, block_start, block_end):
        if m.start() <= idx:
            block_start = max(block_start, m.start())
        else:
            block_end = min(block_end, m.start())
            break
    return text[block_start:block_end]


def _sentence_at(text: str, idx: int) -> tuple[int, int]:
    """Crude sentence bounds around idx: previous '. ' to next '.'."""
    start = text.rfind(". ", 0, idx)
    start = 0 if start == -1 else start + 2
    end = text.find(".", idx)
    end = len(text) if end == -1 else end + 1
    return start, end


def check_atomicity_over_audit(patterns: dict[Path, Pattern]) -> list[Finding]:
    """P. An all-or-nothing claim whose member set names an audit write, with no
    acknowledgement of the un-withdrawable half in the enclosing block."""
    findings: list[Finding] = []
    for p in patterns.values():
        cut = p.text.find("\n## Status")
        body = p.text if cut == -1 else p.text[:cut]
        seen_blocks: set[int] = set()
        for m in ALL_OR_NOTHING.finditer(body):
            s0, s1 = _sentence_at(body, m.start())
            if not AUDIT_WRITE.search(body[s0:s1]):
                continue
            block = _enclosing_block(body, m.start())
            if ATOMICITY_ACKNOWLEDGED.search(block):
                continue
            # one finding per block, not per phrase
            key = body.rfind("\n\n", 0, m.start())
            if key in seen_blocks:
                continue
            seen_blocks.add(key)
            findings.append(Finding(
                p.path, line_of(body, m.start()), "P-atomic-audit",
                "all-or-nothing claimed over a set naming an audit write, with "
                "no acknowledgement that an appended event cannot be withdrawn "
                "— restate as safety plus liveness (exemplar: Chain of Custody "
                "Invariant 4)",
            ))
    return findings


# --------------------------------------------------------------------------- #
# Q-rebuild-bound — a payload-sourced rebuild claiming totality it cannot have
# --------------------------------------------------------------------------- #
# The fourth mechanical slice, and the second that polices a use. A composition
# whose derived-index rebuild reads fields out of audit event payloads is using
# a capability the substrate lawfully withdraws: the purge cascade destroys
# Event Log's `data` field in its entirety at the retention horizon. A rebuild
# stated without a bound on its own totality therefore claims something that
# stops being true on a schedule the composition does not control — and the
# consequence is not always cosmetic (in one pattern a purged payload lets one
# human approval authorize a second regulated firing).
#
# Precision over recall:
#   - fires only on an explicit `*Rebuild procedure:*` clause that names a
#     payload read. A rebuild described in prose is missed; that is a recall
#     gap, deliberately taken, because a looser trigger would fire on every
#     "for every event" in the corpus.
#   - any bound marker in the enclosing block suppresses it. The in-corpus
#     exemplar is Audit Trail's "Bound on the rebuild's totality, stated rather
#     than assumed" — which then states the bound and why it suffices.
#   - atoms owning their own store are unaffected: they are not reading a
#     substrate payload they do not control.
#
# Known recall gaps, recorded rather than chased. Preference-Aware Notification
# Fanout reads payload fields with the phrasings "every fact in the index is a
# `fanout.created` event's (principal_ref, decided_at, channels) triple" and
# "the `fanout.initiated` event carries the invocation's scope" — both genuine
# instances this check does not see. Widening the trigger to "event carries" /
# "event's (tuple)" catches them AND produces a false positive on Audit Trail's
# own `event_to_sequence`, whose rebuild reads `event_id` and `sequence_number`
# — fields the purge cascade PRESERVES, so no bound is owed. That is the real
# shape of the test: not "does it touch a payload" but "does it read a field
# the cascade destroys", which needs the surviving-field set (action_ref,
# actor_ref, attested_at, attestation_id, recorded_at, sequence_number,
# event_id) subtracted from what the clause names. Until a check can do that
# subtraction, this one stays tight and the gap stays written down — the
# linter's rule is that recall grows by adding checks, not by loosening one
# until it matches the answer you expected.

# LINE-SCOPED, and this is a recorded recall gap rather than an oversight: a spec
# that wraps its rebuild procedure across lines is invisible to this check. Corpus
# state bullets are single long lines, so the gap is latent today.
#
# It is left open on evidence, not on caution. Widening the clause to run to the
# end of its paragraph was tried 2026-08-27 and is wrong: markdown list items sit
# on adjacent lines with no blank line between them, so a paragraph-scoped clause
# swallows the following bullets — and doing so silently DROPPED a real finding
# (multi-party-approval's `chain_to_events`), because an over-captured clause
# picked up a negation from a later bullet and the polarity guard suppressed it.
# A recall fix that costs precision on live findings is not a fix. The correct
# form stops at the next list item; it is not attempted while this class is
# mid-flight, because retuning a trigger over careful prose is what produced both
# of this file's earlier regressions.
REBUILD_CLAUSE = re.compile(r"\*Rebuild procedure:\*[^\n]*")
PAYLOAD_READ = re.compile(
    r"from each payload|from the payload|payload alone|each event's payload"
    r"|take `?\{[^}]*\}`? from|event'?s? `?data`?|`data` field"
    r"|each data's",
    re.I,
)
# A payload read that is being DENIED rather than performed. Privileged Access
# Provisioning's `request_to_capability` says the raw token appears in "**no**
# audit event data" — a clause asserting the ABSENCE of a payload read, inside a
# rebuild that sources from the Capability store's own immutable records and is
# genuinely outside this class. Matching it was a polarity error, not a loose
# trigger: the check read a negation as an assertion. Found by the class's
# 2026-08-27 classification sweep and pinned in test_checks.py, because this is
# the second time a regex over careful prose has gone wrong in a way a corpus
# count would not show (the first was P-atomic-audit's `modulo` suppressor).
PAYLOAD_READ_NEGATED = re.compile(
    r"(?:\bno\b|\bnot\b|never|\bnone\b)[^.]{0,60}"
    r"(?:audit )?event'?s? `?data`?"
    r"|appears? (?:on|in) \*?\*?no\*?\*?",
    re.I,
)

REBUILD_BOUNDED = re.compile(
    r"bound on the rebuild"
    r"|totality[^.]{0,90}(?:horizon|retention|purge)"
    r"|(?:horizon|retention|purge)[^.]{0,90}totality"
    r"|still live in the log|still readable|purged subset"
    r"|past the (?:retention )?horizon"
    r"|until its retention"
    # Added 2026-08-27, as the retention-horizon class landed its treatments and
    # patterns began stating the bound in the treatment's own vocabulary rather
    # than in the phrasing the exemplar happened to use.
    #
    # THE RULE THESE FOLLOW, learned the expensive way from P-atomic-audit's
    # `modulo` regression: a suppressor marker must be a STATEMENT OF THE BOUND,
    # never a signal that the author was being careful. `modulo` was the latter —
    # a hedge word that clusters around a pattern's most careful claims, so
    # suppressing on it silenced exactly the findings that mattered most. These
    # are the former: each asserts the specific fact the check asks for, and a
    # spec cannot contain one while leaving the totality unbounded.
    r"|not rebuildable"                      # the tier-2 statement outright
    r"|bounded by the audit"                 # names the bounding authority
    r"|split[s]? by retention state",        # the Contract-classification split
    re.I,
)


def check_rebuild_bound(patterns: dict[Path, Pattern]) -> list[Finding]:
    """Q. A `*Rebuild procedure:*` that reads an event payload with no stated
    bound on its own totality in the enclosing block."""
    findings: list[Finding] = []
    for p in patterns.values():
        cut = p.text.find("\n## Status")
        body = p.text if cut == -1 else p.text[:cut]
        for m in REBUILD_CLAUSE.finditer(body):
            clause = m.group(0)
            hit = PAYLOAD_READ.search(clause)
            if not hit:
                continue
            # polarity: a clause that DENIES a payload read is not a payload read.
            # Test the sentence the match sits in, not the whole clause, so an
            # unrelated negation elsewhere in a long rebuild does not suppress a
            # real finding — the failure mode the `modulo` regression taught.
            s0 = clause.rfind(". ", 0, hit.start())
            s0 = 0 if s0 == -1 else s0 + 2
            s1 = clause.find(".", hit.end())
            s1 = len(clause) if s1 == -1 else s1
            if PAYLOAD_READ_NEGATED.search(clause[s0:s1]):
                continue
            if REBUILD_BOUNDED.search(_enclosing_block(body, m.start())):
                continue
            findings.append(Finding(
                p.path, line_of(body, m.start()), "Q-rebuild-bound",
                "rebuild reads an event payload with no stated bound on its own "
                "totality — the substrate destroys `data` at the retention "
                "horizon (exemplar: Audit Trail's \"Bound on the rebuild's "
                "totality, stated rather than assumed\")",
            ))
    return findings

# --------------------------------------------------------------------------- #
# S-recording-step, T-seal-key and U-retry-bit — retired 2026-11-13
# --------------------------------------------------------------------------- #
# Each read a step-list shape the patterns no longer write: a bare
# `recording-failure` mapped on a `record_action` line, an
# `original_event_payloads` map keyed by an identifier, and a bare
# `rejected(recording-failure)` landed in a numbered step list under a
# `#### `action`` heading. Measured 2026-11-13 on the 62 patterns, their
# triggers occurred 0, 0 and 0 times, so each passed because nothing it can read
# is left. The property each defended is now a rule of a pattern, which
# tools/linter/README.md names under *Retired checks* (unit `pressure-testing.md:
# the August essays go to the record`).
#
# The action heading the U check walked is still read by V and W.
ACTION_HEADING = re.compile(r"(?m)^#### `([a-z_]+)`")


# --------------------------------------------------------------------------- #
# Status grammar / mirror (G, H, I)
# --------------------------------------------------------------------------- #

# the pinned status-token grammar (pressure-testing.md section What DONE means):
# three words, and `done` carries the date of its clean round
STATUS_TOKEN_FORMS = [
    re.compile(r"^todo$"),
    re.compile(r"^doing$"),
    re.compile(r"^done — \d{4}-\d{2}-\d{2}$"),
]


def is_done(token: str | None) -> bool:
    """A status token in the `done` form (the date is G-status-grammar's)."""
    return bool(token) and (token == "done" or token.startswith("done "))
STATUS_SECTION = re.compile(r"^(?:## Status|[ \t]*<h2\b[^>]*>[ \t]*Status[ \t]*</h2>)\s*$", re.M)
LEADING_TOKEN = re.compile(r"^`([^`]+)`")


def status_token_of(text: str) -> tuple[str | None, int]:
    """Return (token, line) of the first non-empty line after `## Status`,
    or (None, line-of-section / 0) when the section or token is absent."""
    m = STATUS_SECTION.search(text)
    if not m:
        return None, 0
    rest = text[m.end():]
    offset = m.end()
    for raw in rest.split("\n"):
        if raw.strip():
            tok = LEADING_TOKEN.match(raw.strip())
            return (tok.group(1) if tok else None), line_of(text, offset)
        offset += len(raw) + 1
    return None, line_of(text, m.start())


# V-signature-alternation landed 2026-08-30 GATING, from gate 8's measurement that
# repair rounds were seeding two thirds of the next gate's findings and that ten
# of twelve such findings were mechanically decidable. It is pure syntax — no
# semantics — which is why it could be promoted the day it landed: the corpus
# swept to zero after one true defect was fixed (`customer-onboarding`'s
# `initiate_onboarding`, where `invalid-request` and `invalid-credential` sat on
# consecutive lines with no separator, so the alternation read as one malformed
# code and a generator would have emitted one arm where two were meant).
def _rejected_regions(sig: str) -> list[str]:
    """Each `rejected( ... )` region of a signature block, parens matched."""
    out: list[str] = []
    i = 0
    while True:
        j = sig.find("rejected(", i)
        if j < 0:
            return out
        depth = 0
        for k in range(j + len("rejected"), len(sig)):
            if sig[k] == "(":
                depth += 1
            elif sig[k] == ")":
                depth -= 1
                if depth == 0:
                    out.append(sig[j:k + 1])
                    i = k + 1
                    break
        else:
            return out


def _unseparated(region: str) -> list[str]:
    """Alternatives on their own line that no `|` separates from the one before.

    Depth is tracked so a nested group spanning lines — `enrollment-failed(a |
    b)` — is never read as a missing separator; a line is a new alternative
    only at depth 1, and only where the previous non-empty line ended in
    neither `(` nor `|`.
    """
    bad: list[str] = []
    lines = region.split("\n")
    if len(lines) < 2:
        return bad
    depth = 0
    prev: str | None = None
    for ln in lines:
        stripped = ln.strip()
        at = depth
        depth += ln.count("(") - ln.count(")")
        if prev is not None and stripped and at == 1:
            token = stripped.lstrip("|").strip()
            if (token and not stripped.startswith("|") and not stripped.startswith(")")
                    and not prev.endswith("(") and not prev.endswith("|")):
                bad.append(token.split()[0].strip("`,"))
        if stripped:
            prev = stripped
    return bad


SIGNATURE_BLOCK = re.compile(r"```\n(.*?)\n```", re.S)


# `build` holds the IR tools/grace/ir.py derives, ignored by git (2026-10-29).
# `node_modules` and `_site` are the site's own build, ignored by git: the stylesheet's
# dependencies and Jekyll's output (2026-11-15), so a tree where the site has been built
# lints as clean as a fresh checkout.
KNOWN_DIRS = {"library", "how", "evidence", "community", "log", "essays", "_plugins", "demos", "grants", "internal", "tools",
              "working-ideas", "build", "_data", "_includes", "_layouts",
              "_sass", "assets", ".github", "node_modules", "_site"}


def check_stray_directory(root: Path) -> list[Finding]:
    """M. A top-level directory outside the closed set. A past session created
    `Claude outputs/` and filed real work in it — formal models, gate records,
    verification scripts — where no instrument read them and the reading order
    did not name them. The set is closed so that adding to it is a decision
    rather than a discovery (AGENTS.md, Session hygiene)."""
    findings: list[Finding] = []
    for d in sorted(p for p in root.iterdir() if p.is_dir()):
        if d.name.startswith(".") or d.name in KNOWN_DIRS:
            continue
        n = sum(1 for _ in d.rglob("*") if _.is_file())
        findings.append(Finding(
            d, 1, "M-stray-directory",
            f"`{d.name}/` is not in the repo's closed top-level set and holds "
            f"{n} file(s) — a file belongs in an existing home or in the chat"))
    # The pattern folders hold one directory each, their models folder
    # (`atoms/models/`, `compositions/models/`; Scott, 2026-11-13, ruling 6).
    for top in PATTERN_DIRS:
        if not (root / top).is_dir():
            continue
        for d in sorted(p for p in (root / top).iterdir() if p.is_dir()):
            if d.name.startswith(".") or d.name == MODELS_DIR:
                continue
            n = sum(1 for _ in d.rglob("*") if _.is_file())
            findings.append(Finding(
                d, 1, "M-stray-directory",
                f"`{top}/{d.name}/` is not in the closed set (`{top}/` holds one "
                f"directory, `{top}/{MODELS_DIR}/`) and holds {n} file(s) — a file "
                f"belongs in an existing home or in the chat"))
    return findings


def check_formal_siblings(root: Path, patterns: dict[Path, Pattern]) -> list[Finding]:
    """M. The formal-model family, which no instrument read until now. Three checks:
    a model's declared module name must match its file stem, no model file sits
    beside the patterns (M-model-misplaced), and a spec's Ledger
    `formal:` line must name models that sit in the spec's folder's models folder
    (`atoms/models/`, `compositions/models/`; Scott, 2026-11-13, ruling 6). The rename of
    2026-09-13 had to edit two Alloy module declarations by hand precisely because
    nothing checked the first, which is the fix loop's boundary stated as a
    symptom (council read 37)."""
    findings: list[Finding] = []
    ALS = re.compile(r"^module\s+([A-Za-z_0-9]+)", re.M)
    TLA = re.compile(r"^-+\s*MODULE\s+([A-Za-z_0-9-]+)", re.M)
    for d in PATTERN_DIRS:
        for f in [f for h in model_homes(root / d) for ext in ("*.als", "*.tla") for f in sorted(h.glob(ext))]:
            text = f.read_text(encoding="utf-8", errors="replace")
            m = (ALS if f.suffix == ".als" else TLA).search(text)
            if not m:
                findings.append(Finding(f, 1, "M-model-unnamed",
                    "formal model declares no module name"))
                continue
            want = f.stem.replace("-", "_") if f.suffix == ".als" else f.stem
            if m.group(1) != want:
                findings.append(Finding(f, line_of(text, m.start()), "M-model-name",
                    f"module is `{m.group(1)}` and the file is `{f.name}` — a rename "
                    f"that misses the declaration leaves the model orphaned from its spec"))
    for d in PATTERN_DIRS:
        for f in sorted(root.glob(f"{d}/*")):
            if f.is_file() and f.suffix in MODEL_EXTS:
                findings.append(Finding(f, 1, "M-model-misplaced",
                    f"a model file sits beside the patterns; it belongs in `{d}/{MODELS_DIR}/`"))
    for p in patterns.values():
        fm = re.search(r"^formal:\s*(.+)$", p.text, re.M)
        if not fm:
            continue
        for name in dict.fromkeys(re.findall(r"([A-Za-z0-9_-]+\.(?:als|tla))", fm.group(1))):
            if find_model(p.path.parent, name):
                continue
            found = next((q for q in root.rglob(name) if ".git" not in q.parts), None)
            where = f"; it sits at {found.relative_to(root)}" if found else ""
            findings.append(Finding(
                p.path, line_of(p.text, fm.start()), "M-model-misplaced",
                f"the Ledger names `{name}`, which is not in "
                f"`{p.path.parent.name}/{MODELS_DIR}/`{where}"))
    return findings


def standard_label_families(spec_format_text: str) -> set[str]:
    """The standard label families: the first cell of every row of the table
    titled *Rule families* in spec-format.md's section *Heading standard*
    (GRACE-lang v0.72, Standard label 1). Until v0.72 the set was the
    grammar's `Term standard label family` line, a second list that disagreed
    with the heading tables; the table is the one list now, and this reads it
    as `heading_standard` reads the heading tables, holding no copy. No table,
    no standard set: every family then reads as a candidate."""
    start = spec_format_text.find("### Rule families\n")
    out: set[str] = set()
    if start < 0:
        return out
    for line in spec_format_text[start:].split("\n")[1:]:
        if line.startswith("#") or line.strip() == "---":
            break
        if not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 4 and cells[0] not in ("Family", "") and set(cells[0]) - set("-:"):
            out.add(cells[0])
    return out


def check_stale_census(root: Path, patterns: dict[Path, Pattern]) -> list[Finding]:
    """W. A label-family count written into the grammar's watch list that no
    longer matches the corpus. Section 18 carried these by hand and they went
    stale on arrival three council reads running; the census is mechanical, so
    disagreeing with it is a finding rather than a discovery (council read 33).
    The list is its own page, `watch-list.md`, since GRACE-lang v0.70; the
    standard set it is read against is the table titled *Rule families* in
    spec-format.md since v0.72 (Standard label 1), read by
    `standard_label_families`."""
    findings: list[Finding] = []
    watch = root / "essays" / "watch-list.md"
    try:
        text = watch.read_text(encoding="utf-8")
    except OSError:
        return findings
    try:
        spec_format_text = (root / "how" / "spec-format.md").read_text(encoding="utf-8")
    except OSError:
        spec_format_text = ""
    census: dict[str, int] = {}
    for p in patterns.values():
        for m in re.finditer(r"^\s*([A-Z][A-Za-z ]*?) \d+(?:\.\d+)?[a-z]?:", p.text, re.M):
            census.setdefault(m.group(1), set()).add(p.path.name)  # type: ignore[arg-type]
    # the >= term-entry census, stated in section 18 to inform the operator
    # ruling. Counted by hand twice and wrong both times -- once including
    # adversarial-scenario headings as term entries, once miscounting the specs
    # -- which is the same disease as the family counts and takes the same cure
    # (council read 34).
    ge_entries = 0
    ge_specs = set()
    for p in patterns.values():
        for m in re.finditer(r"^#### (.+)$((?:\n(?!####).*)*)", p.text, re.M):
            body = m.group(2)
            if re.search(r"^Kind:", body, re.M) and "\u2265" in body:
                ge_entries += 1
                ge_specs.add(p.path.name)
    gm = re.search(r"(\d+) term entries across (\d+) specs carry `\u2265`", text)
    if gm and (int(gm.group(1)), int(gm.group(2))) != (ge_entries, len(ge_specs)):
        findings.append(Finding(
            watch, line_of(text, gm.start()), "W-stale-census",
            f"the watch list says {gm.group(1)} term entries across "
            f"{gm.group(2)} specs carry `\u2265`; the corpus has "
            f"{ge_entries} across {len(ge_specs)}"))
    for name, spec in re.findall(r"`([A-Z][A-Za-z ]+)` \((\d+)\)", text):
        actual = len(census.get(name, ()))
        if actual != int(spec):
            findings.append(Finding(
                watch, line_of(text, text.index(f"`{name}` ({spec})")),
                "W-stale-census",
                f"the watch list says `{name}` is in {spec} specs; the corpus "
                f"has {actual} (tools/grace/cites.py --drift)"))
    # the inverse reading, and the one the loop above cannot give: a family the
    # corpus carries at the promotion threshold that the watch list does not
    # name at all. The comparison above only ever reads counts somebody already
    # wrote down, so a family can cross three in silence -- which is read 58's
    # lesson one layer out, the census *list* being the second hand-census.
    # Standard families are excluded: spec-format's table *Rule families* owns
    # those (the grammar did until v0.72) and they are not promotion
    # candidates (council read 63).
    listed = {n for n, _ in re.findall(r"`([A-Z][A-Za-z ]+)` \((\d+)\)", text)}
    std = standard_label_families(spec_format_text)
    clause = re.search(r"a label family recurring across specs outside the standard set", text)
    clause_line = line_of(text, clause.start()) if clause else 1
    for name, specs in sorted(census.items()):
        if name in listed or name in std or len(specs) < 3:
            continue
        findings.append(Finding(
            watch, clause_line, "W-stale-census",
            f"the watch list names no `{name}`; the corpus carries it in "
            f"{len(specs)} specs, at or past the promotion threshold "
            f"(Standard label 4; tools/grace/cites.py --drift)"))
    return findings


def check_acceptance_surface(patterns: dict[Path, Pattern]) -> list[Finding]:
    """Y. A migrated spec that states no acceptance posture at all. Generation
    acceptance was optional for non-regulated primitives, and three atoms took
    the option by saying nothing -- Duplicate Prevention, Event Log and Personal
    Todo, the three earliest migrations, composed between them by eleven of the
    corpus's compositions. The cost is paid one layer up: Undo History rests
    thirteen Check rules on two constituents that audit none of their own, and
    no instrument said so, because silence and a considered decline read alike.

    Presence is now mandatory and the posture is what has to be discoverable, so
    two shapes satisfy this and a third does not. A spec carries an acceptance
    section with at least one `Check` or `External check` rule, or it declines
    by delegation on its own `Term qualifiers` line -- `audit declined`, with
    the pattern that owns the surface named after the dash. Silence is the only
    thing outlawed, and a decline that names no owner is silence with a label on
    it (council read 65)."""
    findings: list[Finding] = []
    for p in patterns.values():
        if not gated(p):
            continue  # a `.md` page not migrated is not held to this
        section = re.search(r"^(?:## Generation acceptance|[ \t]*<h2\b[^>]*>[ \t]*Generation acceptance[ \t]*</h2>)\s*$",
                            p.text, re.M)
        if section is None and is_tree(p.text):     # the tree order keeps it at `###` under `## Proof`
            section = re.search(r"^### Generation acceptance\s*$", p.text, re.M)
        if section:
            if re.search(r"^\s*(?:Check|External check) \d", p.text, re.M):
                continue
            findings.append(Finding(
                p.path, line_of(p.text, section.start()), "Y-acceptance-surface",
                "carries a Generation acceptance section with no `Check` and no "
                "`External check` rule — a section nothing audits is the silence "
                "the rule forbids, wearing a heading"))
            continue
        decline = re.search(r"^Term qualifiers:.*`audit declined` — (.*)$", p.text, re.M)
        if decline is None:
            findings.append(Finding(
                p.path, 1, "Y-acceptance-surface",
                "is migrated and states no acceptance posture — carry a "
                "`## Generation acceptance` section, or decline by delegation on "
                "the qualifiers line (`audit declined` — <the pattern that owns "
                "the audit surface>)"))
            continue
        if not re.search(r"[A-Za-z]", decline.group(1).split(";")[0]):
            findings.append(Finding(
                p.path, line_of(p.text, decline.start()), "Y-acceptance-surface",
                "declines the audit surface and names no owner — a decline is by "
                "delegation, never by silence"))
    return findings


def check_migration_seam(patterns: dict[Path, Pattern]) -> list[Finding]:
    """M. A spec carrying the same section heading twice — two owners for one
    section.

    Built at council read 30 for one heading: a migrated atom carried two
    `## Terms` headings, because the extraction began at the old section
    heading rather than at the first term entry. The *shape* is a spec with two
    owners for one section; the check named the one section it was found on,
    and stayed that narrow for fifteen versions.

    Widened at council read 72, which found what the narrow cut could not see:
    Login and Idempotent Reservation each carried `## Generation acceptance`
    twice — the migrated rules in the declared position, and the pre-migration
    prose copy surviving after `## Standards references`, with its own
    `### External checks` beneath it in the second case. Six of Login's open
    Ledger lines cited the stale copy by ordinal, so the doubling was
    load-bearing rather than inert, and both specs had passed every run of both
    tools since they were migrated.

    The narrowing was not a cheaper version of the general check. It is the
    same lesson `M-orphan-forthcoming` learned at council read 68 between
    *mentioned* and *listed*: an instrument cut to its first specimen reports
    that specimen and nothing else. Unmigrated specs are scanned too — a
    doubled section is a defect whatever language the spec is written in
    (Authority 3)."""
    findings: list[Finding] = []
    for p in patterns.values():
        for level in ("## ", "### "):
            seen: dict[str, int] = {}
            heads = rf"^{level}(?!#)(.+?)\s*$"
            if level == "## ":
                heads = r"^(?:## (?!#)(.+?)|[ \t]*<h2\b[^>]*>[ \t]*(.+?)[ \t]*</h2>)\s*$"
            for m in re.finditer(heads, p.text, re.M):
                name = m.group(m.lastindex).strip()
                if name in seen:
                    findings.append(Finding(
                        p.path, line_of(p.text, m.start()), "M-section-doubled",
                        f"the spec carries `{level.strip()} {name}` twice (first at "
                        f"line {seen[name]}) — two owners for one section, so a "
                        f"citation of it resolves to either (Authority 3)"))
                else:
                    seen[name] = line_of(p.text, m.start())
    return findings

def check_end_marker(patterns: dict[Path, Pattern]) -> list[Finding]:
    """M. A migrated spec whose last line is not `NOTE: End of <Name>.`

    The marker is not decoration. These specs are read by council members
    through a paste, and a paste that silently truncates looks exactly like a
    spec that is short a section — the reader reviews the fragment and reports
    findings against rules the spec does carry. The marker makes truncation
    self-evident at the only place the reader can check it: if the last line
    is not the marker, what arrived is not the spec.

    Instrumented at 27 of 27 rather than after a drift, because the census was
    perfect the day Provisional Commitment shipped without one and a hand check
    caught it (council read 35). A convention with a real function and no
    enforcement is a convention with an expiry date."""
    findings: list[Finding] = []
    for p in patterns.values():
        if not gated(p):
            continue  # the marker is a migration convention (every atom page)
        lines = [ln for ln in p.text.rstrip().split("\n") if ln.strip()]
        if not lines:
            continue
        tm = re.search(r"^title:\s*(.+?)\s*$", p.text, re.M)
        if not tm:
            continue  # no front-matter title to name the marker with
        want = f"NOTE: End of {tm.group(1)}."
        if lines[-1].strip() != want:
            findings.append(Finding(
                p.path, len(p.text.rstrip().split("\n")), "M-end-marker",
                f"a migrated spec's last line is `{lines[-1].strip()[:48]}` and not "
                f"`{want}` — the marker is how a reader tells a truncated paste "
                f"from a short spec"))
    return findings


def check_term_coverage(patterns: dict[Path, Pattern]) -> list[Finding]:
    """O. A field the spec rules over with no term entry, or a term entry the
    registry cannot reach.

    The registry is the citation substrate: a `[Marker]` resolves through a link
    line to a term entry, and a reader following a rule's field name lands
    there. Four ways that breaks, and until this check only two were watched.
    `O-term-dangling` catches a marker with no link line; `O-term-orphan`
    catches a link line no marker uses; `O-term-anchor` (council read 44)
    catches a link line whose anchor names no entry. The two this adds are the
    one this adds is the fourth: an entry the link block never names, so no
    marker can reach it however correctly the prose is written — Medication
    Order's `On Hold Rejection`, and Invitation's `Expired Rejection` before it
    (council read 45).

    The fifth way — a field the rules turn on with no entry at all — is real and
    is NOT checked here. Deciding it needs the `Term records` line to
    distinguish a record name from a field name from a derived index, and it
    does not: Provenance declares two records on that line and Audit Trail
    declares named indexes there, so a naive read reports both as missing
    fields. A check that fires on correct specs teaches readers to ignore it,
    which is the failure every census in this window was instrumented against.
    Docketed instead."""
    findings: list[Finding] = []
    LINKNAME = re.compile(r"^\[([^\]]+)\]:\s*#\S+\s*$", re.M)

    # A `####` heading is a term entry only when a `Kind:` line follows it. The
    # corpus also uses `####` for adversarial scenarios, action signatures and
    # subsection titles, and reading those as term entries is the same error
    # that made the `>=` census wrong twice (council read 34).
    def entry_names(text: str) -> list[str]:
        parts = re.split(r"^" + entry_heading(is_tree(text)) + r" ([^\n]+)$", text, flags=re.M)
        return [n.strip() for n, body in zip(parts[1::2], parts[2::2])
                if re.search(r"^Kind:", body, re.M)]

    for p in patterns.values():
        heads = entry_names(p.text)
        if not heads:
            continue  # no term entries: not a migrated registry
        linked = {m.group(1) for m in LINKNAME.finditer(p.text)}
        for h in heads:
            if h not in linked:
                at = re.search(r"^" + entry_heading(is_tree(p.text)) + " " + re.escape(h) + r"\s*$", p.text, re.M)
                findings.append(Finding(
                    p.path, line_of(p.text, at.start() if at else 0),
                    "O-term-unreachable",
                    f"the term entry `{h}` has no registry link line, so no "
                    f"`[{h}]` marker can resolve to it"))
    return findings


def term_entry_tables(spec_format_text: str) -> tuple[dict[str, dict], set[str]] | None:
    """The two tables of the section titled *The term entry* in spec-format.md: the
    fields (each with the kinds that require it and the kinds it is also found
    with, `*` for every kind) and the five kinds. None where the section is absent.
    The linter holds no copy of either, so a field or a kind added there is added
    for the instrument in the same edit."""
    start = spec_format_text.find("## The term entry\n")
    if start < 0:
        return None
    end = re.search(r"^## ", spec_format_text[start + 3:], re.M)
    section = spec_format_text[start: start + 3 + end.start()] if end else spec_format_text[start:]
    fields: dict[str, dict] = {}
    kinds: set[str] = set()
    table = None
    for line in section.split("\n"):
        if not line.startswith("|"):
            table = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) > 1 and cells[1] in ("What it says", "What it means"):
            table = "Field" if cells[1] == "What it says" else "Kind"
            continue
        if set(cells[0]) <= set("-") or table is None:
            continue
        if table == "Field" and len(cells) == 4:
            name = cells[0].strip("`")
            required = {"*"} if cells[2] == "every kind" else {k.strip() for k in cells[2].split(",") if k.strip()}
            also = {k.strip().split(" ")[0] for k in re.split(r",(?![^()]*\))", cells[3]) if k.strip()}
            values = set(re.findall(r"`([^`]+)`", cells[1])) if "closed value set" in cells[1] else None
            fields[name] = {"required": required, "also": also, "values": values}
        elif table == "Kind" and len(cells) == 3:
            kinds.add(cells[0])
    return fields, kinds


def check_term_kind(root: Path, patterns: dict[Path, Pattern]) -> list[Finding]:
    """O-term-kind (advisory): a term entry that breaks the two tables of the section
    titled *The term entry* in spec-format.md: no `Kind` line, a kind outside the
    five, a field its kind neither requires nor lists, a Role outside its closed value set, or a field its kind requires
    and the entry lacks (unit `spec-format.md: the term entry, and the leftovers`,
    Scott 2026-11-14). Advisory because a done pattern is not edited for it; the
    entries it finds are the council's v3 batch (entry 15)."""
    try:
        tables = term_entry_tables((root / "how" / "spec-format.md").read_text(encoding="utf-8"))
    except OSError:
        return []
    if tables is None:
        return []
    fields, kinds = tables
    field_re = re.compile(r"^(" + "|".join(re.escape(f) for f in sorted(fields, key=len, reverse=True)) + r"):[ \t]+(.*?)\s*$", re.M)
    out: list[Finding] = []
    for p in patterns.values():
        if not gated(p):
            continue
        tree = is_tree(p.text)
        head = re.search(r"^## Terms\s*$", p.text, re.M)
        if not head and not tree:
            continue
        found: list[tuple[str, int, str]] = []      # (name, line, the text the entry's fields are read from)
        if head:
            tail = re.search(r"^## ", p.text[head.end():], re.M)
            body = p.text[head.end(): head.end() + tail.start()] if tail else p.text[head.end():]
            parts = re.split(r"^#### (.+?)\s*$", body, flags=re.M)
            found = [(name, line_of(p.text, p.text.find(f"#### {name}\n")), text) for name, text in zip(parts[1::2], parts[2::2])]
        else:   # the tree order: an entry is a `###` or `####` heading a `Kind:` line follows, wherever it stands
            heads = list(re.finditer(r"^#{3,4} (.+?)\s*$", p.text, re.M))
            for k, m in enumerate(heads):
                text = p.text[m.end(): heads[k + 1].start() if k + 1 < len(heads) else len(p.text)].split("```")[0]
                if re.search(r"^Kind:", text, re.M):
                    found.append((m.group(1), line_of(p.text, m.start()), text))
        for name, at, text in found:
            have = {m.group(1): m.group(2) for m in field_re.finditer(text)}
            kind = have.get("Kind")
            if kind is None:
                out.append(Finding(p.path, at, "O-term-kind", f"the term entry `{name}` has no `Kind` line"))
                continue
            if kind not in kinds:
                out.append(Finding(p.path, at, "O-term-kind",
                    f"the term entry `{name}` has Kind `{kind}`, which is none of {', '.join(sorted(kinds))}"))
                continue
            for f in have:
                rule = fields[f]
                if f != "Kind" and kind not in rule["required"] | rule["also"] and "*" not in rule["required"]:
                    out.append(Finding(p.path, at, "O-term-kind",
                        f"the term entry `{name}` carries `{f}`, which Kind `{kind}` neither requires nor lists"))
            for f, value in have.items():
                if fields[f]["values"] and value not in fields[f]["values"]:
                    out.append(Finding(p.path, at, "O-term-kind",
                        f"the term entry `{name}` has {f} `{value}`, outside the closed value set "
                        f"{', '.join(sorted(fields[f]['values']))}"))
            for f, rule in fields.items():
                if (kind in rule["required"] or "*" in rule["required"]) and f not in have:
                    out.append(Finding(p.path, at, "O-term-kind",
                        f"the term entry `{name}` has no `{f}`, which Kind `{kind}` requires"))
    return out


# The pages whose term entries still carry a prose paragraph, each until its term cut lands
# (unit `method: a term entry carries no prose paragraph`, Scott 2026-12-06 1:38 PM Central;
# his ruling of 2026-12-06 12:04 AM orders the cuts: the to-do app's atoms first, the rest of
# the library after 1.0). A cut takes its page off this list in the same commit.
TERM_PROSE_PENDING: frozenset[str] = frozenset({
    "library/atoms/approval-step.idd",
    "library/atoms/calendar-time.idd",
    "library/atoms/capability.idd",
    "library/atoms/capacity-constraint-enforcement.idd",
    "library/atoms/cart.idd",
    "library/atoms/category.idd",
    "library/atoms/comment.idd",
    "library/atoms/communication.idd",
    "library/atoms/condition-register.idd",
    "library/atoms/consent.idd",
    "library/atoms/durable-intent.idd",
    "library/atoms/escalation.idd",
    "library/atoms/favorite.idd",
    "library/atoms/gift-card.idd",
    "library/atoms/lease.idd",
    "library/atoms/legal-hold.idd",
    "library/atoms/medication-order.idd",
    "library/atoms/notification-preference.idd",
    "library/atoms/moderation.idd",
    "library/atoms/money.idd",
    "library/atoms/observation.idd",
    "library/atoms/owed-record.idd",
    "library/atoms/party-identity.idd",
    "library/atoms/post.idd",
    "library/atoms/provenance.idd",
    "library/atoms/provisional-commitment.idd",
    "library/atoms/punch-card.idd",
    "library/atoms/reaction.idd",
    "library/atoms/recurrence.idd",
    "library/atoms/restorable-delete.idd",
    "library/atoms/retention-window.idd",
    "library/atoms/role.idd",
    "library/atoms/selective-disclosure.idd",
    "library/atoms/state-machine.idd",
    "library/atoms/subscription.idd",
    "library/atoms/sweep.idd",
    "library/atoms/tag.idd",
    "library/atoms/tamper-evidence.idd",
    "library/atoms/tenure.idd",
    "library/atoms/waitlist.idd",
})

_TERM_ENTRY_FIELD = re.compile(r"^(Kind|Field of|Parameter of|Member of|Projection|Role|Wire):[ \t]")
# what a term entry may hold beside its fields: a Term line, a NOTE, WHY or UX line, a folded
# block, a link line, a list, a table, an example (a call written `name(...)`, or a bold
# `**[Action] → [Answer]:**` story), and the case table's opening line
_TERM_ENTRY_ALLOWED = re.compile(
    r"^(Term [^:]+:|NOTE[: ]|WHY|UX:|<details|<summary|\[[^\]]+\]:|- |\* |\||`\w+\(|\*\*\[)")
_TERM_ENTRY_STOP = re.compile(r"^(Term [^:]+:|\||The case space, and the rule that owns each case:)")


def term_entry_prose(p: Pattern) -> list[tuple[str, int]]:
    """Each term entry of the page (a heading a `Kind:` line follows) whose text before its
    first rule fence, Term line or case table holds a paragraph that is none of what
    `_TERM_ENTRY_ALLOWED` admits: (the entry's name, the paragraph's line)."""
    out: list[tuple[str, int]] = []
    heads = list(re.finditer(r"^#{1,6} (.+?)\s*$", p.text, re.M))
    for k, m in enumerate(heads):
        end = heads[k + 1].start() if k + 1 < len(heads) else len(p.text)
        text = p.text[m.end(): end].split("```")[0]
        if not re.search(r"^Kind:", text, re.M):
            continue
        offset = m.end()
        for para in re.finditer(r"(?:^[ \t]*\S.*(?:\n|$))+", text, re.M):
            lines = [l.strip() for l in para.group(0).splitlines() if l.strip()]
            if _TERM_ENTRY_STOP.match(lines[0]):
                break
            if all(_TERM_ENTRY_FIELD.match(l) for l in lines) or _TERM_ENTRY_ALLOWED.match(lines[0]):
                continue
            out.append((m.group(1), line_of(p.text, offset + para.start())))
    return out


def check_term_prose(root: Path, patterns: dict[Path, Pattern]) -> list[Finding]:
    """O-term-prose: a term entry is its heading, its `Kind` line (and `Field of`, `Projection`
    and the other fields where they apply) and its rules; what the word names is said once, in
    its Term line (GRACE-lang.md, Term term entry; spec-format.md, The term entry). A prose
    paragraph in a term entry is a finding, on a new page and on a changed one. A page of
    `TERM_PROSE_PENDING` is listed once by `O-term-prose-pending` (advisory) with its count,
    not failed, until its cut lands; a pending page that reads clean is a finding too, so the
    list stays true."""
    out: list[Finding] = []
    for p in patterns.values():
        try:     # a draft outside the repo (the Grace connector's) is a new page, on no list
            rel = p.path.resolve().relative_to(root.resolve()).as_posix() if p.path.is_absolute() else p.path.as_posix()
        except ValueError:
            rel = p.path.as_posix()
        hits = term_entry_prose(p)
        if rel in TERM_PROSE_PENDING:
            if hits:
                out.append(Finding(p.path, hits[0][1], "O-term-prose-pending",
                    f"{len(hits)} term entr{'y carries' if len(hits) == 1 else 'ies carry'} a prose paragraph; "
                    f"listed until the page's term cut lands"))
            else:
                out.append(Finding(p.path, 1, "O-term-prose",
                    "no term entry carries a prose paragraph: take the page off TERM_PROSE_PENDING"))
            continue
        for name, at in hits:
            out.append(Finding(p.path, at, "O-term-prose",
                f"the term entry `{name}` carries a prose paragraph; what the word names is said in its Term line"))
    return out


def check_dead_anchors(patterns: dict[Path, Pattern]) -> list[Finding]:
    """O. A term-registry link line pointing at a heading the page does not have.

    The registry's shortcut-reference block maps `[Name]: #anchor` onto a term
    entry's heading. `O-term-dangling` catches a *marker* with no link line and
    `O-term-orphan` catches a *definition* nothing uses; neither looks at a link
    line whose anchor resolves to nothing, because neither starts from the link
    block. Medication Order's migration shipped thirteen of them at once — every
    attribution and instant field of the four terminal transitions had a link
    and no entry — and they are invisible in review, because the prose reads
    correctly and only a rendered click finds the hole (council read 44).

    Anchors are matched the way kramdown generates them from an `####` heading:
    lower-cased, non-alphanumerics collapsed to hyphens, ends trimmed."""
    findings: list[Finding] = []
    HEADING = re.compile(r"^#### (.+)$", re.M)
    LINKLINE = re.compile(r"^\[([^\]]+)\]:\s*#(\S+)\s*$", re.M)

    def slug(s: str) -> str:
        return re.sub(r"[^a-z0-9]+", "-", s.strip().lower()).strip("-")

    for p in patterns.values():
        heads = {slug(h) for h in (re.findall(r"^#{3,4} (.+)$", p.text, re.M) if is_tree(p.text) else HEADING.findall(p.text))}
        if not heads:
            continue  # a spec with no term entries has no registry to check
        for m in LINKLINE.finditer(p.text):
            if m.group(2) not in heads:
                findings.append(Finding(
                    p.path, line_of(p.text, m.start()), "O-term-anchor",
                    f"`[{m.group(1)}]` links to `#{m.group(2)}`, which names no "
                    f"term entry on this pattern — the marker renders as a dead "
                    f"link rather than as a missing one"))
    return findings


def check_provenance_drift(root: Path, patterns: dict[Path, Pattern]) -> list[Finding]:
    """R. A Ledger provenance line that changed without the commit saying so.

    `status:`, `formal:` and `last gate:` record what a gate and a model run
    actually produced. Nothing in a migration should touch them — a migration
    rewrites language, not history — and yet two of four migrations in one day
    invented them: a critique number bumped, a date moved, a twin count raised
    from two to three. One of the fabrications shipped, and a council read
    quoted it back as a receipt, because a reviewer reads what the page says
    (council read 42).

    So the check is a comparison against git rather than a shape rule: if a
    working-tree spec's provenance lines differ from the same lines at HEAD, say
    so. A real re-grounding changes them legitimately — that is why this reports
    the drift rather than forbidding it, and why the message asks for the gate
    rather than asserting a fault. It is clean when nothing moved, which is the
    state a language-only migration must be in."""
    findings: list[Finding] = []
    KEYS = ("status:", "formal:", "last gate:")

    def provenance(text: str) -> dict[str, str]:
        out = {}
        for ln in text.split("\n"):
            for k in KEYS:
                if ln.startswith(k):
                    out[k] = ln.strip()
        return out

    def git(*args, timeout=20):
        try:
            return subprocess.run(["git", "--no-optional-locks", *args], cwd=root,
                                  capture_output=True, text=True, timeout=timeout)
        except (OSError, subprocess.SubprocessError):
            return None

    if (probe := git("rev-parse", "--is-inside-work-tree", timeout=10)) is None:
        return findings
    if probe.returncode != 0:
        return findings

    # Ask git once which files differ from HEAD rather than reading every spec
    # out of HEAD. A provenance line cannot have drifted in a file that has not
    # changed, so the unchanged majority costs nothing. Worth recording that this
    # was NOT the slow check: it was blamed for the linter's 39 seconds on a
    # guess, the batching changed nothing measurable, and a profile then put the
    # cost in `check_rests_on_refs` and a register check since retired instead. The
    # batching is kept because it is correct, not because it was the cure.
    changed = git("diff", "--name-only", "HEAD")
    if changed is None or changed.returncode != 0:
        return findings
    touched = {ln.strip() for ln in changed.stdout.split("\n") if ln.strip()}
    if not touched:
        return findings

    # The status words (unit `method: what DONE means, and the status words`):
    # `grounded on Final Critique N — D at <sha>` is written `done — D`, and the
    # round and its frozen commit go to the `last gate:` line. That rewrite is
    # not a gate, so it is not drift: the token keeps its date, and the gate line
    # gains only `, frozen at <sha>` in round N's entry, or round N's entry back
    # as git last held it. It applies only while HEAD carries the old token.
    OLD_TOKEN = re.compile(r"^status: grounded on Final Critique (\d+) — "
                           r"(\d{4}-\d{2}-\d{2}) at ([0-9a-f]{7,40})$")

    def token_rewrite(rel: str, was: dict[str, str], now: dict[str, str], k: str) -> bool:
        m = OLD_TOKEN.match(was.get("status:", ""))
        if not m:
            return False
        n, d, sha = m.groups()
        if k == "status:":
            return now[k] == f"status: done — {d}"
        if k != "last gate:":
            return False
        pin = f", frozen at {sha}"
        if now[k].count(pin) != 1:
            return False
        bare = now[k].replace(pin, "")
        if bare == was[k]:
            return True
        entry = bare[len(was[k]) + 2:]
        if (bare.startswith(was[k] + "; ") and "; " not in entry
                and entry.startswith(f"{d} — Final Critique {n} — ")):
            held = git("log", "-S", f"last gate: {entry}", "--format=%h", "--", rel)
            return bool(held and held.returncode == 0 and held.stdout.strip())
        return False

    for p in patterns.values():
        rel = p.path.relative_to(root).as_posix()
        if rel not in touched:
            continue
        show = git("show", f"HEAD:{rel}")
        if show is None or show.returncode != 0:
            continue  # new file; nothing to compare against
        was, now = provenance(show.stdout), provenance(p.text)
        for k in KEYS:
            if k in was and k in now and was[k] != now[k] and not token_rewrite(rel, was, now, k):
                findings.append(Finding(
                    p.path, line_of(p.text, p.text.find(now[k])),
                    "R-provenance-drift",
                    f"`{k}` changed from `{was[k]}` to `{now[k]}` — provenance "
                    f"records what a gate produced, so name the gate in the "
                    f"commit or restore the line"))
    return findings


def check_seam_injections(patterns: dict[Path, Pattern]) -> list[Finding]:
    """M. A spec obliging the deployment to supply something at the seam, whose
    own `Term seam` declaration does not name it.

    The seam declaration is a spec's list of what crosses its I/O boundary, and
    it is how a reader decides whether a transition is the pure function the
    logic-confinement discipline claims. Two migrations running shipped a seam
    naming two injections while the rules consumed a third — Provisional
    Commitment's registry verdict, then Credential's derivation registry — and
    both were found by a human reading the rules against the declaration
    (council read 38, council read 41). Twice is a habit, so it becomes a
    check: every `MUST supply X at the seam` must find X's significant words in
    the seam declaration. `now` is satisfied by the clock reading, which is
    what every seam declaration in the corpus calls it.

    The clock is read from `Term now` (unit `tooling: the seam check reads the
    clock from Term now`, 2026-12-24): a page whose `Term now` entry declares
    the deployment's clock reading by citing Execution Contract Logic
    confinement 11 must name the clock in its seam declaration, whether or not
    it states `MUST supply now at the seam`, since Logic confinement 11 is
    where that obligation is stated and its copies leave the pages. On such a
    page a `MUST supply now` rule is not checked again; on a page without the
    entry it is checked as before, and every other injected value is checked
    from its own supply rule.

    The reverse direction — a seam naming an injection no rule consumes — is
    deliberately not checked; it has never failed, and a spec may name a seam
    input its rules reach only through a declared term."""
    findings: list[Finding] = []
    SUPPLY = re.compile(r"MUST supply (.+?) at the seam")
    SEAM = re.compile(r"^Term seam:(.+)$", re.M)
    TERM_NOW = re.compile(r"^Term now:(.+)$", re.M)
    CLOCK_CITED = re.compile(r"\bLogic confinement 11\b")
    STOP = {"the", "a", "an", "and", "or", "s"}
    for p in patterns.values():
        seam = SEAM.search(p.text)
        if not seam:
            continue  # a spec that declares no seam obliges nothing at one
        haystack = set(re.findall(r"[a-z_]+", seam.group(1).lower()))
        now = TERM_NOW.search(p.text)
        clock_injected = bool(now and CLOCK_CITED.search(now.group(1)))
        if clock_injected and "clock" not in haystack:
            findings.append(Finding(
                p.path, line_of(p.text, now.start()), "M-seam-injection",
                "`Term now` declares the deployment's clock reading, injected "
                "at the seam (Execution Contract Logic confinement 11), and "
                "the seam declaration does not name it (clock) — a transition "
                "consuming an undeclared input is not the pure function logic "
                "confinement claims"))
        for m in SUPPLY.finditer(p.text):
            phrase = m.group(1).lower()
            if phrase.strip() == "now":
                if clock_injected:
                    continue  # the clock is checked once, from `Term now`
                words = {"clock"}
            else:
                words = {w for w in re.findall(r"[a-z_]+", phrase) if w not in STOP}
            missing = words - haystack
            if missing:
                findings.append(Finding(
                    p.path, line_of(p.text, m.start()), "M-seam-injection",
                    f"the deployment is obliged to supply `{m.group(1)}` at the "
                    f"seam, and the seam declaration does not name it "
                    f"({', '.join(sorted(missing))}) — a transition consuming an "
                    f"undeclared input is not the pure function logic "
                    f"confinement claims"))
    return findings


def check_signature_alternation(patterns: dict[Path, Pattern]) -> list[Finding]:
    """V. A rejection alternation in a signature block whose items are not
    separated by `|`, so two intended alternatives read as one code."""
    findings: list[Finding] = []
    for p in patterns.values():
        for h in ACTION_HEADING.finditer(p.text):
            tail = p.text[h.end():]
            nxt = ACTION_HEADING.search(tail)
            sec = tail[:nxt.start()] if nxt else tail
            m = SIGNATURE_BLOCK.search(sec)
            if not m:
                continue
            for region in _rejected_regions(m.group(1)):
                for item in _unseparated(region):
                    findings.append(Finding(
                        p.path, line_of(p.text, h.end() + m.start()),
                        "V-signature-alternation",
                        f"`{h.group(1)}`: `{item}` is not separated from the "
                        f"alternative before it — the alternation reads as one code"))
    return findings

# W-step-reference landed 2026-08-30 GATING and is PREVENTIVE: unlike V, it has
# never fired on this corpus, and it did not fix a defect on the way in. It is
# here because it sits on the decidable side of the line the three prototypes of
# that day drew — it asks only what a document CONTAINS (does that action have a
# step 5?), never what a sentence CLAIMS. The two prototypes that asked the
# second question were not promoted. If this stays silent for a long time it can
# be retired; silence is its expected state, not evidence that it works.
STEP_REF_A = re.compile(r"\[([A-Z][A-Za-z ]*)\]\s+step\s+(\d+)")
STEP_REF_B = re.compile(r"step\s+(\d+)\s+of\s+\[([A-Z][A-Za-z ]*)\]")
NUMBERED_STEP = re.compile(r"(?m)^(\d+)\. ")


def _highest_steps(text: str) -> dict[str, int]:
    out: dict[str, int] = {}
    heads = list(ACTION_HEADING.finditer(text))
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        nums = [int(m.group(1)) for m in NUMBERED_STEP.finditer(text[h.end():end])]
        out[h.group(1)] = max(nums) if nums else 0
    return out


def check_step_reference(patterns: dict[Path, Pattern]) -> list[Finding]:
    """W. A cross-reference to `[Action] step N` where that action declares
    fewer than N numbered steps."""
    findings: list[Finding] = []
    for p in patterns.values():
        highest = _highest_steps(p.text)
        seen: list[tuple[str, int, int]] = []
        for m in STEP_REF_A.finditer(p.text):
            seen.append((m.group(1), int(m.group(2)), m.start()))
        for m in STEP_REF_B.finditer(p.text):
            seen.append((m.group(2), int(m.group(1)), m.start()))
        for display, n, at in seen:
            name = display.strip().lower().replace(" ", "_")
            if name in highest and n > highest[name]:
                findings.append(Finding(
                    p.path, line_of(p.text, at), "W-step-reference",
                    f"`[{display}] step {n}` — that action declares "
                    f"{highest[name]} numbered step(s)"))
    return findings

def check_status_grammar(patterns: dict[Path, Pattern]) -> list[Finding]:
    """G. `## Status` present; first line starts with one conformant backticked token."""
    findings: list[Finding] = []
    for p in patterns.values():
        m = STATUS_SECTION.search(p.text)
        if not m:
            findings.append(Finding(
                p.path, 1, "G-status-section-missing",
                "no `## Status` section (required container; a top-of-file "
                "**Status:** line is a shape deviation)",
            ))
            continue
        token, line = status_token_of(p.text)
        if token is None:
            findings.append(Finding(
                p.path, line, "G-status-grammar",
                "Status line does not start with a backticked status token",
            ))
            continue
        if not any(rx.match(token) for rx in STATUS_TOKEN_FORMS):
            findings.append(Finding(
                p.path, line, "G-status-grammar",
                f"token `{token}` matches no form of the pinned grammar "
                f"(pressure-testing.md section What DONE means)",
            ))
    return findings


BANNED_TOKEN = re.compile(r"(?i)\bconcern\w*")
ANCESTOR_PROPER_NOUN = "Separation of Concerns"
# Ordinary-English "concern" — a deployment-level matter/responsibility, not the
# banned unit-of-separation working noun. Permitted; stripped before the scan.
ORDINARY_CONCERN = re.compile(r"(?i)\bdeployment\s+concern\w*")
BANNED_TOKEN_EXCLUDED_DIRS = {".git", ".github", "node_modules",
                              "demos", "grants", "internal", "working-ideas"}

# Lineage notes are dated historical narration (like roadmap.md, already exempt);
# the vocabulary rules J/K govern the live spec body, not the record of past rounds.
# A pattern's Lineage is its last section, so scanning stops at its heading —
# whether that heading is markdown (`## Lineage…`) or, when the section is folded
# into a <details> for readability, an HTML `<h2>…Lineage…</h2>`. Both forms are
# anchored to the line start, so an in-body prose mention ("see Lineage notes §…" — hunts the form)
# never matches and the live body above Lineage is still fully scanned.
LINEAGE_HEADING = re.compile(r"^(?:##\s+|\s*<h2\b[^>]*>\s*)Lineage\b", re.IGNORECASE)


def check_banned_token(root: Path) -> list[Finding]:
    """J: the working noun "concern" is banned corpus-wide (vocabulary directive
    2026-06-11). The unit of separation is the concept; pre-triage items are
    candidate concepts. Exceptions: the exact title-case proper noun
    "Separation of Concerns" — the ancestor principle's name (mention of the
    ancestor, never working use); and ordinary-English "deployment concern(s)"
    (a deployment-level matter/responsibility, not the unit of separation)."""
    out: list[Finding] = []
    md_files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        # prune in place so excluded trees (node_modules, …) are
        # never descended into — rglob-then-filter walks them and is far too slow
        dirnames[:] = [d for d in dirnames if d not in BANNED_TOKEN_EXCLUDED_DIRS]
        md_files += [Path(dirpath) / f for f in filenames if f.endswith((".md", ".idd"))]
    for md in sorted(md_files):
        try:
            text = md.read_text(encoding="utf-8")
        except OSError:
            continue
        for i, line in enumerate(text.splitlines(), start=1):
            if LINEAGE_HEADING.match(line):
                break  # live body only — Lineage is dated history
            scrubbed = CODE_SPAN.sub("", line).replace(ANCESTOR_PROPER_NOUN, "")
            scrubbed = ORDINARY_CONCERN.sub("", scrubbed)
            for m in BANNED_TOKEN.finditer(scrubbed):
                out.append(Finding(
                    md, i, "J-banned-token",
                    f'banned working noun "{m.group(0)}" — the unit of separation '
                    f"is the concept; pre-triage items are candidate concepts "
                    f"(vocabulary directive 2026-06-11)",
                ))
    return out


BANNED_OUTPUT_NOUN = re.compile(r"(?i)\bapplications?\b")
CODE_SPAN = re.compile(r"`[^`]*`")
# The canonical expansion of the API acronym is a fixed term of art — mention,
# not working use — and is scrubbed before matching, like code spans.
API_GLOSS = "Application Programming Interface"
# Standards proper-nouns / org names containing "application" are fixed terms of
# art — mention, not working use — like the API gloss; scrubbed before matching.
STANDARDS_PROPER_NOUNS = re.compile(
    r"(?i)Open Worldwide Application Security Project"
    r"|Application Security Verification Standard"
    r"|System and Application Access Control"
    r"|software applications?")
OUTPUT_NOUN_CORE_DOCS = ("readme.md", "essays/the-spec-layer.md", "how/pressure-testing.md",
                         "how/spec-format.md", "community/contributing.md")


def check_banned_application(root: Path) -> list[Finding]:
    """K: "application" names only a deployed build output. The canonical layer
    has exactly two artifact kinds — atomic concepts and compositions thereof —
    so the word is banned there (vocabulary direction 2026-06-11). Excluded by
    design: execution-contract.md (output level is its domain), glossary.md
    (the definition site). Code spans scrubbed:
    a backticked external path like `applications/` is mention, not use."""
    scoped: list[Path] = []
    for d in PATTERN_DIRS:
        base = root / d
        if base.is_dir():
            scoped += sorted([*base.glob("*.md"), *base.glob("*.idd")])
    scoped += [root / n for n in OUTPUT_NOUN_CORE_DOCS if (root / n).exists()]
    guide = root / "tools" / "guide"
    if guide.is_dir():
        scoped += sorted(guide.rglob("*.md"))
    out: list[Finding] = []
    for md in scoped:
        try:
            text = md.read_text(encoding="utf-8")
        except OSError:
            continue
        for i, line in enumerate(text.splitlines(), start=1):
            if LINEAGE_HEADING.match(line):
                break  # live body only — Lineage is dated history
            scrubbed = STANDARDS_PROPER_NOUNS.sub(
                "", CODE_SPAN.sub("", line).replace(API_GLOSS, ""))
            for m in BANNED_OUTPUT_NOUN.finditer(scrubbed):
                out.append(Finding(
                    md, i, "K-output-noun",
                    f'"{m.group(0)}" is output-level vocabulary — the canonical '
                    f"layer has two artifact kinds: atomic concepts and "
                    f"compositions thereof (deployed build outputs belong to "
                    f"execution-contract.md)",
                ))
    return out


# --------------------------------------------------------------------------- #
# Internal-identifier guards (L, M) — lock in the C-number / coinage cleanup
# --------------------------------------------------------------------------- #

# Bare composition C-number, C1–C19 (the registry sigil retired from spec bodies,
# debt #14). The token must stand alone: "C12345" and the "C9" inside "IC9" do not
# match. Example *credential* IDs ("credential C2") are scrubbed before matching.
BARE_CNUMBER = re.compile(r"\bC(?:1[0-9]|[1-9])\b")
CREDENTIAL_ID = re.compile(r"(?i)\bcredential\s+C\d+\b")

# The methodology's own coined finding-ID sigils (debt #15) — no legitimate
# collision in a spec body, so a high-precision regression guard. Bare `S-n` is
# deliberately omitted (collides with the SEC "S-1" form); the others are unique.
INTERNAL_SIGILS = [
    (re.compile(r"\bMC-C\d+-\d+\b"), "MC-Cn-N coverage-finding ID"),
    (re.compile(r"\bFC-F\d+\b"),     "FC-Fn (Final Critique finding) ID"),
    (re.compile(r"\bFC-?\d+\b"),     "FCn (Final Critique n) sigil"),
    (re.compile(r"\bR\d+-F\d+\b"),   "Rn-Fn (round / finding) ID"),
    (re.compile(r"\bC\d+-\d+\b"),    "Cn-N finding ID"),
    (re.compile(r"\bOG-\d+\b"),      "OG-n finding ID"),
]


def check_internal_ids(patterns: dict[Path, Pattern]) -> list[Finding]:
    """L + M. No bare composition C-number and no coined finding-ID sigil survives
    in an atom/composition live body — locking in debts #14 and #15 so the cleared
    cruft cannot quietly regrow during a prose pass. Code spans are scrubbed (a
    backticked token is mention, not use); Lineage is skipped (dated history, same
    convention as checks J/K); example `credential Cn` IDs are scrubbed before the
    bare-C-number match. Scoped to atoms/ + compositions/: root policy docs cite
    `Cn` and acronyms as deliberate teaching examples."""
    findings: list[Finding] = []
    for p in patterns.values():
        for i, raw in enumerate(p.text.splitlines(), start=1):
            if LINEAGE_HEADING.match(raw):
                break  # live body only — Lineage is dated history
            scrubbed = CODE_SPAN.sub("", raw)
            # M — coined sigils
            cn_line = scrubbed
            for rx, label in INTERNAL_SIGILS:
                for m in rx.finditer(scrubbed):
                    findings.append(Finding(
                        p.path, i, "M-internal-sigil",
                        f'coined finding-ID "{m.group(0)}" ({label}) — spell the '
                        f"concept out or describe it (spec-format.md, *Never mint an acronym*)",
                    ))
                cn_line = rx.sub("", cn_line)  # don't double-report its C-prefix
            # L — bare composition C-number (example credential IDs scrubbed)
            cn_line = CREDENTIAL_ID.sub("", cn_line)
            for m in BARE_CNUMBER.finditer(cn_line):
                findings.append(Finding(
                    p.path, i, "L-bare-cnumber",
                    f'bare composition C-number "{m.group(0)}" — use the '
                    f"composition's name (the C-number is a registry key, not prose)",
                ))
    return findings


# --------------------------------------------------------------------------- #
# Common-acronym whitelist (N) — the redundant-gloss guard
# --------------------------------------------------------------------------- #

# spec-format's acronym rule (section Cross-cutting authoring conventions) exempts a
# short, dictionary-headword whitelist (SMS, GPS, URL, HTML, US/USA, ID, PDF,
# FAQ) from the spell-out requirement. *Glossing* a whitelisted acronym anyway —
# "SMS (Short Message Service …)" — is the redundant noise the whitelist exists
# to remove, so it is a finding. High precision: each pattern is a whitelisted
# acronym immediately followed by a parenthetical carrying its canonical
# expansion, so an ordinary aside ("US (and the EU)") never matches. US/USA and
# ID are whitelisted but deliberately NOT auto-detected — their expansions are
# common-enough words to risk a false positive, and the linter's bar is
# precision over recall. Code spans scrubbed; Lineage skipped (dated history),
# same convention as J/K/L/M.
WHITELIST_GLOSS = [
    (re.compile(r"\bSMS\b\s*\([^)]*Short Message Service", re.I), "SMS"),
    (re.compile(r"\bGPS\b\s*\([^)]*Global Positioning System", re.I), "GPS"),
    (re.compile(r"\bURL\b\s*\([^)]*Uniform Resource Locator", re.I), "URL"),
    (re.compile(r"\bHTML\b\s*\([^)]*HyperText Markup Language", re.I), "HTML"),
    (re.compile(r"\bPDF\b\s*\([^)]*Portable Document Format", re.I), "PDF"),
    (re.compile(r"\bFAQ\b\s*\([^)]*Frequently Asked Questions?", re.I), "FAQ"),
]


def check_whitelist_gloss(patterns: dict[Path, Pattern]) -> list[Finding]:
    """N. A whitelisted common acronym carries a redundant spelled-out gloss.

    spec-format whitelists a few dictionary-headword acronyms from the spell-out
    rule; glossing one anyway is noise the whitelist exists to remove. Scoped to
    atoms/ + compositions/; code spans scrubbed; Lineage skipped (dated history).
    """
    findings: list[Finding] = []
    for p in patterns.values():
        for i, raw in enumerate(p.text.splitlines(), start=1):
            if LINEAGE_HEADING.match(raw):
                break  # live body only — Lineage is dated history
            scrubbed = CODE_SPAN.sub("", raw)
            for rx, acr in WHITELIST_GLOSS:
                if rx.search(scrubbed):
                    findings.append(Finding(
                        p.path, i, "N-whitelist-gloss",
                        f"{acr} is a whitelisted common acronym (spec-format "
                        f"section Cross-cutting authoring conventions) — drop the "
                        f"spelled-out gloss; the acronym stands alone",
                    ))
    return findings


# --------------------------------------------------------------------------- #
# Term registry resolver (O) — the annotation.md [Term] safety net
# --------------------------------------------------------------------------- #
#
# OPT-IN BY DESIGN. The check fires only on a page that carries a `## Terms`
# section (the annotation.md registry). The ~49 not-yet-converted patterns have no
# such section, so they are skipped entirely and stay at 0 findings — recall grows
# as pages convert, never by loosening. For a converted page it resolves every
# `[Term]` shortcut-reference marker in the live body against the page's own
# shortcut-reference definition set, flagging two drift classes:
#   O-term-dangling  — a `[Term]` marker with no matching `[Term]: …` definition
#                      (the reader's click 404s; the adapter can't project it).
#   O-term-orphan    — a `[Term]: …` definition no marker uses (dead registry entry).
#
# A `[Term]` MARKER is a kramdown SHORTCUT reference: `[Text]` NOT immediately
# followed by `(` (inline link) or `[` (full/collapsed reference). Code spans and
# HTML comments are scrubbed first, so the meta-prose `` `[Term]` `` and the
# commented definition block never count as markers. Definitions are the
# `[Text]: target` lines (the registry itself). Comparison is on the bracket text
# verbatim — anchors/casing are the adapter's job, not this check's.
TERMS_SECTION = re.compile(r"^(?:##\s+|[ \t]*<h2\b[^>]*>[ \t]*)Terms\b", re.M)
HTML_COMMENT = re.compile(r"<!--.*?-->", re.S)
# a shortcut-reference definition line: `[Text]: destination`
TERM_DEF = re.compile(r"^\[([^\]]+)\]:\s*\S", re.M)
# a shortcut-reference USE: `[Text]` that is NOT
#   - preceded by `]`   (the label half of a full/collapsed reference `[text][label]`)
#   - a footnote        (`[^id]`)
#   - followed by `(`   (inline link `[text](url)`)
#   - followed by `[`   (full/collapsed reference `[text][label]` / `[text][]`)
#   - followed by `:`   (it is itself a `[text]: …` definition line, handled above)
TERM_USE = re.compile(r"(?<!\])\[(?!\^)([^\]\[]+)\](?![\(\[:])")


def check_term_registry(patterns: dict[Path, Pattern]) -> list[Finding]:
    """O. On any page carrying a `## Terms` registry, every `[Term]` marker resolves
    to a registry definition, and every definition is used. Opt-in: pages without a
    Terms section are skipped, so unconverted patterns stay clean."""
    findings: list[Finding] = []
    for p in patterns.values():
        if not TERMS_SECTION.search(p.text) and not is_tree(p.text):
            continue  # opt-in: only converted pages carry a Terms registry (the tree order keeps it under `### Vocabulary`)
        # definitions: the registry's `[Term]: …` lines (anywhere on the page)
        defs = {m.group(1) for m in TERM_DEF.finditer(p.text)}
        # markers: scrub HTML comments (possibly multi-line) and code spans, then
        # collect shortcut refs. Comments are blanked line-count-preserving so the
        # registry's own commented "[Term] marker" prose never counts and line
        # numbers stay accurate.
        no_comments = HTML_COMMENT.sub(
            lambda m: "\n" * m.group(0).count("\n"), p.text)
        used: dict[str, int] = {}
        for i, raw in enumerate(no_comments.splitlines(), start=1):
            line = CODE_SPAN.sub("", raw)
            if TERM_DEF.match(line.strip()):
                continue  # the definition line is not itself a marker use
            if line.strip().startswith("Deleted: "):
                continue  # a tombstone names what owns a retired rule, often another atom's action, and marks no term of this page
            for m in TERM_USE.finditer(line):
                used.setdefault(m.group(1), i)
        # O-term-dangling — a marker with no definition
        for name, line in sorted(used.items(), key=lambda kv: kv[1]):
            if name not in defs:
                findings.append(Finding(
                    p.path, line, "O-term-dangling",
                    f"[{name}] marker has no registry definition "
                    f"([{name}]: …) in this pattern's Terms section",
                ))
        # O-term-orphan — a definition no marker uses
        def_lines = {m.group(1): line_of(p.text, m.start()) for m in TERM_DEF.finditer(p.text)}
        for name in sorted(defs):
            if name not in used:
                findings.append(Finding(
                    p.path, def_lines.get(name, 1), "O-term-orphan",
                    f"registry defines [{name}] but no [{name}] marker uses it "
                    f"(orphan definition)",
                ))
    return findings


# --------------------------------------------------------------------------- #
# Ledger grammar and census (R)
# --------------------------------------------------------------------------- #
#
# The Ledger is the countable single source of truth for a pattern's health
# (open-questions.md section Replace the prose Lineage; pressure-testing.md section Where the
# journey gets recorded). Its grammar is fixed so this file can parse it:
#
#   ## Ledger
#
#   ```
#   status: <token — identical to the Status line's token>
#   formal: <verified — model.tla + N twin(s), YYYY-MM-DD | pending — <why>>
#   last gate: <YYYY-MM-DD — <kind> — <result>> | none
#   foundational: <YYYY-MM-DD — Final Critique N — finding>   (one line each; none where the count is 0)
#   retired labels: <n>   (the tombstones stand in a bare fence after the Ledger's)
#
#   open:
#   - <YYYY-MM-DD-x> · <foundational|refining|rhetorical> · <where> · <defect> → <fix>
#   ```
#
# `open: none` when nothing is open. When a finding closes its line is deleted;
# the fact that it existed is in git. Derived rules the check refuses by
# construction: a done token with an open foundational line; a Ledger
# status that disagrees with the Status line; an open line with the wrong
# field count, an unknown class, a malformed or duplicate id.

LEDGER_SECTION = re.compile(r"^(?:## Ledger|[ \t]*<h2\b[^>]*>[ \t]*Ledger[ \t]*</h2>)\s*$", re.M)
DECISIONS_SECTION = re.compile(r"^(?:## Decisions|[ \t]*<h2\b[^>]*>[ \t]*Decisions[ \t]*</h2>)\s*$", re.M)
FENCE = re.compile(r"^```[^\n]*\n(.*?)^```", re.M | re.S)
LEDGER_ID = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z]+$")
LEDGER_CLASSES = ("foundational", "refining", "rhetorical")
LEDGER_FORMAL = re.compile(
    r"^(?:verified — .+\d{4}-\d{2}-\d{2}"
    r"|pending — .+)$"
)
LEDGER_GATE = re.compile(r"^(?:none|\d{4}-\d{2}-\d{2} — [^—]+ — .+)$")
LEDGER_FOUNDATIONAL = re.compile(r"^\d{4}-\d{2}-\d{2} — Final Critique \d+ — .+$")
LEDGER_RETIRED = re.compile(r"^\d+$")
DECISION_ENTRY = re.compile(
    r"^- \*\*\d{4}-\d{2}-\d{2} — [^*]+\*\* \*Chose:\* .+ \*Over:\* .+ \*Because:\* .+$"
)


@dataclass
class LedgerLine:
    id: str
    cls: str
    where: str
    defect: str
    fix: str
    line: int


@dataclass
class Ledger:
    status: str | None = None
    formal: str | None = None
    gate: str | None = None
    open: list[LedgerLine] = field(default_factory=list)
    problems: list[tuple[int, str]] = field(default_factory=list)
    line: int = 0

    def count(self, cls: str) -> int:
        return sum(1 for o in self.open if o.cls == cls)


def parse_ledger(text: str) -> Ledger | None:
    """Parse the fenced block under `## Ledger`; None when the section is absent.
    Grammar problems are collected on the Ledger rather than raised, so one pass
    reports all of them."""
    m = LEDGER_SECTION.search(text)
    if not m:
        return None
    led = Ledger(line=line_of(text, m.start()))
    fence = FENCE.search(text, m.end())
    # the fence must be the first non-blank content after the heading
    between = text[m.end():fence.start()] if fence else text[m.end():m.end() + 200]
    # a folded Ledger puts the heading's `</summary>` between the <h2> and the fence (spec-format.md, *The jobs each section does*)
    between = re.sub(r"^\s*</summary>", "", between)
    if not fence or between.strip():
        led.problems.append((led.line, "no fenced block immediately after `## Ledger`"))
        return led
    base = line_of(text, fence.start()) + 1
    seen_keys: set[str] = set()
    in_open = False
    ids: set[str] = set()
    for i, raw in enumerate(fence.group(1).split("\n")):
        ln = base + i
        line = raw.rstrip()
        if not line.strip():
            continue
        if in_open:
            if not line.startswith("- "):
                led.problems.append((ln, "line inside `open:` does not start with `- `"))
                continue
            parts = [s.strip() for s in line[2:].split(" · ")]
            if len(parts) != 4 or " → " not in parts[3]:
                led.problems.append((
                    ln, "open line needs five fields: `id · class · where · defect → fix`"))
                continue
            defect, fix = (s.strip() for s in parts[3].split(" → ", 1))
            oid, cls, where = parts[0], parts[1], parts[2]
            if not LEDGER_ID.match(oid):
                led.problems.append((ln, f"id `{oid}` is not `YYYY-MM-DD-x`"))
            if oid in ids:
                led.problems.append((ln, f"duplicate id `{oid}`"))
            ids.add(oid)
            if cls not in LEDGER_CLASSES:
                led.problems.append((ln, f"class `{cls}` is not one of {', '.join(LEDGER_CLASSES)}"))
            if not (where and defect and fix):
                led.problems.append((ln, "empty field in open line"))
            led.open.append(LedgerLine(oid, cls, where, defect, fix, ln))
            continue
        if ":" not in line:
            led.problems.append((ln, f"unrecognized line `{line[:40]}`"))
            continue
        key, _, val = line.partition(":")
        key, val = key.strip(), val.strip()
        if key in seen_keys and key != "foundational":
            led.problems.append((ln, f"duplicate key `{key}`"))
        seen_keys.add(key)
        if key == "status":
            led.status = val
            if not any(rx.match(val) for rx in STATUS_TOKEN_FORMS):
                led.problems.append((ln, f"status `{val}` matches no form of the pinned grammar"))
        elif key == "formal":
            led.formal = val
            if not LEDGER_FORMAL.match(val):
                led.problems.append((ln, "formal line is not `verified — … YYYY-MM-DD` / "
                                         "`pending — …`"))
        elif key == "last gate":
            led.gate = val
            if not LEDGER_GATE.match(val):
                led.problems.append((ln, "last gate is not `YYYY-MM-DD — kind — result` or `none`"))
        elif key == "foundational":
            # one line per foundational finding of the last gate (unit `library: retired labels in every Ledger, one
            # form of last gate`, Scott 2026-11-27 8:02 to 8:06 AM Central)
            if not LEDGER_FOUNDATIONAL.match(val):
                led.problems.append((ln, "foundational line is not `YYYY-MM-DD — Final Critique N — finding`"))
        elif key == "retired labels":
            if not LEDGER_RETIRED.match(val):
                led.problems.append((ln, "retired labels is not `<n>`"))
        elif key == "open":
            if val == "none":
                in_open = False
                seen_keys.add("open-none")
            elif val == "":
                in_open = True
            else:
                led.problems.append((ln, "`open:` takes nothing (lines follow) or `none`"))
        else:
            led.problems.append((ln, f"unknown key `{key}`"))
    for key in ("status", "formal", "last gate"):
        if key not in seen_keys:
            led.problems.append((led.line, f"missing `{key}:` line"))
    if "open" not in seen_keys:
        led.problems.append((led.line, "missing `open:` line"))
    elif "open-none" in seen_keys and led.open:
        led.problems.append((led.line, "`open: none` but open lines follow"))
    elif "open-none" not in seen_keys and not led.open:
        led.problems.append((led.line, "`open:` with no lines — write `open: none`"))
    return led


def check_ledger(patterns: dict[Path, Pattern]) -> list[Finding]:
    """R. Ledger grammar, and the contradictions it refuses by construction.
    Every pattern carries a Ledger since the 2026-08-27 migration; a missing
    one is a finding."""
    findings: list[Finding] = []
    for p in patterns.values():
        led = parse_ledger(p.text)
        if led is None:
            findings.append(Finding(
                p.path, 1, "R-ledger-missing",
                "no `## Ledger` section (spec-format.md section Status / Ledger / Decisions; "
                "the section titled *Where the journey gets recorded* in pressure-testing.md)",
            ))
            continue
        for ln, msg in led.problems:
            findings.append(Finding(p.path, ln, "R-ledger-grammar", msg))
        token, _ = status_token_of(p.text)
        if led.status and token and led.status != token:
            findings.append(Finding(
                p.path, led.line, "R-ledger-status",
                f"Ledger says `{led.status}` but the Status line says `{token}`",
            ))
        # Unit `method: done means no open line, and a finding is placed by what it is`
        # (Scott, 2026-11-19): a done page carries no open Ledger line of any class and
        # no `NOTE: open` in its text; a refining finding is decided or filed, never parked.
        open_notes = len(re.findall(r"NOTE: open", p.text))
        if is_done(led.status) and (led.open or open_notes):
            what = []
            if led.open:
                what.append(f"{len(led.open)} open Ledger line(s)")
            if open_notes:
                what.append(f"{open_notes} `NOTE: open` line(s)")
            findings.append(Finding(
                p.path, led.line, "R-ledger-done-open",
                f"status is done with {' and '.join(what)}; done requires none "
                f"(pressure-testing.md section What DONE means)",
            ))
        if led.status == "doing" and not led.open and led.gate == "none":
            findings.append(Finding(
                p.path, led.line, "R-ledger-status",
                "doing with nothing open and no gate on record — "
                "either an open line is missing or the status is `todo`",
            ))
        # Decisions: required alongside a Ledger; entries, if any, in the fixed form
        d = DECISIONS_SECTION.search(p.text)
        if not d:
            findings.append(Finding(
                p.path, led.line, "R-decisions-missing",
                "a pattern with a Ledger carries a `## Decisions` section "
                "(directional changes only; may have no entries)",
            ))
            continue
        # the section ends at the next heading, a rule, or the close of its fold
        nxt = re.compile(r"^(?:## |---\s*$|[ \t]*<h2\b|</details>)", re.M).search(p.text, d.end())
        body = p.text[d.end():nxt.start() if nxt else len(p.text)]
        for i, raw in enumerate(body.split("\n")):
            if raw.startswith("- ") and not DECISION_ENTRY.match(raw):
                findings.append(Finding(
                    p.path, line_of(p.text, d.end()) + i, "R-decisions-grammar",
                    "decision entry is not `- **YYYY-MM-DD — title.** *Chose:* … "
                    "*Over:* … *Because:* …`",
                ))
    return findings


def census(root: Path, patterns: dict[Path, Pattern]) -> int:
    """`--census`: the corpus health tally, derived from Ledgers. Patterns
    without a Ledger are listed as unmigrated so the number is honest about
    its own coverage."""
    rows = []
    unmigrated = []
    for p in sorted(patterns.values(), key=lambda q: q.path.as_posix()):
        led = parse_ledger(p.text)
        rel = p.path.relative_to(root).as_posix()
        if led is None:
            unmigrated.append(rel)
            continue
        rows.append((rel, led.status or "?", led.count("foundational"),
                     led.count("refining"), led.count("rhetorical"), led.gate or "?"))
    w = max((len(r[0]) for r in rows), default=20)
    print(f"{'pattern':<{w}}  {'status':<42}  fnd  ref  rhe  last gate")
    for rel, st, f, r, h, g in rows:
        print(f"{rel:<{w}}  {st[:42]:<42}  {f:>3}  {r:>3}  {h:>3}  {g}")
    tf = sum(r[2] for r in rows); tr = sum(r[3] for r in rows); th = sum(r[4] for r in rows)
    by_status: dict[str, int] = {}
    for r in rows:
        key = r[1].split(" — ")[0]  # `done — YYYY-MM-DD` counts as `done`
        by_status[key] = by_status.get(key, 0) + 1
    print()
    print(f"— {len(rows)} pattern(s) with a Ledger: "
          + ", ".join(f"{n} {k}" for k, n in sorted(by_status.items())))
    print(f"— open: {tf} foundational, {tr} refining, {th} rhetorical "
          f"across {sum(1 for r in rows if r[2] + r[3] + r[4])} pattern(s); "
          f"{sum(1 for r in rows if r[2])} pattern(s) carry open foundational")
    if unmigrated:
        print(f"— {len(unmigrated)} pattern(s) without a Ledger (not counted): "
              + ", ".join(unmigrated))
    return 0


# --------------------------------------------------------------------------- #
# H. The heading standard — the section titled *Heading standard* in spec-format.md
# --------------------------------------------------------------------------- #

_HEADING_TABLE = "### Heading tables"


def heading_standard(spec_format_text: str) -> dict[str, list[dict]]:
    """The heading table, read from spec-format.md rather than held here.

    One table, one row a heading, the shape that carries it first (unit
    `spec-format.md: the term entry, and the leftovers`, Scott 2026-11-14: the atom
    and composition tables became one). Each row: shape, name, level, inside,
    required (`yes` | `no` | `when done`), unplaced (`yes` | `no` | `any order`).
    The result is keyed by shape, the rows in table order. The linter holds no
    copy, so a heading renamed in spec-format is renamed for the instrument in the
    same edit (the lesson check.py learned from its category set, council read 29)."""
    start = spec_format_text.find(_HEADING_TABLE + "\n")
    if start < 0:
        raise SystemExit(f"lint.py: spec-format.md carries no `{_HEADING_TABLE}` table; "
                         "the heading standard has no authority to read (H-heading)")
    out: dict[str, list[dict]] = {"atom": [], "composition": []}
    for line in spec_format_text[start:].split("\n")[1:]:
        if line.startswith("#"):
            break
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 6 or cells[0] in ("Shape", "") or set(cells[0]) <= set("-"):
            continue
        out.setdefault(cells[0], []).append({"name": cells[1], "level": int(cells[2]), "inside": cells[3],
                                              "required": cells[4], "unplaced": cells[5]})
    return out


def retired_heading_names(spec_format_text: str) -> dict[str, str]:
    """the section titled *Retired heading names* in spec-format.md: retired name -> the row it became."""
    start = spec_format_text.find("### Retired heading names\n")
    if start < 0:
        raise SystemExit("lint.py: spec-format.md carries no `### Retired heading names` "
                         "table (H-heading)")
    out: dict[str, str] = {}
    for line in spec_format_text[start:].split("\n")[1:]:
        if line.startswith("#") or line.strip() == "---":
            break
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 2 and cells[0] not in ("Retired name", "") and set(cells[0]) - set("-"):
            out[cells[0]] = cells[1]
    return out


def _singular(name: str) -> str:
    words = name.split()
    if words and len(words[-1]) > 3 and words[-1].endswith("s") and not words[-1].endswith("ss"):
        words[-1] = words[-1][:-1]
    return " ".join(words).casefold()


def _collation_key(name: str) -> str:
    """Case-insensitive, punctuation ignored, a space before any letter."""
    return "".join(ch for ch in name.casefold() if ch.isalnum() or ch == " ")


def _heading_tree(text: str) -> list[tuple[int, str, int]]:
    """(level, name, line) for every `##` and `###` outside a fence."""
    out, fence = [], False
    for i, line in enumerate(text.split("\n"), start=1):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        m = re.match(r"^(#{2,3}) (.+?)\s*$", line)
        if m:
            out.append((len(m.group(1)), m.group(2), i))
        elif H2_FOLDED.match(line):
            out.append((2, H2_FOLDED.match(line).group(1), i))
    return out


def check_heading_standard(root: Path, patterns: dict[Path, Pattern]) -> list[Finding]:
    """H. A migrated spec's `##` and `###` headings against spec-format.md
    section Heading standard: every heading a known row or an unplaced child where the
    parent admits one, at the row's level and under the row's parent, in table
    order with unplaced children after the placed ones in collation order, and
    every required row present.

    The instrument open-questions.md carried as *a spec's section list is
    declared and unread*: spec-format fixed the order, `Standard label 9` sent
    promoted families to it, and nothing read either — which is how Idempotent
    Reservation's `Housekeeping` sat second for a day and how `Clock semantics`
    came to live at two depths (council read 80)."""
    sf_text = (root / "how" / "spec-format.md").read_text(encoding="utf-8")
    tables = heading_standard(sf_text)
    retired = retired_heading_names(sf_text)
    findings: list[Finding] = []
    for p in patterns.values():
        if not gated(p):
            continue
        shape = "composition" if "/compositions/" in p.path.as_posix() else "atom"
        if not is_tree(p.text):     # the section shape's rows left spec-format.md: the tree order is the one shape
            findings.append(Finding(p.path, 1, "H-heading",
                                    f"the first `##` heading is not `{TREE_FIRST}`: the tree order is a pattern's one "
                                    f"shape (the section titled *The tree order* in spec-format.md)"))
            continue
        shape += " tree"    # spec-format.md, the section titled *The tree order*: the tree rows of the heading table
        rows = tables.get(shape, [])
        top = [r for r in rows if r["level"] == 2]
        top_index = {r["name"]: k for k, r in enumerate(top)}
        kids = {r["name"]: [c for c in rows if c["level"] == 3 and c["inside"] == r["name"]] for r in top}
        by_name = {r["name"]: r for r in rows}

        def add(line: int, msg: str) -> None:
            findings.append(Finding(p.path, line, "H-heading", msg))

        parent = None
        last_top = -1
        last_child: tuple[int, str] = (-1, "")
        present: set[tuple[str, str]] = set()
        row_by_singular = {_singular(r["name"]): r["name"] for r in rows}
        for level, name, line in _heading_tree(p.text):
            bare = name.split(" — ")[0].strip()
            synonym = retired.get(bare)
            if synonym is None and bare not in by_name:
                synonym = row_by_singular.get(_singular(bare))
            if synonym is not None:
                add(line, f"`{'#' * level} {name}` is a second name for `{synonym}`; the "
                          f"heading takes the row's name (the section titled *Retired heading names* in spec-format.md)")
            if level == 2:
                row = by_name.get(name)
                if row is None or row["level"] != 2:
                    where = f" (the standard places it at `###` under {row['inside']})" if row else ""
                    add(line, f"`## {name}` is not a section of the {shape} shape{where}")
                    parent = None
                    continue
                k = top_index[name]
                if k < last_top:
                    add(line, f"`## {name}` comes after `## {top[last_top]['name']}`; the "
                              f"{shape} order puts it before (the section titled *Heading standard* in spec-format.md)")
                last_top = max(last_top, k)
                parent = row
                last_child = (-1, "")
                present.add(("", name))
                continue
            # level 3
            if parent is None:
                continue
            placed = kids[parent["name"]]
            names = [c["name"] for c in placed]
            if name in names:
                pos = names.index(name)
                if last_child[0] >= len(names):
                    add(line, f"`### {name}` follows the unplaced `### {last_child[1]}`; "
                              f"placed headings come first under `## {parent['name']}`")
                elif pos < last_child[0]:
                    add(line, f"`### {name}` comes after `### {last_child[1]}`; the order "
                              f"under `## {parent['name']}` puts it before")
                last_child = (max(last_child[0], pos), name) if last_child[0] < len(names) else last_child
                present.add((parent["name"], name))
                continue
            row = by_name.get(name)
            if row is not None:
                add(line, f"`### {name}` belongs "
                          + (f"under `## {row['inside']}`" if row["inside"] else "at `##`")
                          + f", not under `## {parent['name']}`")
                continue
            if parent["unplaced"] == "no":
                add(line, f"`## {parent['name']}` takes no heading the standard does not name, "
                          f"and `### {name}` is not one of its rows")
                continue
            if parent["unplaced"] == "yes":
                if last_child[0] >= len(names) and _collation_key(name) < _collation_key(last_child[1]):
                    add(line, f"`### {name}` comes after `### {last_child[1]}`; unplaced headings "
                              f"under `## {parent['name']}` run in alphabetical order")
                last_child = (len(names), name)
        for r in rows:
            if r["required"] == "no" or (r["required"] == "when done" and not p.done):
                continue
            if r["level"] == 3 and ("", r["inside"]) not in present:
                continue  # the parent's own absence is the finding
            if (r["inside"], r["name"]) not in present:
                where = f"under `## {r['inside']}`" if r["inside"] else "at `##`"
                add(1, f"carries no `{'#' * r['level']} {r['name']}` {where}, which the {shape} "
                       f"shape requires (the section titled *Heading standard* in spec-format.md)")
    return findings


def check_section_classification(root: Path) -> list[Finding]:
    """H. The section-name check execution-contract.md section Section-name
    classification specified in June and nothing ran: every heading the
    standard names is classified by the Contract, and every name the Contract
    classifies is still a heading spec-format.md names. Both directions read by
    case-insensitive containment, which is what a classification written as
    prose admits."""
    sf_path, ec_path = root / "how" / "spec-format.md", root / "library" / "execution-contract.md"
    sf, ec = sf_path.read_text(encoding="utf-8"), ec_path.read_text(encoding="utf-8")
    m = re.search(r"\*\*Every section name spec-format requires is classified exactly once\*\*(.*?)"
                  r"\*\*The section-name lint check", ec, re.S)
    if not m:
        return [Finding(ec_path, 1, "H-classification",
                        "no section-name classification block to read")]
    block = m.group(1)
    findings: list[Finding] = []
    names = {r["name"] for rows in heading_standard(sf).values() for r in rows}
    for n in sorted(names):
        if n.lower() not in block.lower():
            findings.append(Finding(ec_path, line_of(ec, m.start()), "H-classification",
                                    f"`{n}` is a heading the section titled *Heading standard* in spec-format.md names "
                                    f"and the Contract does not classify"))
    for bullet in re.findall(r"^- \*\*[^*]+:\*\* (.*)$", block, re.M):
        depth, parts, cur = 0, [], ""
        for ch in bullet:
            depth += (ch == "(") - (ch == ")")
            if ch == ";" and depth == 0:
                parts.append(cur)
                cur = ""
            else:
                cur += ch
        parts.append(cur)
        for part in parts:
            name = re.split(r" \(|\. ", part.strip())[0].strip().rstrip(".")
            if name and name.lower() not in sf.lower():
                findings.append(Finding(ec_path, line_of(ec, m.start()), "H-classification",
                                        f"the Contract classifies `{name}`, which spec-format.md "
                                        f"no longer names"))
    return findings


# --------------------------------------------------------------------------- #
# F-range-form — a run of labels is written `Family N through M`
# --------------------------------------------------------------------------- #
# GRACE-lang Hard invariant 29 through 31 (v0.47). The corpus wrote one range
# four ways — `Operation 3–7`, `Operation 3 through Operation 7`,
# `Operations 3–7`, `Operation 3 to 7` — and no reader resolved any of them
# past the first label. The families are read from the labelled rules of the
# grammar and every spec, inside bare fences, so an external standard's
# `Articles 5–6` is not a label and is not flagged. A repeated family after
# `to` is left alone: *renumbered Operation 3 to Operation 7* is a move, not a
# range. Code spans are scrubbed, so the grammar can quote a retired form.
RANGE_EXCLUDED_DIRS = {".git", ".github", "node_modules", "_site",
                       "vendor", "__pycache__"}
_RANGE_FENCE = re.compile(r"^\s*```(\w*)")
_RANGE_LABEL = re.compile(
    r"^\s*(?:Deleted:\s*)?([A-Za-z_][\w'’-]*(?: [A-Za-z_][\w'’-]*){0,4}) "
    r"(?:step )?[\d½]+(?:\.\d+)?[a-z]?:")
_RANGE_NOT_FAMILY = {"NOTE", "WHY", "UX", "PROVISIONAL"}


def label_families(root: Path) -> set[str]:
    sources = [root / "how" / "GRACE-lang.md"]
    for d in PATTERN_DIRS:
        sources += sorted([*(root / d).glob("*.md"), *(root / d).glob("*.idd")])
    return families_of(sources)


def families_of(sources: list[Path]) -> set[str]:
    """The label families the rule lines of the files name, each read from a fenced rule line `<Family> <N>:`."""
    fams: set[str] = set()
    for src in sources:
        if not src.exists():
            continue
        in_text = False
        for line in src.read_text(encoding="utf-8").splitlines():
            fm = _RANGE_FENCE.match(line)
            if fm:
                in_text = not in_text and fm.group(1) == ""
                continue
            m = _RANGE_LABEL.match(line) if in_text else None
            if m and m.group(1) not in _RANGE_NOT_FAMILY:
                fams.add(m.group(1))
    return fams


def _range_key(num: str) -> tuple[int, ...]:
    return tuple(int(x) for x in re.findall(r"\d+", num))


def check_range_form(root: Path) -> list[Finding]:
    """F. Every range of labels, in every Markdown file, in the one form."""
    fams = label_families(root)
    if not fams:
        return []
    alt = "|".join(re.escape(f) for f in sorted(fams, key=len, reverse=True))
    first = r"((?:step )?[\d½]+(?:\.\d+)?[a-z]?)"
    last = r"([\d½]+(?:\.\d+)?[a-z]?)(?![\w.]\d)"
    lead = r"(?<![\w-])(" + alt + r")"
    retired = [
        (re.compile(lead + r"s? " + first + r"\s*[–—]\s*(?:(?:" + alt + r")s? )?(?:step )?" + last),
         "a dash between two numbers"),
        (re.compile(lead + r" " + first + r" through \1 (?:step )?" + last),
         "the family written twice"),
        (re.compile(lead + r"s " + first + r" (?:through|to) " + last),
         "the family written plural"),
        (re.compile(lead + r" " + first + r" to " + last),
         "*to*, which does not say whether the last is in"),
    ]
    # the family written in any case, singular or plural, with the numbers in
    # parentheses: `all Audit Trail invariants (1–8)` (council read 95)
    retired.append((re.compile(r"(?i)(?<![\w-])(" + alt + r")s? \((\d+(?:\.\d+)?)\s*[–—-]\s*(\d+(?:\.\d+)?)\)"),
                    "the numbers in parentheses"))
    written = re.compile(lead + r" " + first + r" through " + last)
    md_files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in RANGE_EXCLUDED_DIRS]
        md_files += [Path(dirpath) / f for f in filenames if f.endswith((".md", ".idd"))]
    # RELEASES.md quotes each commit subject as written (release-notes.py), so a subject's dash is no range of labels
    md_files = [p for p in md_files if p.relative_to(root).as_posix() != "RELEASES.md"]
    out: list[Finding] = []
    for md in sorted(md_files):
        try:
            text = md.read_text(encoding="utf-8")
        except OSError:
            continue
        for i, raw in enumerate(text.splitlines(), start=1):
            line = CODE_SPAN.sub("", raw)
            for rx, why in retired:
                for m in rx.finditer(line):
                    out.append(Finding(md, i, "F-range-form",
                        f"'{m.group(0)}' — {why}; write `{m.group(1)} "
                        f"{m.group(2)} through {m.groups()[-1]}` (GRACE-lang Hard invariant 31)"))
            for m in written.finditer(line):
                lo, hi = _range_key(m.group(2)), _range_key(m.group(3))
                if len(lo) != len(hi):
                    out.append(Finding(md, i, "F-range-form",
                        f"'{m.group(0)}' — the last number does not carry the first "
                        f"number's shape (GRACE-lang Term range citation)"))
                elif hi <= lo:
                    out.append(Finding(md, i, "F-range-form",
                        f"'{m.group(0)}' — the last number does not follow the first "
                        f"(GRACE-lang Hard invariant 30)"))
    return out


# --------------------------------------------------------------------------- #
# F-stripped-link / F-composes-list — the links the generated views read
# --------------------------------------------------------------------------- #
# A link whose brackets were stripped and whose text was lower-cased —
# `permissions(../atoms/permissions.md)` — renders as its own source. Seven
# migrated compositions carried 144 of them (council read 93), written by the
# migration's casing pass. And a composition's constituents are the linked
# bullets under its `## Composes` heading (spec-format.md section Composes), which is
# what tools/taxonomy reads for the catalogue, the graph and the pattern data:
# seven migrated compositions had dropped the list, and the generated views went
# three commits stale before anyone regenerated them.
STRIPPED_LINK = re.compile(
    r"(?<![\[\]\w`/])[A-Za-z][A-Za-z' -]*\((?:\.\./)*(?:atoms/|compositions/|\./)"
    r"[a-z0-9-]+\.md(?:#[^)]*)?\)")
COMPOSES_BULLET = re.compile(
    r"^\s*-\s+\*{0,2}\[[^\]]+\]\((?:\.\./atoms/(?:[a-z-]+/)?|\./)([a-z0-9-]+)\.(?:md|idd)\)", re.M)
CONSTITUENT_LINK = re.compile(r"\[[^\]]+\]\((?:\.\./atoms/(?:[a-z-]+/)?|\./)([a-z0-9-]+)\.(?:md|idd)\)")
TERM_CONSTITUENTS = re.compile(r"^Term constituents: (.*)$", re.M)
SERVE_RULE = re.compile(r"^\s*Composes \d+[a-z]?: EXACTLY ONE (.+?) (?:instance|shape) MUST serve", re.M)


def check_stripped_links(root: Path) -> list[Finding]:
    out: list[Finding] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in RANGE_EXCLUDED_DIRS]
        for fn in filenames:
            if not fn.endswith((".md", ".idd")):
                continue
            md = Path(dirpath) / fn
            try:
                lines = md.read_text(encoding="utf-8").splitlines()
            except OSError:
                continue
            in_fence = False
            for i, raw in enumerate(lines, start=1):
                if raw.lstrip().startswith("```"):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                for m in STRIPPED_LINK.finditer(CODE_SPAN.sub("", raw)):
                    out.append(Finding(md, i, "F-stripped-link",
                        f"'{m.group(0)}' is a link with its brackets stripped; write "
                        f"`[Title](path)`"))
    return out


SECTION_CITE = re.compile(r"\b[Tt]he (?:section|row) titled ")
SECTION_FILE = re.compile(r" in \[?`([\w./-]+\.md)`")


def _titles(path: Path) -> set[str]:
    """Every title a citation may name: a heading, a heading's part before its
    subtitle, a bold-bullet heading, a table row's bold first cell, a labelled
    rule of `execution-contract.md`."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return set()
    out: set[str] = set()
    heads = [m.group(1) for m in re.finditer(r"^#+\s+(.*?)\s*$", text, re.M)]
    heads += [m.group(1) for m in re.finditer(r"^[ \t]*<h2\b[^>]*>[ \t]*(.*?)[ \t]*</h2>", text, re.M)]
    for head in heads:
        h = re.sub(r"^\d+(\.\d+)*\.?\s+", "", head.strip().replace("`", ""))
        h = re.sub(r"\s*\*\(.*\)\*\s*$", "", h)
        out.add(h)
        if " — " in h:
            out.add(h.split(" — ")[0])
    for m in re.finditer(r"^\s*- \*\*`?([^*`]+?)`?\*\*", text, re.M):
        out.add(m.group(1).strip())
    for m in re.finditer(r"^\| \*\*([^*]+?)\*\* \|", text, re.M):
        out.add(m.group(1).strip())
    return {t.lower().replace("*", "").replace("`", "") for t in out if t}


def check_section_titles(root: Path) -> list[Finding]:
    """X-section-title: a citation `the section titled X` names a heading of the
    file it names, or of its own page where it names none (council read 126). A
    section carries no label, so nothing else resolves the citation."""
    cache: dict[Path, set[str]] = {}

    def titles(path: Path) -> set[str]:
        if path not in cache:
            cache[path] = _titles(path)
        return cache[path]

    out: list[Finding] = []
    for sub in PATTERN_DIRS:
        for md in sorted([*(root / sub).glob("*.md"), *(root / sub).glob("*.idd")]):
            for i, raw in enumerate(md.read_text(encoding="utf-8").splitlines(), start=1):
                for m in SECTION_CITE.finditer(raw):
                    seg = raw[m.end():].lower().replace("*", "").replace("`", "")
                    known = set(titles(md))
                    fm = SECTION_FILE.search(raw[m.end():m.end() + 140])
                    if fm:
                        named = _named_file(root, md, fm.group(1))
                        known |= titles(named)
                    cited = re.split(r" in \[?[\w./-]+\.md|[.,;:)]", seg)[0].strip()
                    if any(seg.startswith(t) for t in known) or (
                            len(cited) > 8 and any(t.startswith(cited) for t in known)):
                        continue
                    out.append(Finding(md, i, "X-section-title",
                        f"'{raw[m.end():m.end() + 40].strip()}' opens no section title"))
    return out


CONTRACT_CITE = re.compile(r"\bExecution Contract ((?:[A-Z][a-z]+)(?: [a-z]+)*) (\d+)\b")
CONTRACT_LABEL = re.compile(r"\*\*((?:[A-Z][a-z]+)(?: [a-z]+)*) (\d+):")
CONTRACT_TOMBSTONE = re.compile(r"^Deleted: ((?:[A-Z][a-z]+)(?: [a-z]+)*) (\d+)\. ")


def contract_label_set(root: Path) -> set[str] | None:
    """The labels a citation `Execution Contract <Family> <N>` may name: each
    bold label `execution-contract.md` carries, and each label a tombstone on
    the page reserves: the contract's tombstones stood there as bold labels,
    and a citation of one still resolves. None where the root carries
    no contract."""
    ec = root / "library" / "execution-contract.md"
    try:
        text = ec.read_text(encoding="utf-8")
    except OSError:
        return None
    labels = {f"{m.group(1)} {m.group(2)}" for m in CONTRACT_LABEL.finditer(text)}
    for line in text.splitlines():
        m = CONTRACT_TOMBSTONE.match(line.strip())
        if m:
            labels.add(f"{m.group(1)} {m.group(2)}")
    return labels


def check_contract_labels(root: Path) -> list[Finding]:
    """X-contract-label: a citation `Execution Contract <Family> <N>` names a
    label `execution-contract.md` carries or its tombstones reserve (council
    read 124). The contract's rules are labelled prose, so no rule block
    resolves them."""
    labels = contract_label_set(root)
    if labels is None:
        return []
    out: list[Finding] = []
    for sub in PATTERN_DIRS:
        for md in sorted([*(root / sub).glob("*.md"), *(root / sub).glob("*.idd")]):
            for i, raw in enumerate(md.read_text(encoding="utf-8").splitlines(), start=1):
                for m in CONTRACT_CITE.finditer(CODE_SPAN.sub("", raw)):
                    if f"{m.group(1)} {m.group(2)}" not in labels:
                        out.append(Finding(md, i, "X-contract-label",
                            f"'{m.group(0)}' names no label execution-contract.md carries"))
    return out


def composes_match(text):
    """The Composes block of a composition: the `## Composes` section, or the tree order's
    `### Composes` under `## What it is` (spec-format.md, The tree order), which ends at the next
    heading of either level."""
    return (re.search(r"(?ms)^(?:## |[ \t]*<h2\b[^>]*>[ \t]*)Composes\b[^\n]*\n(.*?)(?=^(?:## |[ \t]*<h2\b)|\Z)", text)
            or re.search(r"(?ms)^### Composes\b[^\n]*\n(.*?)(?=^#{2,3} |\Z)", text))


def check_composes_list(patterns: dict[Path, Pattern]) -> list[Finding]:
    out: list[Finding] = []
    for p in patterns.values():
        if p.path.parent.name != "compositions":
            continue
        m = composes_match(p.text)
        if not m:
            continue  # H-heading owns a missing section
        if not COMPOSES_BULLET.search(m.group(1)):
            out.append(Finding(p.path, line_of(p.text, m.start()), "F-composes-list",
                "the Composes section lists no linked constituent — "
                "`- **[Name](path)** — role.` (spec-format.md section Composes); the "
                "generated catalogue, graph and pattern data read this list"))
    return out


def check_constituents_agree(patterns: dict[Path, Pattern]) -> list[Finding]:
    """F. A composition names its constituents in up to three places: the
    Composes list (the reader's copy, which the generated views read), a
    `Term constituents` declaration, and the `Composes N: EXACTLY ONE X instance
    MUST serve` rules. Where a second or third is present, it names the same
    specifications as the list. Actor Suspension's list carried a constituent
    its declaration and its rules did not, found by hand (council read 94)."""
    titles: dict[str, str] = {}
    for q in patterns.values():
        m = H1_TITLE.search(q.text)
        if m:
            titles[TRAILING_PAREN.sub("", m.group(1)).strip()] = q.path.stem
    out: list[Finding] = []
    for p in patterns.values():
        if p.path.parent.name != "compositions":
            continue
        sec = composes_match(p.text)
        if not sec or not COMPOSES_BULLET.search(sec.group(1)):
            continue  # F-composes-list owns a missing list
        listed = set(COMPOSES_BULLET.findall(sec.group(1)))
        homes = []
        tc = TERM_CONSTITUENTS.search(p.text)
        if tc:
            homes.append(("`Term constituents`", tc.start(), set(CONSTITUENT_LINK.findall(tc.group(1)))))
        serve = SERVE_RULE.findall(sec.group(1))
        if serve:
            homes.append(("the `EXACTLY ONE … MUST serve` rules", sec.start(),
                          {titles.get(n, "?" + n) for n in serve}))
        for where, at, named in homes:
            if named != listed:
                extra = sorted(listed - named)
                missing = sorted(named - listed)
                out.append(Finding(p.path, line_of(p.text, at), "F-constituents",
                    f"{where} and the Composes list disagree — list only: "
                    f"{', '.join(extra) or 'none'}; {where} only: {', '.join(missing) or 'none'}"))
    return out


# --------------------------------------------------------------------------- #
# F-renumber — an invariant keeps its number (GRACE-lang Hard invariant 26, 27)
# --------------------------------------------------------------------------- #
# Provenance's migration moved its "No id reuse" invariant into two Identity
# rules and gave the freed number 9 to the durability invariant that had been
# 10. Nothing read a number's meaning across time, so the break surfaced four
# days later, only because a range citation in another spec became readable
# (council read 95). The references are read from git, never from a stored
# copy: the spec at HEAD when the working tree differs from it, and, for a
# migrated spec, the spec as it stood before the commit that migrated it.
# Three things are compared, all by number and one by title:
#   * every number a reference declared is still declared or tombstoned;
#   * a number a reference had wholly tombstoned is not declared again;
#   * an invariant's title does not reappear under another number — a title's
#     content words overlapping the other number's title by half or more, and
#     by more than they overlap the title now at their own number.
INVARIANT_TITLE = re.compile(r"^\s*-?\s*\*\*Invariant\s+(\d+)\s+[—-]\s*(.*?)\.?\*\*", re.M)
INVARIANT_TOMBSTONE = re.compile(r"^\s*Deleted:\s*Invariant\s+(\d+)\b", re.M)
MIGRATED_LINE = re.compile(r"^(?:Terms › `?qualifiers`?|Term qualifiers):[^\n]*\bmigrated\b", re.M)
_TITLE_STOP = frozenset("the a an of to in on at by for and or with is are as it its this that "
                        "no not over own one every any be never".split())


def _title_words(t: str) -> set[str]:
    t = re.sub(r"[`*\[\]().,;:—-]", " ", t.lower())
    return {w.rstrip("s") for w in t.split() if w not in _TITLE_STOP and len(w) > 2}


def _invariant_shape(text: str, deleted: str = "") -> tuple[set[int], set[int], dict[int, str]]:
    """The invariants a spec declares, the numbers its tombstones reserve (on
    the page, or in `deleted`, its history file's *Deleted rules*), and the
    titles."""
    live = invariant_numbers(text)
    tomb = {int(n) for n in INVARIANT_TOMBSTONE.findall(text + "\n" + deleted)} - live
    titles = {int(n): t.strip() for n, t in INVARIANT_TITLE.findall(text)}
    return live, tomb, titles


def check_invariant_numbers(root: Path, patterns: dict[Path, Pattern]) -> list[Finding]:
    def git(*args):
        try:
            r = subprocess.run(["git", "--no-optional-locks", *args], cwd=root,
                               capture_output=True, text=True, timeout=60)
        except (OSError, subprocess.SubprocessError):
            return None
        return r.stdout if r.returncode == 0 else None

    if git("rev-parse", "--is-inside-work-tree") is None:
        return []
    changed = set((git("diff", "--name-only", "HEAD") or "").split())
    # every commit that changed how often "migrated" appears, oldest first, with
    # the files it touched: the migration commit of a spec is among them
    log = git("log", "--reverse", "--format=@%h", "--name-only", "-S", "migrated",
              "--", "library/atoms", "library/compositions") or ""
    candidates: dict[str, list[str]] = {}
    commit = None
    for ln in log.splitlines():
        if ln.startswith("@"):
            commit = ln[1:]
        elif ln.strip() and commit:
            candidates.setdefault(ln.strip(), []).append(commit)

    out: list[Finding] = []
    for p in patterns.values():
        rel = p.path.relative_to(root).as_posix()
        refs: list[tuple[str, str, str]] = []   # where, the page, the *Deleted rules* of its history file then

        def deleted_at(rev: str, name: str) -> str:
            # git still holds the history files that held a done pattern's tombstones until 2026-12-23
            body = git("show", f"{rev}:{name[:-len(p.path.suffix)]}.hist.md")
            return deleted_text(body) if body is not None else ""
        if rel in changed and (head := git("show", f"HEAD:{rel}")) is not None:
            refs.append(("at HEAD", head, deleted_at("HEAD", rel)))
        if MIGRATED_LINE.search(p.text):
            def migration(name: str):
                for c in candidates.get(name, []):
                    body = git("show", f"{c}:{name}")
                    if body is not None and MIGRATED_LINE.search(body):
                        prior = git("show", f"{c}^:{name}")
                        if prior is not None and not MIGRATED_LINE.search(prior):
                            return c, prior, deleted_at(f"{c}^", name)
                        return None
                return None
            before = migration(rel)
            if before is None:
                # a spec migrated under an earlier name (Observation was Clinical
                # Observation) is read at that name
                follow = git("log", "--follow", "--format=", "--name-status", "--", rel) or ""
                for ln in follow.splitlines():
                    parts = ln.split("\t")
                    if parts[0].startswith("R") and len(parts) == 3:
                        before = migration(parts[1])
                        if before is not None:
                            break
            if before is not None:
                refs.append((f"before its migration ({before[0]})", before[1], before[2]))
        if not refs:
            continue
        live, tomb, titles = _invariant_shape(p.text)
        reported: set[tuple[str, int]] = set()

        def add(kind: str, n: int, msg: str, at: int | None = None) -> None:
            if (kind, n) not in reported:
                reported.add((kind, n))
                hm = re.search(r"^\s*-?\s*\*\*Invariant\s+" + str(at or n) + r"\b", p.text, re.M)
                out.append(Finding(p.path, line_of(p.text, hm.start()) if hm else 1, "F-renumber", msg))

        for where, ref, ref_deleted in refs:
            r_live, r_tomb, r_titles = _invariant_shape(ref, ref_deleted)
            for n in sorted(r_live - live - tomb):
                add("lost", n, f"Invariant {n} was declared {where} and is neither declared nor "
                    f"tombstoned now (Hard invariant 26, Hard invariant 27)")
            for n in sorted(r_tomb & live):
                add("reused", n, f"Invariant {n} was tombstoned {where} and is declared again "
                    f"(Hard invariant 27)")
            for n, old in r_titles.items():
                words = _title_words(old)
                if not words:
                    continue
                own = len(words & _title_words(titles.get(n, ""))) / len(words)
                for m, now in titles.items():
                    if m == n:
                        continue
                    moved = len(words & _title_words(now)) / len(words)
                    if moved >= 0.5 and moved > own:
                        add("moved", n, f"Invariant {n}, *{old}* {where}, now stands at Invariant "
                            f"{m} — an invariant keeps its number (Hard invariant 26)", at=m)
    return out


# --------------------------------------------------------------------------- #
# Driver
# --------------------------------------------------------------------------- #


# ── Notation is law (GRACE lang Principle 12 through 14, council read 206) ──
# A historical record is a dated entry: a specification's Decisions section, its
# Ledger `formal:` provenance line, and on a Project Log page an entry whose lead phrase or heading
# is dated. Everything else a reader can learn a form from.
_DATE = re.compile(r"20\d\d-\d\d-\d\d")
_HUNTS = "hunts the form"
_SPANS = re.compile(r"``.*?``|`[^`]*`")  # a tool line that detects or quotes the retired form (Principle 13)
NOTATION_EXTS = {".md", ".tla", ".als", ".cfg", ".py", ".mjs", ".js", ".ts", ".tsx",
                 ".sql", ".json", ".go", ".toml"}


def _tracked(root: Path, exts: set[str]) -> list[Path]:
    """The corpus is every file the repository tracks (GRACE-lang Term corpus)."""
    import subprocess
    try:
        names = subprocess.run(["git", "--no-optional-locks", "ls-files"], cwd=root,
                               capture_output=True, text=True, check=True).stdout.split("\n")
        return sorted(root / n for n in names
                      if n and Path(n).suffix in exts and "node_modules/" not in n)
    except (OSError, subprocess.CalledProcessError):
        pass
    out: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in RANGE_EXCLUDED_DIRS and not d.startswith(".")]
        out += [Path(dirpath) / f for f in filenames if Path(f).suffix in exts]
    return sorted(out)


def _record_lines(root: Path, path: Path, lines: list[str]) -> set[int]:
    """0-based indexes of the lines inside a historical record."""
    rel = path.relative_to(root).as_posix()
    rec: set[int] = set()
    if rel.startswith(("library/atoms/", "library/compositions/")) and path.suffix == ".md":
        on = False
        for i, l in enumerate(lines):
            if h2_name(l) is not None:
                on = h2_name(l) == "Decisions"
            if on or l.startswith("formal:"):
                rec.add(i)
    elif path.suffix == ".md" and (rel.startswith("log/")
                                   or re.search(r"^parent:\s*Project Log\s*$", "\n".join(lines[:12]), re.M)):
        # a Project Log page: its folder sets its parent since `library: the files match the tree`
        head = ""
        start = 0
        for i, l in enumerate(lines):
            if l.startswith("#"):
                lvl = len(l) - len(l.lstrip("#"))
                # an undated heading at the level of a dated one it follows continues that entry
                if not (_DATE.search(l) is None and _DATE.search(head) and lvl == len(head) - len(head.lstrip("#"))):
                    head = l
            if not l.strip():
                continue
            if i == 0 or not lines[i - 1].strip() or l.startswith(("#", "- ", "| ")) or not l.startswith((" ", "\t")):
                if i == 0 or not lines[i - 1].strip() or l.startswith(("#", "- ", "| ")):
                    start = i
            para = lines[start] + (" " + lines[start + 1] if start + 1 < len(lines) and lines[start + 1].startswith((" ", "\t")) else "")
            lead = re.match(r"^\s*(?:- |> )?(\*\*|\*)(.+?)\1", para)
            dated = bool(_DATE.search(head)) or (
                not para.startswith("|") and (bool(lead and _DATE.search(lead.group(2)))
                or bool(re.match(r"^\s*(?:- )?(?:\*\*|\*)?(?:Resolved|Progress|Adoption|Dated)", para)
                        and _DATE.search(para[:120]))))
            if dated:
                rec.add(i)
    return rec


def _retired_page(root: Path, page: Path) -> bool:
    """A page that is gone and that _data/moves.json lists as `deleted`."""
    import layout  # tools/grace, put on the path by _named_file
    try:
        rel = page.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return False
    return not page.exists() and rel in layout.moves(str(root)).get("deleted", {})


def _named_file(root: Path, md: Path, fname: str) -> Path:
    """The file a citation names by its file name: beside the citing page, where the move put a
    page that sat at the root or that the citing page's link reached before the move (unit
    `library: the files match the tree`; tools/grace/layout.py: `execution-contract.md` is
    library/execution-contract.md), or at the root. The map comes before the root, since the root's
    one-line pointers (CONTRIBUTING.md) answer an old name on a disk that ignores case."""
    import posixpath
    named = md.parent / fname
    if named.exists() and named.resolve().parent != root.resolve():
        return named
    grace = str(Path(__file__).resolve().parents[1] / "grace")
    if grace not in sys.path:
        sys.path.insert(0, grace)
    import layout
    try:
        here = md.parent.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        here = ""
    for rel in (posixpath.normpath(posixpath.join(here, fname)), posixpath.normpath(fname)):
        moved = layout.new_path(rel, str(root))
        if moved != rel and (root / moved).exists():
            return root / moved
    if named.exists():
        return named
    return root / fname


def check_retired_sign(root: Path) -> list[Finding]:
    """N-retired-sign: the section sign, retired from the rules at v0.56 and
    closed under Principle 14 at council read 222, stands only in a historical
    record, a code span, a fenced block, or a tool line that hunts the form."""
    out: list[Finding] = []
    for path in _tracked(root, NOTATION_EXTS):
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if "\u00a7" not in text:
            continue
        lines = text.splitlines()
        rec = _record_lines(root, path, lines) if path.suffix == ".md" else set()
        fence = False
        for i, raw in enumerate(lines):
            if path.suffix == ".md" and raw.lstrip().startswith("```"):
                fence = not fence
                continue
            if "\u00a7" not in raw or i in rec or fence or _HUNTS in raw:
                continue
            if path.suffix == ".md" and "\u00a7" not in _SPANS.sub("", raw):
                continue
            out.append(Finding(path, i + 1, "N-retired-sign",
                "a section sign outside a record — cite *the section titled X*, *the entry X*, "
                "or *Section N of* a document (GRACE-lang Principle 12)"))
    return out


def check_page_citations(root: Path) -> list[Finding]:
    """X-page-citation: `X-section-title` for every Markdown page outside the
    specifications — a citation *the section titled X* or *the entry X* names a
    heading or entry of the file it names, or of its own page (council read 216). A
    citation into a page that left the library (_data/moves.json `deleted`: unit
    `library: the compositions retire`, 2026-12-22) is read where git holds the page,
    and is not checked here."""
    cite = re.compile(r"\b[Tt]he (?:section titled|entry) \*([^*]+)\*")
    tfile = re.compile(r"^(?: under [^.;]{1,40}?)? in (?:\[?`?([\w./-]+\.md)`?\]?|\[[^\]]+\]\(\.?/?([\w./-]+\.md)\))")
    cache: dict[Path, set[str]] = {}

    def titles(p: Path) -> set[str]:
        return own_titles(p)

    def own_titles(p: Path) -> set[str]:
        if p not in cache:
            ts = set(_titles(p))
            try:
                for m in re.finditer(r"^\s*(?:- |> )?\*\*([^*]+?)\*\*", p.read_text(encoding="utf-8"), re.M):
                    t = m.group(1).strip()
                    ts.add(t.rstrip("."))
                    ts.add(re.split(r" — |\s\(|: ", t)[0].rstrip("."))
            except OSError:
                pass
            cache[p] = {t.lower().replace("*", "").replace("`", "").replace('"', "") for t in ts}
        return cache[p]

    out: list[Finding] = []
    for md in _tracked(root, {".md"}):
        rel = md.relative_to(root).as_posix()
        if rel.startswith(("library/atoms/", "library/compositions/")):
            continue
        lines = md.read_text(encoding="utf-8").splitlines()
        rec = _record_lines(root, md, lines)
        for i, raw in enumerate(lines):
            if i in rec:
                continue
            for m in cite.finditer(raw):
                name = m.group(1).lower().replace("`", "").replace('"', "").strip()
                fm = tfile.match(raw[m.end():])
                known = set(titles(md))
                if fm:
                    fname = fm.group(1) or fm.group(2)
                    named = _named_file(root, md, fname)
                    if _retired_page(root, named):
                        continue
                    known |= titles(named)
                else:
                    # the file may be named earlier in the sentence
                    for f in re.findall(r"([\w./-]+\.md)", raw[:m.start()]):
                        named = _named_file(root, md, f)
                        if named.exists():
                            known |= titles(named)
                if any(t == name or t.startswith(name) for t in known):
                    continue
                out.append(Finding(md, i + 1, "X-page-citation",
                    f"'{m.group(0)[:60]}' opens no heading or entry of the file it names"))
    return out


_LIVE_NUM = (r"(?:\d{2,}|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)"
             r"(?:[- ](?:one|two|three|four|five|six|seven|eight|nine))?(?:-plus)?")
_LIVE_COUNT = re.compile(
    r"\b" + _LIVE_NUM + r"\s+(?:(?:grounded|done|canonical|distinct)\s+)?patterns\b"
    r"|\b" + _LIVE_NUM + r"\s+(?:grounded|done)\b"
    r"|\b(?:\d{2,}|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)-plus\s+"
    r"(?:specifications|specs)\b", re.IGNORECASE)
# the dated ledgers and registers, where a number is the count at the date it was written
_LIVE_LEDGERS = {"log/changelog.md", "project-log.md", "log/ai-usage-log.md", "RELEASES.md",
                 "evidence/measurement.md", "log/discoveries.md",
                 "essays/watch-list.md"}


def check_live_counts(root: Path) -> list[Finding]:
    """N-live-count: a site page outside the library (atoms/, compositions/) and outside
    the dated ledgers states the corpus's pattern or done count as a number it must read
    from `_data/stats.json` instead (`{{ site.data.stats.patterns }}`; unit `site: live
    numbers`, Scott 2026-11-06: a library that never desyncs does not hand-write its
    own count). A line carrying an ISO date is a dated record, a code span and a fenced
    block are quoted text: none is checked."""
    out: list[Finding] = []
    for path in root_pages(root):
        if path.relative_to(root).as_posix() in _LIVE_LEDGERS:
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        fence = False
        for i, raw in enumerate(lines):
            if raw.lstrip().startswith("```"):
                fence = not fence
                continue
            if fence or re.search(r"\d{4}-\d{2}-\d{2}", raw):
                continue
            m = _LIVE_COUNT.search(_SPANS.sub("", raw))
            if m:
                out.append(Finding(path, i + 1, "N-live-count",
                    f"'{m.group(0)}' states the corpus's size or progress as a literal — "
                    "write it from _data/stats.json ({{ site.data.stats.patterns }} and so on)"))
    return out


# N-typed-count (advisory): a count of the corpus's own things is printed by a tool or written ~N (unit `lint: a typed
# count is written ~N`, its parts (1) and (3), which landed with `tooling: the shape check`; the council's assets/plan.md,
# *Counting*, Scott 2026-12-24 11:04 AM Central: "Just make a flippin' law that any hard coded number is ~N"). A count is
# a number before atoms, patterns, compositions, rules, proofs, theorems, statements, models, twins, states, tests,
# pages, specs, invariants, files or lines, with at most two words between that are not a verb or a function word
# (`172 reachable states`, `16 of its rules`), the noun plural but after 1, and a percentage of them (`30% of each
# spec`); a number after a dash of a range or a section sign is neither (`2024–26 spec-driven`). Printed: a generated view
# (GENERATED_VIEWS), a `{{ site.data.stats.* }}` tag, and the lines between `<!-- printed by <the command> -->` and
# `<!-- end printed -->`. Not a count: a number inside a rule line (a fence holds the rules; a Term declaration's line),
# a label (`Operation 7 states`, `Bond 20 states`, read from the families the rule lines name), a code span, and a
# number written in words. Advisory until the pages that fail today are cured (that unit's part (2), which waits while
# docs are paused); tools/grace/shape_check.py counts each one on an atom's page as that page's finding (change 11).
_COUNT_NOUNS = (r"(?:atoms?|patterns?|compositions?|rules?|proofs?|theorems?|statements?|models?|twins?|states?|tests?"
                r"|pag(?:es?)|specs?|specifications?|invariants?|files?|lines?)")
_COUNT_NOT_BETWEEN = (r"(?:is|are|was|were|has|have|had|the|a|an|as|in|on|at|of|to|and|or|but|its|this|that|these|those"
                      r"|it|they|be|by|for|with|from|into|no|not|binds|holds|lets|names|read|reads|keep|keeps|says|say"
                      r"|states|state)")
_TYPED_COUNT = re.compile(
    r"(?<![~\w.,#/$\u00a7\u2013-])(\d{1,3}(?:,\d{3})*(?:\.\d+)?|\d+)"
    r"(?:%\s+of\s+(?:the\s+|its\s+|their\s+|each\s+)?|\s+(?:of\s+(?:its|the|their|these|those)\s+)?)"
    r"(?:(?!" + _COUNT_NOT_BETWEEN + r"\b)[a-z-]+\s+){0,2}?" + _COUNT_NOUNS + r"\b")
_PRINTED_OPEN = re.compile(r"^\s*<!--\s*printed by\b.*-->\s*$")
_PRINTED_CLOSE = re.compile(r"^\s*<!--\s*end printed\s*-->\s*$")
_LIQUID = re.compile(r"\{\{.*?\}\}|\{%.*?%\}")


def _count_labels(root: Path) -> re.Pattern:
    """A label and the numbers a run of it names (`Invariant 2.1, 3.1 and 4.1`, `Standard label 4 through 8`)."""
    fams = label_families(root) | families_of([root / "library" / "bonds.md",
                                               *sorted((root / "library" / "apps").glob("*/index.md"))])
    fams |= {lab.rsplit(" ", 1)[0] for lab in (contract_label_set(root) or ())}
    heads = "|".join(sorted((re.escape(f) for f in fams), key=len, reverse=True)) or "(?!)"
    num = r"\d+(?:\.\d+)*[a-z]?"
    return re.compile(r"\b(?:" + heads + r") " + num + r"(?:(?:,| and| or| through)\s+" + num + r")*")


def typed_counts(root: Path, pages: list[Path] | None = None) -> list[Finding]:
    """N-typed-count (advisory): each typed count on a published page, or on the pages named."""
    labels = _count_labels(root)
    views = {root / v for v in GENERATED_VIEWS}
    out: list[Finding] = []
    for path in (pages if pages is not None else published_pages(root)):
        if path in views:
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        fence = printed = False
        for i, raw in enumerate(lines, 1):
            if raw.lstrip().startswith(("```", "~~~")):
                fence = not fence
                continue
            if _PRINTED_OPEN.match(raw) or _PRINTED_CLOSE.match(raw):
                printed = bool(_PRINTED_OPEN.match(raw))
                continue
            if fence or printed or raw.startswith("Term "):
                continue
            text = labels.sub("L", _LIQUID.sub("", _SPANS.sub("", raw)))
            for m in _TYPED_COUNT.finditer(text):
                if not m.group(0).endswith("s") and m.group(1) != "1" and "%" not in m.group(0):
                    continue          # a count is plural: `Alloy 6 temporal model` names a version
                out.append(Finding(path, i, "N-typed-count",
                    f"'{m.group(0)}' is a count typed by hand: print it from the measure (between "
                    f"`<!-- printed by <the command> -->` and `<!-- end printed -->`), or write ~{m.group(1)}"))
    return out


def check_typed_counts(root: Path) -> list[Finding]:
    return typed_counts(root)


def check_audit_claim(root: Path) -> list[Finding]:
    """S-audit-claim: why.md says the machine checks found "zero failures", and that is
    true only while the latest whole-library audit is green (unit `site: Why says less`,
    Scott 2026-11-14): every model's latest line in tools/harness/states.tsv says HOLDS
    and every twin's says CAUGHT. While why.md carries the claim, a latest line that
    says otherwise fails the build; a page without the claim is not checked, and a line
    a later run of the same file replaced does not count."""
    page = root / "why.md"
    ledger = root / "tools" / "harness" / "states.tsv"
    try:
        if "zero failures" not in page.read_text(encoding="utf-8"):
            return []
        rows = ledger.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return []
    grace = str(Path(__file__).resolve().parents[1] / "grace")
    if grace not in sys.path:
        sys.path.insert(0, grace)
    import layout  # a row written before the move names the model's old path: the same file
    latest: dict[str, list[str]] = {}
    for row in rows:
        c = row.split("\t")
        if not row.startswith("#") and len(c) >= 12:
            latest[layout.new_path(c[1], str(root))] = c
    want = {"model": "HOLDS", "twin": "CAUGHT"}
    return [Finding(page, 1, "S-audit-claim",
                    f"says zero failures, but {c[1]} ({c[2]}) is {c[11]} in tools/harness/states.tsv, "
                    f"where its verdict should be {want[c[2]]} — fix the model or the claim")
            for c in sorted(latest.values(), key=lambda c: c[1])
            if c[2] in want and c[11] != want[c[2]]]


# the views generate_graph.py writes from the corpus: a tool prints each whole
GENERATED_VIEWS = ("library/graph.md", "library/catalog.md", "_data/patterns.json", "_data/stats.json",
                   "evidence/enforcement.md", "library/apps/shared-todo/connections.md")


def check_views_current(root: Path) -> list[Finding]:
    """V-views-current: the generated views — `graph.md`, `catalog.md` (which generate_graph.py writes
    with it, unit `tooling: the catalog`), each app's `connections.md` (unit `site: an app's connector
    diagram, generated`),
    `_data/patterns.json`, `_data/stats.json`, `enforcement.md` — match what their generators produce
    from the corpus now (council read 204: thirteen migrations passed with the views
    behind). stats.json is compared without `commits`, which counts the repository's
    history and so is no function of the corpus's text, and so is `proof.read`, the day the to-do proof folders were read."""
    import shutil
    import subprocess
    import tempfile
    views = list(GENERATED_VIEWS)

    def view_text(path: Path, name: str) -> str:
        text = path.read_text(encoding="utf-8")
        if name == "_data/stats.json":
            import json
            data = json.loads(text)
            data.pop("commits", None)
            # the day the proof folders were read moves with the generator's run, not with the corpus's text
            if isinstance(data.get("proof"), dict):
                data["proof"].pop("read", None)
            return json.dumps(data, sort_keys=True)
        return text
    out: list[Finding] = []
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        for d in ("library", "tools/taxonomy", "tools/grace", "tools/linter"):
            if (root / d).is_dir():       # a fixture root carries only what its case reads
                shutil.copytree(root / d, t / d, ignore=shutil.ignore_patterns("__pycache__"))
        for f in root_pages(root):
            if not (t / f.relative_to(root)).exists():
                (t / f.relative_to(root)).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(f, t / f.relative_to(root))
        if (root / "_data" / "moves.json").exists():
            (t / "_data").mkdir(exist_ok=True)
            shutil.copy(root / "_data" / "moves.json", t / "_data" / "moves.json")
        for v in sorted(root.glob("demos/todo/*/proof/*.v")):   # stats.json counts the to-do statements and their proofs
            (t / v.relative_to(root)).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(v, t / v.relative_to(root))
        ledger = root / "tools/harness/states.tsv"      # stats.json totals it
        if ledger.exists():
            (t / "tools/harness").mkdir(parents=True, exist_ok=True)
            shutil.copy(ledger, t / "tools/harness/states.tsv")
        subprocess.run([sys.executable, str(t / "tools/taxonomy/generate_graph.py"), str(t)],
                       capture_output=True, text=True, timeout=120)
        # the scoreboard reads GRACE-lang.md and the checker's own codes; a page whose rows
        # and sources disagree is stale however it reads
        scoreboard = t / "tools/grace/scoreboard.py"
        sb = (subprocess.run([sys.executable, str(scoreboard), str(t)], capture_output=True, text=True, timeout=120)
              if scoreboard.exists() else None)
        if sb and sb.returncode:
            out.append(Finding(root / "evidence" / "enforcement.md", 1, "V-views-current",
                "scoreboard.py cannot generate the page: " + sb.stderr.strip().splitlines()[-1][:200]
                if sb.stderr.strip() else "scoreboard.py cannot generate the page"))
        for v in views:
            a, b = root / v, t / v
            if not b.exists():
                continue
            if not a.exists() or view_text(a, v) != view_text(b, v):
                out.append(Finding(a, 1, "V-views-current",
                    "the generated view differs from what its generator produces now — "
                    + ("regenerate with tools/grace/scoreboard.py" if v == "evidence/enforcement.md"
                       else "regenerate with tools/taxonomy/generate_graph.py")))
    return out


# --------------------------------------------------------------------------- #
# Requirement text (Z) — INCOSE's mechanical rules on rule text
# --------------------------------------------------------------------------- #
# The rules of the INCOSE Guide to Writing Requirements (GtWR v4, 2023) that a
# rule's text can break mechanically, each check naming its INCOSE rule (the
# council's `tooling: requirement lint`, decided 2026-10-29). They read rule text
# only: every labelled rule in a normative block and every `Term` line above
# `## Status` — never prose, a WHY, a NOTE or a Decisions entry. A word inside a
# name the page declares is the declared name's, never vague (INCOSE R4).

# R7: vague terms — the decided seven and their kin. INCOSE's own list has
# "effective", which the corpus uses only inside names it declares or cites
# (Capability's effective status, Credential's effective-active credential):
# left out, since it hit nothing else.
REQ_VAGUE = re.compile(
    r"(?i)\b(adequate(?:ly)?|inadequate(?:ly)?|appropriate(?:ly)?|inappropriate(?:ly)?"
    r"|sufficient(?:ly)?|insufficient(?:ly)?|fast(?:er|est)?|quick(?:ly)?|rapid(?:ly)?"
    r"|robust(?:ly|ness)?|user-friendly|significant(?:ly)?|insignificant(?:ly)?"
    r"|reasonabl[ey]|unreasonabl[ey]|efficient(?:ly)?|flexibl[ey]"
    r"|typical(?:ly)?|usual(?:ly)?|approximate(?:ly)?|nearly|almost|several|numerous"
    r"|various|relevant|irrelevant|suitabl[ey]|timely|easy|easily|negligibl[ey]"
    r"|minimal|optimal(?:ly)?)\b")
# R8: escape clauses. One followed by `by` or `under` names its authority
# (`as required by Execution Contract Database 1`) and escapes nothing.
REQ_ESCAPE = re.compile(
    r"(?i)\b(?:(?:if|where|when|whenever)\s+(?:possible|practical|practicable|feasible"
    r"|appropriate|necessary|needed|required|applicable)"
    r"|as\s+(?:appropriate|necessary|needed|required|applicable|practical|practicable)"
    r"|as (?:far|much|little) as possible|so far as is possible"
    r"|to the extent (?:possible|practical|practicable|necessary))\b(?!\s+(?:by|under)\b)")
# R9: open-ended clauses.
REQ_OPEN = re.compile(
    r"(?i)\b(?:including,? but not limited to|but not limited to|including without limitation"
    r"|and so on|and so forth|and the like|or the like|et cetera|among others)\b|\betc\b\.?")
# R17 and R19: the combinator and/or — an oblique between two combinators.
REQ_AND_OR = re.compile(r"(?i)\b(?:and\s*/\s*or|or\s*/\s*and)\b")
# R24: a pronoun standing for a noun. In a rule, the personal pronouns (the gate's
# P-pronoun rejects them too); in a rule or a Term line, `this` or `that` standing
# alone — closing a sentence or a clause, or opening one, at its start or after a
# subordinating conjunction, before a verb ("where that is later"). A `that`
# opening a relative clause ("an identity that is not under guard", "a set that
# is empty, that repeats a name") or following a verb, and a `this` before a
# noun, stand for no noun of their own (GRACE-lang Term pronoun). On a Term line
# the personal pronouns are not read: there `it` is nearly always the declared
# term (`as Execution Contract Logic confinement 11 declares it`), as nearly all
# of the first run's 494 hits on Term lines were.
REQ_PERSONAL = re.compile(r"\b(it|they|them)\b")
REQ_DEMONSTRATIVE = re.compile(
    r"(?i)\b(this|that)\s*(?=[.;:)]|$)"
    r"|(?:^|[.;:(—]\s*|\b(?:where|when|whenever|if|unless|because|since|while|once|until"
    r"|though|although)\s+)(this|that)\s+(?=(?:is|are|was|were|has|holds|means|does|must|may)\b)")
# R6: a Term declaring a length, size or width of data, or an amount of money,
# names the unit it is measured in, itself or through a Term of the page that does
# (Cart's unit price is a whole amount, a whole number of the cart currency's
# minor unit). A duration's measure is time and a count's the thing it counts:
# neither is read.
REQ_QUANTITY = re.compile(r"(?i)\b(lengths?|sizes?|widths?|prices?|amounts?|costs?|fees?)\b")
REQ_TIME = re.compile(
    r"(?i)\b(?:durations?|periods?|intervals?|windows?|times?|cadences?|delays?|lags?"
    r"|horizons?|ages?|deadlines?|instants?|seconds?|minutes?|hours?|days?)\b")
REQ_UNIT = re.compile(
    r"(?i)\b(?:bytes?|byte-exact|octets?|bits?|characters?|code ?points?|code units?"
    r"|graphemes?|minor units?|currency|currencies|unit of account|in the measure"
    r"|measured in|counted in|counts?|whole number|number of|how many|the most"
    r"|kilobytes?|KB|megabytes?|MB)\b")
REQ_ALIAS = re.compile(r"^[a-z][a-z0-9]*(?:_[a-z0-9]+)+ — ")
REQ_HEAD_END = re.compile(r" (?:of|that|whose|which|where|for|per|in|on) | — |[;,:]")


def _parser():
    """tools/grace's cites.py and ir.py, imported on first use, since ir.py
    imports this module."""
    grace = str(Path(__file__).resolve().parents[1] / "grace")
    if grace not in sys.path:
        sys.path.insert(0, grace)
    import cites
    import ir
    return cites, ir


def rule_text(p: Pattern) -> list[tuple[int, str, str]]:
    """Z's reading of a page: (line, label, text) for every labelled rule in a
    normative block and every `Term` line above `## Status`, code spans scrubbed;
    a Term line's label is `Term <name>`. The rules are the parser's
    (tools/grace/ir.py, the gate's classification of a block), so Z reads no
    form of its own."""
    cites, ir = _parser()
    lines = p.text.split("\n")
    status = STATUS_SECTION.search(p.text)
    end = line_of(p.text, status.start()) if status else len(lines) + 1
    rules, _ = ir.walk_rules(lines, ir.outline(lines))
    out = [(r["line"], r["label"], r["text"]) for r in rules if r["line"] < end]
    fenced = False
    for k, line in enumerate(lines[:end - 1]):
        if cites.FENCE.match(line):
            fenced = not fenced
        elif not fenced and (t := cites.TERM_DECL.match(line)):
            out.append((k + 1, f"Term {t.group(1)}", t.group(2)))
    return [(n, label, CODE_SPAN.sub(" ", text)) for n, label, text in sorted(out)]


def check_requirement_text(patterns: dict[Path, Pattern]) -> list[Finding]:
    """Z: INCOSE's mechanical rules on rule text — a vague term (R7), an escape
    clause (R8), an open-ended clause (R9), and/or (R17, R19), a pronoun standing
    for a noun (R24), and a length, size, width or amount Term that names no unit
    (R6)."""
    cites, _ = _parser()
    out: list[Finding] = []
    for path, p in sorted(patterns.items()):
        entries = rule_text(p)
        terms = {label[5:]: (n, text) for n, label, text in reversed(entries)
                 if label.startswith("Term ")}
        declared = set(terms)
        for _, text in terms.values():
            head = re.split(r" — |\. |; ", text, maxsplit=1)[0]
            if " | " in head:  # a value set's members are declared values
                declared |= {v.strip(" .") for v in head.split(" | ")}
        names = re.compile(r"(?i)(?<![\w-])(?:" + "|".join(
            re.escape(d) for d in sorted(declared, key=len, reverse=True) if d) + r")(?![\w-])")
        for n, label, text in entries:
            hits: list[tuple[str, str]] = []
            escapes = list(REQ_ESCAPE.finditer(text))
            hits += [("Z-escape", f'"{m.group(0)}" is an escape clause — the obligation holds, '
                      f"or a condition says when (INCOSE R8)") for m in escapes]
            hits += [("Z-open-ended", f'"{m.group(0).strip()}" leaves the list open — '
                      f"enumerate it, or name the declared set (INCOSE R9)")
                     for m in REQ_OPEN.finditer(text)]
            hits += [("Z-and-or", f'"{m.group(0)}" — write AND, OR or EXACTLY ONE OF, '
                      f"or the two cases apart (INCOSE R17, R19)")
                     for m in REQ_AND_OR.finditer(text)]
            plain = text
            for m in escapes:  # an escape clause is R8's, not a vague term too
                plain = plain[:m.start()] + " " * len(m.group(0)) + plain[m.end():]
            if declared:
                plain = names.sub(lambda m: " " * len(m.group(0)), plain)
            hits += [("Z-vague", f'"{m.group(0)}" is a vague term — name the measure, '
                      f"or declare the term (INCOSE R7)") for m in REQ_VAGUE.finditer(plain)]
            pronouns = [m.group(1) or m.group(2) for m in REQ_DEMONSTRATIVE.finditer(text)]
            if not label.startswith("Term "):
                pronouns += [m.group(1) for m in REQ_PERSONAL.finditer(text)]
            hits += [("Z-pronoun", f'"{w}" stands for a noun — write the noun (INCOSE R24)')
                     for w in pronouns]
            out += [Finding(path, n, code, f"{label}: {message}") for code, message in hits]
        for name, (n, text) in terms.items():
            if name in cites.CATEGORY_NAMES:
                continue
            head = REQ_HEAD_END.split(REQ_ALIAS.sub("", text), maxsplit=1)[0]
            head = " ".join(head.split()[:5])
            q = REQ_QUANTITY.search(name) or REQ_QUANTITY.search(head)
            if not q or REQ_TIME.search(name) or REQ_TIME.search(head) or REQ_UNIT.search(text):
                continue
            if any(other != name and REQ_UNIT.search(other_text)
                   and re.search(r"(?i)(?<![\w-])" + re.escape(other) + r"(?![\w-])", text)
                   for other, (_, other_text) in terms.items()):
                continue  # counted in a unit through a Term of the page that names one
            out.append(Finding(path, n, "Z-unit",
                f"Term {name}: a {q.group(1).lower().rstrip('s')} that names no unit — say what "
                f"it is measured in: bytes, code points, the currency's minor unit (INCOSE R6)"))
    return out


# Y-pattern-not-page (advisory): the living text says `pattern`, not `page`, for a pattern
# (unit `library: a pattern is not a page`, Scott 2026-11-15 9:15 PM Central: "Y"). What stays a
# page: a root page, a method page, a front-door page, a page of the site, GitHub Pages, a
# screen in an example, a page of results, and the verb to page. The check reads the patterns'
# prose (outside the Ledger, Decisions, Deleted rules, Status and the dated open notes), the
# four method pages and the messages the tools print; it never reads a history file.
_PAGE_WORD = re.compile(r"\bpages?\b", re.I)
_PAGE_STAYS = re.compile(
    r"GitHub Pages|page size|a page at a time|page by page|next page|listing page|fifty pages|read in pages"
    r"|no page, limit or cap|answer in pages|pages together|MUST page on|, page,"
    r"|site page|published page|Markdown page|index page|teaching pages|a page whose front matter"
    r"|no page to the Jekyll build|link its page on GitHub|generate the page|X-page-citation|Y-pattern-not-page"
    r"|page shows|is the page's|preferences page|settings page|\{pages?\b[^}]*\}|\"page\"", re.I)
_PAGE_DATED = re.compile(r"^(NOTE: open \d{4}-|Status:|\*\*Status)")
_PAGE_SKIP_SECTIONS = {"Ledger", "Decisions", "Deleted rules", "Examples", "Example"}
_PAGE_METHOD = ("library/execution-contract.md", "how/GRACE-lang.md", "how/pressure-testing.md", "how/spec-format.md")
_PAGE_TOOLS = ("tools/grace/check.py", "tools/grace/ir.py", "tools/grace/cites.py",
               "tools/linter/lint.py", "tools/harness/coverage.py")


_PAGE_ROOT = re.compile(r"\bthis page\b", re.I)  # a root page or a method page speaks of itself


def _page_message(path: Path, line: int, text: str) -> Finding:
    return Finding(path, line, "Y-pattern-not-page",
                   "`page` for a pattern: say `pattern` (or `the pattern's file` where the file is meant); "
                   f"a root page, a page of the site or of results, GitHub Pages and a screen in an example stay pages: {text.strip()[:90]}")


def check_pattern_not_page(root: Path, patterns: dict[Path, Pattern]) -> list[Finding]:
    """Y-pattern-not-page (advisory): `page` used for a pattern, in the patterns' prose, the
    four method pages or a message a tool prints. A line that says a root page, a page of the
    site or of results, GitHub Pages or a verb passes (`_PAGE_STAYS`); a screen in an example
    is read by section, since the section titled *Examples* is skipped."""
    out: list[Finding] = []
    texts = [(p.path, p.text) for p in patterns.values()]
    texts += [(root / n, (root / n).read_text(encoding="utf-8")) for n in _PAGE_METHOD if (root / n).exists()]
    for path, text in texts:
        section = ""
        for i, raw in enumerate(text.splitlines(), 1):
            m = re.match(r"## (.*)", raw)
            if m:
                section = m.group(1).split(" ")[0] if m.group(1).split(" ")[0] in _PAGE_SKIP_SECTIONS else m.group(1)
                continue
            if section in _PAGE_SKIP_SECTIONS or _PAGE_DATED.match(raw) or not _PAGE_WORD.search(raw):
                continue
            rest = _PAGE_STAYS.sub("", raw)
            if path.parent == root or path.relative_to(root).as_posix() in _PAGE_METHOD:
                rest = _PAGE_ROOT.sub("", rest)
            if _PAGE_WORD.search(rest):
                out.append(_page_message(path, i, raw))
    import io
    import tokenize
    for rel in _PAGE_TOOLS:
        path = root / rel
        if not path.exists():
            continue
        src = path.read_text(encoding="utf-8")
        own = (src.count("\n", 0, src.find("# Y-pattern-not-page (advisory)")), src.count("\n", 0, src.find("\ndef main("))) if path.name == "lint.py" else (0, 0)
        toks = list(tokenize.generate_tokens(io.StringIO(src).readline))
        for k, t in enumerate(toks):
            if t.type != tokenize.STRING or not _PAGE_WORD.search(t.string) or own[0] < t.start[0] <= own[1]:
                continue
            before = next((x.type for x in reversed(toks[:k]) if x.type not in (tokenize.NL, tokenize.COMMENT)), tokenize.NEWLINE)
            after = next((x.type for x in toks[k + 1:] if x.type not in (tokenize.NL, tokenize.COMMENT)), tokenize.NEWLINE)
            if before in (tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT) and after == tokenize.NEWLINE:
                continue  # a docstring is not a message
            if _PAGE_WORD.search(_PAGE_STAYS.sub("", t.string)):
                out.append(_page_message(path, t.start[0], t.string))
    return out


# Y-no-person (gating): a public page of the library, of the method, of the front, the essays, the working ideas and the log
# names no person of the council, quotes none,
# gives no time of a ruling and gives no path of the council's repository (unit `pages: no name and no quote of a person
# on a public page`; Scott's standing rule, "Public pages carry no names, quotes, council paths or undecided plans"; the
# old lines stay in git, and his words stand whole in the council's own record). A source's author (Daniel Jackson) is a
# citation and stays; so does the zone `US/Central`, which has no clock time before it. Since unit `lane: RELEASES.md's
# introduction and the commit subjects it quotes name no person` (planning, 2026-12-28 22:34Z) it reads the root's pages,
# essays/, working-ideas/ and log/ too, with four named exceptions and no pattern: AGENTS.md (the rules agents read, which
# quote the ruling that made each), essays/interview.md (his own published interview), and the two byline lines of
# log/ai-usage-log.md (the human in the loop, and `Maintained by`).
_PERSON_NAME = re.compile(r"\bScott\b")
_PERSON_TIME = re.compile(r"\b\d{1,2}:\d{2}\b[^.\n]{0,24}?\bCentral\b|\bin the (?:morning|afternoon|evening),? Central\b")
_PERSON_PATH = re.compile(r"grace-council|\brounds/|\bassets/(?:design|rewrite|side|grace-queue)\b")
_PERSON_DIRS = ("library", "how", "essays", "working-ideas", "log")
_PERSON_ROOT_PAGES = True      # and each `.md` page directly under the root
# The named exceptions: a whole page (None), or the lines of a page that begin with one of these words.
_PERSON_EXCEPTIONS: dict[str, tuple[str, ...] | None] = {
    "AGENTS.md": None,
    "essays/interview.md": None,
    "log/ai-usage-log.md": ("Grace Commons uses AI assistance throughout its authoring process", "*Maintained by Scott Romack"),
}


def check_no_person(root: Path) -> list[Finding]:
    """Y-no-person: each line of a `.md` or `.idd` page under library/, how/, essays/, working-ideas/ and log/, and of each
    `.md` page of the root, that names Scott, gives the clock time of a ruling (`9:06 PM Central`) or gives a path of
    grace-council (`rounds/`, `assets/design`, `grace-council`), except the named exceptions (`_PERSON_EXCEPTIONS`)."""
    out: list[Finding] = []
    pages: list[Path] = []
    for d in _PERSON_DIRS:
        base = root / d
        if not base.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [x for x in dirnames if x not in BANNED_TOKEN_EXCLUDED_DIRS]
            pages += [Path(dirpath) / n for n in sorted(filenames) if n.endswith((".md", ".idd"))]
    if _PERSON_ROOT_PAGES:
        pages += sorted(p for p in root.glob("*.md") if p.is_file())
    for path in pages:
        rel = path.relative_to(root).as_posix()
        if rel in _PERSON_EXCEPTIONS and _PERSON_EXCEPTIONS[rel] is None:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        for i, line in enumerate(text.splitlines(), start=1):
            if rel in _PERSON_EXCEPTIONS and line.startswith(_PERSON_EXCEPTIONS[rel]):
                continue
            for rx, what in ((_PERSON_NAME, "a person of the council is named"),
                             (_PERSON_TIME, "the clock time of a ruling is given"),
                             (_PERSON_PATH, "a path of the council's repository is given")):
                if rx.search(line):
                    out.append(Finding(path, i, "Y-no-person",
                                       f"{what}: a public page names no person, quotes none and gives no council path; "
                                       "the old words stay in git and in the council's own record"))
    return out


# Y-key-sentence, Y-owner-key-sentence, Y-link-sentence, Y-range-sentence, Y-record-type (advisory): a data claim said in
# another way than its standard sentence (GRACE-lang, the section titled *Standard sentences*; unit `method: the forms of the
# tree reorganisation and the standard sentences`, Scott 2026-11-19 9:39 and 9:42 PM Central). The reading is the IR's
# (tools/grace/ir_data.py), so the linter holds no second copy of the forms. Advisory while the reorganisation sweep cures
# them pattern by pattern; a gate once the sweep is done.
STANDARD_SENTENCE_CODES = {"key": "Y-key-sentence", "owner key": "Y-owner-key-sentence", "link": "Y-link-sentence",
                           "range": "Y-range-sentence", "record": "Y-record-type"}
STANDARD_SENTENCE_FORMS = {
    "key": "`Two <Type>s MUST NOT share a <field>.` (Standard sentence 1)",
    "owner key": "`Two <Type>s one <Owner> carries MUST NOT share a <field>.` (Standard sentence 2)",
    "link": "`EVERY <Type>'s <field> MUST name a <Type>.` (Standard sentence 3)",
    "range": "`EVERY <Type> MUST carry a positive|whole <Term> as the <Type>'s <field>.` (Standard sentence 4)",
    "record": "a Type entry, and each of its fields a Field entry whose `Field of:` names that Type (Standard sentence 5)",
}


def check_standard_sentences(patterns: dict[Path, Pattern]) -> list[Finding]:
    """Y-*-sentence and Y-record-type (advisory): each data claim a pattern says another way than the GRACE-lang form for
    its kind, with what departs from the form; and each Field entry whose `Field of` names no Type the pattern declares."""
    cites, ir = _parser()
    out: list[Finding] = []
    for path, p in sorted(patterns.items()):
        lines = p.text.split("\n")
        rules, _ = ir.walk_rules(lines, ir.outline(lines))
        terms = {m.group(1).strip().lower() for ln in lines if (m := cites.TERM_DECL.match(ln))}
        for kind, what, line, why in ir.standard(rules, ir.term_entries(lines), terms)["departures"]:
            said = "a record type" if kind == "record" else f"a {kind}"
            out.append(Finding(path, line, STANDARD_SENTENCE_CODES[kind],
                               f"{what}: {said} said another way ({why}); the standard sentence is "
                               f"{STANDARD_SENTENCE_FORMS[kind]} in GRACE-lang"))
    return out


# Y-case-row (advisory): a case table's row is true to the rules it cites (spec-format.md, *The jobs each section does*): every
# rule the row's closing citation names stands on the page, and the answer the row gives is named by a rule it cites.
_CASE_HEAD = re.compile(r"^\|\s*Call\s*\|\s*Case\s*\|\s*Answer\s*\|")
_RULE_LABEL = re.compile(r"^\s*([A-Z][A-Za-z ]*? \d+[a-z]?(?:\.\d+)?):\s*(.*)$")
_CITE = re.compile(r"^([A-Z][A-Za-z ]*?) (\d+)(?:[a-z]|\.\d+)? through (\d+)$|^([A-Z][A-Za-z ]*? \d+[a-z]?(?:\.\d+)?)$")


def _words(s: str) -> str:
    return " ".join(re.sub(r"[-_\[\]`]", " ", s).casefold().split())


def check_case_rows(patterns: dict[Path, Pattern]) -> list[Finding]:
    """Y-case-row (advisory): a row of a case table cites a rule that is not on the page, or gives a bracketed answer
    that none of the page's rules it cites names."""
    out: list[Finding] = []
    for path, p in sorted(patterns.items()):
        lines = p.text.split("\n")
        rules: dict[str, str] = {}
        fence = False
        for ln in lines:
            if ln.lstrip().startswith("```"):
                fence = not fence
                continue
            m = _RULE_LABEL.match(ln) if fence else None
            if m:
                rules[m.group(1)] = rules.get(m.group(1), "") + " " + m.group(2)
        in_table = False
        for i, ln in enumerate(lines, start=1):
            if _CASE_HEAD.match(ln):
                in_table = True
                continue
            if not in_table:
                continue
            if not ln.startswith("|"):
                in_table = False
                continue
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(cells) < 4 or set(cells[0]) <= set("-: "):
                continue
            cite = re.search(r"\(([^()]*)\)\s*$", cells[-1])
            if not cite:
                continue
            named: list[str] = []
            for part in re.split(r",\s*|\s+and\s+", cite.group(1)):
                part = part.strip()
                if part.startswith("Execution Contract"):
                    continue
                m = _CITE.match(part)
                if not m:
                    continue
                if m.group(1):
                    labels = [f"{m.group(1)} {n}" for n in range(int(m.group(2)), int(m.group(3)) + 1)]
                else:
                    labels = [m.group(4)]
                for lab in labels:
                    if lab in rules:
                        named.append(lab)
                    else:
                        out.append(Finding(path, i, "Y-case-row",
                                           f"the row cites {lab}, which no rule on the page carries"))
            answer = re.findall(r"\[([^\]]+)\]", cells[2])
            if answer and named:
                said = _words(" ".join(rules[n] for n in named))
                for a in answer:
                    if _words(a) not in said:
                        out.append(Finding(path, i, "Y-case-row",
                                           f"the row answers [{a}], which none of the rules it cites names"))
    return out


# P-part-order (advisory): the order of a sentence's parts in a pattern's free text
# (unit `format: the order of a sentence's parts`, Scott 2026-11-22: the words stay free, the order is fixed).
# Two signals only: a sentence that opens with its reason (`Because` or `Since` before the main clause), and a
# parenthesis naming a person and a date that does not close its sentence. A term entry's kind-first order and
# a NOTE:'s subject-first order are not read, since nothing measures them yet.
_ORDER_REASON = re.compile(r"(?:^|(?<=[.!?] ))(?:Because|Since) [^,.;]{3,},")
_ORDER_PAREN = re.compile(r"\((?:[^()]*?\b(?:Scott|the maintainer)\b[^()]*?\d{4}-\d{2}-\d{2}[^()]*?)\)(?![.?!]?(?:\s*$))")


def check_part_order(patterns: dict[Path, Pattern]) -> list[Finding]:
    out: list[Finding] = []
    for p in patterns.values():
        fence = False
        for i, raw in enumerate(p.text.splitlines(), 1):
            if raw.lstrip().startswith(("```", "~~~")):
                fence = not fence
                continue
            if fence or raw.lstrip().startswith(("|", "- **Invariant")):
                continue
            if _ORDER_REASON.search(raw):
                out.append(Finding(p.path, i, "P-part-order",
                    "a sentence opens with its reason: say the point first, then the reason (`because …`) "
                    "(spec-format.md, the order of a sentence's parts)"))
            elif _ORDER_PAREN.search(raw):
                out.append(Finding(p.path, i, "P-part-order",
                    "a parenthesis naming a person and a date stands mid-sentence: let it close the sentence "
                    "(spec-format.md, the order of a sentence's parts)"))
    return out


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if not a.startswith("--")]
    flags = {a for a in argv[1:] if a.startswith("--")}
    root = Path(args[0]).resolve() if args else Path(__file__).resolve().parents[2]
    patterns = load_patterns(root)
    if "--census" in flags:
        return census(root, patterns)
    # link / forthcoming / count checks also scan the top-level canonical docs
    extra_docs = [root / n for n in ("log/roadmap.md", "readme.md", "CLAUDE.md",
                                     "how/pressure-testing.md", "community/contributing.md",
                                     "how/spec-format.md")]
    pattern_files = [p.path for p in patterns.values()]
    readme_files = [root / d / "README.md" for d in PATTERN_DIRS] + [root / "library" / "compositions" / "README.md"]
    scan = pattern_files + [f for f in extra_docs if f.exists()] + [f for f in readme_files if f.exists()]
    # de-dup
    scan = sorted(set(scan))

    findings: list[Finding] = []
    findings += check_links(root, scan)
    findings += check_unserved_links(root)
    findings += check_invariant_counts(patterns, scan)
    findings += check_models_present(patterns)
    findings += check_stale_forthcoming(root, patterns, scan)
    findings += check_orphan_forthcoming(root, patterns)
    findings += check_counts(root, patterns)
    findings += check_rests_on_refs(patterns, scan)
    findings += check_constituent_calls(patterns)
    findings += check_atomicity_over_audit(patterns)
    findings += check_rebuild_bound(patterns)
    findings += check_stray_directory(root)
    findings += check_formal_siblings(root, patterns)
    findings += check_stale_census(root, patterns)
    findings += check_acceptance_surface(patterns)
    findings += check_migration_seam(patterns)
    findings += check_end_marker(patterns)
    findings += check_dead_anchors(patterns)
    findings += check_term_coverage(patterns)
    findings += check_seam_injections(patterns)
    findings += check_provenance_drift(root, patterns)
    findings += check_signature_alternation(patterns)
    findings += check_step_reference(patterns)
    findings += check_status_grammar(patterns)
    findings += check_banned_token(root)
    findings += check_banned_application(root)
    findings += check_internal_ids(patterns)
    findings += check_whitelist_gloss(patterns)
    findings += check_term_registry(patterns)
    findings += check_ledger(patterns)
    findings += check_heading_standard(root, patterns)
    findings += check_section_classification(root)
    findings += check_range_form(root)
    findings += check_stripped_links(root)
    findings += check_contract_labels(root)
    findings += check_section_titles(root)
    findings += check_composes_list(patterns)
    findings += check_constituents_agree(patterns)
    findings += check_invariant_numbers(root, patterns)
    findings += check_retired_sign(root)
    findings += check_page_citations(root)
    findings += check_views_current(root)
    findings += check_live_counts(root)
    findings += check_typed_counts(root)
    findings += check_audit_claim(root)
    findings += check_term_kind(root, patterns)
    findings += check_term_prose(root, patterns)
    findings += check_requirement_text(patterns)
    findings += check_pattern_not_page(root, patterns)
    findings += check_no_person(root)
    findings += check_part_order(patterns)
    findings += check_standard_sentences(patterns)
    findings += check_case_rows(patterns)

    findings.sort(key=lambda f: (f.code, str(f.path), f.line))
    for f in findings:
        rel = f.path.relative_to(root)
        tag = " (advisory)" if f.code in ADVISORY_CODES else ""
        print(f"{rel}:{f.line}: [{f.code}]{tag} {f.message}")

    gating = [f for f in findings if f.code not in ADVISORY_CODES]
    advisory = [f for f in findings if f.code in ADVISORY_CODES]

    n_atoms = sum(1 for p in patterns.values() if "/atoms/" in p.path.as_posix())
    n_comps = sum(1 for p in patterns.values() if "/compositions/" in p.path.as_posix())
    n_contracts = len(patterns) - n_atoms - n_comps
    tail = f"{len(gating)} finding(s)"
    if advisory:
        tail += f" + {len(advisory)} advisory (non-gating)"
    print(f"\n— scanned {n_atoms + n_comps} patterns "
          f"({n_atoms} atoms, {n_comps} compositions) and {n_contracts} contract page(s) in a pattern's form; "
          f"{tail}.", file=sys.stderr)
    return 1 if gating else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
