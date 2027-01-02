#!/usr/bin/env python3
"""Tests for tools/spec/tree.py and carry.py (unit `spec-first: the tree's type, the check and the interpreter are Hydra
modules, printed to Rocq and to TypeScript`, step 2): the module has one variant for each constructor of
tools/grammar/GraceTyped.gf and no more, holds no recursive type (Hydra's Rocq coder prints a recursive type of a
namespace outside hydra.* with names Rocq does not read, so the grammar's lists are GF's own), and the carry loses and adds
nothing on every tree of List.

    python3 tools/spec/test_tree.py
"""
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "tools" / "grammar"))
import tree as T  # noqa: E402
import carry as C  # noqa: E402
import grammar  # noqa: E402
import typed  # noqa: E402

LIST = ROOT / "library" / "atoms" / "list.idd"


def gf_found() -> bool:
    gf, _ = grammar.gf_bin()
    return bool(shutil.which(gf)) or Path(gf).exists()


def refs(t) -> set[str]:
    """The names of the types a Hydra type mentions."""
    if isinstance(t, dict):
        out = {t["variable"]} if "variable" in t else set()
        for v in t.values():
            out |= refs(v)
        return out
    if isinstance(t, list):
        return set().union(*[refs(x) for x in t]) if t else set()
    return set()


