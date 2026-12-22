#!/usr/bin/env python3
"""A copy of Contact Layer keeps what happened and what to do (unit `atom: Contact Layer, named layouts and the
copy check`, Scott 2026-11-29 9:13 AM Central, "yes"): check.py's copy_findings, Contact Layer Copy 4."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check  # noqa: E402

GOOD = """| Refusal | Actions that answer it | What happened | What to do |
|---|---|---|---|
| `denied` | every gated action | Only the list's author can do that. | Ask the author. |
| `expired` | accept, decline | That invitation has run out. | Ask for a new invitation. |
"""


def codes(text: str) -> list[str]:
    return [f.message for f in check.copy_findings(Path("library/apps/x/.grace/contact-layer.idd"), text)]


class ContactLayerCopyTest(unittest.TestCase):
    def test_a_full_message_table_is_silent(self):
        self.assertEqual(codes("# Copy\n\n" + GOOD), [])

    def test_a_dropped_column_fires(self):
        text = GOOD.replace("| What to do |", "|").replace("|---|---|---|---|", "|---|---|---|")
        text = "\n".join(line.rsplit("|", 2)[0] + "|" if line.startswith("| `") else line
                         for line in text.split("\n"))
        found = codes(text)
        self.assertEqual(len(found), 1)
        self.assertIn("no what to do column", found[0])

    def test_a_blank_cell_fires_on_its_row(self):
        text = GOOD.replace("That invitation has run out.", "")
        found = codes(text)
        self.assertEqual(len(found), 1)
        self.assertIn("`expired`", found[0])
        self.assertIn("what happened", found[0])

    def test_a_copy_with_no_message_table_fires(self):
        found = codes("# Copy\n\n| Page | Path |\n|---|---|\n| List | `/read-list` |\n")
        self.assertEqual(len(found), 1)
        self.assertIn("no message table", found[0])

    def test_copies_are_found_in_an_apps_grace_folder(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "library" / "atoms").mkdir(parents=True)
            (root / "library" / "atoms" / "contact-layer.idd").write_text(GOOD, encoding="utf-8")
            (root / "library" / "apps" / "todo" / ".grace").mkdir(parents=True)
            (root / "library" / "apps" / "todo" / ".grace" / "contact-layer.idd").write_text(GOOD, encoding="utf-8")
            names = [p.relative_to(root).as_posix() for p in check.contact_layer_copies(root)]
            self.assertEqual(names, ["library/atoms/contact-layer.idd", "library/apps/todo/.grace/contact-layer.idd"])

    def test_the_library_page_holds_its_own_table(self):
        # an atom again since 2026-12-22 (unit `library: Contact Layer is an atom again, recordless`)
        root = Path(HERE).parents[1]
        atom = root / "library" / "atoms" / "contact-layer.idd"
        self.assertEqual(check.copy_findings(atom, atom.read_text(encoding="utf-8")), [])

    def test_it_gates(self):
        self.assertNotIn("C-copy-message", check.ADVISORY)

    def test_the_contract_page_is_read_in_an_atoms_form(self):
        # unit `method: Contact Layer is a contract, and a recordless atom is named` (2026-12-06): the rule checks that
        # read an atom's page read Contact Layer's, and no other page outside atoms/; an atom again since 2026-12-22
        root = Path(HERE).parents[1]
        self.assertTrue(check.atom_form(root / "library" / "atoms" / "contact-layer.idd"))
        self.assertTrue(check.atom_form(root / "library" / "atoms" / "task.idd"))
        self.assertFalse(check.atom_form(root / "library" / "bonds.md"))
        self.assertFalse(check.atom_form(root / "library" / "compositions" / "login.md"))


SHOWING = """| Event | Outcome | Rules |
|---|---|---|
| The person opens a path the page map holds | The page | Operation 1 |
| The success of an action placed on the page of a read | The page of the read | Page map 7 |
| The success, with an arrived record, of an action with a page of the action's own | The nearest read's page | Page map 8 |
| The success, with no arrived record, of an action with a page of the action's own | The first page | Term first page |
| The success of a signed-out action that starts no session | The action's own page, with its done notice | Term done notice |
| The header action's success | The first page | Term header action |
| An action called from the page answers a message answer | The same page, with the message | Message 4 |
"""

PAGE_MAP = """| Page | Path | Read shown | Actions called from it | Jobs it shows |
|---|---|---|---|---|
| List | `/read-list` | read list | add task | 1 |
| Sign in | `/sign-in` | none | sign in | none |
"""

APP = """# App

## Actions

| Action | Inputs | Atoms' actions it calls |
|---|---|---|
| add task | list id | Task's Add |
| sign in | email | Credential's Verify |
| sign out | none | Session's Revoke |
| read list | list id | List's Read List |
{extra}
## Status
"""


class ShowingTableTest(unittest.TestCase):
    """Contact Layer Copy 18 (unit `atom: Contact Layer lists every way a page is shown`, Scott 2026-12-05):
    check.py's showing_findings."""

    def run_on(self, copy_text: str, extra: str = "") -> list[str]:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "library" / "apps" / "x" / ".grace").mkdir(parents=True)
            (root / "library" / "apps" / "x" / "index.md").write_text(APP.format(extra=extra), encoding="utf-8")
            copy = root / "library" / "apps" / "x" / ".grace" / "contact-layer.idd"
            copy.write_text(copy_text, encoding="utf-8")
            return [f.message for f in check.showing_findings(root, copy, copy_text)]

    def test_every_action_under_a_row_is_silent(self):
        self.assertEqual(self.run_on(SHOWING + "\n" + PAGE_MAP), [])

    def test_no_showing_table_fires(self):
        found = self.run_on(PAGE_MAP)
        self.assertEqual(len(found), 1)
        self.assertIn("no showing table", found[0])

    def test_a_blank_outcome_fires(self):
        found = self.run_on(SHOWING.replace("| The first page | Term first page |", "|  | Term first page |")
                            + "\n" + PAGE_MAP)
        self.assertEqual(len(found), 1)
        self.assertIn("blank", found[0])

    def test_a_missing_row_fires(self):
        text = "\n".join(l for l in SHOWING.split("\n") if "header action's success" not in l)
        found = self.run_on(text + "\n" + PAGE_MAP)
        self.assertTrue(any("the header action's success" in f for f in found), found)

    def test_an_action_on_no_page_fires(self):
        found = self.run_on(SHOWING + "\n" + PAGE_MAP, extra="| rename list | list id, name | List's Rename List |")
        self.assertEqual(len(found), 1)
        self.assertIn("rename list", found[0])

    def test_the_library_page_puts_every_action_of_its_example_app_under_a_row(self):
        root = Path(HERE).parents[1]
        atom = root / "library" / "atoms" / "contact-layer.idd"
        text = atom.read_text(encoding="utf-8")
        self.assertEqual(check.copy_app_page(root, atom, text), root / "library" / "apps" / "shared-todo" / "index.md")
        self.assertEqual(check.showing_findings(root, atom, text), [])

    def test_it_gates(self):
        self.assertNotIn("C-copy-showing", check.ADVISORY)


if __name__ == "__main__":
    unittest.main()
