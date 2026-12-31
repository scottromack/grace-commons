#!/usr/bin/env python3
"""Tests for tools/grammar/typed_diff.py (unit `spec-first: two versions of a page are compared by their trees`, step 8 and 9). The plants are
each a copy of List's page with one change; the real pairs are merges of this repository and their first parents. Run as a script."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grammar  # noqa: E402
import typed_diff as D  # noqa: E402

ROOT = HERE.parents[1]
LIST = ROOT / "library" / "atoms" / "list.idd"


def gf_found() -> bool:
    gf, _ = grammar.gf_bin()
    return bool(shutil.which(gf)) or Path(gf).exists()


class NoGf(unittest.TestCase):
    """What needs no gf."""

    def test_the_two_lists_that_stand_in_no_order_are_sorted_and_no_other(self):
        T = D.typed.read_tree
        keys = {}
        a = D.canon(T("SigOf (SigCall x (ConsSnake p (BaseSnake q))) (SigRefuses (ConsRf r (BaseRf s)))"), keys, {})
        b = D.canon(T("SigOf (SigCall x (ConsSnake q (BaseSnake p))) (SigRefuses (ConsRf s (BaseRf r)))"), keys, {})
        self.assertEqual(a, b)
        c = D.canon(T("SigAnswers (ConsArm p (BaseArm q))"), keys, {})
        d = D.canon(T("SigAnswers (ConsArm q (BaseArm p))"), keys, {})
        self.assertNotEqual(c, d)                                  # an answer list is not one of them

    def test_the_first_place_two_trees_part(self):
        a = ("sentences", ("PChk", ("BIdentify", "Actor[a]", "Rec[list]", "Fld[id]")))
        b = ("sentences", ("PChk", ("BIdentify", "Actor[a]", "Rec[list]", "Fld[name]")))
        self.assertEqual(D.first_part(a, b), "sentences > PChk > BIdentify : Fld[id] against Fld[name]")
        s, t = ("set", ("MkSnake", ("BaseSw", ("SwOf", "'name'")))), ("set", ("MkSnake", ("BaseSw", ("SwOf", "'text'"))))
        self.assertEqual(D.first_part(s, t), "only the first has name; only the second has text")

    def test_the_verdict_of_two_items(self):
        I = D.Item
        one, two = ("x",), ("y",)
        self.assertEqual(D.verdict(I("rule", ("a", 1), "A", one), I("rule", ("a", 1), "A", one))[0], "same")
        self.assertEqual(D.verdict(I("rule", ("a", 1), "A", one), I("rule", ("a", 1), "B", one))[0], "worded again")
        self.assertEqual(D.verdict(I("rule", ("a", 1), "A", one), I("rule", ("a", 1), "B", two))[0], "says another thing")
        self.assertEqual(D.verdict(I("rule", ("a", 1), "A", None, False), I("rule", ("a", 1), "B", two))[0], "not read")
        self.assertEqual(D.verdict(I("rule", ("a", 1), "A", None, False), I("rule", ("a", 1), "A", None, False))[0], "same")

    def test_the_exit_is_the_larger_of_what_it_found(self):
        page = lambda *vs: {"page": "p", "verdict": "page", "rules": [{"verdict": v} for v in vs], "declarations": []}      # noqa: E731
        self.assertEqual(D.exit_code([page("same", "worded again", "moved")]), 0)
        self.assertEqual(D.exit_code([page("same", "says another thing")]), 1)
        self.assertEqual(D.exit_code([page("same", "added")]), 1)
        self.assertEqual(D.exit_code([page("gone", "not read")]), 2)


@unittest.skipUnless(gf_found(), "gf not found")
class Plants(unittest.TestCase):
    """List's page against itself changed in one place; what the tool says of the change, and of nothing else."""

    @classmethod
    def setUpClass(cls):
        cls.src = LIST.read_text(encoding="utf-8")
        cls.folder = Path(tempfile.mkdtemp(prefix="typed-diff-test-"))
        cls.before = D.Page(cls.src, "list.idd", "before", cls.folder)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.folder, ignore_errors=True)

    def swap(self, old, new):
        self.assertEqual(self.src.count(old), 1, old)
        return self.src.replace(old, new)

    def said(self, text, label="after"):
        res = D.compare(self.before, D.Page(text, "list.idd", label, self.folder))
        return res, sorted((r["kind"], r["label"], r["verdict"]) for r in res["rules"] + res["declarations"] if r["verdict"] != "same")

    def test_the_same_page_is_the_same(self):
        res, found = self.said(self.src)
        self.assertEqual((found, res["prose lines differ"]), ([], 0))
        self.assertEqual(D.count(res["rules"])["same"], 40)
        self.assertEqual(D.count(res["declarations"])["same"], 28)

    def test_identity_1_in_the_older_spelling_is_worded_again(self):
        res, found = self.said(self.swap("The atom MUST identify a list by the list's list id.", "The atom MUST identify a list by the list id."))
        self.assertEqual(found, [("rule", "Identity 1", "worded again")])
        self.assertEqual(res["prose lines differ"], 0)

    def test_a_field_entry_put_between_two_others_is_added_and_nothing_else_differs(self):
        res, found = self.said(self.swap("#### Author\n", "#### Note\n\nKind:       Field\nField of:   List Record\nProjection: note\n\n#### Author\n"))
        self.assertEqual(found, [("entry", "Note", "added")])        # every constant behind it moved a place, and no rule says another thing

    def test_two_refusals_of_rename_list_in_the_other_order_are_worded_again(self):
        res, found = self.said(self.swap("refuses invalid-request | invalid-id | invalid-name | unknown-list | storage-failure",
                                         "refuses invalid-request | invalid-name | invalid-id | unknown-list | storage-failure"))
        self.assertEqual(found, [("signature", "Rename List", "worded again")])

    def test_an_exceeds_that_becomes_does_not_exceed_says_another_thing(self):
        res, found = self.said(self.swap("the name EXCEEDS the string cap THEN [Make List] and [Rename List]",
                                         "the name DOES NOT EXCEED the string cap THEN [Make List] and [Rename List]"))
        self.assertEqual(found, [("rule", "Operation 2", "says another thing")])
        r = next(x for x in res["rules"] if x["verdict"] == "says another thing")
        self.assertIn("CIf", r["parts"])                              # the place the trees part is named
        self.assertIn("EXCEEDS", r["before"])
        self.assertIn("DOES NOT EXCEED", r["after"])

    def test_an_input_renamed_wherever_it_stands_says_another_thing_wherever_it_stands(self):
        text = self.swap("make_list(name, author)", "make_list(name, writer)")
        text = text.replace("Operation 3: IF the author EQUALS blank OR the author EXCEEDS the string cap THEN [Make List] MUST answer invalid-author.",
                            "Operation 3: IF the writer EQUALS blank OR the writer EXCEEDS the string cap THEN [Make List] MUST answer invalid-author.")
        res, found = self.said(text)
        self.assertEqual(found, [("rule", "Operation 3", "says another thing"), ("signature", "Make List", "says another thing")])
        sig = next(x for x in res["declarations"] if x["verdict"] == "says another thing")
        self.assertEqual(sig["parts"], "SigOf > SigCall : only the first has author; only the second has writer")

    def test_a_rule_with_no_tree_reworded_is_not_read_and_never_guessed(self):
        res, found = self.said(self.swap("The atom MUST NOT hold the items of a list.", "The atom MUST NOT keep the items of a list."))
        self.assertEqual(found, [("rule", "Non-goal 2", "not read")])
        self.assertEqual(D.exit_code([{"page": "p", "verdict": "page", **res}]), 2)

    def test_a_rule_under_a_new_label_is_moved(self):
        res, found = self.said(self.swap("Operation 4: [Make List] MUST answer the list's list id.", "Operation 40: [Make List] MUST answer the list's list id."))
        self.assertEqual(found, [("rule", "Operation 4", "moved")])
        self.assertEqual(next(r for r in res["rules"] if r["verdict"] == "moved")["to"], "Operation 40")
        self.assertEqual(D.exit_code([{"page": "p", "verdict": "page", **res}]), 0)

    def test_a_changed_note_line_is_prose_alone(self):
        res, found = self.said(self.swap("NOTE: End of List.", "NOTE: The end of List."))
        self.assertEqual((found, res["prose lines differ"]), ([], 1))

    def test_an_entry_put_elsewhere_on_the_page_is_no_difference(self):
        text = self.src
        entry = "#### Author\n\nKind:       Field\nField of:   List Record\nProjection: author\n"
        i = text.index("#### Author\n")
        j = text.index("\n#### ", i + 5)
        block = text[i:j + 1]
        self.assertIn("Kind:       Field", block)
        text = text[:i] + text[j + 1:]
        k = text.index("#### Name\n")
        text = text[:k] + block + "\n" + text[k:]
        res, found = self.said(text)
        self.assertEqual(found, [])

    def test_two_constants_it_cannot_tell_apart_stop_it(self):
        keep = self.folder / "twins"
        keep.mkdir()
        (keep / "GraceTypedLex.gf").write_text("abstract GraceTypedLex = GraceTyped ** {\n  fun\n    mem_1 : Mem ;\n    mem_2 : Mem ;\n}\n", encoding="utf-8")
        (keep / "GraceTypedLexEng.gf").write_text('concrete GraceTypedLexEng of GraceTypedLex = GraceTypedEng ** {\n  lin\n    mem_1 = "none" ;\n    mem_2 = "none" ;\n}\n', encoding="utf-8")
        with self.assertRaises(D.Stop) as cm:
            D.constant_keys(keep, "the page")
        self.assertIn("`mem_1` and `mem_2`", str(cm.exception))


