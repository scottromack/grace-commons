#!/usr/bin/env python3
"""Tests for tools/grammar/typed.py: the typed grammar over List (the council's step-1.md items 1 to 7).
The line and rule tests run when `gf` is found; each builds List's lexicon once."""
import re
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
        self.assertIn("RDo act_4", got["trees"][0])
        self.assertIn("CIf", got["trees"][0])
        self.assertIn("EAnswer", got["trees"][0])
        self.assertIn("(PEx ", got["trees"][0])

    def test_every_tree_prints_back_to_its_sentence(self):
        for r in self.rep["rows"]:
            for p in r["parts"]:
                if p["verdict"] == "one tree":
                    self.assertTrue(p["prints back"], r["label"])

    def test_the_four_places_and_the_fifth_list(self):
        pl = self.rep["places"]
        self.assertEqual([len(v) for v in pl.values()], [15, 3, 2, 10, 0])     # the fifth kind (a rule no run gives a meaning yet): List says none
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
        # existence is said one way, "a list EXISTS for the list id": "a list carries the list id" is no part a run reads, and it is read as a part no run has a meaning for yet (PU of UCarries), in a rule that is a PRun
        sentence = "IF a list carries the list id THEN [Read List] MUST answer none."
        got = self.say(sentence)[sentence]
        self.assertEqual(len(got["trees"]), 1)
        self.assertTrue(got["trees"][0].startswith("PRun (RDo act_4 ") and "(PU " in got["trees"][0] and "(UCarries " in got["trees"][0], got["trees"][0])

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
        self.assertIn("act_2", err)
        self.assertIn("act_4", err)
        self.refused("[Read List] MUST answer ok.")

    def test_and_and_or_in_one_condition_have_no_form(self):
        err = self.refused("IF the name EQUALS blank AND the name EXCEEDS the string cap OR the author EQUALS blank "
                           "THEN [Make List] MUST answer invalid-name.")
        self.assertIn('"OR"', err)

    def test_an_input_of_another_action_has_no_type(self):
        err = self.refused("IF the name EQUALS blank THEN [Delete List] MUST answer invalid-name.")
        self.assertIn("act_3", err)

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
        text = LIST.read_text(encoding="utf-8").replace("  answers list_id\n", "  answers name\n")
        text = text.replace("#### Unknown List\n", "#### Name\n\nKind:       Member\nMember of:  the action answer\n"
                            "Role:       Outcome\nProjection: name\n\n#### Unknown List\n")
        rep = self.build(text, "twice")
        made = [r for r in rep["lines"]["failed"] if r["text"] in ("### Make List", "make_list(name, author)")]
        self.assertTrue(made and all(r["trees"] == 2 for r in made), rep["lines"]["failed"])

    def test_what_typed_py_decided_is_empty(self):
        self.assertEqual(self.rep["decided"], [])


def others(text: str) -> str:
    """A copy of a page in other words: its `name` is a `label` and its `author` is a `first marked instant` (three
    words, said with underscores in a signature and a projection). No word of the page stands in the tool, so the
    forms below read it as they read the page."""
    out = []
    for ln in text.split("\n"):
        ln = ln.replace("invalid-author", "invalid-first-marked-instant").replace("invalid-name", "invalid-label")
        sig = re.match(r"^[a-z_]+\(|^Projection:|^\s+answers [a-z_]+\s*$", ln)
        ln = re.sub(r"(?<![A-Za-z-])author(?![A-Za-z-])", "first_marked_instant" if sig else "first marked instant", ln)
        ln = re.sub(r"(?<![A-Za-z-])Author(?![A-Za-z-])", "First Marked Instant", ln)
        ln = re.sub(r"(?<![A-Za-z-])name(?![A-Za-z-])", "label", ln)
        ln = re.sub(r"(?<![A-Za-z-])Name(?![A-Za-z-])", "Label", ln)
        out.append(ln)
    return "\n".join(out).replace("MUST NOT label", "MUST NOT name").replace("whose names differ", "whose labels differ")


@unittest.skipUnless(gf_found(), "gf not found")
class Forms(unittest.TestCase):
    """The forms of a declaration line the pages have (the unit `the typed grammar reads the declaration lines the
    atoms have`, step 3 and 4): each line of a form reads to one tree that prints back, an older spelling reads to the
    same tree and is counted apart, and a copy of the page in other words reads as the page does."""

    @classmethod
    def setUpClass(cls):
        cls.list_text = LIST.read_text(encoding="utf-8")
        cls.list_rep = cls.build(cls.list_text, "list")

    @staticmethod
    def build(text, label):
        with tempfile.TemporaryDirectory(prefix=f"typed-form-{label}-") as d:
            page = Path(d) / "page.idd"
            page.write_text(text, encoding="utf-8")
            return typed.typed(page, Path(d) / "build")

    def whole(self, rep):
        ln = rep["lines"]
        self.assertEqual(ln["failed"], [])
        self.assertEqual((ln["one tree"], ln["print back"]), (ln["count"], ln["count"]))

    def entry_tree(self, rep, text):
        return next(r["tree"] for r in rep["lines"]["rows"] if r["text"] == text and "tree" in r)

    # --- a name of any number of words, and a projection with an underscore
    def test_a_field_of_three_words_and_its_projection_read_and_its_rules_are_typed(self):
        rep = self.build(others(self.list_text), "others")
        self.whole(rep)
        self.assertEqual((rep["rules"]["typed"], rep["rules"]["of"]), (30, 30), rep["rules"]["failed"])
        proj = self.entry_tree(rep, "Projection: first_marked_instant")
        self.assertIn("EProjSn", proj)
        self.assertNotIn("EProj ", proj)

    def test_a_projection_of_one_word_stays_one_form(self):
        tree = self.entry_tree(self.list_rep, "Projection: name")
        self.assertIn("EProj ", tree)
        self.assertNotIn("EProjSn", tree)

    def test_a_record_and_a_field_of_several_words_are_written_in_brackets(self):
        # gift-card and punch-card stopped the tool (`gf -make failed`): a record of two words, said owned with a field
        for atom in ("gift-card", "punch-card"):
            rep = typed.typed(ROOT / "library" / "atoms" / f"{atom}.idd", None)
            ln = rep["lines"]
            self.assertGreater(ln["one tree"], 60, atom)
            self.assertEqual(ln["one tree"], ln["print back"], atom)
            self.assertGreater(rep["rules"]["typed"], 0, atom)

    # --- ok
    def test_ok_is_an_arm_with_no_entry_behind_it(self):
        self.assertNotIn("#### Ok\n", self.list_text)                       # the page declares no `ok`: the contract says it
        self.assertIn("mem_ok", self.entry_tree(self.list_rep, "### Rename List"))
        self.assertEqual((self.list_rep["rules"]["typed"], self.list_rep["rules"]["of"]), (30, 30), self.list_rep["rules"]["failed"])

    def test_an_ok_entry_the_page_still_has_is_not_a_second_one(self):
        withok = self.list_text.replace("#### Unknown List\n", "#### Ok\n\nKind:       Member\nMember of:  the action answer\n"
                                        "Role:       Outcome\nProjection: ok\n\n#### Unknown List\n", 1)
        self.assertNotEqual(withok, self.list_text)
        rep = self.build(withok, "ok")
        self.whole(rep)
        self.assertEqual((rep["rules"]["typed"], rep["rules"]["of"]), (30, 30), rep["rules"]["failed"])
        self.assertNotIn("mem_ok", self.entry_tree(rep, "### Rename List"))      # the page's own entry, not a second

    def test_an_ok_entry_that_stands_gives_no_second_tree(self):
        rows = [r for r in self.list_rep["lines"]["rows"] if r["text"] in ("answers ok", "### Rename List")]
        self.assertTrue(rows)
        self.assertTrue(all(r["trees"] == 1 for r in rows))

    def test_ok_in_other_words_reads_alike(self):
        gone = others(self.list_text).replace("#### Ok\n\nKind:       Member\nMember of:  the action answer\n"
                                              "Role:       Outcome\nProjection: ok\n\n", "")
        rep = self.build(gone, "okothers")
        self.whole(rep)
        self.assertEqual(rep["rules"]["typed"], 30, rep["rules"]["failed"])

    # --- optional, no input, an arm said as an input is
    def test_optional_before_an_input(self):
        rep = self.build(self.list_text.replace("make_list(name, author)", "make_list(name, optional author)"), "opt")
        self.whole(rep)
        self.assertIn("MkSnakeOpt", self.entry_tree(rep, "### Make List"))
        self.assertEqual(rep["rules"]["typed"], 30, rep["rules"]["failed"])
        other = self.build(others(self.list_text).replace("make_list(label, first_marked_instant)",
                                                          "make_list(optional label, optional first_marked_instant)"), "optx")
        self.whole(other)
        self.assertIn("MkSnakeOpt", self.entry_tree(other, "### Make List"))

    def test_a_call_with_no_input(self):
        text = self.list_text.replace("read_list(list_id)", "read_list()")
        rep = self.build(text, "noinput")
        self.whole(rep)
        self.assertIn("SigCall0", self.entry_tree(rep, "### Read List"))

    def test_an_arm_said_as_an_input_is_the_older_spelling_s_tree(self):
        said = self.build(self.list_text.replace("  answers list_id\n", "  answers list id\n"), "armsn")
        self.whole(said)
        self.assertEqual(self.entry_tree(said, "### Make List"), self.entry_tree(self.list_rep, "### Make List"))
        self.assertEqual(self.list_rep["lines"]["older spelling"], 0)      # List's `answers list_id` is the first spelling
        self.assertEqual(said["lines"]["older spelling"], 1)               # `answers list id`, counted apart
        self.assertEqual((said["rules"]["typed"], said["rules"]["of"]), (30, 30), said["rules"]["failed"])

    def test_an_arm_said_as_an_input_in_other_words(self):
        rep = self.build(others(self.list_text).replace("  answers list_id\n", "  answers list_id\n"), "armx")
        self.whole(rep)

    def test_the_fields_of_an_arm_said_as_inputs_are_the_older_spellings_tree(self):
        spaced = others(self.list_text)
        self.assertIn("found(label, first marked instant)", spaced)
        old = self.build(spaced, "callold")
        new = self.build(spaced.replace("found(label, first marked instant)", "found(label, first_marked_instant)"), "callnew")
        self.whole(old)
        self.whole(new)
        self.assertEqual(self.entry_tree(old, "### Read List"), self.entry_tree(new, "### Read List"))
        self.assertEqual(new["lines"]["older spelling"], old["lines"]["older spelling"] - 1)     # the entry counted apart
        self.assertEqual((new["rules"]["typed"], new["rules"]["of"]), (30, 30), new["rules"]["failed"])

    # --- an entry whose Kind line follows a paragraph
    def test_a_paragraph_before_kind_is_passed_over_and_counted(self):
        text = self.list_text.replace("#### Name\n\nKind:", "#### Name\n\nThe text a list is called by, said once, in a paragraph\n"
                                      "of two lines, as many atoms say it.\n\nKind:")
        self.assertNotEqual(text, self.list_text)
        rep = self.build(text, "para")
        self.whole(rep)
        self.assertEqual(rep["lines"]["paragraph ahead of Kind"], 1)
        self.assertEqual(self.list_rep["lines"]["paragraph ahead of Kind"], 0)
        self.assertEqual(self.entry_tree(rep, "#### Name"), self.entry_tree(self.list_rep, "#### Name"))

    def test_a_heading_with_a_paragraph_and_no_kind_is_no_entry(self):
        text = self.list_text.replace("#### Name\n", "#### A note\n\nA paragraph, and no Kind line.\n\n#### Name\n", 1)
        rep = self.build(text, "nokind")
        self.whole(rep)
        self.assertEqual(rep["lines"]["entries"], self.list_rep["lines"]["entries"])

    def test_a_paragraph_before_kind_on_a_copy_in_other_words(self):
        text = others(self.list_text).replace("#### Label\n\nKind:", "#### Label\n\nWords the tool never reads.\n\nKind:")
        rep = self.build(text, "paraothers")
        self.whole(rep)
        self.assertEqual(rep["lines"]["paragraph ahead of Kind"], 1)

    def test_list_is_what_it_was(self):
        ln = self.list_rep["lines"]
        self.assertEqual((ln["count"], ln["one tree"], ln["print back"]), (82, 82, 82))
        self.assertEqual((self.list_rep["rules"]["typed"], self.list_rep["rules"]["of"]), (30, 30))
        self.assertEqual(self.list_rep["decided"], [])


