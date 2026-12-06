#!/usr/bin/env python3
"""What re-opens when a rule changes — the citation walker.

`check.py` resolves a citation forward: a reference names a rule that exists.
Nothing walked it backward, and that is how a vacuous check survives a repair.
Lease's Check 6.1 measured the fence margin against the allowance; Fence 5 was
the rule that set the margin; when Fence 5 changed, nothing re-opened the check
that rested on it, and the pair stayed mutually vacuous for a day (council read 8).

A citation here is either kind of dependence a rule can carry:

  * a label — `Fence 5`, `Invariant 2.3`, `record_action step 3.2`;
  * a declared term — `fence margin`, `window`, `under guard` — including a
    term a term's own definition computes over, walked transitively.

Nothing here decides whether a re-read finds anything. The tool names the
reading, the human does it (GRACE-lang Principle 8).

    python3 tools/grace/cites.py 'Fence 5'          # what rests on this
    python3 tools/grace/cites.py --changed HEAD~1   # what today's edits re-open
    python3 tools/grace/cites.py --changed HEAD~1 --paths atoms/lease.md
    python3 tools/grace/cites.py --reach compositions/audit-trail.md --changed HEAD~1
    python3 tools/grace/cites.py --standard          # which families ARE standard, and what each means
    python3 tools/grace/cites.py --promote Housekeeping
    python3 tools/grace/cites.py --promote 'Action wiring' --means 'what the promotion would declare'

The Execution Contract and the grammar are read as specs here: their labelled
rules (`Logic confinement 7`, `Hard invariant 28`) resolve as a pattern's do, and
a rule that cites one by the cross-spec form (`Execution Contract Logic confinement
7`, GRACE-lang Hard invariant 28) is what rests on it. The contract writes its
rules as bold labelled paragraphs and keeps its tombstones in the section titled
*Deleted rules* of execution-contract.hist.md, where a citation of a deleted label
still resolves, as it did while the tombstones stood on the page in the bold form
(unit `execution-contract.md: history and stale names go to the record`); a
citation of a label neither document carries or reserves is what
`contract_citations` finds, and `check.py` gates it.

`--reach <spec path>` prints the one spec's share of that change, a label a line:
its own changed rules and terms, the rules in it that rest on them (a changed
term's definition chain walked to its end), and the rules that cite a changed
rule or term of another spec by the cross-spec form or by the possessive
(`Tamper Evidence's seam`) or a [Marker] link. It prints `nothing` and exits 1
when the change reaches none of the spec: a change that reaches no rule of a
composition reopens nothing of it (Scott, 2026-11-03 16:40Z: "A change reopens
what it reaches, not the page").

`--standard` exists because the standard set's membership went wrong three
times in two days, in two readers, after two corrections: a promoted family is
recorded in a register entry and a changelog and printed by nothing, so the
answer was recalled rather than read. `--promote` stages the hearing and, for a
family already standard, audits it — the maintainer supplies the meaning, the
tool supplies the reading order (Principle 8).
"""
from __future__ import annotations

import difflib
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

# layout.py sits beside this file; `python3 -I cites.py` (pin-count.py runs it so) leaves this folder off sys.path
if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

LABEL = re.compile(
    r"^((?:[A-Za-z_][\w'’-]*)(?: [A-Za-z_][\w'’-]*){0,4} [\d½]+(?:\.\d+)?[a-z]?):\s*(.*)$")
TERM_DECL = re.compile(r"^\s*Term ([^:`]+?): (.*)$")
FENCE = re.compile(r"^\s*```(\w*)")
MIGRATED = re.compile(r"^Term qualifiers:[^\n]*\bmigrated\b", re.M)
# a spec's history sits beside it as `<spec name>.hist.md` and is no spec
HISTORY = "*.hist.md"
NAME_NUM = re.compile(r"( step [\d½]+(?:\.\d+[a-z]?)?| \d+(?:\.\d+)?[a-z]?)$")
# the last number of a range citation, `Operation 3 through 7` (Hard invariant 29)
RANGE_END = re.compile(r" through ([\d½]+(?:\.\d+)?[a-z]?)(?![\w.]\d)")
# A tombstone is its own line (GRACE-lang v0.46): `Deleted: Label. The owner, and why.`
# check.py, ir.py and lint.py read the form from here.
TOMBSTONE = re.compile(r"^Deleted: ((?:[A-Za-z_][\w'’-]*)(?: [A-Za-z_][\w'’-]*){0,4} [\d½]+(?:\.\d+)?[a-z]?)"
                       r"\. \S.*\.$")
# Where a tombstone lives (GRACE-lang Hard invariant 25, v0.71): on the page
# until the pattern is done, then in the section titled *Deleted rules* of its
# history file, each group under the heading it sat under, in a bare fence.
# Every tool that reads a tombstone reads both places, through deleted_rules.
DELETED_RULES = "Deleted rules"
_H2 = re.compile(r"^## (.*?)\s*$")


def history_file(path: Path) -> Path:
    """A spec's history file, `<spec name>.hist.md` beside it."""
    if path.name.endswith(".hist.md"):
        return path
    return path.with_name(path.stem + ".hist.md")


def deleted_rules_of(text: str) -> list[tuple[int, str]]:
    """The lines inside the bare fences of the section titled *Deleted rules* in
    a history file's text: (1-based line, the line as written). A heading inside
    a fence opens no section."""
    out: list[tuple[int, str]] = []
    on = fence = bare = False
    for i, raw in enumerate(text.split("\n"), start=1):
        fm = FENCE.match(raw)
        if fm:
            if fence:
                fence = False
            else:
                fence, bare = True, fm.group(1) == ""
            continue
        if fence:
            if on and bare:
                out.append((i, raw))
            continue
        h2 = _H2.match(raw)
        if h2:
            on = h2.group(1) == DELETED_RULES
    return out


