#!/usr/bin/env python3
"""The catalog (unit `tooling: the catalog`): catalog.py writes one entry per atom and per app from the bond
lines check.py parses, and draws the bond graph that heads library/graph.md."""
import os
import re
import sys
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import catalog  # noqa: E402
import check  # noqa: E402

ROOT = Path(HERE).resolve().parents[1]


class Catalog(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = catalog.corpus(ROOT)
        cls.text = catalog.catalog(ROOT, cls.data)

    def test_one_entry_per_atom(self):
        atoms = [p for p in check.pattern_files(ROOT) if p.parent.name == "atoms"]
        entries = re.findall(r"^\*\*\[[^\]]+\]\(\./atoms/([\w-]+)\.(?:md|idd)\)\*\*", self.text, re.M)
        self.assertEqual(entries, [p.stem for p in atoms])

    def test_mints_are_key_offers(self):
        self.assertIn("**[Task](./atoms/task.idd)**", self.text)
        task = self.text.split("**[Task](./atoms/task.idd)**", 1)[1].split("\n**[", 1)[0]
        self.assertIn("Mints task id.", task)
        self.assertIn("Needs key list id; key actor id; journal task events.", task)
        self.assertIn("Offers key task id.", task)

    def test_first_sentence(self):
        page = "## What it is\n\nA [Lease](./lease.md) holds a key. It ends.\n\n## Next\n"
        self.assertEqual(catalog.first_sentence(page), "A Lease holds a key.")
        self.assertEqual(catalog.first_sentence("## Summary\n\nIt asks *who?* Then it answers.\n"), "It asks *who?*")

    def test_app_entry_names_its_bond_instances(self):
        for app in self.data["apps"]:
            self.assertIn(f"(./apps/{app.parent.name}/index.md)", self.text)
        # the to-do app since Recoverable Invocation as an app was deleted (Scott 2026-11-28 7:51 AM Central)
        self.assertIn("- Session needs key credential id: met by Credential.", self.text)

    def test_bond_graph_edges(self):
        lines = catalog.bond_graph(ROOT, self.data)
        self.assertIn('  b1_task -->|"list id"| b1_list', lines)
        # an opaque key need (Ordering's) meets every key offer, so it is drawn as no arrow, and said once
        self.assertFalse(any(ln.startswith("  b1_ordering ") and '"opaque"' in ln for ln in lines))
        # unit `atoms: held references are key needs, the batch`: the sentence names every atom that holds one;
        # since unit `atom: Category, Comment, Reaction and Tag key their held reference on item` only Ordering's
        # second need does, and the four are drawn as arrows to the item offers
        said = [ln for ln in lines if "a key need typed opaque, which any atom that offers a key meets" in ln]
        self.assertEqual(len(said), 1)
        self.assertIn("Ordering", said[0])
        for name in ("Category", "Comment", "Reaction", "Tag"):
            self.assertNotIn(name, said[0])
        for slug in ("category", "comment", "reaction", "tag"):
            self.assertTrue(any(f"_{slug} -->|\"item\"|" in ln for ln in lines), slug)
        # unit `vocabulary: every reference gets a kind — item and party` (Scott 2026-12-08 10:16 AM Central): Due
        # Date, Favorite and Ordering key their item need on the kind item and Notification on party, so each is
        # drawn as an arrow to the atoms whose id is of that kind and none is said among the opaque needs
        for name in ("Due Date", "Favorite", "Notification"):
            self.assertNotIn(name, said[0])
        self.assertTrue(any(ln.startswith("  b") and "_ordering -->|\"item\"|" in ln and ln.endswith("_task") for ln in lines))
        # unit `app: lists keep the person's order, a new list at the bottom` (Scott 2026-12-08 3:48 PM Central, shape
        # A): Ordering's sequence need keys on opaque, so Ordering is said among the opaque needs again, and the list
        # id is an item, so Ordering's item need draws an arrow to List as well
        self.assertIn("Ordering", said[0])
        self.assertTrue(any(ln.startswith("  b") and "_ordering -->|\"item\"|" in ln and ln.endswith("_list") for ln in lines))
        # Actor Identity's actor id is a hub, drawn as a tag, so Notification's party arrow goes to Party Identity alone
        self.assertTrue(any("_notification -->|\"party\"|" in ln and ln.endswith("_party_identity") for ln in lines))

    def test_bond_graph_hubs_are_tags(self):
        v = catalog.bond_layers(self.data)
        hubs = {self.data["titles"][o] for o, _ in v["hubs"]}
        # Event Log's journal is no hub since Event Type, the 73rd atom (0e828b2e): its 12 needing atoms are under one in HUB_SHARE
        self.assertEqual(hubs, {"Actor Identity"})
        lines = catalog.bond_graph(ROOT, self.data)
        # no arrow points at a hub; the needing atoms carry its word as a tag
        # unit `audit trail: the residue` (2026-12-09): Event Log's follow-up offer is no hub, so Retention Window's
        # follow-up need draws an arrow to Event Log, labelled with the action it runs; the journal hub drew none
        # unit `new atom: Erasure Coordination, the smallest version` (129c3ab9): Erasure Coordination's key need on
        # event id meets Event Log's key offer, which only it needs and so is no hub, and draws the other arrow
        self.assertFalse(any("-->" in ln and ln.rstrip().endswith("_actor_identity") for ln in lines))
        to_log = [ln for ln in lines if "-->" in ln and ln.rstrip().endswith("_event_log")]
        self.assertTrue(to_log)
        # the journal, no hub since Event Type (0e828b2e), draws one arrow from each atom whose journal need it meets,
        # labelled with the records that need journals
        journal = {re.sub(r"\W", "_", p.stem): catalog.word(b) for p in self.data["atoms"] for b in self.data["lines"][p]
                   if b["side"] == "need" and b["kind"] == "journal"}
        self.assertIn('  b1_task -->|"task events"| b1_event_log', lines)
        for ln in to_log:
            m = re.search(r'_([a-z_]+) -->\|"([^"]+)"\|', ln)
            self.assertTrue(re.search(r'_retention_window -->\|"Place Under Retention"\|', ln)
                            or re.search(r'_erasure_coordination -->\|"event id"\|', ln)
                            or (m and journal.get(m.group(1)) == m.group(2)), ln)
        self.assertTrue(any(ln.startswith('  b1_task["Task<br/><small>actor id') for ln in lines))

    def test_bond_graph_leaves_out_stand_alones(self):
        v = catalog.bond_layers(self.data)
        lines = catalog.bond_graph(ROOT, self.data)
        page = "\n".join(lines)
        alone = {self.data["titles"][p] for p in v["alone"]}
        # an atom that needs nothing and that nothing needs (hub tags aside) is neither drawn nor listed
        self.assertIn("Money", alone)
        self.assertNotIn("(./atoms/money.idd)", page)
        self.assertFalse(any(ln.lstrip().startswith("b0_money") for ln in lines))
        # layer 0 holds only foundations: atoms some drawn atom's arrow reaches
        reached = {q for p in v["drawn"] for q, _ in v["arrows"][p]}
        for p in v["drawn"]:
            if v["layer"][p] == 0:
                self.assertIn(p, reached)

    def test_bond_graph_layers(self):
        v = catalog.bond_layers(self.data)
        by = {self.data["titles"][p]: k for p, k in v["layer"].items()}
        # an atom that needs nothing is layer 0; an atom is one deeper than the deepest atom it needs
        self.assertEqual(by["List"], 0)
        self.assertEqual(by["Task"], 1)
        self.assertEqual(by["Assignment"], 3)   # unit `bonds: a step id is an item, and Assignment's key need reads key item` (2026-12-26): its item need draws from Approval Step too
        for p, arrows in v["arrows"].items():
            for q, _ in arrows:
                self.assertGreater(v["layer"][p], v["layer"][q])

    def test_the_page_is_current(self):
        self.assertEqual((ROOT / "library" / "catalog.md").read_text(encoding="utf-8"), self.text)


class Connections(unittest.TestCase):
    """An app's connector diagram (unit `site: an app's connector diagram, generated — the to-do app first`,
    Scott 2026-11-27): drawn from the bond lines, never by hand."""

    def test_fixture_with_an_instance_and_a_glue_tag(self):
        aye, bee, cee, hub = (Path(f"/x/library/atoms/{n}.md") for n in ("aye", "bee", "cee", "hub"))

        def b(path, side, kind, line, **fields):
            return {"path": path, "side": side, "kind": kind, "line": line, "fields": fields}
        aye_task, cee_list, hub_actor = b(aye, "offer", "key", 9, key="task id"), b(cee, "offer", "key", 9, key="list id"), \
            b(hub, "offer", "key", 9, key="actor id")
        aye_needs_actor = b(aye, "need", "key", 5, key="actor id")
        bee_opaque, bee_list = b(bee, "need", "key", 5, key="opaque"), b(bee, "need", "key", 6, key="list id")
        lines = {aye: [aye_needs_actor, aye_task], bee: [bee_opaque, bee_list], cee: [cee_list], hub: [hub_actor]}
        meets = {(aye, 5): [hub_actor], (bee, 5): [aye_task, cee_list, hub_actor], (bee, 6): [cee_list]}
        titles = {aye: "Aye", bee: "Bee", cee: "Cee", hub: "Hub"}
        text = ("## Bonds\n\n```\nBond instance 1: Bee's key need that pairs entries MUST be served by Aye's key offer "
                "of task id (Bonds Bond 7).\n```\n\n## Glue\n\n```\nclaim: claim MUST be Bee's Assign whose assignee "
                "is the caller. {birth: bond candidate}\nlink: Aye's Add MUST be followed by Cee's Grant. "
                "{birth: bond candidate}\n```\n\n## Actions\n")
        c = catalog.app_connections(text, [aye, bee, cee, hub], lines, meets, titles, {(hub, 9)})
        c["own"] = []
        page = catalog.render_connections(c, "Fixture")
        # the one key need met by one plain offer is an arrow; the hub's is a tag; the ambiguous need is the instance's
        self.assertIn('  c_bee -->|"list id"| c_cee', page)
        self.assertIn('  c_aye["Aye<br/><small>actor id</small>"]', page)
        self.assertIn('  c_bee -->|"instance 1: task id"| c_aye', page)
        # the active form of the instance line draws the same page (unit `app: Todo's rules written in GRACE lang`)
        active = text.replace("Bee's key need that pairs entries MUST be served by Aye's key offer of task id",
                              "Aye's key offer of task id MUST serve Bee's key need that pairs entries")
        self.assertNotEqual(active, text)
        ca = catalog.app_connections(active, [aye, bee, cee, hub], lines, meets, titles, {(hub, 9)})
        ca["own"] = []
        self.assertEqual(catalog.render_connections(ca, "Fixture"), page)
        self.assertIn("  linkStyle 1 stroke:#e8a33d", page)
        # a glue line naming one atom is a tag on it; one naming two is a dashed arrow from the first
        self.assertIn('  c_bee["Bee<br/><small>glue: claim (bond candidate)</small>"]', page)
        self.assertIn('  c_aye -.->|"glue: link<br/>bond candidate"| c_cee', page)
        # the headline, the diagram's first line: the atoms used, and the instance and glue lines written
        self.assertIn("```mermaid\n---\ntitle: atomic weight 4 · lines written 3\n---\n", page)
        self.assertIn("**3 bonds**: 1 key arrow, 1 tag (actor id 1), and 1 bond instance. **2 glue lines**, which are "
                      "not bonds: claim, link.", page)
        self.assertIn("| Bee | — | glue | claim (bond candidate) | tag |", page)

    def test_the_todo_app_reproduces_its_hand_tally(self):
        page = catalog.connections_page(ROOT / "library" / "apps" / "shared-todo" / "index.md", catalog.corpus(ROOT))
        # unit `bonds: the follow-up bond kind, accept grants first` (2026-11-27): accept grants left the glue as the
        # follow-up bond, Permissions' Grant after Invitation's Accept, a green arrow
        # unit `composition: Login dissolved, the first dissolve` (2026-11-28): sign in left the glue as a follow-up
        # bond, Session's Issue after Credential's Verify, and Session pairs on Credential's credential id
        # unit `app: to-do, people sign up, sign in and leave by email` (0296fd00, 2026-11-30): Credential's actor id
        # tag, and the second bond instance, Notification on Actor Identity's actor id; atomic weight 13, 3 lines
        # unit `atoms: Dropped Connection split out of Contact Layer` (2026-11-30): the app picks Dropped Connection,
        # which has no bond line, so the bonds stand and the atomic weight is 14
        # unit `app: Shared Todo grows from Todo — sharing` (2026-12-07): Deletion Record waits for delete account's
        # module, and it has no bond line, so the bonds stand and the atomic weight is 13
        # unit `app: due dates, important, moving tasks and a completed view` (2026-12-07): Due Date, Favorite and
        # Calendar Time join; Bond instance 3 and 4 serve Due Date's and Favorite's opaque needs with Task's task id,
        # Favorite carries an actor id tag; 5 lines
        # unit `vocabulary: every reference gets a kind — item and party` (2026-12-08): the four needs key on item or
        # party and meet one offer each, so the four bond instances go: three key arrows to Task and Notification's
        # party tag; 1 line written, the glue line
        # unit `app: lists keep the person's order, a new list at the bottom` (2026-12-08): the list id is an item, so
        # the item needs of Due Date, Favorite and both Ordering instances meet task id and list id, and each Ordering
        # instance's sequence need, keyed on opaque, meets every key offer: six bond instances, orange arrows, 7 lines
        # step 0 of `build: the live app takes sharing` (96bb3190, Scott 2026-12-07 1:11 PM Central: "claim's glue line
        # goes"): claim calls Assign with the caller as assignee, and the page has no glue
        # unit `app: Shared Todo's task row takes its date, its words in place, Take and Drop` (2026-12-16): Reaction
        # takes Favorite's place, its item need Bond instance 10 and its actor id a tag, so the tally stands
        # unit `app: Shared Todo's design session` (2026-12-21): Capability and Delegation join, Delegation's credential
        # id and capability id needs two key arrows and the actor id needs of both two tags, so 25 bonds become 29
        # (unit `atom: the assistant's sign-in is an atom`, 2026-12-23): Registered Client joins, its actor id need one more tag, so 30
        # Event Type, the 73rd atom (0e828b2e), left Event Log's journal no hub: its 3 tags are 3 journal arrows, still 30
        # unit `bonds: a step id is an item, and Assignment's key need reads key item` (2026-12-26): Assignment's task key arrow is Bond instance 11, so 6 key arrows and 6 instances become 5 and 7
        self.assertIn("**30 bonds**: 2 follow-up arrows, 3 journal arrows, 5 key arrows, 13 tags (actor id 13), and 7 bond "
                      "instances. **No glue lines.**", page)
        self.assertIn('  c_due_date -->|"instance 9: task id"| c_task', page)
        self.assertIn('  c_reaction -->|"instance 10: task id"| c_task', page)
        self.assertNotIn("c_favorite", page)
        self.assertIn('  c_ordering -->|"instance 7: list id (list Ordering)"| c_list', page)
        self.assertIn('  c_ordering -->|"instance 8: actor id (list Ordering)"| c_actor_identity', page)
        self.assertIn("| Notification | Actor Identity | key | party | tag |", page)
        self.assertIn('  c_permissions -->|"follow-up: Grant after Accept"| c_invitation', page)
        self.assertIn('  c_session -->|"follow-up: Issue after Verify"| c_credential', page)
        self.assertIn('  c_session -->|"credential id"| c_credential', page)
        self.assertIn("- **Green arrow:**", page)
        self.assertIn('  c_ordering -->|"instance 5: task id (task Ordering)"| c_task', page)
        # unit `app: your account — user name, password, delete account` (2026-12-07): Deletion Record is back, 14
        # unit `app: due dates, important, moving tasks and a completed view` (2026-12-07): Due Date, Favorite and
        # Calendar Time join beside Deletion Record, 17; unit `app: Shared Todo's design session` (2026-12-21):
        # Capability and Delegation join, 19
        # unit `bonds: a step id is an item, and Assignment's key need reads key item` (2026-12-26): Bond instance 11, 6 lines become 7
        self.assertIn("title: atomic weight 20 · lines written 7", page)   # 19 until Registered Client joined (2026-12-23)
        self.assertIn('  c_delegation -->|"capability id"| c_capability', page)
        self.assertIn('  c_delegation -->|"credential id"| c_credential', page)
        self.assertNotIn("glue: sign in", page)

    def test_todo_for_one_person_is_cut_with_no_glue(self):
        # unit `app: Todo for one person, cut from Shared Todo` (Scott 2026-12-01 3:24 PM Central): eleven atoms,
        # no glue, and Permissions' follow-up need meets no offer (Bonds Follow-up 6), so it is listed and no arrow
        page = catalog.connections_page(ROOT / "library" / "apps" / "todo" / "index.md", catalog.corpus(ROOT))
        # unit `vocabulary: every reference gets a kind — item and party` (2026-12-08): Ordering's item need and
        # Notification's party need meet one offer each, so the two bond instances go and no line is written
        # unit `app: lists keep the person's order, a new list at the bottom` (2026-12-08): Ordering held twice, its
        # four needs ambiguous, four bond instances written
        self.assertIn("title: atomic weight 11 · lines written 4", page)
        # Event Type, the 73rd atom (0e828b2e), left Event Log's journal no hub: its 1 tag is 1 journal arrow, still 15
        self.assertIn("**15 bonds**: 1 follow-up arrow, 1 journal arrow, 2 key arrows, 7 tags (actor id 7), and 4 bond "
                      "instances. **No glue lines.**", page)
        self.assertIn("Needs no offer of the app's atoms meets: Permissions (follow-up Grant).", page)
        self.assertNotIn("c_assignment", page)

    def test_every_app_gets_one_and_glue_naming_no_atom_is_listed(self):
        # Scott 2026-11-27 11:25 AM Central: "yes every app"
        apps = sorted(p.parent.name for p in (ROOT / "library" / "apps").glob("*/index.md"))
        self.assertEqual(sorted(catalog.CONNECTOR_APPS), apps)
        # unit `app: Recoverable Invocation deleted, it was a test` (Scott 2026-11-28 7:51 AM Central): the to-do
        # app is the one app; a glue line names its atom in the tally
        page = catalog.connections_page(ROOT / "library" / "apps" / "shared-todo" / "index.md", catalog.corpus(ROOT))
        self.assertIn('  c_assignment -->|"instance 11: task id"| c_task', page)   # unit `bonds: a step id is an item, and Assignment's key need reads key item` (2026-12-26): Bond instance 11
        # the one glue line it listed, claim's, died at 96bb3190; a glue line naming one atom is still listed as a tag,
        # which the fixture test above holds
        self.assertNotIn("| glue |", page)


if __name__ == "__main__":
    unittest.main()
