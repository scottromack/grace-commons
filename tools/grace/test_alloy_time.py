#!/usr/bin/env python3
"""Tests for alloy_time.py, the time-model printer (unit `proof: generated Alloy 6 time models catch Task's three
missed twins`; grown to every rule over time List has by `proof: generated checks for List`, and Event Log's by
`proof: generated checks for Event Log`).

    python3 tools/grace/test_alloy_time.py

The printer reads Task's page and prints its time model: the three Identity rules over time and Invariant 8.2 are
stated, every action that writes is a step, nothing is reported unstated, and each planted fault changes only the line
of the rule it breaks. It reads List's page and states its eight rules over time, reports the rules it has no form
for, and prints [Make List], [Rename List] and [Delete List] as steps. It reads Event Log's page and states its
sixteen rules over time, with the log's own field (a next sequence number per stream) and [Append] as the
one step, and each plant breaks its own rule. It reads Ordering's page, whose entry is keyed by two fields and kept in
a run, and states its six rules over time (State 1, Ordering 1, Operation 13, Invariant 1.1, 2.1, 2.2) with its five
writing actions as steps that renumber the run. It reads Permissions' page, whose grant stands in active or revoked,
and states its eighteen rules over time with [Grant] and [Revoke] as steps, the instants read off one clock, and a
plant for each twin the time model can carry. It reads Session's page (unit `proof: generated checks for Session`),
whose session stands in active or revoked, and states its thirty-five rules over time with [Issue], [Revoke] and
[Revoke Sessions For Credential] (every active session of a credential, in one step) as steps, the inputs a guard
refuses blank read as none, which action stood a session in revoked kept as the model's history, and a plant, from
Session's own table, for each twin the time model can carry. It reads Credential's page (unit `proof: generated checks
for Credential`), whose credential [Rotate] replaces by a successor, and states its twenty-two rules over time with
[Register], [Rotate] (the prior and its successor in one step) and [Revoke] as steps, and a plant, from Credential's own
table, for each twin the time model can carry. It reads Notification's page (unit `proof: generated checks for
Notification`), whose notification a terminal transition ends in delivered, failed or expired, and states its
thirty-six rules over time with [Create], [Deliver], [Fail] and [Expire] as steps, each stamp read off one clock, and a
plant, from Notification's own table, for each twin the time model can carry. It reads Assignment's page (unit `proof:
generated checks for Assignment`), whose assignment a recall ends or a [Reassign] hands on to a new one it records in the
same step, and states its thirty-two rules over time with [Assign], [Recall], [Recall For Task] and [Reassign] as steps,
the call each step made kept for the rules over the calls made, and a plant, from Assignment's own table, for each of its
twelve twins. It reads Invitation's page (unit `proof: generated checks for Invitation`), whose invitation a resolving
write resolves at most once to a stored terminal, and states its thirty-four rules over time with [Initiate], [Accept],
[Decline], [Revoke] and [Revoke List Invitations] as steps, the window read off one clock, the never-stored expired among
the status's values, and a plant, from Invitation's own table, for each of the twelve twins the time model can carry.
It reads Favorite's page (unit `proof: generated checks for Favorite`), whose favorite a person marks and lets go by the
pair the call names, and states its eleven rules over time with [Mark] and [Unmark] as steps, the first marked instant
read off one clock, and a plant, from Favorite's own table, for each of the eight twins the time model can carry.
It reads Due Date's page (unit `proof: generated checks for Due Date`), whose due date [Set] records or moves and [Clear]
takes out by the item reference the call carries, and states its six rules over time with [Set] and [Clear] as steps, the
date range a set of the due days a call may carry, and a plant, from Due Date's own table, for each of six faults (Due
Date has no twin).
It reads Deletion Record's page (unit `proof: generated checks for Deletion Record`), whose deletion record [Record
Destruction] records once by the destroyed pattern and destroyed id and nothing changes or takes out, and states its
twenty-four rules over time with [Record Destruction] as the one step, the destruction instant read off one clock, the
recognized kinds a set of the authority kinds, the inputs a call supplies beside its six and the database's refusal of a
write, and a plant, from Deletion Record's own table, for each of the seventeen twins the time model can carry.
It reads Shared Todo's app page (unit `proof: generated checks for Shared Todo's own rules`), which alloy_time.py hands
to alloy_app.py: the app as joined, the records its actions write in List, Task, Permissions and Assignment keyed as the
derived bonds join them, one step per action that writes a joined record or is gated on a list, the gate, the referential integrity checks
in the refusal order, delete list's cascade from the atoms' on end lines, and the app's rules over time; a plant for each
of the nine hand-written twins of the superseded composition, each breaking the line it names; and no atom page goes
there, so every atom's model prints as before.
Running the models is Alloy's
(demos/todo/task/proof/alloy-time/REPORT.md; for List and Event Log, run-alloy-time.sh in each one's
demos/todo/<atom>/proof/checks, and each unit's commit);
no Java runs here.
"""
from __future__ import annotations

import difflib
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import alloy_time as AT  # noqa: E402

PAGE = ROOT / "library/atoms/task.idd"
LIST = ROOT / "library/atoms/list.idd"
EVENT_LOG = ROOT / "library/atoms/event-log.idd"


def plants_of(page):
    return {p: lab for p, lab, _ in AT.Printer(page).plants()}


class TaskTimeModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(PAGE)
        cls.model = cls.p.build(None, 8, 4)
        cls.plants = {}
        cls.against = plants_of(PAGE)
        for plant in cls.against:
            cls.plants[plant] = AT.Printer(PAGE).build(plant, 8, 4)

    def test_states_the_three_identity_rules(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 4", "Identity 5", "Identity 6", "State 2", "State 11", "Invariant 8.2"])
        for a in ("Identity4", "Identity5", "Identity6", "Invariant82"):
            self.assertIn(f"assert {a} ", self.model)
            self.assertIn(f"check {a} for 4 but 8 steps", self.model)

    def test_every_writing_action_is_a_step(self):
        for fn in ("add", "edit", "complete", "reopen", "delete", "restore", "move", "delete_list_tasks"):
            self.assertIn(f"pred {fn}[", self.model)
        self.assertNotIn("pred read[", self.model)
        self.assertEqual(self.p.report["unstated"], [])

    def test_the_seam_allocates_a_key_it_never_allocated(self):
        self.assertIn("some i: TaskId - Allocated | r.task_id' = i and Allocated' = Allocated + i", self.model)

    def test_add_records_only_where_the_description_matches_no_active_task(self):
        self.assertIn("(no t: Tasks | t.list_id = in_list_id and t.task_state = pending and t not in RemovalInstant "
                      "and t.description = in_description) implies", self.model)

    def test_move_gives_the_list_id_the_call_carries(self):
        self.assertIn("r.list_id' = in_list_id and r.task_id' = r.task_id", self.model)

    def test_states_what_every_task_carries(self):
        # State 2 and State 11 (`EVERY task MUST carry ...`, added by Event Log's unit): the addition instant is
        # carried, and [Add]'s stamp gives it some instant, the host's now
        self.assertIn("assert State2 { always all r: Tasks | some r.task_id and some r.description and some r.addition_instant }", self.model)
        self.assertIn("some r.addition_instant' and r.description' = in_description", self.model)

    def test_each_plant_changes_only_its_rule(self):
        self.assertEqual(set(self.against), {"identify-by-description", "take-caller-key", "reuse-freed-key", "rewrite-key",
                                             "unstamped", "forget-allocation"})
        for plant, rule in self.against.items():
            if plant in ("unstamped", "forget-allocation"):
                continue
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule})", m)
            changed = [l for l in difflib.ndiff(self.model.splitlines(), m.splitlines()) if l[:2] in ("+ ", "- ")]
            body = [l for l in changed if "PLANTED FAULT" not in l]
            # one changed line of Add, and for the caller's key the input it takes (Add's head and the step's choice)
            self.assertLessEqual(len([l for l in body if l.startswith("+ ")]), 3, plant)
            self.assertTrue(any("r.task_id'" in l for l in body if l.startswith("+ ")), plant)


class ListTimeModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(LIST)
        cls.model = cls.p.build(None, 8, 4)
        cls.against = plants_of(LIST)
        cls.plants = {plant: AT.Printer(LIST).build(plant, 8, 4) for plant in cls.against}

    def test_the_key_is_the_lists_own(self):
        self.assertEqual(self.p.report["record"], "list, keyed by list id (Identity 1)")
        self.assertIn("var list_id: lone ListId", self.model)

    def test_states_every_rule_over_time(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 3", "Identity 4", "State 1", "List 1", "List 5", "Invariant 1.1",
                                  "Invariant 1.2", "Invariant 2.1", "Non-goal 6"])
        self.assertEqual(self.p.report["unstated"], [])
        for a in ("Identity3", "Identity4", "List1", "List5", "Invariant11", "Invariant12", "Invariant21", "NonGoal6"):
            self.assertIn(f"check {a} for 4 but 8 steps", self.model)

    def test_reports_what_it_has_no_form_for(self):
        no_form = [s.split(":")[0] for s in self.p.report["no form"]]
        self.assertIn("Non-goal 1", no_form)
        self.assertNotIn("Non-goal 6", no_form)
        self.assertNotIn("Identity 1", no_form)

    def test_every_writing_action_is_a_step(self):
        self.assertIn("pred make_list[", self.model)
        self.assertIn("(some r: List - Lists |\n      Lists' = Lists + r and (some i: ListId - Allocated |", self.model)
        self.assertIn("pred rename_list[k: ListId, in_name: Name]", self.model)
        self.assertIn("r.name' = in_name and r.list_id' = r.list_id", self.model)
        self.assertIn("pred delete_list[k: ListId] {\n  (some r: Lists | r.list_id = k and Lists' = Lists - r", self.model)
        self.assertNotIn("pred read_list[", self.model)
        # the call's name and author, inputs named as fields of the list, are the list's (added by Event Log's unit)
        self.assertEqual(self.p.report["fields left free"], [])
        self.assertIn("r.name' = in_name and r.author' = in_author", self.model)

    def test_each_plant_changes_one_line(self):
        self.assertEqual(self.against, {"take-caller-key": "Identity 3", "reuse-freed-key": "Identity 4",
                                        "rewrite-key": "List 5", "change-fixed-field": "Invariant 2.1",
                                        "forget-allocation": "Identity 4"})
        for plant, rule in self.against.items():
            if plant == "forget-allocation":
                continue
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule})", m)
            added = [l for l in difflib.ndiff(self.model.splitlines(), m.splitlines())
                     if l.startswith("+ ") and "PLANTED FAULT" not in l]
            # one changed line; for the caller's key also the input it takes (the head and the step's choice)
            self.assertLessEqual(len(added), 3, plant)
        self.assertIn("r.list_id' != r.list_id and some r.list_id' and r.list_id' not in Lists.list_id", self.plants["rewrite-key"])
        self.assertIn("r.author' != r.author and some r.author'", self.plants["change-fixed-field"])


class EventLogTimeModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(EVENT_LOG)
        cls.model = cls.p.build(None, 8, 4)
        cls.against = plants_of(EVENT_LOG)
        cls.plants = {plant: AT.Printer(EVENT_LOG).build(plant, 8, 4) for plant in cls.against}

    def test_states_every_rule_over_time(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 2", "Identity 5", "Identity 6", "Identity 9", "State 2", "State 4",
                                  "State 5", "Invariant 3.1", "Invariant 4.1", "Invariant 6.1", "Invariant 1.1",
                                  "Invariant 1.2", "Invariant 2.1", "Erasure 1", "Non-goal 1", "Non-goal 15"])
        self.assertEqual(self.p.report["unstated"], [])
        self.assertEqual(self.p.report["effects left out"], [])
        self.assertEqual(self.p.report["fields left free"], [])
        no_form = [s.split(":")[0] for s in self.p.report["no form"]]
        for lab in ("State 1", "State 8", "State 9", "Invariant 3.2", "Invariant 5.2", "Invariant 7.2", "Non-goal 17"):
            self.assertIn(lab, no_form)
        # a sequence number counts the steps: the integers are wide enough for eight
        self.assertIn("check Invariant41 for 4 but 5 Int, 8 steps", self.model)

    def test_the_log_and_its_fields(self):
        self.assertEqual(self.p.log_type("event"), "Event Log")
        self.assertIn("one sig EventLog {", self.model)
        self.assertIn("var next_sequence_number: Stream -> lone Int", self.model)
        self.assertIn("var sequence_number: lone Int", self.model)
        # a fresh log carries no row; a stream with no row begins at one (State 5)
        self.assertIn("fact init { no Events and no Allocated and no EventLog.next_sequence_number }", self.model)
        self.assertIn("else 1 }", self.model)

    def test_append_is_the_one_step(self):
        self.assertIn("pred append[in_data: Data, in_supplied_stream: Stream]", self.model)
        for part in ("r.sequence_number' = next_sequence_number_of[in_supplied_stream]", "some r.recording_instant'",
                     "r.stream' = in_supplied_stream", "r.data' = in_data",
                     "EventLog.next_sequence_number' = EventLog.next_sequence_number ++ in_supplied_stream -> "
                     "plus[next_sequence_number_of[in_supplied_stream], 1]",
                     "(some i: EventId - Allocated | r.event_id' = i and Allocated' = Allocated + i)"):
            self.assertIn(part, self.model)
        self.assertNotIn("pred read[", self.model)
        self.assertNotIn("pred read_event[", self.model)

    def test_the_new_forms(self):
        for line in (
            "assert Identity2 { always all r: Events' - Events | r.event_id' in Allocated' - Allocated }",
            "assert Identity6 { always all r: Events & Events' | r.event_id' = r.event_id }",
            "assert State4 { always all r: Events | some EventLog.next_sequence_number[r.stream] }",
            "assert Invariant31 { always all a, b: Events | (a != b and a.stream = b.stream) implies a.sequence_number != b.sequence_number }",
            "assert Invariant61 { always all a, b: Events | a != b implies a.event_id != b.event_id }",
            "assert Invariant11 { always Events in Events' }",
            "assert Erasure1 { always Events in Events' }",
            "assert NonGoal15 { always lone Events' - Events }",
        ):
            self.assertIn(line, self.model)
        self.assertIn("q.sequence_number >= n", self.model)
        self.assertIn("implies n = 1 }", self.model)

    def test_each_plant_breaks_its_rule(self):
        self.assertEqual(self.against, {
            "identify-by-description": "Identity 9", "reuse-freed-key": "Identity 5", "rewrite-key": "Identity 6",
            "mint-key": "Identity 2", "unstamped": "State 2", "drop-per-row": "State 4",
            "begin-at-zero": "State 5", "not-raised": "Invariant 3.1", "falls": "Invariant 4.1",
            "reset-per-row": "Invariant 4.1", "forget-allocation": "Identity 5", "remove-record": "Invariant 1.1",
            "edit-field": "Invariant 2.1", "two-per-call": "Non-goal 15"})
        expect = {
            "mint-key": "(some i: EventId | r.event_id' = i) and Allocated' = Allocated",
            "unstamped": "no r.recording_instant'",
            "drop-per-row": "EventLog.next_sequence_number - (in_supplied_stream -> Int)",
            "begin-at-zero": "else 0 }",
            "not-raised": "++ in_supplied_stream -> next_sequence_number_of[in_supplied_stream] and",
            "falls": "-> minus[next_sequence_number_of[in_supplied_stream], 1]",
            "reset-per-row": "no EventLog.next_sequence_number'",
            "forget-allocation": "no Allocated'",
            "remove-record": "(some r: Events | Events' = Events - r)",
            "rewrite-key": "r.event_id' != r.event_id",
            "edit-field": "r.data' != r.data",
            "two-per-call": "Events' = Events + r + r2",
        }
        for plant, rule in self.against.items():
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule})", m)
            if plant in expect:
                self.assertIn(expect[plant], m, plant)
                self.assertNotIn(expect[plant], self.model, plant)


ORDERING = ROOT / "library/atoms/ordering.idd"


