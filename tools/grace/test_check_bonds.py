#!/usr/bin/env python3
"""The bonds (unit `bonds: the fifty`): check.py's bond_findings reads bonds.md, shared-vocabulary.md and
the atoms' `Term need <kind>:` and `Term offer <kind>:` lines, and matches each need to its offers by type.
Unit `bonds: five rulings`: an offer's arms per call, a key need's pairs within carried by, and an app's unmet need gating."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check  # noqa: E402

BONDS = """# Bonds

Term lock need fields: key, the key; holder, the holder; span, how long; calls, the calls; arms, the answers; writes, the records.

Term lock offer fields: key, the keys; holder, the holders; span, the length; calls, the calls; arms, the answers.

Term key need fields: key, the value; pairs, the records.

Term key offer fields: key, the value; carried by, the records.
"""

DECLARATIONS = """# Shared vocabulary

Term declaration type: opaque | duration.

Term section key: opaque — a key.

Term section holder: opaque — a holder.

Term invocation id: opaque — an id.
"""

JOURNAL = """
Term journal need fields: records, the records; calls, the calls; arms, the answers; keep, how long; tamper, how a change shows; stream, the stream.

Term journal offer fields: calls, the calls; arms, the answers; keep, how long; tamper, how a change shows; order, the order.
"""

OFFER = "Term offer lock: key opaque; holder opaque; span duration; calls acquire, time left, release; arms acquire: expires_at / time left: none / release: released.\n"
NEED = "Term need lock: key section key; holder section holder; span duration; calls acquire, release; arms expires_at, released; writes closing record.\n"


PERMISSION = """
Term permission need fields: subject, the party; scope, the scope; actions, the actions gated; calls, the calls; arms, the answers.