@unittest.skipUnless(gf_found(), "gf not found")
class ManyParts(unittest.TestCase):
    """The lines of several parts (the unit `the typed grammar reads the declaration lines the atoms have`, step 3,
    bullets 4 to 7): value sets, bounds, cited names, the need and offer fields of Bonds' table, and the entry lines
    that join names. Each form reads to one tree that prints back, on List's page with one line changed and on a copy
    of it in other words; a line that cannot be read stops itself and not the page."""

    @classmethod
    def setUpClass(cls):
        cls.list_text = LIST.read_text(encoding="utf-8")

    @staticmethod
    def build(text, label):
        return Forms.build(text, label)

    def swap(self, start, line):
        out, hit = [], 0
        for ln in self.list_text.split("\n"):
            if ln.startswith(start):
                ln, hit = line, hit + 1
            out.append(ln)
        self.assertEqual(hit, 1, start)
        return "\n".join(out)

    def both(self, text, label, rules=30):
        """The page with the change, and the same page in other words: both read whole, and their rules are typed."""
        reps = []
        for t, name in ((text, label), (others(text), label + "-others")):
            rep = self.build(t, name)
            ln = rep["lines"]
            self.assertEqual(ln["failed"], [], name)
            self.assertEqual((ln["one tree"], ln["print back"]), (ln["count"], ln["count"]), name)
            if rules:
                self.assertEqual((rep["rules"]["typed"], rep["rules"]["of"]), (rules, 30), rep["rules"]["failed"])
            reps.append(rep)
        return reps

    def tree(self, rep, start):
        return next(r["tree"] for r in rep["lines"]["rows"] if r["text"].startswith(start) and "tree" in r)

    def test_a_record_line_of_a_name_and_a_gloss_alone_and_the_older_carrying_clause_are_each_one_tree(self):
        old = self.swap("Term records:", "Term records: list \u2014 one name with its author under one list id, carrying list id, name and author.")
        many = self.swap("Term records:", "Term records: list \u2014 one name with its author; memo \u2014 a note under a list.")
        carry = self.swap("Term records:", "Term records: list \u2014 one name with its author; memo \u2014 a note under a list, carrying list id and text.")
        gloss = self.build(self.list_text, "recgloss")
        self.assertTrue(self.tree(gloss, "Term records:").startswith("LRecordsGloss "), self.tree(gloss, "Term records:"))
        self.assertTrue(self.tree(self.build(old, "reccarry"), "Term records:").startswith("LRecords "))
        self.assertTrue(self.tree(self.build(many, "recmany"), "Term records:").startswith("LRecordsMany "))
        self.assertIn("RcCarry", self.tree(self.build(carry, "reccarry2"), "Term records:"))
        # the carrying clause is no part of a gloss: a record the gloss names is read the one way
        for rep in (gloss, self.build(old, "reccarry")):
            self.assertEqual([r for r in rep["lines"]["rows"] if r["text"].startswith("Term records:") and r["trees"] != 1], [])

    def test_a_second_record_with_no_type_entry_is_named_in_the_lexicon(self):
        many = self.swap("Term records:", "Term records: list \u2014 one name with its author; memo \u2014 a note under a list.")
        rep = self.build(many, "recmany2")
        self.assertTrue(any("memo" in x for x in rep["lexicon"]["problems"]), rep["lexicon"]["problems"])
        self.assertEqual(rep["lines"]["failed"], [])

    def test_several_value_sets_with_a_mark_or_a_dash_and_a_period_or_a_semicolon(self):
        line = ("Term value sets: action rejection = invalid-request | invalid-id | invalid-name | invalid-author | unknown-list | "
                "storage-failure. status = pending | a closed one | done; the Read List answer \u2014 found | none. "
                "kind and mark are declared above and cited here (GRACE-lang Closed vocabulary 15).")
        for rep in self.both(self.swap("Term value sets:", line), "sets"):
            tree = self.tree(rep, "Term value sets:")
            self.assertTrue(tree.startswith("LSetsN "), tree)
            self.assertIn("QpDot", tree)
            self.assertIn("QpSemi", tree)
            self.assertIn("MbMany", tree)                       # a member of several words
            self.assertIn("PwOf", tree)                         # a part that lists nothing, read as words

    def test_two_value_sets_and_words_first_and_words_alone(self):
        for line, head in (("Term value sets: state = open | shut. other state = free | taken.", "LSets2 "),
                           ("Term value sets: the sets are declared above (Closed vocabulary 15); state = open | shut.", "LSetsW2 "),
                           ("Term value sets: empty.", "LSetsW1 ")):
            for rep in self.both(self.swap("Term value sets:", line), "sets2"):
                self.assertTrue(self.tree(rep, "Term value sets:").startswith(head), line)

    def test_a_value_set_with_a_dash_is_the_older_spelling_of_the_marks_tree_counted_apart(self):
        dash = self.swap("Term value sets:", "Term value sets: action rejection \u2014 invalid-id | invalid-name.")
        mark = self.swap("Term value sets:", "Term value sets: action rejection = invalid-id | invalid-name.")
        a, b = self.both(mark, "mark")[0], self.both(dash, "dash")[0]
        self.assertEqual(self.tree(a, "Term value sets:"), self.tree(b, "Term value sets:"))
        self.assertEqual(b["lines"]["older spelling"], a["lines"]["older spelling"] + 1)      # the dash is counted apart

    def test_the_one_set_of_list_keeps_its_form(self):
        rep = typed.typed(LIST, None)
        self.assertTrue(self.tree(rep, "Term value sets:").startswith("LValueSets "))
        old = self.swap("Term value sets:", "Term value sets: action rejection \u2014 invalid-id | invalid-name; the set is what the refuses lines carry.")
        self.assertTrue(self.tree(self.both(old, "setnote")[0], "Term value sets:").startswith("LValueSetsNote "))

    def test_several_bounds_with_a_bracket_or_none(self):
        line = ("Term bounds: string cap (the bound on a list id's length, 1,024 where a deployment declares none); "
                "date range (from 0001-01-01; to 00:00:00); default validity, length bound; the clock allowance.")
        for rep in self.both(self.swap("Term bounds:", line), "bounds"):
            tree = self.tree(rep, "Term bounds:")
            self.assertTrue(tree.startswith("LBoundsN "), tree)
            self.assertIn("BdBare", tree)
            self.assertIn("BdNote", tree)
            self.assertIn("BqComma", tree)
            self.assertIn("BqSemi", tree)

    def test_one_bound_with_no_bracket_and_empty(self):
        for line in ("Term bounds: string cap.", "Term bounds: empty."):
            for rep in self.both(self.swap("Term bounds:", line), "bound1", rules=30):
                self.assertTrue(self.tree(rep, "Term bounds:").startswith("LBounds1 "))

    def test_the_one_bound_of_list_keeps_its_form(self):
        self.assertTrue(self.tree(typed.typed(LIST, None), "Term bounds:").startswith("LBounds1 "))

    def test_cited_names_of_several_owners_and_a_citation_and_none(self):
        line = ("Term cited: list id, actor id: Shared vocabulary. acquire, try_acquire, time left: Bonds. "
                "`execution-contract.md` Logic confinement \u2014 the seam and the transition.")
        for rep in self.both(self.swap("Term cited:", line), "cited"):
            tree = self.tree(rep, "Term cited:")
            self.assertTrue(tree.startswith("LCitedMany "), tree)
            self.assertIn("NcSn", tree)
            self.assertIn("CiWords", tree)
        # the names a second owner has are not looked for in Shared vocabulary, and a name it has is still found
        rep = self.both(self.swap("Term cited:", "Term cited: none."), "none")[0]
        self.assertTrue(self.tree(rep, "Term cited:").startswith("LCitedW1 "))
        self.assertEqual(rep["lexicon"]["cited"], {})

    def test_every_field_of_the_bonds_table_has_a_form_of_its_kind(self):
        lines = [
            "Term need lock: key lock key; holder lock holder; span duration; calls acquire, release; arms expires_at, none; writes closing record.",
            "Term offer lock: key opaque; holder opaque; span duration; calls acquire, release; arms acquire: expires_at, none / release: released, not-held.",
            "Term need journal: records list events; calls append, read; arms event_id, events; keep duration; tamper sealed; stream invocation journal.",
            "Term offer journal: calls append; arms append: event_id, invalid-stream; keep duration; tamper opaque; order sequence number.",
            "Term need permission: subject actor id; scope opaque; calls permitted; arms permitted, denied.",
            "Term need follow-up: runs Grant; takes actor id, action scope.",
            "Term offer follow-up: after Verify; answering verified; carries actor id, credential id.",
            "Term need outcome: case no answer; calls action, read; places beside the control, top of the main region; row no answer row.",
            "Term offer outcome: case no answer; calls action; places beside the control; controls check again.",
            "Term need seal: calls Seal, Reaches; arms reach place, none; reach sequence number; stream invocation journal.",
            "Term need key: key item; pairs lists; on end Delete Lists.",
        ]
        text = self.list_text.rstrip("\n") + "\n\n" + "\n".join(lines) + "\n"
        for rep in self.both(text, "fields"):
            self.assertEqual(sum(1 for r in rep["lines"]["rows"] if r["form"].startswith(("Term need", "Term offer")) and r.get("trees") == 1),
                             len(lines) + 2)
        tree = self.tree(self.both(text, "fields2")[0], "Term need lock: key lock key; holder")
        for c in ("ClTyped FtHolder", "ClTyped FtSpan", "ClList FlWrites", "ClArms"):
            self.assertIn(c, tree)

    def test_a_field_the_table_does_not_name_stops_its_line_and_not_the_page(self):
        text = self.list_text.rstrip("\n") + "\n\nTerm need journal: records list events; colour red.\n"
        rep = self.build(text, "nofield")
        self.assertEqual([r["text"] for r in rep["lines"]["failed"]], ["Term need journal: records list events; colour red."])
        self.assertEqual((rep["rules"]["typed"], rep["rules"]["of"]), (30, 30), rep["rules"]["failed"])

    def test_a_record_line_with_a_clause_no_form_has_stops_itself(self):
        line = ("Term records: list \u2014 one name with its author under one list id, carrying list id, name and, where supplied or set, author.")
        rep = self.build(self.swap("Term records:", line), "clause")
        self.assertIn(line, [r["text"] for r in rep["lines"]["failed"]])        # the line has no tree, and is named
        self.assertEqual(rep["lines"]["failed"][0]["error"] is not None, True)
        rows = {r["form"]: r for r in rep["lines"]["rows"] if r["form"].startswith("Term") and r["form"] != "Term records"}
        self.assertTrue(all(r.get("trees") == 1 for r in rows.values()))       # the lines beside it are read

    def test_entry_lines_that_join_names_and_a_pinned_wire(self):
        entries = ("\n#### Place\n\nKind: Parameter\nParameter of: Make List\n"
                   "\n#### Both\n\nKind: Parameter\nParameter of: Make List and Read List\n"
                   "\n#### Several\n\nKind: Parameter\nParameter of: Make List, Rename List and Delete List\n"
                   "\n#### Two Sets\n\nKind: Member\nMember of: the action rejection and the Read List answer\nProjection: two-sets\nWire: pinned\n")
        for rep in self.both(self.list_text.rstrip("\n") + "\n" + entries, "joined"):
            rows = {r["text"]: r for r in rep["lines"]["rows"]}
            self.assertIn("EParamOf ", rows["Parameter of: Make List"]["tree"])
            self.assertIn("EParamOfMany (BaseNj", rows["Parameter of: Make List and Read List"]["tree"])
            self.assertIn("EParamOfMany (ConsNj", rows["Parameter of: Make List, Rename List and Delete List"]["tree"])
            self.assertIn("EMemberOfMany", rows["Member of: the action rejection and the Read List answer"]["tree"])
            self.assertIn("EWirePinned", rows["Wire: pinned"]["tree"])

    def test_actors_with_several_other_names(self):
        line = "Term actors: the atom; the host; the deployment (also: a deployment); a composing pattern (also: a pattern, a writer, a third); the database; an auditor; the business caller."
        rep = self.both(self.swap("Term actors:", line), "actors")[0]
        self.assertIn("ActrAlsoMany", self.tree(rep, "Term actors:"))