class OrderingTimeModel(unittest.TestCase):
    # since the unit `app: lists keep the person's order, a new list at the bottom` (2026-12-08) Ordering names a
    # sequence by its own sequence key, where it named it by the shared list id: the model's names follow the page
    """A record keyed by two fields and kept in a run (unit `proof: generated checks for Ordering`): build_run."""
    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(ORDERING)
        cls.model = cls.p.build(None, 8, 4)
        cls.against = plants_of(ORDERING)
        cls.plants = {plant: AT.Printer(ORDERING).build(plant, 8, 4) for plant in cls.against}

    def test_the_record_is_the_entry_keyed_by_two_fields(self):
        self.assertIn("sig Entry {\n  var sequence_key: lone SequenceKey,\n  var item_id: lone ItemId,\n  var place: lone Int\n}", self.model)
        self.assertEqual(self.p.report["record"], "entry, keyed by sequence key and item id, kept in a run of place per "
                                                  "sequence (Ordering 1)")

    def test_states_every_rule_over_time(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["State 1", "Ordering 1", "Operation 13", "Invariant 1.1", "Invariant 2.1",
                                  "Invariant 2.2"])
        self.assertEqual(self.p.report["unstated"], [])
        nf = [s.split(":")[0] for s in self.p.report["no form"]]
        self.assertEqual(nf[:2], ["Ordering 5", "Ordering 6"])
        self.assertNotIn("Invariant 1.1", nf)

    def test_every_writing_action_is_a_step_that_keeps_the_run(self):
        for fn in ("place_item", "move_item", "remove_item", "remove_item_everywhere", "remove_list_sequence"):
            self.assertIn(f"pred {fn}[", self.model)
        self.assertIn("r.place' = plus[#group[in_sequence_key], 1]", self.model)          # Ordering 2: the bottom
        self.assertIn("in_destination >= 1 and in_destination =< #group[in_sequence_key]", self.model)   # Operation 4
        self.assertIn("close[Entries - e, in_sequence_key, in_sequence_key, in_destination]", self.model)
        self.assertIn("close[Entries - taken, taken.sequence_key, none, 0]", self.model)

    def test_the_new_forms(self):
        self.assertIn("assert Ordering1 { always all g: SequenceKey | (all e: group[g] | e.place >= 1", self.model)
        self.assertIn("assert Invariant11 { always all a, b: Entries | (a != b and a.sequence_key = b.sequence_key) implies "
                      "a.item_id != b.item_id }", self.model)
        self.assertIn("assert Invariant21 { always (Done' in MoveItem implies all a, b: (Entries & Entries') - Carried'",
                      self.model)
        self.assertIn("Done' in RemoveItem + RemoveItemEverywhere + RemoveListSequence implies", self.model)
        self.assertIn("assert Operation13 { always (some Given' implies", self.model)

    def test_each_plant_breaks_its_rule(self):
        self.assertEqual(self.against, {"place-at-top": "Ordering 1", "place-twice": "Invariant 1.1",
                                        "place-unplaced": "State 1", "no-close": "Ordering 1",
                                        "move-past-last": "Ordering 1", "move-swaps": "Invariant 2.1",
                                        "reverse-close": "Invariant 2.2", "take-other-groups": "Operation 13"})
        for plant, rule in self.against.items():
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule})", m)
            self.assertNotEqual(m.split("\n", 4)[4], self.model.split("\n", 3)[3], plant)

    def test_task_list_and_event_log_take_no_run_plant(self):
        for page in (PAGE, LIST, EVENT_LOG):
            self.assertIsNone(AT.Printer(page).read_run())
            with self.assertRaises(SystemExit):
                AT.Printer(page).build("no-close", 8, 4)


PERMISSIONS = ROOT / "library/atoms/permissions.idd"


class PermissionsTimeModel(unittest.TestCase):
    """Added by `proof: generated checks for Permissions`: a record that stands in a lifecycle (build_lifecycle)."""

    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(PERMISSIONS)
        cls.model = cls.p.build(None, 6, 3)
        cls.against = plants_of(PERMISSIONS)
        cls.plants = {plant: AT.Printer(PERMISSIONS).build(plant, 6, 3) for plant in cls.against}

    def test_states_every_rule_over_time(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 2", "Identity 4", "Identity 6", "Identity 7", "State 1", "State 2",
                                  "State 3", "State 11", "Invariant 4.2", "Invariant 5.1", "Invariant 8.1",
                                  "Invariant 9.1", "Invariant 11.1", "Invariant 1.1", "Invariant 1.3",
                                  "Invariant 2.2", "Invariant 10.1", "Grant concurrency 1", "Non-goal 15"])
        self.assertEqual(self.p.report["unstated"], [])
        self.assertEqual(self.p.report["fields left free"], [])
        nf = [x.split(":")[0] for x in self.p.report["no form"]]
        for lab in ("Invariant 3.2", "Invariant 6.1", "Invariant 7.1", "Grant concurrency 3", "Grant concurrency 4"):
            self.assertIn(lab, nf)                       # one call's answers: QuickChick's
        self.assertIn("check Invariant91 for 3 but 6 Int, 6 steps", self.model)

    def test_the_steps(self):
        self.assertIn("enum Status { active, revoked }", self.model)
        self.assertIn("one sig Clock { var now: Int }", self.model)
        self.assertIn("fact clock { always Clock.now' >= Clock.now }", self.model)
        self.assertIn("pred grant[in_subject_reference: SubjectReference, in_action_scope: ActionScope] {", self.model)
        self.assertIn("(no t: Grants | t.status = active and t.subject_reference = in_subject_reference and "
                      "t.action_scope = in_action_scope) implies (some r: Grant - Grants |", self.model)
        self.assertIn("r.status' = active and r.subject_reference' = in_subject_reference and "
                      "r.action_scope' = in_action_scope and r.grant_instant' = Clock.now and no r.revocation_instant'",
                      self.model)
        self.assertIn("(some r: Grants | r.grant_id = k and r.status != revoked and\n"
                      "      r.revocation_instant' = Clock.now and r.status' = revoked", self.model)
        self.assertEqual(self.p.report["guards left out"],
                         # (the type test first among Grant's invalid-request guards since Final Critique 27's row of
                         # an input that is not a string: group.py)
                         ["Grant: Execution Contract Input 3, Operation 4, Operation 5, String 6", "Revoke: String 8"])

    def test_the_new_forms(self):
        for line in (
                "assert State1 { always all r: Grants | one r.status and r.status in active + revoked }",
                "assert State3 { always all r: Grants | r.status = revoked implies some r.revocation_instant }",
                "assert State11 { always all r: Grants | r.status = active implies no r.revocation_instant }",
                "assert Identity7 { always all a, b: Grants | (a != b and a.status = active and b.status = active) "
                "implies not (a.subject_reference = b.subject_reference and a.action_scope = b.action_scope) }",
                "assert Invariant91 { always all r: Grants | (some r.revocation_instant and some r.grant_instant) "
                "implies r.revocation_instant >= r.grant_instant }",
                "assert Invariant13 { always all r: Grants & Grants' | r.status = revoked implies "
                "r.revocation_instant' = r.revocation_instant }",
                "assert Invariant22 { always all r: Grants & Grants' | r.status = revoked implies r.status' != active }",
                "assert Invariant101 { always Grants in Grants' }",
                "assert NonGoal15 { always lone { r: Grants & Grants' | r.status = active and r.status' = revoked } }",
                "assert GrantConcurrency1 { always all r: Grants' - Grants | no q: Grants | q.status = active and "
                "q.subject_reference = r.subject_reference' and q.action_scope = r.action_scope' }"):
            self.assertIn(line, self.model)

    def test_each_plant_is_named_for_its_twin_and_breaks_its_rule(self):
        self.assertEqual(len(self.against), 18)
        models = ROOT / "library/atoms/models"
        for plant, rule in self.against.items():
            twin = "permissions-buggy" if plant == "permissions-buggy" else f"permissions-buggy-{plant}"
            self.assertTrue((models / f"{twin}.als").exists() or (models / f"{twin}.tla").exists(), plant)
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule})", m)
            self.assertNotEqual(m.split("\n", 5)[5], self.model.split("\n", 4)[4], plant)

    def test_other_pages_take_no_lifecycle(self):
        for page in (PAGE, LIST, EVENT_LOG, ORDERING):
            self.assertIsNone(AT.Printer(page).read_lifecycle())
            with self.assertRaises(SystemExit):
                AT.Printer(page).build("revoke-deletes", 8, 4)


SESSION = ROOT / "library/atoms/session.idd"


