#!/usr/bin/env python3
"""Tests for tools/grammar/grammar.py: the tokenizer and lexicon always; the parse when `gf` is found."""
import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grammar  # noqa: E402
import locks  # noqa: E402
import printer  # noqa: E402

ROOT = HERE.parents[1]
MONEY = ROOT / "library" / "atoms" / "money.idd"
DURABLE = ROOT / "library" / "atoms" / "durable-intent.idd"


def gf_found() -> bool:
    gf, _ = grammar.gf_bin()
    return bool(shutil.which(gf)) or Path(gf).exists()


class Tokens(unittest.TestCase):
    def test_possessive_and_article(self):
        self.assertEqual(grammar.tokenize("The atom MUST identify a money by the money's currency."),
                         ["the", "atom", "MUST", "identify", "a", "money", "by", "the", "money", "'s", "currency"])

    def test_action_and_number(self):
        self.assertEqual(grammar.tokenize("[Add] MUST answer PER Execution Contract Logic confinement 9."),
                         ["[Add]", "MUST", "answer", "PER", "Execution", "Contract", "Logic", "confinement", "9"])


    def test_edge_comma_is_a_separator(self):
        # Money Check 8.1: the comma after the act separates nothing (normalize.py drops it)
        self.assertEqual(grammar.tokenize("The check MUST find, for EVERY row, the sum."),
                         ["the", "check", "MUST", "find", "for", "EVERY", "row", ",", "the", "sum"])
        # a list comma between two words of one phrase stays in the tree
        self.assertIn(",", grammar.tokenize("The atom MUST keep the amount, the currency and the scale."))
        # a comma before a keyword is an edge
        self.assertNotIn(",", grammar.tokenize("IF the cap EQUALS blank, THEN [Add] MUST answer over-cap."))

    def test_keywords_keep_their_case(self):
        # a tail keyword is never lowered into a phrase word (Casing 2, 3): the corpus run found BEFORE,
        # WITHIN and AFTER read as "before", "within", "after" inside an object
        toks = grammar.tokenize("A workflow MUST NOT record a change BEFORE the landing read.")
        self.assertIn("BEFORE", toks)
        self.assertEqual(toks[0], "a")

    def test_a_negative_sign_is_kept(self):
        # "EQUALS -1" and "EQUALS 1" are two meanings; the sign is a token, never dropped
        self.assertIn("-", grammar.tokenize("IF the day count EQUALS -1 THEN [Add] MUST answer late."))
        self.assertNotIn("-", grammar.lexicon(MONEY, ROOT, {"-"})[0])     # a sign, never a compound word

    def test_an_attached_parenthesis_is_no_citation(self):
        # "invalid-request(step-4)" is an arm's payload; normalize.py takes a citation only after a space
        self.assertIn(grammar.ATTACHED, grammar.tokenize("[Refuse] MUST answer invalid-request(step-4)."))
        self.assertIn("(", grammar.tokenize("[Refuse] MUST answer invalid-request (Operation 4)."))

    def test_tail_order_stays(self):
        a = "subject=x|modal=MAY|act=declare|object=y|only_if=y EXCEEDS 0|timing=PER z"
        b = "subject=x|modal=MAY|act=declare|object=y|timing=PER z|only_if=y EXCEEDS 0"
        self.assertNotEqual(grammar.tree_fields(a), grammar.tree_fields(b))
        self.assertTrue(grammar.tail_order_only(grammar.tree_fields(a), grammar.tree_fields(b)))


class Home(unittest.TestCase):
    def test_a_bare_after_is_the_page_s(self):
        # GRACE lang has no sugar (v0.79): a rule stopped at a bare AFTER is filed to the page (Hard invariant 10)
        text = "[Add] MUST answer over-cap AFTER the sum."
        toks = grammar.tokenize(text)
        row = {"verdict": "failed", "failed at": "AFTER", "error": f"parse failed at token {toks.index('AFTER') + 1}"}
        where, fragment, _ = grammar.home(row, toks, {}, {}, text)
        self.assertEqual((where, fragment), ("page", "AFTER outside ONLY AFTER (Hard invariant 10)"))


