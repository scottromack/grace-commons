#!/usr/bin/env python3
"""derive_bonds.py (unit `proof: Shared Todo's bonds derived from its atoms alone`): an app's bonds derived from the
atoms its page lists, their need and offer lines and the shared vocabulary, never from the page's bond lines; each
need sorted exact, ambiguous or unmet, what would decide an ambiguous one, the cycle check, and the comparison with
the page's bond lines."""
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import derive_bonds as db  # noqa: E402

BONDS = """# Bonds

Term key need fields: key, the value; pairs, the records; on end, the action.

Term key offer fields: key, the value; carried by, the records; ends, the actions; calls, the read.

Term follow-up need fields: runs, the action; takes, the values.

Term follow-up offer fields: after, the action; answering, the answers; carries, the values.
"""

VOCABULARY = """# Shared vocabulary

Term declaration type: opaque | duration.

Term task id: opaque — a task.

Term list id: opaque — a list.

Term actor id: opaque — an actor.
"""

READ = "```\nread_it(an_id)\n  answers it\n  refuses not-known\n```\n\n"


def atom(title: str, body: str) -> str:
    return f"---\ntitle: {title}\n---\n\n# {title}\n\n{READ}{body}"


ATOMS = {
    "task": atom("Task", "Term need key: key list id; pairs tasks.\n\nTerm offer key: key task id; carried by tasks; calls Read It.\n"),
    "list": atom("List", "Term need key: key actor id; pairs lists.\n\nTerm offer key: key list id; carried by lists; calls Read It.\n"),
    "actor": atom("Actor", "Term offer key: key actor id; carried by actors; calls Read It.\n"),
    "due": atom("Due", "Term need key: key opaque; pairs dues.\n"),
    "heart": atom("Heart", "Term need key: key actor id; pairs hearts.\n\nTerm need key: key opaque; pairs hearts.\n"),
    "after": atom("After", "Term need follow-up: runs Read It; takes actor id.\n"),
}

APP = """---
title: Little
---

# Little

## Atoms

- **[Task](../../atoms/task.md)** — tasks.
- **[List](../../atoms/list.md)** — lists.
- **[Actor](../../atoms/actor.md)** — actors.
- **[Due](../../atoms/due.md)** — due days.
- **[Heart](../../atoms/heart.md)** — hearts.
- **[After](../../atoms/after.md)** — a follow-up with nothing to follow.

The [Stray](../../atoms/stray.md) atom named in prose is no atom of the app.

## Bonds

Term need key: key task id; pairs nothing.

```
Bond instance 1: Task's key offer of task id MUST serve Due's key need that pairs dues (Bonds Bond 7).
Bond instance 2: Task's key offer of task id MUST serve Heart's key need that pairs hearts (Bonds Bond 7).
```

## Glue
"""

CONNECTIONS = """# Little: connections

## Edges

| From | To | Kind | Word | Drawn as |
|---|---|---|---|---|
| Task | List | key | list id | arrow |
| List | Actor | key | actor id | tag |
| Heart | Actor | key | actor id | tag |
| List | Task | key | task id | arrow |
| Due | Task | key | task id | bond instance 1 |
| Heart | — | glue | mark (bond candidate) | tag |
"""


class DeriveTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        (self.root / "library" / "atoms").mkdir(parents=True)
        (self.root / "library" / "apps" / "little").mkdir(parents=True)
        (self.root / "library" / "compositions").mkdir(parents=True)
        (self.root / "library" / "bonds.md").write_text(BONDS)
        (self.root / "library" / "shared-vocabulary.md").write_text(VOCABULARY)
        for name, text in ATOMS.items():
            self.write_atom(name, text)
        self.write_atom("stray", atom("Stray", "Term offer key: key task id; carried by strays; calls Read It.\n"))
        self.page = self.root / "library" / "apps" / "little" / "index.md"
        self.page.write_text(APP)
        (self.page.parent / "connections.md").write_text(CONNECTIONS)

    def write_atom(self, name: str, text: str) -> None:
        (self.root / "library" / "atoms" / f"{name}.md").write_text(text)

    def derive(self):
        return db.derive(self.page, self.root)

    def sorts(self, d=None):
        d = d or self.derive()
        return {db.describe(n["line"], n["atom"]): n["sort"] for n in d["needs"]}

    def test_the_atom_list_is_the_bullets_of_the_atoms_section(self):
        names = [n for n, _ in db.atom_list(self.page)]
        self.assertEqual(names, ["Task", "List", "Actor", "Due", "Heart", "After"])

    def test_a_composition_reads_its_composes_section_and_the_compositions_it_names(self):
        inner = self.root / "library" / "compositions" / "inner.md"
        inner.write_text("# Inner\n\n## Composes\n\n- **[Task](../atoms/task.md)** — tasks.\n"
                         "- **[List](../atoms/list.md)** — lists.\n\n## Composition logic\n")
        outer = self.root / "library" / "compositions" / "outer.md"
        outer.write_text("# Outer\n\n## Composes\n\n- **[Inner](./inner.md)** — the substrate.\n"
                         "- **[Actor](../atoms/actor.md)** — actors.\n- **[List](../atoms/list.md)** — listed twice.\n")
        self.assertEqual([n for n, _ in db.atom_list(outer)], ["Task", "List", "Actor"])
        self.assertEqual(self.sorts(db.derive(outer, self.root)),
                         {"Task's key need of list id that pairs tasks": "exact",
                          "List's key need of actor id that pairs lists": "exact"})

    def test_a_page_with_no_atom_list_is_said_so(self):
        bare = self.root / "library" / "compositions" / "bare.md"
        bare.write_text("# Bare\n\n## What it is\n\nNo list.\n")
        self.assertIsNone(db.atom_list(bare))
        self.assertIsNone(db.derive(bare, self.root)["atoms"])
        with redirect_stdout(io.StringIO()):
            self.assertEqual(db.main(["derive_bonds.py", str(bare)]), 2)

    def test_each_need_is_sorted_exact_ambiguous_or_unmet(self):
        self.assertEqual(self.sorts(), {
            "Task's key need of list id that pairs tasks": "exact",
            "List's key need of actor id that pairs lists": "exact",
            "Due's key need of opaque that pairs dues": "ambiguous",
            "Heart's key need of actor id that pairs hearts": "exact",
            "Heart's key need of opaque that pairs hearts": "ambiguous",
            "After's follow-up need of Read It": "unmet, allowed",
        })
        self.write_atom("due", atom("Due", "Term need key: key task id; pairs dues.\n\nTerm need key: key list id; pairs others.\n"))
        self.write_atom("list", atom("List", "Term need key: key actor id; pairs lists.\n"))
        sorts = self.sorts()
        self.assertEqual(sorts["Due's key need of task id that pairs dues"], "exact")
        self.assertEqual(sorts["Due's key need of list id that pairs others"], "unmet")

    def test_an_ambiguous_need_names_the_words_that_decide_it(self):
        due = next(n for n in self.derive()["needs"] if n["atom"] == "Due")
        self.assertEqual(sorted(db.describe(o, "") for o in due["offers"]),
                         sorted(["'s key offer of task id", "'s key offer of list id", "'s key offer of actor id"]))
        self.assertEqual([(d["field"], d["word"]) for d in due["deciders"]],
                         [("key", "actor id"), ("key", "list id"), ("key", "task id")])

    def test_the_derivation_reads_none_of_the_pages_bond_lines(self):
        before = json.dumps(db.as_json(self.derive()) | {"seconds": 0, "page": ""})
        self.page.write_text(APP.replace("Bond instance 1", "Bond instance 9").replace("Task's key offer", "List's key offer")
                             .replace("Term need key: key task id; pairs nothing.", "Term need key: key list id; pairs all."))
        (self.page.parent / "connections.md").unlink()
        after = json.dumps(db.as_json(self.derive()) | {"seconds": 0, "page": ""})
        self.assertEqual(before, after)

    def test_a_ring_of_needs_is_a_cycle_named_with_the_bond_that_closes_it(self):
        d = self.derive()
        self.assertEqual(d["cycles"], [])
        self.write_atom("actor", atom("Actor", "Term need key: key task id; pairs actors.\n\n"
                                      "Term offer key: key actor id; carried by actors; calls Read It.\n"))
        d = self.derive()
        self.assertEqual(len(d["cycles"]), 1)
        c = d["cycles"][0]
        self.assertEqual(c["atoms"], ["Actor", "List", "Task"])
        self.assertEqual(c["cycle"][0], c["cycle"][-1])
        self.assertEqual(len(c["cycle"]), 4)
        self.assertEqual(c["closed by"]["atom"], c["cycle"][0])
        self.assertTrue(all(len(step[2]) == 1 for step in c["bonds"]))
        self.assertIn("Over the exact bonds: a cycle through Actor, List, Task", db.report(d))

    def test_a_cycle_only_a_wrong_choice_closes_is_reported_apart(self):
        # Task needs an opaque value: served by Due's offer it would close Task -> Due -> Task
        self.write_atom("task", atom("Task", "Term need key: key list id; pairs tasks.\n\nTerm need key: key opaque; pairs links.\n\n"
                                     "Term offer key: key task id; carried by tasks; calls Read It.\n"))
        self.write_atom("due", atom("Due", "Term need key: key task id; pairs dues.\n\nTerm offer key: key actor id; carried by dues; calls Read It.\n"))
        d = self.derive()
        self.assertEqual(d["cycles"], [])
        self.assertTrue(d["cycles with every candidate"])
        self.assertIn("Over the exact bonds: no cycle.", db.report(d))
        self.assertIn("Over the exact bonds and every offer an ambiguous need meets: a cycle", db.report(d))

    def test_the_comparison_sorts_each_page_bond(self):
        d = self.derive()
        c = db.compare(d, self.page)
        rows = {r["page"]["text"].split(":")[0] if r["page"]["text"].startswith("Bond") else r["page"]["text"]: r
                for r in c["rows"]}
        self.assertEqual(rows["Bond instance 1"]["sort"], "ambiguous")
        self.assertIn("the page picks Task's key offer of task id of the 3 offers", rows["Bond instance 1"]["note"])
        # Heart has two key needs that pair hearts: the line names neither key, so it fits both, the known case
        self.assertIn("fits 2 needs of Heart", rows["Bond instance 2"]["note"])
        self.assertEqual(rows["Task -> List, key list id"]["sort"], "exact")
        self.assertEqual(rows["List -> Actor, key actor id"]["sort"], "exact")
        self.assertEqual(rows["List -> Task, key task id"]["sort"], "missed")
        self.assertNotIn("Heart -> —, glue mark (bond candidate)", rows)
        self.assertEqual([db.describe(n["line"], n["atom"]) for n in c["extra"]], [])
        (self.page.parent / "connections.md").write_text(CONNECTIONS.replace("| List | Actor | key | actor id | tag |\n", ""))
        c = db.compare(d, self.page)
        self.assertEqual([db.describe(n["line"], n["atom"]) for n in c["extra"]],
                         ["List's key need of actor id that pairs lists"])

    def test_the_report_and_the_json_carry_the_share_and_the_time(self):
        d = self.derive()
        text = db.report(d, db.compare(d, self.page))
        self.assertIn("Derived exactly: 3 of 6.", text)
        self.assertIn("Derivation time:", text)
        self.assertIn("Heart's key need of opaque that pairs hearts | ambiguous", text)
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(db.main(["derive_bonds.py", str(self.page), "--compare", "--json"]), 0)
        data = json.loads(out.getvalue())
        self.assertEqual(sum(1 for r in data["compared"]["rows"] if r["sort"] == "exact"), 3)
        self.assertIsInstance(data["seconds"], float)

    def test_an_atom_listed_twice_is_two_instances_each_with_its_own_needs(self):
        # unit `app: lists keep the person's order, a new list at the bottom` (bonds.md Term atom instance, Term
        # instance name): an app lists an atom twice under two instance names, and each instance's needs are its own
        self.page.write_text(APP.replace("- **[Due](../../atoms/due.md)** — due days.",
                                         "- **[first Due](../../atoms/due.md)** — due days.\n"
                                         "- **[second Due](../../atoms/due.md)** — due days again.")
                             .replace("Bond instance 1: Task's key offer of task id MUST serve Due's key need",
                                      "Bond instance 1: Task's key offer of task id MUST serve first Due's key need")
                             .replace("Bond instance 2: Task's key offer of task id MUST serve Heart's key need that pairs hearts",
                                      "Bond instance 3: List's key offer of list id MUST serve second Due's key need that pairs dues"
                                      " (Bonds Bond 7).\nBond instance 2: Task's key offer of task id MUST serve Heart's key need of opaque that pairs hearts"))
        names = [n for n, _ in db.atom_list(self.page)]
        self.assertEqual(names, ["Task", "List", "Actor", "first Due", "second Due", "Heart", "After"])
        d = self.derive()
        self.assertEqual(self.sorts(d)["first Due's key need of opaque that pairs dues"], "ambiguous")
        self.assertEqual(self.sorts(d)["second Due's key need of opaque that pairs dues"], "ambiguous")
        rows = {r["page"]["source"]: r for r in db.compare(d, self.page)["rows"]}
        self.assertEqual(rows["Bond instance 1"]["need"]["atom"], "first Due")
        self.assertEqual(rows["Bond instance 3"]["need"]["atom"], "second Due")
        self.assertIn("the page picks List's key offer of list id", rows["Bond instance 3"]["note"])
        self.assertIn("the page picks Task's key offer of task id", rows["Bond instance 1"]["note"])

    def test_describe_writes_the_instance_line_template_of_the_bonds_page(self):
        # unit `bonds: the prose cut to what a rule cannot say` (2026-12-10): bonds.md states the
        # form of a bond instance's need and offer as a template; describe's line for every bond line of every atom of
        # the library is held to it, so the page and the generator cannot drift apart
        import re
        root = Path(HERE).parents[1]
        text = (root / "library" / "bonds.md").read_text(encoding="utf-8")
        note = next(l for l in text.splitlines() if l.startswith("A bond instance names its need as"))
        templates = re.findall(r"`(<atom>'s <kind> (?:need|offer)[^`]*)`", note)
        self.assertEqual(len(templates), 2, note)

        def pattern(t):
            out = re.escape(t.replace(" [", "[ ")).replace(r"\[", "(?:").replace(r"\]", ")?")
            out = re.sub(r"<atom>'s", r".+?(?:'s|')", out)
            out = re.sub(r"<[a-z]+>", r"[^ ].*?", out)
            return re.compile("^" + out + "$")
        forms = [pattern(t) for t in templates]
        import check
        kinds = check.bond_kinds(root)
        seen = 0
        for path in sorted((root / "library" / "atoms").glob("*.idd")):
            title = re.search(r"^# (.+)$", path.read_text(encoding="utf-8"), re.M).group(1).strip()
            for b in check.bond_lines(path, kinds):
                line = db.describe(b, title)
                self.assertTrue(any(f.match(line) for f in forms), (path.name, line))
                seen += 1
        self.assertGreater(seen, 0)

    def test_name_line_follows_the_steps_of_term_bond_instance(self):
        # unit `bonds: the three churning ideas stated once` (2026-12-14): the six findings that named a bond
        # instance since 2026-12-11 (Final Critiques 18 to 24), each a case of the form
        import check
        kinds = {"key": {"need": ["key", "pairs", "on end"], "offer": ["key", "carried by", "ends", "calls"]},
                 "lock": {"need": ["key", "holder", "span", "calls", "arms", "writes"],
                           "offer": ["key", "holder", "span", "calls", "arms"]},
                 "follow-up": {"need": ["runs", "takes"], "offer": ["after", "answering", "carries"]}}

        def line(kind, side, **f):
            return {"kind": kind, "side": side, "fields": {k.replace("_", " "): v for k, v in f.items()}}

        # two follow-up offers of one atom (finding of 2026-12-12, the blind triage's O2): told apart by their after
        o1, o2 = (line("follow-up", "offer", after="Verify", answering={"ok"}, carries={"credential id"}),
                  line("follow-up", "offer", after="Reset", answering={"ok"}, carries={"credential id"}))
        self.assertEqual(db.name_line(o1, [o1, o2], "Credential", kinds), "Credential's follow-up offer of Verify")
        # the order of the fields is the bond kind's: two lock needs differing in holder and span are named by holder
        g1, g2 = (line("lock", "need", key="list id", holder="actor id", span="a minute"),
                  line("lock", "need", key="list id", holder="session id", span="an hour"))
        self.assertEqual(db.name_line(g2, [g1, g2], "Task", kinds), "Task's lock need of session id")
        # a field the named line leaves blank is written no <field>
        k1, k2 = (line("key", "need", key="list id", pairs={"tasks"}),
                  line("key", "need", key="list id", pairs={"tasks"}, on_end={"Delete List Tasks"}))
        self.assertEqual(db.name_line(k1, [k1, k2], "Task", kinds), "Task's key need of no on end that pairs tasks")
        # two key needs that pair different records are named by that pairs alone
        a, b = (line("key", "need", key="alpha", pairs={"R1"}), line("key", "need", key="beta", pairs={"R2"}))
        self.assertEqual(db.name_line(a, [a, b], "A", kinds), "A's key need that pairs R1")
        # two that pair the same records are named by the key word, and a key offer by the key it mints
        c, d = (line("key", "need", key="alpha", pairs={"R1"}), line("key", "need", key="beta", pairs={"R1"}))
        self.assertEqual(db.name_line(d, [c, d], "A", kinds), "A's key need of beta that pairs R1")
        m1, m2 = (line("key", "offer", key="task id"), line("key", "offer", key="list id"))
        self.assertEqual(db.name_line(m1, [m1, m2], "Task", kinds), "Task's key offer of task id")
        # an atom listed twice: the instance name stands for the atom, so two instances' lines read apart
        self.assertEqual(db.name_line(m1, [m1], "task Ordering", kinds), "task Ordering's key offer")
        # two lines of one kind that agree on every field name nothing apart: Bond 16 and Bond 17 bar them
        e1, e2 = line("key", "offer", key="task id"), line("key", "offer", key="task id")
        self.assertIsNone(db.name_line(e1, [e1, e2], "Task", kinds))

    def test_shared_todo_from_its_atoms_alone(self):
        root = Path(HERE).parents[1]
        page = root / "library" / "apps" / "shared-todo" / "index.md"
        d = db.derive(page)
        # unit `app: lists keep the person's order, a new list at the bottom`: seventeen atoms, Ordering listed twice,
        # as task Ordering and list Ordering, so eighteen atom instances;
        # Capability and Delegation joined (unit `app: Shared Todo's design session`, 2026-12-21), so twenty; Registered
        # Client joined (unit `atom: the assistant's sign-in is an atom`, 2026-12-23), so twenty-one
        self.assertEqual(len(d["atoms"]), 22)   # the Idempotency Result Memo joined (unit `app: a repeat after a lost answer makes no second list, agent or invitation`)
        self.assertEqual([n for n, _ in d["atoms"]].count("task Ordering"), 1)
        self.assertEqual([n for n, _ in d["atoms"]].count("list Ordering"), 1)
        c = db.compare(d, page)
        instances = [r for r in c["rows"] if r["page"]["source"].startswith("Bond instance")]
        # unit `vocabulary: every reference gets a kind — item and party` made
        # every need derive exactly; the list id's kind item (unit `app: lists keep the person's order`) makes the item
        # needs of both Ordering instances, Due Date and Favorite meet task id and list id, and each Ordering
        # instance's sequence need, keyed on opaque, meets every key offer: six bond instances, each picking one offer
        # the need meets, and the other 19 bonds derive exactly; Reaction's item need took Favorite's (unit `app: Shared
        # Todo's task row takes its date, its words in place, Take and Drop`, 2026-12-16); Capability's and Delegation's
        # four needs derive exactly too (unit `app: Shared Todo's design session`, 2026-12-21); Assignment's key need
        # reads the kind item since grace-commons 6d2e26e1, so it meets task id and list id and the page picks Task's
        # (Bond instance 11): seven bond instances, and the other 23 bonds derive exactly
        self.assertEqual(len(instances), 7)
        self.assertTrue(all(r["sort"] == "ambiguous" and "the page picks" in r["note"] for r in instances))
        self.assertEqual({r["need"]["atom"] for r in instances},
                         {"task Ordering", "list Ordering", "Due Date", "Reaction", "Assignment"})
        self.assertEqual(len(c["rows"]), 30)
        self.assertTrue(all(r["sort"] == "exact" for r in c["rows"] if r not in instances))
        self.assertEqual([r for r in c["rows"] if r["sort"] == "missed"], [])
        self.assertEqual(c["extra"], [])
        self.assertEqual(sum(1 for n in d["needs"] if n["sort"] == "ambiguous"), len(instances))
        self.assertEqual(d["cycles"], [])
        self.assertEqual(d["cycles with every candidate"], [])


if __name__ == "__main__":
    unittest.main()