def deleted_rules(path: Path) -> list[tuple[int, str]]:
    """deleted_rules_of the history file beside the spec at `path`; nothing when
    the spec has no history file."""
    hist = history_file(path)
    if hist == path or not hist.is_file():
        return []
    return deleted_rules_of(hist.read_text(encoding="utf-8"))


def _num_key(num: str) -> tuple[int, ...]:
    return tuple(int(x) for x in re.findall(r"\d+", num))


def in_range(label: str, family: str, first: str, last: str) -> bool:
    """Whether a range citation covers `label` — `family` and `first` as the
    citation writes them (`Invariant`, ` 2.1`; `reconcile`, ` step 5.2`), `last`
    the bare number after *through*. Both ends are included, and a range of
    majors covers their minors: `Invariant 1 through 4` covers `Invariant 4.2`."""
    m = NAME_NUM.search(label)
    if not m or label[:m.start()] != family:
        return False
    if m.group(1).startswith(" step ") != first.startswith(" step "):
        return False
    lo, hi, k = _num_key(first), _num_key(last), _num_key(m.group(1))
    return lo <= k[:len(lo)] and k[:len(hi)] <= hi


CONTRACT = "execution-contract.md"
# where the two method documents the tools read sit (unit `library: the files match the tree`)
CONTRACT_PATH = "library/execution-contract.md"
GRAMMAR_PATH = "how/GRACE-lang.md"
# the contract's rules are bold labelled paragraphs, `**Logic confinement 7: Title.** Text`,
# or bold labelled list items, `- **Conformance 1:** Text`
CONTRACT_RULE = re.compile(
    r"^(?:- )?\*\*((?:[A-Z][A-Za-z'’-]*)(?: [a-z][A-Za-z'’-]*){0,3} [\d½]+(?:\.\d+)?[a-z]?):\*{0,2}\s*(.*)$")
# a citation of a label of the contract or of the grammar, by the cross-spec form
# (GRACE-lang Hard invariant 28), with the grammar's version before it where one is named
CONTRACT_CITATION = re.compile(
    r"(?<![\w-])(Execution Contract|GRACE-lang)(?: v\d+(?:\.\d+)*,)? "
    r"((?:[A-Z][a-z]+)(?: [a-z]+){0,2}) ([\d½]+(?:\.\d+)?[a-z]?)(?![\w.]\d)")
CODE_SPAN = re.compile(r"`[^`\n]*`")


@dataclass
class Spec:
    path: Path
    rules: dict[str, int] = field(default_factory=dict)      # label -> line
    text_of: dict[str, str] = field(default_factory=dict)    # label -> statement
    terms: dict[str, tuple[int, str]] = field(default_factory=dict)
    # label -> (the file the tombstone stands in, its line, the owner and why):
    # the page's own, then its history file's *Deleted rules*
    tombstones: dict[str, tuple[Path, int, str]] = field(default_factory=dict)


def parse_contract(path: Path) -> Spec:
    """The Execution Contract's labelled rules, as a pattern's are read: a label,
    the line it stands on and its statement, and its tombstones, from the section
    titled *Deleted rules* of its history file. It carries no terms."""
    spec = Spec(path)
    in_fence = False
    for i, raw in enumerate(path.read_text(encoding="utf-8").split("\n"), start=1):
        if FENCE.match(raw):
            in_fence = not in_fence
            continue
        m = None if in_fence else CONTRACT_RULE.match(raw.strip())
        if m:
            spec.rules[m.group(1)] = i
            spec.text_of[m.group(1)] = m.group(2).replace("**", "")
    for i, raw in deleted_rules(path):
        tm = TOMBSTONE.match(raw.strip())
        if tm:
            spec.tombstones.setdefault(tm.group(1), (history_file(path), i,
                                                     raw.strip()[len("Deleted: " + tm.group(1) + ". "):]))
    return spec


def parse(path: Path) -> Spec:
    if path.name == CONTRACT:
        return parse_contract(path)
    spec = Spec(path)
    lines = path.read_text(encoding="utf-8").split("\n")
    in_fence = normative = False
    for i, raw in enumerate(lines, start=1):
        fm = FENCE.match(raw)
        if fm:
            in_fence = not in_fence
            normative = False
            if in_fence and fm.group(1) == "":
                # a bare fence is normative when its first line is a rule or a
                # tombstone (GRACE-lang Force 18)
                first = next((x.strip() for x in lines[i:] if x.strip()), "")
                normative = bool(LABEL.match(first)) and not first.startswith(
                    ("NOTE:", "WHY:", "UX:", "PROVISIONAL:")) or first.startswith("Deleted:")
            continue
        dm = TERM_DECL.match(raw)
        if dm:
            spec.terms[dm.group(1)] = (i, dm.group(2))
            continue
        if not normative:
            continue
        tm = TOMBSTONE.match(raw.strip())
        if tm:
            spec.tombstones.setdefault(tm.group(1), (path, i, raw.strip()[len("Deleted: " + tm.group(1) + ". "):]))
            continue
        lm = LABEL.match(raw.strip())
        if lm and not raw.strip().startswith(("NOTE:", "WHY:", "UX:", "PROVISIONAL:")):
            spec.rules[lm.group(1)] = i
            spec.text_of[lm.group(1)] = lm.group(2)
    for i, raw in deleted_rules(path):
        tm = TOMBSTONE.match(raw.strip())
        if tm:
            spec.tombstones.setdefault(tm.group(1), (history_file(path), i,
                                                     raw.strip()[len("Deleted: " + tm.group(1) + ". "):]))
    return spec


def _label_pattern(labels: set[str]) -> re.Pattern | None:
    names = {NAME_NUM.sub("", lab) for lab in labels}
    names = {n for n in names if n}
    if not names:
        return None
    alt = "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))
    return re.compile(r"(?<![\w-])(" + alt + r")( step [\d½]+(?:\.\d+[a-z]?)?| \d+(?:\.\d+)?[a-z]?)(?![\w.]\d)")


