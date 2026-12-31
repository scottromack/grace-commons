#!/usr/bin/env python3
"""Tests for cites.py's reach: the term leg of `across()` and `--reach`.

    python3 tools/grace/test_cites.py

Each case builds a small corpus in a temporary git repository (one atom, one
composition that rests on it, one that does not), commits it, changes the atom,
and asks cites.py what the change reaches of each composition. A change reopens
what it reaches, never the page: a composition the
change reaches by no rule is reached by nothing, and `--reach` says `nothing`.
The `.idd` cases copy the library's own pages into the temporary repository instead.
"""
from __future__ import annotations

import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cites  # noqa: E402

ATOM = """# Alpha Atom

## Status

Term qualifiers: migrated.

Term seam: the boundary the host answers at.

Term edge: the far side of the seam.

```
Invariant 1: The atom MUST keep the record.
Operation 1: The atom MUST answer at the seam.
Operation 2: The atom MUST read the edge.
Operation 3: The atom MUST refuse a blank value.
```
"""

# rests on the atom by its term, by the possessive form
POSSESSIVE = """# Beta Comp

Term qualifiers: migrated.

```
Composes 1: The composition MUST call Alpha Atom's seam once.
Rule 1: The composition MUST keep its own record.
```
"""

# rests on the atom by a rule's label, by the cross-spec form
LABELLED = """# Delta Comp

Term qualifiers: migrated.

```
Composes 1: The composition MUST obey Alpha Atom Invariant 1.
Rule 1: The composition MUST keep its own record.
```
"""

# rests on the atom by a [Marker] link into it
LINKED = """# Epsilon Comp

Term qualifiers: migrated.

```
Composes 1: The composition MUST read the [seam](../atoms/alpha-atom.md#seam) once.
Rule 1: The composition MUST keep its own record.
```
"""

# names the atom and cites nothing of what changes
UNREACHED = """# Gamma Comp

Term qualifiers: migrated.

```
Composes 1: The composition MUST compose Alpha Atom and call it once.
Composes 2: The composition MUST cite Alpha Atom Operation 3 for the blank value.
Rule 1: The composition MUST keep its own record.
```
"""


def git(root: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-c", "user.email=t@example.org", "-c", "user.name=t", "-c", "commit.gpgsign=false",
         "--no-optional-locks", "-C", str(root), *args],
        capture_output=True, text=True, check=True)
    return done.stdout.strip()


class Corpus:
    """A temporary repository holding the five specifications, committed once."""

    def __init__(self) -> None:
        self._dir = tempfile.TemporaryDirectory()
        self.root = Path(self._dir.name)
        git(self.root, "init", "-q")
        self.write("library/atoms/alpha-atom.md", ATOM)
        self.write("library/compositions/beta-comp.md", POSSESSIVE)
        self.write("library/compositions/delta-comp.md", LABELLED)
        self.write("library/compositions/epsilon-comp.md", LINKED)
        self.write("library/compositions/gamma-comp.md", UNREACHED)
        git(self.root, "add", ".")
        git(self.root, "commit", "-q", "-m", "base")
        self.base = git(self.root, "rev-parse", "HEAD")

    def write(self, rel: str, text: str) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def edit(self, rel: str, old: str, new: str) -> None:
        path = self.root / rel
        text = path.read_text(encoding="utf-8")
        assert old in text, old
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def reach(self, rel: str) -> tuple[int, list[str]]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cites.run(self.root, ["cites.py", "--reach", rel, "--changed", self.base])
        return code, out.getvalue().strip().split("\n")

    def close(self) -> None:
        self._dir.cleanup()


CONTRACT = """# Execution Contract

## Logic Confinement Principle

**Logic confinement 3: Explicit inputs only.** Time is injected, as Logic confinement 1 says.

**Logic confinement 1: Core is pure.** No IO.

### The Database contract

- **Conformance 1:** Every transition executes the four steps.
"""

# cites the contract by the cross-spec form
CONTRACT_CITER = """# Zeta Comp

Term qualifiers: migrated.

```
Rule 1: The composition MUST keep its own record, as Execution Contract Logic confinement 3 holds.
Rule 2: The composition MUST keep another record.
```
"""


