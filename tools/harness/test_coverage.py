#!/usr/bin/env python3
"""Tests for the coverage figure (tools/harness/coverage.py): python3 tools/harness/test_coverage.py"""
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from coverage import count, summary, cells  # noqa: E402

MATRIX = """# Coverage matrix — `x`

| Spec invariant (no. + name) | Load-bearing (vote)? | Verdict | Model construct / reason |
|---|---|---|---|
| Invariant 1 — one | yes | `checked` covered | `Inv1`. Broken by `x-buggy.tla`. |
| Invariant 2 — two | yes | **`checked`** covered | `Inv2`, no twin named. |
| Invariant 3 — three | no | `owed` out-of-scope | not modelled |
| Invariant 4 — four | no | `elsewhere` out-of-scope | Y's model, `Inv_Y` |
| Invariant 5 — five | no | `unstatable` out-of-scope | wiring |
| Invariant 6 — six | no | `retired` deleted | merged into 5 |
| Invariant 7 — seven | no | out-of-scope | no word |
| Capability requirement 1 — one | no | `deployment` out-of-scope | the deployment's to meet |

| Twin | Check it breaks alone |
|---|---|
| `x-buggy.tla` | `Inv1` |
"""


def run(text):
    with tempfile.TemporaryDirectory() as d:
        (pathlib.Path(d) / "x.md").write_text(text, encoding="utf-8")
        (pathlib.Path(d) / "README.md").write_text("| a | Verdict |\n|---|---|\n| b | none |\n", encoding="utf-8")
        return count(d)


class Coverage(unittest.TestCase):
    def test_each_word_counted_and_retired_left_out(self):
        pages, _ = run(MATRIX)
        self.assertEqual(pages["x"], {"checked": 2, "elsewhere": 1, "owed": 1, "unstatable": 1, "deployment": 1, "retired": 1})
        self.assertEqual(summary(pages), "Of 6 rules on 1 matrices: 2 (33%) checked by a model that holds, "
                         "1 (17%) checked on another pattern, 1 (17%) owed, 1 (17%) cannot be stated, "
                         "1 (17%) the deployment's to meet")

    def test_a_deployment_requirement_is_counted_apart_never_as_checked(self):
        pages, problems = run("| Rule | Verdict |\n|---|---|\n| Capability requirement 1 | `deployment` outside the atom |\n")
        self.assertEqual(pages["x"]["deployment"], 1)
        self.assertEqual(pages["x"]["checked"] + pages["x"]["unstatable"], 0)
        self.assertEqual(problems, [])
        self.assertIn("1 (100%) the deployment's to meet", summary(pages))

    def test_a_row_with_no_word_and_a_checked_row_with_no_twin_are_problems(self):
        _, problems = run(MATRIX)
        self.assertEqual(problems, [("x", 6, "checked, and names no twin that breaks it"), ("x", 11, "no verdict word")])

    def test_tables_without_a_verdict_column_and_the_readme_are_not_rules(self):
        pages, problems = run(MATRIX.split("| Invariant 7")[0] + "\n| Twin | Check |\n|---|---|\n| `y-buggy.tla` | `Inv9` |\n")
        self.assertEqual(sum(pages["x"].values()), 6)
        self.assertEqual(len(problems), 1)

    def test_a_twin_named_by_its_path_is_named_in_the_models_folder_or_beside(self):
        # A matrix links its models from tools/harness/coverage/ (atoms/models/; Scott, 2026-11-13, ruling 6).
        for link in ("../../atoms/models/x-buggy.tla", "../../atoms/x-buggy.als"):
            row = f"| Invariant 1 — one | yes | `checked` covered | `Inv1`. Broken by [`x-buggy`]({link}). |\n"
            pages, problems = run(MATRIX.split("| Invariant 2")[0].replace(MATRIX.split("\n")[4] + "\n", row))
            self.assertEqual(pages["x"]["checked"], 1, link)
            self.assertEqual(problems, [], link)

    def test_a_pipe_inside_a_code_span_does_not_split_a_cell(self):
        self.assertEqual(cells("| a | `x | y` | b |"), ["a", "`x | y`", "b"])


if __name__ == "__main__":
    unittest.main()