class Module(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ab = T.Abstract()
        cls.mod = T.module(cls.ab)
        cls.defs = {d["type"]["name"]: d["type"]["body"]["body"]["annotated"]["body"] for d in cls.mod["definitions"]}

    def test_one_variant_for_each_constructor_and_no_more(self):
        seen = [v["name"] for b in self.defs.values() if "union" in b for v in b["union"]]
        self.assertEqual(sorted(seen), sorted(self.ab.funs))
        self.assertEqual(len(seen), len(set(seen)))

    def test_a_category_with_constructors_is_one_union_and_one_with_none_a_string(self):
        for cat in self.ab.cats:
            name = f"{T.MODULE}.{cat}"
            if self.ab.has_constructors(cat):
                self.assertIn("union", self.defs[name], cat)
            else:
                self.assertNotIn(name, self.defs, cat)
        for c in ("Act", "Rec", "Fld", "Inp", "Rfs", "Pay", "Actor", "Bnd", "Mem", "Wd"):
            self.assertFalse(self.ab.has_constructors(c), c)

    def test_a_variant_holds_its_explicit_arguments(self):
        run = {v["name"]: v["type"] for v in self.defs[f"{T.MODULE}.Run"]["union"]}
        eff = {v["name"]: v["type"] for v in self.defs[f"{T.MODULE}.Eff"]["union"]}
        self.assertEqual(eff["ENoWrite"], "unit")                                      # none: the implicit mode and action are no argument
        self.assertEqual(eff["ERefuse"], {"literal": "string"})                        # one argument: its own type
        self.assertEqual(run["RDo"], {"variable": f"{T.MODULE}.RDoArgs"})              # three, an action, a condition or none, an effect
        fields = [f["name"] for f in self.defs[f"{T.MODULE}.RDoArgs"]["record"]]
        self.assertEqual(fields, ["a", "cnd", "eff"])                                  # the implicit mode is no argument
        self.assertEqual(self.defs[f"{T.MODULE}.Mode"]["union"][0]["type"], "unit")

    def test_no_type_is_recursive(self):
        deps = {n: {r for r in refs(b) if r in self.defs} for n, b in self.defs.items()}
        state: dict[str, int] = {}

        def visit(n, path):
            self.assertNotEqual(state.get(n), 1, f"a type that holds itself: {' > '.join(path + [n])}")
            if state.get(n) == 2:
                return
            state[n] = 1
            for m in deps[n]:
                visit(m, path + [n])
            state[n] = 2
        for n in deps:
            visit(n, [])

    def test_the_abstract_grammar_lists_are_gfs_own(self):
        for cat in ("Snake", "Arm", "Nm", "Conj", "Disj", "FaE", "FaaE", "FlE", "FldE", "Sw"):
            self.assertIn(cat, self.ab.lists, cat)
        self.assertEqual(self.ab.lists["FldE"], 2)

    def test_the_arms_no_run_gives_a_meaning_are_the_grammars_own(self):
        """The interpreter's list of the arms it does not run (NEW_ARMS) is the grammar's arms but the three it runs: a new arm of the
        grammar has a clause in every match on an arm, or this test says which one is missing (the matches have no `_`)."""
        sys.path.insert(0, str(HERE))
        import interpreter
        runs = {"ArmMem", "ArmFld", "ArmCall"}
        self.assertEqual({c for c, _ in interpreter.NEW_ARMS}, set(self.ab.constructors("Arm")) - runs)
        for c, a in interpreter.NEW_ARMS:
            args = self.ab.funs[c][0]
            self.assertEqual(a, f"{c}Args" if len(args) > 1 else None, c)

    def test_the_operators_comparisons_and_values_no_run_gives_a_meaning_are_the_grammars_own(self):
        """The interpreter's lists of what it does not run (NEW_OPS, NEW_CMPS, NEW_VALS) are the grammar's operators, comparisons and values but the ones it
        runs: a new one of the grammar has a clause in every match on it, or this test says which list is missing it (the matches have no `_`)."""
        sys.path.insert(0, str(HERE))
        import interpreter
        self.assertEqual(set(interpreter.NEW_OPS), set(self.ab.constructors("Op")) - {"OEq", "ONeq", "OExc", "ONexc"})
        self.assertEqual({c for c, _ in interpreter.NEW_CMPS}, set(self.ab.constructors("Cmp")) - {"CmpOf"})
        self.assertEqual({c for c, _ in interpreter.NEW_VALS}, set(self.ab.constructors("Val")) - {"VRef", "VStored", "VBlank", "VBound"})
        # each of the three is one constructor of its own, whose argument is the kind of what no run gives a meaning yet: the proofs look at that constructor and never inside the kind
        self.assertEqual(interpreter.NEW_CMPS, [("CLat", "UCmp")])
        self.assertEqual(interpreter.NEW_VALS, [("VLat", "UVal")])
        self.assertEqual(set(self.ab.constructors("UCmp")), {"UMal", "UNmal", "UIn", "UNin", "UAny"})
        self.assertEqual(set(self.ab.constructors("UVal")), {"UMember", "UNorm", "UNow", "UNamed", "UWord", "USupplied", "UOfRole", "UOfRoleTerm"})
        # a condition no run gives a meaning yet is of the kind UCnd, and only a rule of the fifth kind (PLat, by LCnd or LBoth) holds one: no Cond holds a UCnd or a UPrt
        self.assertEqual({a for c in self.ab.constructors("Lat") for a in [c]} & {"LCnd", "LBoth"}, {"LCnd", "LBoth"})
        # an effect a rule bars (`ONLY IF`, LOnly) is of the fifth kind too, whatever Bar and Cnn it is made of
        self.assertEqual(set(self.ab.constructors("Lat")), {"LCnd", "LBoth", "LEff", "LOnly"})
        self.assertIn("BMayCarry", self.ab.constructors("Chk"))       # a check the interpreter does not run: the check refuses it (form-without-a-meaning)

    def test_the_tools_name_no_constructor(self):
        for f in ("tree.py", "carry.py"):
            src = (HERE / f).read_text(encoding="utf-8")
            code = "\n".join(re.sub(r'""".*?"""', "", src, flags=re.S).splitlines())
            for c in ("RDo", "ERefuse", "CExists", "CAnd", "PRun", "EntryOp", "SigOf", "ArmCall"):
                self.assertNotIn(c, code, f"{f} names {c}: a table of names")


def conforms(term, typ, defs) -> bool:
    """Whether a carried term is of a Hydra type of the module."""
    if isinstance(typ, dict) and "list" in typ:
        return "list" in term and all(conforms(x, typ["list"], defs) for x in term["list"])
    if typ == {"literal": "string"}:
        return "literal" in term and isinstance(term["literal"].get("string"), str)
    if isinstance(typ, dict) and "variable" in typ:
        body = defs[typ["variable"]]
        if "union" in body:
            f = term["inject"]["field"]
            v = next((v for v in body["union"] if v["name"] == f["name"]), None)
            return term["inject"]["typeName"] == typ["variable"] and v is not None and conforms(f["term"], v["type"], defs)
        fields = body["record"]
        got = term["record"]["fields"]
        return term["record"]["typeName"] == typ["variable"] and [g["name"] for g in got] == [f["name"] for f in fields] \
            and all(conforms(g["term"], f["type"], defs) for g, f in zip(got, fields))
    return typ == "unit" and term == "unit"


@unittest.skipUnless(gf_found(), "gf not found")
class Carry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="spec-tree-")
        cls.rep = typed.typed(LIST, Path(cls.tmp))
        cls.defs = {d["type"]["name"]: d["type"]["body"]["body"]["annotated"]["body"] for d in T.module()["definitions"]}
        rules = [p["tree"] for r in cls.rep["rows"] for p in r["parts"] if "tree" in p]
        entries = {r["entry"]: r["tree"] for r in cls.rep["lines"]["rows"] if "tree" in r and r["entry"] is not None}
        lines = [r["tree"] for r in cls.rep["lines"]["rows"] if "tree" in r and r["entry"] is None]
        cls.rules, cls.entries, cls.lines = rules, list(entries.values()), lines

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_every_tree_of_list_is_carried_and_nothing_is_lost_or_added(self):
        every = self.rules + self.entries + self.lines
        self.assertGreater(len(every), 50)
        for tx in every:
            t = typed.read_tree(tx)
            self.assertEqual(C.shape(t), C.term_shape(C.carry(t, {})), tx[:80])

    def test_a_carried_tree_is_a_term_of_the_modules_type(self):
        for tx in self.rules:
            term = C.carry(typed.read_tree(tx), {})
            self.assertTrue(conforms(term, {"variable": f"{T.MODULE}.Rule"}, self.defs), tx[:80])
        for tx in self.entries:
            self.assertTrue(conforms(C.carry(typed.read_tree(tx), {}), {"variable": f"{T.MODULE}.Entry"}, self.defs), tx[:80])
        for tx in self.lines:
            self.assertTrue(conforms(C.carry(typed.read_tree(tx), {}), {"variable": f"{T.MODULE}.Line"}, self.defs), tx[:80])

    def test_a_leaf_is_the_name_of_the_pages_own_constant(self):
        t = typed.read_tree("PChk (BIdentify actor_1 rec_1 fld_1_1)")
        term = C.carry(t, {})
        fields = term["inject"]["field"]["term"]["inject"]["field"]["term"]["record"]["fields"]
        self.assertEqual([f["term"]["literal"]["string"] for f in fields], ["actor_1", "rec_1", "fld_1_1"])

    def test_a_name_that_is_no_constructor_stops_the_carry(self):
        with self.assertRaises(ValueError):
            C.carry(typed.read_tree("PRun (RInvented act_x)"), {})
        with self.assertRaises(ValueError):                      # the grammar gives ENoWrite no argument
            C.carry(typed.read_tree("ENoWrite act_x"), {})


if __name__ == "__main__":
    unittest.main()
