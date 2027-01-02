#!/usr/bin/env python3
"""kitchen_sink.py and evil.py (unit `proof: the kitchen sink — every atom joined at once`): the fixture lists every
grounded atom and is read by derive_bonds; the collision and kindless-id readings; the evil atom's base, its seven
sins each planted alone, a variant replayed exactly by its seed, and the verdict's caught, flagged and escaped. The
tests read the live library, never the committed fixtures, which are snapshots a settle may outdate; the gate and
lint runs of evil.py take minutes and are not run here. The chains of owed calls (unit `tooling: the chain of owed
calls is printed`) are read from Shared Todo's page, and a fault from a planted pair of owed calls; its deployment
actions (unit `bonds: Bond 15 narrowed, with Term deployment action`) print among its actions, and a planted one owing
two calls no line orders, and a planted one whose phrase resolves to nothing, each fail the print. The connector's tools
(unit `tooling: the connector's table is printed`) print from the page's Connector table, and four faults planted on a
copy of the page each stop the print, naming the row."""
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
        # unit `bonds: a step id is an item, and Assignment's key need reads key item` (2026-12-26): Assignment's item need has five producers, so its on end is bound per app, no forced chain
        self.assertTrue(any(l.startswith("   Assignment.Recall For Task  (item)  <-  several, producers 6, bound per app: ")
                            and "Task.Delete List Tasks" in l for l in lines))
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


class ChainsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ch = ks.chains()

    def test_every_row_call_is_in_its_chain_and_every_owed_call_names_its_bond(self):
        import resolve
        lx = resolve.build_app_lexicon(ks.SHARED_TODO)
        runs = [n for n, _ in ks.deployment_actions(ks.SHARED_TODO, lx)]
        self.assertEqual(sorted(self.ch["actions"]), sorted(list(lx.actions) + runs))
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

    def test_the_deployment_actions_print_with_their_owed_calls(self):
        a = self.ch["actions"]
        self.assertEqual([(c["atom"], c["action"], c["kind"]) for c in a["App permission 10 (a deployment action)"]["calls"]],
                         [("Credential", "Revoke", "row"), ("Session", "Revoke Sessions For Credential", "on end"),
                          ("Delegation", "Revoke Delegations For Client", "on end")])
        self.assertEqual([(c["atom"], c["action"], c["kind"]) for c in a["App permission 49 (a deployment action)"]["calls"]],
                         [("Credential", "Verify", "row"), ("Actor Identity", "Read Actor", "check"),
                          ("Credential", "Read", "check"), ("Session", "Issue", "follow-up")])
        self.assertIn("App permission 87 (a deployment action)", a)
        self.assertIn("App permission 89 (a deployment action)", a)

    def planted(self, rule: str) -> object:
        """A copy of the page's text with one more rule, read as the page's deployment actions are."""
        real = ks.deployment_actions
        text = ks.SHARED_TODO.read_text(encoding="utf-8").replace("\n## Actions\n", f"\n{rule}\n\n## Actions\n", 1)
        return mock.patch.object(ks, "deployment_actions", lambda page, lx: real(page, lx, text))

    def test_a_planted_deployment_action_owing_two_calls_no_line_orders_fails(self):
        import lower_app
        ends, follows, left = lower_app.owed_calls(ks.SHARED_TODO)
        e = ends["List Delete List"]
        two = {**ends, "List Delete List": {**e, "calls": e["calls"] + [
            {"atom": "Invitation", "action": "Read", "bond": "a planted need, Bonds Key 3"}]}}
        rule = ("App permission 900: IF the deployment ends a list outside the flow of an action of the app THEN the "
                "deployment MUST call List's Delete List, in one transaction, the calls being one action of the deployment.")
        with self.planted(rule), mock.patch.object(lower_app, "owed_calls", return_value=(two, follows, left)):
            ch = ks.chains()
        faults = ch["actions"]["App permission 900 (a deployment action)"]["faults"]
        self.assertEqual(len(faults), 1)
        self.assertIn("List Delete List owes Invitation two calls no line orders (Bonds Follow-up 11)", faults[0])
        self.assertIn("on end Revoke List Invitations", faults[0])
        self.assertIn("on end Read (a planted need, Bonds Key 3)", faults[0])

    def test_a_planted_deployment_rule_whose_phrase_resolves_to_nothing_fails(self):
        rule = ("App permission 901: IF the deployment tidies outside the flow of an action of the app THEN the "
                "deployment MUST call Task's Tidy Everything, in one transaction, the calls being one action of the "
                "deployment.")
        with self.planted(rule):
            ch = ks.chains()
        a = ch["actions"]["App permission 901 (a deployment action)"]
        self.assertEqual(a["calls"], [])
        self.assertEqual(a["faults"], ["App permission 901 (a deployment action) says its calls are one action of the "
                                       "deployment, and its phrases resolve to no action of an atom of the page"])

    def test_the_print_ends_with_the_longest_chain(self):
        lines = ks.chain_lines(self.ch)
        top = max(len(a["calls"]) for a in self.ch["actions"].values())
        self.assertTrue(any(l.startswith(f"Longest chain: {top} calls (") for l in lines))