@unittest.skipUnless(gf_found(), "gf not found")
class Plants(unittest.TestCase):
    """What the grammar still refuses once the forms are learnt (the unit `the typed grammar reads the declaration
    lines the atoms have`, step 6): each a copy of List's page with one change, or a sentence beside it, that has no
    tree and says why; and no line and no rule has two trees."""

    @classmethod
    def setUpClass(cls):
        cls.list_text = LIST.read_text(encoding="utf-8")
        cls.keep = tempfile.mkdtemp(prefix="typed-plants-")
        cls.rep = typed.typed(LIST, Path(cls.keep))
        cls.pgf = Path(cls.keep) / "GraceTypedLex.pgf"

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.keep, ignore_errors=True)

    def refused(self, sentence, pgf=None):
        got = typed.parse_sentences(pgf or self.pgf, [sentence])[sentence]
        self.assertEqual(got["trees"], [], f"parsed: {got['trees']}")
        self.assertTrue(got["error"], "no reason was given")
        return got["error"]

    def built(self, text, sentences=()):
        """The report of a page, and what the grammar says of some sentences beside it."""
        with tempfile.TemporaryDirectory(prefix="typed-plant-") as d:
            page = Path(d) / "page.idd"
            page.write_text(text, encoding="utf-8")
            rep = typed.typed(page, Path(d) / "build")
            return rep, (typed.parse_sentences(Path(d) / "build" / "GraceTypedLex.pgf", list(sentences)) if sentences else {})

    def after(self, start, new):
        """List's page with the line that begins `start` followed by one more line."""
        out, hit = [], 0
        for ln in self.list_text.split("\n"):
            out.append(ln)
            if ln.startswith(start):
                out += ["", new]
                hit += 1
        self.assertEqual(hit, 1, start)
        return "\n".join(out)

    # 1. an input another action takes
    def test_an_input_of_another_action_is_a_type_error_naming_both(self):
        err = self.refused("IF the name EQUALS blank THEN [Delete List] MUST answer invalid-name.")
        self.assertIn("Cnd Bare act_3", err)
        self.assertIn("Cnd Bare act_1", err)

    # 2. a refusal off the action's refuses line
    def test_a_refusal_of_another_action_is_a_type_error_naming_both(self):
        err = self.refused("IF the name EQUALS blank THEN [Make List] MUST answer invalid-id.")
        self.assertIn("Eff Bare act_1", err)
        self.assertIn("Eff Bare act_2", err)
        self.refused("IF the name EQUALS blank THEN [Make List] MUST answer no-such-refusal.")

    # 3. an arm no line declares
    def test_an_arm_no_signature_has_is_no_word(self):
        self.assertIn('"nothing"', self.refused("[Read List] MUST answer nothing."))
        self.assertIn('"nothing"', self.refused("IF the name EQUALS blank THEN [Make List] MUST answer nothing."))

    # 4. a field of another record
    def test_a_field_of_another_record_is_a_type_error_both_ways(self):
        text = self.after("Term records:", "Term records: memo \u2014 one text, carrying memo id and text.")
        rep, got = self.built(text, ["IF the list's text EQUALS blank THEN [Rename List] MUST answer invalid-name.",
                                     "IF the memo's name EQUALS blank THEN [Rename List] MUST answer invalid-name.",
                                     "IF the list's name EQUALS blank THEN [Rename List] MUST answer invalid-name.",
                                     "IF the memo's text EQUALS blank THEN [Rename List] MUST answer invalid-name."])
        self.assertEqual(rep["lines"]["failed"], [])
        s = list(got)
        self.assertEqual([len(got[x]["trees"]) for x in s], [0, 0, 1, 1])
        self.assertIn("Fld rec_1", got[s[0]]["error"])
        self.assertIn("Fld rec_2", got[s[0]]["error"])
        self.assertIn("Fld rec_2", got[s[1]]["error"])

    # 5. a name declared twice is named and makes no second constant
    def test_a_name_declared_twice_is_named_and_makes_no_second_constant(self):
        base = self.rep["lexicon"]["constants"]
        self.assertEqual(self.rep["lexicon"]["problems"], [])
        for what, text in (
                ("a field", self.list_text.replace("#### List Id\n", "#### Name\n\nKind:       Field\nField of:   List Record\nProjection: name\n\n#### List Id\n", 1)),
                ("a record", self.after("Term records:", "Term records: list \u2014 one name with its author.")),
                ("a bound", self.list_text.replace("Term cadences:", "Term bounds: string cap.\n\nTerm cadences:", 1)),
                ("an actor", self.list_text.replace("the host; the deployment", "the host; the host; the deployment", 1)),
                ("an action", self.list_text.replace("### Delete List", "### Rename List", 1))):
            rep, _ = self.built(text)
            problems = rep["lexicon"]["problems"]
            self.assertTrue(problems and all("is declared again" in x for x in problems), (what, problems))
            self.assertLessEqual(rep["lexicon"]["constants"], base, what)          # no second constant for the second word
            self.assertEqual(rep["lines"]["failed"], [], what)

    # 6. a clause Bonds' table does not have stops its line, and only that
    def test_a_clause_the_table_does_not_have_stops_the_line_it_is_in(self):
        for start, clause in (("Term need key:", "colour red"), ("Term offer key:", "colour red")):
            line = next(ln for ln in self.list_text.split("\n") if ln.startswith(start))
            text = self.list_text.replace(line, line.rstrip(".") + "; " + clause + ".")
            for t in (text, others(text)):
                rep, _ = self.built(t)
                self.assertEqual([r["form"] for r in rep["lines"]["failed"]], [start.rstrip(":")], start)
                self.assertEqual(rep["lines"]["failed"][0]["error"] is not None, True)
                self.assertEqual((rep["rules"]["typed"], rep["rules"]["of"]), (30, 30), start)

    # no line and no rule has two trees
    def test_no_line_and_no_rule_has_two_trees(self):
        for page in (LIST, ROOT / "library" / "atoms" / "profile.idd", ROOT / "library" / "atoms" / "message-delivery.idd"):
            with tempfile.TemporaryDirectory(prefix="typed-two-") as d:
                rep = typed.typed(page, Path(d))
            self.assertEqual([r["text"] for r in rep["lines"]["rows"] if r["trees"] > 1], [], page.stem)
            self.assertEqual([r["label"] for r in rep["rows"] for p in r["parts"] if p["verdict"] == "ambiguous"], [], page.stem)
            self.assertGreater(rep["lines"]["one tree"], 50, page.stem)