def uses(text: str, spec: Spec, lab_re, holder: str) -> tuple[set[str], set[str]]:
    """The labels and the terms one piece of text rests on."""
    labels, terms = set(), set()
    if lab_re:
        for m in lab_re.finditer(text):
            ref = m.group(1) + m.group(2)
            if ref in spec.rules and ref != holder:
                labels.add(ref)
            end = RANGE_END.match(text, m.end())
            if end:
                labels |= {lab for lab in spec.rules if lab != holder
                           and in_range(lab, m.group(1), m.group(2), end.group(1))}
    for name in spec.terms:
        if name != holder and _term_use(name).search(text):
            terms.add(name)
    return labels, terms


def _term_use(name: str) -> re.Pattern:
    """A use of a declared term in prose: its name, or its name in the plural
    (Privileged Access Provisioning Final Critique 10: `Term terminal chain action` was
    read as the terminal chain actions by two rules that a reach built on the
    singular alone missed; the reading set missed them with it)."""
    forms = [re.escape(name) + "(?:e?s)?"]
    if name.endswith("y"):
        forms.append(re.escape(name[:-1]) + "ies")
    return re.compile(r"(?<![\w-])(?:" + "|".join(forms) + r")(?![\w-])")


def term_chain(spec: Spec, seed_terms: set[str]) -> set[str]:
    """The changed terms and every term defined over one, walked to the end:
    a term whose definition rests on a changed term is itself changed."""
    lab_re = _label_pattern(set(spec.rules))
    changed_terms = set(seed_terms)
    growing = True
    while growing:
        growing = False
        for name, (_, body) in spec.terms.items():
            if name in changed_terms:
                continue
            _, used = uses(body, spec, lab_re, name)
            if used & changed_terms:
                changed_terms.add(name)
                growing = True
    return changed_terms


def reopened_by(spec: Spec, seeds: set[str]) -> dict[str, set[str]]:
    """What a change to `seeds` puts back in front of a reader.

    A definition chain is walked to its end — a term defined over a changed
    term is itself changed — and rules are the last hop, never a step in the
    walk. Walking rule to rule to rule re-opens the whole document, which is
    the same as re-opening nothing.
    """
    lab_re = _label_pattern(set(spec.rules))
    seed_labels = {s for s in seeds if not s.startswith("`")}
    seed_terms = {s.strip("`") for s in seeds if s.startswith("`")}

    changed_terms = term_chain(spec, seed_terms)

    out: dict[str, set[str]] = {}
    for name in changed_terms - seed_terms - CATEGORY_NAMES:
        _, used = uses(spec.terms[name][1], spec, lab_re, name)
        out[f"`{name}`"] = {f"`{x}`" for x in used & changed_terms}
    for label, text in spec.text_of.items():
        if label in seed_labels:
            continue
        cited, used = uses(text, spec, lab_re, label)
        via = (cited & seed_labels) | {f"`{x}`" for x in used & changed_terms}
        if via:
            out[label] = via
    return out


def spec_name(path: Path) -> str:
    """A spec's name as Hard invariant 28 writes it: the file stem, spaced."""
    if path.name == "GRACE-lang.md":
        return "GRACE-lang"
    return " ".join(w.capitalize() for w in path.stem.split("-"))


def across(specs: list[Spec], seeds: dict[Path, set[str]]) -> dict[str, list[str]]:
    """Rules in other specs that cite a changed rule by the cross-spec form —
    `Tamper Evidence Invariant 1` (GRACE-lang Hard invariant 28). A citation
    the corpus can make is a citation something has to walk."""
    wanted: list[tuple[str, str]] = []
    ranged: list[tuple[str, str, str]] = []   # spec name, label, origin
    termed: list[tuple[str, re.Pattern, str]] = []   # ref, pattern, origin
    for path, labels in seeds.items():
        name = spec_name(path)
        for label in labels:
            if label.startswith("`"):
                term = label.strip("`")
                if term in CATEGORY_NAMES:
                    continue
                # a term is cited across specs in two forms: the possessive
                # (`Tamper Evidence's seam`) and a [Marker] link into the spec
                # (`[seam](../atoms/tamper-evidence.md#seam)`)
                slug = re.escape(term.lower().replace(" ", "-"))
                termed.append((f"{name}'s {term}", re.compile(
                    r"(?<![\w-])" + re.escape(name) + r"['’]s " + re.escape(term) + r"(?![\w-])"), path.name))
                termed.append((f"{name}'s {term}", re.compile(
                    r"\[[^\]]*\]\([^)\s]*" + re.escape(path.name) + r"#" + slug + r"\)"
                    r"|\[" + re.escape(term) + r"\]\([^)\s]*" + re.escape(path.name) + r"(?:#[^)\s]*)?\)",
                    re.I), path.name))
                continue
            wanted.append((f"{name} {label}", path.name))
            ranged.append((name, label, path.name))
            group = re.match(r"^(.*?) (\d+)\.\d+[a-z]?$", label)
            if group:
                wanted.append((f"{name} {group.group(1)} {group.group(2)}", path.name))
    # a citation names its spec, so a line that names none of the changed specs
    # cites nothing of them: test the names first, the labels only past that
    names = {spec_name(path) for path in seeds}
    by_name: dict[str, list[tuple[str, str]]] = {}
    for ref, origin in wanted:
        by_name.setdefault(next(n for n in names if ref.startswith(n + " ")), []).append((ref, origin))

    def hits(text: str, origin_name: str) -> set[str]:
        present = [n for n in by_name if n in text]
        found = {ref for n in present for ref, origin in by_name[n] if ref in text and origin != origin_name}
        if termed and any(n + "’s" in text or n + "'s" in text or ".md" in text for n in names):
            found |= {ref for ref, pat, origin in termed if origin != origin_name and pat.search(text)}
        # a range citation cites every label between its ends (Hard invariant 29)
        for m in (CROSS_REF.finditer(text) if " through " in text else ()):
            end = RANGE_END.match(text, m.end())
            if not end:
                continue
            fam = NAME_NUM.search(m.group(2))
            for name, label, origin in ranged:
                if (m.group(1) == name and origin != origin_name and fam and
                        in_range(label, m.group(2)[:fam.start()], fam.group(1), end.group(1))):
                    found.add(f"{name} {label}")
        return found

    out: dict[str, list[str]] = {}
    for spec in specs:
        rule_lines = set(spec.rules.values())
        for label, text in spec.text_of.items():
            for ref in hits(text, spec.path.name):
                out.setdefault(ref, []).append(
                    f"{spec.path.name}:{spec.rules[label]}: {label}")
        # a citation in prose carries no obligation and still sends a reader
        for i, raw in enumerate(spec.path.read_text(encoding="utf-8").split("\n"), start=1):
            if i in rule_lines:
                continue
            for ref in hits(raw, spec.path.name):
                out.setdefault(ref, []).append(f"{spec.path.name}:{i}: (prose)")
    return out


