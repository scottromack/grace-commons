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
        # Shared Todo's App answer 6 as the plain Todo's stood (a7d4b40e took that page): a pronoun and an OR obligation.
        # Shared Todo's App permission 3 is `Deleted:` and no rule of the page carries a passive the copula check flags,
        # so C-copula is not fired here (unit `tooling: the tests that read the plain Todo's page read Shared Todo's`, step 4 (b))
        text = (ROOT / "library/apps/shared-todo/index.md").read_text(encoding="utf-8").replace(
            "App answer 6: request sign up, request reset and invite MUST NOT answer the caller with the link the action "
            "issues or the link token.",
            "App answer 6: An action that issues a link MUST NOT answer its caller with the link OR the link token.")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "index.md"
            p.write_text(text, encoding="utf-8")
            codes = {f.code for f in check.scan(p)} & check.APP_RULE_CHECKS
        self.assertEqual(codes, {"P-pronoun", "V-or-obligation"})

    def test_the_copula_check_fires_on_a_planted_passive(self):
        # C-copula's twin, a planted line held here and read from no app's page (unit `tooling: C-copula keeps its
        # twin in the tests of the tool that holds it`): App permission 1 is the passive the plain Todo's page once
        # carried, "MUST NOT be gated"; App permission 2 carries a declared verb and draws no rule check.
        text = ("# Pair\n\n```\n"
                "App permission 1: sign up, request reset and finish reset MUST NOT be gated.\n"
                "App permission 2: The app MUST gate read list on the scope `member` of the list.\n"
                "```\n")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "index.md"
            p.write_text(text, encoding="utf-8")
            found = [f for f in check.scan(p) if f.code in check.APP_RULE_CHECKS]
        self.assertEqual([(f.line, f.code) for f in found], [(4, "C-copula")])

if __name__ == "__main__":
    unittest.main()