@unittest.skipUnless(gf_found(), "gf not found")
class FieldOfTwo(unittest.TestCase):
    """A field two records carry is one Field entry whose `Field of:` line names both Types, joined by `and`, the first the one it identifies
    (the unit `spec-first: a field two records carry names both of them, and the tools read it`, steps 2 and 6). Each is a copy of List's page
    with a second Type entry beside the list's (the memo's) and the list id's line naming both."""

    MEMO_ENTRY = "#### Memo Record\n\nKind: Type\nProjection: memo\n\n"
    NOTE_ENTRY = "#### Note Record\n\nKind: Type\nProjection: note\n\n"

    @classmethod
    def setUpClass(cls):
        cls.list_text = LIST.read_text(encoding="utf-8")

    def page(self, owners, types=("Memo",), records=("Term records: memo \u2014 one note under one list id.",)):
        text = self.list_text.replace("#### List Id\n\nKind:       Field\nField of:   List Record\n", "#### List Id\n\nKind:       Field\nField of:   " + owners + "\n", 1)
        entries = "".join(self.MEMO_ENTRY if t == "Memo" else self.NOTE_ENTRY for t in types)
        text = text.replace("#### List Id\n", entries + "#### List Id\n", 1)
        out = []
        for ln in text.split("\n"):
            out.append(ln)
            if ln.startswith("Term records:"):
                out += [""] + list(records)
        return "\n".join(out)

    def built(self, text):
        with tempfile.TemporaryDirectory(prefix="typed-two-") as d:
            page = Path(d) / "page.idd"
            page.write_text(text, encoding="utf-8")
            return typed.typed(page, Path(d) / "build")

    def test_a_field_of_two_types_has_one_tree_and_is_a_field_of_the_first(self):
        rep = self.built(self.page("List Record and Memo Record"))
        row = next(r for r in rep["lines"]["rows"] if r["text"].startswith("Field of:") and "Memo Record" in r["text"])
        self.assertEqual(row["trees"], 1)
        self.assertIn("EFieldOf ", row["tree"])        # one name to the grammar, as before: the names are its words divided at `and`
        self.assertEqual(rep["lexicon"]["problems"], [])
        self.assertEqual(rep["lines"]["failed"], [])
        self.assertEqual((rep["rules"]["typed"], rep["rules"]["of"]), (30, 30))

    def test_the_record_with_the_field_among_its_fields_is_each_of_the_two(self):
        # the list id's line names both Types: the memo has the list id among its fields as the list does, and the Identity line that identifies the
        # list by it alone says whose it is, whichever Type the line says first
        for owners in ("List Record and Memo Record", "Memo Record and List Record"):
            rep = self.built(self.page(owners))
            lx = rep["lexicon"]
            self.assertEqual(lx["problems"], [], owners)
            self.assertEqual([(r["field"], r["record"], r["identified by it alone"]) for r in lx["references"]], [("list id", "memo", "list")], owners)
            self.assertEqual(lx["shared"], [], owners)
        rep = self.built(self.page("List Record"))                  # the line names the list alone: the memo has no field
        self.assertEqual(rep["lexicon"]["references"], [])

    def test_a_name_no_type_has_is_a_problem_in_either_place(self):
        for owners, name in (("List Record and Note Record", "Note Record"), ("Note Record and List Record", "Note Record")):
            rep = self.built(self.page(owners))
            self.assertTrue(any(name in p and "no Type entry has that heading" in p for p in rep["lexicon"]["problems"]), (owners, rep["lexicon"]["problems"]))

    def test_the_same_name_twice_is_a_problem(self):
        rep = self.built(self.page("List Record and List Record"))
        self.assertTrue(any("List Record" in p and "twice" in p for p in rep["lexicon"]["problems"]), rep["lexicon"]["problems"])

    SELECTIVE = ROOT / "library" / "atoms" / "selective-disclosure.idd"

    def test_a_projection_that_is_a_path_into_a_field_is_read(self):
        # a sub-field of a structured field (Selective Disclosure's `authority.type`) is a Projection of words joined by a dot
        text = self.list_text.replace("#### Name\n", "#### Author Name\n\nKind:       Field\nField of:   List Record\nProjection: author.name\n\n#### Name\n", 1)
        rep = self.built(text)
        row = next(r for r in rep["lines"]["rows"] if r["text"] == "Projection: author.name")
        self.assertEqual(row["trees"], 1)
        self.assertIn("EProj ", row["tree"])           # one word, as before: the path is the word divided at the dot
        self.assertEqual(rep["lines"]["failed"], [])
        self.assertEqual(rep["lexicon"]["problems"], [])

    def test_selective_disclosure_with_a_type_entry_reads_its_identity_and_state_lines(self):
        # rounds/side/atoms-declared/put-back.txt, 5: with a Type entry written for `disclosure record`, Identity 1 and State 1 had no tree, the
        # two sub-fields' Projection being a path (`authority.type`): one fault, and cured by the form above
        text = self.SELECTIVE.read_text(encoding="utf-8")
        # the page as it stands has its Type entry, `Disclosure` (unit `spec-first: a field's entry names its record, ...`, 4 (f)): the plant is the page, with
        # the two sub-fields tied to that entry too and the record's line cut as the script cuts it
        text = text.replace("Field of:   the authority field", "Field of:   Disclosure")
        text = re.sub(r"^Term records: disclosure record \u2014 .*$", "Term records: disclosure record \u2014 one recorded disclosure.", text, flags=re.M)
        rep = self.built(text)
        self.assertEqual(rep["lexicon"]["problems"], [])
        self.assertEqual([r["label"] for r in rep["rules"]["failed"] if r["label"] in ("Identity 1", "State 1")], [])
        self.assertFalse([r["text"] for r in rep["lines"]["failed"] if r["text"].startswith(("Projection: authority", "#### Authority"))])

    def test_three_names_are_a_problem(self):
        rep = self.built(self.page("List Record and Memo Record and Note Record", types=("Memo", "Note"),
                                   records=("Term records: memo \u2014 one note under one list id.", "Term records: note \u2014 one note under one list id.")))
        self.assertTrue(any("3 Types" in p for p in rep["lexicon"]["problems"]), rep["lexicon"]["problems"])

    def test_names_joined_by_a_comma_have_no_tree_and_are_named(self):
        rep = self.built(self.page("List Record, Memo Record"))
        self.assertIn("Field of:   List Record, Memo Record", [r["text"] for r in rep["lines"]["failed"]])


@unittest.skipUnless(gf_found(), "gf not found")
class IdOfItsRecord(unittest.TestCase):
    """Where two records carry a field of the same words, a name alone is the field of the record that an Identity line
    identifies by it alone and the other holds it as a reference (the unit `spec-first: an id two records carry is read
    as the one it identifies`, step 2 and the three plants of step 3). Each is a copy of List's page with a second record
    beside it that carries `list id`, and what the grammar says of the sentences that say a field with no record named."""

    TAKE = "[Make List] MUST NOT take a list id from the business caller."
    REUSE = "The host MUST NOT reuse a list id."          # no action in it: it is read when a signature of the page has two trees
    REUSE_NAME = "The host MUST NOT reuse a name."
    OWNED = "IF the memo's list id EQUALS blank THEN [Rename List] MUST answer invalid-name."

    @classmethod
    def setUpClass(cls):
        cls.list_text = LIST.read_text(encoding="utf-8")

    def page(self, record, drop=(), extra=(), identity1=None):
        out = []
        for ln in self.list_text.split("\n"):
            if ln.startswith("Identity 1:") and identity1:
                ln = identity1
            if any(ln.startswith(d) for d in drop):
                continue
            out.append(ln)
            if ln.startswith("Term records:"):
                out += ["", record]
            if ln.startswith("Identity 4:"):
                out += list(extra)
        return "\n".join(out)

    def built(self, text, sentences=()):
        with tempfile.TemporaryDirectory(prefix="typed-id-") as d:
            page = Path(d) / "page.idd"
            page.write_text(text, encoding="utf-8")
            rep = typed.typed(page, Path(d) / "build")
            return rep, (typed.parse_sentences(Path(d) / "build" / "GraceTypedLex.pgf", list(sentences)) if sentences else {})

    MEMO = "Term records: memo \u2014 one note under one list id, carrying list id and text."

    def test_the_record_an_identity_line_identifies_by_the_id_alone_owns_it(self):
        rep, got = self.built(self.page(self.MEMO), [self.TAKE, self.OWNED, self.REUSE])
        lx = rep["lexicon"]
        self.assertEqual([(r["field"], r["record"], r["identified by it alone"]) for r in lx["references"]],
                         [("list id", "memo", "list")])
        self.assertEqual((lx["shared"], lx["problems"]), ([], []))
        self.assertEqual(rep["lines"]["failed"], [])
        self.assertEqual([r["text"] for r in rep["lines"]["rows"] if r["trees"] > 1], [])
        self.assertEqual((rep["rules"]["typed"], rep["rules"]["of"]), (30, 30))
        self.assertEqual([len(got[s]["trees"]) for s in got], [1, 1, 1])
        take, owned, reuse = (got[s]["trees"][0] for s in got)
        self.assertIn("BNoTake act_1 rec_1", take)               # the list's, never the memo's
        self.assertIn("HNoReuse actor_2 rec_1", reuse)
        self.assertIn("rec_2", owned)                            # the memo's own `list id`, said with its owner, is still said

    def test_with_no_identity_line_both_trees_stand_and_are_counted(self):
        rep, got = self.built(self.page(self.MEMO, drop=("Identity 1:",)), [self.REUSE])
        lx = rep["lexicon"]
        self.assertEqual(lx["references"], [])
        self.assertEqual([(x["field"], x["records"]) for x in lx["shared"]], [("list id", ["list", "memo"])])
        self.assertEqual(len(got[self.REUSE]["trees"]), 2)
        self.assertTrue([r["text"] for r in rep["lines"]["rows"] if r["trees"] > 1])      # `answers list_id`

    # plant 1: an id that identifies two records alone is a problem, named
    def test_an_id_that_identifies_two_records_alone_is_a_problem_and_decides_for_neither(self):
        rep, got = self.built(self.page(self.MEMO, extra=("Identity 5: The atom MUST identify a memo by the memo's list id.",)),
                              [self.REUSE])
        lx = rep["lexicon"]
        self.assertTrue(any("`list id` identifies 2 records alone" in p and "list" in p and "memo" in p for p in lx["problems"]), lx["problems"])
        self.assertEqual((lx["references"], len(got[self.REUSE]["trees"])), ([], 2))

    # plant 2: a field that is no id keeps its two trees
    def test_a_field_no_line_identifies_by_keeps_its_two_trees(self):
        memo = "Term records: memo \u2014 one note, carrying memo id and name."
        rep, got = self.built(self.page(memo, extra=("Identity 5: The atom MUST identify a memo by the memo's memo id.",)),
                              [self.REUSE_NAME])
        lx = rep["lexicon"]
        self.assertEqual(lx["references"], [])
        self.assertEqual([(x["field"], x["records"]) for x in lx["shared"]], [("name", ["list", "memo"])])
        self.assertEqual(len(got[self.REUSE_NAME]["trees"]), 2)

    # plant 3: a record identified by two fields does not take either of them
    def test_a_record_identified_by_two_fields_takes_neither(self):
        two = ("Identity 5: The atom MUST identify a memo by the memo's list id AND text.",)
        rep, got = self.built(self.page(self.MEMO, extra=two), [self.REUSE])
        self.assertEqual([(r["field"], r["record"]) for r in rep["lexicon"]["references"]], [("list id", "memo")])
        self.assertEqual(len(got[self.REUSE]["trees"]), 1)                      # the list's: the memo did not take it
        rep, got = self.built(self.page(self.MEMO, drop=("Identity 1:",), extra=two), [self.REUSE])
        self.assertEqual(rep["lexicon"]["references"], [])                      # no record is identified by it alone
        self.assertEqual((rep["lexicon"]["problems"], len(got[self.REUSE]["trees"])), ([], 2))

    def test_the_id_said_without_its_owner_is_the_older_spelling_of_the_identity_line(self):
        for line, older in (("Identity 1: The atom MUST identify a list by the list's list id.", False),
                            ("Identity 1: The atom MUST identify a list by the list id.", True)):
            rep, _ = self.built(self.page(self.MEMO, identity1=line))
            row = next(r for r in rep["rows"] if r["label"] == "Identity 1")["parts"][0]
            self.assertEqual((row["verdict"], row["prints back"], row["older spelling"]), ("one tree", True, older), line)
            self.assertEqual([(r["field"], r["record"]) for r in rep["lexicon"]["references"]], [("list id", "memo")], line)

    def test_the_pages_that_carry_two_trees_have_none(self):
        for atom, ref in (("tag", ("tag id", "tagging")), ("quorum", ("quorum id", "vote")), ("cart", ("cart id", "line")),
                          ("product-catalog", ("product id", "variant"))):
            with tempfile.TemporaryDirectory(prefix="typed-id-") as d:
                rep = typed.typed(ROOT / "library" / "atoms" / f"{atom}.idd", Path(d))
            self.assertEqual([r["text"] for r in rep["lines"]["rows"] if r["trees"] > 1], [], atom)
            self.assertEqual([r["label"] for r in rep["rows"] for p in r["parts"] if p["verdict"] == "ambiguous"], [], atom)
            self.assertIn(ref, [(r["field"], r["record"]) for r in rep["lexicon"]["references"]], atom)


