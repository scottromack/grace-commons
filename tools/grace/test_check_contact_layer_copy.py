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

    def test_the_library_atom_holds_its_own_table(self):
        root = Path(HERE).parents[1]
        atom = root / "library" / "atoms" / "contact-layer.idd"
        self.assertEqual(check.copy_findings(atom, atom.read_text(encoding="utf-8")), [])

    def test_it_gates(self):
        self.assertNotIn("C-copy-message", check.ADVISORY)


if __name__ == "__main__":
    unittest.main()
