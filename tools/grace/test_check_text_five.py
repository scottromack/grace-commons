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

    def test_a_rule_capping_every_string_input_of_each_action_answers_the_cap(self):
        # Credential's String 7, 9 and 11 and Permissions' String 6 and 7 (unit `library: every text input has a cap`)
        sig = "grant(subject, action_scope)\n  answers ok\npermitted(subject, action_scope)\n  answers ok\n"
        rules = ("Term action scope: what a grant covers.\nOperation 1: [Grant] MUST record the action scope.\n"
                 "String 6: IF a string input EXCEEDS the length bound THEN [Grant] MUST answer invalid-request.\n")
        self.assertEqual(len(opened(sig + rules)), 1)  # [Permitted] carries it too, and no rule caps it there
        rules += "String 7: [Permitted] MUST read an over-length string input as matching nothing.\n"
        self.assertEqual(opened(sig + rules), [])

    def test_an_input_of_a_type_that_is_no_text_is_silent(self):
        # Ordering's destination, a [Place], whose Term says a whole number
        sig = "move_item(item_id, destination)\n  answers ok\n"
        page = (sig + "Term place: a whole number, the position of an entry — a [Place].\n"
                "Term destination: the place a call asks the entry to be carried to — a [Place].\n"
                "Operation 1: [Move Item] MUST replace the entry's place with the destination.\n")
        self.assertEqual(opened(page), [])

    def test_a_cap_term_over_every_string_input_answers_the_cap(self):
        # Approval Step's `Term string cap: the bound on a string input's length ...`: Execution Contract Input 2 gives
        # the refusal, so every string input of the page is capped
        page = (SIG + "Term name: the words a list is called by.\nOperation 1: [Make] MUST record the name.\n"
                "Term string cap: the bound on a string input's length in Unicode code points; 1,024 code points "
                "where a deployment declares none.\n")
        self.assertEqual(opened(page), [])

    def test_a_value_a_refusal_holds_to_a_set_is_silent(self):
        # Moderation's move, Recurrence's months, Role's role name
        sig = "moderate(move, months, role_name)\n  answers ok\n"
        page = (sig + "Operation 1: [Moderate] MUST record the move, the months and the role name.\n"
                "Operation 2: IF the move IS NOT IN hide, show THEN [Moderate] MUST answer invalid-move.\n"
                "Operation 3: IF a month of the call IS NOT IN the month numbers THEN [Moderate] MUST answer "
                "invalid-month.\n")
        self.assertEqual([m.split("`")[1] for m in opened(page)], ["role name"])
        page += ("Operation 4: IF the role table holds no role carrying the role name THEN [Moderate] MUST answer "
                 "invalid-role.\n")
        self.assertEqual(opened(page), [])

    def test_a_digest_kept_in_place_of_the_input_is_not_the_input(self):
        # Punch Card's card code: the card keeps its digest (State 3), never the code
        sig = "stamp(card_code)\n  answers ok\n"
        page = sig + "Operation 1: [Stamp] MUST record the card code digest.\n"
        self.assertEqual(opened(page), [])
        self.assertEqual(len(opened(sig + "Operation 1: [Stamp] MUST record the card code.\n")), 1)

    def test_a_duration_by_its_name_is_silent(self):
        sig = "take(key, duration)\n  answers ok\n"
        self.assertEqual(opened(sig + "Operation 1: [Take] MUST record the duration.\n"), [])

    def test_the_check_gates(self):
        self.assertNotIn("T-text-five", check.ADVISORY)


if __name__ == "__main__":
    unittest.main()