class OneEffect(unittest.TestCase):
    """The unit `spec-first: a rule is one condition and one effect, and a check is the rule it cites, List's first`, steps 2 and 4: a rule of one call is an action,
    a condition or none, and one effect; a rule over a history is a statement, said as a rule or found by an auditor, and a check and the rule it cites that say one
    statement are one tree inside the wrapper."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="typed-one-effect-")
        cls.rep = typed.typed(LIST, Path(cls.tmp))
        cls.pgf = Path(cls.tmp) / "GraceTypedLex.pgf"
        cls.trees = {r["label"]: [p["tree"] for p in r["parts"] if "tree" in p] for r in cls.rep["rows"]}

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_a_rule_of_one_call_is_an_action_a_condition_or_none_and_one_effect(self):
        for label, effect, cond in (("List 1", "ESet", "CNone"), ("List 4", "ESet", "CIf"), ("List 6", "ETakeOut", "CNone"), ("Operation 4", "EAnswer", "CNone"),
                                    ("Operation 7", "ENoWrite", "CIf"), ("Operation 12", "ENoWrite", "CNone")):
            (t,) = self.trees[label]
            self.assertTrue(t.startswith("PRun (RDo "), label)
            self.assertIn(f"({effect} ", t, label)
            self.assertIn(f"({cond} ", t, label)

    def test_the_verb_of_a_set_is_a_place_of_its_form(self):
        self.assertIn("ESet {?", self.trees["List 1"][0] + "ESet {?")      # the mode a rule says nowhere is no part of the tree
        self.assertIn(" VGive rec_1 fld_1_1 (SHost ", self.trees["List 1"][0])
        self.assertIn(" VReplace rec_1 fld_1_2 (SVal ", self.trees["List 4"][0])

    def test_a_rule_with_no_condition_and_no_input_has_one_tree(self):
        got = typed.parse_sentences(self.pgf, ["[Delete List] MUST take out the list.", "[Read List] MUST answer none."])
        for s, g in got.items():
            self.assertEqual(len(g["trees"]), 1, s)

    def test_a_refusal_with_no_condition_has_a_tree(self):
        # the check refuses it (spec_check.py's point `refusal-no-condition`); the grammar reads it as any rule of one call
        s = "[Make List] MUST answer invalid-name."
        self.assertEqual(len(typed.parse_sentences(self.pgf, [s])[s]["trees"]), 1)

    def test_the_ten_rules_over_a_history_are_statements_said_as_a_rule_or_found(self):
        want = {"Invariant 1.1": "HRule (SNoTwo ", "Invariant 1.2": "HRule (SStays ", "Invariant 2.1": "HRule (SSame ", "List 5": "HRule (SNoChange ",
                "Check 1.1": "HFind actor_7 (SCarries ", "Check 1.2": "HFind actor_7 (SNoTwo ", "Check 1.3": "HFind actor_7 (SSame ", "Check 1.4": "HFind actor_7 (SKeep ",
                "Check 1.5": "HFind actor_7 (SAfter ", "Check 1.6": "HFind actor_7 (SRepeat "}
        for label, head in want.items():
            self.assertEqual(len(self.trees[label]), 1, label)
            self.assertIn("PHist (" + head, self.trees[label][0], label)
        rows = {r["label"]: r for r in self.rep["rows"]}
        for label in want:
            self.assertTrue(rows[label]["parts"][0]["prints back"], label)

    def test_a_check_and_the_rule_it_cites_that_say_one_statement_are_one_tree(self):
        pairs = {(x["check"], x["cites"]): x for x in self.rep["checks and the rules they cite"]}
        self.assertTrue(pairs[("Check 1.2", "Invariant 1.1")]["one tree"])
        self.assertTrue(pairs[("Check 1.3", "Invariant 2.1")]["one tree"])
        self.assertEqual(sum(1 for x in pairs.values() if x["one tree"]), 2)
        self.assertEqual(len(pairs), 9)
        # where they do not, the two are named
        x = pairs[("Check 1.2", "Invariant 1.2")]
        self.assertFalse(x["one tree"])
        self.assertEqual((x["check says"], x["rule says"]), ("(SNoTwo rec_1 fld_1_1)", "(SStays rec_1 fld_1_1)"))

    def test_a_statement_a_page_says_one_way_has_no_other(self):
        # an auditor finds what the page says an auditor finds, and a rule says what it says as a rule
        for s in ("An auditor MUST find a list id the list id.", "A list id the list id."):
            self.assertEqual(typed.parse_sentences(self.pgf, [s])[s]["trees"], [], s)
        s = "An auditor MUST find no list record in a version that follows a version that deleted the list."
        self.assertEqual(len(typed.parse_sentences(self.pgf, [s])[s]["trees"]), 1)
        s = "A list MUST NOT follow a version that deleted the list."
        self.assertEqual(typed.parse_sentences(self.pgf, [s])[s]["trees"], [])

    def test_a_check_that_says_another_field_than_its_rule_is_named(self):
        text = LIST.read_text(encoding="utf-8").replace(
            "Check 1.3: An auditor MUST find every list's author the same in every version of the list (Invariant 2.1).",
            "Check 1.3: An auditor MUST find every list's name the same in every version of the list (Invariant 2.1).")
        self.assertNotEqual(text, LIST.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory(prefix="typed-one-effect-plant-") as d:
            page = Path(d) / "page.idd"
            page.write_text(text, encoding="utf-8")
            rep = typed.typed(page, Path(d) / "build")
        pairs = {(x["check"], x["cites"]): x for x in rep["checks and the rules they cite"]}
        self.assertFalse(pairs[("Check 1.3", "Invariant 2.1")]["one tree"])
        self.assertEqual(sum(1 for x in pairs.values() if x["one tree"]), 1)


class AnswerForms(unittest.TestCase):
    """The unit `spec-first: what an action answers has one form for each thing`, steps 3 and 8: an answers line says an arm in one of the forms, each has one tree,
    and what is no form has none. Each is a copy of List's page with its four answers lines changed (and a `Term day span:` line, a term the page defines)."""

    ACTIONS = ("make_list(name, author)", "rename_list(list_id, name)", "delete_list(list_id)", "read_list(list_id)")

    @classmethod
    def setUpClass(cls):
        cls.list_text = LIST.read_text(encoding="utf-8")

    def built(self, answers):
        text = self.list_text
        for head, line in zip(self.ACTIONS, answers):
            i = text.index(head + "\n") + len(head) + 1
            j = text.index("\n", i)
            text = text[:i] + "  answers " + line + text[j:]
        text = text.replace("Term string cap:", "Term day span: a day's start and its end in a place.\n\nTerm string cap:", 1)
        with tempfile.TemporaryDirectory(prefix="typed-arms-") as d:
            page = Path(d) / "page.idd"
            page.write_text(text, encoding="utf-8")
            rep = typed.typed(page, Path(d) / "build")
        rows = [r for r in rep["lines"]["rows"] if r["text"].startswith("answers ")]
        self.assertEqual(len(rows), 4)
        return rep, rows

    def test_each_form_has_one_tree_and_prints_back_to_its_line(self):
        rep, rows = self.built(("list_id | list | every list | every list_id | every list(list_id, name) | list(name, author) | day_span | actor_id",
                                "ok", "ok", "found(name, author) | found(name) | found(action rejection) | found(actor_id) | none"))
        for r in rows:
            self.assertEqual(r["trees"], 1, r["text"])
            self.assertTrue(r["prints back"], r["text"])
        make, read = rows[0]["tree"], rows[3]["tree"]
        for c in ("ArmFld ", "ArmRec ", "ArmEveryRec ", "ArmEveryFld ", "ArmEveryCall ", "ArmRecCall ", "ArmTrm ", "ArmCite "):
            self.assertIn(c, make, c)
        for c in ("ArmCall ", "ArmSet ", "ArmCiteCall ", "ArmMem "):
            self.assertIn(c, read, c)
        self.assertEqual(rep["lexicon"]["problems"], [])

    def test_a_form_that_is_no_form_has_no_tree(self):
        # `every ok`, `every none`, `every` before a member; a cited name among a record's fields; a reason that names no set of the page; a head that is neither a
        # member nor a record; a cited name no `Term cited` line has: four to a page, each on an action of its own
        for answers in (("every ok", "every none", "every found", "found(name, actor_id)"),
                        ("found(string cap)", "finding(name)", "found(owner_id)", "list(name, nothing)")):
            rep, rows = self.built(answers)
            self.assertEqual([r["trees"] for r in rows], [0, 0, 0, 0], answers)

    def test_a_name_with_no_other_form_is_read_in_the_one_it_has(self):
        # `none` is a member every page has (the page's own entry, where it has one, keeps it), so `none | none` is two arms of one tree each
        rep, rows = self.built(("list_id", "ok", "ok", "found | none"))
        self.assertEqual(rows[3]["trees"], 1)