CATEGORY_NAMES = {"actors", "records", "record verbs", "value sets", "bounds",
                  "cadences", "terms", "qualifiers", "composing patterns", "cited"}
_RULE_FAMILIES = "### Rule families"


def rule_families(spec_format_path=None) -> list[dict[str, str]]:
    """The standard label families, read from the table titled *Rule families*
    in spec-format.md's section *Heading standard*: one row a family, its
    `family`, the `heading` it labels, the `shape` (atom, composition or both)
    and its `meaning` (GRACE-lang v0.72, Standard label 1).

    This set was hand-copied here for four versions. It happened to be correct
    every time it was read, which is the only reason the drift never showed:
    a family the grammar declares and this file has not heard of is reported as
    a non-standard family spreading across specs, and a family this file lists
    that the grammar has dropped is silently exempt from that report. Council
    read 35 asked whether the tools knew `Capability requirement`; they did,
    by luck rather than by derivation. Same cure as check.py's category set —
    read the declaration, exit rather than guess (Closed vocabulary 1). Until
    v0.72 the declaration was the grammar's `Term standard label family` line,
    a second list beside spec-format's heading tables that disagreed with them
    (the review of 2026-11-10); the table now holds the one list, beside the
    headings its families label, and the Term line names the table."""
    f = Path(spec_format_path) if spec_format_path else Path(__file__).resolve().parents[2] / "how" / "spec-format.md"
    try:
        text = f.read_text(encoding="utf-8")
    except OSError:
        text = ""
    start = text.find(_RULE_FAMILIES + "\n")
    rows: list[dict[str, str]] = []
    if start >= 0:
        for line in text[start:].split("\n")[1:]:
            if line.startswith("#") or line.strip() == "---":
                break
            if not line.lstrip().startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) != 4 or cells[0] in ("Family", "") or set(cells[0]) <= set("-:"):
                continue
            rows.append({"family": cells[0], "heading": cells[1], "shape": cells[2], "meaning": cells[3]})
    if not rows:
        raise SystemExit(
            "cites.py: spec-format.md carries no `### Rule families` table; the "
            "standard set has no authority to derive from (GRACE-lang Standard label 1)")
    return rows


def standard_families(spec_format_path=None) -> set[str]:
    """The standard label families' names, from the table `rule_families` reads."""
    return {r["family"] for r in rule_families(spec_format_path)}


def __getattr__(name: str):
    # STANDARD_FAMILIES is read on first use, not on import: the reach and the
    # citation walk need no family list, and a corpus without the table (a
    # test's throwaway repo) can still be walked; every reader of the set
    # still exits rather than guess.
    if name == "STANDARD_FAMILIES":
        value = standard_families()
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


LABEL_PARTS = re.compile(
    r"^(?P<name>.+?)(?: step (?P<step>[\d½]+)\.(?P<sn>\d+)| (?P<major>\d+)\.(?P<minor>\d+)| (?P<num>\d+))(?P<letter>[a-z]?)$")
CROSS_REF = re.compile(
    r"(?<![\w-])([A-Z][A-Za-z-]*(?: [A-Z][A-Za-z-]*){0,3}) "
    r"((?:[A-Z][a-z]+|[a-z_]+)(?: [a-z]+){0,2} \d+(?:\.\d+)?[a-z]?)(?![\w.]\d)")


_GLOSS_WORD = re.compile(r"[a-z]+")
_GLOSS_STOP = frozenset(
    "the a an of to in on at by for and or with is are as it its this that what one every "
    "any no not nothing something whose which than then from".split())


def standard_glosses(spec_format_path=None) -> dict[str, str]:
    """Each standard family with the meaning the table titled *Rule families*
    states for it, in the table's order. Derived, never copied, for the
    reason `rule_families` gives."""
    return {r["family"]: r["meaning"] for r in rule_families(spec_format_path)}


def _content(s: str) -> set[str]:
    return {w for w in _GLOSS_WORD.findall(s.lower())
            if w not in _GLOSS_STOP and len(w) > 2}