class Lexicon(unittest.TestCase):
    def test_sources_in_order(self):
        lex, verbs = grammar.lexicon(MONEY, ROOT, {"payment", "moneys", "the"})
        self.assertIn("identify", verbs)
        self.assertIn("EXCEED", verbs)
        self.assertEqual(lex["moneys"], "page")             # an inflection of a Term word
        if grammar.dicteng():
            self.assertEqual(lex["payment"], "DictEng")     # plain English, from the dictionary
        self.assertNotIn("payment", grammar.lexicon(MONEY, ROOT)[0])   # no rule asks for it, none comes

    def test_a_declared_word_keeps_its_source(self):
        lex, _ = grammar.lexicon(MONEY, ROOT, {"currency"})
        self.assertEqual(lex["currency"], "page")

    def test_a_record_verb_is_one_word(self):
        # the grammar's own cures: "read back" gave two trees (Durable Intent Primitive policy 35);
        # the act is one word, as normalize.py's is, and "back" stands in the object
        _, verbs = grammar.lexicon(DURABLE, ROOT)
        self.assertIn("read", verbs)
        self.assertFalse([v for v in verbs if " " in v])

    def test_numerals_and_a_code_span(self):
        self.assertTrue({"four", "ten", "third"} <= set(grammar.FUNCTION_WORDS))
        lex, _ = grammar.lexicon(MONEY, ROOT, {"seventh", "`payment`"})
        self.assertEqual(lex["seventh"], "function words")
        self.assertEqual(lex["`payment`"], "code span")

    def test_an_app_page_takes_its_atoms_names(self):
        # unit `app: Todo's rules drafted in GRACE lang, one tree each, nothing landed`, step 3: an app page's
        # lexicon takes the action and outcome names of the atoms under its `## Atoms`, as their pages write them
        app = ROOT / "library" / "apps" / "shared-todo" / "index.md"   # the plain Todo's page left at a7d4b40e
        names = grammar.atom_names(app, app.read_text(encoding="utf-8"))
        self.assertIn("Profile's Find By Email", names)       # an action: a heading that opens a signature block
        self.assertIn("Session's Not Known", names)           # an outcome: a heading that is a refuses line's arm
        self.assertNotIn("Session's Session Token", names)    # a term entry is neither
        lex, _ = grammar.lexicon(app, ROOT, {"Not", "Email"})
        self.assertEqual(lex["Not"], "page")                  # kept in its case, not lowered as a function word
        self.assertEqual(lex["Email"], "page")
        # an atom page names no atoms, and takes none
        self.assertEqual(grammar.atom_names(MONEY, MONEY.read_text(encoding="utf-8")), [])

    def test_swaps(self):
        toks = grammar.tokenize("IF the sum's size EXCEEDS the number cap THEN [Add] MUST answer over-cap.")
        names = [w for w, _ in grammar.swaps(toks, {"sum": "page", "size": "page", "rate": "page"})]
        self.assertIn("comparison: EXCEEDS → PRECEDES", names)
        self.assertIn("modal: MUST → MAY", names)
        self.assertEqual(sum(1 for n in names if n.startswith("term:")), 1)


