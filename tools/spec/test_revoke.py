#!/usr/bin/env python3
"""Tests of [Revoke] of Credential (unit `spec-first: [Revoke] of Credential has its meaning, and both theorems are said of it`, steps 8 to 10).

    python3 tools/spec/test_revoke.py

With GRACE_HYDRA and GRACE_HYDRA_RUN set (as tools/spec/test_interpreter.py asks), the check's and the interpreter's TypeScript print run on Credential's
own page and on Credential's term made wrong on purpose, one thing at a time:
  - the check: [Revoke] has no problem of its own, and each plant that makes one is refused for the point that names it, in [Revoke] and nowhere else;
  - the interpreter: the calls of [Revoke] the page's case table says, each answered as it says (the writes are a record put once), and each plant the check
    passes answers one of them differently.
What is not here is named in rounds/side/revoke-meaning/left.md (the comparison with today's printed [Revoke] is tools/spec/compare_revoke.ts).
"""
from __future__ import annotations

import copy
import json
import os
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import harness  # noqa: E402
import spec_term  # noqa: E402

HYDRA, RUN = os.environ.get("GRACE_HYDRA"), os.environ.get("GRACE_HYDRA_RUN")
REVOKE = "act_4"


def part(term: dict, name: str) -> list:
    return next(f["term"] for f in term["record"]["fields"] if f["name"] == name)["list"]


def field(rec: dict, name: str) -> dict:
    return next(f for f in rec["record"]["fields"] if f["name"] == name)


def rule_fields(rule: dict) -> tuple[str, dict]:
    """(the rule's kind, and its arguments by name): `PRun/ERefuse`, `PRun/EAnswer`, `PLat/UStand`, `PLat/URecList`, the kind of a check, or the name of its form."""
    f = rule["inject"]["field"]
    if f["name"] == "PLat":
        args = {x["name"]: x["term"] for x in f["term"]["record"]["fields"]}
        lf = args["lat"]["inject"]["field"]
        if lf["name"] != "LEff":
            return "PLat/" + lf["name"], args
        la = {x["name"]: x["term"] for x in lf["term"]["record"]["fields"]}
        return "PLat/" + la["ueff"]["inject"]["field"]["name"], {**args, **la}
    if f["name"] != "PRun":
        return f["name"], {}
    args = {x["name"]: x["term"] for x in f["term"]["inject"]["field"]["term"]["record"]["fields"]}
    return "PRun/" + args["eff"]["inject"]["field"]["name"], args


def revoke_rules(term: dict, kind: str) -> list[int]:
    return [i for i, r in enumerate(part(term, "rules")) if (k := rule_fields(r))[0] == kind and k[1].get("a", {}).get("literal", {}).get("string") == REVOKE]


def ueff_of(rule: dict) -> dict:
    """The record of a UStand or URecList rule: its `r` and its `mem` or `rce`."""
    f = rule["inject"]["field"]["term"]["record"]["fields"]
    lat = next(x for x in f if x["name"] == "lat")["term"]["inject"]["field"]["term"]["record"]["fields"]
    return next(x for x in lat if x["name"] == "ueff")["term"]["inject"]["field"]["term"]


def credential() -> dict:
    term, _ = spec_term.spec_term(ROOT / "library" / "atoms" / "credential.idd")
    return term


# ---- a name's words in the tree: MkNm [words]
def nm_words(nm: dict) -> list:
    return nm["inject"]["field"]["term"]["list"]


def entry_of(term: dict, kind: str, proj: str) -> dict:
    """The entry of Kind: `kind` whose Projection line is `proj`."""
    for e in part(term, "entries"):
        g = e["inject"]["field"]
        if g["name"] != "EntryOf":
            continue
        fs = {x["name"]: x["term"] for x in g["term"]["record"]["fields"]}
        if fs["kindv"]["inject"]["field"]["name"] == kind and any(l["inject"]["field"]["name"] == "EProj" and l["inject"]["field"]["term"]["literal"]["string"] == proj for l in fs["eln"]["list"]):
            return fs
    raise AssertionError((kind, proj))


