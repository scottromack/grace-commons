#!/usr/bin/env python3
"""Tests for shape_measure.py, Shared Todo's measure (unit `tooling: Shared Todo's measure`): a fixture page for each
of its seven lines, written into a temporary tree, and the twin fixture against the library as it stands.

    python3 tools/grace/test_shape_measure.py
"""
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import shape_measure as M  # noqa: E402


def atom_page(title: str, terms: dict, rules: list[str], status: str = "done",
              gate: str = "Final Critique 1, a delta round, frozen at abcdef12 — foundational count 0, clean") -> str:
    body = [f"---\ntitle: {title}\n---\n\n# {title}\n\n## Summary\n\n{title} is a fixture.\n\n## Structure\n"]
    body += [f"Term {n}: {d}\n" for n, d in terms.items()]
    body += ["```", *rules, "```", "", "## Status", "", f"`{status} — 2026-12-01` — see the Ledger.", "", "```",
             f"status: {status} — 2026-12-01", f"last gate: 2026-12-01 — {gate}", "```", ""]
    return "\n".join(body)


def tree(files: dict) -> Path:
    root = Path(tempfile.mkdtemp())
    for rel, text in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(textwrap.dedent(text) if text.startswith("\n") else text, encoding="utf-8")
    return root


APP = """
    # Shared Todo as an app

    ## Atoms

    - **[Alpha](../../atoms/alpha.idd)** — the first.
    - **[Beta](../../atoms/beta.idd)** — the second.
    - **[alpha again](../../atoms/alpha.idd)** — a second instance.

    ## Bonds

    ```
    App permission 1: The app MUST gate add widget on the scope `author`.
    App check 2: The deployment MUST declare the widget cap as 5.
    App answer 3: Read widgets MUST answer every widget.
    App check 9: A new rule no kind holds.
    ```
    """

DATA = """
    ## Kinds
    GATE: P1
    SETTING: C2
    READ: A3 C4

    ## Ruled pairs
    xa | xb: two, they differ by who acts

    ## Ruled shapes
    the atom must keep a n: a reason

    ## Stays
    app/app.ts import ./host.js: host — the host's machine
    app/app.ts glue: host — generic
    app/app.ts edge: outside — runs outside every app action
    app/app.ts gone: host — no longer declared
    store/runner.ts *: host — the one machine
    """