@unittest.skipUnless(gf_found(), "gf not found")
class Parse(unittest.TestCase):
    TEXTS = ["IF the other money's amount EXCEEDS the money's amount THEN [Compare] MUST answer less.",
             "IF the sum's size EXCEEDS the number cap THEN [Add] MUST answer over-cap.",
             "IF the sum's size PRECEDES the number cap THEN [Add] MUST answer over-cap.",
             "The atom MUST NOT take a payment.", "The atom MUST NOT take a zorbleflax.",
             "The atom ought to take a payment.",
             # the grammar's own cures (2026-11-27), one text for each form admitted
             "IF no money EXISTS for the currency THEN [Add] MUST answer over-cap.",
             "WHEN the money's amount EXCEEDS the number cap:",
             "[Add] MUST answer over-cap ONLY AFTER the sum.",
             "[Add] MUST answer over-cap AFTER the sum.",
             "[Add] MUST answer over-cap WITHIN the number cap.",
             "[Add] MUST NOT answer over-cap BEFORE the sum.",
             "[Add] MAY answer over-cap ONLY UNDER the money's amount EXCEEDS the number cap.",
             "The atom IS AUTHORITATIVE FOR the money's amount.",
             "[Add] MUST answer over-cap (Identity 2).",
             "[Add] MUST answer over-cap (the sum).",
             "[Add] MUST answer over-cap(Identity 2).",
             "The atom MUST NOT take a `payment`.",
             "The atom MUST keep four amounts for a third currency.",
             # v0.76, the maintainer's ruling of 2026-11-27 (TEXTS[19] on)
             "IF no money EXISTS among the sums THEN [Add] MUST answer over-cap.",
             "The atom MUST keep a sum that DOES NOT EQUAL blank AND DOES NOT EXCEED the number cap.",
             "[Add] MUST answer over-cap PER Identity 2, Identity 3 AND Identity 4.",
             "[Add] and [Compare] MUST answer over-cap.",
             "The atom MUST keep every sum that could exceed the number cap.",
             "The atom MUST NOT keep a sum for the European Union.",
             "[Add] MUST answer `over-cap(sum)`.",
             "The atom MUST keep a sum that DOES NOT EQUAL blank AND a currency that DOES NOT EQUAL blank."]

    @classmethod
    def setUpClass(cls):
        cls.out = Path(tempfile.mkdtemp(prefix="grammar-test-"))
        toks = [grammar.tokenize(s) for s in cls.TEXTS]
        need = {t for ts in toks for t in ts}
        cls.pgf = grammar.build(MONEY, ROOT, cls.out, need, {t for ts in toks for t in grammar.paren_tokens(ts)})

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.out, ignore_errors=True)

    def trees(self, text):
        return grammar.parse_many(self.pgf, [("x", grammar.tokenize(text))])["x"]["trees"]

    def test_one_tree(self):
        self.assertEqual(len(self.trees(self.TEXTS[0])), 1)

    def test_receipt(self):
        base = self.trees(self.TEXTS[1])
        self.assertEqual(self.trees(self.TEXTS[1].replace(" ", "  ")), base)
        self.assertNotEqual(self.trees(self.TEXTS[2]), base)

    def test_loop_two(self):
        tree = self.trees(self.TEXTS[1])[0]
        text = grammar.linearize_many(self.pgf, "GraceLexEng", {"x": tree})["x"]
        self.assertEqual(grammar.parse_many(self.pgf, [("x", text.split())])["x"]["trees"], [tree])

    def test_dictionary_word_parses_and_unknown_fails(self):
        if grammar.dicteng():
            self.assertEqual(len(self.trees(self.TEXTS[3])), 1)
        self.assertEqual(self.trees(self.TEXTS[4]), [])

    def norm(self, text):
        tree = self.trees(text)[0]
        return grammar.linearize_many(self.pgf, "GraceLexNorm", {"x": tree})["x"]

    def test_the_absence_form_with_for(self):
        # GRACE-lang section 4, Term absence form: "`no thing EXISTS`, with `for` and the identifier"
        self.assertEqual(len(self.trees(self.TEXTS[6])), 1)
        self.assertIn("CExistsFor", self.trees(self.TEXTS[6])[0])

    def test_a_when_block(self):
        # section 3, Term statement shape: "`WHEN condition:` followed by statements"
        self.assertEqual(len(self.trees(self.TEXTS[7])), 1)
        self.assertTrue(self.norm(self.TEXTS[7]).startswith("when="))

    def test_the_tails(self):
        # section 5, Term tail: ONLY AFTER, ONLY IF, WITHIN, PER, BEFORE; ONLY UNDER provisional (section 14)
        for t in self.TEXTS[8:13]:
            if t is not self.TEXTS[9]:
                self.assertEqual(len(self.trees(t)), 1, t)
        # GRACE lang has no sugar (v0.79): a bare AFTER is no tail, so the short form has no tree (Hard invariant 10)
        self.assertEqual(self.trees(self.TEXTS[9]), [])

    def test_authority(self):
        # section 3 and Authority 1: `subject IS AUTHORITATIVE FOR proposition`
        self.assertEqual(len(self.trees(self.TEXTS[13])), 1)

    def test_a_citation_carries_a_number(self):
        # normalize.py's CITED: a closing parenthetical after a space, carrying a number
        self.assertEqual(len(self.trees(self.TEXTS[14])), 1)
        self.assertEqual(self.trees(self.TEXTS[15]), [])
        self.assertEqual(self.trees(self.TEXTS[16]), [])

    def test_a_code_span_and_numerals(self):
        # Term rule symbol: "a code spelling such as a template sits in a code span"
        self.assertEqual(len(self.trees(self.TEXTS[17])), 1)
        self.assertEqual(len(self.trees(self.TEXTS[18])), 1)

    def test_v076_forms(self):
        # GRACE-lang v0.76: the absence form with another preposition (Term absence form); one subject's
        # predicates joined by AND and a tail's list of citations, each one obligation (Rule shape 13);
        # lower-case and joining subjects (Rule shape 12); could inside a phrase (Earned vocabulary 25);
        # a proper name the dictionary capitalises (Earned vocabulary 26); an arm's payload in a code span
        # (Rule shape 10)
        self.assertIn("CExistsPrep", self.trees(self.TEXTS[19])[0])
        self.assertIn("OCmpAnd", self.trees(self.TEXTS[20])[0])
        self.assertIn("TPerAnd", self.trees(self.TEXTS[21])[0])
        for t in self.TEXTS[19:26]:
            self.assertEqual(len(self.trees(t)), 1, t)
        # loop 2 on each new constructor
        for t in self.TEXTS[19:22]:
            tree = self.trees(t)[0]
            text = grammar.linearize_many(self.pgf, "GraceLexEng", {"x": tree})["x"]
            self.assertEqual(grammar.parse_many(self.pgf, [("x", text.split())])["x"]["trees"], [tree], t)
        # two subjects' comparisons in one object stay two comparisons, never one phrase (Earned vocabulary 24)
        self.assertEqual(self.trees(self.TEXTS[26]), [])

    def test_ought_is_no_modal(self):
        # GLM's S2: "ought" is filed to the page, never admitted as a modal
        self.assertEqual(self.trees(self.TEXTS[5]), [])


