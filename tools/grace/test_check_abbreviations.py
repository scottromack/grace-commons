#!/usr/bin/env python3
"""Abbreviations only for named standards (unit `library: abbreviations only for named standards`,
Scott 2026-11-28 8:12 AM Central): check.py's abbreviation_findings."""
import os
import sys
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check  # noqa: E402


def tokens(text: str) -> list[str]:
    return [f.message.split(":")[0] for f in
            check.abbreviation_findings(Path("library/atoms/x.idd"), text.split("\n"))]


class AbbreviationTest(unittest.TestCase):
    def test_jargon_in_prose_fires(self):
        self.assertEqual(tokens("A bank runs KYC and AML checks before onboarding."), ["KYC", "AML"])

    def test_a_named_standard_is_silent(self):
        self.assertEqual(tokens("HIPAA section 164.312(b), ISO 8601, RFC 9562, SHA-256 and PCI DSS."), [])

    def test_the_whitelist_and_reserved_tokens_are_silent(self):
        self.assertEqual(tokens("An SMS to a URL with an ID. The atom MUST refuse IF blank."), [])

    def test_code_spans_and_link_targets_are_silent(self):
        self.assertEqual(tokens("`TTL_SECONDS` and [Lease](../atoms/lease.idd#TTL) say nothing."), [])

    def test_the_language_name_and_the_toc_marker_are_silent(self):
        self.assertEqual(tokens("1. TOC\n{:toc}\nGRACE-lang Closed vocabulary 15."), [])

    def test_length_is_two_to_seven_letters(self):
        self.assertEqual(tokens("A QZ and an ABCDEFGH."), ["QZ"])

    def test_below_status_is_history_and_silent(self):
        self.assertEqual(tokens("## Status\nlast gate: GRID and EOS not run"), [])

    def test_it_gates_since_the_atoms_are_at_zero(self):
        self.assertNotIn("A-abbreviation", check.ADVISORY)

    def test_the_passed_calls_are_silent(self):
        # Scott 2026-11-29 8:08 AM Central: AM and PM whitelisted, UTC, IANA, SOC, FIDO and EC standard names,
        # the MIT License and TLA+ names, Roman numerals exempt
        self.assertEqual(tokens("At 9 AM UTC, per the IANA database, SOC 2 and FIDO2 and 2002/58/EC under the MIT "
                                "License, in TLA+, a Schedule II drug and Basel III."), [])

    def test_an_institute_or_an_agency_alone_still_fires(self):
        self.assertEqual(tokens("From MIT's sync-engine, audited by the FDA."), ["MIT", "FDA"])


if __name__ == "__main__":
    unittest.main()
