#!/usr/bin/env python3
"""Tests for alloy_time.py, the time-model printer (unit `proof: generated Alloy 6 time models catch Task's three
missed twins`; grown to every rule over time List has by `proof: generated checks for List`).

    python3 tools/grace/test_alloy_time.py

The printer reads Task's page and prints its time model: the three Identity rules over time and Invariant 8.2 are
stated, every action that writes is a step, nothing is reported unstated, and each planted fault changes only the line
of the rule it breaks. It reads List's page and states its eight rules over time, reports the rules it has no form
for, and prints [Make List], [Rename List] and [Delete List] as steps. Running the models is Alloy's
(demos/todo/task/proof/alloy-time/REPORT.md; for List, demos/todo/list/proof/checks/run-alloy-time.sh and the unit's commit);
no Java runs here.
"""
from __future__ import annotations

import difflib
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import alloy_time as AT  # noqa: E402

PAGE = ROOT / "library/atoms/task.idd"
LIST = ROOT / "library/atoms/list.idd"


class TaskTimeModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(PAGE)
        cls.model = cls.p.build(None, 8, 4)
        cls.plants = {}
        cls.against = dict(AT.Printer(PAGE).plants())
        for plant in cls.against:
            cls.plants[plant] = AT.Printer(PAGE).build(plant, 8, 4)

    def test_states_the_three_identity_rules(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 4", "Identity 5", "Identity 6", "Invariant 8.2"])
        for a in ("Identity4", "Identity5", "Identity6", "Invariant82"):
            self.assertIn(f"assert {a} ", self.model)
            self.assertIn(f"check {a} for 4 but 8 steps", self.model)

    def test_every_writing_action_is_a_step(self):
        for fn in ("add", "edit", "complete", "reopen", "delete", "restore", "move", "delete_list_tasks"):
            self.assertIn(f"pred {fn}[", self.model)
        self.assertNotIn("pred read[", self.model)
        self.assertEqual(self.p.report["unstated"], [])

    def test_the_seam_allocates_a_key_it_never_allocated(self):
        self.assertIn("some i: TaskId - Allocated | r.task_id' = i and Allocated' = Allocated + i", self.model)

    def test_add_records_only_where_the_description_matches_no_active_task(self):
        self.assertIn("(no t: Tasks | t.list_id = in_list_id and t.task_state = pending and t not in RemovalInstant "
                      "and t.description = in_description) implies", self.model)

    def test_move_gives_the_list_id_the_call_carries(self):
        self.assertIn("r.list_id' = in_list_id and r.task_id' = r.task_id", self.model)

    def test_each_plant_changes_only_its_rule(self):
        self.assertEqual(set(self.against), {"identify-by-description", "take-caller-key", "reuse-freed-key", "rewrite-key"})
        for plant, rule in self.against.items():
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule})", m)
            changed = [l for l in difflib.ndiff(self.model.splitlines(), m.splitlines()) if l[:2] in ("+ ", "- ")]
            body = [l for l in changed if "PLANTED FAULT" not in l]
            # one changed line of Add, and for the caller's key the input it takes (Add's head and the step's choice)
            self.assertLessEqual(len([l for l in body if l.startswith("+ ")]), 3, plant)
            self.assertTrue(any("r.task_id'" in l for l in body if l.startswith("+ ")), plant)


class ListTimeModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(LIST)
        cls.model = cls.p.build(None, 8, 4)
        cls.against = dict(AT.Printer(LIST).plants())
        cls.plants = {plant: AT.Printer(LIST).build(plant, 8, 4) for plant in cls.against}

    def test_the_key_is_the_lists_own(self):
        self.assertEqual(self.p.report["record"], "list, keyed by list id (Identity 1)")
        self.assertIn("var list_id: lone ListId", self.model)

    def test_states_every_rule_over_time(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 3", "Identity 4", "List 1", "List 5", "Invariant 1.1", "Invariant 1.2",
                                  "Invariant 2.1", "Non-goal 6"])
        self.assertEqual(self.p.report["unstated"], [])
        for a in ("Identity3", "Identity4", "List1", "List5", "Invariant11", "Invariant12", "Invariant21", "NonGoal6"):
            self.assertIn(f"check {a} for 4 but 8 steps", self.model)

    def test_reports_what_it_has_no_form_for(self):
        no_form = [s.split(":")[0] for s in self.p.report["no form"]]
        self.assertIn("State 1", no_form)
        self.assertIn("Non-goal 1", no_form)
        self.assertNotIn("Non-goal 6", no_form)
        self.assertNotIn("Identity 1", no_form)

    def test_every_writing_action_is_a_step(self):
        self.assertIn("pred make_list[", self.model)
        self.assertIn("(some r: List - Lists |\n      Lists' = Lists + r and (some i: ListId - Allocated |", self.model)
        self.assertIn("pred rename_list[k: ListId]", self.model)
        self.assertIn("pred delete_list[k: ListId] {\n  (some r: Lists | r.list_id = k and Lists' = Lists - r", self.model)
        self.assertNotIn("pred read_list[", self.model)
        self.assertEqual(self.p.report["fields left free"], ["Make List: author (no rule of the page gives it; any value the model can draw)"])

    def test_each_plant_changes_one_line(self):
        self.assertEqual(self.against, {"take-caller-key": "Identity 3", "reuse-freed-key": "Identity 4",
                                        "rewrite-key": "List 5", "change-fixed-field": "Invariant 2.1"})
        for plant, rule in self.against.items():
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule})", m)
            added = [l for l in difflib.ndiff(self.model.splitlines(), m.splitlines())
                     if l.startswith("+ ") and "PLANTED FAULT" not in l]
            # one changed line; for the caller's key also the input it takes (the head and the step's choice)
            self.assertLessEqual(len(added), 3, plant)
        self.assertIn("r.list_id' != r.list_id and some r.list_id' and r.list_id' not in Lists.list_id", self.plants["rewrite-key"])
        self.assertIn("r.author' != r.author and some r.author'", self.plants["change-fixed-field"])


if __name__ == "__main__":
    unittest.main()