class Lines(unittest.TestCase):
    def test_twenty_and_line_1_rules_by_kind(self):
        root = tree({str(M.APP): APP, "data.txt": DATA})
        self.assertEqual(M.twenty(root), ["alpha", "beta"])  # an atom used twice counts once
        r = M.app_rules(root, M.read_data(root / "data.txt"))
        self.assertEqual(r["total"], 4)
        by = {row["kind"]: row["rules"] for row in r["rows"]}
        self.assertEqual(by, {"GATE": ["P1"], "SETTING": ["C2"], "READ": ["A3"]})  # C4 left the page: not counted
        self.assertEqual(r["unsorted"], ["C9"])
        self.assertEqual(r["gap"], 3)  # GATE 1 + READ 1 + the unsorted 1; SETTING is the target

    def test_a_theorem_over_the_printed_function_counts(self):
        stmts = "\n".join(f"Definition {n} : Prop :=\n  True." for n in ("a", "b", "c"))
        proofs = textwrap.dedent("""
            Theorem a_holds : alpha_statements.a grace.alpha_service.make. Proof. exact I. Qed.
            Theorem b_holds : ~ b wrongMake. Proof. intro H. exact I. Qed.
            """)
        root = tree({"demos/todo/alpha/proof/alpha_statements.v": stmts, "demos/todo/alpha/proof/alpha_refusals.v": proofs})
        r = M.proof_status(root / "demos/todo/alpha/proof", "alpha")
        self.assertEqual((r["own"] + r["form"], r["false"], r["open"]), (1, [], ["b", "c"]))

    def test_line_2_statements_and_proofs(self):
        stmts = "\n".join(f"Definition {n} : Prop :=\n  True." for n in ("a", "b", "c", "d", "e"))
        proofs = textwrap.dedent("""
            Theorem a_holds : alpha_statements.a. Proof. refusal_form. Qed.
            Theorem b_holds : b.
            Proof.
              intros. destruct x; auto.
            Qed.
            Theorem c_not_kept :
              (exists a b : nat, a < b) -> ~ alpha_statements.c.
            Proof. intro H. exact I. Qed.
            Theorem d_holds : d. Proof. admit. Admitted.
            Lemma helper : forall n, n = n. Proof. reflexivity. Qed.
            """)
        root = tree({"demos/todo/alpha/proof/alpha_statements.v": stmts, "demos/todo/alpha/proof/alpha_refusals.v": proofs,
                     "demos/todo/alpha/proof/checks/alpha_gen.v": "(* QuickChick *)"})
        refusals = {"unstated": [{"label": "Operation 7", "why": "no form"}], "others": [
            {"label": "Operation 8", "form": "several obligations"}], "kept_unstated": [
            {"label": "Invariant 2.1", "why": "a rule between two versions of the records (a transition), not about one read"}]}
        st = M.statements(root, ["alpha", "beta"], run=lambda *_: refusals)
        a, b = st["rows"]
        self.assertEqual((a["generated"], a["form"], a["own"], a["false"], a["open"]), (5, 1, 1, ["c"], ["d", "e"]))
        self.assertTrue(a["quickchick"])
        self.assertEqual([u["label"] for u in a["refused"]], ["Operation 7", "Invariant 2.1", "Operation 8"])
        self.assertIn("several obligations", a["refused"][2]["why"])
        self.assertTrue(b["none"])
        self.assertEqual(st["total"]["no statements"], ["beta"])
        self.assertEqual((st["total"]["open"], st["total"]["false"], st["total"]["refused"]), (2, 1, 3))

    def test_line_3_twins_and_shapes(self):
        twin = ["Operation 1: IF the {n} EQUALS blank THEN [Add {N}] MUST answer invalid-{n}.",
                "Operation 2: [Add {N}] MUST stand the {n} kept.", "Operation 3: The atom MUST keep a {n} (Bonds Key 1).",
                "Operation 4: [Read {N}] MUST answer every {n} in the order of its addition instant."]
        files = {}
        for slug, noun in (("xa", "apple"), ("xb", "pear"), ("ya", "plum"), ("yb", "fig")):
            files[f"library/atoms/{slug}.idd"] = atom_page(slug.upper(), {noun: "a fixture noun."},
                                                       [t.format(n=noun, N=noun.title()) for t in twin])
        for slug in ("za", "zb", "zc", "zd", "ze", "zf", "zg"):
            files[f"library/atoms/{slug}.idd"] = atom_page(slug.upper(), {}, [f"Rule 1: The {slug} MUST hum {slug}."])
        files["library/atoms/delegation.idd"] = atom_page("Delegation", {}, ["Rule 1: A grant MUST name a client."])
        files["library/atoms/registered-client.idd"] = atom_page("Registered Client", {}, ["Rule 1: A pairing MUST hold."])
        root = tree(files)
        data = M.read_data(tree({"d.txt": DATA}) / "d.txt")
        w = M.twins(root, ["xa", "xb", "ya", "za", "delegation", "registered-client"], data)
        self.assertGreater(w["threshold"], w["must_not"])
        got = {(p["a"], p["b"]) for p in w["pairs"]}
        self.assertEqual(got, {("xa", "xb"), ("xa", "ya"), ("xb", "ya")})
        self.assertEqual({(p["a"], p["b"]) for p in w["open_pairs"]}, {("xa", "ya"), ("xb", "ya")})  # xa | xb ruled
        self.assertEqual(len(next(p for p in w["pairs"] if p["b"] == "xb")["same"]), 4)
        shared = {s["shape"]: s for s in w["shared"]}
        self.assertIn("if the n equals blank then [a] must answer invalid-n", shared)
        self.assertTrue(shared["the atom must keep a n"]["home"])  # it cites Bonds
        self.assertNotIn("the atom must keep a n", {s["shape"] for s in w["open_shapes"]})
        self.assertIn("[a] must stand the n kept", {s["shape"] for s in w["open_shapes"]})

    def test_line_3_the_fixture_pair_on_the_library(self):
        """The known repeat scores above the pair it must not report, on the library as it stands."""
        lib = M.library_shapes(M.ROOT)
        w = M.twins(M.ROOT, ["delegation", "registered-client", "favorite", "reaction"], M.read_data(), lib=lib)
        self.assertGreater(w["threshold"], w["must_not"])
        self.assertNotIn(("delegation", "registered-client"), {(p["a"], p["b"]) for p in w["pairs"]})

    def test_line_4_bonds_and_rules_over_time(self):
        bonds = "# Bonds\n\n| Kind | What it is | What it cannot say |\n|---|---|---|\n| lock | one holder | x |\n" \
                "| key | a value | y |\n\n## Status\n"
        root = tree({str(M.BONDS): bonds, "demos/todo/app/proof/bond_key.v": "Theorem k : True. Proof. exact I. Qed.",
                     "demos/todo/app/proof/bond_lock.v": "Theorem l : True. Proof. Admitted.",
                     "library/atoms/alpha.idd": atom_page("Alpha", {}, [
                         "Lease 1: A widget MUST end WITHIN the widget life.",
                         "Check 2: The render MUST keep the words until the reply.",
                         "Operation 3: [Add] MUST answer ok."])})
        kinds = M.bond_kinds(root)
        self.assertEqual(kinds, ["lock", "key"])
        self.assertEqual(M.bond_proofs(root, kinds), {"lock": [], "key": ["demos/todo/app/proof/bond_key.v"]})
        st = {"rows": [{"atom": "alpha", "json": {"kept_unstated": [
            {"label": "Invariant 1.2", "why": "a rule about the calls made or the records once held (a history), not about one read"},
            {"label": "Invariant 4", "why": "a form the invariant form does not read"}]}}]}
        t = M.over_time(root, ["alpha"], st)
        self.assertEqual([(x["label"], x["kind"]) for x in t["run"]], [("Invariant 1.2", "history")])
        self.assertEqual([x["label"] for x in t["clock"]], ["Lease 1", "Check 2"])
        self.assertIn("scheduled legs", t["clock"][0]["block"])
        self.assertTrue(all(x["block"] for x in t["run"] + t["clock"]))

    def test_line_5_pages_read_on_final_text(self):
        root = tree({})
        rules = ["Operation 1: [Add] MUST answer ok."]
        git = lambda *a: subprocess.run(["git", *a], cwd=root, check=True, capture_output=True, text=True).stdout
        git("init", "-q")
        git("config", "user.email", "fixture@example.invalid")
        git("config", "user.name", "fixture")
        names = ("alpha", "beta", "gamma")
        for n in names:
            (root / f"library/atoms/{n}.idd").parent.mkdir(parents=True, exist_ok=True)
            (root / f"library/atoms/{n}.idd").write_text(atom_page(n.title(), {}, rules), encoding="utf-8")
        (root / M.APP).parent.mkdir(parents=True, exist_ok=True)
        (root / M.APP).write_text(atom_page("App", {}, rules, status="doing"), encoding="utf-8")
        (root / M.BONDS).write_text("# Bonds\n\n## Status\n\n`doing` — reopened. The last round: Final Critique 2, a "
                                    "full round, frozen at abcdef12, foundational count 1, cured.\n", encoding="utf-8")
        git("add", "-A")
        git("commit", "-qm", "freeze")
        frozen = git("rev-parse", "HEAD").strip()
        for n in names:  # the settle: the Status names the round
            gate = f"Final Critique 1, a delta round, frozen at {frozen} — foundational count 0, clean"
            (root / f"library/atoms/{n}.idd").write_text(atom_page(n.title(), {}, rules, gate=gate), encoding="utf-8")
        git("commit", "-qam", "settle")
        (root / "library/atoms/beta.idd").write_text(atom_page("Beta", {}, ["Operation 1: [Add] MUST answer done."],
                                                               gate=gate), encoding="utf-8")
        git("commit", "-qam", "a rule changes after the round")
        (root / "library/atoms/gamma.idd").write_text(atom_page("Gamma", {}, rules, gate=gate) + "\nA note.\n",
                                                      encoding="utf-8")
        git("commit", "-qam", "prose only")
        pg = M.pages_read(root, list(names))
        got = {r["page"]: (r["grounded"], r["final"]) for r in pg["rows"]}
        self.assertEqual(got["library/atoms/alpha.idd"], (True, True))
        self.assertEqual(got["library/atoms/beta.idd"], (True, False))
        self.assertEqual(got["library/atoms/gamma.idd"], (True, True))  # its rules are unchanged
        self.assertFalse(got[str(M.APP)][0])
        self.assertEqual(pg["of"], 5)
        self.assertEqual(pg["read"], ["library/atoms/alpha.idd", "library/atoms/gamma.idd"])
        self.assertIn("not clean", next(r for r in pg["rows"] if r["page"] == str(M.BONDS))["why"])

    def test_line_6_joining_lines(self):
        app = textwrap.dedent("""\
            // the app's interpreter
            import { host } from "./host.js";
            import * as alpha from "../alpha/gen/alpha_service.js";

            /* a block
               comment */
            const glue = (x: number) =>
              x + 1;
            export async function act(a: string) {
              // a comment inside
              return a;
            }
            export function edge() {
              return 1;
            }
            """)
        root = tree({"app/app.ts": app, "store/runner.ts": "export const run = 1;\n\nexport const runApp = 2;\n",
                     "app/gen/flow.ts": "export const flows = {};\n", "d.txt": DATA})
        j = M.join_lines(root, M.read_data(root / "d.txt"), ("app/app.ts", "store/runner.ts", "app/gen/flow.ts"))
        a, r, g = j["rows"]
        self.assertEqual(a["code"], 10)
        self.assertEqual(a["host"], 3)  # the host import and glue's two lines
        self.assertEqual(a["join"], 4)  # alpha's import and act's three code lines
        self.assertEqual(a["stays"], [{"decl": "edge", "lines": 3, "why": "runs outside every app action"}])
        self.assertEqual(a["unknown"], ["gone"])
        self.assertEqual((r["host"], r["join"]), (2, 0))
        self.assertTrue(g["printed"])
        self.assertEqual((j["join"], j["stays"]), (4, 3))

    def test_line_7_settings(self):
        root = tree({"library/atoms/alpha.idd": atom_page("Alpha", {
            "widget cap": "the bound on a widget's length; 5 code points where a deployment declares none.",
            "widget life": "how long a widget lasts, a whole number of seconds no less than 1.",
            "mode": "the mode the deployment picks."}, [
            "Capability requirement 1: The deployment MAY declare the widget cap PER Execution Contract Input 2.",
            "Capability requirement 2: The deployment MAY declare the widget life.",
            "Capability requirement 3: The deployment MAY declare the mode.",
            "Capability requirement 4: The deployment MUST NOT declare a mode ONLY IF it is blank."])})
        s = M.settings(root, ["alpha"])
        got = {r["setting"]: (r["bounds"], r["default"]) for r in s["rows"]}
        self.assertEqual(got, {"widget cap": (True, True), "widget life": (True, False), "mode": (True, False)})
        self.assertEqual(s["both"], 1)

    def test_line_7_a_setting_said_another_way(self):
        # unit `tooling: the shape check`, step 3: a setting said another way is a setting and a finding, not no setting
        root = tree({"library/atoms/alpha.idd": atom_page("Alpha", {
            "card cap": "the largest card; 500 where a deployment declares none.",
            "registry": "the deployment's declared map from a type to a function.",
            "now": "the deployment's clock reading at the call, as Execution Contract Logic confinement 11 declares it.",
            "validity": "the duration the deployment declares for a type, which EXCEEDS zero.",
            "holding rule": "one-per-item | one-of-each, how many a person holds; one-per-item where a deployment declares none.",
            "limit": "the most a widget holds, or `unbounded`; 5 where a deployment declares none."}, [
            "Capability requirement 1: The deployment MAY supply the card cap ONLY IF the card cap IS IN the positive amounts PER Execution Contract Input 2.",
            "Capability requirement 2: The deployment MUST supply the registry at the seam.",
            "Capability requirement 3: The deployment MUST supply now at the seam.",
            "Capability requirement 4: The deployment MUST declare the validity PER type.",
            "Capability requirement 5: The deployment MAY declare a bound and the bound's measure PER Execution Contract Input 2.",
            "Capability requirement 6: The deployment MAY declare the holding rule PER Execution Contract Input 2.",
            "Capability requirement 7: The deployment MAY declare the limit (Term limit).",
            "Operation 1: IF the holding rule EQUALS one-per-item THEN [React] MUST stand EVERY rival in withdrawn.",
            "Capability requirement 8: IF a member of the holding rule EQUALS blank THEN the deployment MUST NOT declare the holding rule."])})
        s = M.settings(root, ["alpha"])
        got = {r["setting"]: (r["form"], r["why"]) for r in s["rows"]}
        self.assertEqual(got, {"card cap": ("another way", "`MAY supply`"), "registry": ("another way", "`MUST supply`"),
                               "bound and the bound's measure": ("another way", "names two things"),
                               "holding rule": ("declare", ""), "limit": ("declare", "")})   # now is no setting
        self.assertEqual([(r["setting"], r["form"]) for r in s["required"]], [("validity", "required")])
        self.assertEqual((s["another_way"], s["both"]), (3, 1))   # the limit's rule names no bound
        by = {r["setting"]: r for r in s["rows"]}
        self.assertEqual(by["holding rule"]["switches"], ["Operation 1"])   # a bound on its members is no condition
        self.assertEqual(by["limit"]["none_value"], "`unbounded`")
        self.assertIsNone(by["card cap"]["none_value"])

    def test_line_7_the_app_settings_table(self):
        # unit `build: the join is printed in join.md's order`, step 7: a row whose setting no atom declares and a row
        # outside its bound each print as a finding; a row the tool cannot read is not read, never passed
        app = textwrap.dedent(APP) + textwrap.dedent("""
            The settings table: what the app has the deployment declare.

            | Atom | Setting | Value |
            |---|---|---|
            | Alpha | widget cap | 5 |
            | Alpha | gadget | 3 |
            | Alpha | widget life | 0 seconds |
            | Alpha | widget life | `unbounded` |
            | Alpha | widget cap | many |
            | Alpha | mode | `fast` |
            | Alpha | mode | `slow` |
            | Alpha | default validity of `link` | 60 seconds |
            | Gamma | widget cap | 5 |
            """)
        root = tree({"library/apps/shared-todo/index.md": app,
                     "library/atoms/alpha.idd": atom_page("Alpha", {
                         "widget cap": "the bound on a widget's length, no more than 10; 5 where a deployment declares none.",
                         "widget life": "how long a widget lasts, a whole number of seconds no less than 1.",
                         "mode": "`fast` | `safe` — the mode the deployment picks.",
                         "default validity": "the duration the deployment declares for a type, which EXCEEDS zero."}, [
                         "Capability requirement 1: The deployment MAY declare the widget cap PER Execution Contract Input 2.",
                         "Capability requirement 2: The deployment MAY declare the widget life.",
                         "Capability requirement 3: The deployment MAY declare the mode.",
                         "Capability requirement 4: The deployment MUST declare the default validity PER type."])})
        a = M.app_settings(root)
        self.assertTrue(a["table"])
        found = {}
        for f in a["findings"]:
            found[f["row"]] = found.get(f["row"], "") + f["why"] + "; "
        self.assertEqual(sorted(found), ["Alpha | gadget", "Alpha | mode", "Alpha | widget life", "Gamma | widget cap"])
        self.assertIn("no rule of Alpha's page declares the gadget", found["Alpha | gadget"])
        self.assertIn("outside the bound", found["Alpha | widget life"])
        self.assertIn("`unbounded` means none, never or unbounded", found["Alpha | widget life"])
        self.assertIn("slow is none of the names", found["Alpha | mode"])
        self.assertEqual([f["row"] for f in a["not_read"]], ["Alpha | widget cap"])
        self.assertEqual(a["read"], ["Alpha | widget cap", "Alpha | mode", "Alpha | default validity of `link`"])
        # `unbounded` is a finding too, and the second widget life row's: two findings under one row's name
        self.assertEqual(sum(1 for f in a["findings"] if f["row"] == "Alpha | widget life"), 2)

    def test_render_marks_each_line(self):
        self.assertEqual(M.gap(0, 0), "at target")
        self.assertEqual(M.gap(3, 0), "gap 3")
        self.assertEqual(M.gap(2, 7, True), "gap 5")
        self.assertEqual(M.gap(7, 7, True), "at target")


if __name__ == "__main__":
    unittest.main()
