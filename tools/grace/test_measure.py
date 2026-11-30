#!/usr/bin/env python3
"""Tests for measure.py's flips (unit `tooling: the measure flips a rule the build cannot lose`): one per kind of
flip, the order they are tried in, and the page a flip writes. No Hydra: the build half is measured on Task.

    python3 tools/grace/test_measure.py
"""
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).resolve().parent))
import measure as M  # noqa: E402

LX = NS(
    record="task",
    actions={
        "Edit": NS(name="Edit", answers=["ok"], refuses=["not-known", "not-editable", "storage-failure"]),
        "Add": NS(name="Add", answers=["task id"], refuses=["invalid-description", "storage-failure"]),
    },
    members={"pending": "task state", "done": "task state", "ok": "action answer",
             "not-known": "action rejection", "not-editable": "action rejection"},
    fields={"description": "description", "addition instant": "added_at", "last edit instant": "last_edited_at",
            "task id": "task_id", "list id": "list_id", "task state": "state"},
    bounds={"description cap (the bound on a description's length)"},
)
PAGE = "Term description cap: the bound; 1024 codepoints where none is declared.\n"


def kinds(line):
    return [(k, w) for k, w, _ in M.flips(line, LX, PAGE)]


class Flips(unittest.TestCase):
    def test_answer_swaps_within_its_actions_set_storage_failure_last(self):
        c = M.flips("Operation 8: IF the task state EQUALS done THEN [Edit] MUST answer not-editable.", LX, PAGE)
        answers = [(w, new) for k, w, new in c if k == "answer"]
        self.assertEqual([w for w, _ in answers],
                         ["not-editable -> ok", "not-editable -> not-known", "not-editable -> storage-failure"])
        self.assertEqual(answers[0][1], "Operation 8: IF the task state EQUALS done THEN [Edit] MUST answer ok.")

    def test_answer_ok_is_a_member_of_the_set(self):
        self.assertEqual(kinds("Operation 10: [Edit] MUST answer ok.")[0], ("answer", "ok -> not-known"))

    def test_an_answer_that_is_a_field_flips_as_a_field(self):
        ks = kinds("Operation 4: [Add] MUST answer that task's task id.")
        self.assertNotIn("answer", [k for k, _ in ks])
        self.assertEqual(ks[0], ("field", "task id -> list id"))

    def test_state_swaps_for_another_state(self):
        c = M.flips("Operation 2: [Add] MUST stand the task in pending.", LX, PAGE)
        self.assertEqual([(k, w) for k, w, _ in c], [("state", "pending -> done")])
        self.assertEqual(c[0][2], "Operation 2: [Add] MUST stand the task in done.")

    def test_field_swaps_only_within_its_lowered_type(self):
        ks = kinds("State 5: [Add] MUST stamp addition instant from the injected now.")
        self.assertEqual(ks, [("field", "addition instant -> last edit instant")])

    def test_a_longer_field_covers_the_shorter_it_contains(self):
        ks = kinds("Operation 55: [Read Task] MUST answer the task's task id AND last edit instant.")
        self.assertNotIn(("field", "description -> task id"), ks)
        self.assertIn(("field", "last edit instant -> addition instant"), ks)

    def test_bound_moves_the_number_of_its_term_by_one(self):
        c = M.flips("Operation 33: IF the new description EXCEEDS the description cap THEN [Edit] MUST answer "
                    "not-known.", LX, PAGE)
        bounds = [(w, new) for k, w, new in c if k == "bound"]
        self.assertEqual([w for w, _ in bounds], ["Term description cap: 1024 -> 1025",
                                                  "Term description cap: 1024 -> 1023"])
        self.assertEqual(bounds[0][1], "Term description cap: the bound; 1025 codepoints where none is declared.")

    def test_obligation_before_condition_then_kind_order(self):
        ks = kinds("Operation 9: IF the task state EQUALS pending THEN [Edit] MUST answer not-known.")
        self.assertEqual(ks[0][0], "answer")
        self.assertEqual(ks[-1], ("state", "pending -> done"))

    def test_no_candidate_where_the_rule_names_nothing_to_flip(self):
        self.assertEqual(kinds("Operation 99: [Edit] MUST leave the clock alone."), [])


class FlippedPage(unittest.TestCase):
    TEXT = "Operation 2: [Add] MUST stand the task in pending.\nOperation 20: x.\n" + PAGE

    def test_rewrites_only_the_rules_line(self):
        out = M.flipped_page(self.TEXT, "Operation 2", "state", "Operation 2: [Add] MUST stand the task in done.")
        self.assertEqual(out.splitlines()[0], "Operation 2: [Add] MUST stand the task in done.")
        self.assertEqual(out.splitlines()[1:], self.TEXT.splitlines()[1:])

    def test_a_bound_rewrites_its_term_line(self):
        new = "Term description cap: the bound; 1025 codepoints where none is declared."
        out = M.flipped_page(self.TEXT, "Operation 33", "bound", new)
        self.assertEqual(out.splitlines()[2], new)
        self.assertEqual(out.splitlines()[:2], self.TEXT.splitlines()[:2])


class Outcome(unittest.TestCase):
    """flip_one's verdict from its candidates' builds (the build mocked; the page is Task's, for the lexicon)."""
    PAGE = M.ROOT / "library/atoms/task.idd"

    def run_with(self, outs, label="Operation 2"):
        import tempfile
        it = iter(outs)
        real, flips_dir = M.build, M.FLIPS
        M.build = lambda *a, **k: next(it)
        M.FLIPS = Path(tempfile.mkdtemp())
        try:
            return M.flip_one(self.PAGE, Path("."), Path(tempfile.mkdtemp()), label, Path("."), "task")
        finally:
            M.build, M.FLIPS = real, flips_dir

    def test_first_candidate_that_changes_the_code_decides(self):
        r = self.run_with([{"outcome": "bites", "failed": ["t1"]}])
        self.assertEqual((r["outcome"], r["flip"], r["failed"]), ("bites", "state pending -> done", ["t1"]))

    def test_every_candidate_refused_is_refused(self):
        self.assertEqual(self.run_with([{"outcome": "load-bearing"}])["outcome"], "refused")

    def test_refused_and_same_code_is_refused(self):
        outs = [{"outcome": "same code"}] * 2 + [{"outcome": "load-bearing"}] * 40
        self.assertEqual(self.run_with(outs, "Operation 38")["outcome"], "refused")

    def test_a_stop_or_only_same_code_is_no_flip(self):
        self.assertEqual(self.run_with([{"outcome": "stops", "why": "x"}])["outcome"], "no flip")
        self.assertEqual(self.run_with([{"outcome": "same code"}])["outcome"], "no flip")


if __name__ == "__main__":
    unittest.main()
