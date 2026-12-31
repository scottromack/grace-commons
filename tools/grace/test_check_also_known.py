#!/usr/bin/env python3
"""The check of an atom's `*Also known as: ...*` line (unit `atoms: Shared Todo's atoms say what a reader from outside would
call them`): a page that passes, a name that is another atom's name, and a name two atoms claim; and the catalog prints the
line beside the atom's name. Run as a script."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import catalog  # noqa: E402
import check  # noqa: E402

PAGE = """---
title: {title}
---

# {title}

## What it is

{title} does one thing for the tests.

{aka}
"""


class AlsoKnownAs(unittest.TestCase):
    def corpus(self, **akas: str) -> Path:
        root = Path(tempfile.mkdtemp())
        (root / "library" / "atoms").mkdir(parents=True)
        for slug, aka in akas.items():
            title = slug.replace("_", " ").title()
            (root / "library" / "atoms" / f"{slug.replace('_', '-')}.idd").write_text(PAGE.format(title=title, aka=aka), encoding="utf-8")
        return root

    def test_a_line_that_passes(self):
        root = self.corpus(session="*Also known as: a login session, an access token.*", task="*Also known as: a to-do, a chore.*", cart="")
        self.assertEqual(check.also_known_findings(root), [])

    def test_the_line_is_read_whole(self):
        got = check.also_known(PAGE.format(title="Task", aka="*Also known as: a to-do, a chore.*"))
        self.assertEqual(got[1], ["a to-do", "a chore"])
        self.assertIsNone(check.also_known(PAGE.format(title="Task", aka="")))

    def test_an_other_name_that_is_another_atoms_name_is_refused(self):
        root = self.corpus(session="*Also known as: a login session, a task.*", task="")
        found = check.also_known_findings(root)
        self.assertEqual([f.code for f in found], ["A-aka-atom-name"])
        self.assertEqual(found[0].path.name, "session.idd")
        self.assertIn("task.idd", found[0].message)

    def test_a_plural_is_not_another_atoms_name(self):
        root = self.corpus(session="*Also known as: sessions.*")
        self.assertEqual(check.also_known_findings(root), [])

    def test_two_atoms_that_claim_one_name_are_both_refused(self):
        root = self.corpus(session="*Also known as: a ticket.*", task="*Also known as: the Ticket, a chore.*")
        found = check.also_known_findings(root)
        self.assertEqual(sorted(f.code for f in found), ["A-aka-claimed-twice", "A-aka-claimed-twice"])
        self.assertEqual(sorted(f.path.name for f in found), ["session.idd", "task.idd"])

    def test_the_catalog_prints_the_line_beside_the_name(self):
        text = (catalog.catalog.__doc__ or "")  # the catalog entry is built by catalog(root); a one-atom corpus is enough
        root = self.corpus(session="*Also known as: a login session, an access token.*", task="")
        (root / "library" / "bonds.md").write_text("# Bonds\n", encoding="utf-8")
        (root / "library" / "shared-vocabulary.md").write_text("# Shared vocabulary\n", encoding="utf-8")
        out = catalog.catalog(root)
        self.assertIn("**[Session](./atoms/session.idd)** *(also known as a login session, an access token)* (", out)
        self.assertIn("**[Task](./atoms/task.idd)** (", out)
        self.assertTrue(text is not None)


if __name__ == "__main__":
    unittest.main()