class SessionTimeModel(unittest.TestCase):
    """Added by `proof: generated checks for Session`: build_lifecycle grown to Session's rules over time."""

    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(SESSION)
        cls.model = cls.p.build(None, 6, 3)
        cls.against = plants_of(SESSION)
        cls.plants = {plant: AT.Printer(SESSION).build(plant, 6, 3) for plant in cls.against}

    def test_states_every_rule_over_time(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(len(stated), 35)
        for lab in ("Identity 5", "Identity 13", "State 4", "State 10", "State 17", "Expiry 2", "Operation 58",
                    "Invariant 1.2", "Invariant 7.2", "Invariant 8.2", "Invariant 9.2", "Invariant 12.1",
                    "Invariant 12.3", "Concurrency 4", "Non-goal 14"):
            self.assertIn(lab, stated)
        self.assertEqual(self.p.report["unstated"], [])
        self.assertEqual(self.p.report["effects left out"], [])
        nf = [x.split(":")[0] for x in self.p.report["no form"]]
        for lab in ("Invariant 3.1", "Invariant 6.1", "Invariant 11.1", "Invariant 12.4"):
            self.assertIn(lab, nf)                       # one call's answers: QuickChick's

    def test_the_steps(self):
        self.assertIn("enum Status { active, revoked, expired }", self.model)
        self.assertIn("enum StoodBy { by_revoke, by_revoke_sessions_for_credential }", self.model)
        self.assertIn("  var in_revocation_reason: lone RevocationReason", self.model)
        self.assertIn("pred issue {\n  (some Call.in_principal_reference and some Call.in_credential_id and "
                      "some Call.in_issued_by_reference) implies (some r: Session - Sessions |", self.model)
        self.assertIn("(some j: SessionId | r.session_id' = j and not (once some q: Sessions | q.session_id = j))",
                      self.model)
        self.assertIn("r.revoked_by_reference' = Call.in_revoked_by_reference and "
                      "r.revocation_reason' = Call.in_revocation_reason", self.model)
        self.assertIn("pred revoke_sessions_for_credential[in_credential_id: CredentialId] {", self.model)
        self.assertIn("(all t: Session | (t in Sessions and t.status = active and t.credential_id = in_credential_id) "
                      "implies", self.model)

    def test_the_new_forms(self):
        for line in (
                "assert Identity5 { always all r: Sessions' - Sessions, i: SessionTokenDigest | "
                "r.session_token_digest' = i implies not (once some q: Sessions | q.session_token_digest = i) }",
                "assert State4 { always all r: Sessions | (r.status = revoked and r.stood_by = by_revoke) implies "
                "some r.revocation_instant and some r.revoked_by_reference and some r.revocation_reason }",
                "assert State17 { always all r: Sessions | (r.status = revoked and "
                "r.stood_by = by_revoke_sessions_for_credential) implies some r.revocation_instant and "
                "no r.revoked_by_reference and no r.revocation_reason }",
                "assert State10 { always all r: Sessions & Sessions' | r.status = revoked implies r.status' = revoked }",
                "assert Invariant92 { always #Sessions' >= #Sessions }",
                "assert Invariant121 { always all r: Sessions | expired not in r.status }",
                "assert Invariant72 { always all r: Sessions' - Sessions | no q: Sessions | "
                "q.session_token_digest = r.session_token_digest' }"):
            self.assertIn(line, self.model)

    def test_each_plant_is_named_for_its_twin_and_breaks_its_rule(self):
        self.assertEqual(len(self.against), 21)
        models = ROOT / "library/atoms/models"
        for plant, rule in self.against.items():
            twin = f"session-buggy-{plant}"
            self.assertTrue((models / f"{twin}.als").exists() or (models / f"{twin}.tla").exists(), plant)
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule})", m)
            self.assertNotEqual(m.split("\n", 5)[5], self.model.split("\n", 4)[4], plant)

    def test_the_plant_tables_are_each_pages_own(self):
        self.assertNotIn("issue-drops-issuer", plants_of(PERMISSIONS))
        self.assertNotIn("grant-reactivates", self.against)
        with self.assertRaises(SystemExit):
            AT.Printer(SESSION).build("grant-reactivates", 6, 3)


ACTOR_IDENTITY = ROOT / "library/atoms/actor-identity.idd"


class ActorIdentityTimeModel(unittest.TestCase):
    """Added by `proof: generated checks for Actor Identity`: build grown to Actor Identity's wordings, the page's
    other record (the actor) left out of the attestation model, and a plant table of the page's own."""

    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(ACTOR_IDENTITY)
        cls.model = cls.p.build(None, 6, 3)
        cls.against = plants_of(ACTOR_IDENTITY)
        cls.plants = {plant: AT.Printer(ACTOR_IDENTITY).build(plant, 6, 3) for plant in cls.against}

    def test_states_every_rule_over_time_it_has_a_form_for(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 2", "Identity 4", "Identity 6", "Identity 7", "Identity 8", "State 3",
                                  "State 6", "Operation 2", "Invariant 5.1", "Invariant 1.1", "Invariant 9.1",
                                  "Capability requirement 6"])
        self.assertEqual(self.p.report["unstated"], [])
        self.assertIn("Mint Actor Id Operation 43: records an actor, a record the model does not carry",
                      self.p.report["effects left out"])
        nf = [x.split(":")[0] for x in self.p.report["no form"]]
        for lab in ("Invariant 7.1", "Invariant 8.2", "Invariant 6.3", "Invariant 10.1", "State 4", "State 7"):
            self.assertIn(lab, nf)

    def test_the_steps(self):
        self.assertIn("pred attest[in_action_reference: ActionReference, in_actor_reference: ActorReference, "
                      "in_supplied_proof: Proof] {", self.model)
        self.assertIn("r.proof' = in_supplied_proof and some r.attestation_instant' and "
                      "r.action_reference' = in_action_reference and r.actor_reference' = in_actor_reference", self.model)
        self.assertNotIn("pred mint_actor_id", self.model)

    def test_each_plant_is_named_for_its_twin_and_breaks_its_rule(self):
        self.assertEqual(self.against, {"attest-upserts-by-action": "Identity 6", "attest-upserts-by-actor": "Identity 7",
                                        "attest-upserts-by-instant": "Identity 8", "attest-mints-id": "Identity 2",
                                        "host-recycles-id": "Capability requirement 6",
                                        "verify-drops-unknown-actor": "State 6"})
        models = ROOT / "library/atoms/models"
        for plant, rule in self.against.items():
            twin = f"actor-identity-buggy-{plant}"
            self.assertTrue((models / f"{twin}.als").exists() or (models / f"{twin}.tla").exists(), plant)
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule})", m)
            self.assertNotEqual(m.split("\n", 5)[5], self.model.split("\n", 4)[4], plant)

    def test_the_plant_table_is_the_pages_own(self):
        self.assertNotIn("attest-mints-id", plants_of(EVENT_LOG))
        with self.assertRaises(SystemExit):
            AT.Printer(EVENT_LOG).build("attest-mints-id", 6, 3)


PROFILE = ROOT / "library/atoms/profile.idd"


class ProfileTimeModel(unittest.TestCase):
    """Added by `proof: generated checks for Profile`: build grown to Profile's wordings, a key the calls carry as the
    actor id, the recording step's refusals of a held owner or email, erase, and a plant table of the page's own."""

    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(PROFILE)
        cls.model = cls.p.build(None, 6, 3)
        cls.against = plants_of(PROFILE)
        cls.plants = {plant: AT.Printer(PROFILE).build(plant, 6, 3) for plant in cls.against}

    def test_states_every_rule_over_time_it_has_a_form_for(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["State 1", "Profile 3", "Profile 4", "Profile 5", "Invariant 1.1", "Invariant 1.2"])
        self.assertEqual(self.p.report["unstated"], [])
        self.assertEqual(self.p.report["fields left free"], [])
        nf = [x.split(":")[0] for x in self.p.report["no form"]]
        for lab in ("Invariant 2.1", "Invariant 3.1", "Invariant 3.2", "Invariant 3.3"):
            self.assertIn(lab, nf)

    def test_the_steps(self):
        self.assertIn("pred create[k: Owner, in_email: Email] {", self.model)
        self.assertIn("(no t: Profiles | t.owner = k) and (no t: Profiles | t.email = in_email) implies", self.model)
        self.assertIn("r.owner' = k and Allocated' = Allocated", self.model)
        self.assertIn("pred destroy[k: Owner] {\n  (some r: Profiles | r.owner = k and Profiles' = Profiles - r", self.model)
        self.assertNotIn("pred find_by_email", self.model)

    def test_each_plant_breaks_its_rule(self):
        self.assertEqual(self.against, {"create-twice": "Invariant 1.1", "create-email-taken-unchecked": "Invariant 1.2",
                                        "name-changes-email": "Profile 3", "name-restamps": "Profile 5",
                                        "name-rekeys": "Profile 4"})
        for plant, rule in self.against.items():
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule})", m)
            self.assertNotEqual(m.split("\n", 5)[5], self.model.split("\n", 4)[4], plant)

    def test_the_plant_table_is_the_pages_own(self):
        self.assertNotIn("create-twice", plants_of(EVENT_LOG))
        with self.assertRaises(SystemExit):
            AT.Printer(EVENT_LOG).build("create-twice", 6, 3)


CREDENTIAL = ROOT / "library/atoms/credential.idd"