def set_member_set(term: dict, proj: str, words: list[str]) -> None:
    fs = entry_of(term, "KMember", proj)
    for l in fs["eln"]["list"]:
        if l["inject"]["field"]["name"] == "EMemberOf":
            nm_words(l["inject"]["field"]["term"])[:] = [{"literal": {"string": w}} for w in words]


def set_heading(term: dict, old: list[str], words: list[str]) -> None:
    """The heading of the Field entry headed `old` (a field is found by its heading: the entry's Projection is a snake name), made `words`."""
    for e in part(term, "entries"):
        g = e["inject"]["field"]
        if g["name"] != "EntryOf":
            continue
        fs = {x["name"]: x["term"] for x in g["term"]["record"]["fields"]}
        ws = nm_words(fs["hd"]["inject"]["field"]["term"])
        if fs["kindv"]["inject"]["field"]["name"] == "KField" and [w["literal"]["string"] for w in ws] == old:
            ws[:] = [{"literal": {"string": w}} for w in words]
            return
    raise AssertionError(old)


def refusal_rules(term: dict) -> list[int]:
    return revoke_rules(term, "PRun/ERefuse")


SAME = ("the refusal rules out of their line's order",)


def plants(term: dict) -> list[tuple[str, dict, set[tuple[str, str]]]]:
    out = []

    def make(name, edit, expect):
        t = copy.deepcopy(term)
        edit(t)
        out.append((name, t, set(expect)))

    def second_put(t):       # the rule that stands the credential in revoked, twice: two rules of one field that can both hold
        rs = part(t, "rules")
        rs.insert(revoke_rules(t, "PLat/UStand")[0], copy.deepcopy(rs[revoke_rules(t, "PLat/UStand")[0]]))

    def out_of_order(t):     # the refusal rules in another order than the refuses line's: the line says which is answered (Execution Contract Refusal 1), not the rules' places
        rs = part(t, "rules")
        a, b = refusal_rules(t)[0], refusal_rules(t)[2]
        rs[a], rs[b] = rs[b], rs[a]

    def instant_left_out(t):
        f = ueff_of(part(t, "rules")[revoke_rules(t, "PLat/URecList")[0]])["record"]["fields"]
        items = next(x for x in f if x["name"] == "rce")["term"]["list"]
        items[:] = [i for i in items if "UNow" not in json.dumps(i)]

    def stand_in_rotated(t):
        f = ueff_of(part(t, "rules")[revoke_rules(t, "PLat/UStand")[0]])["record"]["fields"]
        next(x for x in f if x["name"] == "mem")["term"]["literal"]["string"] = "mem_2"

    def reference_on_reason_field(t):       # the reference item names the verifier, a field no input of [Revoke] is spelled as
        f = ueff_of(part(t, "rules")[revoke_rules(t, "PLat/URecList")[0]])["record"]["fields"]
        items = next(x for x in f if x["name"] == "rce")["term"]["list"]
        for i in items:
            g = i["inject"]["field"]
            if g["name"] == "RcF":
                next(x for x in g["term"]["record"]["fields"] if x["name"] == "fld")["term"]["literal"]["string"] = "fld_1_6"

    def id_not_a_string_input(t):           # the credential id left out of the list of string inputs: a credential id over the bound is answered by no rule of the page
        for l in part(t, "lines"):
            g = l["inject"]["field"]
            if g["name"] == "LList":
                items = next(x for x in g["term"]["record"]["fields"] if x["name"] == "ite")["term"]["list"]
                items[:] = [i for i in items if "fld_1_1" not in json.dumps(i)]

    make("a member whose set is no field's", lambda t: set_member_set(t, "revoked", ["the", "credential", "standing"]), [("form-without-a-meaning", REVOKE)])
    make("a member whose set is two fields'", lambda t: set_heading(t, ["Effective", "Status"], ["Status"]), [("form-without-a-meaning", REVOKE)])
    make("a second put of the status", second_put, [("two-writes-one-field", REVOKE)])
    make("the refusal rules out of their line's order", out_of_order, [])
    make("a revoke that leaves the instant out", instant_left_out, [])
    make("a revoke that stands the credential in rotated", stand_in_rotated, [])
    make("a field recorded by its own name that no input is spelled as", reference_on_reason_field, [("form-without-a-meaning", REVOKE), ("input-unrecorded", REVOKE)])
    make("a credential id no list of string inputs names", id_not_a_string_input, [("bound-unnamed", REVOKE)])
    return out


