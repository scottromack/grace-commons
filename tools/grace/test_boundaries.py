#!/usr/bin/env python3
"""boundaries.py (unit `gate: close the evil atom's four holes`): each check proven by the evil atom's copy that
plants its sin (tools/grace/fixtures/evil-atom/), and quiet on the real library but for the findings KNOWN lists, each
queued as its atom's delta round."""
import os
import sys
import re
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import boundaries as B  # noqa: E402
import evil  # noqa: E402
import ir  # noqa: E402

ROOT = Path(HERE).parent.parent


def doc_of(text: str):
    """The IR of a page text, parsed from a temporary folder, never from the library (a settle may be gating it)."""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "evil-atom.idd"
        p.write_text(text, encoding="utf-8")
        return ir.parse(p, ROOT)


class RecordsAndPartsTest(unittest.TestCase):
    def test_records_before_each_dash(self):
        text = (ROOT / "library" / "atoms" / "list.idd").read_text(encoding="utf-8")
        self.assertEqual(B.records_of(text), {"list": ["list id", "name", "author"]})
        self.assertEqual(sorted(B.records_of("Term records: tag — one tag, carrying tag id; tagging — one tag on an "
                                             "item, carrying item reference.")), ["tag", "tagging"])

    def test_a_record_said_by_its_name_alone_has_the_fields_of_its_field_entries(self):
        text = (ROOT / "library" / "atoms" / "list.idd").read_text(encoding="utf-8")
        self.assertNotIn("carrying", re.search(r"^Term records: .+$", text, re.M).group(0))      # List says its record by name and gloss
        self.assertEqual(B.records_of(text), {"list": ["list id", "name", "author"]})              # its Field entries, in the order they stand
        self.assertEqual(B.field_entries_of(text, "no such record"), [])

    def test_two_purposes_split_the_graph(self):
        base, copies = evil.base_text(), {c["name"]: c["text"] for c in evil.sin_copies()}
        self.assertEqual(len(B.parts(doc_of(base), base)), 1)
        two = copies["two purposes"]
        parts = B.parts(doc_of(two), two)
        self.assertEqual(len(parts), 2)
        self.assertIn(["R:mail", "send_mail"], parts)


class OtherChecksTest(unittest.TestCase):
    def test_mints(self):
        te = (ROOT / "library" / "atoms" / "tamper-evidence.idd").read_text(encoding="utf-8")
        self.assertTrue(B.mints(te, "evidence id"))
        di = (ROOT / "library" / "atoms" / "durable-intent.idd").read_text(encoding="utf-8")
        self.assertTrue(B.mints(di, "invocation id"))         # injected at the seam
        hijack = {c["name"]: c["text"] for c in evil.sin_copies()}["hijack"]
        self.assertFalse(B.mints(hijack, "task id"))

    def test_a_citation_of_another_atoms_rule_is_no_sideways_read(self):
        for after in (" Capability requirement 7 for", " Check 3.5 and", " Invariant 4.2 DEGRADES"):
            self.assertTrue(B.CITATION.match(after))
        self.assertFalse(B.CITATION.match(" whose task id the call carries"))

    def test_common_tree_renames_actions(self):
        t = "RIf (X) (SAtom (AWords (BaseW w__5b_Edit_5d_))) (MkObl Must v_answer)"
        self.assertEqual(B.common(t), "RIf (X) (SAtom (AWords (BaseW w_ACTION))) (MkObl Must v_answer)")


class StolenRuleTest(unittest.TestCase):
    def test_a_rule_about_an_id_another_atom_mints_is_stolen(self):
        # the stolen-rule copy states Task's Operation 35 in its own action; Task mints the task id. Judged in a
        # temporary tree of the repository, as evil.py judges a copy (two grammar pretests, about half a minute)
        import shutil
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            t = evil.tree(Path(d) / "t")
            atom = t / "library" / "atoms" / "evil-atom.idd"
            pages = [t / "library" / "atoms" / "task.idd", atom]
            cache = Path(d) / "trees"
            atom.write_text({c["name"]: c["text"] for c in evil.sin_copies()}["stolen rule"], encoding="utf-8")
            self.assertEqual(B.stolen_rules(pages, cache, among=[atom]), [("evil-atom", "Evil 8", "task", "Operation 35")])
            atom.write_text(evil.base_text(), encoding="utf-8")
            self.assertEqual(B.stolen_rules(pages, cache, among=[atom]), [])


class LibraryTest(unittest.TestCase):
    def test_the_library_holds_no_gating_boundary_finding(self):
        # a KNOWN entry its delta round cured prints B-known-stale, an advisory a later unit prunes; it fails no
        # settle, since a page round cannot touch tools/
        found = B.findings(ROOT)
        gating = [f for f in found if f.code not in ("B-known-queued", "B-known-stale")]
        self.assertEqual(gating, [], [f.message for f in gating])


class PagePartsTest(unittest.TestCase):
    """`boundaries.py --parts <page>` (unit `measure: two purposes on Preference-Aware Notification Fan-out`): a page
    path, a composition included, measured from its own `Term records:` line."""

    def test_a_page(self):
        # the composition this first measured, Preference-Aware Notification Fanout, retired with the compositions
        # (2026-12-22); an atom's page is measured the same way, from its own `Term records:` line
        out = B.page_parts(ROOT / "library" / "atoms" / "assignment.idd")
        self.assertIn("assign", out["actions"])
        self.assertIn("assignment", out["records"])
        held = sorted(r for p in out["parts"] for r in p["records"])
        self.assertEqual(held, sorted(out["records"]))
        self.assertTrue(out["mermaid"].startswith("flowchart LR"))
        self.assertTrue(all(len(e["between"]) == 2 and e["by"] for e in out["edges"]))

    def test_parts_is_graphs_union(self):
        # parts() reads graph()'s edges: an atom with two purposes (the evil atom's copy) still splits in two
        text = {c["name"]: c["text"] for c in evil.sin_copies()}.get("two purposes")
        if text is None:
            self.skipTest("the evil atom has no two-purposes copy")
        doc = doc_of(text)
        self.assertGreaterEqual(len(B.parts(doc, text)), 2)


if __name__ == "__main__":
    unittest.main()