class ConnectorTest(unittest.TestCase):
    """lower_app.py --connector: the page's Connector table, one tool a row; each planted fault stops the print."""
    @classmethod
    def setUpClass(cls):
        cls.text = ks.SHARED_TODO.read_text(encoding="utf-8")

    def stop(self, text: str) -> str:
        """The print run on a copy of the page holding `text`: the stop's words."""
        import lower_app
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "index.md"
            page.write_text(text, encoding="utf-8")
            with self.assertRaises(SystemExit) as e:
                lower_app.print_connector(page, Path(tmp) / "connector.ts")
        return str(e.exception)

    def in_table(self, old: str, new: str) -> str:
        """The page's text with `old` replaced once inside its Connector section alone."""
        head, sec = self.text.split("\n## Connector\n", 1)
        self.assertIn(old, sec)
        return head + "\n## Connector\n" + sec.replace(old, new, 1)

    def test_the_print_is_the_tables_rows_with_the_actions_inputs(self):
        import lower_app
        import resolve
        tools = lower_app.connector_tools(self.text)
        lx = resolve.build_app_lexicon(ks.SHARED_TODO)
        rows = [l.split("|")[1].strip() for l in self.text.split("\n## Connector\n", 1)[1].split("\n## ", 1)[0]
                .splitlines() if l.startswith("| ") and not l.startswith("| Tool ")]
        self.assertEqual([t["action"] for t in tools], rows)
        for t in tools:
            self.assertEqual(t["name"], t["action"].replace(" ", "_"))
            self.assertEqual(t["inputs"], lx.actions[t["action"]].inputs, t["action"])
            self.assertTrue(t["description"].strip(), t["action"])
        self.assertEqual(next(t for t in tools if t["action"] == "take")["inputs"],
                         [{"name": "list id", "optional": False}, {"name": "task id", "optional": False}])

    def test_a_row_naming_no_action_stops(self):
        self.assertEqual(self.stop(self.in_table("\n| take | list id, task id |", "\n| grab | list id, task id |")),
                         "stop: the Connector row 'grab' names no action of the Actions table")

    def test_rows_and_the_actions_but_the_human_actions_not_the_same_set_stop(self):
        import re
        head, sec = self.text.split("\n## Connector\n", 1)
        row = re.search(r"^\| take \| list id, task id \|.*\n", sec, re.M).group(0)
        self.assertEqual(self.stop(head + "\n## Connector\n" + sec.replace(row, "", 1)),
                         "stop: 'take' is no human action, and no row of the Connector table is its")
        self.assertEqual(self.stop(self.in_table(row, row + "| invite | list id, email, request key (optional) | the invitation | Invite a person. |\n")),
                         "stop: the Connector row 'invite' names an action Term human actions names")

    def test_a_row_whose_inputs_are_not_its_actions_stops(self):
        self.assertEqual(self.stop(self.in_table("\n| drop | list id, task id |", "\n| drop | task id, list id |")),
                         "stop: the Connector row 'drop' names the inputs 'task id, list id', and its action's are "
                         "'list id, task id' (the Actions table)")

    def test_a_blank_description_stops(self):
        self.assertEqual(self.stop(self.in_table("| Check a task off. |", "|  |")),
                         "stop: the Connector row 'complete' has a blank Description")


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


class JournalsTest(unittest.TestCase):
    """lower_app.py --journals: the stream the page names for each journal need, never typed in the build."""
    @classmethod
    def setUpClass(cls):
        cls.text = ks.SHARED_TODO.read_text(encoding="utf-8")

    def stop(self, text: str) -> str:
        import lower_app
        with self.assertRaises(SystemExit) as e:
            lower_app.journal_streams(text)
        return str(e.exception)

    def test_the_streams_are_the_pages_three_for_the_three_journal_needs(self):
        import lower_app
        self.assertEqual(lower_app.journal_streams(self.text),
                         {"Task": "task events", "Assignment": "assignment events", "Invitation": "invitation events"})

    def test_the_print_holds_them(self):
        import lower_app
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "journals.ts"
            self.assertEqual(lower_app.print_journals(ks.SHARED_TODO, out), 0)
            src = out.read_text(encoding="utf-8")
        for atom, name in (("Task", "task events"), ("Assignment", "assignment events"), ("Invitation", "invitation events")):
            self.assertIn(f'"{atom}": "{name}"', src)

    def test_a_stream_renamed_on_the_page_is_the_streams_name(self):
        import lower_app
        said = lower_app.journal_streams(self.text.replace("in the stream `task events`", "in the stream `the task log`", 1))
        self.assertEqual(said["Task"], "the task log")

    def test_a_stream_named_twice_stops(self):
        self.assertIn("named twice", self.stop(self.text.replace("in the stream `assignment events`", "in the stream `task events`", 1)))

    def test_a_page_with_no_event_log_stops(self):
        self.assertTrue(self.stop(self.text.replace("- **[Event Log](", "- **[Event Logs](", 1)).startswith("stop: the page lists no Event Log"))

    def test_a_page_naming_no_stream_stops(self):
        self.assertEqual(self.stop(self.text.replace("'s in the stream `", "'s in the log `")),
                         "stop: the page names no stream for any journal need")


if __name__ == "__main__":
    unittest.main()
