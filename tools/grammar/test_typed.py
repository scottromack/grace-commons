#!/usr/bin/env python3
"""Tests for tools/grammar/typed.py: the typed grammar over List (the council's step-1.md items 1 to 7).
The line and rule tests run when `gf` is found; each builds List's lexicon once."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grammar  # noqa: E402
import typed  # noqa: E402

ROOT = HERE.parents[1]
LIST = ROOT / "library" / "atoms" / "list.idd"


def gf_found() -> bool:
    gf, _ = grammar.gf_bin()
    return bool(shutil.which(gf)) or Path(gf).exists()


class NoGf(unittest.TestCase):
    """What needs no gf."""

    def test_signature_identifier_breaks_at_underscore(self):
        self.assertEqual(typed.decl_tokens("rename_list(list_id, name)"),
                         ["rename", "_", "list", "(", "list", "_", "id", ",", "name", ")"])

    def test_a_citation_is_cut_at_the_end(self):
        parts, cite = typed.prepare("An auditor MUST find EVERY list carrying list id, name AND author (State 1).")
        self.assertEqual(cite, "State 1")
        self.assertEqual(parts[0][1], "An auditor MUST find EVERY list carrying list id, name AND author.")

    def test_a_rule_of_two_actions_is_two_rules(self):
        parts, _ = typed.prepare("IF the list id EQUALS blank THEN [Rename List] and [Delete List] MUST answer invalid-id.")
        self.assertEqual([who for who, _ in parts], ["[Rename List]", "[Delete List]"])
        self.assertEqual(parts[1][1], "IF the list id EQUALS blank THEN [Delete List] MUST answer invalid-id.")

    def test_the_abstract_names_no_spec(self):
        src = (HERE / "GraceTyped.gf").read_text(encoding="utf-8")
        # a constant of a typed category is the lexicon's: the abstract holds no `x : Act ;`, `y : Rec ;` and the like
        for line in src.splitlines():
            code = line.split("--")[0].strip()
            self.assertNotRegex(code, r"^\w+ : (Act|Rec|Actor|Bnd)\b ?;$")
            self.assertNotRegex(code, r"^\w+ : (Fld|Inp|Rfs|Pay) \w+ ?;$")


@unittest.skipUnless(gf_found(), "gf not found")
class OverList(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="typed-test-")
        cls.rep = typed.typed(LIST, Path(cls.tmp))
        cls.pgf = Path(cls.tmp) / "GraceTypedLex.pgf"

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def say(self, *sentences):
        return typed.parse_sentences(self.pgf, list(sentences))

    def refused(self, sentence):
        got = self.say(sentence)[sentence]
        self.assertEqual(got["trees"], [], f"parsed: {got['trees']}")
        self.assertTrue(got["error"], "no reason was given")
        return got["error"]

    # --- the lines (item 2)
    def test_every_declaration_line_has_one_tree_and_prints_back(self):
        ln = self.rep["lines"]
        self.assertEqual((ln["one tree"], ln["print back"], ln["count"]), (ln["count"], ln["count"], ln["count"]))
        self.assertGreater(ln["count"], 70)

    def test_the_forms_are_all_seen(self):
        forms = {r["form"] for r in self.rep_rows()}
        for f in ("heading", "Kind", "Field of", "Member of", "Role", "Projection", "sig call", "sig answers",
                  "sig refuses", "Term need key", "Term offer key", "Term actors", "Term records", "Term record verbs",
                  "Term value sets", "Term bounds", "Term cited"):
            self.assertIn(f, forms)

    def rep_rows(self):
        text = LIST.read_text(encoding="utf-8")
        return typed.decl_lines(text)

    def rep_rows_report(self):
        return self.rep["lines"]["rows"]

    def test_the_order_of_refusals_is_the_refuses_lines_tree(self):
        self.assertEqual(self.rep["lexicon"]["refusal order"]["make_list"],
                         ["invalid-request", "invalid-name", "invalid-author", "storage-failure"])
        self.assertEqual(self.rep["refusal rules out of order"], [])

    def test_cited_names_come_from_shared_vocabulary(self):
        self.assertEqual(sorted(self.rep["lexicon"]["cited"]), ["actor id", "list id"])

    # --- the rules (items 3, 5, 8, 9)
    def test_every_rule_of_the_thirty_has_one_typed_tree(self):
        r = self.rep["rules"]
        self.assertEqual(r["of"], 30)
        self.assertEqual(r["failed"], [])
        self.assertEqual(r["typed"], 30)

    def test_operation_10_on_the_page_says_existence_as_operation_11_does(self):
        # the page words it `a list EXISTS for the list id` (unit `spec-first: Operation 10 of List says existence as
        # Operation 11 does, once the tools read it`), and no rule of the page says it with a verb of carrying
        text = LIST.read_text(encoding="utf-8")
        self.assertIn("Operation 10: IF a list EXISTS for the list id THEN [Read List]", text)
        self.assertNotIn("IF a list carries the list id", text)

    def test_operation_10_worded_as_operation_11_is_has_one_tree(self):
        s = "IF a list EXISTS for the list id THEN [Read List] MUST answer the list's name AND author."
        got = self.say(s)[s]
        self.assertEqual(len(got["trees"]), 1)
        self.assertIn("RAnswerIf act_read_list", got["trees"][0])
        self.assertIn("CExists", got["trees"][0])

    def test_every_tree_prints_back_to_its_sentence(self):
        for r in self.rep["rows"]:
            for p in r["parts"]:
                if p["verdict"] == "one tree":
                    self.assertTrue(p["prints back"], r["label"])

    def test_the_four_places_and_the_fifth_list(self):
        pl = self.rep["places"]
        self.assertEqual([len(v) for v in pl.values()], [15, 3, 2, 10])
        self.assertEqual(self.rep["left to others"][-1], "Composition note 1")
        self.assertEqual(len(self.rep["left to others"]), 10)
        placed = {x for v in pl.values() for x in v}
        every = {r["label"] for r in self.rep["rows"]}
        self.assertEqual(every - placed - set(self.rep["left to others"]), set())

    def test_the_place_is_the_root_constructor(self):
        for r in self.rep["rows"]:
            for p in r["parts"]:
                if p["verdict"] == "one tree":
                    self.assertIn(p["place"], typed.PLACES)

    def test_a_rule_of_two_actions_gives_two_typed_rules(self):
        two = {t["label"]: t["parts"] for t in self.rep["two rules"]}
        self.assertEqual(two["Operation 1"], ["[Rename List]", "[Delete List]"])
        self.assertEqual(two["Operation 2"], ["[Make List]", "[Rename List]"])

    def test_the_two_ways_to_say_an_input_are_counted(self):
        said = self.rep["input said"]
        self.assertEqual(said["the call carries"], ["List 4", "Operation 7"])
        self.assertEqual(said["bare"], ["Operation 1", "Operation 2", "Operation 3", "Operation 5", "Operation 9",
                                         "Operation 10", "Operation 11"])

    def test_a_citation_is_in_the_report_and_not_in_the_tree(self):
        self.assertEqual(self.rep["cut citations"]["Check 1.1"], "State 1")
        self.assertEqual(self.rep["cut citations"]["Check 1.2"], "Identity 4, Invariant 1.1, Invariant 1.2")

    # --- what must not parse (item 7), each saying why
    def test_a_field_of_a_field_has_no_form(self):
        # `Fld r` is a field of a record, and a field is no record: after "the list's name" only a word of the
        # sentence's own follows, so "'s author" has nothing to take it
        err = self.refused("IF the list's name's author EQUALS blank THEN [Rename List] MUST answer invalid-name.")
        self.assertIn('"\'s"', err)

    def test_a_list_carries_the_list_id_has_no_form(self):
        # existence is said one way, "a list EXISTS for the list id": no verb of carrying has a place in a condition
        err = self.refused("IF a list carries the list id THEN [Read List] MUST answer none.")
        self.assertIn('"carries"', err)

    def test_a_stored_name_said_without_its_owner_beside_the_input_has_no_form(self):
        # a rule that says the input with the call carrying it says every input so (Mode), so a bare "the name"
        # beside "the name the call carries" is an input said the other way, and it is no stored name
        self.refused("IF the name the call carries DOES NOT EQUAL the name THEN [Rename List] MUST replace "
                     "the list's name with the name the call carries.")
        # and a stored name with no `the list's` is no word of any form
        err = self.refused("IF the name the call carries DOES NOT EQUAL name THEN [Rename List] MUST replace "
                           "the list's name with the name the call carries.")
        self.assertIn('"name"', err)

    def test_a_name_no_line_declares_has_no_constant(self):
        err = self.refused("IF the title EQUALS blank THEN [Rename List] MUST answer invalid-name.")
        self.assertIn('"title"', err)

    def test_every_opens_no_rule_of_one_call(self):
        err = self.refused("EVERY list MUST answer ok.")
        self.assertIn('"answer"', err)
        self.refused("IF EVERY list EXISTS for the list id THEN [Read List] MUST answer none.")

    def test_an_answer_with_a_payload_the_signature_does_not_give_has_no_type(self):
        # `none` is a payload of [Read List], and [Rename List] answers ok
        err = self.refused("[Rename List] MUST answer none.")
        self.assertIn("Pay act_rename_list", err)
        self.refused("[Read List] MUST answer ok.")

    def test_and_and_or_in_one_condition_have_no_form(self):
        err = self.refused("IF the name EQUALS blank AND the name EXCEEDS the string cap OR the author EQUALS blank "
                           "THEN [Make List] MUST answer invalid-name.")
        self.assertIn('"OR"', err)

    def test_an_input_of_another_action_has_no_type(self):
        err = self.refused("IF the name EQUALS blank THEN [Delete List] MUST answer invalid-name.")
        self.assertIn("act_delete_list", err)

    def test_a_refusal_off_the_refuses_line_has_no_type(self):
        self.refused("IF the name EQUALS blank THEN [Make List] MUST answer invalid-id.")

    def test_a_rule_of_two_actions_is_not_one_sentence(self):
        err = self.refused("IF the list id EQUALS blank THEN [Rename List] and [Delete List] MUST answer invalid-id.")
        self.assertIn('"and"', err)

    def test_sentences_that_parse_have_one_tree(self):
        got = self.say("IF the name EQUALS blank OR the name EXCEEDS the string cap THEN [Make List] MUST answer invalid-name.",
                       "IF the name EQUALS the list's name THEN [Rename List] MUST NOT write.")
        for s, v in got.items():
            self.assertEqual(len(v["trees"]), 1, s)

    # --- the order of refusals is the refuses line's, and a page that stands otherwise is named
    def test_refusal_rules_in_another_order_are_named(self):
        text = LIST.read_text(encoding="utf-8").split("\n")
        i2 = next(i for i, ln in enumerate(text) if ln.startswith("Operation 2:"))
        i3 = next(i for i, ln in enumerate(text) if ln.startswith("Operation 3:"))
        text[i2], text[i3] = text[i3], text[i2]
        with tempfile.TemporaryDirectory(prefix="typed-order-") as d:
            page = Path(d) / "list.idd"
            page.write_text("\n".join(text), encoding="utf-8")
            rep = typed.typed(page, Path(d) / "build")
        self.assertEqual([o["action"] for o in rep["refusal rules out of order"]], ["make_list"])

    def build(self, text, label):
        with tempfile.TemporaryDirectory(prefix=f"typed-{label}-") as d:
            page = Path(d) / "list.idd"
            page.write_text(text, encoding="utf-8")
            return typed.typed(page, Path(d) / "build")

    # --- an entry and a signature are trees (step 1a): no word is lowercased or joined to tie a marker to its signature
    def test_an_actions_marker_is_its_headings_and_the_place_ties_it_to_its_signature(self):
        # the heading is the marker and the signature is the first fence under it: rename the heading and the action is
        # [Remove List] with the same signature, so a rule that names [Delete List] has no tree and no problem is found
        # by comparing words
        rep = self.build(LIST.read_text(encoding="utf-8").replace("### Delete List", "### Remove List"), "head")
        self.assertEqual(rep["lexicon"]["problems"], [])
        self.assertEqual(rep["lines"]["one tree"], rep["lines"]["count"])
        gone = {f["label"] for f in rep["rules"]["failed"]}
        self.assertTrue({"Operation 8", "Operation 9"} <= gone, gone)

    def test_an_entry_is_one_tree(self):
        rows = {r["line"]: r for r in self.rep_rows_report()}
        member = next(r for r in rows.values() if r["text"] == "#### Invalid Id")
        kind = next(r for r in rows.values() if r["text"] == "Projection: invalid-id")
        self.assertEqual(member["tree"], kind["tree"])      # one tree for the heading and the lines under it
        self.assertEqual(member["entry"], kind["entry"])

    def test_a_signature_is_one_tree_with_or_without_a_refuses_line(self):
        trees = {r["text"]: r["tree"] for r in self.rep_rows_report() if r["form"] == "sig call"}
        self.assertIn("SigOf", trees["make_list(name, author)"])
        self.assertIn("SigNoRefuses", trees["read_list(list_id)"])

    def test_an_answer_arm_no_entry_declares_has_no_tree(self):
        rep = self.build(LIST.read_text(encoding="utf-8").replace("answers found(name, author) | none",
                                                                  "answers found(name, author) | nothing"), "arm")
        bad = [r for r in rep["lines"]["failed"] if "nothing" in r["text"] or r["text"] == "### Read List"]
        self.assertTrue(bad, rep["lines"]["failed"])
        self.assertIn("Operation 10", {f["label"] for f in rep["rules"]["failed"]})

    def test_an_answer_arm_two_entries_declare_has_no_tree(self):
        text = LIST.read_text(encoding="utf-8").replace("  answers list id\n", "  answers name\n")
        text = text.replace("#### Unknown List\n", "#### Name\n\nKind:       Member\nMember of:  the action answer\n"
                            "Role:       Outcome\nProjection: name\n\n#### Unknown List\n")
        rep = self.build(text, "twice")
        made = [r for r in rep["lines"]["failed"] if r["text"] in ("### Make List", "make_list(name, author)")]
        self.assertTrue(made and all(r["trees"] == 2 for r in made), rep["lines"]["failed"])

    def test_what_typed_py_decided_is_empty(self):
        self.assertEqual(self.rep["decided"], [])


if __name__ == "__main__":
    unittest.main()
