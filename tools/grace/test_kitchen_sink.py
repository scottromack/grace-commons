#!/usr/bin/env python3
"""kitchen_sink.py and evil.py (unit `proof: the kitchen sink — every atom joined at once`): the fixture lists every
grounded atom and is read by derive_bonds; the collision and kindless-id readings; the evil atom's base, its seven
sins each planted alone, a variant replayed exactly by its seed, and the verdict's caught, flagged and escaped. The
tests read the live library, never the committed fixtures, which are snapshots a settle may outdate; the gate and
lint runs of evil.py take minutes and are not run here. The chains of owed calls (unit `tooling: the chain of owed
calls is printed`) are read from Shared Todo's page, and a fault from a planted pair of owed calls."""
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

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

    def test_the_join_reads_agrees_on_not_before_and_per(self):
        # unit `bonds: a key need may say agrees on, not before and per` (Scott 2026-12-25): the join meets a key need's
        # agrees on and not before against the offer's carries (Bonds Bond 2), a word the offer does not carry leaves
        # the need unmet, and each field a need names is printed after its pairs
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "library").mkdir()
            (root / "library" / "bonds.md").write_text((ks.ROOT / "library" / "bonds.md").read_text(encoding="utf-8"))
            (root / "library" / "shared-vocabulary.md").write_text(
                (ks.ROOT / "library" / "shared-vocabulary.md").read_text(encoding="utf-8")
                + "\nTerm accepting identity: opaque — who accepted.\n\nTerm accepted instant: opaque — when.\n")
            (root / "atoms").mkdir()
            (root / "atoms" / "a.idd").write_text(
                "Term offer key: key task id; carried by as; calls Read A; carries accepting identity, accepted instant.\n",
                encoding="utf-8")
            (root / "atoms" / "b.idd").write_text(
                "Term need key: key task id; pairs bs; agrees on accepting identity; not before accepted instant; "
                "per exactly one.\n", encoding="utf-8")
            (root / "atoms" / "c.idd").write_text(
                "Term offer key: key list id; carried by cs; calls Read C.\n"
                "Term need key: key task id; pairs ds; agrees on session id.\n", encoding="utf-8")
            page = root / "sink.md"
            page.write_text("## Atoms\n\n- [A](atoms/a.idd)\n- [B](atoms/b.idd)\n- [C](atoms/c.idd)\n", encoding="utf-8")
            d = ks.derive_bonds.derive(page, root)
            lines, _ = ks.order(d)
        sorts = {n["atom"]: n["sort"] for n in d["needs"]}
        self.assertEqual(sorts, {"B": "exact", "C": "unmet"})
        self.assertIn("   B (task id; pairs bs; agrees on accepting identity; not before accepted instant; per exactly one)"
                      "  <-  A.Read A   read   forced", lines)
        self.assertIn("   C (task id; pairs ds; agrees on session id)  <-  unmet", lines)

    def test_kindless_ids(self):
        k = ks.kindless_ids(self.atoms)
        self.assertIn(("task id", "item"), k["with a kind"])
        self.assertIn("session id", [w for w, _ in k["opaque"]])


class ChainsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ch = ks.chains()

    def test_every_row_call_is_in_its_chain_and_every_owed_call_names_its_bond(self):
        import resolve
        lx = resolve.build_app_lexicon(ks.SHARED_TODO)
        self.assertEqual(sorted(self.ch["actions"]), sorted(lx.actions))
        for name, a in self.ch["actions"].items():
            self.assertEqual([c["place"] for c in a["calls"]], list(range(1, len(a["calls"]) + 1)), name)
            for c in a["calls"]:
                self.assertTrue(c["kind"] == "row" or "Bonds " in c["bond"], (name, c))
            self.assertEqual(a["faults"], [], name)

    def test_delete_list_owes_its_on_end_calls_depth_first_in_the_pages_order(self):
        calls = [(c["depth"], c["atom"], c["action"], c["kind"]) for c in self.ch["actions"]["delete list"]["calls"]]
        self.assertEqual(calls[:3], [(0, "List", "Delete List", "row"), (1, "Task", "Delete List Tasks", "on end"),
                                     (2, "task Ordering", "Remove Item Everywhere", "on end")])
        self.assertIn((1, "Invitation", "Revoke List Invitations", "on end"), calls)

    def test_a_follow_up_the_row_names_is_made_once_after_its_checks(self):
        calls = [(c["atom"], c["action"], c["kind"]) for c in self.ch["actions"]["accept"]["calls"]]
        self.assertEqual(calls, [("Invitation", "Accept", "row"), ("Actor Identity", "Read Actor", "check"),
                                 ("Permissions", "Grant", "follow-up"), ("list Ordering", "Place Item", "row")])

    def test_two_calls_owed_to_one_instance_are_a_fault_naming_both(self):
        import lower_app
        ends, follows, left = lower_app.owed_calls(ks.SHARED_TODO)
        e = ends["List Delete List"]
        two = {**ends, "List Delete List": {**e, "calls": e["calls"] + [
            {"atom": "Invitation", "action": "Read", "bond": "a planted need, Bonds Key 3"}]}}
        with mock.patch.object(lower_app, "owed_calls", return_value=(two, follows, left)):
            ch = ks.chains()
        faults = ch["actions"]["delete list"]["faults"]
        self.assertEqual(len(faults), 1)
        self.assertIn("List Delete List owes Invitation two calls no line orders (Bonds Follow-up 11)", faults[0])
        self.assertIn("on end Revoke List Invitations", faults[0])
        self.assertIn("on end Read (a planted need, Bonds Key 3)", faults[0])

    def test_the_print_ends_with_the_longest_chain(self):
        lines = ks.chain_lines(self.ch)
        top = max(len(a["calls"]) for a in self.ch["actions"].values())
        self.assertTrue(any(l.startswith(f"Longest chain: {top} calls (") for l in lines))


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
