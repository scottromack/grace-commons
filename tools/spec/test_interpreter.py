#!/usr/bin/env python3
"""Tests of the interpreter and the check (unit `spec-first: the tree's type, the check and the interpreter are Hydra modules, printed to
Rocq and to TypeScript`, steps 3 to 7; unit `spec-first: what no build can keep is refused by the check, and each refusal answers in its place`).

    python3 tools/spec/test_interpreter.py

What needs no Hydra runs always: the modules hold no partial operation, no `hydra_fix`, no axiom of Hydra's Rocq library
(equality.equal and ordering.* are axioms there) and no table of names; the planted specs are each List's term with one rule changed.
With GRACE_HYDRA (a stock clone at 0.18.2) and GRACE_HYDRA_RUN (the run folder tools/grace/hydra-run.sh makes) set, the TypeScript print runs
beside today's printed List and on every planted spec, and the Rocq print compiles with no axiom and computes the check as TypeScript does.
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import harness  # noqa: E402
import interpreter as I  # noqa: E402
import planted  # noqa: E402
import spec_check as K  # noqa: E402
import spec_term  # noqa: E402

HYDRA, RUN = os.environ.get("GRACE_HYDRA"), os.environ.get("GRACE_HYDRA_RUN")
LIST = ROOT / "library" / "atoms" / "list.idd"
# the library's operations both Hydra targets define the same way, which is all the modules may call
ALLOWED = {"lists.at", "lists.bind", "lists.concat2", "lists.filter", "lists.find", "lists.foldl", "lists.head", "lists.length", "lists.map",
           "lists.zipWith", "logic.and", "logic.ifElse", "logic.not", "logic.or", "math.abs", "math.add", "math.div", "math.sub", "math.range",
           "optionals.givens", "optionals.isGiven", "optionals.isNone", "optionals.match", "strings.concat", "strings.concat2", "strings.length",
           "strings.toList", "literals.printInt32"}


def walk(x):
    if isinstance(x, dict):
        yield x
        for k, v in x.items():
            if k != "annotation":            # a description is prose, not a term
                yield from walk(v)
    elif isinstance(x, list):
        for v in x:
            yield from walk(v)


def variables(m: dict) -> set[str]:
    return {d["variable"] for d in walk(m) if isinstance(d.get("variable"), str)}


def literals(m: dict) -> set[str]:
    return {d["literal"]["string"] for d in walk(m) if isinstance(d.get("literal"), dict) and isinstance(d["literal"].get("string"), str)}


class Modules(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mods = {"interp": I.module(), "check": K.module()}

    def test_the_modules_call_only_what_both_targets_define_alike(self):
        for n, m in self.mods.items():
            used = {v[len("hydra.core.lib."):] for v in variables(m) if v.startswith("hydra.core.lib.")}
            self.assertEqual(used - ALLOWED, set(), n)

    def test_no_axiom_of_hydras_rocq_library_is_asked_for(self):
        for n, m in self.mods.items():
            for v in variables(m):
                self.assertFalse(v.startswith(("hydra.core.lib.equality", "hydra.core.lib.ordering")), f"{n}: {v}")
                self.assertNotIn("fix", v.split(".")[-1].lower().replace("prefix", ""), f"{n}: {v}")

    def test_no_function_calls_itself(self):
        """The terms call one another in no cycle, and none calls itself: Hydra holds them without hydra_fix."""
        for n, m in self.mods.items():
            calls = {d["term"]["name"]: variables(d["term"]["body"]) for d in m["definitions"] if "term" in d}
            for name in calls:
                seen, todo = set(), [name]
                while todo:
                    for v in calls.get(todo.pop(), ()):
                        if v in calls and v not in seen:
                            seen.add(v)
                            todo.append(v)
                self.assertNotIn(name, seen, f"{n}: {name} calls itself")

    def test_no_partial_operation(self):
        """Nothing divides but to ask whether a number is zero, and nothing indexes but by lists.at (given or none)."""
        for n, m in self.mods.items():
            for d in walk(m):
                if isinstance(d.get("variable"), str) and d["variable"] in ("hydra.core.lib.math.mod", "hydra.core.lib.lists.last", "hydra.core.lib.lists.tail"):
                    self.fail(f"{n}: {d['variable']}")

    def test_the_modules_name_no_page_word_and_no_table_of_names(self):
        """The strings in the terms are the places a declaration is counted by, the contract's own words and the check's own: no word of List."""
        allowed_prefix = ("act_", "inp_", "prm_", "rfs_", "pay_", "rec_", "fld_", "mem_", "bnd_", "_", "E ", "in:", "st:", "bnd:", "eq ", "exc ", ".", " ")
        words = {"", "ok", "mem_ok", "now", "pre", "is", "located", "any", "lat", "blank", "in", "st", "bnd", "mem", "?", "E", "eq", "exc", "invalid-request", "storage-failure", "answer", "refuse", "give", "replace", "takeout", "nowrite", "giveval", "act_", "term-records-untied", "kind-parameter", "member-projection-several", "field-no-projection"}
        points = {"answer-missing", "answer-not-total", "answer-twice", "answer-uncovered", "answer-atoms-over-cap", "two-writes-one-field", "nowrite-over-effect", "read-unguarded",
                  "refusal-no-rule", "no-key-input", "not-canonical", "takeout-and-replace", "replace-not-text", "no-invalid-request", "carry-broken",
                  "take-from-caller", "identify-twice", "carry-both-ways", "bound-unnamed", "replace-key", "give-and-name", "host-gives-nonkey", "read-uncarried",
                  "input-unrecorded", "answer-of-taken-out", "refusal-off-line", "record-undeclared", "arm-missing", "member-undeclared", "bound-undeclared", "unread-form", "refusal-no-condition", "replace-new-record", "give-held-field", "form-without-a-meaning", "definition-order"}
        for n, m in self.mods.items():
            for s in literals(m):
                if s in words or s in points or s.startswith(allowed_prefix) or s == "":
                    continue
                self.fail(f"{n}: a string `{s}` that is no place, no contract word and no point of the check")
        page = {"make", "rename", "delete", "read", "list", "name", "author", "invalid-id", "invalid-name", "unknown-list", "none", "found"}      # `ok` is no page's: the contract says it (the paragraph on return values)
        for n, m in self.mods.items():
            self.assertEqual(literals(m) & page, set(), n)

    def test_the_contracts_refusals_are_what_the_interpreter_and_the_check_name(self):
        self.assertIn("invalid-request", literals(self.mods["interp"]))
        self.assertIn("storage-failure", literals(self.mods["check"]))

    def test_the_modules_depend_on_the_tree_and_one_another_only(self):
        self.assertEqual([d["module"] for d in self.mods["interp"]["dependencies"]], [I.TR])
        self.assertEqual([d["module"] for d in self.mods["check"]["dependencies"]], [I.TR, I.NS])


class Plants(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.term, cls.left = spec_term.spec_term(LIST)
        cls.plants = planted.plants(cls.term)

    def test_each_plant_is_lists_term_with_one_thing_changed(self):
        """Every plant differs from List in one of the three parts only: the lines (a second bound), the entries (a signature) or the rules."""
        base = planted.rules_of(self.term)
        self.assertGreaterEqual(len(base), 30)
        field = lambda t, i: json.dumps(t["record"]["fields"][i])
        for name, t, expect in self.plants:
            self.assertNotEqual(json.dumps(t), json.dumps(self.term), name)
            differ = [i for i in range(3) if field(t, i) != field(self.term, i)]
            # one part; two where a plant gives an action an input and has one rule name it (the two EXISTS plants), or takes a word off a
            # refuses line and moves the refusals' places in the rules after it
            self.assertEqual(len(differ), 2 if name.startswith(("EXISTS", "an action with an effect rule", "a read that refuses", "one action gives", "the host gives", "an answer reads a field no rule", "an action gives a record no Term", "a rule's condition leans on a name a line defines", "a name two lines define", "a string input of a name EXCEEDS a bound, and", "a name a line lists and a line defines", "a rule says of the list a name", "a record found by an id that is not", "another record found by", "a value given to a field of the new record reads", "two rules give one field of the new record", "a value is given in an action that makes no such record", "a replace of a field every record carries from an input", "the author may be left out or blank", "a default where the author is blank", "the author given the author, which may be left out")) else 1, f"{name}: parts that differ {differ}")
            self.assertTrue(expect, name)

    def test_each_plant_is_refused_for_a_point_of_its_own_unless_it_is_one_the_unit_before_named(self):
        """Each new case of the check is one plant, and the plants of the first unit keep their points."""
        own = [e for _, _, e in self.plants if len(e) == 1 or len({p for p, _a in e}) == 1]
        self.assertGreaterEqual(len(own), 24)

    def test_the_plants_cover_every_point_the_check_can_refuse_here(self):
        got = {p for _, _, e in self.plants for p, _a in e}
        self.assertEqual(got, {"two-writes-one-field", "nowrite-over-effect", "read-unguarded", "answer-twice", "answer-missing", "refusal-no-rule", "not-canonical", "no-key-input",
                               "takeout-and-replace", "replace-not-text", "no-invalid-request", "carry-broken", "take-from-caller", "identify-twice", "carry-both-ways", "bound-unnamed",
                               "replace-key", "give-and-name", "host-gives-nonkey", "read-uncarried", "input-unrecorded", "answer-of-taken-out", "refusal-off-line", "record-undeclared",
                               "arm-missing", "member-undeclared", "bound-undeclared", "unread-form", "refusal-no-condition", "replace-new-record", "give-held-field", "form-without-a-meaning",
                               "answer-uncovered", "answer-atoms-over-cap", "definition-order"})

    def test_the_answers_are_calls_on_specs_that_differ_from_list_in_one_part(self):
        cases = planted.answers(self.term)
        self.assertEqual([c["name"] for c in cases], ["two rules replace two fields of one record", "a refusal answered where it stands on the refuses line",
                                                      "a blank named only beside a second thing", "a blank named only beside a second thing, the second holding",
                                                      "a refusal under an OR with one side on the record", "a call with fewer inputs than its signature",
                                                      "an input left out is blank and one that is no string is not", "an input marked optional", "a rule gives the author the name, whatever the author sent",
                                                      "a rule gives the author the author", "a rule gives the author the author, which is marked optional and whose blank a refusal names",
                                                      "an input marked optional that a refusal names blank", "an input marked optional that the replace of it says is not blank",
                                                      "a field the record lacks is blank", "a field the record has is not blank",
                                                      "a record lacking the field a rule replaces", "an answer that carries a field the record lacks",
                                                      "a rename that answers the list's author", "a rename that answers the author of a list that has none", "a page's bounds are counted by the page",
                                                      "a value given to a field of the new record", "a value given where its condition holds, and the field left out where it fails",
                                                      "a value that is nothing gives no field", "two rules of one field, exclusive, each with its value",
                                                      "a name defined by the line of a name above it", "three answers that cover", "four answers of two atoms that cover", "a conjunction and its denial said as three rules",
                                                      "eight atoms that cover, each rule one more literal",
                                                      "a list read behind no list EXISTS for the id or the id EXCEEDS the cap",
                                                      "a list EXISTS for the id or the id EXCEEDS the cap: the side on the list put aside for a bad id, the other side answering",
                                                      "a list EXISTS for the id and the id EXCEEDS the cap",
                                                      "a record MAY carry a field no rule says every record carries",
                                                      "a refusal says now PRECEDES an instant the call carries", "a refusal says now DOES NOT PRECEDE an instant the call carries",
                                                      "a refusal says the record is a name a line defines by a name above it, and the record has a blank name",
                                                      "a refusal says the record is a name a line defines by a name above it, and the record has a name",
                                                      "a refusal says the record is not a name a line defines by a name above it, and the record has a blank name",
                                                      "a refusal says the record is not a name a line defines by a name above it, and the record has a name",
                                                      "a refusal says a record EXISTS for the list id and is a name a line defines, and the record has a blank name",
                                                      "a refusal says a record EXISTS for the list id and is a name a line defines, and the record has a name",
                                                      "a refusal says a record EXISTS for the list id and is a name a line defines, and no record stands under the id",
                                                      "a refusal says no record EXISTS for the list id and is a name a line defines, and the record has a blank name",
                                                      "a refusal says no record EXISTS for the list id and is a name a line defines, and the record has a name",
                                                      "a refusal says no record EXISTS for the list id and is a name a line defines, and no record stands under the id",
                                                      "a refusal says a string input of a name that lists the id's field EXCEEDS a bound",
                                                      "a refusal says a string input of a name that lists the name's field EXCEEDS a bound",
                                                      "a refusal says a string input of a name that lists the name's field DOES NOT EXCEED a bound",
                                                      "a refusal says a string input of a name that lists a name above it EXCEEDS a bound",
                                                      "a line lists names no line lists, and no rule says its name: no fault",
                                                      "a refusal says a name EQUALS a member of a value set",
                                                      "an entry of Kind: Parameter whose Projection is a word of a signature, and one whose Projection is now"])
        self.assertEqual(sum(len(c["calls"]) for c in cases), 145)

    def test_lists_term_has_the_rules_the_grammar_read(self):
        n = len(planted.rules_of(self.term))
        self.assertEqual(n, 32)
        self.assertEqual(len(self.left), 10)           # the six Non-goals and three Capability requirements and Composition note 1


@unittest.skipUnless(RUN and HYDRA and shutil.which("npx"), "GRACE_HYDRA and GRACE_HYDRA_RUN name no Hydra clone and run folder")
class TypeScriptPrint(unittest.TestCase):
    def test_the_interpreters_print_answers_as_todays_printed_list_over_every_run_two_deep(self):
        out = harness.compare(Path(RUN), 2)
        self.assertEqual(out["differences"], [])
        self.assertGreater(out["compared"], 50000)
        self.assertTrue(all(t["ok"] for t in out["table"]), [t for t in out["table"] if not t["ok"]])
        self.assertEqual(len(out["table"]), 11)

    def test_demos_todo_list_spec_is_what_the_tools_print(self):
        import emit
        self.assertEqual(emit.main([RUN, "--check"]), 0)

    def test_the_checks_print_passes_list_and_refuses_each_plant_for_its_own_reason(self):
        out = harness.checks(Path(RUN))
        self.assertEqual(out["problems"]["List"], [])
        for name, expect in out["expect"].items():
            got = sorted({(p["point"], p["action"]) for p in out["problems"][name]})
            self.assertEqual(got, sorted(map(tuple, expect)), name)

    def test_an_answer_no_rule_covers_names_its_case_and_nine_atoms_are_over_the_cap(self):
        """The cover by cases: each case the answer rules leave is one literal of each atom (the atoms in the order the rules first say them); over eight atoms the
        action is refused under a name of its own and names no case."""
        out = harness.checks(Path(RUN))
        word = lambda l: (" ".join(l["atom"]), l["positive"])
        id_blank, name_blank, id_stored = "eq in inp_2_1 blank", "eq in inp_2_2 blank", "eq in inp_2_1 st rec_1 fld_1_1"
        got = lambda n: sorted(tuple(map(word, p["missing"])) for p in out["problems"][n] if p["point"] == "answer-uncovered")
        self.assertEqual(got("three answers, the third with one literal more: a case is left"),
                         [((id_blank, False), (name_blank, False), (id_stored, False))])
        self.assertEqual(got("four answers of two atoms, one of the four missing"), [((id_blank, False), (name_blank, False))])
        self.assertEqual(got("a conjunction and its denial said as two rules"), sorted([((id_blank, True), (name_blank, False)), ((id_blank, False), (name_blank, True))]))
        nine = out["problems"]["nine atoms in the answers of one action: over the cap"]
        self.assertEqual([(p["point"], p["missing"]) for p in nine], [("answer-atoms-over-cap", [])])
        self.assertEqual(len(nine[0]["at"]), 9)
        for n in ("answers: three answers that cover", "answers: four answers of two atoms that cover", "answers: a conjunction and its denial said as three rules",
                  "answers: eight atoms that cover, each rule one more literal"):
            self.assertEqual(out["problems"][n], [], n)

    def test_a_name_a_term_line_defines_has_its_parts_and_joiner_as_a_rules_condition_says_them(self):
        """The function from a name to its parts (unit `spec-first: a name a Term line defines by a condition is read as that condition`, step 6): each part a comparison of
        a stored field (CmpOf), of now against an instant field, or a named condition of the record (UIs); none for a name no line defines. No run asks it yet."""
        out = harness.checks(Path(RUN))["defs"]

        def summary(p):
            if p["tag"] == "PU":
                return ("is", p["value"]["tag"], p["value"]["value"]["nmv"])
            c = p["value"]["value"]
            return ("cmp", c["val"]["tag"] + (":" + c["val"]["value"]["tag"] if c["val"]["tag"] == "VLat" else ""), c["op"]["tag"], c["val2"]["tag"] + (":" + c["val2"]["value"]["tag"] if c["val2"]["tag"] == "VLat" else ""))
        got = {page: {n: (None if d is None else (d["andJoin"], [summary(p) for p in d["parts"]])) for n, d in names.items()} for page, names in out.items()}
        blank, now = "VBlank", "VLat:UNow"
        self.assertEqual(got["credential"], {
            "nmv_16": (False, [("cmp", "VStored", "OEq", blank), ("cmp", now, "OPre", "VStored")]),                                       # live: expiry instant EQUALS blank OR now PRECEDES its expiry instant
            "nmv_17": (True, [("cmp", "VStored", "ONeq", blank), ("cmp", now, "ONpre", "VStored")]),                                      # lapsed
            "nmv_18": (True, [("cmp", "VStored", "OEq", "VLat:UMember"), ("is", "UIs", "nmv_16")]),                                        # effective-active credential: status EQUALS active AND that is live
            "nmv_19": (True, [("cmp", "VStored", "OEq", "VLat:UMember"), ("is", "UIs", "nmv_17")]),                                        # lapsed credential
            "nmv_0": None})
        self.assertEqual(got["task"], {"nmv_5": (True, [("cmp", "VStored", "ONeq", blank)]),                                              # removed
                                       "nmv_6": (True, [("cmp", "VStored", "OEq", "VLat:UMember"), ("cmp", "VStored", "OEq", blank)]),      # active set
                                       "nmv_0": None})

    def test_a_rule_that_says_a_string_input_of_a_list_exceeds_the_bound_names_an_answer_for_each_input_the_list_covers(self):
        """Credential String 9 (unit `spec-first: [Revoke] of Credential has its meaning, and both theorems are said of it`, step 7): the check on Credential's own tree no longer says
        [Revoke] (the fourth action) leaves an input with no rule naming an answer over its cap; the actions other units give a meaning still do."""
        term, _ = spec_term.spec_term(ROOT / "library" / "atoms" / "credential.idd")
        got = harness.in_run_folder(Path(RUN), "check.ts", {"plants.json": json.dumps({"Credential": term}), "answers.json": "[]", "defs.json": "[]"})["problems"]["Credential"]
        unnamed = sorted(p["action"] for p in got if p["point"] == "bound-unnamed")
        self.assertNotIn("act_4", unnamed)
        self.assertEqual(unnamed, ["act_1", "act_2", "act_3", "act_5"])

    def test_the_interpreters_print_answers_the_calls_on_the_specs_the_check_passes_as_the_page_says(self):
        """Two rules replacing two fields of one record put it once, with both; a refusal is answered at its own place on the refuses line;
        the page's own bounds are counted (the host's are not)."""
        out = harness.checks(Path(RUN))
        self.assertEqual(out["answers"], out["answers expect"])


@unittest.skipUnless(RUN and HYDRA and shutil.which("npx") and shutil.which("coqc"), "GRACE_HYDRA, GRACE_HYDRA_RUN and coqc are not all there")
class RocqPrint(unittest.TestCase):
    def test_the_rocq_print_compiles_closed_and_computes_the_checks_problems_as_typescript_does(self):
        import subprocess
        import tempfile
        with tempfile.TemporaryDirectory(prefix="spec-rocq-test-") as d:
            p = subprocess.run([sys.executable, str(HERE / "rocq_run.py"), HYDRA, RUN, d], capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stdout[-2000:] + p.stderr[-2000:])
            res = json.loads(p.stdout)
            self.assertEqual(res["axioms"], [])
            self.assertEqual(res["assumptions"], ["Closed under the global context"])


if __name__ == "__main__":
    unittest.main()
