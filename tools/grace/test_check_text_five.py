#!/usr/bin/env python3
"""The five questions of a text input (unit `tooling: every text input answers the five questions`, 2026-11-29):
check.py's text_input_findings."""
import os
import sys
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check  # noqa: E402

SIG = "make(list_id, name)\n  answers ok\n"


def opened(text: str) -> list[str]:
    return [f.message for f in check.text_input_findings(Path("library/atoms/x.idd"), text)]


class TextFiveTest(unittest.TestCase):
    def test_all_five_answered_is_silent(self):
        page = (SIG + "Term name: the text a list is called by, held with its leading and trailing whitespace taken "
                "off and otherwise as supplied, compared code point for code point.\n"
                "Term name cap: 200 code points where a deployment declares none.\n"
                "Operation 1: [Make] MUST record the name.\n")
        self.assertEqual(opened(page), [])

    def test_a_silent_page_leaves_only_the_cap_open(self):
        # Execution Contract Input 5 answers the other four where the page says nothing (unit `execution contract:
        # a silent text input takes the stated defaults`): a stated default is an answer
        page = SIG + "Term name: the words a list is called by.\nOperation 1: [Make] MUST record the name.\n"
        self.assertEqual(len(opened(page)), 1)
        msg = opened(page)[0]
        self.assertIn("`name` (make) leaves open: cap (the five questions", msg)

    def test_a_cap_with_no_measure_counts_code_points(self):
        page = (SIG + "Term name: the words a list is called by, held as supplied, compared byte for byte.\n"
                "Term name cap: 200 where a deployment declares none.\nOperation 1: [Make] MUST record the name.\n")
        self.assertEqual(opened(page), [])

    def test_an_id_an_unstored_input_and_a_value_set_are_silent(self):
        self.assertEqual(opened(SIG + "Operation 1: [Make] MUST record the list id.\n"), [])
        self.assertEqual(opened(SIG + "Term name: the words.\nOperation 1: [Make] MUST answer ok.\n"), [])
        self.assertEqual(opened(SIG + "Term name: daily | weekly — a [Name].\nOperation 1: [Make] MUST record the name.\n"), [])

    def test_the_status_block_answers_nothing(self):
        page = (SIG + "Term name: the words a list is called by.\nOperation 1: [Make] MUST record the name.\n"
                "\n## Status\n\nThe name is trimmed, normal form C, cap 200 code points, compared byte for byte.\n")
        self.assertEqual(len(opened(page)), 1)

    def test_an_answer_by_reference_to_the_field_it_is_written_into(self):
        # Task's new description: "normalized, and ... written into the task's [Description]"; the field's own
        # rules and cap answer for it (unit `tooling: the five-questions check lands, advisory`).
        sig = "edit(task_id, new_description)\n  answers ok\n"
        field = ("#### Description\n\nThe text of a task.\n\nKind:       Field\n\n"
                 "Term description cap: 1024 code points where a deployment declares none.\n"
                 "Description 1: The atom MUST trim a description's leading and trailing white space.\n"
                 "Description 2: The atom MUST normalize a description to normal form C.\n"
                 "Description 3: The atom MUST compare two descriptions on the normalized form.\n")
        own = ("#### New Description\n\nThe replacement text [Edit] needs, written into the task's [Description].\n\n"
               "Kind:         Parameter\n\nOperation 1: [Edit] MUST replace the description with the new description.\n")
        self.assertEqual(opened(sig + field + own), [])

    def test_a_marker_naming_an_action_is_not_followed(self):
        sig = "edit(task_id, new_description)\n  answers ok\n"
        action = ("### Edit\n\nTerm edit cap: 1024 code points.\nEdit 1: [Edit] MUST trim and normalize the text, "
                  "compared code point for code point.\n")
        own = ("#### New Description\n\nThe replacement text [Edit] needs.\n\nKind:         Parameter\n\n"
               "Operation 1: [Edit] MUST replace the description with the new description.\n")
        self.assertEqual(len(opened(sig + action + own)), 1)


if __name__ == "__main__":
    unittest.main()