# ---- the calls: the page's case table of [Revoke], one store of one credential each
def store(status: str, expiry: str | None = None, extra: list[tuple[str, str]] | None = None) -> list[dict]:
    cells = [("fld_1_1", "c1"), ("fld_1_2", "p"), ("fld_1_3", "t"), ("fld_1_4", "pi"), ("fld_1_7", status), ("fld_1_8", "t1")]
    if expiry is not None:
        cells.append(("fld_1_9", expiry))
    return [{"rec": "rec_1", "cells": [list(c) for c in cells + (extra or [])]}]


def put(status: str, *extra: tuple[str, str], expiry: str | None = None) -> str:
    cells = [("fld_1_1", "c1"), ("fld_1_2", "p"), ("fld_1_3", "t"), ("fld_1_4", "pi"), ("fld_1_7", status), ("fld_1_8", "t1")]
    if expiry is not None:
        cells.append(("fld_1_9", expiry))
    return "answered member revoked [put rec_1(" + ",".join(f"{a}={b}" for a, b in cells + list(extra)) + ")]"


REVOKED = put("revoked", ("fld_1_13", "r"), ("fld_1_14", "y"), ("fld_1_12", "t5"))
# (name, store, [(inputs, expected)]) : the call is [Revoke](credential id, revoked by reference, reason) at now = t5
TABLE = [
    ("the credential active and live, the inputs good", store("active"),
     [(["c1", "r", "y"], REVOKED), (["c2", "r", "y"], "refused not-known"), (["c1", "", "y"], "refused invalid-request"), (["c1", "r", ""], "refused invalid-request"),
      (["c1", "r", "yyyy"], "refused invalid-request"), (["c1", "rrrr", "y"], "refused invalid-request"), (["cccc", "r", "y"], "refused not-known")]),
    ("the credential active and its expiry after now", store("active", "t9"), [(["c1", "r", "y"], put("revoked", ("fld_1_13", "r"), ("fld_1_14", "y"), ("fld_1_12", "t5"), expiry="t9"))]),
    ("the credential active and its expiry equal to now: lapsed", store("active", "t5"), [(["c1", "r", "y"], "refused already-terminal")]),
    ("the credential active and its expiry before now: lapsed", store("active", "t1"), [(["c1", "r", "y"], "refused already-terminal")]),
    ("the credential rotated: a blank reason answers already-terminal, the refuses line's first", store("rotated"),
     [(["c1", "r", "y"], "refused already-terminal"), (["c1", "r", ""], "refused already-terminal")]),
    ("the credential revoked", store("revoked"), [(["c1", "r", "y"], "refused already-terminal")]),
]


def cases(spec: dict, prefix: str = "") -> list[dict]:
    return [{"name": f"{prefix}{name}", "term": spec, "bounds": [3, 3, 3, 3], "store": st,
             "calls": [{"action": REVOKE, "inputs": i, "allocated": "N1", "expect": e, "now": "t5"} for i, e in calls]} for name, st, calls in TABLE]