def promote(specs: list["Spec"], family: str, means: str | None) -> int:
    """Stage a promotion hearing, or audit a family already standard.

    `Standard label 2` forbids a specification redeclaring a standard label
    family, so a promotion silently converts every local restatement of the
    candidate's meaning into a defect. Four sites were converted that way
    across three promotions — Customer Onboarding's `reconciliation`, Actor
    Suspension's `sweep`, Attributed Permissions Admin's `failed-grant leg`,
    Idempotent Reservation's `eviction leg` — and nothing reported any of
    them; each was caught by a human reading the specs the promotion named
    (council reads 69, 71, the docket row opened at 72).

    This is not a classifier and does not decide. The maintainer supplies the
    meaning the promotion would declare (Principle 8); the
    tool supplies the reading order, ranking each member spec's `Term`
    declarations by how much of that meaning they already carry. A verdict
    from word overlap would be a second owner for a judgment the grammar
    reserves to a person — and `Audit arm`'s meaning is written in the
    corpus's commonest nouns, so such a verdict fires on innocent entries."""
    glosses = standard_glosses()
    standard = family in glosses
    if standard:
        means = means or glosses[family]
        print(f"{family} — already standard. spec-format.md's table *Rule families* states it: {means}")
        print("  (this run is a standing audit, not a hearing)")
    else:
        print(f"{family} — not in the standard set.")
        if not means:
            print("  no meaning supplied. A hearing needs the meaning the promotion "
                  "would declare; pass --means \"…\". The maintainer decides every "
                  "promotion (Principle 8).")
            return 2
    members = [(s, sum(1 for lab in s.rules if NAME_NUM.sub("", lab) == family))
               for s in specs]
    members = sorted([(s, n) for s, n in members if n], key=lambda r: -r[1])
    print(f"\n  {len(members)} specification(s) name it, {sum(n for _, n in members)} rules:")
    for s, n in members:
        print(f"    {spec_name(s.path):<34}{n:>4}")
    if not standard:
        print(f"  Standard label 4: three specifications make it a candidate — "
              f"{'met' if len(members) >= 3 else 'NOT met'}.")
    want = _content(means)
    rows = []
    for s, _ in members:
        for term, (line, text) in s.terms.items():
            shared = want & _content(text)
            if len(shared) >= 2:
                rows.append((len(shared), spec_name(s.path), term, line, sorted(shared)))
    print(f"\n  `Term` declarations in the member specs, most of the meaning first —"
          f"\n  every one of these is a Standard label 2 defect if it states the meaning "
          f"rather than pointing at the spec's own rules:")
    if not rows:
        print("    none carrying two words of it.")
    for n, name, term, line, shared in sorted(rows, key=lambda r: (-r[0], r[1], r[2])):
        print(f"    {n}  {name}:{line}  `{term}` — {', '.join(shared)}")
    print(f"\n— {len(rows)} declaration(s) to read. Standard label 7's drift pass is not "
          f"mechanical: read the rules, not this list (Principle 8).")
    return 0


def into(specs: list[Spec], target: str) -> dict[str, list[str]]:
    """Every rule in the corpus citing the named spec, by cited label. Run it
    before rewriting a spec: a label the corpus cites is a label that keeps its
    number, or a citation that breaks silently (Hard invariant 28)."""
    # a range's labels between its ends: the rules, and for the contract the labels
    # its history file's tombstones reserve, which stood on the page as bold labels
    # until they moved (`Execution Contract Store 1 through 4`)
    theirs = next((set(s.rules) | (set(s.tombstones) if s.path.name == CONTRACT else set())
                   for s in specs if spec_name(s.path) == target), set())

    def cited(text: str, own: set[str]) -> list[str]:
        found: list[str] = []
        for m in CROSS_REF.finditer(text):
            if m.group(1) != target or f"{m.group(1)} {m.group(2)}" in own:
                continue
            found.append(m.group(2))
            # a range citation cites every label between its ends (Hard invariant 29)
            end = RANGE_END.match(text, m.end())
            fam = NAME_NUM.search(m.group(2))
            if end and fam:
                found += sorted(lab for lab in theirs if lab != m.group(2) and
                                in_range(lab, m.group(2)[:fam.start()], fam.group(1), end.group(1)))
        return found

    out: dict[str, list[str]] = {}
    for spec in specs:
        if spec_name(spec.path) == target:
            continue
        rule_lines = set(spec.rules.values())
        own = set(spec.rules)
        for label, text in spec.text_of.items():
            for ref in cited(text, own):
                out.setdefault(ref, []).append(
                    f"{spec.path.name}:{spec.rules[label]}: {label}")
        # a citation in prose carries no obligation and still sends a reader
        for i, raw in enumerate(spec.path.read_text(encoding="utf-8").split("\n"), start=1):
            if i in rule_lines:
                continue
            for ref in cited(raw, own):
                out.setdefault(ref, []).append(f"{spec.path.name}:{i}: (prose)")
    return out


def specs_with_rules(root: Path, paths: list[Path] | None) -> list[Spec]:
    if paths:
        candidates = paths
    else:
        import layout  # a contract page in a pattern's form is read as a spec, beside the atoms (Contact Layer)
        candidates = [root / GRAMMAR_PATH, root / CONTRACT_PATH] + sorted([*root.glob("library/atoms/*.md"), *root.glob("library/atoms/*.idd")]) + \
                     [root / c for c in layout.RULE_CONTRACTS] + \
                     sorted([*root.glob("library/compositions/*.md"), *root.glob("library/compositions/*.idd")])
    out = []
    for p in candidates:
        if not p.exists() or p.match(HISTORY):
            continue
        text = p.read_text(encoding="utf-8")
        # a spec says it is migrated; the tools never guess it from a fence
        if p.name not in ("GRACE-lang.md", CONTRACT) and not MIGRATED.search(text):
            continue
        spec = parse(p)
        if spec.rules:
            out.append(spec)
    return out


def contract_labels(root: Path) -> dict[str, set[str]]:
    """The labels a citation by the cross-spec form can name in the two documents
    every specification cites: `Execution Contract <label>` and `GRACE-lang <label>`.
    The contract's include the labels its history file's *Deleted rules* reserve:
    its tombstones stood on the page as bold labels, citable, until they moved there,
    and a pattern's dated Decisions still cite them (`Execution Contract Store 1
    through 4`). An empty set for a document the root does not carry."""
    out: dict[str, set[str]] = {}
    for owner, name in (("Execution Contract", CONTRACT_PATH), ("GRACE-lang", GRAMMAR_PATH)):
        path = root / name
        if not path.exists():
            out[owner] = set()
            continue
        spec = parse(path)
        out[owner] = set(spec.rules) | (set(spec.tombstones) if name == CONTRACT_PATH else set())
    return out


