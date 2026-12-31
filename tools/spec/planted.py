#!/usr/bin/env python3
"""Specs made wrong on purpose (unit `spec-first: the tree's type, the check and the interpreter are Hydra modules`, step 5, and unit
`spec-first: what no build can keep is refused by the check, and each refusal answers in its place`, steps 3 and 4): List's term with
one rule changed so that one point of the check (tools/spec/spec_check.py) must refuse it, and each refusal is named by its point and action.
The check's TypeScript print and its Rocq print must refuse the same ones for the same reason.

`answers(term)` are specs the check passes and the calls each must answer as the page says: two rules replacing two fields of one record
(one put, both fields changed), a refusal answered where it stands on the refuses line, a page's bounds counted by the page.

    python3 tools/spec/planted.py          the plants and what each must be refused for, and the answers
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


TYPE = f"{carry.T.MODULE}."
UNIT = None


def view(t):
    """A term as nested Python values, editable: a string, None (unit), a list, {"tag", "value", "T"} (a variant), {"R": type, field: ...} (a record)."""
    if t == "unit":
        return UNIT
    if "literal" in t:
        return t["literal"]["string"]
    if "list" in t:
        return [view(x) for x in t["list"]]
    if "inject" in t:
        f = t["inject"]["field"]
        return {"tag": f["name"], "value": view(f["term"]), "T": t["inject"]["typeName"]}
    if "record" in t:
        return {"R": t["record"]["typeName"], **{f["name"]: view(f["term"]) for f in t["record"]["fields"]}}
    raise ValueError(f"a term of no form: {str(t)[:80]}")


def unview(v):
    if v is None:
        return "unit"
    if isinstance(v, str):
        return STR(v)
    if isinstance(v, list):
        return {"list": [unview(x) for x in v]}
    if "tag" in v:
        return {"inject": {"typeName": v["T"], "field": {"name": v["tag"], "term": unview(v["value"])}}}
    return {"record": {"typeName": v["R"], "fields": [{"name": k, "term": unview(x)} for k, x in v.items() if k != "R"]}}


def V(cat, tag, value=None):
    return {"tag": tag, "value": value, "T": TYPE + cat}


def R(name, **fields):
    return {"R": TYPE + name, **fields}


def snake(*words):
    return V("Snake", "MkSnake", [V("Sw", "SwOf", w) for w in words])


def run(tag, **fields):
    return V("Rule", "PRun", V("Run", tag, R(tag + "Args", **fields)))


def ref(i):
    return V("Val", "VRef", V("Ref", "RCarried", i))


def stored(f):
    return V("Val", "VStored", R("VStoredArgs", r="rec_1", fld=f))


def cmp_(val, op, val2):
    return V("Cmp", "CmpOf", R("CmpOfArgs", val=val, op=V("Op", op), val2=val2))


def disj(m):
    return V("Disj", "DisjOf", m)


def or_cond(a, b):
    return V("Cond", "COr", R("COrArgs", cmp=a, disj=[disj(b)]))


def ops_of(v):
    return [e["value"] for e in v["entries"] if e["tag"] == "EntryOp"]


def sigc_of(op):
    return op["sig"]["value"]["sigc"]["value"]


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
                f["term"] = INJ("Val", "VRef", INJ("Ref", "RBare", STR("inp_2_1")))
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

    def p8(t):   # Read's one input is spelled list_ident: no input of Read is spelled as the key of a list, list id
        ents = next(f["term"] for f in t["record"]["fields"] if f["name"] == "entries")["list"]
        n = 0
        for e in ents:
            g = e["inject"]["field"]
            if g["name"] != "EntryOp":
                continue
            sig = {x["name"]: x["term"] for x in g["term"]["record"]["fields"]}["sig"]
            sigc = {x["name"]: x["term"] for x in sig["inject"]["field"]["term"]["record"]["fields"]}["sigc"]
            call = {x["name"]: x["term"] for x in sigc["inject"]["field"]["term"]["record"]["fields"]}
            for sn in call["snake2"]["list"]:
                words = sn["inject"]["field"]["term"]["list"]
                if [w["inject"]["field"]["term"]["literal"]["string"] for w in words] == ["list", "id"] and g["term"]["record"]["fields"][0]["term"]["inject"]["field"]["term"]["inject"]["field"]["term"]["list"][0]["literal"]["string"] == "Read":
                    words[1]["inject"]["field"]["term"]["literal"]["string"] = "ident"
                    n += 1
        if n != 1:
            raise ValueError(f"Read List's input: {n} edits")
    t8 = copy.deepcopy(term)
    p8(t8)
    out.append(("an action addresses a record by an input that is not spelled as its key", t8, {("no-key-input", "act_4")}))

    def made(name, edit, expect):   # one thing changed in the term as a view
        v = view(copy.deepcopy(term))
        edit(v)
        out.append((name, unview(v), set(expect)))
    rs = lambda v: v["rules"]
    ops = ops_of
    make_ = made
    # B2: two rules replace one field and the second is said with OR, with no MUST NOT write rule beside to say it (planning's B2)
    def b2(v):
        del rs(v)[17]
        rs(v).append(run("RReplaceIf", a="act_2", cond=or_cond(cmp_(ref("inp_2_2"), "ONeq", stored("fld_1_2")), cmp_(ref("inp_2_2"), "ONeq", stored("fld_1_2"))),
                         r="rec_1", f="fld_1_2", val=ref("inp_2_2")))
    make_("two rules replace one field, one said with OR", b2, [("not-canonical", "act_2")])

    def c(v):
        rs(v)[16] = run("RAnswerIf", a="act_2", cond=or_cond(cmp_(ref("inp_2_2"), "OEq", stored("fld_1_2")), cmp_(ref("inp_2_2"), "OEq", stored("fld_1_3"))), pay="pay_2_1")
    make_("the action's one answer rule holds only under an OR", c, [("not-canonical", "act_2")])
    make_("a take out and a replace of one record in one action",
          lambda v: rs(v).append(run("RReplace", a="act_3", r="rec_1", f="fld_1_2", val=ref("inp_3_1"))), [("takeout-and-replace", "act_3")])
    make_("a refusal reads a field of the record before the refusal for the missing record",
          lambda v: rs(v).append(run("RRefuse", a="act_2", cond=V("Cond", "CCmp", cmp_(ref("inp_2_2"), "ONeq", stored("fld_1_3"))), rfs="rfs_2_3")),
          [("read-unguarded", "act_2")])

    def f(v):   # EXISTS said for the list id, denied for another input
        sigc_of(ops(v)[3])["snake2"].append(snake("other", "id"))
        rs(v)[21]["value"]["value"]["cond"]["value"]["ref"]["value"] = "inp_4_2"
    make_("EXISTS said for one input and denied for another", f, [("answer-twice", "act_4")])

    def g(v):
        rs(v)[6]["value"]["value"]["val"] = V("Val", "VBlank")
    make_("a field replaced with blank", g, [("replace-not-text", "act_2")])
    make_("a record given a field no input and no key gives", lambda v: sigc_of(ops(v)[0])["snake2"].__setitem__(1, snake("owner")), [("carry-broken", "act_1")])
    make_("an action takes the list id from its caller", lambda v: sigc_of(ops(v)[0])["snake2"].append(snake("list", "id")), [("take-from-caller", "act_1")])

    def k(v):   # Rename's refuses line without invalid-request, the others one place nearer
        sigr = ops(v)[1]["sig"]["value"]["sigr"]["value"]
        del sigr[0]
        for x in rs(v):
            y = x["value"]["value"] if x["tag"] == "PRun" else None
            if isinstance(y, dict) and y.get("a") == "act_2" and "rfs" in y:
                y["rfs"] = "rfs_2_" + str(int(y["rfs"].split("_")[-1]) - 1)
    make_("an action with an effect rule whose refuses line lists no invalid-request", k, [("no-invalid-request", "act_2")])

    def m(v):
        r = copy.deepcopy(rs(v)[0])
        r["value"]["value"]["fld"] = "fld_1_2"
        rs(v).append(r)
    make_("two rules identify a record by two fields", m, [("identify-twice", "")])

    def n(v):   # EXISTS for an input that is not the key's, behind which a read of the record stands
        sigc_of(ops(v)[1])["snake2"].append(snake("other", "id"))
        rs(v)[15]["value"]["value"]["cond"]["value"]["ref"]["value"] = "inp_2_3"
    make_("EXISTS for an input that is not the record's key guards a read of it", n, [("read-unguarded", "act_2")])

    def bounds(v):
        i = next(i for i, l in enumerate(v["lines"]) if l["tag"] == "LBounds")
        v["lines"].insert(i + 1, copy.deepcopy(v["lines"][i]))
    make_("a page of two bounds, inputs no rule names an answer over the cap of", bounds, [("bound-unnamed", "act_2"), ("bound-unnamed", "act_3"), ("bound-unnamed", "act_4")])
    make_("an answer reads a field of a record the rule says is not there", lambda v: rs(v)[21]["value"]["value"].__setitem__("pay", "pay_4_1"), [("read-unguarded", "act_4")])
    return out


NOT = None            # an input that is no string
STORE = [{"rec": "rec_1", "cells": [["fld_1_1", "L1"], ["fld_1_2", "a"], ["fld_1_3", "u"]]}]
RENAME, DELETE, READ, MAKE = "act_2", "act_3", "act_4", "act_1"


def answers(term: dict) -> list[dict]:
    """Specs the check passes and calls each must answer as the page says. The host: blank is the empty string, malformed is a string that starts
    with `!`, a length is the string's own in code points, the bounds are the case's (3 where it gives none). A call is (action, inputs, allocated id)
    over the case's store; an expected outcome is written as tools/spec/check.ts writes it."""
    out = []

    def case(name, edit, calls, bounds=(3,), store=STORE):
        v = view(copy.deepcopy(term))
        edit(v)
        out.append({"name": name, "term": unview(v), "bounds": list(bounds), "store": store, "calls": [{"action": a, "inputs": i, "allocated": "N1", "expect": e} for a, i, e in calls]})
    rs = lambda v: v["rules"]
    put = lambda *cells: "put rec_1(" + ",".join(f"fld_1_{k + 1}={c}" for k, c in enumerate(cells)) + ")"
    # A: two rules replace two fields of the one record: one put, each field changed
    case("two rules replace two fields of one record",
         lambda v: rs(v).append(run("RReplaceIf", a=RENAME, cond=V("Cond", "CCmp", cmp_(ref("inp_2_2"), "ONeq", stored("fld_1_2"))), r="rec_1", f="fld_1_3", val=ref("inp_2_2"))),
         [(RENAME, ["L1", "b"], f"answered member ok [{put('L1', 'b', 'b')}]"), (RENAME, ["L1", "a"], "answered member ok []")])

    # L: unknown-list is first on Rename's refuses line, invalid-request second
    def l(v):
        sigr = ops_of(v)[1]["sig"]["value"]["sigr"]["value"]
        sigr.insert(0, sigr.pop(3))
        for x in rs(v):
            y = x["value"]["value"] if x["tag"] == "PRun" else None
            if isinstance(y, dict) and y.get("a") == RENAME and "rfs" in y:
                y["rfs"] = "rfs_2_" + {"2": "3", "3": "4", "4": "1"}[y["rfs"].split("_")[-1]]
    case("a refusal answered where it stands on the refuses line", l, [
        (RENAME, ["L2", "!x"], "refused unknown-list"), (RENAME, ["L2", NOT], "refused unknown-list"),
        (RENAME, ["!L", "b"], "refused invalid-request"), (RENAME, [NOT, "b"], "refused invalid-request"), (RENAME, ["abcd", "b"], "refused invalid-request"),
        (RENAME, ["", "b"], "refused unknown-list"), (RENAME, ["L1", "!x"], "refused invalid-request"), (RENAME, ["L1", NOT], "refused invalid-request"),
        (RENAME, ["L2", "b"], "refused unknown-list"), (RENAME, ["L1", "b"], f"answered member ok [{put('L1', 'b', 'u')}]")])
    # O: the page has one Term bounds line and the host hands over two values
    case("a page's bounds are counted by the page", lambda v: None, [(DELETE, ["LLLL"], "refused invalid-request"), (DELETE, ["L1"], "answered member ok [remove rec_1 L1]")], bounds=(3, 5))
    return out


def main() -> int:
    term, _ = spec_term.spec_term(ROOT / "library" / "atoms" / "list.idd")
    for name, _t, expect in plants(term):
        print(f"{name}: refused for {sorted(expect)}")
    for a in answers(term):
        print(f"{a['name']}: {len(a['calls'])} calls")
    return 0


if __name__ == "__main__":
    sys.exit(main())