@unittest.skipUnless(gf_found(), "gf not found")
class WorkFolders(unittest.TestCase):
    """A call's build folder is removed when the call returns, unless it was given `keep` (17,906 left
    folders filled the disk on 2026-12-25). Each test watches a temporary root of its own."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="grammar-work-test-")).resolve()
        self.saved, tempfile.tempdir = tempfile.tempdir, str(self.tmp)

    def tearDown(self):
        tempfile.tempdir = self.saved
        shutil.rmtree(self.tmp, ignore_errors=True)

    def left(self):
        return sorted(p.name for p in self.tmp.iterdir())

    def test_a_pretest_removes_its_folder(self):
        rep = grammar.pretest(MONEY, ROOT)
        self.assertGreater(rep["rules"], 0)
        self.assertIsNone(rep["build"])
        self.assertEqual(self.left(), [])

    def test_a_kept_pretest_keeps_its_folder(self):
        keep = self.tmp / "kept"
        rep = grammar.pretest(MONEY, ROOT, keep)
        self.assertEqual(rep["build"], str(keep))
        self.assertTrue((keep / "GraceLex.pgf").exists())
        self.assertEqual(self.left(), ["kept"])

    def test_a_refused_pretest_removes_its_folder(self):
        real = grammar.build

        def refused(page, root, out, *a, **k):
            (out / "half.gf").write_text("", encoding="utf-8")
            raise SystemExit("gf -make failed")
        grammar.build = refused
        try:
            with self.assertRaises(SystemExit):
                grammar.pretest(MONEY, ROOT)
        finally:
            grammar.build = real
        self.assertEqual(self.left(), [])

    def test_a_tree_removes_its_folder(self):
        label = grammar.ir.parse(MONEY, ROOT)["rules"][0]["label"]
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(grammar.main(["grammar.py", "tree", str(MONEY.relative_to(ROOT)), label]), 0)
        self.assertIn(label, json.loads(out.getvalue()))
        self.assertEqual(self.left(), [])


class Printer(unittest.TestCase):
    """tools/grammar/printer.py: a rule's sentence written back from its tree (unit `grammar: one meaning has one wording,
    on List alone`)."""

    def back(self, text):
        return printer.detokenize(grammar.tokenize(text), printer.act_opened(text))

    def test_the_laws_give_the_sentence_back(self):
        for text in ["The atom MUST identify a list by the list's list id.",
                     "IF no list EXISTS for the list id THEN [Rename List] MUST answer unknown-list.",
                     "[Add] MUST answer PER Execution Contract Logic confinement 9.",
                     "A list's author MUST NOT change between two versions of the list (Invariant 2.1, List 5).",
                     "An auditor MUST find no two list records sharing a list id (Identity 4, Invariant 1.1)."]:
            self.assertEqual(self.back(text), text)

    def test_a_bracket_marker_and_a_code_span_keep_their_spaces(self):
        self.assertEqual(self.back("[Rename List] MUST answer `no expiry`."), "[Rename List] MUST answer `no expiry`.")

    def test_a_comma_at_the_edge_of_a_phrase_is_not_written(self):
        # Money Check 8.1 as written: the comma after the act separates nothing (law 4)
        self.assertEqual(self.back("The check MUST find, the sum."), "The check MUST find the sum.")

    def test_the_comma_that_ends_the_act_stands_where_the_object_is_set_off(self):
        # List Check 1.4: `MUST find, across ..., the list id` reads as one phrase and a stray comma without the first (step 4)
        text = "An auditor MUST find, across two versions of a list whose names differ, the list id unchanged (Invariant 2.1, List 5)."
        self.assertEqual(self.back(text), text)
        # a verb and its preposition with no comma later in the object are one phrase (299 rules of the atoms)
        self.assertEqual(self.back("[Add] MUST write to the list (Operation 1, Operation 2)."), "[Add] MUST write to the list (Operation 1, Operation 2).")
        # a comma the page did not write after the act is not added, a preposition and a list after it notwithstanding
        for text in ["EVERY step MUST stand in EXACTLY ONE OF pending, approved, rejected, withdrawn.",
                     "The deployment MUST supply at the seam, for each [Add] call, an id (Operation 1)."]:
            self.assertEqual(self.back(text), text)

    @unittest.skipUnless(gf_found(), "gf not found")
    def test_list_prints_as_it_is_written(self):
        self.assertEqual(printer.table(ROOT / "library" / "atoms" / "list.idd", ROOT), [])


class Locks(unittest.TestCase):
    """tools/grammar/locks.py: the three locks counted, and no page's count may rise (unit `tooling: the grammar's three locks are
    counted, and no page's count may rise`)."""

    BASE = {"print back": 3, "said or listed": 5, "silent": 0, "closed words": 2}

    def test_a_count_that_rose_is_named(self):
        self.assertEqual(locks.rose({"print back": 4, "said or listed": 5, "silent": 0, "closed words": 2}, self.BASE), ["print back"])
        self.assertEqual(locks.rose({"print back": 3, "said or listed": 6, "silent": 1, "closed words": 3}, self.BASE),
                         ["said or listed", "silent", "closed words"])

    def test_a_count_that_held_or_fell_is_no_rise(self):
        self.assertEqual(locks.rose({"print back": 3, "said or listed": 5, "silent": 0, "closed words": 2}, self.BASE), [])
        self.assertEqual(locks.rose({"print back": 0, "said or listed": 0, "silent": 0, "closed words": 0}, self.BASE), [])

    def test_a_new_page_and_a_page_with_no_proof_folder_have_nothing_to_rise_from(self):
        self.assertEqual(locks.rose({"print back": 9, "said or listed": 9, "silent": 9, "closed words": 9}, None), [])
        self.assertEqual(locks.rose({"print back": 3, "said or listed": None, "silent": None, "closed words": 2},
                                    {**self.BASE, "said or listed": None, "silent": None}), [])

    def test_the_closed_words_are_those_only_the_dictionary_supplied(self):
        toks = {"Operation 1": ["the", "list", "committed", "back"], "Check 2": ["committed", "real"]}
        lex = {"the": "function words", "list": "page", "committed": "DictEng", "back": "DictEng", "real": "shared-vocabulary.md"}
        self.assertEqual(locks.closed_words(toks, lex), {"back": ["Operation 1"], "committed": ["Operation 1", "Check 2"]})

    def test_the_baseline_reads_a_line_a_page_and_leaves_the_total_out(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "tools" / "grammar").mkdir(parents=True)
            (root / "tools" / "grammar" / "locks.tsv").write_text(
                "atom\trules\tprint back\tsaid or listed\tsilent\tclosed words\nlist\t40\t0\t0\t0\t5\nmoney\t30\t2\t\t\t4\ntotal\t70\t2\t0\t0\t9\n",
                encoding="utf-8")
            base = locks.baseline(root)
            self.assertEqual(sorted(base), ["list", "money"])
            self.assertEqual(base["money"], {"rules": 30, "print back": 2, "said or listed": None, "silent": None, "closed words": 4})
            self.assertEqual(locks.totals(root)["print back"], 2)
            self.assertEqual(locks.totals(root)["atoms with a proof folder"], 1)

    @unittest.skipUnless(gf_found(), "gf not found")
    def test_the_pretest_prints_the_counts_beside_main_and_fails_where_one_rose(self):
        page = ROOT / "library" / "atoms" / "list.idd"
        rep = grammar.pretest(page, ROOT)
        self.assertEqual(set(RISING := ("print back", "said or listed", "silent", "closed words")) - set(rep["locks"]), set())
        self.assertEqual(rep["locks"]["rose"], [])
        # the baseline a page's count has risen above: the same page against a file that says it had one fewer closed word
        with tempfile.TemporaryDirectory() as d:
            fake = Path(d) / "tools" / "grammar"
            fake.mkdir(parents=True)
            (fake / "locks.tsv").write_text("atom\trules\tprint back\tsaid or listed\tsilent\tclosed words\nlist\t40\t0\t0\t0\t%d\n"
                                            % (rep["locks"]["closed words"] - 1), encoding="utf-8")
            self.assertEqual(locks.rose(rep["locks"], locks.baseline(Path(d))["list"]), ["closed words"])


if __name__ == "__main__":
    unittest.main()