class CredentialTimeModel(unittest.TestCase):
    """Added by `proof: generated checks for Credential`: build_chain, a record a call replaces by a successor, the key
    the seam supplies, the member a rule forbids storing, the blank inputs Revoke refuses read as none, and a plant table
    of the page's own."""

    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(CREDENTIAL)
        cls.model = cls.p.build(None, 6, 3)
        cls.against = plants_of(CREDENTIAL)
        cls.plants = {plant: AT.Printer(CREDENTIAL).build(plant, 6, 3) for plant in cls.against}

    def test_states_every_rule_over_time_it_has_a_form_for(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 2", "Identity 3", "Identity 4", "Identity 5", "Identity 6", "State 1",
                                  "State 3", "State 5", "State 6", "State 11", "State 13", "Invariant 7.1",
                                  "Invariant 7.2", "Invariant 9.1", "Invariant 9.2", "Invariant 9.3", "Invariant 1.1",
                                  "Invariant 1.2", "Invariant 5.1", "Invariant 6.1", "Invariant 6.2", "Invariant 10.1"])
        self.assertEqual(self.p.report["unstated"], [])
        self.assertEqual(self.p.report["fields left free"], ["Register: expiry instant", "Rotate: expiry instant"])
        nf = [x.split(":")[0] for x in self.p.report["no form"]]
        for lab in ("Invariant 2.1", "Invariant 12.1", "State 7"):
            self.assertIn(lab, nf)

    def test_the_steps(self):
        self.assertIn("one sig Active, Rotated, Revoked, Expired extends Status {}", self.model)
        self.assertIn("pred register[in_principal_ref: PrincipalReference, in_credential_type: CredentialType] {\n"
                      "  some r: Credential - Credentials, k: CredentialId - Allocated |", self.model)
        self.assertIn("p.successor_credential_id' = n and", self.model)
        self.assertIn("s.principal_reference' = p.principal_reference and", self.model)
        self.assertIn("p.credential_id = k and p.status = Active and some Call.revoked_by_ref and some Call.reason", self.model)
        self.assertNotIn("pred verify", self.model)

    def test_each_plant_breaks_its_rule(self):
        self.assertEqual(self.against, {"id-reused": "Identity 5", "revoke-rotated": "Invariant 5.1",
                                        "revoke-unstamped": "Invariant 9.3", "revoke-unstood": "State 5",
                                        "rotation-unstamped": "State 3", "successor-pair-unset": "Invariant 7.2",
                                        "successor-unrecorded": "Invariant 7.1", "blank-reason": "Invariant 9.2",
                                        "blank-revoker": "Invariant 9.1", "buggy": "State 3", "stored-expiry": "State 6"})
        for plant, rule in self.against.items():
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule})", m)
            self.assertNotEqual(m.split("\n", 5)[5], self.model.split("\n", 4)[4], plant)

    def test_the_plant_table_is_the_pages_own(self):
        self.assertNotIn("id-reused", plants_of(PROFILE))
        with self.assertRaises(SystemExit):
            AT.Printer(PROFILE).build("id-reused", 6, 3)


NOTIFICATION = ROOT / "library/atoms/notification.idd"


class NotificationTimeModel(unittest.TestCase):
    """Added by `proof: generated checks for Notification`: build_terminal, a record ended by one of several terminal
    transitions, each stamping its own field from one clock, the blank input Create refuses read as none, and a plant
    table of the page's own."""

    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(NOTIFICATION)
        cls.model = cls.p.build(None, 6, 3)
        cls.against = plants_of(NOTIFICATION)
        cls.plants = {plant: AT.Printer(NOTIFICATION).build(plant, 6, 3) for plant in cls.against}

    def test_states_every_rule_over_time_it_has_a_form_for(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 2", "Identity 4", "Identity 5", "Identity 6", "Identity 7", "State 1",
                                  "State 2", "State 3", "State 4", "State 5", "State 6", "State 7", "State 8",
                                  "State 9", "State 10", "Operation 1", "Operation 2", "Invariant 1.1",
                                  "Invariant 1.2", "Invariant 2.2", "Invariant 2.3", "Invariant 3.1", "Invariant 4.2",
                                  "Invariant 4.4", "Invariant 4.6", "Invariant 5.1", "Invariant 6.1", "Invariant 8.1",
                                  "Invariant 8.2", "Invariant 8.3", "Invariant 9.1", "Invariant 9.2", "Invariant 9.3",
                                  "Payload retention 1", "Capability requirement 9", "Non-goal 15"])
        self.assertEqual(self.p.report["unstated"], [])
        self.assertEqual(self.p.report["fields left free"], [])

    def test_the_steps(self):
        self.assertIn("one sig Pending, Delivered, Failed, Expired extends Status {}", self.model)
        self.assertIn("pred create[in_payload: Payload] {\n  some r: Notification - Notifications, k: NotificationId - "
                      "Allocated |\n      some Call.recipient_ref and", self.model)
        self.assertIn("(some p: Notifications | p.notification_id = k and p.status = Pending and\n      p.status' = "
                      "Delivered and\n      p.delivery_instant' = Clock.now and", self.model)
        self.assertIn("fact clock { always Clock.now' >= Clock.now }", self.model)
        self.assertNotIn("pred status_of", self.model)
        self.assertNotIn("pred pending_for", self.model)

    def test_each_plant_breaks_its_rule(self):
        self.assertEqual(len(self.against), 20)
        self.assertEqual({p: self.against[p] for p in ("id-from-content", "deliver-refused-restamps", "buggy",
                                                         "pending-for-sweeps", "create-stamps-caller-instant")},
                         {"id-from-content": "Identity 5", "deliver-refused-restamps": "Invariant 1.2",
                          "buggy": "Invariant 4.2", "pending-for-sweeps": "Non-goal 15",
                          "create-stamps-caller-instant": "State 7"})
        for plant, rule in self.against.items():
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule}", m)
            self.assertNotEqual(m.split("\n", 5)[5], self.model.split("\n", 4)[4], plant)

    def test_the_plant_table_is_the_pages_own(self):
        self.assertNotIn("stray-timestamps", plants_of(CREDENTIAL))
        with self.assertRaises(SystemExit):
            AT.Printer(CREDENTIAL).build("stray-timestamps", 6, 3)
        with self.assertRaises(SystemExit):
            AT.Printer(NOTIFICATION).build("id-reused", 6, 3)


ASSIGNMENT = ROOT / "library/atoms/assignment.idd"


class AssignmentTimeModel(unittest.TestCase):
    """Added by `proof: generated checks for Assignment`: build_handoff, a record ended by a recall or handed on by a
    call that records its successor in the same step, the call each step made kept for the rules over the calls made,
    and a plant table of the page's own."""

    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(ASSIGNMENT)
        cls.model = cls.p.build(None, 6, 3)
        cls.against = plants_of(ASSIGNMENT)
        cls.plants = {plant: AT.Printer(ASSIGNMENT).build(plant, 6, 3) for plant in cls.against}

    def test_states_every_rule_over_time_it_has_a_form_for(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 2", "Identity 6", "Identity 7", "State 1", "State 2", "State 3", "State 4",
                                  "State 5", "State 6", "State 7", "State 13", "State 14", "State 15", "Operation 1",
                                  "Operation 2", "Operation 50", "Operation 30b", "Invariant 1.1", "Invariant 5.1",
                                  "Invariant 6.1", "Invariant 7.2", "Invariant 8.1", "Invariant 8.2", "Invariant 8.3",
                                  "Invariant 9.1", "Invariant 9.2", "Invariant 2.1", "Invariant 3.2", "Invariant 4.1",
                                  "Invariant 4.2", "Invariant 10.1", "Capability requirement 5"])
        # Release and Reassign For Task (the designs' moves) are no steps of the time model: the rules that say what they
        # write stop in resolve.py (unit `tooling: Assignment's two tests read the page the designs left, and its designs
        # land`), so their two rules over time stay owed, each with the generator's reason, and the report names the
        # rules each step waits for
        self.assertEqual(self.p.report["unstated"], [
            "Operation 68: [Release] is no step (Operation 66, Operation 67 stop in resolve.py), or recall instant no "
            "field",
            "Operation 62: [Reassign For Task] is no step (Operation 59, Operation 61 stop in resolve.py), or assignment "
            "instant and the transfer instant no field"])
        self.assertEqual([s.split(",")[0] for s in self.p.report["steps left"]],
                         ["Release: no step", "Reassign For Task: no step"])
        self.assertIn("Operation 67: IF the active assignment of the task reference carries the assignee reference of the "
                      "call THEN [Release] MUST stand the assignment in recalled.", self.p.report["no form"])
        self.assertIn("Operation 59: [Reassign For Task] MUST stand the task reference's active assignment in "
                      "transferred.", self.p.report["no form"])
        self.assertEqual(self.p.report["fields left free"], [])

    def test_the_steps(self):
        self.assertIn("one sig Active, Recalled, Transferred extends Status {}", self.model)
        self.assertIn("var status: set Status,", self.model)
        self.assertIn("(no q: Assignments | q.status = Active and q.task_reference = in_task_ref) and", self.model)
        self.assertIn("pred reassign[k: AssignmentId, in_new_assignee_ref: AssigneeReference] {\n  some p: Assignments, "
                      "r: Assignment - Assignments, n: AssignmentId - Allocated |", self.model)
        self.assertIn("r.task_reference' = p.task_reference and", self.model)
        self.assertIn("pred recall_for_task[in_task_reference: TaskReference] {", self.model)
        self.assertIn("Step.did' = ReassignStep", self.model)
        self.assertNotIn("pred active_for", self.model)
        self.assertNotIn("pred history_for", self.model)

    def test_each_plant_breaks_its_rule(self):
        self.assertEqual(len(self.against), 12)
        self.assertEqual({p: self.against[p] for p in ("assignee-copied", "id-minted", "state-added", "buggy")},
                         {"assignee-copied": "Invariant 9.1", "id-minted": "Identity 2", "state-added": "State 1",
                          "buggy": "Invariant 1.1"})
        for plant, rule in self.against.items():
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule}", m)
            self.assertNotEqual(m.split("\n", 5)[5], self.model.split("\n", 4)[4], plant)
        self.assertIn("pred reassign_add[", self.plants["buggy"])
        self.assertIn("pred reassign_retire[", self.plants["buggy"])

    def test_the_plant_table_is_the_pages_own(self):
        with self.assertRaises(SystemExit):
            AT.Printer(ASSIGNMENT).build("stray-timestamps", 6, 3)
        with self.assertRaises(SystemExit):
            AT.Printer(NOTIFICATION).build("old-left-active", 6, 3)


