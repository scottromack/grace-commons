#!/usr/bin/env python3
"""Tests for the permission gate printed over the runner's entries (unit `proof: the permission gate is stated over the entries the
runner keeps`): lower_app.print_gate_statements run on a small made step, once as the flat step and once over entries.

    python3 tools/grace/test_gate_entries.py

What it holds: the entries statements name the step over entries (`...OverEntries`), read an answer from the first own answer of the
entry at the check's place, and use the entries form's promise (`gate_ends_e` and the rest); the flat statements are as before, with
no `_e`; a check of a step that has no entry form is named in the entry file's closing comment with its reason and counted once, over
the flat step alone; a check of a step whose flat step has gone and that has no entry form is counted as named; and the count line
adds to the checks the two files hold between them.
"""
from __future__ import annotations

import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lower_app  # noqa: E402

NEED = ("Term need permission: subject actor id; scope opaque; actions rename list: <list id>:author / delete list: <list id>:author; "
        "calls permitted; arms permitted, denied.")


def moves(action: str, atom: str) -> list:
    """A gated step: the session's check, the permission check for `<list id>:author`, its refusal, the action's own call."""
    return [
        {"kind": "call", "atom": "Session", "action": "Validate", "place": 0, "args": [("input", "session")], "see": True, "when": None},
        {"kind": "call", "atom": "Permissions", "action": "Permitted", "place": 1,
         "args": [("caller",), ("join", [("input", "list id"), ("text", ":author")])], "see": False, "when": None},
        {"kind": "refuse", "if": ("tag is not", 1, "permitted"), "rule": "Term need permission: the gate", "code": "denied"},
        {"kind": "call", "atom": atom, "action": action, "place": 2, "args": [("input", "list id")], "see": False, "when": None},
    ]


def printed_steps() -> dict:
    return {"rename list": moves("Rename List", "List"), "delete list": moves("Delete List", "List")}


def print_both(entered: set, left_entries: dict):
    printed = printed_steps()
    apps, notproved = lower_app.gate_apps({"text": NEED}, printed, {})
    for c in apps:
        nec = [x for x in apps if x["action"] == c["action"] and x["kind"] == "need"]
        c["twin_moves"] = lower_app.gate_twins(printed[c["action"]], c, nec)
        c["twins"] = {k: f"{c['action'].replace(' ', '')}_{k}" for k in c["twin_moves"]}
        c["twins_entries"] = {k: f"{c['action'].replace(' ', '')}_{k}_entries" for k in c["twin_moves"]}
    out = {}
    with tempfile.TemporaryDirectory() as d:
        flat = lower_app.print_gate_statements("demo", Path(d), apps, notproved, printed, {}, {})
        flat_text = (Path(d) / "demo_gate_statements.v").read_text()
        ent = lower_app.print_gate_statements("demo", Path(d), apps, notproved, printed, {}, {}, entries=(entered, left_entries))
        out = {"flat": flat_text, "entries": (Path(d) / "demo_gate_entry_statements.v").read_text(),
               "proofs": (Path(d) / "demo_gate_entries.v").read_text(), "twins": (Path(d) / "twins" / "demo_gate_entry_twins.v").read_text()}
    return flat, ent, out


class GateEntriesTest(unittest.TestCase):
    def setUp(self) -> None:
        # the printer's tests name `delete list` and `rename list` as demo steps: they stand apart from which actions of the
        # app have moved (`build: the to-do actions with one call a step run on the runner`), so only accept's flat step is gone
        self._flat_gone = lower_app.FLAT_GONE
        lower_app.FLAT_GONE = frozenset({"accept"})

    def tearDown(self) -> None:
        lower_app.FLAT_GONE = self._flat_gone

    def test_entries_statements_read_the_entry_of_the_place(self) -> None:
        _, ent, out = print_both({"rename list", "delete list"}, {})
        s = out["entries"]
        self.assertIn("gate_ends_e grace.demo_service.renameListOverEntries 1 ", s)
        self.assertIn("grace.demo_runner.entry_own", s)
        self.assertIn("caller_of_e rt answers", s)
        self.assertIn("gate_asks_e grace.demo_service.deleteListOverEntries 1 ", s)
        self.assertNotIn("gate_ends grace", s)
        self.assertEqual((ent["checks"], ent["flat_only"], ent["named"]), (2, 0, 0))
        self.assertIn("(* count: 2 checks in 2 steps = 2 over entries + 0 over the flat step alone + 0 named. *)", s)
        self.assertIn("made_check_e false", out["proofs"])
        self.assertIn("refute_ends_e", out["twins"])

    def test_the_flat_statements_are_as_before(self) -> None:
        flat, _, out = print_both({"rename list"}, {})
        s = out["flat"]
        self.assertIn("gate_ends grace.demo_service.renameList 1 ", s)
        self.assertNotIn("OverEntries", s)
        self.assertNotIn("_e ", s.replace("_e (", ""))   # no entries predicate leaks in
        self.assertEqual(flat["checks"], 2)

    def test_a_step_with_no_entry_form_is_named_with_its_reason_and_counted_once(self) -> None:
        _, ent, out = print_both({"rename list"}, {"delete list": "an action made for each record has no entry form yet"})
        s = out["entries"]
        self.assertEqual((ent["checks"], ent["flat_only"], ent["named"]), (1, 1, 0))
        self.assertEqual(len(re.findall(r"^\(\* flat only: delete list, permission check at place 1: .*no entry form yet \*\)$", s, re.M)), 1)
        self.assertIn("(* count: 2 checks in 2 steps = 1 over entries + 1 over the flat step alone + 0 named. *)", s)
        self.assertNotIn("deleteListOverEntries", s)

    def test_a_step_whose_flat_step_has_gone_and_has_no_entry_form_is_named(self) -> None:
        old = lower_app.FLAT_GONE
        lower_app.FLAT_GONE = frozenset({"delete list"})
        try:
            _, ent, out = print_both({"rename list"}, {})
        finally:
            lower_app.FLAT_GONE = old
        self.assertEqual((ent["checks"], ent["flat_only"], ent["named"]), (1, 0, 1))
        self.assertIn("(* count: 2 checks in 2 steps = 1 over entries + 0 over the flat step alone + 1 named. *)", out["entries"])
        self.assertEqual(len(re.findall(r"^\(\* named: delete list, ", out["entries"], re.M)), 1)


if __name__ == "__main__":
    unittest.main()
