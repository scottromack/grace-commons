#!/usr/bin/env python3
"""kitchen_sink.py and evil.py (unit `proof: the kitchen sink — every atom joined at once`): the fixture lists every
grounded atom and is read by derive_bonds; the collision and kindless-id readings; the evil atom's base, its seven
sins each planted alone, a variant replayed exactly by its seed, and the verdict's caught, flagged and escaped. The
tests read the live library, never the committed fixtures, which are snapshots a settle may outdate; the gate and
lint runs of evil.py take minutes and are not run here."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import evil  # noqa: E402
import kitchen_sink as ks  # noqa: E402


class KitchenSinkTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.atoms = ks.grounded_atoms()
        cls.tmp = tempfile.TemporaryDirectory(dir=Path(HERE) / "fixtures")
        cls.page = Path(cls.tmp.name) / "sink.md"
        # the page sits one folder deeper than the fixture, so its links climb one more
        cls.page.write_text(ks.fixture_text(cls.atoms).replace("](../../../library", "](../../../../library"),
                            encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_every_grounded_atom_and_no_other(self):
        self.assertGreater(len(self.atoms), 40)
        for _, p in self.atoms:
            self.assertRegex(p.read_text(encoding="utf-8"), r"(?m)^status: done\b")
        text = ks.fixture_text(self.atoms)
        self.assertIn("## Atoms", text)
        self.assertEqual(text.count("\n- ["), len(self.atoms))

    def test_the_derivation_reads_the_fixture(self):
        d = ks.derivation(self.page)
        self.assertEqual(d["atoms"], len(self.atoms))
        self.assertEqual(d["needs"], d["exact"] + d["ambiguous"] + d["unmet"] + d["unmet, allowed"])
        self.assertTrue(all(n > 1 for _, n in d["ambiguous needs"]))

    def test_collisions_leave_out_categories_and_owners(self):
        c = ks.collisions(self.atoms)
        words = {r["word"] for r in c["shared words defined again"]}
        self.assertFalse(words & {"records", "actors", "terms", "value sets"})
        self.assertNotIn("cart id", words)            # Cart mints the cart id: the owner may word it again
        self.assertGreater(c["an id defined again by the atom that mints it"], 0)

    def test_the_order_prints_three_parts_and_no_cycle(self):
        lines, cycles = ks.order(ks.derive_bonds.derive(self.page, ks.ROOT))
        heads = [l[:2] for l in lines if not l.startswith(" ")]
        self.assertEqual(heads, ["A.", "B.", "C."])
        self.assertEqual(cycles, [])
        self.assertIn("   chain:  List.Delete List -> Task.Delete List Tasks -> Assignment.Recall For Task", lines)
        self.assertTrue(any(l.startswith("   Invitation.Accept [accepted]  ->  Permissions.Grant") for l in lines))

    def test_a_cycle_among_forced_edges_fails_and_names_its_closing_edge(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "atoms").mkdir()
            (Path(tmp) / "atoms" / "a.idd").write_text(
                "Term offer key: key task id; carried by as; calls Read A.\n"
                "Term need key: key list id; pairs as.\n"
                "Term need follow-up: runs Go; takes credential id.\n", encoding="utf-8")
            (Path(tmp) / "atoms" / "b.idd").write_text(
                "Term offer key: key list id; carried by bs; calls Read B.\n"
                "Term need key: key task id; pairs bs.\n", encoding="utf-8")
            page = Path(tmp) / "sink.md"
            page.write_text("## Atoms\n\n- [A](atoms/a.idd)\n- [B](atoms/b.idd)\n", encoding="utf-8")
            lines, cycles = ks.order(ks.derive_bonds.derive(page, ks.ROOT))
        self.assertEqual(len(cycles), 1)
        self.assertEqual(lines[-1], "CYCLE among forced edges: A -> B -> A; closed by A's key need of list id that "
                                    "pairs as, into A")
        self.assertIn("   no offer  ->  A.Go   credential id   producers 0   dormant   consume", lines)

    def test_kindless_ids(self):
        k = ks.kindless_ids(self.atoms)
        self.assertIn(("task id", "item"), k["with a kind"])
        self.assertIn("session id", [w for w, _ in k["opaque"]])


class EvilTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = evil.base_text()
        cls.copies = {c["name"]: c for c in evil.sin_copies()}

    def test_the_base_is_list_renamed(self):
        self.assertIn("title: Evil", self.base)
        self.assertIn("id: 999", self.base)
        self.assertIn("Term offer key: key evil id", self.base)
        self.assertNotRegex(self.base, r"\b[Ll]ists?\b")

    def test_each_sin_alone_in_its_own_copy(self):
        self.assertEqual(sorted(self.copies), sorted(evil.SINS))
        for name, c in self.copies.items():
            self.assertNotEqual(c["text"], self.base, name)
            self.assertEqual(c["sins"], [name])
        self.assertIn("Term need key: key frobnicator id", self.copies["kindless need"]["text"])
        self.assertIn("Term offer key: key actor id", self.copies["hijack"]["text"])
        self.assertIn("Evil 9: [Rename Evil] MUST read", self.copies["sideways read"]["text"])
        self.assertIn("Evil 10: [Read Evil] MUST answer the task id.", self.copies["vocabulary misuse"]["text"])

    def test_a_variant_replays_from_its_seed(self):
        a, b = evil.variant(42), evil.variant(42)
        self.assertEqual((a["target"], a["sins"], a["text"]), (b["target"], b["sins"], b["text"]))
        self.assertTrue(1 <= len(a["sins"]) <= 3)

    def test_the_verdict(self):
        base = {"gate": {"x: [A] a"}, "lint": set(), "needs": set(), "cycles": set(), "cycles all": set()}
        got = dict(base, gate={"x: [A] a", "e: [B-bond-type] b"})
        self.assertEqual(evil.verdict(base, got)["state"], "caught")
        got = dict(base, gate={"x: [A] a", "e: [W-term-unused] (advisory) c"})
        self.assertEqual(evil.verdict(base, got)["state"], "flagged")
        got = dict(base, needs={("Task's key need of list id", "ambiguous", ("List's", "Evil's"))})
        self.assertEqual(evil.verdict(base, got)["state"], "flagged")
        got = dict(base, cycles={'{"cycle": ["Evil", "Task", "Evil"]}'})
        self.assertEqual(evil.verdict(base, got)["state"], "caught")
        self.assertEqual(evil.verdict(base, dict(base))["state"], "escaped")

    def test_findings_compare_without_line_numbers(self):
        self.assertEqual(evil.findings("a.idd:12: [X] y\nnoise\n"), {"a.idd: [X] y"})


if __name__ == "__main__":
    unittest.main()