INVITATION = ROOT / "library/atoms/invitation.idd"


class InvitationTimeModel(unittest.TestCase):
    """Added by `proof: generated checks for Invitation`: build_resolution, a record resolved at most once by a
    resolving write, read live off one clock, or revoked in bulk with its list, and a plant table of the page's own."""

    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(INVITATION)
        cls.model = cls.p.build(None, 6, 3)
        cls.against = plants_of(INVITATION)
        cls.plants = {plant: AT.Printer(INVITATION).build(plant, 6, 3) for plant in cls.against}

    def test_states_every_rule_over_time_it_has_a_form_for(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 2", "Identity 3", "Identity 4", "Identity 5", "Identity 7", "Identity 15",
                                  "Identity 16", "Identity 17", "State 1", "State 3", "State 4", "State 5", "State 6",
                                  "State 7", "State 15", "Operation 8", "Operation 11", "Operation 13", "Operation 65",
                                  "Invariant 2.1", "Invariant 2.2", "Invariant 3.1", "Invariant 5.1", "Invariant 8.1",
                                  "Invariant 8.2", "Invariant 8.3", "Invariant 9.1", "Invariant 11.1", "Invariant 12.1",
                                  "Invariant 1.1", "Invariant 1.3", "Invariant 7.1", "Invariant 10.1",
                                  "Capability requirement 18"])
        self.assertEqual(self.p.report["unstated"], [])

    def test_the_steps(self):
        self.assertIn("one sig Pending, Accepted, Declined, Revoked, Expired extends Status {}", self.model)
        self.assertIn("one sig Deployment { lo, hi, default_lifespan: Int }", self.model)
        self.assertIn("r.expiry_instant' = (some Call.lifespan => plus[Clock.now, Call.lifespan] else plus[Clock.now, "
                      "Deployment.default_lifespan])", self.model)
        self.assertIn("p.token_digest = Call.token_digest and p.status not in Accepted + Declined + Revoked and "
                      "Clock.now < p.expiry_instant and some Call.accepting_identity_reference and", self.model)
        self.assertIn("all t: Invitation | (t in Invitations and t.context = Call.context and t.status = Pending and "
                      "Clock.now < t.expiry_instant)", self.model)
        self.assertIn("pred revoke_list_invitations {", self.model)
        self.assertNotIn("pred read", self.model)
        self.assertNotIn("pred sweep", self.model)

    def test_each_plant_breaks_its_rule(self):
        self.assertEqual(len(self.against), 12)
        self.assertEqual({p: self.against[p] for p in ("re-resolved", "token-folded", "stored-expiry", "buggy")},
                         {"re-resolved": "Invariant 2.1", "token-folded": "Invariant 11.1", "stored-expiry": "State 7",
                          "buggy": "Invariant 2.1"})
        for plant, rule in self.against.items():
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule}", m)
            self.assertNotEqual(m.split("\n", 5)[5], self.model.split("\n", 4)[4], plant)
        self.assertIn("pred sweep {", self.plants["stored-expiry"])
        self.assertIn("Fold.f[p.token_digest] = Fold.f[Call.token_digest]", self.plants["token-folded"])

    def test_the_plant_table_is_the_pages_own(self):
        with self.assertRaises(SystemExit):
            AT.Printer(INVITATION).build("old-left-active", 6, 3)
        with self.assertRaises(SystemExit):
            AT.Printer(ASSIGNMENT).build("token-folded", 6, 3)


FAVORITE = ROOT / "library/atoms/favorite.idd"


class FavoriteTimeModel(unittest.TestCase):
    """Added by `proof: generated checks for Favorite`: build_toggle, a record marked and let go by the pair a Term names
    as two of its fields, each step printed by branch, and a plant table of the page's own."""

    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(FAVORITE)
        cls.model = cls.p.build(None, 6, 3)
        cls.against = plants_of(FAVORITE)
        cls.plants = {plant: AT.Printer(FAVORITE).build(plant, 6, 3) for plant in cls.against}

    def test_states_every_rule_over_time_it_has_a_form_for(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 2", "Identity 3", "Identity 4", "Identity 5", "State 1", "State 2", "State 3",
                                  "Invariant 1.1", "Invariant 2.1", "Invariant 2.2", "Invariant 2.3"])
        self.assertEqual(self.p.report["unstated"], [])

    def test_the_steps(self):
        self.assertIn("one sig Marked, Unmarked extends Status {}", self.model)
        self.assertIn("((no p: Favorites | p.person_reference = Call.person_reference and p.item_reference = "
                      "Call.item_reference) implies", self.model)
        self.assertIn("r.first_marked_instant' = Clock.now and\n        r.status' = Marked and", self.model)
        self.assertIn("(((p.status = Unmarked and\n          p.status' = Marked and", self.model)
        self.assertIn("(((p.status = Marked and\n          p.status' = Unmarked and", self.model)
        self.assertIn("assert Invariant11 { always all a, b: Favorites | a != b implies not (a.person_reference = "
                      "b.person_reference and a.item_reference = b.item_reference) }", self.model)
        self.assertNotIn("pred look_up", self.model)
        self.assertNotIn("pred list", self.model)
        self.assertNotIn("Allocated", self.model)

    def test_each_plant_breaks_its_rule(self):
        self.assertEqual(len(self.against), 8)
        for plant, rule in self.against.items():
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule}", m)
            self.assertNotEqual(m.split("\n", 5)[5], self.model.split("\n", 4)[4], plant)
        self.assertIn("Fold.item_reference[Call.item_reference]", self.plants["mark-normalizes-item"])
        self.assertIn("p.status' = p.status + Unmarked", self.plants["unmark-adds-status"])
        self.assertIn("Favorites' = Favorites - p", self.plants["unmark-removes"])

    def test_the_plant_table_is_the_pages_own(self):
        with self.assertRaises(SystemExit):
            AT.Printer(FAVORITE).build("token-folded", 6, 3)
        with self.assertRaises(SystemExit):
            AT.Printer(INVITATION).build("unmark-removes", 6, 3)


DUE_DATE = ROOT / "library/atoms/due-date.idd"


class DueDateTimeModel(unittest.TestCase):
    """Added by `proof: generated checks for Due Date`: build_upsert, a record set, moved and taken out by its key of one
    field, the refusal of a value outside a set of the page's a step's own condition, and a plant table of the page's
    own."""

    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(DUE_DATE)
        cls.model = cls.p.build(None, 6, 3)
        cls.against = plants_of(DUE_DATE)
        cls.plants = {plant: AT.Printer(DUE_DATE).build(plant, 6, 3) for plant in cls.against}

    def test_states_every_rule_over_time_it_has_a_form_for(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 2", "Identity 3", "State 1", "Invariant 1.1", "Invariant 2.1", "Invariant 3.1"])
        self.assertEqual(self.p.report["unstated"], [])
        self.assertEqual(self.p.report["guards left out"], ["Set: Operation 1, Operation 2, Operation 4 (a blank, "
                                                            "over-long or malformed value is no value of the model)"])

    def test_the_steps(self):
        self.assertIn("sig DateRange in DueDay {}", self.model)
        self.assertIn("((Call.due_day not in DateRange) implies unchanged", self.model)
        self.assertIn("((no p: DueDates | p.item_reference = Call.item_reference) implies\n      (some r: DueDate - "
                      "DueDates |\n        r.item_reference' = Call.item_reference and\n        r.due_day' = Call.due_day "
                      "and", self.model)
        self.assertIn("((p.due_day = Call.due_day and unchanged) or\n         (p.due_day != Call.due_day and\n"
                      "          p.due_day' = Call.due_day and\n          p.item_reference' = p.item_reference and",
                      self.model)
        self.assertIn("DueDates' = DueDates - p and (all t: DueDate | keep[t])", self.model)
        self.assertIn("assert Invariant31 { always all r: DueDates | r.due_day in DateRange }", self.model)
        self.assertIn("pred set_call {", self.model)
        self.assertNotIn("pred read", self.model)
        self.assertNotIn("Clock", self.model)

    def test_each_plant_breaks_its_rule(self):
        self.assertEqual(len(self.against), 6)
        for plant, rule in self.against.items():
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule}", m)
            self.assertNotEqual(m.split("\n", 5)[5], self.model.split("\n", 4)[4], plant)
        self.assertIn("r.item_reference' = Fold.item_reference[Call.item_reference]", self.plants["set-normalizes-reference"])
        self.assertNotIn("not in DateRange", self.plants["set-range-unchecked"])
        self.assertIn("no p.due_day'", self.plants["set-moves-to-no-day"])

    def test_the_plant_table_is_the_pages_own(self):
        with self.assertRaises(SystemExit):
            AT.Printer(DUE_DATE).build("unmark-removes", 6, 3)
        with self.assertRaises(SystemExit):
            AT.Printer(FAVORITE).build("set-rekeys", 6, 3)