class ContractTest(unittest.TestCase):
    """The Execution Contract's labels resolve as a pattern's do, and a citation
    of a label neither it nor the grammar carries is found."""

    def setUp(self) -> None:
        self.corpus = Corpus()
        self.addCleanup(self.corpus.close)
        self.corpus.write("library/execution-contract.md", CONTRACT)
        self.corpus.write("library/compositions/zeta-comp.md", CONTRACT_CITER)
        git(self.corpus.root, "add", ".")
        git(self.corpus.root, "commit", "-q", "-m", "contract")
        self.corpus.base = git(self.corpus.root, "rev-parse", "HEAD")

    def seed(self, label: str) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cites.run(self.corpus.root, ["cites.py", label])
        return code, out.getvalue()

    def test_the_contract_parses_its_bold_labels_and_list_items(self) -> None:
        spec = cites.parse(self.corpus.root / "library/execution-contract.md")
        self.assertEqual(set(spec.rules), {"Logic confinement 1", "Logic confinement 3", "Conformance 1"})
        self.assertTrue(spec.text_of["Logic confinement 3"].startswith("Explicit inputs only."))

    def test_a_contract_label_resolves_and_names_what_cites_it(self) -> None:
        code, out = self.seed("Logic confinement 3")
        self.assertEqual(code, 0)
        self.assertIn("zeta-comp.md", out)
        self.assertIn("cross-spec: Execution Contract Logic confinement 3", out)

    def test_a_contract_label_the_contract_lacks_names_no_rule(self) -> None:
        code, out = self.seed("Logic confinement 99")
        self.assertEqual(code, 2)
        self.assertIn("no rule or term named", out)

    def test_a_change_to_a_contract_rule_reaches_the_rule_that_cites_it(self) -> None:
        self.corpus.edit("library/execution-contract.md", "Explicit inputs only.", "Inputs are explicit.")
        code, lines = self.corpus.reach("library/compositions/zeta-comp.md")
        self.assertEqual(code, 0)
        self.assertEqual(lines, ["Rule 1"])

    def test_a_citation_of_a_missing_label_is_found(self) -> None:
        labels = cites.contract_labels(self.corpus.root)
        text = ("Execution Contract Logic confinement 3 and Execution Contract Logic confinement 99, "
                "Execution Contract Logic confinement 1 through 7, `Execution Contract Fence 5`, "
                "Execution Contract Conformance 1")
        self.assertEqual(cites.contract_citations(text, labels),
                         [("Execution Contract Logic confinement 99", "Logic confinement 99"),
                          ("Execution Contract Logic confinement 7", "Logic confinement 7")])

    def test_a_document_the_root_lacks_resolves_nothing(self) -> None:
        self.assertEqual(cites.contract_citations("GRACE-lang Hard invariant 28",
                                                  cites.contract_labels(self.corpus.root)), [])


# the contract's tombstones, in the section titled *Deleted rules* of its history
# file (unit `execution-contract.md: history and stale names go to the record`)
CONTRACT_TOMBS = """
```
Deleted: Store 1. Database 1 owns it.
Deleted: Store 2. Database 2 owns it.
```
"""

CONTRACT_TOMB_CITER = """# Theta Comp

Term qualifiers: migrated.

```
Rule 1: The composition MUST keep its own record, as Execution Contract Logic confinement 3 holds.
```

## Decisions

- The store supplied under Execution Contract Store 1 through 2, and Execution Contract Store 9.
"""