def contract_citations(text: str, labels: dict[str, set[str]]) -> list[tuple[str, str]]:
    """The citations in `text` of a label the contract or the grammar does not
    carry: (the citation as written, the label it names). A code span quotes
    literal text and cites nothing. A range citation names its last label too
    (Hard invariant 29), and a citation of a major (`Invariant 2`) resolves to a
    rule where a minor of it exists. Only the label right after the owner's name
    is read: a list written after it (`Read 1 and Read 4`) is not walked."""
    def carried(owner: str, label: str) -> bool:
        return label in labels[owner] or any(
            lab.startswith(label + ".") or re.fullmatch(re.escape(label) + "[a-z]", lab)
            for lab in labels[owner])

    out: list[tuple[str, str]] = []
    text = CODE_SPAN.sub("", text)
    for m in CONTRACT_CITATION.finditer(text):
        owner, family = m.group(1), m.group(2)
        if not labels.get(owner):
            continue
        refs = [f"{family} {m.group(3)}"]
        end = RANGE_END.match(text, m.end())
        if end:
            refs.append(f"{family} {end.group(1)}")
        for ref in refs:
            if not carried(owner, ref):
                out.append((f"{owner} {ref}", ref))
    return out


def changed_seeds(root: Path, rev: str, spec: Spec) -> set[str]:
    """The rules and terms of `spec` whose lines differ from `rev`. The page is read at `rev`
    under the path it had then, and both copies are compared link-neutral (tools/grace/layout.py):
    `library: the files match the tree` moved every page and rewrote its links, which changed no
    rule, so a move reaches nothing; any other change shows as before."""
    import layout
    rel = spec.path.relative_to(root).as_posix()
    before, at = layout.found_at(root, rev, rel)
    now = spec.path.read_text(encoding="utf-8")
    if before is None:
        lines = ["+" + ln for ln in now.split("\n")]
    else:
        lines = [ln for ln in difflib.unified_diff(layout.neutral(before, at).split("\n"),
                                                    layout.neutral(now, rel).split("\n"), lineterm="", n=0)]
    seeds: set[str] = set()
    for line in lines:
        if not line or line[0] not in "+-" or line.startswith(("+++", "---")):
            continue
        body = line[1:].strip()
        lm = CONTRACT_RULE.match(body) if spec.path.name == CONTRACT else LABEL.match(body)
        if lm and lm.group(1) in spec.rules:
            seeds.add(lm.group(1))
        dm = TERM_DECL.match(body)
        if dm and dm.group(1) in spec.terms:
            seeds.add(f"`{dm.group(1)}`")
    if spec.path.name == CONTRACT:
        seeds -= moved_to_record(root, rev, spec, seeds)
    return seeds


def _squash(text: str) -> str:
    return " ".join(text.split())


def moved_to_record(root: Path, rev: str, spec: Spec, seeds: set[str]) -> set[str]:
    """The contract labels among `seeds` whose paragraph differs from its text at
    `rev` only by sentences that now stand in the contract's history file: a
    sentence of history moved to the record is no change to the rule (unit
    `execution-contract.md: history and stale names go to the record`, which owed
    no round), as a tombstone moved to a history file is none."""
    hist = history_file(spec.path)
    if not hist.exists():
        return set()
    import layout
    shown = layout.text_at(root, rev, spec.path.relative_to(root).as_posix())
    if shown is None:
        return set()
    record = _squash(hist.read_text(encoding="utf-8"))

    def paragraphs(text: str) -> dict[str, str]:
        out: dict[str, str] = {}
        for line in text.split("\n"):
            lm = CONTRACT_RULE.match(line.strip())
            if lm:
                out.setdefault(lm.group(1), line.strip())
        return out

    before = paragraphs(shown)
    after = paragraphs(spec.path.read_text(encoding="utf-8"))
    same: set[str] = set()
    for label in seeds:
        if label not in before or label not in after:
            continue
        kept = [sentence for sentence in re.split(r"(?<=[.!?])\s+", before[label])
                if _squash(sentence) not in record]
        if _squash(" ".join(kept)) == _squash(after[label]) or _only_cut(before[label], after[label], record):
            same.add(label)
    return same


# a cut of fewer words than this is a change to a rule, whatever the record holds
CUT_WORDS = 8


def _only_cut(before: str, after: str, record: str) -> bool:
    """True when `after` is `before` with whole runs of words cut, each run of at
    least CUT_WORDS words and found, in the same order, in the record: a clause
    of history moved out of a sentence that stays (case and punctuation aside)."""
    words = lambda text: re.findall(r"\w+", text.lower())
    old, new, held = words(before), words(after), " " + " ".join(words(record)) + " "
    for tag, i1, i2, _j1, _j2 in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        if tag != "delete" or i2 - i1 < CUT_WORDS or " " + " ".join(old[i1:i2]) + " " not in held:
            return False
    return True


def expanded(spec: Spec, seeds: set[str]) -> set[str]:
    """`seeds` with every term a changed term's definition chain reaches: what
    another spec cites of a changed term, it cites of the whole chain."""
    chain = term_chain(spec, {s.strip("`") for s in seeds if s.startswith("`")})
    return seeds | {f"`{name}`" for name in chain}


