#!/usr/bin/env python3
"""Tests for alloy_time.py, the time-model printer (unit `proof: generated Alloy 6 time models catch Task's three
missed twins`).

    python3 tools/grace/test_alloy_time.py

The printer reads Task's page and prints its time model: the three Identity rules over time are stated, every action
that writes is a step, nothing is reported unstated, and each planted fault changes only the line of the rule it
breaks. Running the models is Alloy's (demos/todo/task/proof/alloy-time/REPORT.md); no Java runs here.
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


class TaskTimeModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(PAGE)
        cls.model = cls.p.build(None, 8, 4)
        cls.plants = {}
        for plant in AT.PLANTS:
            cls.plants[plant] = AT.Printer(PAGE).build(plant, 8, 4)

    def test_states_the_three_identity_rules(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 4", "Identity 5", "Identity 6"])
        for a in ("Identity4", "Identity5", "Identity6"):
            self.assertIn(f"assert {a} ", self.model)
            self.assertIn(f"check {a} for 4 but 8 steps", self.model)

    def test_every_writing_action_is_a_step(self):
        for fn in ("add", "edit", "complete", "reopen", "delete", "restore", "delete_list_tasks"):
            self.assertIn(f"pred {fn}[", self.model)
        self.assertNotIn("pred read[", self.model)
        self.assertEqual(self.p.report["unstated"], [])

    def test_the_seam_allocates_a_key_it_never_allocated(self):
        self.assertIn("some i: TaskId - Allocated | r.task_id' = i and Allocated' = Allocated + i", self.model)

    def test_add_records_only_where_the_description_matches_no_active_task(self):
        self.assertIn("(no t: Tasks | t.list_id = in_list_id and t.task_state = pending and t not in RemovalInstant "
                      "and t.description = in_description) implies", self.model)

    def test_each_plant_changes_only_its_rule(self):
        for plant, rule in AT.PLANTS.items():
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule})", m)
            changed = [l for l in difflib.ndiff(self.model.splitlines(), m.splitlines()) if l[:2] in ("+ ", "- ")]
            body = [l for l in changed if "PLANTED FAULT" not in l]
            # one changed line of Add, and for the caller's key the input it takes (Add's head and the step's choice)
            self.assertLessEqual(len([l for l in body if l.startswith("+ ")]), 3, plant)
            self.assertTrue(any("r.task_id'" in l for l in body if l.startswith("+ ")), plant)


if __name__ == "__main__":
    unittest.main()