Term permission offer fields: subject, the subjects; scope, the scopes; calls, the calls; arms, the answers.
"""

PERM_OFFER = "Term offer permission: subject opaque; scope opaque; calls permitted; arms permitted: permitted, denied.\n"
# the need's actions a per-action field (unit `bonds: the permission need names each action's scopes`, 2026-12-24)
PERM_NEED = ("Term need permission: subject opaque; scope opaque; actions add task: <list id>:author / "
             "edit task: <list id>:author / delete task: <list id>:author / reorder task: <list id>:author / "
             "assign task: <list id>:author / invite: <list id>:author / rename list: <list id>:author / "
             "view list: <list id>:member / claim task: <list id>:member / complete task: <list id>:member; "
             "calls permitted; arms permitted, denied.\n")


def atom(title: str, body: str) -> str:
    return f"---\ntitle: {title}\nid: 1\n---\n\n# {title}\n\n{body}"


class BondTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        (self.root / "library" / "atoms").mkdir(parents=True)
        (self.root / "library" / "bonds.md").write_text(BONDS)
        (self.root / "library" / "shared-vocabulary.md").write_text(DECLARATIONS)
        self.write("guard-offerer", atom("Guard Offerer", OFFER))
        self.write("guard-needer", atom("Guard Needer", NEED))

    def write(self, name: str, text: str) -> None:
        (self.root / "library" / "atoms" / f"{name}.md").write_text(text)

    def codes(self):
        return sorted(f.code for f in check.bond_findings(self.root))

    def test_a_need_that_meets_exactly_one_offer_passes(self):
        self.assertEqual(self.codes(), [])

    def test_a_kind_the_bonds_page_does_not_state_gates(self):
        self.write("guard-needer", atom("Guard Needer", NEED.replace("need lock", "need priority")))
        self.assertEqual(self.codes(), ["B-bond-kind"])

    def test_a_field_the_kind_does_not_carry_gates(self):
        self.write("guard-needer", atom("Guard Needer", NEED.replace("; writes", "; colour red; writes")))
        self.assertEqual(self.codes(), ["B-bond-field"])

    def test_an_undeclared_typed_value_gates_and_meets_nothing(self):
        self.write("guard-needer", atom("Guard Needer", NEED.replace("key section key", "key the act's key")))
        self.assertEqual(self.codes(), ["B-bond-type", "B-bond-unmet"])

    def test_a_line_naming_an_atom_gates(self):
        self.write("guard-needer", atom("Guard Needer", NEED.replace("closing record", "Guard Offerer's record")))
        self.assertEqual(self.codes(), ["B-bond-names-atom"])

    def test_a_call_the_offer_lacks_meets_nothing(self):
        self.write("guard-needer", atom("Guard Needer", NEED.replace("calls acquire,", "calls try_acquire,")))
        self.assertEqual(self.codes(), ["B-bond-unmet"])

    def test_two_offers_are_reported_not_forced(self):
        self.write("second-offerer", atom("Second Offerer", OFFER))
        self.assertEqual(self.codes(), ["B-bond-ambiguous"])

    def test_a_key_need_meets_only_the_same_declared_word(self):
        self.write("key-offerer", atom("Key Offerer", "Term offer key: key invocation id; carried by intent record, closing record.\n"))
        self.write("key-needer", atom("Key Needer", "Term need key: key invocation id; pairs closing record.\n"))
        self.write("other-needer", atom("Other Needer", "Term need key: key section key; pairs closing record.\n"))
        self.assertEqual(self.codes(), ["B-bond-unmet"])

    def test_a_need_naming_a_type_meets_an_offer_naming_a_word_of_it(self):
        # Bond 2 reads both ways (unit `bonds: the fixes`, 2026-11-25): either field may name the type
        self.write("key-offerer", atom("Key Offerer", "Term offer key: key invocation id; carried by intent record.\n"))
        self.write("key-needer", atom("Key Needer", "Term need key: key opaque; pairs closing record.\n"))
        self.assertEqual(self.codes(), [])
        self.write("key-needer", atom("Key Needer", "Term need key: key duration; pairs closing record.\n"))
        self.assertEqual(self.codes(), ["B-bond-unmet"])

    def test_an_atom_meets_no_offer_of_its_own(self):
        self.write("guard-offerer", atom("Guard Offerer", OFFER + NEED))
        self.write("guard-needer", atom("Guard Needer", ""))
        self.assertEqual(self.codes(), ["B-bond-unmet"])

    def test_a_contract_need_names_a_contract_the_contracts_page_states(self):
        (self.root / "library" / "contracts.md").write_text("# Contracts\n\nTerm commit contract: the call that makes an act.\n")
        self.write("guard-needer", atom("Guard Needer", NEED + "\nTerm contract need commit: asks the act; answers committed; bound commit round trip.\n"))
        self.assertEqual(self.codes(), [])
        self.write("guard-needer", atom("Guard Needer", NEED + "\nTerm contract need ledger: asks a row; answers ok; bound read bound.\n"))
        self.assertEqual(self.codes(), ["B-contract-unknown"])

    def test_an_offer_whose_arms_are_not_named_per_call_gates_and_meets_nothing(self):
        self.write("guard-offerer", atom("Guard Offerer", OFFER.replace("acquire: expires_at / time left: none / release: released", "expires_at, none, released")))
        self.assertEqual(self.codes(), ["B-bond-arms", "B-bond-unmet"])

    def test_an_offer_naming_arms_for_a_call_it_does_not_offer_gates(self):
        self.write("guard-offerer", atom("Guard Offerer", OFFER.replace("release: released", "release: released / try_acquire: held")))
        self.assertEqual(self.codes(), ["B-bond-arms"])

    def test_an_arm_only_a_call_the_need_does_not_list_gives_meets_nothing(self):
        self.write("guard-needer", atom("Guard Needer", NEED.replace("arms expires_at, released", "arms expires_at, none, released")))
        self.assertEqual(self.codes(), ["B-bond-unmet"])

    def test_a_key_need_meets_whatever_its_pairs_and_the_offers_carried_by_name(self):
        # unit `bonds: the fixes` (2026-11-25): carried by names the offering atom's own records, and Bond 3 no
        # longer reads a need's pairs against it, so a need pairing records the offer does not list still meets
        self.write("key-offerer", atom("Key Offerer", "Term offer key: key invocation id; carried by intent record, closing record.\n"))
        self.write("key-needer", atom("Key Needer", "Term need key: key invocation id; pairs closing record.\n"))
        self.assertEqual(self.codes(), [])
        self.write("key-needer", atom("Key Needer", "Term need key: key invocation id; pairs closing record, marker record.\n"))
        self.assertEqual(self.codes(), [])
        self.write("key-needer", atom("Key Needer", "Term need key: key invocation id; pairs marker record.\n"))
        self.assertEqual(self.codes(), [])

    # unit `bonds: on end` (Scott 2026-11-25 10:48 AM Central): a key offer's ends and a key need's on end name only
    # their own atom's actions; the on end action takes one input, the deleted parent key
    ON_END_BONDS = BONDS.replace("Term key need fields: key, the value; pairs, the records.",
                                 "Term key need fields: key, the value; pairs, the records; on end, the action.").replace(
                                 "Term key offer fields: key, the value; carried by, the records.",
                                 "Term key offer fields: key, the value; carried by, the records; ends, the actions.")
    ENDER = "```\ndelete(invocation_id)\n  answers ok\n```\n\nTerm offer key: key invocation id; carried by intent record; ends Delete.\n"
    REMOVER = ("```\nremove_everywhere(invocation_id)\n  answers ok\n```\n\n```\nremove_one(list_id, invocation_id)\n  answers ok\n```\n\n"
               "Term need key: key invocation id; pairs closing record; on end Remove Everywhere.\n")

    def test_an_on_end_naming_a_one_input_action_of_its_own_page_meets_an_offer_with_ends(self):
        (self.root / "library" / "bonds.md").write_text(self.ON_END_BONDS)
        self.write("key-offerer", atom("Key Offerer", self.ENDER))
        self.write("key-needer", atom("Key Needer", self.REMOVER))
        self.assertEqual(self.codes(), [])

    def test_an_on_end_naming_no_own_action_or_one_of_two_inputs_gates(self):
        (self.root / "library" / "bonds.md").write_text(self.ON_END_BONDS)
        self.write("key-offerer", atom("Key Offerer", self.ENDER))
        self.write("key-needer", atom("Key Needer", self.REMOVER.replace("on end Remove Everywhere", "on end Delete")))
        self.assertEqual(self.codes(), ["B-bond-on-end"])
        self.write("key-needer", atom("Key Needer", self.REMOVER.replace("on end Remove Everywhere", "on end Remove One")))
        self.assertEqual(self.codes(), ["B-bond-on-end"])
        self.assertNotIn("B-bond-on-end", check.ADVISORY)

    def test_ends_naming_no_action_of_the_offering_page_gates(self):
        (self.root / "library" / "bonds.md").write_text(self.ON_END_BONDS)
        self.write("key-offerer", atom("Key Offerer", self.ENDER.replace("ends Delete", "ends Purge")))
        self.write("key-needer", atom("Key Needer", self.REMOVER))
        self.assertEqual(self.codes(), ["B-bond-ends"])
        self.assertNotIn("B-bond-ends", check.ADVISORY)

    def test_an_action_name_holding_an_atom_title_in_on_end_or_ends_names_no_atom(self):
        # unit `bonds: on end for lists and assignments`: `ends Delete List` names the page's own action, not the atom
        (self.root / "library" / "bonds.md").write_text(self.ON_END_BONDS)
        self.write("key-offerer", atom("Key Offerer", self.ENDER.replace("delete(", "delete_key_needer(").replace("ends Delete", "ends Delete Key Needer")))
        self.write("key-needer", atom("Key Needer", self.REMOVER))
        self.assertEqual(self.codes(), [])
        self.write("key-needer", atom("Key Needer", self.REMOVER.replace("pairs closing record", "pairs Key Offerer")))
        self.assertIn("B-bond-names-atom", self.codes())

    def test_an_on_end_meeting_an_offer_with_no_ends_is_advisory(self):
        (self.root / "library" / "bonds.md").write_text(self.ON_END_BONDS)
        self.write("key-offerer", atom("Key Offerer", self.ENDER.replace("; ends Delete", "")))
        self.write("key-needer", atom("Key Needer", self.REMOVER))
        self.assertEqual(self.codes(), ["B-bond-on-end-idle"])
        self.assertIn("B-bond-on-end-idle", check.ADVISORY)

    def test_an_unmet_need_of_an_apps_atoms_fails_the_app(self):
        (self.root / "library" / "apps" / "pair").mkdir(parents=True)
        app = self.root / "library" / "apps" / "pair" / "index.md"
        app.write_text("# Pair\n\n- [Guard Offerer](../../atoms/guard-offerer.md)\n- [Guard Needer](../../atoms/guard-needer.md)\n")
        self.assertEqual(self.codes(), [])
        app.write_text("# Pair\n\n- [Guard Needer](../../atoms/guard-needer.md)\n")
        self.assertEqual(self.codes(), ["B-app-unmet"])
        self.assertNotIn("B-app-unmet", check.ADVISORY)
        self.write("guard-offerer", atom("Guard Offerer", ""))
        self.assertEqual(self.codes(), ["B-app-unmet", "B-bond-unmet"])

    def test_an_outcome_need_that_meets_no_offer_of_the_app_is_no_unmet_need(self):
        # unit `atom: Dropped Connection rereads against Contact Layer` (2026-12-06): bonds.md Outcome 3, the app
        # declares the case itself, as for a follow-up need (Follow-up 6)
        (self.root / "library" / "bonds.md").write_text(BONDS + "\nTerm outcome need fields: case, the case; calls, the calls; places, the places; row, the row.\n\nTerm outcome offer fields: case, the case; calls, the calls; places, the places; controls, the controls.\n")
        self.write("outcome-needer", atom("Outcome Needer", "Term need outcome: case no answer; calls action, read; places beside the control; row no answer row.\n"))
        self.write("outcome-offerer", atom("Outcome Offerer", "Term offer outcome: case no answer; calls action, read; places beside the control; controls check again.\n"))
        (self.root / "library" / "apps" / "solo").mkdir(parents=True)
        app = self.root / "library" / "apps" / "solo" / "index.md"
        app.write_text("# Solo\n\n- [Outcome Needer](../../atoms/outcome-needer.md)\n")
        self.assertNotIn("B-app-unmet", self.codes())
        app.write_text("# Solo\n\n- [Outcome Needer](../../atoms/outcome-needer.md)\n- [Outcome Offerer](../../atoms/outcome-offerer.md)\n")
        self.assertEqual(self.codes(), [])

    def test_an_app_key_need_served_by_an_offer_with_no_existence_read_is_reported(self):
        # unit `bonds: a key is checked on write`: the app checks a foreign key value through the offer's existence check
        (self.root / "library" / "bonds.md").write_text(BONDS.replace("carried by, the records.", "carried by, the records; calls, the read."))
        (self.root / "library" / "apps" / "pair").mkdir(parents=True)
        app = self.root / "library" / "apps" / "pair" / "index.md"
        app.write_text("# Pair\n\n- [Key Offerer](../../atoms/key-offerer.md)\n- [Key Needer](../../atoms/key-needer.md)\n")
        self.write("key-needer", atom("Key Needer", "Term need key: key invocation id; pairs closing record.\n"))
        self.write("key-offerer", atom("Key Offerer", "Term offer key: key invocation id; carried by intent record.\n"))
        # unit `atoms: every key offer names its existence check`: both the offer's own finding and the app's gate
        self.assertIn("B-app-key-read", self.codes())
        self.assertIn("B-key-read", self.codes())
        self.assertNotIn("B-app-key-read", check.ADVISORY)
        self.write("key-offerer", atom("Key Offerer", "```\nexists(invocation_id)\n  answers yes\n```\n\n"
                                       "Term offer key: key invocation id; carried by intent record; calls Exists.\n"))
        self.assertEqual(self.codes(), [])

    def test_a_bond_instance_names_an_ambiguous_need_and_an_offer_it_meets(self):
        # unit `tooling: rounds read an app page`: B-app-instance reads each `Bond instance N:` line (Bond 4, Term bond instance)
        (self.root / "library" / "apps" / "pair").mkdir(parents=True)
        app = self.root / "library" / "apps" / "pair" / "index.md"
        self.write("key-needer", atom("Key Needer", "Term need key: key opaque; pairs entries.\n"))
        self.write("key-offerer", atom("Key Offerer", "Term offer key: key invocation id; carried by intent record; calls exists.\n"))
        self.write("section-offerer", atom("Section Offerer", "Term offer key: key section key; carried by sections; calls exists.\n"))
        head = ("# Pair\n\n- [Key Needer](../../atoms/key-needer.md)\n- [Key Offerer](../../atoms/key-offerer.md)\n"
                "- [Section Offerer](../../atoms/section-offerer.md)\n- [Guard Offerer](../../atoms/guard-offerer.md)\n"
                "- [Guard Needer](../../atoms/guard-needer.md)\n\n```\n")

        def instance_codes(line):
            app.write_text(head + line + "\n```\n")
            return [f.message for f in check.bond_findings(self.root) if f.code == "B-app-instance"]

        good = "Bond instance 1: Key Needer's key need that pairs entries MUST be served by Key Offerer's key offer of invocation id (Bonds Bond 7)."
        self.assertEqual(instance_codes(good), [])
        self.assertEqual(instance_codes(good.replace("of invocation id", "of section key")), [
            "Bond instance 1: Key Offerer's key offer of section key is no offer of the app's atoms the need meets (bonds.md Term bond instance)"])
        self.assertIn("so it is no ambiguous need", instance_codes(
            "Bond instance 1: Guard Needer's lock need MUST be served by Guard Offerer's lock offer (Bonds Bond 7).")[0])
        self.assertIn("exactly one key need that pairs tasks", instance_codes(good.replace("pairs entries", "pairs tasks"))[0])
        self.assertIn("names no need and offer", instance_codes("Bond instance 1: Key Needer is served by Key Offerer.")[0])
        # the active form reads the same (unit `app: Todo's rules written in GRACE lang, from the reviewed draft`)
        active = ("Bond instance 1: Key Offerer's key offer of invocation id MUST serve Key Needer's key need that pairs "
                  "entries (Bonds Bond 7).")
        self.assertEqual(instance_codes(active), [])
        self.assertIn("exactly one key need that pairs tasks", instance_codes(active.replace("pairs entries", "pairs tasks"))[0])
        # a need may name its key, where the atom has two needs of one kind pairing one record (unit `app: due
        # dates, important, moving tasks and a completed view`: Favorite's actor id need and opaque need)
        self.write("key-needer", atom("Key Needer", "Term need key: key opaque; pairs entries.\n\n"
                                                    "Term need key: key invocation id; pairs entries.\n"))
        self.assertIn("exactly one key need that pairs entries (2 found)", instance_codes(active)[0])
        self.assertEqual(instance_codes(active.replace("key need that", "key need of opaque that")), [])
        self.assertNotIn("B-app-instance", check.ADVISORY)

    def test_a_bond_instance_names_the_atom_instance_it_settles(self):
        # unit `app: lists keep the person's order, a new list at the bottom` (Scott 2026-12-08 3:48 PM Central, shape
        # A): an app that lists an atom twice names each instance (bonds.md Term atom instance, Term instance name),
        # and a bond instance names the instance whose need it settles (Term bond instance and its form NOTE)
        (self.root / "library" / "apps" / "pair").mkdir(parents=True)
        app = self.root / "library" / "apps" / "pair" / "index.md"
        self.write("key-needer", atom("Key Needer", "Term need key: key opaque; pairs entries.\n"))
        self.write("key-offerer", atom("Key Offerer", "Term offer key: key invocation id; carried by intent record; calls exists.\n"))
        self.write("section-offerer", atom("Section Offerer", "Term offer key: key section key; carried by sections; calls exists.\n"))
        head = ("# Pair\n\n## Atoms\n\n- **[first Key Needer](../../atoms/key-needer.md)** — one.\n"
                "- **[second Key Needer](../../atoms/key-needer.md)** — two.\n"
                "- **[Key Offerer](../../atoms/key-offerer.md)** — ids.\n- **[Section Offerer](../../atoms/section-offerer.md)** — keys.\n"
                "\n## Bonds\n\n```\n")

        def instance_codes(*lines):
            app.write_text(head + "\n".join(lines) + "\n```\n")
            return [f.message for f in check.bond_findings(self.root) if f.code == "B-app-instance"]

        first = "Bond instance 1: Key Offerer's key offer of invocation id MUST serve first Key Needer's key need that pairs entries (Bonds Bond 7)."
        second = "Bond instance 2: Section Offerer's key offer of section key MUST serve second Key Needer's key need that pairs entries (Bonds Bond 7)."
        self.assertEqual(instance_codes(first, second), [])
        # the atom's own name no longer names one need: the line names the instance
        self.assertIn("names the need's atom instance by its instance name",
                      instance_codes(first.replace("first Key Needer", "Key Needer"))[0])
        # two lines that settle one need of one instance
        self.assertIn("Bond instance 1 already settles this need of first Key Needer",
                      instance_codes(first, second.replace("second Key Needer", "first Key Needer"))[0])

    def test_an_offers_own_existence_read_may_hold_its_title(self):
        # unit `atom: Waitlist, converted`: `calls Read Waitlist` names the offering atom's own read (Key 26)
        self.write("key-offerer", atom("Key Offerer", "Term offer key: key invocation id; carried by intent record; calls Read Key Offerer.\n"))
        self.assertNotIn("B-bond-names-atom", self.codes())
        self.write("key-offerer", atom("Key Offerer", "Term offer key: key invocation id; carried by Guard Needer records; calls exists.\n"))
        self.assertIn("B-bond-names-atom", self.codes())

    def test_a_cycle_of_needs_met_by_offers_fails_the_app(self):
        (self.root / "library" / "apps" / "pair").mkdir(parents=True)
        app = self.root / "library" / "apps" / "pair" / "index.md"
        app.write_text("# Pair\n\n- [Guard Offerer](../../atoms/guard-offerer.md)\n- [Guard Needer](../../atoms/guard-needer.md)\n")
        self.assertEqual(self.codes(), [])
        # the offerer comes to need what the needer offers: guard-needer -> guard-offerer -> guard-needer
        self.write("guard-offerer", atom("Guard Offerer", OFFER + "\nTerm need key: key invocation id; pairs closing record.\n"))
        self.write("guard-needer", atom("Guard Needer", NEED + "\nTerm offer key: key invocation id; carried by closing record.\n"))
        # the key offer names no existence check, so the app's referential integrity check is reported too (advisory)
        self.assertEqual(self.codes(), ["B-app-cycle", "B-app-key-read"])
        self.assertNotIn("B-app-cycle", check.ADVISORY)
        self.assertEqual(check.need_cycle([], {}, set()), [])

    def test_a_journal_need_meets_an_offer_whose_keep_is_the_type(self):
        (self.root / "library" / "bonds.md").write_text(BONDS + JOURNAL)
        self.write("log", atom("Log", "Term offer journal: calls append, read; arms append: place, too-large / read: records, bad-range; keep duration; tamper opaque; order per stream.\n"))
        self.write("writer", atom("Writer", "Term need journal: records action record; calls append, read; arms place, records; keep duration.\n"))
        self.assertEqual(self.codes(), [])
        self.write("writer", atom("Writer", "Term need journal: records action record; calls append, read; arms place, records; keep forever.\n"))
        self.assertEqual(self.codes(), ["B-bond-type", "B-bond-unmet"])

    def test_a_need_whose_keep_exceeds_the_offers_keep_meets_nothing(self):
        (self.root / "library" / "bonds.md").write_text(BONDS + JOURNAL)
        self.write("log", atom("Log", "Term offer journal: calls append, read; arms append: place / read: records; keep 7 y; tamper opaque; order per stream.\n"))
        self.write("writer", atom("Writer", "Term need journal: records action record; calls append; arms place; keep 5 y.\n"))
        self.assertEqual(self.codes(), [])
        self.write("writer", atom("Writer", "Term need journal: records action record; calls append; arms place; keep 9 y.\n"))
        self.assertEqual(self.codes(), ["B-bond-unmet"])

    def test_a_tamper_need_meets_the_same_word_or_the_type_the_offer_names(self):
        (self.root / "library" / "bonds.md").write_text(BONDS + JOURNAL)
        (self.root / "library" / "shared-vocabulary.md").write_text(DECLARATIONS + "\nTerm sealed: opaque — a seal covers it.\n")
        self.write("writer", atom("Writer", "Term need journal: records action record; calls append; arms place; tamper sealed.\n"))
        self.write("log", atom("Log", "Term offer journal: calls append; arms append: place; keep duration; tamper opaque; order per stream.\n"))
        self.assertEqual(self.codes(), [])
        self.write("log", atom("Log", "Term offer journal: calls append; arms append: place; keep duration; tamper sealed; order per stream.\n"))
        self.assertEqual(self.codes(), [])
        self.write("log", atom("Log", "Term offer journal: calls append; arms append: place; keep duration; tamper opaque; order per stream.\n"))
        self.write("writer", atom("Writer", "Term need journal: records action record; calls append; arms place; tamper unsealed.\n"))
        self.assertEqual(self.codes(), ["B-bond-type", "B-bond-unmet"])

    def test_an_atoms_layer_is_computed_from_its_needs_and_a_layered_cycle_has_none(self):
        (self.root / "library" / "bonds.md").write_text(BONDS + JOURNAL)
        mid = "Term offer lock: key opaque; holder opaque; span duration; calls acquire, time left, release; arms acquire: expires_at / time left: none / release: released.\n"
        lines = []
        for name, body in (("lease", mid), ("log", "Term offer journal: calls append; arms append: place; keep duration; tamper opaque; order per stream.\n"),
                           ("intent", NEED + "Term need journal: records record; calls append; arms place.\n" + "Term offer key: key invocation id; carried by record.\n"),
                           ("sweep", NEED + "Term need key: key invocation id; pairs record.\n")):
            self.write(name, atom(name.title(), body))
        kinds = check.bond_kinds(self.root)
        words, types = check.declared_words(self.root)
        files = [p for p in sorted((self.root / "library" / "atoms").glob("*.md")) if p.stem in ("lease", "log", "intent", "sweep")]
        lines = [b for p in files for b in check.bond_lines(p, kinds)]
        layers, bad = check.app_layers(lines, words, types)
        self.assertEqual(layers, {"intent": 1, "lease": 0, "log": 0, "sweep": 1})
        self.assertEqual(bad, [])
        # the offering atoms come to need what the needing atoms offer on a layered kind: no layer is computable
        self.write("lease", atom("Lease", mid + "Term need journal: records record; calls append; arms place.\n"))
        self.write("log", atom("Log", "Term offer journal: calls append; arms append: place; keep duration; tamper opaque; order per stream.\n" + NEED))
        lines = [b for p in files for b in check.bond_lines(p, kinds)]
        layers, bad = check.app_layers(lines, words, types)
        self.assertTrue(bad)

    # unit `bonds: permission`: an app's page may carry a need line, never an offer line
    def _app(self, body: str, atoms: tuple[str, ...] = ("permission-offerer",)) -> Path:
        (self.root / "library" / "bonds.md").write_text(BONDS + PERMISSION)
        self.write("permission-offerer", atom("Permission Offerer", PERM_OFFER))
        (self.root / "library" / "apps" / "shared").mkdir(parents=True)
        app = self.root / "library" / "apps" / "shared" / "index.md"
        links = "".join(f"- [{a}](../../atoms/{a}.md)\n" for a in atoms)
        app.write_text(f"# Shared\n\n{links}\n### Bonds\n\n{body}")
        return app

    def test_a_need_line_on_an_apps_page_is_read_as_a_need_of_the_app(self):
        app = self._app(PERM_NEED)
        self.assertEqual(self.codes(), [])
        app.write_text("# Shared\n\n### Bonds\n\n" + PERM_NEED)
        self.assertIn("B-app-unmet", self.codes())
        self.assertNotIn("B-app-unmet", check.ADVISORY)

    def test_an_apps_page_carries_no_offer_line(self):
        self._app(PERM_NEED + "\nTerm offer permission: subject opaque; scope opaque; calls permitted; arms permitted: permitted.\n")
        self.assertEqual(self.codes(), ["B-app-offer"])
        self.assertNotIn("B-app-offer", check.ADVISORY)

    def test_a_line_of_an_earlier_kind_carries_no_field_of_the_permission_need(self):
        (self.root / "library" / "bonds.md").write_text(BONDS + PERMISSION)
        # subject and scope are typed fields, so a line carrying one also meets no offer; actions is a list field
        for extra, want in (("subject opaque", ["B-bond-field", "B-bond-unmet"]), ("scope opaque", ["B-bond-field", "B-bond-unmet"]),
                            ("actions add task", ["B-bond-field"])):
            self.write("guard-needer", atom("Guard Needer", NEED.replace("; writes", f"; {extra}; writes")))
            self.assertEqual(self.codes(), want, extra)

    def test_no_offer_of_an_earlier_kind_gives_the_permission_call_or_its_answers(self):
        root = Path(HERE).parents[1]
        kinds = check.bond_kinds(root)
        for path in (root / "library" / "atoms").glob("*.md"):
            for b in check.bond_lines(path, kinds):
                if b["side"] == "offer" and b["kind"] != "permission":
                    arms = b["fields"].get("arms") or {}
                    given = set().union(*arms.values()) if isinstance(arms, dict) and arms else set()
                    self.assertFalse(b["fields"].get("calls", set()) & {"permitted"}, b["text"])
                    self.assertFalse(given & {"permitted", "denied"}, b["text"])

    def test_the_need_the_shared_lists_rulings_write_stands_on_an_apps_page_and_meets_the_one_offer(self):
        app = self._app(PERM_NEED)
        kinds = check.bond_kinds(self.root)
        words, types = check.declared_words(self.root)
        need = [b for b in check.bond_lines(app, kinds) if b["side"] == "need"][0]
        offer = check.bond_lines(self.root / "library" / "atoms" / "permission-offerer.md", kinds)[0]
        self.assertTrue(check.bond_meets(need, offer, words, types))
        # the subject's and the scope's types are typed fields: a different type meets nothing
        other = dict(offer, fields=dict(offer["fields"], subject="duration"))
        self.assertFalse(check.bond_meets(need, other, words, types))
        # an arm no call of the need gives meets nothing
        short = dict(offer, fields=dict(offer["fields"], arms={"permitted": {"permitted"}}))
        self.assertFalse(check.bond_meets(need, short, words, types))
        self.assertEqual(self.codes(), [])

    # unit `bonds: the follow-up bond kind, accept grants first` (Scott 2026-11-27 11:17 AM Central): one atom's action,
    # answering a named answer, is followed by another atom's action fed from the answer, in the app's action
    FOLLOW_BONDS = BONDS + """