class TwoAtomsRead(unittest.TestCase):
    """The unit `spec-first: every rule of Credential and Task has one tree, or is named`, step 6: a rule that says what its page does not is refused by the page's
    own declarations, on Credential and on Task, and Compensating Workflow (the page of two records). No rule of either page has two trees."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="typed-two-atoms-")
        cls.pgf, cls.rep = {}, {}
        for name in ("credential", "task", "compensating-workflow"):
            d = Path(cls.tmp) / name
            d.mkdir()
            cls.rep[name] = typed.typed(ROOT / "library" / "atoms" / f"{name}.idd", d)
            cls.pgf[name] = d / "GraceTypedLex.pgf"

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def refused(self, atom, sentence):
        got = typed.parse_sentences(self.pgf[atom], [sentence])[sentence]
        self.assertEqual(got["trees"], [], f"parsed: {got['trees']}")
        self.assertTrue(got["error"], "no reason was given")

    def said(self, atom, sentence):
        got = typed.parse_sentences(self.pgf[atom], [sentence])[sentence]
        self.assertEqual(len(got["trees"]), 1, got)

    def test_the_rules_the_pages_say_are_read(self):
        self.said("credential", "IF principal reference EQUALS blank THEN [Register] MUST answer invalid-request.")         # an input said as its field (step 3: both stay)
        self.said("credential", "IF principal ref EQUALS blank THEN [Register] MUST answer invalid-request.")                # and as the signature says it
        self.said("credential", "IF the credential id is malformed THEN [Revoke] MUST answer invalid-request.")
        self.said("task", "IF the task state EQUALS done THEN [Edit] MUST answer not-editable.")

    def test_an_input_another_action_takes_is_no_input_of_this_one(self):
        self.refused("credential", "IF reason EQUALS blank THEN [Register] MUST answer invalid-request.")                    # reason is Revoke's

    def test_a_refusal_off_the_refuses_line_is_refused(self):
        self.refused("credential", "IF principal reference EQUALS blank THEN [Register] MUST answer not-active.")            # not-active stands on Rotate's line

    def test_a_field_of_another_record_is_no_field_of_this_one(self):
        self.refused("compensating-workflow", "IF the saga's step state EQUALS blank THEN [Abort Saga] MUST answer invalid-request.")

    def test_a_name_no_line_declares_has_no_tree(self):
        self.refused("credential", "IF title EQUALS blank THEN [Register] MUST answer invalid-request.")
        self.refused("task", "IF the title EQUALS blank THEN [Add] MUST answer invalid-description.")

    def test_a_condition_mixing_and_with_or_has_no_tree(self):
        self.refused("credential", "IF principal reference EQUALS blank AND credential type EQUALS blank OR presented id EQUALS blank THEN [Register] MUST answer invalid-request.")

    def test_no_rule_of_the_two_pages_has_two_trees(self):
        for atom in ("credential", "task"):
            rows = self.rep[atom]["rows"] if "rows" in self.rep[atom] else []
            ambiguous = [r["label"] for r in rows for p in r["parts"] if p["verdict"] == "ambiguous"]
            self.assertEqual(ambiguous, [], atom)


class LeaveRule(unittest.TestCase):
    """The unit `spec-first: a rule with no meaning yet stands beside the rules that run, and no page can say one unheard`, step 3: a rule that says an action leaves every
    field of a record but the ones it names is the fifth kind (PLat), with one tree, and no field of another record stands after *other than*."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="typed-leave-")
        cls.pgf, cls.rep = {}, {}
        for name in ("task", "compensating-workflow"):
            d = Path(cls.tmp) / name
            d.mkdir()
            cls.rep[name] = typed.typed(ROOT / "library" / "atoms" / f"{name}.idd", d)
            cls.pgf[name] = d / "GraceTypedLex.pgf"

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def trees(self, atom, sentence):
        return typed.parse_sentences(self.pgf[atom], [sentence])[sentence]

    def test_a_rule_that_leaves_every_field_but_some_is_one_tree_of_the_fifth_kind(self):
        for sentence in ("[Complete] MUST leave EVERY field of the task other than task state, completion instant AND completer.",
                         "[Delete] MUST leave EVERY field of the task other than removal instant.",
                         "IF the task state EQUALS done THEN [Move] MUST leave EVERY field of the task other than list id."):
            got = self.trees("task", sentence)
            self.assertEqual(len(got["trees"]), 1, (sentence, got))
            self.assertTrue(got["trees"][0].startswith("PLat"), got["trees"][0])

    def test_the_five_rules_of_task_the_unit_names_have_a_tree_of_the_fifth_kind(self):
        rows = {r["label"]: r for r in self.rep["task"]["rows"]}
        for label in ("Operation 83", "Operation 67", "Operation 20", "Operation 74", "Operation 92"):
            self.assertEqual([(p["verdict"], p.get("place"), p.get("prints back")) for p in rows[label]["parts"]], [("one tree", "PLat", True)], label)

    def test_a_field_of_another_record_after_other_than_has_no_tree(self):
        self.assertEqual(len(self.trees("compensating-workflow", "[Abort Saga] MUST leave EVERY field of the saga other than phase.")["trees"]), 1)     # the saga's own field
        got = self.trees("compensating-workflow", "[Abort Saga] MUST leave EVERY field of the saga other than step state.")                               # the step's
        self.assertEqual(got["trees"], [], got)
        self.assertTrue(got["error"], "no reason was given")

    def test_a_rule_of_the_fifth_kind_is_no_rule_the_interpreter_runs(self):
        got = self.trees("task", "[Complete] MUST leave EVERY field of the task other than task state, completion instant AND completer.")
        self.assertFalse(got["trees"][0].startswith("PRun"))