def reach(root: Path, rev: str, target: Path) -> list[str] | None:
    """The rules of one spec a diff reaches, in the order the spec writes them:
    its own changed rules and terms, the rules of it that rest on them, and the
    rules of it that cite a changed rule or term of another spec. None where the
    spec is not one the tools read."""
    corpus = specs_with_rules(root, None)
    spec = next((s for s in corpus if s.path.resolve() == target.resolve()), None)
    if spec is None:
        return None
    seeds_by_path = {s.path: expanded(s, changed_seeds(root, rev, s)) for s in corpus}
    mine = seeds_by_path[spec.path]
    held: dict[str, int] = {}
    for seed in mine:
        if seed.startswith("`"):
            if seed.strip("`") in spec.terms and seed.strip("`") not in CATEGORY_NAMES:
                held[f"Term {seed.strip('`')}"] = spec.terms[seed.strip("`")][0]
        else:
            held[seed] = spec.rules[seed]
    for holder in reopened_by(spec, mine):
        held[holder] = spec.rules.get(holder) or spec.terms[holder.strip("`")][0]
        if holder.startswith("`"):
            held[f"Term {holder.strip('`')}"] = held.pop(holder)
    prefix = f"{spec.path.name}:"
    for sites in across(corpus, seeds_by_path).values():
        for site in sites:
            if site.startswith(prefix) and not site.endswith(": (prose)"):
                _, line, label = site.split(":", 2)
                held[label.strip()] = int(line)
    return [label for label, _ in sorted(held.items(), key=lambda kv: (kv[1], kv[0]))]


def report(spec: Spec, seeds: set[str]) -> int:
    if not seeds:
        return 0
    reopened = reopened_by(spec, seeds)
    rel = spec.path.name
    if not reopened:
        print(f"{rel}: {len(seeds)} changed, nothing rests on {'it' if len(seeds) == 1 else 'them'}")
        return 0
    print(f"{rel}: {len(seeds)} changed — {len(reopened)} to re-read")
    for holder in sorted(reopened):
        where = spec.rules.get(holder) or spec.terms.get(holder.strip("`"), (0, ""))[0]
        via = ", ".join(sorted(reopened[holder]))
        print(f"  {rel}:{where}: {holder} rests on {via}")
    return len(reopened)


def main(argv: list[str]) -> int:
    return run(Path(__file__).resolve().parents[2], argv)


