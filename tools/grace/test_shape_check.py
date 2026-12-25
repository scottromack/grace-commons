#!/usr/bin/env python3
"""Tests for shape_check.py (unit `tooling: the shape check`): a fixture page for each kind of finding, one clean page,
written into a temporary tree, and the retired names read from a temporary git history.

    python3 tools/grace/test_shape_check.py
"""
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import shape_check as C  # noqa: E402
from test_shape_measure import atom_page, tree  # noqa: E402

FINDS = atom_page("Alpha", {
    "widget cap": "the bound on a widget's length.",
    "gadget cap": "the longest gadget; 5 code points where a deployment declares none.",
    "holding rule": "one-per-item | one-of-each, how many a person holds; one-per-item where a deployment declares none.",
    "limit": "the most a widget holds, or `unbounded`; 5 where a deployment declares none.",
    "validity": "the duration the deployment declares for a widget, which EXCEEDS zero."}, [
    "Capability requirement 1: The deployment MAY declare the widget cap PER Execution Contract Input 2.",
    "Capability requirement 2: The deployment MAY supply the gadget cap ONLY IF the gadget cap IS IN the positive counts PER Execution Contract Input 2.",
    "Capability requirement 3: The deployment MAY declare the holding rule PER Execution Contract Input 2.",
    "Capability requirement 4: The deployment MAY declare the limit PER Execution Contract Input 2.",
    "Capability requirement 5: The deployment MUST declare the validity PER widget.",
    "Operation 1: [Make] MUST NOT write.",
    "Operation 2: [Make] MUST answer the widget.",
    "Operation 3: [Make] MUST order the widgets.",
    "Operation 4: IF the holding rule EQUALS one-of-each THEN [Make] MUST answer refused.",
    "Invariant 1.1: EVERY widget MUST carry a name."]) + (
    "\n## Decisions\n\nAlpha was cut out of Audit Trail, when the library held 60 atoms.\n\n"
    "NOTE: why Operation 3 has no statement — the generator has no form for `MUST order`.\n")

CLEAN = atom_page("Delta", {"name cap": "the longest name; 64 code points where a deployment declares none."}, [
    "Capability requirement 1: The deployment MAY declare the name cap PER Execution Contract Input 2.",
    "Operation 1: [Name] MUST answer the name.",
    "Operation 2: [Name] MUST give the name a tag."]) + (
    "\n## Decisions\n\nDelta keeps ~60 names; the shared vocabulary says so.\n\n"
    "NOTE: why Operation 1 and Operation 2 have no statement — no form reads it.\n")


def other(title: str) -> str:
    return atom_page(title, {}, ["Operation 1: [Keep] MUST NOT write.", f"Operation 2: [Keep] MUST answer the {title.lower()}."])


STATEMENTS = {
    "alpha": {"unstated": [{"label": "Operation 2", "why": "no form for it"}, {"label": "Operation 3", "why": "no form"}],
              "kept_unstated": [{"label": "Invariant 1.1, [Make]", "why": "the printed modules define no grace.alpha_service.make"}]},
    "delta": {"unstated": [{"label": "Operation 1", "why": "no form"}],
              "others": [{"label": "Operation 2", "form": "[Action] MUST give <effect>"}]},
}


def run(root: Path, slug: str, printed: Path) -> dict:
    return STATEMENTS[slug]


class ShapeCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = tree({"library/atoms/alpha.idd": FINDS, "library/atoms/delta.idd": CLEAN,
                         "library/atoms/beta.idd": other("Beta"), "library/atoms/gamma.idd": other("Gamma"),
                         "demos/todo/alpha/proof/printed/a.v": "", "demos/todo/delta/proof/printed/d.v": ""})
        cls.m = C.check(cls.root, ["alpha", "delta", "beta"], run=run, retired=["Audit Trail", "Trail"])
        cls.alpha, cls.delta, cls.beta = cls.m["pages"]

    def got(self, page: dict) -> set:
        return {(f["change"], f["label"] or f["what"].split(":")[0]) for f in page["findings"]}

    def test_each_kind_of_finding(self):
        self.assertEqual(self.got(self.alpha), {
            (2, "Capability requirement 1"),                 # the widget cap: no default
            (2, "Capability requirement 2"),                 # the gadget cap: said another way (`MAY supply`)
            (3, "Capability requirement 4"),                 # the limit's bound admits `unbounded`
            (3, "Operation 4"),                              # a rule conditioned on the holding rule's value
            (9, "names the retired composition Audit Trail"),  # and Trail, inside it, is not read again
            (11, "'60 atoms' is a count typed by hand"),
            (13, "Operation 2")})                            # no statement and no why line
        whats = [f["what"] for f in self.alpha["findings"] if f["label"] == "Capability requirement 2"]
        self.assertEqual(whats, ["a setting said another way, `MAY supply`: the gadget cap (Capability requirement 2)"])

    def test_what_is_printed_apart(self):
        a = self.alpha["apart"]
        self.assertEqual([f["label"] for f in a["stage_f"]], ["Invariant 1.1"])   # unstated only for a missing name
        self.assertEqual([f["label"] for f in a["required"]], ["Capability requirement 5"])
        self.assertEqual([(f["label"], f["what"].split(":")[0]) for f in a["shapes"]],
                         [("Operation 1", "3 atoms state it, no home cited")])     # alpha, beta and gamma
        self.assertEqual(self.alpha["by_change"], {2: 2, 3: 2, 9: 1, 11: 1, 13: 1})

    def test_the_clean_page(self):
        self.assertEqual(self.delta["findings"], [])
        self.assertTrue(self.delta["printed"])
        self.assertEqual(self.m["clean"], ["delta", "beta"])

    def test_an_atom_not_printed_is_not_checked_for_change_13(self):
        self.assertFalse(self.beta["printed"])
        self.assertIn("change 13 is not checked", "\n".join(C.render_page(self.beta)))

    def test_the_library_total(self):
        self.assertEqual((self.m["total"], self.m["by_change"]), (7, {2: 2, 3: 2, 9: 1, 11: 1, 13: 1}))
        self.assertEqual(self.m["apart"], {"shapes": 2, "stage_f": 1, "required": 1})   # alpha's and beta's
        self.assertIn("The shape check over library/atoms: 3 atoms, 7 findings", C.render_library(self.m)[0])

    def test_why_lines_name_lists_and_runs(self):
        text = ("NOTE: why Invariant 2.1, Invariant 3.1 and Invariant 4.1 have no statement — history.\n"
                "NOTE: why Operation 4 through 6 have no statement — x.\nNOTE: why Operation 9 — a reason, not this form.\n")
        self.assertEqual(C.why_labels(text), {"Invariant 2.1", "Invariant 3.1", "Invariant 4.1", "Operation 4",
                                              "Operation 5", "Operation 6"})
        self.assertEqual(C.label_of("Operation 48 [Move]"), "Operation 48")
        self.assertEqual(C.label_of("Identity 5, [Move]"), "Identity 5")

    def test_retired_names_are_read_from_git(self):
        root = tree({"library/compositions/old-thing.md": "---\ntitle: Old Thing\n---\n",
                     "library/compositions/old-thing.hist.md": "---\ntitle: Old Thing history\n---\n",
                     "library/compositions/shared-todo.md": "---\ntitle: Shared Todo\n---\n"})
        g = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-C", str(root)]
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        subprocess.run([*g, "add", "-A"], check=True)
        subprocess.run([*g, "commit", "-qm", "c"], check=True)
        subprocess.run([*g, "rm", "-rqf", "library/compositions"], check=True)        # the compositions retire
        (root / "library" / "apps" / "shared-todo").mkdir(parents=True)
        (root / "library" / "apps" / "shared-todo" / "index.md").write_text("---\ntitle: Shared Todo as an app\n---\n")
        self.assertEqual(C.retired_compositions(root, "HEAD"), ["Old Thing"])   # a live page still titled so is out


if __name__ == "__main__":
    unittest.main()
