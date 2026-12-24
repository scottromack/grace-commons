#!/usr/bin/env python3
"""The rule checks the gate runs on an app page written in GRACE lang (check.py GRAMMAR_APPS, APP_RULE_CHECKS; unit
`app: Todo's rules written in GRACE lang, from the reviewed draft`, 2026-12-02): each such page passes them, and
each check still fires on the page's old wording."""
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import check  # noqa: E402


class AppRuleChecks(unittest.TestCase):
    def test_each_grammar_app_passes_its_rule_checks(self):
        for rel in check.GRAMMAR_APPS:
            page = ROOT / rel
            self.assertTrue(page.is_file(), rel)
            bad = [f for f in check.scan(page) if f.code in check.APP_RULE_CHECKS]
            self.assertEqual(bad, [], rel)

    def test_the_checks_fire_on_the_old_wording(self):
        # App permission 3 in the passive App permission 2 stood in before the rewording (App permission 2 is retired
        # into Term need permission since 2026-12-24), and App answer 6 as it stood: a passive, a pronoun, an OR obligation
        text = (ROOT / "library/apps/todo/index.md").read_text(encoding="utf-8").replace(
            "App permission 3: The app MUST NOT gate make list, sign in, sign out, read my lists, read my email, "
            "request sign up, finish sign up, request reset and finish reset.",
            "App permission 3: make list, sign in, sign out, read my lists, read my email, request sign up, finish "
            "sign up, request reset and finish reset MUST NOT be gated.").replace(
            "App answer 6: request sign up and request reset MUST NOT answer the caller with the link the action "
            "issues or the link token.",
            "App answer 6: An action that issues a link MUST NOT answer its caller with the link OR the link token.")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "index.md"
            p.write_text(text, encoding="utf-8")
            codes = {f.code for f in check.scan(p)} & check.APP_RULE_CHECKS
        self.assertEqual(codes, {"C-copula", "P-pronoun", "V-or-obligation"})


if __name__ == "__main__":
    unittest.main()