@unittest.skipUnless(HYDRA and RUN, "needs GRACE_HYDRA and GRACE_HYDRA_RUN")
class Revoke(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.term = credential()
        cls.plants = plants(cls.term)
        specs = {"Credential": cls.term, **{name: t for name, t, _ in cls.plants}}
        cs = cases(cls.term, "right: ") + [c for name, t, e in cls.plants for c in (lambda cs_: [cs_[0], cs_[4]])(cases(t, f"{name}: "))]
        cls.got = harness.in_run_folder(Path(RUN), "check.ts", {"plants.json": json.dumps(specs), "answers.json": json.dumps(cs), "defs.json": "[]"})

    def revoke_points(self, name):
        return sorted({(p["point"], p["action"]) for p in self.got["problems"][name] if p["action"] == REVOKE})

    def test_revoke_has_no_problem_on_credentials_own_page(self):
        self.assertEqual(self.revoke_points("Credential"), [])

    def test_each_plant_is_refused_in_revoke_for_the_point_that_names_it_and_a_plant_the_check_passes_is_not(self):
        for name, _, expect in self.plants:
            self.assertEqual(self.revoke_points(name), sorted(expect), name)

    def test_the_plants_leave_the_other_actions_of_credential_as_they_were_but_the_one_that_reads_a_heading_two_ways(self):
        base = {(p["point"], p["action"]) for p in self.got["problems"]["Credential"] if p["action"] != REVOKE}
        for name, _, _ in self.plants:
            if name in ("a member whose set is two fields'", "a member whose set is no field's"):
                continue
            self.assertEqual({(p["point"], p["action"]) for p in self.got["problems"][name] if p["action"] != REVOKE}, base, name)

    def test_the_page_s_case_table_of_revoke_is_answered_as_it_says_and_the_record_is_put_once(self):
        for name, _, calls in TABLE:
            self.assertEqual(self.got["answers"][f"right: {name}"], [e for _, e in calls], name)

    def test_each_plant_the_check_passes_answers_a_call_of_the_table_differently(self):
        first = TABLE[0][0]
        for name, _, expect in self.plants:
            if expect or name in SAME:
                continue
            self.assertNotEqual(self.got["answers"][f"{name}: {first}"], [e for _, e in TABLE[0][2]], name)

    def test_the_refusal_rules_in_another_order_answer_every_call_as_the_refuses_line_says(self):
        for name in SAME:
            for k in (0, 4):
                self.assertEqual(self.got["answers"][f"{name}: {TABLE[k][0]}"], [e for _, e in TABLE[k][2]], (name, k))

    def test_every_call_of_revoke_over_the_fixed_set_is_answered_as_todays_print_does_but_two_findings(self):
        """4,536 calls (step 9): 3,204 the same. 1,296 the contract's: a malformed id, or none, today's print looks up and answers not-known, the page has
        the contract refuse it first (Execution Contract Input 10, Refusal 2), the page's known difference. 36 are the finding: an active credential whose
        stored expiry is blank (no field a record carries lacks one, State 2 says MAY carry, so it is a store the page makes no case of): today's print reads
        its lifecycle guard (Operation 29 through Term live) on the text, so the blank is a given expiry that reads lapsed and it answers already-terminal;
        the page's Term live says *expiry instant EQUALS blank OR now PRECEDES it*, so the credential is live and a revoke goes on (answers revoked, or
        invalid-request for a blank reason or reference, over the bound...)."""
        out = harness.compare_revoke(Path(RUN))
        self.assertEqual((out["compared"], out["same"]), (4536, 3204))
        self.assertEqual(out["knownDifferences"], {"id NOT": 648, 'id "\\ud800"': 648})
        self.assertEqual(out["todayThrows"], {})
        self.assertEqual({k: v["calls"] for k, v in out["differenceGroups"].items()},
                         {"active, expiry blank: today refused already-terminal; interpreter answered revoked, 1 write": 1,
                          "active, expiry blank: today refused already-terminal; interpreter refused invalid-request": 35})


if __name__ == "__main__":
    unittest.main()
