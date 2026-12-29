#!/usr/bin/env python3
"""Tests for tools/grace/rocq_atoms.py, the driver that lowers, prints and states every atom: read on Task as its proof
folder was printed (built_page.page("task", proof=True), demos/todo/task/proof), so no Hydra is needed. The lowering's
row and its first stop, the actions the printed service module holds, the generator run as rocq_statements.py runs it
(its five modules the proof folder's, byte for byte) and its rules counted per form, the proof folder compared, and the
totals, the table and the refusals on rows made up here. With GRACE_HYDRA and GRACE_HYDRA_RUN set (the clone and the
run folder of tools/grace/hydra-run.sh) it also runs the whole driver on Task, which prints with Hydra's coder.

    python3 tools/grace/test_rocq_atoms.py
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import built_page  # noqa: E402
import rocq_atoms as RA  # noqa: E402
import rocq_statements as RS  # noqa: E402

PROOF = HERE.parents[1] / "demos" / "todo" / "task" / "proof"
PAGE = built_page.page("task", proof=True)


class Task(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="test-rocq-atoms-"))
        cls.pre = RS.pretest_of(PAGE)
        cls.low = RA.lowering(PAGE, cls.tmp / "json")
        cls.st = RA.stating(PAGE, cls.pre, PROOF / "printed", cls.tmp / "statements")

    def test_lowering_names_its_first_stop(self):
        low = self.low
        self.assertIn("Add", low["lowered_actions"])
        self.assertEqual(low["stops"], [])   # Read Active lowers since Operation 94 resolves (it stopped there at f5db55e4)
        self.assertEqual(low["lowered"], "yes")
        self.assertIn("Read Active", low["lowered_actions"])
        self.assertEqual(low["actions"], low["lowered_actions"])
        self.assertTrue((self.tmp / "json" / "grace" / "task_service.json").is_file())

    def test_printed_actions_are_the_service_module_functions(self):
        got = RA.printed_actions(PROOF / "printed", "task", self.low["actions"])
        self.assertEqual(got, self.low["lowered_actions"])
        self.assertEqual(RA.printed_actions(self.tmp / "none", "task", self.low["actions"]), [])
        # a name Rocq reserves is printed with a trailing underscore (Favorite's List)
        fav = HERE.parents[1] / "demos" / "todo" / "favorite" / "proof" / "printed"
        self.assertEqual(RA.printed_actions(fav, "favorite", ["Mark", "List", "Gone"]), ["Mark", "List"])

    def test_stating_is_the_generator_alone(self):
        for f in ("task_statements", "task_effect_statements", "task_answer_statements", "task_frame_statements",
                  "task_invariant_statements"):
            self.assertEqual((self.tmp / "statements" / f"{f}.v").read_bytes(), (PROOF / f"{f}.v").read_bytes(), f)
        st = self.st
        self.assertEqual(set(st["by_form"]), {"refusal", "effect", "answer", "frame", "invariant"})
        self.assertEqual(st["tried"], sum(v["tried"] for v in st["by_form"].values()))
        self.assertEqual(st["stated"], sum(v["stated"] for v in st["by_form"].values()))
        for v in st["by_form"].values():
            self.assertLessEqual(v["stated"], v["tried"])
        # a rule is stated or names why not: every rule tried and not stated has an unstated line
        self.assertGreaterEqual(len({RA.re.sub(r"(?: \([^)]*\)| \[[^\]]*\])+$", "", u["label"]) for u in st["unstated"]}),
                                st["tried"] - st["stated"])
        out = json.loads(subprocess.run([sys.executable, "-W", "ignore", str(HERE / "rocq_statements.py"), str(PAGE),
                                         str(PROOF / "printed"), "--json"], capture_output=True, text=True,
                                        check=True).stdout)
        self.assertEqual(st["statements"], sum(len(out[k]) for k in ("stated", "effects", "answers", "frames", "kept")))
        self.assertEqual(st["other_forms"], len(out["others"]))

    def test_against_the_proof_folder(self):
        p = RA.against_proof("task", PROOF / "printed")
        self.assertTrue(p["same"], p)
        self.assertEqual(p["files_differing"], [])
        self.assertIsNone(RA.against_proof("cart", PROOF / "printed"))   # no proof folder


class Lowered(unittest.TestCase):
    """A function a page stops lowering is a red (unit `tooling: [Reassign] and [List Destroyed] lower again, and a function
    a page stops lowering is a red`): two page changes each stopped a printed function of an atom the to-do app uses, and
    no test said so. The app is built from its pins, so nothing a person uses was wrong; the next build of either atom
    would have come out without the function. For each atom with a proof folder's printed modules, every function its printed
    service module defines is one lower_actions.py lowers from the live page, and every action of the live page lowers: the
    folder alone cannot say what it never held (Assignment's [Reassign For Task], which a review round's cure of Operation
    62 stopped at f1db54fc). No Hydra and no Rocq: the lowering alone."""

    @staticmethod
    def lost(printed: Path) -> str:
        """What of the atom's printed service module, or of the live page's actions, the live page does not lower, with the
        tool's own stop, or ''."""
        atom = printed.parent.parent.name
        mod = atom.replace("-", "_")
        page, svc = HERE.parents[1] / "library" / "atoms" / f"{atom}.idd", printed / "grace" / f"{mod}_service.v"
        if not (page.is_file() and svc.is_file()):
            return ""
        # the coder escapes a name Rocq reserves with a trailing underscore (Favorite's `list_` is `list`)
        had = {d.removesuffix("_") for d in re.findall(r"^Definition (\w+) ", svc.read_text(encoding="utf-8"), re.M)}
        with tempfile.TemporaryDirectory(prefix="test-rocq-atoms-low-") as td:
            low = RA.lowering(page, Path(td))
            out = Path(td) / "grace" / f"{mod}_service.json"
            got = {d["term"]["name"].rsplit(".", 1)[1] for d in json.loads(out.read_text(encoding="utf-8"))["definitions"]} \
                if out.is_file() else set()
        if not had - got and low["lowered"] == "yes":
            return ""
        return f"{atom}: {'the printed ' + ', '.join(sorted(had - got)) + ' no longer lowers' if had - got else 'an action does not lower'}: " + (
            "; ".join(f"stopped {s['action']} at {s['label']}: {s['why']}" for s in low["stops"]) or low["lowered"])

    def test_every_printed_function_and_every_action_is_lowered_from_the_live_page(self):
        folders = sorted((HERE.parents[1] / "demos" / "todo").glob("*/proof/printed"))
        with ThreadPoolExecutor(max_workers=4) as pool:
            red = [r for r in pool.map(self.lost, folders) if r]
        self.assertEqual(red, [], "\n" + "\n".join(red))


    def test_a_carry_rule_naming_neither_record_stops_the_action_with_its_words(self):
        # the append hands over the record the call addresses, which on [Reassign] is the old one: Operation 73 names it
        # (`the old assignment as the call leaves the old assignment`) and [Reassign] lowers; a rule that names neither
        # the old nor the new, of an action that makes a new record beside it, stops at its rule, with the words
        root = HERE.parents[1]
        live = root / "library" / "atoms" / "assignment.idd"
        (root / "build").mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=root / "build", prefix="test-rocq-atoms-") as td:
            low = RA.lowering(live, Path(td) / "live")
            bare = Path(td) / "assignment.idd"   # a page of its own: the grammar reads a page inside the tree
            bare.write_text(live.read_text(encoding="utf-8").replace(
                "the old assignment as the call leaves the old assignment", "the assignment as the call leaves the assignment"),
                encoding="utf-8")
            low2 = RA.lowering(bare, Path(td) / "bare")
        self.assertIn("Reassign", low["lowered_actions"])
        self.assertNotIn("Reassign", [s["action"] for s in low["stops"]])
        stop = next(s for s in low2["stops"] if s["action"] == "Reassign")
        self.assertEqual(stop["label"], "Operation 73")
        self.assertIn("the assignment as the call leaves the assignment", stop["why"])
        self.assertNotIn("Reassign", low2["lowered_actions"])