class ContractTombstoneTest(unittest.TestCase):
    """The contract's tombstones stand in a bare fence on its page, where they
    once stood as bold labels; a pattern's citation of one still resolves, a
    range over them still names each, and a query for one names the owner it
    names."""

    def setUp(self) -> None:
        self.corpus = Corpus()
        self.addCleanup(self.corpus.close)
        self.corpus.write("library/execution-contract.md", CONTRACT + CONTRACT_TOMBS)
        self.corpus.write("library/compositions/theta-comp.md", CONTRACT_TOMB_CITER)

    def test_the_tombstones_are_read_and_are_no_rules(self) -> None:
        spec = cites.parse(self.corpus.root / "library/execution-contract.md")
        self.assertEqual(set(spec.rules), {"Logic confinement 1", "Logic confinement 3", "Conformance 1"})
        self.assertEqual({k: (v[0].name, v[2]) for k, v in spec.tombstones.items()}, {
            "Store 1": ("execution-contract.md", "Database 1 owns it."),
            "Store 2": ("execution-contract.md", "Database 2 owns it.")})

    def test_a_citation_of_a_moved_label_resolves(self) -> None:
        labels = cites.contract_labels(self.corpus.root)
        self.assertIn("Store 1", labels["Execution Contract"])
        self.assertEqual(cites.contract_citations(
            "Execution Contract Store 1 through 2, Execution Contract Store 9", labels),
            [("Execution Contract Store 9", "Store 9")])

    def test_a_range_over_moved_labels_names_each(self) -> None:
        cited = cites.into(cites.specs_with_rules(self.corpus.root, None), "Execution Contract")
        self.assertIn("Store 1", cited)
        self.assertIn("Store 2", cited)

    def test_a_moved_label_names_its_owner(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cites.run(self.corpus.root, ["cites.py", "Store 2"])
        self.assertEqual(code, 2)
        line = (CONTRACT + CONTRACT_TOMBS).split("\n").index("Deleted: Store 2. Database 2 owns it.") + 1
        self.assertIn("no rule named Store 2: Execution Contract tombstones it "
                      f"(library/execution-contract.md:{line}): Database 2 owns it.", out.getvalue())


# a pattern whose tombstones stand where the rule stood and in a bare fence after its Ledger
TOMBED = """# Eta Atom

Term qualifiers: migrated.

```
Deleted: Operation 5. Operation 2 owns it.
Operation 2: The atom MUST keep the record.
```

## Status

`done` — see the Ledger.

## Ledger

```
status: done
```

```
Deleted: Operation 3. Operation 2 owns it.
  Deleted: Operation 4. Alpha Atom Invariant 1 owns it.
```
"""

# a history file as git still shows one from before 2026-12-23
TOMBED_HISTORY = """# Eta Atom — history

## Decisions

```
Deleted: Operation 7. A line outside the section reserves nothing.
```

## Deleted rules

### Structure

```
Deleted: Operation 3. Operation 2 owns it.
  Deleted: Operation 4. Alpha Atom Invariant 1 owns it.
```
"""


class TombstoneTest(unittest.TestCase):
    """A tombstone reserves its label wherever it stands on the page (GRACE-lang
    Hard invariant 25), and a query for a tombstoned label names the owner the
    tombstone names, wherever it stands."""

    def setUp(self) -> None:
        self.corpus = Corpus()
        self.addCleanup(self.corpus.close)
        self.corpus.write("library/atoms/eta-atom.md", TOMBED)

    def seed(self, label: str) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cites.run(self.corpus.root, ["cites.py", label])
        return code, out.getvalue()

    def test_both_places_are_read_and_no_tombstone_is_a_rule(self) -> None:
        spec = cites.parse(self.corpus.root / "library/atoms/eta-atom.md")
        self.assertEqual(set(spec.rules), {"Operation 2"})
        self.assertEqual({k: (v[0].name, v[2]) for k, v in spec.tombstones.items()}, {
            "Operation 5": ("eta-atom.md", "Operation 2 owns it."),
            "Operation 3": ("eta-atom.md", "Operation 2 owns it."),
            "Operation 4": ("eta-atom.md", "Alpha Atom Invariant 1 owns it.")})

    def test_a_history_file_from_git_is_read_by_its_section_alone(self) -> None:
        self.assertEqual([raw for _, raw in cites.deleted_rules_of(TOMBED_HISTORY)],
                         ["Deleted: Operation 3. Operation 2 owns it.",
                          "  Deleted: Operation 4. Alpha Atom Invariant 1 owns it."])

    def test_a_label_after_the_ledger_names_its_owner(self) -> None:
        code, out = self.seed("Operation 4")
        self.assertEqual(code, 2)
        line = TOMBED.split("\n").index("  Deleted: Operation 4. Alpha Atom Invariant 1 owns it.") + 1
        self.assertIn(f"no rule named Operation 4: Eta Atom tombstones it (library/atoms/eta-atom.md:{line}): "
                      "Alpha Atom Invariant 1 owns it.", out)

    def test_a_label_where_the_rule_stood_names_its_owner_too(self) -> None:
        code, out = self.seed("Operation 5")
        self.assertEqual(code, 2)
        self.assertIn("Eta Atom tombstones it (library/atoms/eta-atom.md:6): Operation 2 owns it.", out)


class ReachTest(unittest.TestCase):
    def setUp(self) -> None:
        self.corpus = Corpus()
        self.addCleanup(self.corpus.close)

    def test_a_term_change_reaches_the_possessive_citation(self) -> None:
        self.corpus.edit("library/atoms/alpha-atom.md", "the boundary the host answers at", "the boundary the host injects at")
        code, labels = self.corpus.reach("library/compositions/beta-comp.md")
        self.assertEqual((code, labels), (0, ["Composes 1"]))

    def test_a_term_change_reaches_the_marker_link(self) -> None:
        self.corpus.edit("library/atoms/alpha-atom.md", "the boundary the host answers at", "the boundary the host injects at")
        code, labels = self.corpus.reach("library/compositions/epsilon-comp.md")
        self.assertEqual((code, labels), (0, ["Composes 1"]))

    def test_a_term_change_reaches_a_term_defined_over_it(self) -> None:
        # edge is defined over seam: a change to seam is a change to edge
        self.corpus.edit("library/atoms/alpha-atom.md", "the boundary the host answers at", "the boundary the host injects at")
        code, labels = self.corpus.reach("library/atoms/alpha-atom.md")
        self.assertEqual(code, 0)
        self.assertEqual(labels, ["Term seam", "Term edge", "Operation 1", "Operation 2"])

    def test_a_term_change_reaches_the_chain_as_another_spec_cites_it(self) -> None:
        self.corpus.edit("library/compositions/beta-comp.md", "Alpha Atom's seam", "Alpha Atom's edge")
        git(self.corpus.root, "commit", "-qam", "beta cites the edge")
        self.corpus.base = git(self.corpus.root, "rev-parse", "HEAD")
        self.corpus.edit("library/atoms/alpha-atom.md", "the boundary the host answers at", "the boundary the host injects at")
        code, labels = self.corpus.reach("library/compositions/beta-comp.md")
        self.assertEqual((code, labels), (0, ["Composes 1"]))

    def test_a_rule_change_reaches_the_label_citation(self) -> None:
        self.corpus.edit("library/atoms/alpha-atom.md", "MUST keep the record", "MUST keep the record whole")
        code, labels = self.corpus.reach("library/compositions/delta-comp.md")
        self.assertEqual((code, labels), (0, ["Composes 1"]))

    def test_the_spec_s_own_change_is_in_its_reach(self) -> None:
        self.corpus.edit("library/atoms/alpha-atom.md", "MUST keep the record", "MUST keep the record whole")
        code, labels = self.corpus.reach("library/atoms/alpha-atom.md")
        self.assertEqual((code, labels), (0, ["Invariant 1"]))

    def test_a_composition_the_change_reaches_by_no_rule_is_unreached(self) -> None:
        # Gamma names Alpha Atom and cites Operation 3; the change is to Invariant 1, the seam and the edge
        self.corpus.edit("library/atoms/alpha-atom.md", "MUST keep the record", "MUST keep the record whole")
        self.corpus.edit("library/atoms/alpha-atom.md", "the boundary the host answers at", "the boundary the host injects at")
        code, labels = self.corpus.reach("library/compositions/gamma-comp.md")
        self.assertEqual((code, labels), (1, ["nothing"]))

    def test_a_status_change_reaches_nothing(self) -> None:
        self.corpus.edit("library/atoms/alpha-atom.md", "## Status\n", "## Status\n\nstatus: grounded on Final Critique 3\n")
        for rel in ("library/compositions/beta-comp.md", "library/compositions/delta-comp.md", "library/compositions/epsilon-comp.md",
                    "library/compositions/gamma-comp.md", "library/atoms/alpha-atom.md"):
            self.assertEqual(self.corpus.reach(rel), (1, ["nothing"]), rel)

    def test_a_change_on_a_kind_page_of_bonds_reaches_the_rules_that_rest_on_it(self) -> None:
        # Bonds is one spec on several pages and carries no `migrated` line: a rule on a kind page, the rule of the
        # first page that rests on it and the atom's rule that cites it are each in a reach
        self.corpus.write("library/bonds.md", "---\nnav_order: 1\n---\n\n# Bonds\n\n```\nBond 1: An app MUST check a key as Key 1 says.\n"
                                              "Bond 2: An app MUST name each bond.\n```\n\n## Status\n\nDraft.\n")
        self.corpus.write("library/bonds/key.md", "---\nnav_order: 1\n---\n\n# Key\n\n```\nKey 1: An app MUST check the key once.\n```\n")
        self.corpus.write("library/atoms/eta-atom.idd", "# Eta Atom\n\n```\nRule 1: The atom MUST take a key, as Bonds Key 1 says.\n"
                                                        "Rule 2: The atom MUST keep a record.\n```\n")
        git(self.corpus.root, "add", ".")
        git(self.corpus.root, "commit", "-q", "-m", "bonds")
        self.corpus.base = git(self.corpus.root, "rev-parse", "HEAD")
        self.assertEqual(self.corpus.reach("library/bonds.md"), (1, ["nothing"]))
        self.corpus.edit("library/bonds/key.md", "the key once", "the key twice")
        self.assertEqual(self.corpus.reach("library/bonds.md"), (0, ["Bond 1", "Key 1"]))
        self.assertEqual(self.corpus.reach("library/atoms/eta-atom.idd"), (0, ["Rule 1"]))

    def test_a_spec_the_tools_do_not_read_is_no_reach(self) -> None:
        self.corpus.write("library/compositions/zeta-comp.md", "# Zeta Comp\n\nno marker.\n")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cites.run(self.corpus.root, ["cites.py", "--reach", "library/compositions/zeta-comp.md", "--changed", self.corpus.base])
        self.assertEqual(code, 2)


REPO = Path(__file__).resolve().parents[2]


class LibraryCopy:
    """The library's own pages, copied into a temporary repository and committed once: the
    grammar, the contract and every atom's page (unit `tooling: cites.py --reach reads an .idd
    page`, 2026-12-26: an atom drafted `new` carries no `migrated` qualifier, and every one was
    refused)."""

    def __init__(self) -> None:
        self._dir = tempfile.TemporaryDirectory()
        self.root = Path(self._dir.name)
        git(self.root, "init", "-q")
        pages = [REPO / cites.GRAMMAR_PATH, REPO / cites.CONTRACT_PATH,
                 *sorted([*(REPO / "library/atoms").glob("*.md"), *(REPO / "library/atoms").glob("*.idd")])]
        for page in pages:
            self.write(page.relative_to(REPO).as_posix(), page.read_text(encoding="utf-8"))
        self.commit()

    def write(self, rel: str, text: str) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def commit(self) -> None:
        git(self.root, "add", ".")
        git(self.root, "commit", "-q", "-m", "base")
        self.base = git(self.root, "rev-parse", "HEAD")

    def reach(self, rel: str) -> tuple[int, list[str]]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cites.run(self.root, ["cites.py", "--reach", rel, "--changed", self.base])
        return code, out.getvalue().strip().split("\n")

    def close(self) -> None:
        self._dir.cleanup()


class IddReachTest(unittest.TestCase):
    """`--reach` reads an atom's `.idd` page whatever its qualifiers say, as check.py's gate does."""

    def setUp(self) -> None:
        self.copy = LibraryCopy()
        self.addCleanup(self.copy.close)

    def test_a_new_atom_s_change_is_its_reach(self) -> None:
        rel = "library/atoms/quorum.idd"
        self.assertNotRegex((self.copy.root / rel).read_text(encoding="utf-8"), cites.MIGRATED)
        text = (self.copy.root / rel).read_text(encoding="utf-8")
        line = "Operation 1: IF the quorum id EQUALS blank OR the member EQUALS blank THEN"
        self.assertIn(line, text)
        self.copy.write(rel, text.replace(line, line.replace("the member", "the member named"), 1))
        code, labels = self.copy.reach(rel)
        self.assertEqual(code, 0, labels)
        self.assertIn("Operation 1", labels)
        self.assertFalse([ln for ln in labels if "not a migrated spec" in ln], labels)

    def test_the_hand_labelled_delta_of_a_past_round_is_in_the_reach(self) -> None:
        # rounds/2026-12-26-0250-idempotency-result-memo-2 in the council: cites.py refused the page,
        # so its reach.txt was written by hand from the diff 61860d15..924861a1 of the page
        rel = "library/atoms/idempotency-result-memo.idd"
        texts = []
        for rev in ("61860d1589107b8d03c0826d051065ed5f6f1761", "924861a132617e50e18b60fa51c097bb9169e94a"):
            done = subprocess.run(["git", "--no-optional-locks", "-C", str(REPO), "show", f"{rev}:{rel}"],
                                  capture_output=True, text=True)
            if done.returncode != 0:
                self.skipTest(f"{rev[:8]} is not in this clone's history")
            texts.append(done.stdout)
        self.copy.write(rel, texts[0])
        self.copy.commit()
        self.copy.write(rel, texts[1])
        code, labels = self.copy.reach(rel)
        self.assertEqual(code, 0, labels)
        by_hand = ["Identity 4", "Operation 14", "Capability requirement 6", "Composition note 4",
                   "Composition note 5", "Composition note 6", "Check 1.1", "Check 2.1", "Check 2.3"]
        self.assertEqual([lb for lb in by_hand if lb not in labels], [], labels)

    def test_a_page_no_other_page_cites_is_reached_by_nothing(self) -> None:
        rel = "library/atoms/quorum.idd"
        text = (self.copy.root / rel).read_text(encoding="utf-8")
        line = "Operation 1: IF the quorum id EQUALS blank OR the member EQUALS blank THEN"
        self.copy.write(rel, text.replace(line, line.replace("the member", "the member named"), 1))
        # Open Time, drafted new, cites nothing of Quorum, and no other page links it
        self.assertEqual(self.copy.reach("library/atoms/open-time.idd"), (1, ["nothing"]))


class AcrossTest(unittest.TestCase):
    def test_across_reads_a_changed_term_as_the_possessive_and_the_link(self) -> None:
        corpus = Corpus()
        self.addCleanup(corpus.close)
        specs = cites.specs_with_rules(corpus.root, None)
        atom = next(s for s in specs if s.path.name == "alpha-atom.md")
        found = cites.across(specs, {atom.path: {"`seam`"}})
        self.assertEqual(sorted(found), ["Alpha Atom's seam"])
        self.assertEqual(sorted({site.split(": ")[0] for site in found["Alpha Atom's seam"]}),
                         ["beta-comp.md:6", "epsilon-comp.md:6"])

    def test_a_catalogue_term_is_no_citation(self) -> None:
        corpus = Corpus()
        self.addCleanup(corpus.close)
        specs = cites.specs_with_rules(corpus.root, None)
        atom = next(s for s in specs if s.path.name == "alpha-atom.md")
        self.assertEqual(cites.across(specs, {atom.path: {"`records`"}}), {})


class PluralTermTest(unittest.TestCase):
    """A term read in the plural is a use of the term (Privileged Access Provisioning
    Final Critique 10: Term terminal event and Action wiring 50 read the terminal chain
    actions, so a change to Term terminal chain action reached neither)."""

    def test_the_plural_of_a_term_is_a_use_of_it(self) -> None:
        use = cites._term_use("terminal chain action")
        self.assertTrue(use.search("reads the terminal chain actions of the chain"))
        self.assertTrue(use.search("the terminal chain action"))

    def test_a_term_ending_in_y_has_an_ies_plural(self) -> None:
        use = cites._term_use("boundary")
        self.assertTrue(use.search("two boundaries"))
        self.assertTrue(use.search("a boundary"))

    def test_a_longer_word_or_a_compound_is_no_use(self) -> None:
        use = cites._term_use("seam")
        self.assertFalse(use.search("seamless"))
        self.assertFalse(use.search("the seam-like edge"))
        self.assertFalse(cites._term_use("record").search("a recorded value"))

    def test_a_rule_that_reads_the_plural_rests_on_the_term(self) -> None:
        spec = cites.Spec(Path("x.md"), terms={"terminal chain action": (1, "the act"), "other": (2, "x")})
        _, terms = cites.uses("EVERY terminal chain actions list MUST name the chain.", spec, None, "")
        self.assertEqual(terms, {"terminal chain action"})
        _, terms = cites.uses("the terminal chain action alone", spec, None, "terminal chain action")
        self.assertEqual(terms, set())


RULE_FAMILIES = """## Heading standard

### Composition headings

| Heading | Level | Inside | Required | Unplaced children |
|---|---|---|---|---|
| Action wiring | 3 | Composition logic | yes | no |

### Rule families

| Family | Heading it labels | Shape | Meaning |
|---|---|---|---|
| Identity | Identity model (atom); Identity (composition) | both | what identifies a record |
| Action wiring | Action wiring | composition | the flow of an orchestrating action a composition exposes |

### Retired heading names

| Retired name | Row |
|---|---|
| Configuration | Capability requirement |
"""


class RuleFamiliesTest(unittest.TestCase):
    """GRACE-lang v0.72, Standard label 1: the standard label families are the table
    titled *Rule families* in spec-format.md, one list beside the heading tables;
    the grammar's `Term standard label family` names the table and keeps no list."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def write(self, text: str) -> Path:
        path = self.dir / "spec-format.md"
        path.write_text(text, encoding="utf-8")
        return path

    def test_the_table_is_read_row_by_row_and_nothing_beside_it(self) -> None:
        rows = cites.rule_families(self.write(RULE_FAMILIES))
        self.assertEqual([r["family"] for r in rows], ["Identity", "Action wiring"])
        self.assertEqual(rows[1], {"family": "Action wiring", "heading": "Action wiring",
                                   "shape": "composition",
                                   "meaning": "the flow of an orchestrating action a composition exposes"})
        self.assertEqual(cites.standard_families(self.dir / "spec-format.md"), {"Identity", "Action wiring"})
        self.assertEqual(list(cites.standard_glosses(self.dir / "spec-format.md")), ["Identity", "Action wiring"])

    def test_no_table_exits_rather_than_guess(self) -> None:
        path = self.write(RULE_FAMILIES.split("### Rule families")[0])
        with self.assertRaises(SystemExit):
            cites.rule_families(path)
        with self.assertRaises(SystemExit):
            cites.rule_families(self.dir / "absent.md")

    def test_the_library_table_carries_the_seventeen_and_the_four_promoted(self) -> None:
        std = cites.standard_families()
        self.assertTrue({"Identity", "Operation", "Housekeeping", "Verdict", "Retention asymmetry",
                         "Action wiring", "Composition state", "Concurrency", "String"} <= std)
        self.assertFalse({"Clock semantics", "Primitive policy", "Clock dependence"} & std)
        self.assertEqual(len(std), 21)

    def test_the_family_set_is_read_on_first_use_not_on_import(self) -> None:
        # the reach walks a corpus with no table (a throwaway repo) without it
        self.assertEqual(cites.STANDARD_FAMILIES, cites.standard_families())
        with self.assertRaises(AttributeError):
            cites.NO_SUCH_NAME  # noqa: B018

CONTRACT_PAGE = """# Execution Contract

**Read 4: Admitted.** A refused call writes nothing.

```
Read 9: IF the database refuses the write THEN the action MUST answer storage-failure.
Deleted: Read 5. Read 4 owns it.
NOTE: Read 7 is a sentence about Read 9, and a NOTE is no rule.
```
"""


class ContractRuleLinesTest(unittest.TestCase):
    """Unit `spec-first: the contract's rules List leans on are rule lines, and every reader reads them`: a rule of the contract
    stands as a bold labelled sentence or as a rule line in a bare fence; a tombstone and a NOTE in a fence are no rule."""

    def test_a_rule_line_in_a_bare_fence_is_a_rule_as_a_bold_sentence_is(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "execution-contract.md"
            path.write_text(CONTRACT_PAGE, encoding="utf-8")
            spec = cites.parse_contract(path)
        self.assertEqual(sorted(spec.rules), ["Read 4", "Read 9"])
        self.assertTrue(spec.text_of["Read 9"].startswith("IF the database refuses the write"))
        self.assertEqual(list(spec.tombstones), ["Read 5"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