def run(root: Path, argv: list[str]) -> int:
    args = [a for a in argv[1:] if not a.startswith("--")]
    rev = None
    if "--changed" in argv:
        i = argv.index("--changed")
        rev = argv[i + 1] if i + 1 < len(argv) else "HEAD"
        if rev in args:
            args.remove(rev)
    if "--reach" in argv:
        i = argv.index("--reach")
        target = argv[i + 1] if i + 1 < len(argv) and not argv[i + 1].startswith("--") else None
        if not target:
            print("cites.py --reach <spec path> --changed <base>")
            return 2
        reached = reach(root, rev or "HEAD", Path(target) if Path(target).is_absolute() else root / target)
        if reached is None:
            print(f"— {target} is not a migrated spec the tools read.")
            return 2
        print("\n".join(reached) if reached else "nothing")
        return 0 if reached else 1
    paths = None
    if "--paths" in argv:
        i = argv.index("--paths")
        paths = [Path(a) if Path(a).is_absolute() else root / a for a in argv[i + 1:]
                 if not a.startswith("--")]
        args = [a for a in args if (root / a) not in paths and Path(a) not in paths]

    specs = specs_with_rules(root, paths)
    total = 0

    if "--standard" in argv:
        rows = rule_families()
        print(f"the standard label families — {len(rows)}, as spec-format.md's table "
              f"*Rule families* lists them (GRACE-lang Standard label 1):")
        for i, r in enumerate(rows, start=1):
            print(f"  {i:>2}. {r['family']} — {r['meaning']} [{r['heading']}; {r['shape']}]")
        print("— a family here is standard; a specification MUST NOT redeclare one "
              "(Standard label 2).")
        return 0

    if "--promote" in argv:
        i = argv.index("--promote")
        fam = argv[i + 1] if i + 1 < len(argv) and not argv[i + 1].startswith("--") else None
        means = None
        if "--means" in argv:
            j = argv.index("--means")
            means = argv[j + 1] if j + 1 < len(argv) else None
        if not fam:
            print("cites.py --promote <Family> [--means \"the meaning the promotion declares\"]")
            return 2
        return promote(specs, fam, means)
    if "--unchecked" in argv:
        # the inverse of K-check-bare: a rule no check names. A rule with no
        # check is a claim nobody audits — the silence is the finding (council read 11).
        i = argv.index("--unchecked")
        stem = argv[i + 1] if i + 1 < len(argv) and not argv[i + 1].startswith("--") else None
        for spec in specs_with_rules(root, paths):
            if stem and spec.path.stem != stem:
                continue
            lab_re = _label_pattern(set(spec.rules))
            checked: set[str] = set()
            for label, text in spec.text_of.items():
                parts = LABEL_PARTS.match(label)
                if not parts or parts.group("name") not in ("Check", "External check"):
                    continue
                if lab_re:
                    for m in lab_re.finditer(text):
                        checked.add(m.group(1) + m.group(2))
                        grp = re.match(r"^(.*?) (\d+)\.\d+[a-z]?$", m.group(1) + m.group(2))
                        if grp:
                            checked.add(f"{grp.group(1)} {grp.group(2)}")
            bare = [lab for lab in spec.rules
                    if (LABEL_PARTS.match(lab) or None) and
                    LABEL_PARTS.match(lab).group("name") not in ("Check", "External check")
                    and lab not in checked]
            if not spec.rules or not checked:
                print(f"{spec.path.name}: no checks — nothing audits any of its {len(spec.rules)} rules")
                continue
            by_family: dict[str, list[str]] = {}
            for lab in bare:
                by_family.setdefault(LABEL_PARTS.match(lab).group("name"), []).append(lab)
            print(f"{spec.path.name}: {len(bare)} of {len(spec.rules)} rules named by no check")
            # an unchecked invariant is the one that matters: a claim the spec
            # makes about every reachable state, and nothing tests it
            for fam in ("Invariant", "Identity", "State"):
                if fam in by_family:
                    labs = sorted(by_family.pop(fam))
                    print(f"  {fam}: {len(labs)} unchecked — {', '.join(labs[:8])}"
                          + (" …" if len(labs) > 8 else ""))
            rest = ", ".join(f"{f} ({len(v)})" for f, v in sorted(by_family.items()))
            if rest:
                print(f"  elsewhere: {rest}")
        return 0
    if "--drift" in argv:
        # the same name, declared twice, differently — and the same label family
        # carrying different rules in two specs. The corpus's error mass moved
        # between the documents; this is the walker pointed there (council read 10).
        corpus = specs_with_rules(root, None)
        decls: dict[str, list[tuple[str, str]]] = {}
        families: dict[str, set[str]] = {}
        for spec in corpus:
            for name, (_, body) in spec.terms.items():
                if name in CATEGORY_NAMES:
                    continue
                decls.setdefault(name, []).append((spec.path.name, body.strip()))
            for label in spec.rules:
                parts = LABEL_PARTS.match(label)
                if parts:
                    families.setdefault(parts.group("name"), set()).add(spec.path.name)
        term_drift = {n: v for n, v in decls.items()
                      if len(v) > 1 and len({b for _, b in v}) > 1}
        standard = standard_families()
        family_spread = {f: s for f, s in families.items()
                         if len(s) > 1 and f not in standard}
        if term_drift:
            print(f"terms declared more than one way — {len(term_drift)}:")
            for name in sorted(term_drift):
                print(f"  `{name}`")
                for path, body in term_drift[name]:
                    print(f"      {path}: {body[:110]}")
        if family_spread:
            print(f"label families outside the standard set, used in more than one spec — {len(family_spread)}:")
            for fam in sorted(family_spread):
                print(f"  {fam}: {', '.join(sorted(family_spread[fam]))}")
        if not term_drift and not family_spread:
            print("— no term declared two ways, no local family spread across specs.")
        return 0
    if "--terms" in argv:
        i = argv.index("--terms")
        name = argv[i + 1] if i + 1 < len(argv) else ""
        # every declaration of one name, across the corpus: a term is one
        # concept or it is several wearing one name (council read 9)
        seen = []
        for spec in specs_with_rules(root, None):
            if name in spec.terms:
                line, body = spec.terms[name]
                seen.append((spec.path.name, line, body))
        if not seen:
            print(f"— no spec declares `{name}`.")
            return 0
        print(f"`{name}`: {len(seen)} declaration(s)")
        for path, line, body in seen:
            print(f"  {path}:{line}: {body}")
        if len(seen) > 1:
            print("— one name, several declarations. A reader of two specs reads both.")
        return 0
    if "--queue" in argv:
        # what the corpus cites but has not migrated, most-cited first
        corpus = specs_with_rules(root, None)
        migrated = {spec_name(s.path) for s in corpus}
        counts: dict[str, int] = {}
        for spec in corpus:
            for i, raw in enumerate(spec.path.read_text(encoding="utf-8").split("\n"), start=1):
                for m in CROSS_REF.finditer(raw):
                    target = m.group(1)
                    if f"{m.group(1)} {m.group(2)}" in spec.rules:
                        continue  # the citing spec's own label family, not a citation
                    if target not in migrated and any((root / "library" / "atoms" / (target.lower().replace(" ", "-") + x)).exists() for x in (".md", ".idd")):
                        counts[target] = counts.get(target, 0) + 1
        if not counts:
            print("— every spec the corpus cites by label is migrated.")
            return 0
        print("unmigrated specs the corpus cites, most-cited first:")
        for target, n in sorted(counts.items(), key=lambda kv: -kv[1]):
            print(f"  {target}: {n} citation(s)")
        return 0
    if "--into" in argv:
        i = argv.index("--into")
        stem = argv[i + 1] if i + 1 < len(argv) else ""
        target = spec_name(Path(stem if stem.endswith(".md") else stem + ".md"))
        cited = into(specs_with_rules(root, None), target)
        if not cited:
            print(f"— nothing in the corpus cites {target} by label.")
            return 0
        print(f"{target}: {len(cited)} label(s) the corpus cites — each keeps its number")
        for label in sorted(cited):
            print(f"  {target} {label}  ← {len(cited[label])} site(s)")
            for site in sorted(set(cited[label])):
                print(f"      {site}")
        return 0
    if rev:
        seeds_by_path = {}
        for spec in specs:
            seeds = changed_seeds(root, rev, spec)
            seeds_by_path[spec.path] = expanded(spec, seeds)
            total += report(spec, seeds)
        # a cited rule's own spec is never the whole blast radius
        corpus = specs if paths is None else specs_with_rules(root, None)
        elsewhere = across(corpus, seeds_by_path)
        for ref in sorted(elsewhere):
            print(f"cross-spec: {ref} changed — {len(set(elsewhere[ref]))} to re-read")
            for site in sorted(set(elsewhere[ref])):
                print(f"  {site}")
            total += len(set(elsewhere[ref]))
        if total == 0:
            print(f"— nothing to re-read against {rev}.")
        else:
            print(f"— {total} reading(s). A re-read is a human's (Principle 8).")
        return 0

    if not args:
        print(__doc__)
        return 2
    seed = args[0]
    seed = seed if seed.startswith("`") or " " in seed else f"`{seed}`"
    found = False
    for spec in specs:
        if seed in spec.rules or seed.strip("`") in spec.terms:
            found = True
            total += report(spec, {seed})
            elsewhere = across(specs, {spec.path: {seed}})
            for ref in sorted(elsewhere):
                print(f"cross-spec: {ref} — {len(set(elsewhere[ref]))} to re-read")
                for site in sorted(elsewhere[ref]):
                    print(f"  {site}")
    if not found:
        # a tombstoned label names no rule; say whose it was and who owns it now
        # (GRACE-lang Hard invariant 25), wherever the tombstone stands
        for spec in specs:
            if seed in spec.tombstones:
                where, line, why = spec.tombstones[seed]
                print(f"— no rule named {seed}: {spec_name(spec.path)} tombstones it "
                      f"({where.relative_to(root).as_posix() if where.is_relative_to(root) else where}:{line}): {why}")
                return 2
        print(f"— no rule or term named {seed}.")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