class EffectForms(unittest.TestCase):
    """The unit `spec-first: the effects of Credential and Task are read`, step 4: the effects the two pages say are one tree of the fifth kind each (a field set by a verb,
    a field left as it was), and a field of another record, a name no line declares and a stamp of a field that is no instant have no tree."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="typed-effects-")
        cls.pgf, cls.rep = {}, {}
        for name in ("task", "credential", "compensating-workflow"):
            d = Path(cls.tmp) / name
            d.mkdir()
            cls.rep[name] = typed.typed(ROOT / "library" / "atoms" / f"{name}.idd", d)
            cls.pgf[name] = d / "GraceTypedLex.pgf"

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def trees(self, atom, sentence):
        return typed.parse_sentences(self.pgf[atom], [sentence])[sentence]

    def said(self, atom, sentence):
        got = self.trees(atom, sentence)
        self.assertEqual(len(got["trees"]), 1, (sentence, got))
        self.assertTrue(got["trees"][0].startswith("PLat"), got["trees"][0])

    def refused(self, atom, sentence):
        got = self.trees(atom, sentence)
        self.assertEqual(got["trees"], [], f"parsed: {got['trees']}")
        self.assertTrue(got["error"], "no reason was given")

    def test_a_field_set_is_read_by_each_verb(self):
        self.said("task", "[Complete] MUST stamp completion instant from the injected now.")
        self.said("task", "[Add] MUST stand the task in pending.")
        self.said("task", "[Add] MUST give the task the list id the call carries.")
        self.said("task", "[Reopen] MUST replace the removal instant with blank.")
        self.said("task", "[Reopen] MUST replace the completion instant AND the completer with blank.")
        self.said("credential", "[Register] MUST record now as registration instant.")
        self.said("credential", "[Register] MUST record principal reference, credential type and presented id.")
        self.said("credential", "[Register] MUST record a credential name the call carries.")
        self.said("credential", "[Register] MUST record no expiry instant.")
        self.said("credential", "[Register] MUST record the default expiry.")
        self.said("credential", "[Register] MUST assign a fresh credential id.")

    def test_a_value_is_read_in_the_kind_a_run_has_no_meaning_for_yet(self):
        self.said("credential", "[Register] MUST record the default expiry as the expiry instant.")
        self.said("credential", "[Verify] MUST record the verifier derived from the presented material as the verifier.")
        self.said("task", "[Edit] MUST give the task the normalized new note.")
        self.said("credential", "[Rotate] MUST record now as the successor's registration instant.")
        self.said("credential", "[Rotate] MUST record now as the prior credential's rotation instant.")
        self.said("credential", "[Rotate] MUST record the successor's credential id as the prior credential's successor credential id.")
        self.said("credential", "[Rotate] MUST stand the prior credential in rotated.")
        self.said("credential", "[Rotate] MUST stand the successor credential in active.")

    def test_a_condition_with_a_part_no_run_has_a_meaning_for_yet_is_a_rule_that_runs_with_that_part_in_it(self):
        # the condition is a Cond whose part is a PU, and the rule a PRun: the interpreter does not run it and the check refuses it (form-without-a-meaning)
        def runs(atom, sentence):
            got = self.trees(atom, sentence)
            self.assertEqual(len(got["trees"]), 1, (sentence, got))
            self.assertTrue(got["trees"][0].startswith("PRun") and "(PU " in got["trees"][0], got["trees"][0])
        runs("task", "IF the task is removed THEN [Restore] MUST answer not-known.")
        runs("task", "IF the task is removed AND the task state EQUALS pending THEN [Edit] MUST answer not-known.")
        runs("task", "IF no task EXISTS for the task id OR the task is removed THEN [Edit] MUST answer not-known.")
        runs("credential", "IF the credential carries no verifier THEN [Rotate] MUST answer invalid-request.")
        runs("credential", "IF the credential type names no check function THEN [Register] MUST answer invalid-request.")
        runs("credential", "IF the derivation function refuses the credential material THEN [Register] MUST answer invalid-request.")

    def test_a_condition_every_part_of_which_a_run_reads_is_no_kind_of_its_own(self):
        # the condition is a Cond's, and the rule is the run's: one tree, and it is a PRun, not a PLat
        got = self.trees("credential", "IF the credential's verifier EQUALS blank THEN [Rotate] MUST answer invalid-request.")
        self.assertEqual(len(got["trees"]), 1)
        self.assertTrue(got["trees"][0].startswith("PRun"), got["trees"][0])
        got = self.trees("task", "IF the task state EQUALS pending AND the task state EQUALS done THEN [Edit] MUST answer not-known.")
        self.assertTrue(all(not t.startswith("PLat") for t in got["trees"]), got["trees"])

    def test_a_value_of_a_record_no_line_names_has_no_tree(self):
        self.refused("credential", "[Rotate] MUST record now as the successor's credential type.")          # an instant is no credential type
        self.refused("credential", "[Rotate] MUST record now as the nothing's registration instant.")
        self.refused("credential", "[Rotate] MUST stand the successor credential in nothing.")

    def test_a_record_made_whole_an_append_a_take_out_and_an_answer_of_none_are_read(self):
        self.said("task", "[Add] MUST record EXACTLY ONE task per successful call.")
        self.said("task", "[Add] MUST record EXACTLY ONE task carrying the list id of the call, the description of the call AND the task id the host allocated for the call.")
        self.said("task", "[Add] MUST append one task events record through the atom's journal need for EVERY admitted call.")
        self.said("task", "[Delete List Tasks] MUST take out EVERY task carrying the list id.")
        self.said("task", "IF the list id is malformed THEN [Delete List Tasks] MUST answer no task ids.")
        self.said("task", "IF the task is removed THEN [Read] MUST answer no tasks.")
        self.said("task", "IF the task is removed THEN [Read] MUST NOT answer the task.")

    def test_and_beside_or_in_one_condition_has_no_tree(self):
        # a condition joins its parts under one joiner, flat: two joiners in one condition have no reading (no rule gets two trees)
        self.refused("task", "IF no task EXISTS for the task id AND the task is removed OR the task state EQUALS pending THEN [Edit] MUST answer not-known.")
        self.refused("task", "IF the task is removed OR the task state EQUALS done AND the task state EQUALS pending THEN [Edit] MUST answer not-known.")

    def test_a_condition_every_part_of_which_is_read_has_no_kind_of_its_own_beside_the_run(self):
        # no rule has two trees: where every part is a Cond's, the rule is the run's
        for sentence in ("IF the task state EQUALS pending AND the task state EQUALS done THEN [Edit] MUST answer not-known.",
                         "IF the task state EQUALS pending OR the task state EQUALS done THEN [Edit] MUST answer not-known."):
            got = self.trees("task", sentence)
            self.assertEqual(len(got["trees"]), 1, got)
            self.assertTrue(got["trees"][0].startswith("PRun"), got["trees"][0])

    def test_a_field_left_as_it_was_is_read(self):
        self.said("task", "[Edit] MUST leave the task standing in pending.")
        self.said("task", "[Edit] MUST NOT stamp last edit instant.")
        self.said("task", "[Edit] MUST NOT change the task id.")
        self.said("task", "[Restore] MUST NOT change a task's list id.")
        self.said("task", "[Edit] MUST NOT change a field other than description, note and last edit instant.")
        self.said("credential", "[Verify] MUST NOT record a field beside the verifier.")
        self.said("credential", "[Read] MUST NOT record a field.")
        self.said("credential", "[Verify] MUST NOT retain presented material.")
        self.said("credential", "[Register] MUST NOT retain credential material beyond the verifier.")

    def test_several_actions_named_in_one_rule_are_that_rule_once_for_each(self):
        rows = {r["label"]: r for r in self.rep["task"]["rows"]}
        self.assertEqual([p["verdict"] for p in rows["Invariant 9.1"]["parts"]], ["one tree"] * 5)

    def test_a_stamp_of_a_field_that_is_no_instant_has_no_tree(self):
        self.refused("task", "[Complete] MUST stamp completer from the injected now.")
        self.refused("task", "[Complete] MUST NOT stamp description.")
        self.refused("credential", "[Register] MUST record now as credential type.")

    def test_a_name_no_line_declares_has_no_tree(self):
        self.refused("task", "[Add] MUST stand the task in nothing.")
        self.refused("task", "[Add] MUST stand the note in pending.")
        self.refused("credential", "[Register] MUST record the nothing.")

    def test_a_field_of_another_record_has_no_tree(self):
        self.refused("compensating-workflow", "[Abort Saga] MUST give the saga the step number the call carries.")
        self.refused("compensating-workflow", "[Abort Saga] MUST replace the saga's step number with blank.")

    def test_an_input_of_another_action_is_no_word_of_an_effect(self):
        self.refused("credential", "[Register] MUST record a reason the call carries.")        # reason is Revoke's input and no field

    def test_no_effect_of_the_two_pages_has_two_trees(self):
        for atom in ("task", "credential"):
            ambiguous = [r["label"] for r in self.rep[atom]["rows"] for p in r["parts"] if p["verdict"] == "ambiguous"]
            self.assertEqual(ambiguous, [], atom)

    def test_the_rules_the_unit_reads_have_one_tree_of_the_fifth_kind(self):
        rows = {(a, r["label"]): r for a in ("task", "credential") for r in self.rep[a]["rows"]}
        for key in (("task", "Operation 2"), ("task", "Operation 17"), ("task", "Operation 65"), ("task", "Operation 66"), ("task", "Operation 73"), ("task", "Operation 38"),
                    ("task", "Operation 91"), ("task", "Operation 84"), ("credential", "Operation 15"), ("credential", "Operation 14"), ("credential", "Operation 9")):
            self.assertTrue(all(p["verdict"] == "one tree" and p.get("prints back") and p.get("place") == "PLat" for p in rows[key]["parts"]), key)


class SetsAndGroups(unittest.TestCase):
    """The unit `spec-first: a set by its name, a name for several actions, and the rest of Credential's calls are read`, steps 2 and 5: a value against a set the page names
    (by its name or its plural), a name for several actions (a rule addressed to it is one rule of each), ONLY IF as a bar on the effect, an answer by its name, what a host
    function answers, and the three spellings; and what has no tree: a set no line names, a member an arm does not carry, a bar behind an IF, a group the page does not declare.
    `credential+` is Credential's page with the two Term lines (`match`, `outdated`) that the unit `atom: Credential says what its two functions answer` gives it."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="typed-sets-")
        cls.pgf, cls.rep = {}, {}
        text = (ROOT / "library" / "atoms" / "credential.idd").read_text(encoding="utf-8")
        i = text.index("Term renewal test:")
        j = text.index("\n", i) + 1
        plus = text[:j] + "\nTerm match: the check function's answer that the presented material matches.\n\nTerm outdated: the renewal test's answer that the recorded verifier is outdated.\n" + text[j:]
        pages = {"credential": ROOT / "library" / "atoms" / "credential.idd", "credential+": Path(cls.tmp) / "credential-plus.idd"}
        pages["credential+"].write_text(plus, encoding="utf-8")
        for name, page in pages.items():
            d = Path(cls.tmp) / name.replace("+", "-plus")
            d.mkdir()
            cls.rep[name] = typed.typed(page, d)
            cls.pgf[name] = d / "GraceTypedLex.pgf"

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def trees(self, atom, sentence):
        return typed.parse_sentences(self.pgf[atom], [sentence])[sentence]

    def place(self, atom, sentence, place):
        got = self.trees(atom, sentence)
        self.assertEqual(len(got["trees"]), 1, (sentence, got))
        self.assertTrue(got["trees"][0].startswith(place), got["trees"][0])

    def refused(self, atom, sentence):
        got = self.trees(atom, sentence)
        self.assertEqual(got["trees"], [], f"parsed: {got['trees']}")
        self.assertTrue(got["error"], "no reason was given")

    def test_a_value_is_in_or_not_in_a_set_the_page_names_as_it_is_or_in_its_plural(self):
        self.place("credential", "IF credential material IS IN the empty materials THEN [Register] MUST answer invalid-request.", "PRun")
        self.place("credential", "IF a string input EXCEEDS the length bound THEN [Register] MUST answer invalid-request.", "PRun")
        self.place("credential", "IF credential material IS NOT IN the empty materials THEN [Register] MUST answer invalid-request.", "PRun")
        self.place("credential", "IF credential material IS IN the empty material THEN [Register] MUST answer invalid-request.", "PRun")      # the name as the page says it, and in its plural

    def test_a_set_no_line_names_has_no_tree(self):
        self.refused("credential", "IF credential material IS IN the nothing THEN [Register] MUST answer invalid-request.")
        self.refused("credential", "IF the credential status IS IN the stored terminal states THEN [Rotate] MUST answer not-active.")

    def test_a_name_for_several_actions_is_the_rule_once_for_each(self):
        rows = {r["label"]: r for r in self.rep["credential"]["rows"]}
        parts = rows["Operation 27"]["parts"]
        self.assertEqual([p["two"] for p in parts], ["[Rotate]", "[Revoke]"])
        self.assertEqual([p["verdict"] for p in parts], ["one tree"] * 2)

    def test_a_group_the_page_does_not_declare_has_no_tree(self):
        self.refused("credential", "IF principal reference EQUALS blank THEN a resolving action MUST answer invalid-request.")
        self.refused("credential", "IF principal reference EQUALS blank THEN a forgetting write MUST answer invalid-request.")

    def test_a_group_has_no_older_spelling(self):
        self.assertEqual(typed.each_action([("", "IF x EQUALS blank THEN an admitted transitioning write MUST answer not-known.")], {"transitioning write": ["[Rotate]", "[Revoke]"]}),
                         [("", "IF x EQUALS blank THEN an admitted transitioning write MUST answer not-known.")])
        self.assertEqual([a for a, _ in typed.each_action([("", "A transitioning write MUST NOT change a field.")], {"transitioning write": ["[Rotate]", "[Revoke]"]})], ["[Rotate]", "[Revoke]"])

    def test_only_if_bars_an_effect_and_a_bar_behind_an_if_has_no_tree(self):
        self.place("credential+", "[Verify] MUST record a verifier ONLY IF the check function answers a match AND the renewal test answers outdated.", "PLat")
        self.place("credential+", "[Verify] MUST answer verified ONLY IF the check function answers a match.", "PLat")
        self.refused("credential+", "IF the check function answers a match THEN [Verify] MUST answer verified ONLY IF the check function answers a match.")

    def test_an_answer_by_its_name_and_a_member_an_arm_does_not_carry(self):
        self.place("credential+", "IF the check function answers a match THEN [Verify] MUST answer verified.", "PLat")
        self.place("credential+", "IF the check function answers no match THEN [Verify] MUST answer material-mismatch.", "PLat")
        self.refused("credential+", "IF the check function answers no match THEN [Verify] MUST answer no-such-member.")
        self.refused("credential+", "IF the check function answers no match THEN [Register] MUST answer material-mismatch.")

    def test_every_matching_record_and_the_order_of_an_answer_are_read(self):
        self.place("credential", "[Read] MUST answer EVERY matching credential.", "PLat")
        self.place("credential", "[Read] MUST answer the effective status of EVERY matching credential.", "PLat")
        self.place("credential", "[Read] MUST order the answer by registration instant, earliest first, and two credentials sharing a registration instant by credential id ascending.", "PLat")
        self.place("credential", "IF a filter names a field whose value EQUALS blank THEN [Read] MUST answer no credential.", "PLat")

    def test_what_a_host_function_answers_and_a_table_that_names_no_default_validity(self):
        self.place("credential+", "IF the derivation function takes the presented material THEN [Verify] MUST answer verified.", "PLat")
        self.place("credential+", "IF the renewal test answers outdated THEN [Verify] MUST answer verified.", "PLat")
        self.place("credential", "IF expiry instant EQUALS blank AND the credential type names no default validity THEN [Register] MUST answer invalid-request.", "PRun")

    def test_a_field_set_to_a_supplied_value_and_several_in_one_sentence(self):
        self.place("credential", "[Register] MUST record a supplied expiry instant.", "PLat")
        self.place("credential", "[Revoke] MUST record revoked by reference, reason as revocation reason and now as revocation instant.", "PLat")
        self.place("credential", "[Rotate] MUST record the prior credential's principal reference and credential name on the successor.", "PLat")

    def test_the_three_spellings_have_the_meaning_they_had(self):
        # an beside a, the atom beside an action, and the field's own word for an answer's field
        for sentence in ("The atom MUST identify a credential by the credential id.", "The atom MUST identify an credential by the credential id.",
                         "An action MUST NOT change a credential's credential id.", "The atom MUST NOT change a credential's credential id.", "The atom MUST NOT change an credential's credential id."):
            got = self.trees("credential", sentence)
            self.assertEqual(len(got["trees"]), 1, (sentence, got))

    def test_no_rule_of_the_two_pages_has_two_trees(self):
        for atom, rep in self.rep.items():
            ambiguous = [r["label"] for r in rep["rows"] for p in r["parts"] if p["verdict"] == "ambiguous"]
            self.assertEqual(ambiguous, [], atom)


