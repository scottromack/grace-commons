#!/usr/bin/env python3
"""Tests for the printer's refusal of a call that is read as its own answer and owes a call (unit `proof: every call a bond owes is
made once, and no other`, step 3): lower_app.refuse_seen_owing.

    python3 tools/grace/test_owed_seen.py

What it holds: a call with answersRefusal true (`see`) that a follow-up row or an on end row has owe a call stops the print, and the
stop names the action and the bond line; a call that owes a call and is not read as its answer, and a call read as its answer that owes
none, print; and no call of the Shared Todo page's printed steps is both today.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lower_app  # noqa: E402

FOLLOW = {"Credential Verify": [{"answering": "verified", "takes": [], "checks": [], "atom": "Session", "action": "Issue",
                                 "supplied": {}, "bond": "Session needs Credential Verify, Bonds Follow-up 1, Sign-in"}]}
ENDS = {"List Delete List": {"key": {"input": 0}, "calls": [{"atom": "Task", "action": "Delete Task", "bond": "Task needs List Delete List, Bonds Key 3"}]}}


def call(atom: str, action: str, see: bool) -> dict:
    return {"kind": "call", "atom": atom, "action": action, "place": 0, "args": [], "see": see, "when": None}


class SeenOwing(unittest.TestCase):
    def test_a_follow_up_owed_after_a_seen_call_stops_the_print(self):
        with self.assertRaises(SystemExit) as e:
            lower_app.refuse_seen_owing("sign in", [call("Credential", "Verify", True)], {}, FOLLOW)
        said = str(e.exception)
        self.assertIn("sign in", said)
        self.assertIn("Credential's Verify", said)
        self.assertIn("Session's Issue", said)
        self.assertIn("Bonds Follow-up 1, Sign-in", said)

    def test_an_on_end_call_owed_after_a_seen_call_stops_the_print(self):
        with self.assertRaises(SystemExit) as e:
            lower_app.refuse_seen_owing("delete list", [call("Session", "Validate", False), call("List", "Delete List", True)], ENDS, {})
        said = str(e.exception)
        self.assertIn("delete list", said)
        self.assertIn("Task's Delete Task", said)
        self.assertIn("Bonds Key 3", said)

    def test_a_call_not_read_as_its_answer_prints(self):
        lower_app.refuse_seen_owing("sign in", [call("Credential", "Verify", False)], ENDS, FOLLOW)

    def test_a_seen_call_that_owes_nothing_prints(self):
        lower_app.refuse_seen_owing("sign in", [call("Session", "Validate", True)], ENDS, FOLLOW)
        lower_app.refuse_seen_owing("sign in", [{"kind": "refuse", "see": True, "atom": "Credential", "action": "Verify"}], ENDS, FOLLOW)

    def test_no_call_of_the_page_s_steps_is_both_today(self):
        page = lower_app.ROOT / "library/apps/shared-todo/index.md"
        sl = lower_app.step_lexicon(page)
        built = set(sl["lx"].atoms)
        built |= {inst.split(" ")[-1] for inst in built}
        flows, _ = lower_app.lower_flows(page, built, None)
        ends, follows, _ = lower_app.owed_calls(page)
        self.assertTrue(follows and ends)
        for name, flow in flows.items():
            try:
                moves = lower_app.step_moves(sl, name, flow)
            except lower_app.Unprinted:
                continue
            lower_app.refuse_seen_owing(name, moves, ends, follows)


if __name__ == "__main__":
    unittest.main()