class Rows(unittest.TestCase):
    ROWS = [
        {"atom": "a", "lowered": "yes", "printed": "yes", "actions": ["X", "Y"], "printed_actions": ["X", "Y"],
         "stops": [], "tried": 4, "stated": 4, "statements": 6, "unstated": [], "whole": True},
        {"atom": "b", "lowered": "stopped Y at Operation 2: resolve stopped: 'the b id'", "printed": "yes",
         "actions": ["X", "Y"], "printed_actions": ["X"], "stops": [{"action": "Y", "label": "Operation 2",
                                                                       "why": "resolve stopped: 'the b id'"}],
         "tried": 3, "stated": 2, "statements": 2, "unstated": [{"label": "Operation 5", "why": "no form for `z`"}],
         "whole": False},
        {"atom": "c", "lowered": "lower_types.py: KeyError: 'q'", "printed": "not run: not lowered", "actions": ["Z"],
         "printed_actions": [], "stops": [], "tried": None, "stated": None, "stating": "not run: not printed",
         "whole": False},
        {"atom": "d", "lowered": "stopped Z at Operation 1: resolve stopped: 'the d id'", "printed": "yes",
         "actions": ["Z"], "printed_actions": [], "stops": [{"action": "Z", "label": "Operation 1",
                                                              "why": "resolve stopped: 'the d id'"}],
         "tried": None, "stated": None, "stating": "not run: no action printed",
         "whole": False},
    ]

    def test_totals(self):
        t = RA.totals(self.ROWS)
        self.assertEqual(t, {"atoms": 4, "whole": 1, "lowered": 1, "printed": 3, "actions": 6, "actions_printed": 3,
                             "rules_tried": 7, "rules_stated": 6, "statements": 8, "atoms_stated": 2})

    def test_refusals_count_atoms_with_the_page_names_left_out(self):
        refs = dict(RA.refusals(self.ROWS))
        self.assertEqual(refs["resolve stopped: '…'"], ["b", "d"])   # two atoms' stops, one refusal
        self.assertEqual(refs["lower_types.py: KeyError: '…'"], ["c"])
        self.assertEqual(refs["no form for '…'"], ["b"])
        self.assertNotIn("not run: not printed", refs)
        self.assertNotIn("not run: no action printed", refs)
        self.assertEqual(RA.refusals(self.ROWS)[0][0], "resolve stopped: '…'")   # most atoms first

    def test_table(self):
        text = RA.table(self.ROWS, RA.totals(self.ROWS))
        self.assertIn("| b | stopped Y at Operation 2: resolve stopped: 'the b id' | yes | 1 of 2 | 2 of 3 |", text)
        self.assertIn("| c | lower_types.py: KeyError: 'q' | not run: not lowered | 0 of 1 | not run: not printed |", text)
        self.assertIn("Atoms whole from page to stated claims: 1 of 4", text)
        self.assertIn("Actions printed: 3 of 6.", text)


@unittest.skipUnless(os.environ.get("GRACE_HYDRA") and os.environ.get("GRACE_HYDRA_RUN"),
                     "GRACE_HYDRA and GRACE_HYDRA_RUN name no Hydra clone and run folder")
class WithHydra(unittest.TestCase):
    def test_task_printed_as_its_proof_folder(self):
        work = Path(tempfile.mkdtemp(prefix="test-rocq-atoms-run-"))
        p = subprocess.run([sys.executable, str(HERE / "rocq_atoms.py"), os.environ["GRACE_HYDRA"],
                            os.environ["GRACE_HYDRA_RUN"], "--work", str(work), "--json", "task"],
                           capture_output=True, text=True, check=True)
        row = json.loads(p.stdout)["atoms"][0]
        self.assertEqual(row["printed"], "yes")
        if not row["proof_folder"]["page_changed"]:
            self.assertTrue(row["proof_folder"]["same"], row["proof_folder"])


if __name__ == "__main__":
    unittest.main()