@unittest.skipUnless(gf_found(), "gf not found")
class Calls(unittest.TestCase):
    """The call: a commit and its parent, the working tree, a page; and the tree is left as it was."""

    def run_tool(self, *args):
        return subprocess.run([sys.executable, str(HERE / "typed_diff.py"), *args], capture_output=True, text=True, cwd=ROOT)

    def test_the_working_tree_against_a_commit_of_a_page_it_has_not_changed(self):
        r = self.run_tool("HEAD", "--page", "library/atoms/list.idd")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue(r.stdout.startswith("rules: 40 same, 0 worded again, 0 says another thing, 0 moved, 0 added, 0 gone, 0 not read; declarations: 28 same"), r.stdout[:200])

    def test_the_json_has_the_counts_and_the_pages(self):
        import json
        r = self.run_tool("HEAD", "HEAD", "--page", "library/atoms/list.idd", "--json")
        got = json.loads(r.stdout)
        self.assertEqual((got["rules"]["same"], got["declarations"]["same"], len(got["pages"])), (40, 28, 1))

    def test_the_merge_that_said_each_declaration_once_changed_no_rule(self):
        # 9fb6ab70 (List, Credential and Task say each declaration once) and its first parent: three pages, no rule says another thing
        if subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", "9fb6ab70^1"], capture_output=True).returncode != 0:
            self.skipTest("the commit is not in this clone")
        before = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain"], capture_output=True, text=True).stdout
        r = self.run_tool("9fb6ab70^1", "9fb6ab70")
        after = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain"], capture_output=True, text=True).stdout
        self.assertEqual(before, after)                                    # nothing written in the tree
        first = r.stdout.splitlines()[0]
        self.assertIn("0 says another thing, 0 moved, 0 added, 0 gone, 0 not read; declarations:", first)
        self.assertEqual(r.returncode, 1)                                  # the declarations were written another way, and the tool says so


if __name__ == "__main__":
    unittest.main()
