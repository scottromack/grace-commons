#!/usr/bin/env python3
"""Tests for tools/grace/rocq_run.py, the run that compiles the proof tree on every core but two: a file of independent theorems
is dealt into parts and none is lost, a file that is not only such theorems stays whole (runner_form.v is one), the answers
come out in one order under the file's own name, and a theorem Rocq refuses ends the run with exit 1 and its words. The
runs need `rocq` on the path (the parts are compiled, nothing of Hydra's is read); they are skipped where there is none.

    python3 tools/grace/test_rocq_run.py
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rocq_run as RR  # noqa: E402

HEAD = "Require Import Stdlib.Strings.String.\nOpen Scope string_scope.\n\n"


def theorem(name: str, ok: bool = True) -> str:
    proof = "exact I." if ok else "exact (I I)."
    return f"Theorem {name} : True.\nProof. {proof} Qed.\nPrint Assumptions {name}.\n\n"


def many(n: int, bad: int = -1) -> str:
    return "(* Generated; never edited. *)\n\n" + HEAD + "".join(theorem(f"t{i}", i != bad) for i in range(n))


class Cut(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir)

    def test_a_file_of_independent_theorems_is_dealt_and_none_is_lost(self):
        f = self.dir / "gates.v"
        f.write_text(many(10))
        parts = RR.cut(f, 3)
        self.assertEqual(len(parts), 4)                                   # ceil(10 / 3) parts
        names = sorted(n for t in parts.values() for n in re.findall(r"(?m)^Theorem (\w+)", t))
        self.assertEqual(names, sorted(f"t{i}" for i in range(10)))       # every theorem in exactly one part
        prints = sorted(n for t in parts.values() for n in re.findall(r"(?m)^Print Assumptions (\w+)\.", t))
        self.assertEqual(prints, names)                                   # each with its own Print Assumptions
        self.assertEqual({p.name for p in parts}, {f"gates__{i:03d}.v" for i in range(4)})
        for t in parts.values():
            self.assertIn("Require Import Stdlib.Strings.String.", t)    # the file's own head, in every part
            self.assertIn("Open Scope string_scope.", t)

    def test_a_short_file_stays_whole(self):
        f = self.dir / "short.v"
        f.write_text(many(3))
        self.assertEqual(RR.cut(f, 3), {})

    def test_a_file_that_is_not_only_such_theorems_stays_whole(self):
        # runner_form.v: a theorem with no Print Assumptions stands among them
        f = self.dir / "runner_form.v"
        f.write_text(many(8) + "Theorem lone : True.\nProof. exact I. Qed.\n")
        self.assertEqual(RR.cut(f, 3), {})

    def test_a_file_with_a_definition_of_its_own_stays_whole(self):
        # list_one_outcome.v: definitions and lemmas before the theorems, and a part cut from it would lose them; a definition
        # between two theorems is lost the same way
        f = self.dir / "list_one_outcome.v"
        f.write_text(HEAD + "Definition two := 2.\nLemma l : True. Proof. exact I. Qed.\n\n" + "".join(theorem(f"t{i}") for i in range(8)))
        self.assertEqual(RR.cut(f, 3), {})
        g = self.dir / "between.v"
        g.write_text(HEAD + "".join(theorem(f"t{i}") for i in range(4)) + "Definition three := 3.\n\n" + "".join(theorem(f"u{i}") for i in range(4)))
        self.assertEqual(RR.cut(g, 3), {})

    def test_a_comment_after_the_last_print_goes_with_the_next_theorem_not_with_this_one(self):
        f = self.dir / "c.v"
        f.write_text(HEAD + "".join(f"(* about t{i} *)\n" + theorem(f"t{i}") for i in range(7)))
        parts = RR.cut(f, 3)
        self.assertEqual(sum(t.count("Theorem ") for t in parts.values()), 7)
        for t in parts.values():
            self.assertTrue(t.rstrip().split("\n")[-1].startswith("Print Assumptions"), t)


@unittest.skipUnless(shutil.which("rocq"), "no rocq on the path")
class Run(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir)
        self.tree = self.dir / "tree"
        self.tree.mkdir()
        self.out = self.dir / "assumptions.txt"

    def run_(self, *args):
        return subprocess.run([sys.executable, str(HERE / "rocq_run.py"), str(self.tree), str(self.out), *args], capture_output=True, text=True)

    def test_every_theorem_is_proved_and_the_answers_stand_in_one_order_under_the_files_name(self):
        (self.tree / "a.v").write_text(many(7))
        (self.tree / "b.v").write_text(many(2))                            # short: whole
        p = self.run_("--jobs", "3")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("2 files, 7 theorems in 3 parts", p.stdout)
        text = self.out.read_text()
        self.assertEqual(text.count("== a.v\n"), 1)                      # one header for the file, its parts under it
        self.assertEqual(text.count("== b.v\n"), 1)
        self.assertEqual(text.count("Closed under the global context"), 9)
        self.assertLess(text.index("== a.v"), text.index("== b.v"))

    def test_the_answers_are_the_same_on_one_core_and_on_three(self):
        (self.tree / "a.v").write_text(many(7))
        self.assertEqual(self.run_("--jobs", "1").returncode, 0)
        one = self.out.read_text()
        shutil.rmtree(self.tree)
        self.tree.mkdir()
        (self.tree / "a.v").write_text(many(7))
        self.assertEqual(self.run_("--jobs", "3").returncode, 0)
        self.assertEqual(self.out.read_text(), one)

    def test_a_file_that_requires_another_waits_for_it(self):
        (self.tree / "base.v").write_text("Theorem base_t : True.\nProof. exact I. Qed.\nPrint Assumptions base_t.\n")
        (self.tree / "top.v").write_text("Require Import base.\nTheorem top_t : True.\nProof. exact base_t. Qed.\nPrint Assumptions top_t.\n")
        p = self.run_("--jobs", "4")
        self.assertEqual(p.returncode, 0, p.stderr)

    def test_a_theorem_rocq_refuses_ends_the_run(self):
        (self.tree / "a.v").write_text(many(7, bad=4))
        p = self.run_("--jobs", "3")
        self.assertEqual(p.returncode, 1)
        self.assertIn("Rocq refused", p.stderr)
        self.assertRegex(p.stderr, r"a__00\d\.v")                         # the part named, and Rocq's own words after it
        self.assertFalse(self.out.exists())                               # no answers are written for a run that failed

    def test_a_refused_whole_file_ends_the_run_too(self):
        (self.tree / "runner_form.v").write_text(many(2, bad=1))
        p = self.run_()
        self.assertEqual(p.returncode, 1)
        self.assertIn("Rocq refused runner_form.v", p.stderr)


if __name__ == "__main__":
    unittest.main()
