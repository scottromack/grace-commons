#!/usr/bin/env python3
"""Specs made wrong on purpose (unit `spec-first: the tree's type, the check and the interpreter are Hydra modules`, step 5): List's term with
one rule changed so that one point of the check (tools/spec/spec_check.py) must refuse it, and each refusal is named by its point and action.
The check's TypeScript print and its Rocq print must refuse the same ones for the same reason.

    python3 tools/spec/planted.py          the plants and what each must be refused for
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import carry  # noqa: E402
import spec_term  # noqa: E402

ROOT = HERE.parents[1]
INJ, REC, STR = carry.inject, carry.record, carry.string


def rules_of(term: dict) -> list:
    return next(f["term"] for f in term["record"]["fields"] if f["name"] == "rules")["list"]


def run_of(rule: dict):
    """(the variant of the Run, its arguments by name) of a rule of one call, else None."""
    f = rule["inject"]["field"]
    if f["name"] != "PRun":
        return None
    g = f["term"]["inject"]["field"]
    t = g["term"]
    return g["name"], ({x["name"]: x["term"] for x in t["record"]["fields"]} if "record" in t else {"a": t})


def s_of(term: dict) -> str:
    return term["literal"]["string"]


def find(term: dict, variant: str, **want) -> int:
    hits = [i for i, r in enumerate(rules_of(term)) if (x := run_of(r)) and x[0] == variant and all(s_of(x[1][k]) == v for k, v in want.items())]
    if len(hits) != 1:
        raise ValueError(f"{variant} {want}: {len(hits)} rules")
    return hits[0]


def plants(term: dict) -> list[tuple[str, dict, set[tuple[str, str]]]]:
    out = []

    def make(name, edit, expect):
        t = copy.deepcopy(term)
        edit(rules_of(t))
        out.append((name, t, set(expect)))
    base = rules_of(term)
    rename_act = "act_2"

    def p1(rs):   # a second effect rule on Rename's name, under the condition of the first: both give the one field a value
        i = find(term, "RReplaceIf", a=rename_act)
        c = copy.deepcopy(rs[i])
        fields = c["inject"]["field"]["term"]["inject"]["field"]["term"]["record"]["fields"]
        for f in fields:
            if f["name"] == "val":
                f["term"] = INJ("Val", "VBlank", "unit")
        rs.append(c)
    make("two effect rules on one field", p1, [("two-writes-one-field", rename_act)])
    make("a MUST NOT write over an effect", lambda rs: rs.append(INJ("Rule", "PRun", INJ("Run", "RNoWrite", STR(rename_act)))),
         [("nowrite-over-effect", rename_act)])
    make("a field read with no guard", lambda rs: rs.pop(find(term, "RRefuse", a=rename_act, rfs="rfs_2_4")),
         [("read-unguarded", rename_act), ("refusal-no-rule", rename_act)])
    make("an answer covered twice", lambda rs: rs.append(copy.deepcopy(rs[find(term, "RAnswer", a=rename_act)])), [("answer-twice", rename_act)])
    make("an answer not covered", lambda rs: rs.pop(find(term, "RAnswer", a=rename_act)), [("answer-missing", rename_act)])
    make("a refusal on the refuses line no rule gives", lambda rs: rs.pop(find(term, "RRefuse", a=rename_act, rfs="rfs_2_2")),
         [("refusal-no-rule", rename_act)])

    def p7(rs):   # Read's second answer rule said with OR: not of the form the check decides
        i = find(term, "RAnswerIf", a="act_4", pay="pay_4_2")
        cmp_ = REC("CmpOfArgs", [("val", INJ("Val", "VRef", INJ("Ref", "RBare", STR("inp_4_1")))), ("op", INJ("Op", "OEq", "unit")), ("val2", INJ("Val", "VBlank", "unit"))])
        cond = INJ("Cond", "COr", REC("COrArgs", [("cmp", INJ("Cmp", "CmpOf", cmp_)), ("disj", {"list": [INJ("Disj", "DisjOf", INJ("Cmp", "CmpOf", cmp_))]})]))
        fields = rs[i]["inject"]["field"]["term"]["inject"]["field"]["term"]["record"]["fields"]
        for f in fields:
            if f["name"] == "cond":
                f["term"] = cond
    make("a pair of conditions the check does not decide", p7, [("not-canonical", "act_4")])
    return out


def main() -> int:
    term, _ = spec_term.spec_term(ROOT / "library" / "atoms" / "list.idd")
    for name, _t, expect in plants(term):
        print(f"{name}: refused for {sorted(expect)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