DELETION_RECORD = ROOT / "library/atoms/deletion-record.idd"


class DeletionRecordTimeModel(unittest.TestCase):
    """Added by `proof: generated checks for Deletion Record`: build_once, a record recorded once by its key of two fields
    and never changed or taken out, the refusals the model's values carry a step's own conditions, and a plant table of
    the page's own."""

    @classmethod
    def setUpClass(cls):
        cls.p = AT.Printer(DELETION_RECORD)
        cls.model = cls.p.build(None, 6, 3)
        cls.against = plants_of(DELETION_RECORD)
        cls.plants = {plant: AT.Printer(DELETION_RECORD).build(plant, 6, 3) for plant in cls.against}

    def test_states_every_rule_over_time_it_has_a_form_for(self):
        stated = [s.split(":")[0] for s in self.p.report["stated"]]
        self.assertEqual(stated, ["Identity 2", "Identity 3", "Identity 4", "Identity 5", "State 1", "State 3", "State 4",
                                  "Operation 22", "Operation 23", "Operation 10", "Invariant 1.1", "Invariant 1.2",
                                  "Invariant 2.1", "Invariant 2.2", "Invariant 3.1", "Invariant 3.2", "Invariant 4.1",
                                  "Invariant 4.2", "Invariant 4.3", "Clock dependence 2", "String 1", "String 2",
                                  "String 3", "String 4", "Non-goal 13"])
        self.assertEqual(self.p.report["unstated"], [])
        # (the type test, then the key values' own, first among the invalid-request guards: group.py)
        self.assertTrue(self.p.report["guards left out"][0].startswith(
            "Record Destruction: Execution Contract Input 3, Operation 33, Operation 5, Operation 6, "))

    def test_the_step(self):
        self.assertIn("sig RecognizedKinds in AuthorityKind {}", self.model)
        self.assertIn("(((some p: DeletionRecords | p.destroyed_pattern = Call.destroyed_pattern and p.destroyed_id = "
                      "Call.destroyed_id) or Call.authority_kind not in RecognizedKinds or some Call.beside or some "
                      "Refused) implies unchanged", self.model)
        self.assertIn("r.destruction_instant' = Clock.now and\n        no r.beside' and", self.model)
        self.assertIn("assert Invariant21 { always all a, b: DeletionRecords | a != b implies (a.destroyed_pattern != "
                      "b.destroyed_pattern or a.destroyed_id != b.destroyed_id) }", self.model)
        self.assertIn("assert Invariant12 { always DeletionRecords in DeletionRecords' }", self.model)
        self.assertIn("pred record_destruction_call {", self.model)
        self.assertNotIn("pred read", self.model)
        self.assertNotIn("pred list", self.model)

    def test_each_plant_breaks_its_rule(self):
        self.assertEqual(len(self.against), 17)
        for plant, rule in self.against.items():
            m = self.plants[plant]
            self.assertIn(f"PLANTED FAULT: {plant} (against {rule}", m)
            self.assertNotEqual(m.split("\n", 5)[5], self.model.split("\n", 4)[4], plant)
        self.assertIn("r.destroyed_id' = Fold.destroyed_id[Call.destroyed_id]", self.plants["id-normalized"])
        self.assertIn("pred purge_call {", self.plants["purge-tombstone"])
        self.assertIn("r.beside' = Call.beside", self.plants["payload-kept"])
        self.assertIn("or some Call.beside) implies unchanged", self.plants["storage-failure-writes"])
        self.assertNotIn("or some Refused) implies unchanged", self.plants["storage-failure-writes"])

    def test_the_plant_table_is_the_pages_own(self):
        with self.assertRaises(SystemExit):
            AT.Printer(DELETION_RECORD).build("set-rekeys", 6, 3)
        with self.assertRaises(SystemExit):
            AT.Printer(DUE_DATE).build("purge-tombstone", 6, 3)


SHARED_TODO = ROOT / "library/apps/shared-todo/index.md"


# Owed (unit `bonds: a step id is an item, and Assignment's key need reads key item`, 2026-12-26): Assignment's
# `Term need key: key item; pairs assignments; on end Recall For Task.` meets Task's and List's offers in Shared Todo, so
# derive_bonds sorts it ambiguous and the page picks Task's offer by Bond instance 11. The generator keys a record only
# by a need derive_bonds sorts exact (alloy_app.py: `if not m or n["sort"] != "exact" ...: continue`; its docstring:
# "keyed as its atom's key need is served (derive_bonds.py's exact bonds ...)") and reads no Bond instance line, so the
# assignment's task key, App check 1's key assert and Bonds Key 3's on end Recall For Task are owed. The generator is
# taught nothing here (planning, 2026-12-25 19:01Z).
ASSIGNMENT_KEY_OWED = "Assignment's key need of item that pairs assignments"


class SharedTodoAppTimeModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import alloy_app as AA
        cls.AA = AA
        cls.p = AA.AppPrinter(SHARED_TODO)
        cls.model = cls.p.build(None, 6, 3)
        cls.plants = {name: AA.AppPrinter(SHARED_TODO).build(name, 6, 3) for name in AA.APP_PLANTS}

    def test_an_app_page_goes_to_the_app_printer_and_an_atom_page_does_not(self):
        self.assertTrue(self.AA.is_app(SHARED_TODO))
        self.assertFalse(self.AA.is_app(PAGE))

    def test_the_joined_records_are_keyed_by_the_derived_bonds(self):
        self.assertEqual(self.p.report["joined"], ["Permissions", "List", "Task", "Assignment"])
        # Assignment's key is owed (ASSIGNMENT_KEY_OWED, above): the need is ambiguous, picked by Bond instance 11
        self.assertFalse(any(k.startswith(ASSIGNMENT_KEY_OWED) for k in self.p.report["keys"]))
        self.assertIn("Task's key need of list id that pairs tasks <- List's key offer of list id", self.p.report["keys"])
        self.assertEqual(self.p.on_end, {"List": ("Task", "Delete List Tasks")})   # Task's on end Recall For Task owed
        for k, found in self.p.report["writes from"].items():
            self.assertNotIn("not found", found, k)

    def test_the_gate_and_the_checks_run_in_the_refusal_order(self):
        self.assertIn("(not holds[c, l, Author]) => refuse[Denied] else (not holds[c, nl, Author]) => refuse[Denied] "
                      "else (nl = l) => refuse[Refused] else (not onList[t, l]) => refuse[NotKnown] else (t in S.done) "
                      "=> refuse[NotKnown] else (nl not in S.lists) => refuse[NotKnown] else", self.model)
        # reassign (the unit `to-do app: one Assignee control`): Active For's answer splits it into two arms, Reassign For
        # Task where it answers an assignment and Assign where it answers none (Assignment Operation 26); the model reads
        # the arm a call stands under (resolve.py's `when`), so neither of the atoms' refusals (Operation 6, Operation 57)
        # is met, and the step ends the task's active assignment, if it has one, and stands a new one for the assignee
        self.assertIn("(not holds[c, l, Author]) => refuse[Denied] else (not onList[t, l]) => refuse[NotKnown] else (t in S.done) "
                      "=> refuse[NotKnown] else (not holds[x, l, Member]) => refuse[Denied] else (S.lists' = S.lists", self.model)
        step = self.model[self.model.index("pred step_reassign["):self.model.index("-- complete:")]
        self.assertNotIn("refuse[NotKnown] else (S.lists'", step.replace("(t in S.done) => refuse[NotKnown] else", ""),
                         "no refusal but App check 7, 1 and 22 stands before reassign's write")
        self.assertIn("S.activeA' = (S.activeA - { a: S.activeA | a.atask = t }) + na", step)
        self.assertIn("na.assignee = x", step)
        self.assertIn("(not holds[c, l, Member]) => refuse[Denied] else (not onList[t, l]) => refuse[NotKnown] else "
                      "(t in S.done) => refuse[NotKnown] else (some a: S.activeA | a.atask = t) => refuse[Refused]",
                      self.model)
        # drop and unassign (the unit `app: the plain cure for the author's override`, 2026-12-25, marks.md): App check 54
        # left the page with App check 53. drop is gated on `member` and calls Assignment's Release of the task id, the
        # caller as assignee, which answers `not-held` where another person holds the claim; unassign is gated on
        # `author` and calls Recall For Task. Owed: Release's writes and its `not-held`. The generator holds no form for
        # Release (WRITES and GUARDS name none), so the model's drop writes nothing past its gate and App check 1, and
        # by planning's decision of 2026-12-25 19:01Z no form is taught to alloy_app.py: stage F decides whether the
        # generated models stay receipts at all
        self.assertIn("(not holds[c, l, Member]) => refuse[Denied] else (not onList[t, l]) => refuse[NotKnown] else "
                      "(t in S.done) => refuse[NotKnown] else (S.lists' = S.lists and", self.model)
        self.assertNotIn("a.assignee != c) and not holds[c, l, Author]", self.model)
        self.assertNotIn(("Assignment", "Release"), self.AA.WRITES)
        self.assertNotIn(("Assignment", "Release"), self.AA.GUARDS)
        self.assertEqual(self.p.report["steps"]["drop"]["writes"], [])
        self.assertEqual(self.p.report["steps"]["unassign"]["gate"], ["Term need permission, `<list id>:author`"])
        self.assertEqual(self.p.report["steps"]["unassign"]["writes"], ["activeA"])

    def test_delete_list_cascades_by_the_atoms_on_end_calls(self):
        self.assertIn("S.tasks' = S.tasks - S.tlist.(l)", self.model)
        # the recall of each removed task's assignment (Bonds Key 3) is owed (ASSIGNMENT_KEY_OWED, above)
        self.assertNotIn("S.activeA' = S.activeA - { a: S.activeA | a.atask in S.tlist.(l) }", self.model)

    def test_the_rules_over_time(self):
        for a in ("A_Term_need_permission_list_id_author", "A_Term_need_permission_list_id_member",
                  "A_Term_need_permission_new_list_id_author", "A_App_answer_33", "A_App_check_7", "A_App_check_1", "A_App_check_22",
                  "A_Key_3_task", "A_Frame_grants", "A_Grant_taken_back",
                  "A_App_check_22_assignee", "A_App_check_42", "A_App_check_82", "A_App_check_24"):
            self.assertIn(f"assert {a} ", self.model)
            self.assertIn(f"check {a} for 3 but 6 Grant, 4 Assignment, 1..6 steps", self.model)
        # App check 1's key and Bonds Key 3's recall are owed (ASSIGNMENT_KEY_OWED, above): no assert stands for them
        for a in ("A_App_check_1_key", "A_Key_3_assignment"):
            self.assertNotIn(f"assert {a} ", self.model)
        # App check 54 left the page with the unit `app: the plain cure for the author's override` (2026-12-25): drop's
        # `not-held` is Assignment's Release's own, owed above, and no assert stands in its place
        self.assertNotIn("assert A_App_check_54 ", self.model)
        self.assertNotIn("App check 54", self.p.report["checks"])
        # the unit `app: the designs' moves that need no ruling` (2026-12-25): a done task is not-known at App check 1, whose
        # read is the row's Task's Read Active (App check 5 gone); App check 2 folded into App check 22; reassign's not-known
        # is Reassign For Task's own (Assignment Operation 57, App check 23 gone); App check 47 folded into App check 82
        for a in ("A_App_check_5", "A_App_check_23", "A_App_check_2", "A_App_check_47"):
            self.assertNotIn(f"assert {a} ", self.model)
        self.assertEqual(self.p.report["steps"]["reassign"]["checks"], ["App check 7", "App check 1", "App check 22"])
        # claim's glue line died at 96bb3190 (step 0 of `build: the live app takes sharing`): no glue, no glue assert
        self.assertNotIn("A_Glue_", self.model)
        # the gates the need line names over an actor id (bonds.md Term per-action field) are reported, not modeled
        self.assertEqual(self.p.report["gates left out"], [
            f"Term need permission, `{s}` of {a}: a scope over an actor id; the model's grants are on lists"
            for a, s in (("add agent", "<agent>:keeper"), ("remove agent", "<agent>:keeper"),
                         ("issue agent key", "<agent>:keeper"), ("revoke agent key", "<agent>:keeper"))])

    def test_reassign_answers_ok_from_a_task_no_one_is_on_and_from_one_someone_is_on(self):
        """The model has a step in which reassign answers Ok from a task no one is on (Assign's arm) and one from a task
        someone is on (Reassign For Task's): Alloy finds a trace of each (`run`), or the printer has read the two arms as
        calls the action always makes and reassign never ends well. Needs java and tools/alloy/alloy.jar."""
        import os, shutil, subprocess, tempfile
        java = shutil.which("java") or (os.environ.get("JAVA_HOME") and str(Path(os.environ["JAVA_HOME"]) / "bin/java"))
        jar = ROOT / "tools/alloy/alloy.jar"
        if not (java and Path(java).exists() and jar.exists()):
            self.skipTest("no java or no tools/alloy/alloy.jar")
        model = "\n".join(l for l in self.model.split("\n") if not l.startswith("check "))
        scope = "for 3 but 6 Grant, 4 Assignment, 1..6 steps"
        model += (f"\nrun ReassignFromNobody {{ eventually (some t: TaskId | (no a: S.activeA | a.atask = t) and after "
                  f"(S.act = A_reassign and S.onT = t and S.ans = Ok)) }} {scope}\n"
                  f"run ReassignFromSomeone {{ eventually (some t: TaskId | (some a: S.activeA | a.atask = t) and after "
                  f"(S.act = A_reassign and S.onT = t and S.ans = Ok)) }} {scope}\n")
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "reassign.als").write_text(model)
            r = subprocess.run([java, "-jar", str(jar), "exec", "-f", "-c", "Reassign*", "-o", str(Path(d) / "out"),
                                str(Path(d) / "reassign.als")], capture_output=True, text=True, timeout=600)
        self.assertEqual(r.returncode, 0, r.stderr[-400:])
        said = (r.stdout + r.stderr).replace("\x08", "")        # the analyzer's table goes to stderr, with its progress backspaced
        self.assertRegex(said, r"run\s+ReassignFromNobody\s+0\s+1/1\s+SAT")
        self.assertRegex(said, r"run\s+ReassignFromSomeone\s+0\s+1/1\s+SAT")

    def test_each_plant_breaks_its_line(self):
        self.assertEqual(len(self.plants), 9)
        # the two plants on Bonds Key 3's recall break no line while that recall is owed (ASSIGNMENT_KEY_OWED, above)
        owed = {"delete-no-recall", "tla-delete-no-recall"}
        for name, m in self.plants.items():
            self.assertIn(f"PLANTED FAULT `{name}`", m)
            if name in owed:
                self.assertEqual(m.split("\n", 2)[2], self.model.split("\n", 1)[1], name)
            else:
                self.assertNotEqual(m.split("\n", 2)[2], self.model.split("\n", 1)[1], name)
        self.assertIn("a: S.asg | k in S.tasks", self.plants["answer-from-history"])
        self.assertIn("(not holds[c, l, Member]) => refuse[Denied] else (not onList[t, l]) => refuse[NotKnown] else "
                      "(t in S.done) => refuse[NotKnown] else (not holds[x, l, Member])", self.plants["wrong-scope"])
        self.assertNotIn("(not holds[c, nl, Author])", self.plants["finer-unchecked"])
        self.assertIn("(not onList[t, l]) => refuse[NotKnown] else (not holds[c, l, Author]) => refuse[Denied]",
                      self.plants["read-before-gate"])
        self.assertNotIn("a.atask in S.tlist.(l) }", self.plants["delete-no-recall"])
        self.assertEqual(self.plants["delete-no-recall"].split("\n", 2)[2],
                         self.plants["tla-delete-no-recall"].split("\n", 2)[2])

    def test_an_atom_page_prints_as_before(self):
        with self.assertRaises(SystemExit):
            AT.main(["x", str(PAGE), "--plant", "wrong-scope"])


if __name__ == "__main__":
    unittest.main()