class NamesByCondition(unittest.TestCase):
    """The unit `spec-first: a name a Term line defines by a condition is read as that condition`: a Term line of the one form is a tree against the page's lexicon, its
    name the constant the rules say; and what has no tree: a field the record has none of, AND beside OR in one line, a name no line declares, a window against a
    field that is no instant, a line in plain words, which the report names with the rules that lean on it."""

    PAGES = {a: ROOT / "library" / "atoms" / f"{a}.idd" for a in ("credential", "task")}

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="typed-names-")
        cls.rep = {a: cls.read(a, p.read_text(encoding="utf-8")) for a, p in cls.PAGES.items()}

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    @classmethod
    def read(cls, atom, text):
        d = Path(tempfile.mkdtemp(dir=cls.tmp))
        (d / f"{atom}.idd").write_text(text, encoding="utf-8")
        return typed.typed(d / f"{atom}.idd", d / "build")

    def planted(self, atom, old, new):
        text = self.PAGES[atom].read_text(encoding="utf-8")
        self.assertEqual(text.count(old), 1, old)
        return {r["name"]: r for r in self.read(atom, text.replace(old, new))["definitions"]["rows"]}

    def test_the_six_names_have_one_tree_that_prints_back(self):
        for atom, names in {"credential": ("live", "lapsed", "effective-active credential", "lapsed credential"), "task": ("removed", "active set")}.items():
            rows = {r["name"]: r for r in self.rep[atom]["definitions"]["rows"]}
            for n in names:
                self.assertEqual((rows[n]["trees"], rows[n].get("prints back")), (1, True), rows[n])

    def test_a_name_a_line_says_as_a_list_has_one_tree_that_prints_back_and_a_line_that_takes_one_out_has_none(self):
        """Credential's two lists (`reference`, `string input`): each item a field, an input only a Parameter entry spells, or a name whose own line lists more (step 7 of
        `spec-first: [Revoke] of Credential has its meaning, and both theorems are said of it`)."""
        rows = {r["name"]: r for r in self.rep["credential"]["lists"]["rows"]}
        for n in ("reference", "string input"):
            self.assertEqual((rows[n]["trees"], rows[n].get("prints back")), (1, True), rows[n])
        line = "Term string input: a reference, credential type, presented id, credential name OR reason"
        text = self.PAGES["credential"].read_text(encoding="utf-8")
        self.assertEqual(text.count(line), 1)
        for old, new in ((line, "Term string input: a reference, credential type, presented id, credential name OR reason excepted"),         # an item that is no name
                         (line, "Term string input: a reference, credential type, the presented id excepted, credential name OR reason")):
            lists = {r["name"]: r for r in self.read("credential", text.replace(old, new))["lists"]["rows"]}
            self.assertEqual(lists["string input"]["trees"], 0, new)

    def test_a_rule_and_the_line_it_leans_on_say_one_constant(self):
        for atom in self.rep:
            leaned = self.rep[atom]["definitions"]["leaned on"]
            self.assertTrue(leaned, atom)
            self.assertEqual([x for x in leaned if not x["defined"]], [], atom)

    def test_what_has_no_tree(self):
        live = "Term live: a credential whose expiry instant EQUALS blank OR now PRECEDES its expiry instant."
        both = "Term effective-active credential: a credential whose status EQUALS active AND that is live."
        for old, new, name in (
                (live, "Term live: a credential whose due instant EQUALS blank OR now PRECEDES its expiry instant.", "live"),                       # a field the record has none of
                (live, "Term live: a credential whose status EQUALS active AND whose expiry instant EQUALS blank OR now PRECEDES its expiry instant.", "live"),   # AND beside OR
                (live, "Term live: a credential whose expiry instant EQUALS blank OR now PRECEDES its verifier.", "live"),                            # a field that is no instant
                (both, "Term effective-active credential: a credential whose status EQUALS active AND that is sound.", "effective-active credential")):   # a name no line declares
            self.assertEqual(self.planted("credential", old, new)[name]["trees"], 0, new)

    def test_a_line_in_plain_words_is_named_with_the_rules_that_lean_on_it(self):
        text = self.PAGES["task"].read_text(encoding="utf-8")
        line = "Term removed: a task whose removal instant DOES NOT EQUAL blank."
        self.assertEqual(text.count(line), 1)
        rep = self.read("task", text.replace(line, "Term removed: of a task, carrying a removal instant."))
        gap = [x for x in rep["definitions"]["leaned on"] if not x["defined"]]
        self.assertEqual([x["name"] for x in gap], ["removed"])
        self.assertIn("Operation 7", gap[0]["rules"])


class LongestName(unittest.TestCase):
    """The unit `spec-first: what an action answers has one form for each thing`, step 8: a record whose name begins a field's (Compensating Workflow's `step`
    and `step number`) reads as the longer name where the field is said, and as the record where the record is. The page is Compensating Workflow's own, put
    into the form with one Field entry for each field (`Field of: Saga Record and Step Record` on `Saga Id`), as the script of the unit that follows writes it."""

    PAGE = Path(__file__).resolve().parents[2] / "library" / "atoms" / "compensating-workflow.idd"

    def built(self, projections):
        text = self.PAGE.read_text(encoding="utf-8")
        records = re.search(r"^Term records:.*\n", text, re.M).group(0)
        text = text.replace(records, "Term records: saga \u2014 one multi-step act under one saga id; step \u2014 one completed step of one saga.\n", 1)
        text = text.replace("#### Saga Record\n\nKind: Type\n", "#### Saga Record\n\nKind: Type\nProjection: saga\n", 1)
        text = text.replace("#### Step Record\n\nKind: Type\n", "#### Step Record\n\nKind: Type\nProjection: step\n", 1)
        text = text.replace("Term phases:", "#### Saga Id\n\nKind:       Field\nField of:   Saga Record and Step Record\nProjection: saga_id\n\nTerm phases:", 1)
        for old, new in projections:
            self.assertIn(old, text)
            text = text.replace(old, new, 1)
        with tempfile.TemporaryDirectory(prefix="typed-step-") as d:
            page = Path(d) / "page.idd"
            page.write_text(text, encoding="utf-8")
            return typed.typed(page, Path(d) / "build")

    def test_a_record_that_begins_a_fields_name_is_the_record_where_it_is_said_alone(self):
        rep = self.built(())                               # the page as it is: its Projections are `step_number` and `step_state`
        failed = {f["label"] for f in rep["rules"]["failed"]}
        self.assertNotIn("State 3", failed)                # EVERY step MUST carry saga id, step number, compensation and step state.
        self.assertNotIn("State 1", failed)                # EVERY saga MUST carry saga id and phase.
        rows = [r for r in rep["lines"]["rows"] if r["text"].startswith(("#### Step ", "Projection: step"))]
        self.assertEqual([r["trees"] for r in rows], [1] * len(rows), rows)
        self.assertEqual(rep["lexicon"]["problems"], [])

    def test_the_pages_own_spelling_with_a_space_has_no_tree_and_is_named(self):
        # `Projection: step number` is two words where a Projection is one name (`step_number`); they were the only two on the 75 pages, and the
        # page has `step_number` and `step_state` now (unit `spec-first: what an action answers, on the other pages, by the script`, step 4): the plant
        rep = self.built((("Projection: step_number", "Projection: step number"), ("Projection: step_state", "Projection: step state")))
        bad = [r["text"] for r in rep["lines"]["rows"] if r["trees"] != 1]
        self.assertIn("Projection: step number", bad)
        self.assertIn("State 3", {f["label"] for f in rep["rules"]["failed"]})


if __name__ == "__main__":
    unittest.main()
