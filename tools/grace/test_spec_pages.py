#!/usr/bin/env python3
"""spec_pages.py (unit `bonds: one name, eight pages`): a spec read as its pages joined, by the folder beside its page
and no table; Status stays last; a line of the joined text is named on the page it stands on."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import spec_pages  # noqa: E402

LINE = "---\ntitle: Bonds\nnav_order: 4\n---\n\n# Bonds\n\n## What it is\n\nA bond.\n\n## Direction\n\nDirection 1: A.\n\n## Status\n\nDraft.\n"


def kind(title, order, body):
    return f"---\ntitle: \"Bonds: {title}\"\nnav_order: {order}\n---\n\n# Bonds: {title}\n\n{body}"


class SpecPages(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "library" / "bonds").mkdir(parents=True)
        (self.root / "library" / "bonds.md").write_text(LINE)
        # written in the reverse of their order: the order is nav_order, not the folder's listing
        (self.root / "library" / "bonds" / "b.md").write_text(kind("Journal", 2, "## Journal\n\nJournal 1: B.\n\n"))
        (self.root / "library" / "bonds" / "a.md").write_text(kind("Key", 1, "## Key\n\nKey 1: A.\n\n"))
        self.spec = self.root / "library" / "bonds.md"

    def tearDown(self):
        self.tmp.cleanup()

    def test_a_page_with_no_folder_is_read_whole(self):
        (self.root / "library" / "x.md").write_text("# X\n\n## Status\n\nDraft.\n")
        self.assertEqual(spec_pages.text(self.root / "library" / "x.md"), "# X\n\n## Status\n\nDraft.\n")
        self.assertEqual(spec_pages.parts(self.root / "library" / "x.md"), [])
        (self.root / "library" / "y.idd").write_text("A page.\n")
        self.assertEqual(spec_pages.text(self.root / "library" / "y.idd"), "A page.\n")
        (self.root / "library" / "z.txt").write_text("A fixture.\n")      # a file of no page's suffix is one page, never a folder
        self.assertEqual(spec_pages.text(self.root / "library" / "z.txt"), "A fixture.\n")

    def test_the_pages_joined_in_nav_order_with_status_last_and_headers_cut(self):
        t = spec_pages.text(self.spec)
        want = (LINE.split("## Status")[0] + "## Key\n\nKey 1: A.\n\n" + "## Journal\n\nJournal 1: B.\n\n" + "## Status" + LINE.split("## Status")[1])
        self.assertEqual(t, want)
        self.assertEqual([p.name for p in spec_pages.pages(self.spec)], ["bonds.md", "a.md", "b.md"])
        self.assertEqual([p.name for p in spec_pages.parts(self.spec)], ["a.md", "b.md"])

    def test_a_line_is_named_on_the_page_it_stands_on(self):
        t = spec_pages.text(self.spec).split("\n")
        for want_page, want_text in (("bonds.md", "Direction 1: A."), ("a.md", "Key 1: A."), ("b.md", "Journal 1: B."), ("bonds.md", "Draft.")):
            n = t.index(want_text) + 1
            page, at = spec_pages.where(self.spec, n)
            self.assertEqual(page.name, want_page, want_text)
            self.assertEqual(page.read_text().split("\n")[at - 1], want_text)
        # a spec of one page: its own line
        (self.root / "library" / "x.md").write_text("one\ntwo\n")
        self.assertEqual(spec_pages.where(self.root / "library" / "x.md", 2), (self.root / "library" / "x.md", 2))

    def test_the_text_at_a_commit_is_the_pages_joined_as_they_stood(self):
        g = ["git", "-C", str(self.root)]
        subprocess.run([*g, "init", "-q"], check=True)
        subprocess.run([*g, "add", "-A"], check=True)
        subprocess.run([*g, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "one"], check=True)
        before = spec_pages.text(self.spec)
        (self.root / "library" / "bonds" / "a.md").write_text(kind("Key", 1, "## Key\n\nKey 1: Changed.\n\n"))
        self.assertEqual(spec_pages.text_at(self.root, "HEAD", "library/bonds.md"), before)
        self.assertNotEqual(spec_pages.text(self.spec), before)
        self.assertIsNone(spec_pages.text_at(self.root, "HEAD", "library/none.md"))

    def test_the_folder_form_and_find(self):
        d = self.root / "library" / "folded"
        d.mkdir()
        (d / "index.md").write_text(LINE)
        (d / "k.md").write_text(kind("K", 1, "## K\n\nK 1: A.\n\n"))
        self.assertIn("K 1: A.", spec_pages.text(d))
        self.assertEqual(spec_pages.find(self.root / "library", "folded"), d)
        self.assertEqual(spec_pages.find(self.root / "library", "bonds"), self.spec)

    def test_a_history_page_is_no_page_of_the_spec(self):
        (self.root / "library" / "bonds" / "a.hist.md").write_text("old\n")
        self.assertEqual([p.name for p in spec_pages.pages(self.spec)], ["bonds.md", "a.md", "b.md"])


if __name__ == "__main__":
    unittest.main()