Term follow-up need fields: runs, the action; takes, the values.

Term follow-up offer fields: after, the action; answering, the answers; carries, the values.
"""
    FOLLOWED = ("```\naccept(token, accepting_ref)\n  answers accepted(accepting_ref, offered_scope)\n  refuses expired\n```\n\n"
                "Term offer follow-up: after Accept; answering accepted; carries opaque, opaque.\n")
    FOLLOWER = ("```\ngrant(subject_ref, action_scope)\n  answers grant_id\n```\n\n"
                "Term need follow-up: runs Grant; takes opaque, opaque.\n")

    def follow_up_app(self, *atoms):
        (self.root / "library" / "apps" / "pair").mkdir(parents=True, exist_ok=True)
        (self.root / "library" / "apps" / "pair" / "index.md").write_text(
            "# Pair\n\n" + "".join(f"- [{t}](../../atoms/{s}.md)\n" for t, s in atoms))

    def test_a_follow_up_need_meets_the_offer_of_an_action_it_can_follow_and_stays_silent(self):
        (self.root / "library" / "bonds.md").write_text(self.FOLLOW_BONDS)
        self.write("followed", atom("Followed", self.FOLLOWED))
        self.write("follower", atom("Follower", self.FOLLOWER))
        self.follow_up_app(("Followed", "followed"), ("Follower", "follower"))
        self.assertEqual(self.codes(), [])
        # an app holding the follower and nothing it can follow makes no call: no unmet need (Follow-up 6)
        self.follow_up_app(("Follower", "follower"))
        self.assertEqual(self.codes(), [])

    def test_a_follow_up_offer_after_an_irreversible_action_gates(self):
        # bonds.md Follow-up 9 (unit `bonds: no follow-up after an action that cannot be undone`)
        (self.root / "library" / "bonds.md").write_text(self.FOLLOW_BONDS)
        self.write("followed", atom("Followed", self.FOLLOWED))
        self.assertNotIn("B-bond-follow-up", self.codes())
        erase = "```\nOperation 1: [Accept] MUST erase the token (Execution Contract Undo 1).\n```\n\n"
        self.write("followed", atom("Followed", erase + self.FOLLOWED))
        self.assertIn("B-bond-follow-up", self.codes())

    def test_a_follow_up_naming_no_own_action_or_an_answer_the_action_does_not_give_gates(self):
        (self.root / "library" / "bonds.md").write_text(self.FOLLOW_BONDS)
        self.write("followed", atom("Followed", self.FOLLOWED.replace("after Accept", "after Redeem")))
        self.write("follower", atom("Follower", self.FOLLOWER))
        self.assertEqual(self.codes(), ["B-bond-follow-up"])
        self.write("followed", atom("Followed", self.FOLLOWED.replace("answering accepted", "answering accepted, expired")))
        self.assertEqual(self.codes(), ["B-bond-follow-up"])
        self.write("followed", atom("Followed", self.FOLLOWED))
        # unit `composition: Login dissolved, the first dissolve`: the runs action takes at least one input per value
        # the need takes, the app supplying the rest (Follow-up 8): a three-value need on a two-input action gates,
        # a need taking nothing gates, and a one-value need on a two-input action stands
        self.write("follower", atom("Follower", self.FOLLOWER.replace("takes opaque, opaque", "takes opaque, opaque, opaque")))
        self.assertIn("B-bond-follow-up", self.codes())
        self.write("follower", atom("Follower", self.FOLLOWER.replace("; takes opaque, opaque", "")))
        self.assertIn("B-bond-follow-up", self.codes())
        self.write("follower", atom("Follower", self.FOLLOWER.replace("takes opaque, opaque", "takes opaque")))
        self.assertNotIn("B-bond-follow-up", self.codes())
        self.write("follower", atom("Follower", self.FOLLOWER))
        # every answer the offer follows carries one value per word of carries and no other (Follow-up 7)
        # (the need then meets no offer of the library either)
        self.write("followed", atom("Followed", self.FOLLOWED.replace("carries opaque, opaque", "carries opaque")))
        self.assertIn("B-bond-follow-up", self.codes())
        self.write("followed", atom("Followed", self.FOLLOWED.replace("; carries opaque, opaque", "")))
        self.assertIn("B-bond-follow-up", self.codes())
        self.write("followed", atom("Followed", self.FOLLOWED.replace("carries opaque, opaque", "carries opaque, nonsense")))
        self.assertIn("B-bond-type", self.codes())
        self.write("followed", atom("Followed", self.FOLLOWED))
        self.write("follower", atom("Follower", self.FOLLOWER.replace("runs Grant", "runs Revoke")))
        self.assertIn("B-bond-follow-up", self.codes())
        self.assertNotIn("B-bond-follow-up", check.ADVISORY)

    def test_a_follow_up_need_meets_an_offer_only_where_each_value_it_takes_matches_the_value_in_its_place(self):
        words, types = {"actor id": "opaque", "credential id": "opaque", "session duration": "duration"}, {"opaque", "duration"}
        need = {"path": Path("a.md"), "kind": "follow-up", "side": "need",
                "fields": {"runs": {"Issue"}, "takes": ["actor id", "credential id"]}}
        offer = {"path": Path("b.md"), "kind": "follow-up", "side": "offer",
                 "fields": {"after": {"Verify"}, "answering": {"verified"}, "carries": ["actor id", "credential id"]}}
        self.assertTrue(check.bond_meets(need, offer, words, types))
        # a type matches a word of it, in its place (Term matches)
        self.assertTrue(check.bond_meets(dict(need, fields=dict(need["fields"], takes=["opaque", "opaque"])), offer, words, types))
        # the order counts: two words of one type in swapped places meet nothing
        swapped = dict(offer, fields=dict(offer["fields"], carries=["credential id", "actor id"]))
        self.assertFalse(check.bond_meets(need, swapped, words, types))
        # a need taking more values than the offer carries meets nothing; one taking fewer meets
        self.assertFalse(check.bond_meets(need, dict(offer, fields=dict(offer["fields"], carries=["actor id"])), words, types))
        self.assertTrue(check.bond_meets(dict(need, fields=dict(need["fields"], takes=["actor id"])), offer, words, types))
        # a value of another type meets nothing
        self.assertFalse(check.bond_meets(dict(need, fields=dict(need["fields"], takes=["actor id", "session duration"])),
                                          offer, words, types))

    # unit `vocabulary: every reference gets a kind — item and party` (Scott 2026-12-08 10:16 AM Central): a kind type
    # narrows opaque, so a key need of a kind meets a word of that kind alone, and a need of opaque still meets it
    def test_a_kind_type_narrows_opaque(self):
        (self.root / "library" / "shared-vocabulary.md").write_text(
            "Term declaration type: opaque | duration | item | party.\n\n"
            "Term kind type: item | party — a declaration type that narrows opaque.\n\n"
            "Term task id: item — a task.\n\nTerm list id: opaque — a list.\n\nTerm actor id: party — an actor.\n")
        words, types = check.declared_words(self.root)
        self.assertEqual(types.narrows, {"item": "opaque", "party": "opaque"})

        def key(side, value, path):
            return {"path": Path(path), "kind": "key", "side": side, "fields": {"key": value}}
        task, lst, actor = key("offer", "task id", "t.md"), key("offer", "list id", "l.md"), key("offer", "actor id", "a.md")
        item, party, any_ = key("need", "item", "n.md"), key("need", "party", "n.md"), key("need", "opaque", "n.md")
        self.assertEqual([check.bond_meets(item, o, words, types) for o in (task, lst, actor)], [True, False, False])
        self.assertEqual([check.bond_meets(party, o, words, types) for o in (task, lst, actor)], [False, False, True])
        self.assertEqual([check.bond_meets(any_, o, words, types) for o in (task, lst, actor)], [True, True, True])
        # two types meet only where they are one type: a kind is no word of opaque's, and opaque no word of a kind's
        self.assertFalse(check.bond_meets(item, key("offer", "opaque", "o.md"), words, types))
        self.assertFalse(check.bond_meets(any_, key("offer", "item", "o.md"), words, types))
        self.assertTrue(check.bond_meets(item, key("offer", "item", "o.md"), words, types))
        # a word of a kind still meets the same word, and no other word of the kind
        self.assertTrue(check.bond_meets(key("need", "task id", "n.md"), task, words, types))
        self.assertFalse(check.typed_match("task id", "actor id", words, types))
        # a kind's word in a typed list field (a follow-up's takes) matches opaque in its place
        self.assertTrue(check.typed_match("opaque", "actor id", words, types))

    def test_a_follow_up_action_name_holding_an_atom_title_names_no_atom(self):
        (self.root / "library" / "bonds.md").write_text(self.FOLLOW_BONDS)
        self.write("followed", atom("Followed", self.FOLLOWED.replace("accept(", "accept_follower(")
                                    .replace("after Accept", "after Accept Follower")))
        self.write("follower", atom("Follower", self.FOLLOWER))
        self.assertEqual(self.codes(), [])

    def test_a_key_offer_naming_no_existence_read_gates(self):
        # unit `atoms: every key offer names its existence check` (Scott 2026-11-27): Key 26 is a gate finding where
        # the bonds page gives the key offer its calls field
        (self.root / "library" / "bonds.md").write_text(
            BONDS.replace("Term key offer fields: key, the value; carried by, the records.",
                          "Term key offer fields: key, the value; carried by, the records; calls, the read."))
        read = "```\nread_thing(thing_id)\n  answers thing\n  refuses not-known\n```\n\n"
        self.write("key-offerer", atom("Key Offerer", read + "Term offer key: key invocation id; carried by intent record.\n"))
        self.assertIn("B-key-read", self.codes())
        self.assertNotIn("B-key-read", check.ADVISORY)
        self.write("key-offerer", atom("Key Offerer", read + "Term offer key: key invocation id; carried by intent record; calls Read Other.\n"))
        self.assertIn("B-key-read", self.codes())
        self.write("key-offerer", atom("Key Offerer", read + "Term offer key: key invocation id; carried by intent record; calls Read Thing.\n"))
        self.assertNotIn("B-key-read", self.codes())

    # unit `bonds: a key need may say agrees on, not before and per` (Scott 2026-12-25 12:13 PM Central): three fields
    # on a key need, agrees on and not before matched against a word of the offer's carries (Bond 2), per a count by
    # the key; each refuses what Key 39 to Key 41 refuse
    FIELD_BONDS = BONDS.replace(
        "Term key need fields: key, the value; pairs, the records.",
        "Term key need fields: key, the value; pairs, the records; agrees on, a value; not before, an instant; per, how many.").replace(
        "Term key offer fields: key, the value; carried by, the records.",
        "Term key offer fields: key, the value; carried by, the records; carries, the words.")
    FIELD_WORDS = DECLARATIONS + ("\nTerm accepting identity: opaque — who accepted.\n"
                                  "\nTerm accepted instant: opaque — when it was accepted.\n"
                                  "\nTerm clock offset allowance: duration — how far two clocks may differ.\n")
    INVITATIONS = "Term offer key: key invocation id; carried by invitations; carries accepting identity, accepted instant.\n"

    def fields(self, need: str, offer: str | None = None) -> list[str]:
        (self.root / "library" / "bonds.md").write_text(self.FIELD_BONDS)
        (self.root / "library" / "shared-vocabulary.md").write_text(self.FIELD_WORDS)
        self.write("key-offerer", atom("Key Offerer", offer or self.INVITATIONS))
        self.write("key-needer", atom("Key Needer", "Term need key: key invocation id; pairs completions; " + need + ".\n"))
        return self.codes()

    def test_agrees_on_meets_an_offer_that_carries_its_word(self):
        self.assertEqual(self.fields("agrees on accepting identity"), [])

    def test_agrees_on_a_word_the_offer_does_not_carry_is_an_unmet_need(self):
        offer = "Term offer key: key invocation id; carried by invitations; carries accepted instant.\n"
        self.assertEqual(self.fields("agrees on accepting identity", offer), ["B-bond-unmet"])
        self.assertEqual(self.fields("agrees on accepting identity",
                                     "Term offer key: key invocation id; carried by invitations.\n"), ["B-bond-unmet"])

    def test_not_before_meets_an_offer_that_carries_its_instant(self):
        self.assertEqual(self.fields("not before accepted instant"), [])
        self.assertEqual(self.fields("agrees on accepting identity; not before accepted instant"), [])

    def test_not_before_an_instant_the_offer_does_not_carry_is_an_unmet_need(self):
        offer = "Term offer key: key invocation id; carried by invitations; carries accepting identity.\n"
        self.assertEqual(self.fields("not before accepted instant", offer), ["B-bond-unmet"])

    def test_per_exactly_one_and_at_most_one_meet_as_the_key_alone_does(self):
        self.assertEqual(self.fields("per exactly one"), [])
        self.assertEqual(self.fields("per at most one"), [])

    def test_per_refuses_a_population_picked_by_state(self):
        # Key 39: "exactly one disclosure for every Fulfilled request" counts records picked by state, not by the key
        self.assertEqual(self.fields("per exactly one Fulfilled request"), ["B-key-per"])
        self.assertEqual(self.fields("per at most one, every Denied request"), ["B-key-per"])
        self.assertNotIn("B-key-per", check.ADVISORY)

    def test_agrees_on_refuses_a_computed_value(self):
        # Key 40: "the envelope content digesting to the payload digest" is computed, no word both records carry
        codes = self.fields("agrees on envelope content digesting to payload digest")
        self.assertIn("B-key-agrees-on", codes)
        self.assertNotIn("B-bond-type", codes)
        self.assertIn("B-key-agrees-on", self.fields("agrees on opaque"))       # a type is no carried value
        self.assertNotIn("B-key-agrees-on", check.ADVISORY)

    def test_not_before_refuses_an_allowance_and_an_order_in_a_log(self):
        # Key 41: an instant plus an allowance, a duration, and an order in the log are no instant the offer carries
        self.assertIn("B-key-not-before", self.fields("not before accepted instant plus clock offset allowance"))
        self.assertIn("B-key-not-before", self.fields("not before clock offset allowance"))
        self.assertIn("B-key-not-before", self.fields("not before earlier in the log"))
        self.assertNotIn("B-key-not-before", check.ADVISORY)

    def test_the_fields_are_key_need_fields_alone(self):
        # a lock need names none of them (bonds.md, the field table)
        (self.root / "library" / "bonds.md").write_text(self.FIELD_BONDS)
        self.write("guard-needer", atom("Guard Needer", NEED.replace("; writes", "; per exactly one; writes")))
        self.assertEqual(self.codes(), ["B-bond-field"])

    def test_the_field_table_holds_every_field_term_and_the_gates_kinds(self):
        # unit `bonds: the prose cut to what a rule cannot say` (2026-12-10, GLM's plan item 4): bonds.md gives each
        # field's kind in one table; every field a fields Term names stands in the table on that side, every table row
        # names a field some fields Term names, and the table's typed and typed list rows are the gate's own constants
        root = Path(HERE).parents[1]
        text = (root / "library" / "bonds.md").read_text(encoding="utf-8")
        start = text.index("| Field | Kind | Need fields of | Offer fields of |")
        rows = {}
        for line in text[start:].splitlines()[2:]:
            if not line.startswith("|"):
                break
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            kinds = lambda c: {k.strip() for k in c.split(",") if k.strip()}
            rows[cells[0]] = (cells[1], kinds(cells[2]), kinds(cells[3]))
        named = {}
        for kind, sides in check.bond_kinds(root).items():
            for side, fields in sides.items():
                for f in fields:
                    named.setdefault(f, {"need": set(), "offer": set()})[side].add(kind)
        self.assertEqual(set(rows), set(named))
        for f, (_, need_of, offer_of) in rows.items():
            self.assertEqual((need_of, offer_of), (named[f]["need"], named[f]["offer"]), f)
        self.assertEqual({f for f, r in rows.items() if r[0] == "typed"}, set(check.BOND_TYPED))
        self.assertEqual({f for f, r in rows.items() if r[0] == "typed list"}, set(check.BOND_TYPED_LISTS))

    def test_the_repository_bonds_gate(self):
        root = Path(HERE).parents[1]
        gating = [f for f in check.bond_findings(root) if f.code not in check.ADVISORY]
        self.assertEqual(gating, [])


if __name__ == "__main__":
    unittest.main()
