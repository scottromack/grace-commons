#!/usr/bin/env python3
"""An app never requires what its atom forbids (unit `execution contract: an app never requires what its atom
forbids`, Scott 2026-11-28 1:04 PM Central): check.py's forbids_findings, Execution Contract App conflict 1."""
import os
import sys
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check  # noqa: E402

ATOM = """Operation 8: IF the task state EQUALS done THEN [Edit] MUST answer not-editable.
Operation 16: IF the task state EQUALS done THEN [Complete] MUST answer not-pending.
Operation 10: IF the task state EQUALS pending AND the description is blank THEN [Edit] MUST answer ok.
"""


def codes(page: str) -> list[str]:
    return [f.message for f in check.forbids_findings(Path("library/apps/x/index.md"), page, {"Task": ATOM})]


class AppForbidsTest(unittest.TestCase):
    def test_a_glue_line_requiring_a_refused_action_fires(self):
        page = "## Glue\n\n```\nredo: redo MUST be Task's Complete of a done task. {birth: dying}\n```\n"
        found = codes(page)
        self.assertEqual(len(found), 1)
        self.assertIn("Operation 16", found[0])

    def test_an_app_check_requiring_a_refused_action_fires(self):
        page = "App check 9: tidy MUST call Task's Edit where the task state EQUALS done.\n"
        self.assertEqual(len(codes(page)), 1)

    def test_the_apps_own_refusal_is_silent(self):
        # a stricter app: the app refuses the done task itself (App conflict 2), it requires nothing
        page = "App check 5: claim MUST answer `not-known` and commit nothing where Task's Complete meets a done task.\n"
        self.assertEqual(codes(page), [])

    def test_must_not_and_a_pending_task_are_silent(self):
        page = ("App check 7: undo MUST NOT call Task's Complete of a done task.\n"
                "App check 8: finish MUST call Task's Complete of a pending task.\n")
        self.assertEqual(codes(page), [])

    def test_a_refusal_under_a_second_condition_is_not_read(self):
        self.assertEqual(list(check.state_refusals(ATOM)), ["Edit", "Complete"])
        self.assertEqual(len(check.state_refusals(ATOM)["Edit"]), 1)

    def test_prose_and_lines_outside_glue_are_silent(self):
        page = "## Actions\n\nredo MUST be Task's Complete of a done task. {birth: dying}\n"
        self.assertEqual(codes(page), [])

    def test_it_gates(self):
        self.assertNotIn("B-app-forbids", check.ADVISORY)


if __name__ == "__main__":
    unittest.main()
