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
    """(the shape of a rule of one call as the units before this one named it, its arguments by name) of a rule of one call, else None. A rule of one
    call is an action, a condition or none, and one effect: the shape is the effect's, with `If` where the rule has a condition, and the arguments
    are the action and the effect's string (`rfs` of a refusal, `pay` of an answer)."""
    f = rule["inject"]["field"]
    if f["name"] != "PRun":
        return None
    g = f["term"]["inject"]["field"]
    t = g["term"]
    d = {x["name"]: x["term"] for x in t["record"]["fields"]}
    e = d["eff"]["inject"]["field"]
    iff = "If" if d["cnd"]["inject"]["field"]["name"] == "CIf" else ""
    if e["name"] == "ERefuse":
        return "RRefuse", {"a": d["a"], "rfs": e["term"]}
    if e["name"] == "EAnswer":
        return "RAnswer" + iff, {"a": d["a"], "pay": e["term"]}
    if e["name"] == "ENoWrite":
        return "RNoWrite" + iff, {"a": d["a"]}
    if e["name"] == "ETakeOut":
        return "RTakeOut", {"a": d["a"]}
    verb = {x["name"]: x["term"] for x in e["term"]["record"]["fields"]}["verb"]["inject"]["field"]["name"]
    return ("RGive" if verb == "VGive" else "RReplace" + iff), {"a": d["a"]}


def args_of(rule: dict) -> dict:
    """The arguments of a rule of one call as the term holds them: a, cnd and eff."""
    return {x["name"]: x for x in rule["inject"]["field"]["term"]["inject"]["field"]["term"]["record"]["fields"]}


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


def do(a, eff, cond=None):
    """A rule of one call: an action, a condition or none, and one effect."""
    return V("Rule", "PRun", V("Run", "RDo", R("RDoArgs", a=a, cnd=V("Cnd", "CIf", cond) if cond is not None else V("Cnd", "CNone"), eff=eff)))


def e_set(verb, r, f, src):
    return V("Eff", "ESet", R("ESetArgs", verb=V("Verb", verb), r=r, fld=f, src=src))


def run(tag, **fields):
    """A rule of one call as the units before this one said it (the effect and whether the rule has a condition), made as one."""
    a, cond = fields["a"], fields.get("cond")
    if tag in ("RRefuse",):
        return do(a, V("Eff", "ERefuse", fields["rfs"]), cond)
    if tag in ("RAnswer", "RAnswerIf"):
        return do(a, V("Eff", "EAnswer", fields["pay"]), cond)
    if tag in ("RReplace", "RReplaceIf"):
        return do(a, e_set("VReplace", fields["r"], fields["f"], V("Src", "SVal", fields["val"])), cond)
    if tag == "RGive":
        return do(a, e_set("VGive", fields["r"], fields["fld"], V("Src", "SHost")), cond)
    if tag == "RTakeOut":
        return do(a, V("Eff", "ETakeOut", fields["r"]), cond)
    if tag in ("RNoWrite", "RNoWriteIf"):
        return do(a, V("Eff", "ENoWrite"), cond)
    raise ValueError(tag)


def eff_of(x):
    """The effect of a rule of one call, as a view, else None."""
    return x["value"]["value"]["eff"] if x["tag"] == "PRun" else None


def refuses(x, rfs=None):
    e = eff_of(x)
    return e is not None and e["tag"] == "ERefuse" and (rfs is None or e["value"] == rfs)


def drop_carry(v, fld):
    """The rule that says every list carries its fields no longer says it of one field, nor does an answer read it (a field a rule of the action gives a value is a field a spec leaves off that rule)."""
    for x in v["rules"]:
        if x["tag"] == "PChk" and x["value"]["tag"] == "BCarry":
            fae = x["value"]["value"]["fae"]
            fae[:] = [e for e in fae if e["value"]["fld"] != fld]
    for op in ops_of(v):   # and no answer of the list reads it: an answer reads only fields every record carries
        for arm in op["sig"]["value"]["siga"]["value"]:
            if arm["tag"] == "ArmCall":
                arm["value"]["fle"][:] = [e for e in arm["value"]["fle"] if e["value"]["fld"] != fld]


def ref(i):
    return V("Val", "VRef", V("Ref", "RCarried", i))


def stored(f):
    return V("Val", "VStored", R("VStoredArgs", r="rec_1", fld=f))


def cmp_(val, op, val2):
    return V("Cmp", "CmpOf", R("CmpOfArgs", val=val, op=V("Op", op), val2=val2))


def part(c):
    return V("Prt", "PCmp", c)


def C1(c):
    """A condition of one comparison."""
    return V("Cond", "COne", part(c))


def or_cond(a, b):
    return V("Cond", "COr", R("COrArgs", prt=part(a), prto=[V("PrtO", "PrtOOf", part(b))]))


def ops_of(v):
    return [e["value"] for e in v["entries"] if e["tag"] == "EntryOp"]


def sigc_of(op):
    return op["sig"]["value"]["sigc"]["value"]


# The answers of an action read by cases (unit `spec-first: an action with three answers or more is shown covered, case by case`): Rename's one answer rule is
# put in place by several, each a conjunction of signed comparisons. An atom is a comparison of two values and is said with `EQUALS` (its sign true) or
# `DOES NOT EQUAL` (false); the nine atoms below differ in a side each, so none is the denial of another.
def _atom_sides():
    blank = V("Val", "VBlank")
    return [(ref("inp_2_1"), blank), (ref("inp_2_2"), blank), (ref("inp_2_1"), stored("fld_1_1")), (ref("inp_2_2"), stored("fld_1_2")), (ref("inp_2_2"), stored("fld_1_3")),
            (ref("inp_2_1"), stored("fld_1_2")), (ref("inp_2_1"), stored("fld_1_3")), (ref("inp_2_2"), stored("fld_1_1")), (ref("inp_2_1"), ref("inp_2_2"))]


def signed(k, positive):
    """The comparison of atom k (from 0) with its sign."""
    x, y = _atom_sides()[k]
    return cmp_(x, "OEq" if positive else "ONeq", y)


def conj_cond(*lits):
    """A condition of signed atoms, `(k, sign)` each: one comparison, or a conjunction of them."""
    cs = [signed(k, pos) for k, pos in lits]
    if len(cs) == 1:
        return C1(cs[0])
    return V("Cond", "CAnd", R("CAndArgs", prt=part(cs[0]), prta=[V("PrtA", "PrtAOf", part(c)) for c in cs[1:]]))


def answers_by(v, *rules):
    """Rename's one answer rule is put in place by one rule for each list of signed atoms, each answering as it did."""
    v["rules"][16:17] = [run("RAnswerIf", a="act_2", cond=conj_cond(*lits), pay="pay_2_1") for lits in rules]


def name_optional(v):   # Rename's name may be left out or blank and no rule refuses it: a blank name would replace the name with nothing, and every list carries a name
    sigc_of(ops_of(v)[1])["snake2"][1]["tag"] = "MkSnakeOpt"
    ops_of(v)[1]["sig"]["value"]["sigr"]["value"].pop(2)
    v["rules"][:] = [x for x in v["rules"] if not refuses(x, "rfs_2_3")]
    for x in v["rules"]:
        if refuses(x) and x["value"]["value"]["a"] == "act_2" and eff_of(x)["value"] == "rfs_2_4":
            eff_of(x)["value"] = "rfs_2_3"


def author_optional(v):   # Make's author may be left out or blank, and no rule refuses it
    op = ops_of(v)[0]
    sigc_of(op)["snake2"][1]["tag"] = "MkSnakeOpt"
    op["sig"]["value"]["sigr"]["value"].pop(2)               # invalid-author leaves the refuses line with the rule that named it (Operation 3)
    v["rules"][:] = [x for x in v["rules"] if not refuses(x, "rfs_1_3")]
    for x in v["rules"]:
        if refuses(x) and x["value"]["value"]["a"] == "act_1" and eff_of(x)["value"] == "rfs_1_4":
            eff_of(x)["value"] = "rfs_1_3"


def parameter_of(word):   # the entry of an input (Kind: Parameter, Parameter of, Projection): read where its Projection is a word of a signature, or now
    return V("Entry", "EntryOf", R("EntryOfArgs", hd=V("Hd", "H4", V("Nm", "MkNm", ["Probe"])), kindv=V("KindV", "KParameter"),
                                   eln=[V("ELn", "EParamOf", V("Nm", "MkNm", ["Read"])), V("ELn", "EProj", word)]))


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
        eff = args_of(c)["eff"]["term"]["inject"]["field"]["term"]["record"]["fields"]
        for f in eff:
            if f["name"] == "src":
                f["term"] = INJ("Src", "SVal", INJ("Val", "VRef", INJ("Ref", "RBare", STR("inp_2_1"))))
        rs.append(c)
    make("two effect rules on one field", p1, [("two-writes-one-field", rename_act)])
    make("a MUST NOT write over an effect", lambda rs: rs.append(INJ("Rule", "PRun", INJ("Run", "RDo", REC("RDoArgs", [("a", STR(rename_act)), ("cnd", INJ("Cnd", "CNone", "unit")), ("eff", INJ("Eff", "ENoWrite", "unit"))])))),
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
        cond = INJ("Cond", "COr", REC("COrArgs", [("prt", INJ("Prt", "PCmp", INJ("Cmp", "CmpOf", cmp_))), ("prto", {"list": [INJ("PrtO", "PrtOOf", INJ("Prt", "PCmp", INJ("Cmp", "CmpOf", cmp_)))]})]))
        fields = rs[i]["inject"]["field"]["term"]["inject"]["field"]["term"]["record"]["fields"]
        for f in fields:
            if f["name"] == "cnd":
                f["term"] = INJ("Cnd", "CIf", cond)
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
          lambda v: rs(v).append(run("RRefuse", a="act_2", cond=C1(cmp_(ref("inp_2_2"), "ONeq", stored("fld_1_3"))), rfs="rfs_2_3")),
          [("read-unguarded", "act_2")])

    def f(v):   # EXISTS said for the list id, denied for another input
        sigc_of(ops(v)[3])["snake2"].append(snake("other", "id"))
        rs(v)[21]["value"]["value"]["cnd"]["value"]["value"]["value"]["ref"]["value"] = "inp_4_2"
    make_("EXISTS said for one input and denied for another", f, [("answer-twice", "act_4")])

    def g(v):
        eff_of(rs(v)[6])["value"]["src"] = V("Src", "SVal", V("Val", "VBlank"))
    make_("a field every record carries replaced with blank: the field is left with nothing", g, [("carry-broken", "act_2")])

    def g_bound(v):
        eff_of(rs(v)[6])["value"]["src"] = V("Src", "SVal", V("Val", "VBound", "bnd_1"))
    make_("a field replaced with a bound", g_bound, [("replace-not-text", "act_2")])
    make_("a record given a field no input and no key gives", lambda v: sigc_of(ops(v)[0])["snake2"].__setitem__(1, snake("owner")), [("carry-broken", "act_1")])
    make_("an action takes the list id from its caller", lambda v: sigc_of(ops(v)[0])["snake2"].append(snake("list", "id")), [("take-from-caller", "act_1")])

    def k(v):   # Rename's refuses line without invalid-request, the others one place nearer
        sigr = ops(v)[1]["sig"]["value"]["sigr"]["value"]
        del sigr[0]
        for x in rs(v):
            if refuses(x) and x["value"]["value"]["a"] == "act_2":
                x["value"]["value"]["eff"]["value"] = "rfs_2_" + str(int(eff_of(x)["value"].split("_")[-1]) - 1)
    make_("an action with an effect rule whose refuses line lists no invalid-request", k, [("no-invalid-request", "act_2")])

    def m(v):
        r = copy.deepcopy(rs(v)[0])
        r["value"]["value"]["fld"] = "fld_1_2"
        rs(v).append(r)
    make_("two rules identify a record by two fields", m, [("identify-twice", "")])

    def n(v):   # EXISTS for an input that is not the key's, behind which a read of the record stands
        sigc_of(ops(v)[1])["snake2"].append(snake("other", "id"))
        rs(v)[15]["value"]["value"]["cnd"]["value"]["value"]["value"]["ref"]["value"] = "inp_2_3"
    make_("EXISTS for an input that is not the record's key guards a read of it", n, [("read-unguarded", "act_2")])

    def bounds(v):
        i = next(i for i, l in enumerate(v["lines"]) if l["tag"] in ("LBounds", "LBounds1"))
        v["lines"].insert(i + 1, copy.deepcopy(v["lines"][i]))
    make_("a page of two bounds, inputs no rule names an answer over the cap of", bounds, [("bound-unnamed", "act_2"), ("bound-unnamed", "act_3"), ("bound-unnamed", "act_4")])
    make_("an answer reads a field of a record the rule says is not there", lambda v: rs(v)[21]["value"]["value"]["eff"].__setitem__("value", "pay_4_1"), [("read-unguarded", "act_4")])

    def read_refused(v):   # P: Read refuses a missing list by a rule of its own and lists no invalid-request: a bad id decides no refusal and the read answers
        op = ops(v)[3]["sig"]["value"]
        ops(v)[3]["sig"] = V("Sig", "SigOf", R("SigOfArgs", sigc=op["sigc"], siga=op["siga"], sigr=V("SigR", "SigRefuses", [V("Rf", "RfOf", "unknown-list")])))
        rs(v)[20] = run("RRefuse", a="act_4", cond=V("Cond", "COne", V("Prt", "PNoEx", R("PNoExArgs", r="rec_1", ref=V("Ref", "RBare", "inp_4_1")))), rfs="rfs_4_1")
        rs(v)[21] = run("RAnswer", a="act_4", pay="pay_4_1")
    make_("a read that refuses a missing list by a rule and lists no invalid-request", read_refused, [("no-invalid-request", "act_4")])

    def read_and(v):   # Read refuses a missing list only where the id is also over its cap: no list EXISTS under AND guards nothing, and the read of the list is unguarded
        op = ops(v)[3]["sig"]["value"]
        ops(v)[3]["sig"] = V("Sig", "SigOf", R("SigOfArgs", sigc=op["sigc"], siga=op["siga"], sigr=V("SigR", "SigRefuses", [V("Rf", "RfOf", "invalid-request"), V("Rf", "RfOf", "unknown-list")])))
        nl = V("Prt", "PNoEx", R("PNoExArgs", r="rec_1", ref=V("Ref", "RBare", "inp_4_1")))
        oc = V("Prt", "PCmp", cmp_(ref("inp_4_1"), "OExc", V("Val", "VBound", "bnd_1")))
        rs(v)[20] = run("RRefuse", a="act_4", cond=V("Cond", "CAnd", R("CAndArgs", prt=nl, prta=[V("PrtA", "PrtAOf", oc)])), rfs="rfs_4_2")
        rs(v)[21] = run("RAnswer", a="act_4", pay="pay_4_1")
    make_("a read that refuses a missing list only where the id is also over its cap", read_and, [("read-unguarded", "act_4")])

    def key_replaced(v):   # Q: the list id is replaced: the put goes in under the new id and the old list stands
        rs(v).append(run("RReplace", a="act_2", r="rec_1", f="fld_1_1", val=ref("inp_2_2")))
        del rs(v)[17]
    make_("the key of a record is replaced", key_replaced, [("replace-key", "act_2")])

    def give_and_name(v):   # R: Rename gives a new list and names the one it renames
        rs(v).append(run("RGive", a="act_2", r="rec_1", fld="fld_1_1"))
        ops(v)[1]["sig"]["value"]["siga"]["value"][0] = V("Arm", "ArmFld", R("ArmFldArgs", r="rec_1", fld="fld_1_1"))
        sigc_of(ops(v)[1])["snake2"].append(snake("author"))
        del rs(v)[17]
    make_("one action gives a record and names another of its kind", give_and_name, [("give-and-name", "act_2"), ("input-unrecorded", "act_2"), ("replace-new-record", "act_2")])

    def host_gives_name(v):   # T: the host gives the name, and the list id is left to no one
        eff_of(rs(v)[5])["value"]["fld"] = "fld_1_2"
        del rs(v)[4]["value"]["value"]["fae"][0]
        ops(v)[0]["sig"]["value"]["siga"]["value"][0]["value"]["fld"] = "fld_1_2"
    make_("the host gives a field other than the key", host_gives_name, [("host-gives-nonkey", "act_1"), ("give-held-field", "act_1")])

    def give_if(v):   # the host gives the list its id only where the name is not blank: a list made under no condition is no longer the one Make answers
        rs(v)[5] = run("RGive", a="act_1", r="rec_1", fld="fld_1_1", cond=C1(cmp_(V("Val", "VRef", V("Ref", "RBare", "inp_1_1")), "ONeq", V("Val", "VBlank"))))
    make_("a record the action gives only where a condition holds is addressed by no input", give_if, [("no-key-input", "act_1")])

    def uncarried(v):   # U: no rule says a list carries an author, and no input gives one; Read answers it
        del rs(v)[4]["value"]["value"]["fae"][2]
        del sigc_of(ops(v)[0])["snake2"][1]
        del rs(v)[13]
        ops(v)[0]["sig"]["value"]["sigr"]["value"][:] = [V("Rf", "RfOf", w) for w in ("invalid-request", "invalid-name", "storage-failure")]
    make_("an answer reads a field no rule says a record carries", uncarried, [("read-uncarried", "act_4")])

    def unrecorded(v):   # Y: Rename takes an author too, and no rule says what becomes of it (Input 4: a kept input is recorded)
        sigc_of(ops(v)[1])["snake2"].append(snake("author"))
    make_("an action replaces a record and takes an input no rule writes", unrecorded, [("input-unrecorded", "act_2")])

    def invalid_unsaid(v):   # Z: Read takes a name too, and no rule looks it up (Input 8, 10)
        sigc_of(ops(v)[3])["snake2"].append(snake("name"))
    make_("an action with an input no answer rule looks up lists no invalid-request", invalid_unsaid, [("no-invalid-request", "act_4")])

    def taken_out(v):   # AB: Delete answers the list's name, and the list is taken out
        ops(v)[2]["sig"]["value"]["siga"]["value"][0] = V("Arm", "ArmFld", R("ArmFldArgs", r="rec_1", fld="fld_1_2"))
    make_("an answer reads a field of a record the action takes out", taken_out, [("answer-of-taken-out", "act_3"), ("read-unguarded", "act_3")])

    def off_line(v):   # AC: Rename has a second refusal rule that gives a refusal no place of its refuses line holds
        r = copy.deepcopy(next(x for x in rs(v) if refuses(x, "rfs_2_2")))
        r["value"]["value"]["eff"]["value"] = "rfs_2_9"
        rs(v).append(r)
    make_("a refusal rule gives a refusal that stands at no place of the refuses line", off_line, [("refusal-off-line", "act_2")])

    def undeclared(v):   # AD: Make gives and answers a second kind of record, rec_2, that no Term records line declares (it is identified and carries its key)
        for k in (0, 4):
            r = copy.deepcopy(rs(v)[k])
            r["value"]["value"]["r"] = "rec_2"
            if k == 4:
                r["value"]["value"]["fae"] = r["value"]["value"]["fae"][:1]
                for e in r["value"]["value"]["fae"]:
                    e["value"]["r"] = "rec_2"
            rs(v).append(r)
        g = eff_of(next(x for x in rs(v) if x["tag"] == "PRun" and x["value"]["value"]["eff"]["tag"] == "ESet" and x["value"]["value"]["eff"]["value"]["verb"]["tag"] == "VGive"))["value"]
        g["r"] = "rec_2"
        ops(v)[0]["sig"]["value"]["siga"]["value"][0]["value"]["r"] = "rec_2"
    make_("an action gives a record no Term records line declares", undeclared, [("record-undeclared", "act_1")])

    def arm_missing(v):   # AE: Make's answer rule names an arm Make does not have: no answer is read and the call has no outcome
        next(x for x in rs(v) if x["tag"] == "PRun" and x["value"]["value"]["eff"]["tag"] == "EAnswer" and x["value"]["value"]["a"] == "act_1")["value"]["value"]["eff"]["value"] = "pay_1_9"
    make_("an answer rule names an arm its action does not have", arm_missing, [("arm-missing", "act_1")])

    def member_undeclared(v):   # AF: Rename answers a member no entry of Kind: Member declares
        ops(v)[1]["sig"]["value"]["siga"]["value"][0] = V("Arm", "ArmMem", "mem_99")
    make_("an answer arm names a member nothing declares", member_undeclared, [("member-undeclared", "act_2")])

    def bound_undeclared(v):   # AG: a refusal rule names an answer for Rename's name over a bound the page does not declare: it never holds, and a name over the page's cap is bad with no refusal given
        rs(v).append(run("RRefuse", a="act_2", cond=C1(cmp_(ref("inp_2_2"), "OExc", V("Val", "VBound", "bnd_9"))), rfs="rfs_2_4"))
    make_("a refusal rule names an answer over a bound the page does not declare", bound_undeclared, [("bound-undeclared", "act_2")])

    # unit `spec-first: what an action answers has one form for each thing`, step 4: the grammar reads nine forms of an arm that no run gives a meaning
    def form_plant(arm):
        def plant(v):
            ops(v)[1]["sig"]["value"]["siga"]["value"][0] = arm
        return plant
    for what, arm in (("a member and a value set", V("Arm", "ArmSet", R("ArmSetArgs", mem="mem_1", vs="vs_1"))),
                      ("a record, whole", V("Arm", "ArmRec", R("ArmRecArgs", r="rec_1", rsn="rsn_1"))),
                      ("some fields of one record", V("Arm", "ArmRecCall", R("ArmRecCallArgs", r="rec_1", rsn="rsn_1", fle=[V("FlE", "FlOf", R("FlOfArgs", r="rec_1", fld="fld_1_1"))]))),
                      ("every record", V("Arm", "ArmEveryRec", R("ArmEveryRecArgs", r="rec_1", rsn="rsn_1"))),
                      ("every one of a field", V("Arm", "ArmEveryFld", R("ArmEveryFldArgs", r="rec_1", fld="fld_1_1"))),
                      ("every record's fields", V("Arm", "ArmEveryCall", R("ArmEveryCallArgs", r="rec_1", rsn="rsn_1", fle=[V("FlE", "FlOf", R("FlOfArgs", r="rec_1", fld="fld_1_1"))]))),
                      ("a name the page cites", V("Arm", "ArmCite", "cit_1")),
                      ("a member and names it cites", V("Arm", "ArmCiteCall", R("ArmCiteCallArgs", mem="mem_1", cit=["cit_1"]))),
                      ("a term the page defines", V("Arm", "ArmTrm", "trm_1"))):
        make_(f"an answer arm is {what}: a form no run gives a meaning", form_plant(arm), [("form-without-a-meaning", "act_2")])

    # unit `spec-first: every rule of Credential and Task has one tree, or is named`, step 5: the grammar reads an operator, a comparison and a value no run gives a meaning yet
    for what, cmp_plant in (("a comparison that says an id is malformed", V("Cmp", "CLat", V("UCmp", "UMal", ref("inp_2_1")))),
                            ("a comparison that says a name is not malformed", V("Cmp", "CLat", V("UCmp", "UNmal", ref("inp_2_2")))),
                            ("a value of a kind no run gives a meaning yet", cmp_(ref("inp_2_2"), "OEq", V("Val", "VLat", V("UVal", "UNorm", "inp_2_2"))))):
        make_(f"a refusal rule has {what}: a form no run gives a meaning",
              lambda v, c=cmp_plant: rs(v).append(run("RRefuse", a="act_2", cond=C1(c), rfs="rfs_2_4")), [("form-without-a-meaning", "act_2")])

    # unit `spec-first: a set by its name, a name for several actions, and the rest of Credential's calls are read`: what the grammar now reads of a set, an effect, a host function and a bar, each a form no run gives a meaning
    for what, cmp_plant in (("a value IS IN a set the page names", V("Cmp", "CLat", V("UCmp", "UIn", R("UInArgs", val=ref("inp_2_2"), setn="set_1")))),
                            ("a value IS NOT IN a set the page names", V("Cmp", "CLat", V("UCmp", "UNin", R("UNinArgs", val=ref("inp_2_2"), setn="set_1")))),
                            ("an input of a kind a Term line names EQUALS a bound", V("Cmp", "CLat", V("UCmp", "UAny", R("UAnyArgs", nmv="nmv_1", op=V("Op", "OEq"), val=ref("inp_2_2"))))),
                            ("a string input of a name no line lists EXCEEDS a bound", V("Cmp", "CLat", V("UCmp", "UAny", R("UAnyArgs", nmv="nmv_1", op=V("Op", "OExc"), val=V("Val", "VBound", "bnd_1"))))),
                            ("a string input of a name no line lists DOES NOT EXCEED a bound", V("Cmp", "CLat", V("UCmp", "UAny", R("UAnyArgs", nmv="nmv_1", op=V("Op", "ONexc"), val=V("Val", "VBound", "bnd_1")))))):
        make_(f"a refusal rule has {what}: a form no run gives a meaning",
              lambda v, c=cmp_plant: rs(v).append(run("RRefuse", a="act_2", cond=C1(c), rfs="rfs_2_4")), [("form-without-a-meaning", "act_2")])
    lat = lambda a, l: V("Rule", "PLat", R("PLatArgs", a=a, lat=l))
    make_("a condition says a host function takes a value: a rule of the fifth kind, no run gives it a meaning",
          lambda v: rs(v).append(run("RRefuse", a="act_2", cond=V("Cond", "COne", V("Prt", "PU", V("UPrt", "UFnTakes", R("UFnTakesArgs", nmv="nmv_1", val=ref("inp_2_2"))))), rfs="rfs_2_3")),
          [("form-without-a-meaning", "act_2")])
    make_("an action answers a member by its name: a rule of the fifth kind, no run gives it a meaning",
          lambda v: rs(v).append(lat("act_2", V("Lat", "LEff", R("LEffArgs", cnd=V("Cnd", "CNone"), ueff=V("UEff", "UAnswerArm", "pys_2_1"))))), [("form-without-a-meaning", "act_2")])
    make_("an action answers every matching record: a rule of the fifth kind, no run gives it a meaning",
          lambda v: rs(v).append(lat("act_2", V("Lat", "LEff", R("LEffArgs", cnd=V("Cnd", "CNone"), ueff=V("UEff", "UAnswerEvery", "rec_1"))))), [("form-without-a-meaning", "act_2")])
    make_("a bar on an effect with no duty to have it, ONLY IF: a rule of the fifth kind, no run gives it a meaning",
          lambda v: rs(v).append(lat("act_2", V("Lat", "LOnly", R("LOnlyArgs", bar=V("Bar", "BarRec", R("BarRecArgs", r="rec_1", fld="fld_1_2")),
                                                                 cnn=V("Cnn", "CnnC", C1(cmp_(ref("inp_2_2"), "OEq", V("Val", "VBlank")))))))), [("form-without-a-meaning", "act_2")])

    # unit `spec-first: a name a Term line defines by a condition is read as that condition`, step 7: a name a line defines through itself, straight or by another name, and a
    # name a rule's condition leans on that no line defines
    is_ = lambda n: V("DPrt", "DpIs", R("DpIsArgs", r="rec_1", nmv=n))
    blank_of = lambda f: V("DPrt", "DpCmp", R("DpCmpArgs", r="rec_1", fld=f, op=V("Op", "OEq"), dval=V("DVal", "DvBlank", "rec_1")))
    defn = lambda n, *ps: V("Line", "LDef", V("Def", "DefOne", R("DefOneArgs", nmv=n, r="rec_1", dcn=V("Dcn", "DcAnd", R("DcAndArgs", r="rec_1", dprt=list(ps))))))
    make_("a name a line defines through itself", lambda v: v["lines"].append(defn("nmv_1", is_("nmv_1"))), [("definition-order", "nmv_1")])
    make_("two names each defined by the other's line", lambda v: v["lines"].extend([defn("nmv_1", blank_of("fld_1_2"), is_("nmv_2")), defn("nmv_2", is_("nmv_1"))]),
          [("definition-order", "nmv_1"), ("definition-order", "nmv_2")])
    make_("a name that leans on a line below its own, and one that leans on it", lambda v: v["lines"].extend([defn("nmv_1", is_("nmv_2")), defn("nmv_2", blank_of("fld_1_2")), defn("nmv_3", is_("nmv_1"))]),
          [("definition-order", "nmv_1"), ("definition-order", "nmv_3")])
    make_("three names in a ring, and a fourth that leans on it", lambda v: v["lines"].extend([defn("nmv_1", is_("nmv_2")), defn("nmv_2", is_("nmv_3")), defn("nmv_3", is_("nmv_1")),
                                                                                                  defn("nmv_4", is_("nmv_1"))]),
          [("definition-order", "nmv_1"), ("definition-order", "nmv_2"), ("definition-order", "nmv_3"), ("definition-order", "nmv_4")])
    lean = lambda n: run("RRefuse", a="act_2", cond=V("Cond", "COne", V("Prt", "PU", V("UPrt", "UIs", R("UIsArgs", r="rec_1", nmv=n)))), rfs="rfs_2_3")
    make_("a rule's condition leans on a name no line defines", lambda v: rs(v).append(lean("nmv_1")), [("form-without-a-meaning", "act_2"), ("read-unguarded", "act_2")])
    make_("a rule's condition leans on a name a line defines", lambda v: (v["lines"].append(defn("nmv_1", blank_of("fld_1_2"))), rs(v).append(lean("nmv_1"))), [("read-unguarded", "act_2")])
    make_("a rule's condition leans on a name a line defines by a name no line defines", lambda v: (v["lines"].append(defn("nmv_1", is_("nmv_2"))), rs(v).append(lean("nmv_1"))),
          [("definition-order", "nmv_1"), ("form-without-a-meaning", "act_2"), ("read-unguarded", "act_2")])
    other = lambda n: V("Line", "LDef", V("Def", "DefOne", R("DefOneArgs", nmv=n, r="rec_2", dcn=V("Dcn", "DcOne", R("DcOneArgs", r="rec_2", dprt=V("DPrt", "DpCmp", R("DpCmpArgs", r="rec_2", fld="fld_2_1", op=V("Op", "OEq"), dval=V("DVal", "DvBlank", "rec_2"))))))))
    filled = V("DPrt", "DpCmp", R("DpCmpArgs", r="rec_1", fld="fld_1_2", op=V("Op", "ONeq"), dval=V("DVal", "DvBlank", "rec_1")))
    make_("a name two lines define, each the other's denial", lambda v: (v["lines"].extend([defn("nmv_1", blank_of("fld_1_2")), defn("nmv_1", filled)]), rs(v).append(lean("nmv_1"))),
          [("definition-order", "nmv_1"), ("form-without-a-meaning", "act_2"), ("read-unguarded", "act_2")])
    make_("a rule says of the list a name a line defines of another record", lambda v: (v["lines"].append(other("nmv_1")), rs(v).append(lean("nmv_1"))),
          [("form-without-a-meaning", "act_2"), ("read-unguarded", "act_2")])
    make_("a name of the list whose line reads another record", lambda v: v["lines"].append(V("Line", "LDef", V("Def", "DefOne", R("DefOneArgs", nmv="nmv_1", r="rec_1", dcn=V("Dcn", "DcOne", R("DcOneArgs", r="rec_1", dprt=V("DPrt", "DpCmp", R("DpCmpArgs", r="rec_2", fld="fld_2_1", op=V("Op", "OEq"), dval=V("DVal", "DvBlank", "rec_2"))))))))),
          [("definition-order", "nmv_1")])
    make_("a name of the list that leans on a name of another record", lambda v: v["lines"].extend([other("nmv_1"), defn("nmv_2", is_("nmv_1"))]), [("definition-order", "nmv_2")])
    lists_ = lambda n, *items: V("Line", "LList", R("LListArgs", nmv=n, ite=list(items)))
    l_fld, l_nmv = (lambda f: V("Ite", "ItFld", R("ItFldArgs", r="rec_1", fld=f))), (lambda n: V("Ite", "ItNmv", n))
    over = lambda n: run("RRefuse", a="act_2", cond=C1(V("Cmp", "CLat", V("UCmp", "UAny", R("UAnyArgs", nmv=n, op=V("Op", "OExc"), val=V("Val", "VBound", "bnd_1"))))), rfs="rfs_2_4")
    for what, lines_, n in (("two lines list", [lists_("nmv_1", l_fld("fld_1_1")), lists_("nmv_1", l_fld("fld_1_2"))], "nmv_1"),
                            ("lists a name a line below lists", [lists_("nmv_2", l_nmv("nmv_1"), l_fld("fld_1_2")), lists_("nmv_1", l_fld("fld_1_1"))], "nmv_2"),
                            ("lists a name no line lists", [lists_("nmv_2", l_nmv("nmv_1"), l_fld("fld_1_2"))], "nmv_2"),
                            ("lists itself", [lists_("nmv_1", l_nmv("nmv_1"), l_fld("fld_1_2"))], "nmv_1")):
        make_(f"a string input of a name EXCEEDS a bound, and the name is one {what}" if what.startswith("two") else f"a string input of a name EXCEEDS a bound, and the name {what}",
              lambda v, ls=lines_, m=n: (v["lines"].extend(ls), rs(v).append(over(m))), [("form-without-a-meaning", "act_2")])
    make_("a name a line lists and a line defines by a condition, and a string input of it EXCEEDS a bound", lambda v: (v["lines"].extend([defn("nmv_1", blank_of("fld_1_2")), lists_("nmv_1", l_fld("fld_1_1"))]), rs(v).append(over("nmv_1"))),
          [("definition-order", "nmv_1"), ("form-without-a-meaning", "act_2")])
    found = lambda qn, n, i: run("RRefuse", a="act_2", cond=V("Cond", "COne", V("Prt", "PU", V("UPrt", "UFound", R("UFoundArgs", qn=V("Qn", qn), nmv=n, ref=V("Ref", "RBare", i))))), rfs="rfs_2_4")
    make_("a record found by an id that is not the record's key", lambda v: (v["lines"].append(defn("nmv_1", blank_of("fld_1_2"))), rs(v).append(found("QnNo", "nmv_1", "inp_2_2"))),
          [("form-without-a-meaning", "act_2")])
    make_("another record found by its id and a name", lambda v: (v["lines"].append(defn("nmv_1", blank_of("fld_1_2"))), rs(v).append(found("QnAnother", "nmv_1", "inp_2_1"))),
          [("form-without-a-meaning", "act_2")])
    make_("a record found by its id and a name no line defines", lambda v: rs(v).append(found("QnA", "nmv_1", "inp_2_1")),
          [("form-without-a-meaning", "act_2")])
    make_("a field is said both to be one a record MAY carry and one EVERY record MUST carry", lambda v: rs(v).append(V("Rule", "PChk", V("Chk", "BMayCarry", R("BMayCarryArgs", r="rec_1", fld="fld_1_2")))),
          [("carry-both-ways", "")])

    # unit `spec-first: a rule is one condition and one effect, and a check is the rule it cites`, step 3
    make_("a rule that refuses and has no condition", lambda v: rs(v).append(run("RRefuse", a="act_2", rfs="rfs_2_3")), [("refusal-no-condition", "act_2")])
    make_("a field of a record the action gives is replaced", lambda v: rs(v).append(run("RReplace", a="act_1", r="rec_1", f="fld_1_2", val=ref("inp_1_1"))),
          [("replace-new-record", "act_1"), ("input-unrecorded", "act_1"), ("give-and-name", "act_1")])
    make_("a field every record carries is given to a record the action does not give",
          lambda v: rs(v).append(do("act_2", e_set("VGive", "rec_1", "fld_1_3", V("Src", "SVal", ref("inp_2_2"))))), [("give-held-field", "act_2"), ("form-without-a-meaning", "act_2")])
    # unit `spec-first: a rule with no meaning yet stands beside the rules that run, and no page can say one unheard`, step 2: a give of a value and a replace with what the host allocates
    # unit `spec-first: every rule that sets a field is read as a list of fields set`, step 4: in an action that makes the record, a give of a value is a set of the new record
    # a field every record carries is given on every call that makes the record (unit `spec-first: a field every record carries is given on every call that makes it`)
    give_author = lambda val, cond=None: do("act_1", e_set("VGive", "rec_1", "fld_1_3", V("Src", "SVal", val)), cond)
    author_is = lambda op: C1(cmp_(ref("inp_1_2"), op, V("Val", "VBlank")))

    def author_gives(*rules):
        def f(v):
            author_optional(v)
            rs(v).extend(copy.deepcopy(list(rules)))
        return f
    make_("the author may be left out or blank, no refusal names it, and every list carries an author", author_gives(), [("carry-broken", "act_1")])
    make_("a default where the author is blank, and no rule for an author the caller sends", author_gives(give_author(ref("inp_1_1"), author_is("OEq"))), [("carry-broken", "act_1")])
    make_("a default where the author is blank, and the author where it is not: given in every case, and refused until the cover by cases is read for a give",
          author_gives(give_author(ref("inp_1_1"), author_is("OEq")), give_author(ref("inp_1_2"), author_is("ONeq"))), [("carry-broken", "act_1")])
    make_("the author given the author, which may be left out or blank", author_gives(give_author(ref("inp_1_2"))), [("carry-broken", "act_1")])
    make_("the author given the word blank", lambda v: rs(v).append(give_author(V("Val", "VBlank"))), [("carry-broken", "act_1")])
    # a value that is no text the call carries: a bound (the interpreter gives a field no operand that is not a text) and an input the action does not have (no call carries it)
    make_("the author given a bound", lambda v: rs(v).append(give_author(V("Val", "VBound", "bnd_1"))), [("carry-broken", "act_1")])
    make_("the author given an input the action has not", lambda v: rs(v).append(give_author(ref("inp_1_9"))), [("carry-broken", "act_1")])
    # the record made under a condition (Task's [Add]): a field given under the same one is given wherever the record is made, and under another it is not. The answer then reads a list
    # no rule is sure to have made, which is the point every one of them has
    differ = lambda op: C1(cmp_(ref("inp_1_1"), op, ref("inp_1_2")))

    def made_where(op):
        def f(v):
            for x in rs(v):
                if x["tag"] == "PRun" and x["value"]["value"]["a"] == "act_1" and eff_of(x)["tag"] == "ESet" and eff_of(x)["value"]["src"]["tag"] == "SHost":
                    x["value"]["value"]["cnd"] = V("Cnd", "CIf", differ("ONeq"))
            rs(v).append(give_author(ref("inp_1_2"), differ(op)))
        return f
    make_("the list made under a condition, and the author given under the same: the author is given wherever a list is made", made_where("ONeq"), [("no-key-input", "act_1")])
    make_("the list made under a condition, and the author given under its denial", made_where("OEq"), [("no-key-input", "act_1"), ("carry-broken", "act_1")])
    make_("the list made on every call, and the author given under a condition", lambda v: rs(v).append(give_author(ref("inp_1_2"), differ("ONeq"))), [("carry-broken", "act_1")])

    # unit `spec-first: every rule that sets a field is read as a list of fields set`, step 5: a replace with what is blank leaves the field with nothing
    make_("a replace of a field every record carries from an input that may be left out or blank, and no refusal names it", name_optional, [("carry-broken", "act_2")])

    def two_gives(v):   # the author is given the name, and given the author: both hold whatever the call
        drop_carry(v, "fld_1_3")
        rs(v).append(do("act_1", e_set("VGive", "rec_1", "fld_1_3", V("Src", "SVal", ref("inp_1_1")))))
        rs(v).append(do("act_1", e_set("VGive", "rec_1", "fld_1_3", V("Src", "SVal", ref("inp_1_2")))))
    make_("two rules give one field of the new record, and both can hold", two_gives, [("two-writes-one-field", "act_1")])

    def give_stored(v):   # S3 (planning, 2027-01-02 05:36Z): the new list is given a stored name of a list the call does not name
        drop_carry(v, "fld_1_3")
        rs(v).append(do("act_1", e_set("VGive", "rec_1", "fld_1_3", V("Src", "SVal", stored("fld_1_2")))))
    make_("a value given to a field of the new record reads a field of a record the call does not name", give_stored, [("give-and-name", "act_1")])

    def give_nothing_made(v):   # Rename gives the author of a list that stands: no record is made, and the field is no field every record carries
        drop_carry(v, "fld_1_3")
        rs(v).append(do("act_2", e_set("VGive", "rec_1", "fld_1_3", V("Src", "SVal", ref("inp_2_2")))))
    make_("a value is given in an action that makes no such record", give_nothing_made, [("form-without-a-meaning", "act_2")])
    make_("the key of the new record is given a value",
          lambda v: rs(v).append(do("act_1", e_set("VGive", "rec_1", "fld_1_1", V("Src", "SVal", ref("inp_1_1"))))), [("replace-key", "act_1")])
    make_("a record's name is replaced with what the host allocates: a form no run gives a meaning",
          lambda v: rs(v).append(do("act_2", e_set("VReplace", "rec_1", "fld_1_2", V("Src", "SHost")))),
          [("form-without-a-meaning", "act_2"), ("nowrite-over-effect", "act_2"), ("two-writes-one-field", "act_2")])   # beside the rule Rename has: a second write of the name, and the rule that says NOT write

    # step 3: the fifth kind, a rule of one call no run gives a meaning yet, refused by its action
    leave = lambda a, oth: V("Rule", "PLat", R("PLatArgs", a=a, lat=V("Lat", "LEff", R("LEffArgs", cnd=V("Cnd", "CNone"), ueff=V("UEff", "ULeave", R("ULeaveArgs", r="rec_1", oth=oth))))))
    make_("an action leaves every field of a record but one: a rule of the fifth kind, no run gives it a meaning",
          lambda v: rs(v).append(leave("act_2", V("Oth", "OthOne", R("OthOneArgs", r="rec_1", fld="fld_1_2")))), [("form-without-a-meaning", "act_2")])
    make_("an action leaves every field of a record but several: a rule of the fifth kind, no run gives it a meaning",
          lambda v: rs(v).append(leave("act_3", V("Oth", "OthMany", R("OthManyArgs", r="rec_1", faae=[V("FaaE", "FaaOf", R("FaaOfArgs", r="rec_1", fld="fld_1_2")), V("FaaE", "FaaOf", R("FaaOfArgs", r="rec_1", fld="fld_1_3"))])))),
          [("form-without-a-meaning", "act_3")])

    # unit `spec-first: a declaration is said once, first on List, Credential and Task`: a line or an entry the interpreter has no reading of
    def untied(v):   # AH: the Term records line says two records, and no Type entry's Projection is the second's name: its fields are nowhere
        i = next(i for i, l in enumerate(v["lines"]) if l["tag"] == "LRecordsGloss")
        g = v["lines"][i]["value"]
        memo = V("Nm", "MkNm", ["memo"])
        v["lines"][i] = V("Line", "LRecordsMany", [V("Rc", "RcGloss", R("RcGlossArgs", nm=g["nm"], gw=g["gw"])), V("Rc", "RcGloss", R("RcGlossArgs", nm=memo, gw=g["gw"]))])
    make_("a Term records line says a record no Type entry's Projection names", untied, [("unread-form", "term-records-untied")])

    def parameter(v):   # AI: an entry of Kind: Parameter, which the interpreter does not read
        v["entries"].append(V("Entry", "EntryKind", R("EntryKindArgs", hd=V("Hd", "H4", V("Nm", "MkNm", ["Probe"])), kindv=V("KindV", "KParameter"))))
    make_("an entry of Kind: Parameter", parameter, [("unread-form", "kind-parameter")])

    make_("an entry of Kind: Parameter whose Projection is no word of a signature", lambda v: v["entries"].append(parameter_of("zzz")), [("unread-form", "kind-parameter")])

    def member_several(v):   # AJ: a Member entry whose Projection is of several words, which the interpreter's members leave out
        v["entries"].append(V("Entry", "EntryOf", R("EntryOfArgs", hd=V("Hd", "H4", V("Nm", "MkNm", ["Probe"])), kindv=V("KindV", "KMember"),
                                                    eln=[V("ELn", "EProjSn", [V("Sx", "SxOf", "two"), V("Sx", "SxOf", "words")])])))
    make_("a Member entry whose Projection is of several words", member_several, [("unread-form", "member-projection-several")])

    def field_bare(v):   # AK: a Field entry that no Projection spells
        v["entries"].append(V("Entry", "EntryKind", R("EntryKindArgs", hd=V("Hd", "H4", V("Nm", "MkNm", ["Probe"])), kindv=V("KindV", "KField"))))
    make_("a Field entry with no Projection", field_bare, [("unread-form", "field-no-projection")])
    # the cover by cases: each plant is one of the cases below (answers) with one thing changed, and the case no rule holds in is named
    make_("three answers, the third with one literal more: a case is left", lambda v: answers_by(v, [(0, True)], [(0, False), (1, True)], [(0, False), (1, False), (2, True)]),
          [("answer-uncovered", "act_2")])
    make_("four answers of two atoms, one of the four missing", lambda v: answers_by(v, [(0, True), (1, True)], [(0, True), (1, False)], [(0, False), (1, True)]),
          [("answer-uncovered", "act_2")])
    make_("a conjunction and its denial said as two rules", lambda v: answers_by(v, [(0, True), (1, True)], [(0, False), (1, False)]), [("answer-uncovered", "act_2")])
    make_("nine atoms in the answers of one action: over the cap", lambda v: answers_by(v, *[[(j, False) for j in range(i)] + [(i, True)] for i in range(9)]),
          [("answer-atoms-over-cap", "act_2")])
    return out


NOT = None            # an input that is no string
LEFT = False          # an input the call leaves out: blank (GRACE-lang Term blank)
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
        out.append({"name": name, "term": unview(v), "bounds": list(bounds), "store": store, "calls": [{"action": a, "inputs": i, "allocated": "N1", "expect": e, **({"now": n[0]} if (n := rest) else {})} for a, i, e, *rest in calls]})
    rs = lambda v: v["rules"]
    put = lambda *cells: "put rec_1(" + ",".join(f"fld_1_{k + 1}={c}" for k, c in enumerate(cells)) + ")"
    # A: two rules replace two fields of the one record: one put, each field changed
    case("two rules replace two fields of one record",
         lambda v: rs(v).append(run("RReplaceIf", a=RENAME, cond=C1(cmp_(ref("inp_2_2"), "ONeq", stored("fld_1_2"))), r="rec_1", f="fld_1_3", val=ref("inp_2_2"))),
         [(RENAME, ["L1", "b"], f"answered member ok [{put('L1', 'b', 'b')}]"), (RENAME, ["L1", "a"], "answered member ok []")])

    # L: unknown-list is first on Rename's refuses line, invalid-request second
    def l(v):
        sigr = ops_of(v)[1]["sig"]["value"]["sigr"]["value"]
        sigr.insert(0, sigr.pop(3))
        for x in rs(v):
            if refuses(x) and x["value"]["value"]["a"] == RENAME:
                x["value"]["value"]["eff"]["value"] = "rfs_2_" + {"2": "3", "3": "4", "4": "1"}[eff_of(x)["value"].split("_")[-1]]
    case("a refusal answered where it stands on the refuses line", l, [
        (RENAME, ["L2", "!x"], "refused unknown-list"), (RENAME, ["L2", NOT], "refused unknown-list"),
        (RENAME, ["!L", "b"], "refused invalid-request"), (RENAME, [NOT, "b"], "refused invalid-request"), (RENAME, ["abcd", "b"], "refused invalid-request"),
        (RENAME, ["", "b"], "refused unknown-list"), (RENAME, ["L1", "!x"], "refused invalid-request"), (RENAME, ["L1", NOT], "refused invalid-request"),
        (RENAME, ["L2", "b"], "refused unknown-list"), (RENAME, ["L1", "b"], f"answered member ok [{put('L1', 'b', 'u')}]")])
    def refusals(v, order):   # the refuses line of Rename in a new order: order[j] is the old place (from 0) of the refusal now at j
        sigr = ops_of(v)[1]["sig"]["value"]["sigr"]["value"]
        sigr[:] = [sigr[i] for i in order]
        where = {f"rfs_2_{i + 1}": f"rfs_2_{j + 1}" for j, i in enumerate(order)}
        for x in rs(v):
            if refuses(x) and x["value"]["value"]["a"] == RENAME:
                x["value"]["value"]["eff"]["value"] = where[eff_of(x)["value"]]
    blank_name = cmp_(ref("inp_2_2"), "OEq", V("Val", "VBlank"))
    named_store = [{"rec": "rec_1", "cells": [["fld_1_1", "L1"], ["fld_1_2", "L1"], ["fld_1_3", "u"]]}]
    # V: a blank name is refused invalid-name only where a second thing holds: a comparison under AND names no answer for a blank, so Input 8 refuses it
    def v_case(v):
        refusals(v, [3, 0, 1, 2, 4])
        i = next(i for i, x in enumerate(rs(v)) if refuses(x, "rfs_2_4"))
        rs(v)[i]["value"]["value"]["cnd"] = V("Cnd", "CIf", V("Cond", "CAnd", R("CAndArgs", prt=part(blank_name), prta=[V("PrtA", "PrtAOf", part(cmp_(ref("inp_2_1"), "OEq", stored("fld_1_2"))))])))
    case("a blank named only beside a second thing", v_case, [
        (RENAME, ["L1", ""], "refused invalid-request"), (RENAME, ["L1", "b"], f"answered member ok [{put('L1', 'b', 'u')}]")])
    out.append({**out[-1], "name": "a blank named only beside a second thing, the second holding", "store": named_store,
                "calls": [{"action": RENAME, "inputs": ["L1", ""], "allocated": "N1", "expect": "refused invalid-request"}]})
    # W: a refusal under an OR, one side the name alone and the other a field of the list: a bad id puts aside the side on the list and the other stands
    def w_case(v):
        refusals(v, [3, 2, 0, 1, 4])
        i = next(i for i, x in enumerate(rs(v)) if refuses(x, "rfs_2_2"))
        rs(v)[i]["value"]["value"]["cnd"] = V("Cnd", "CIf", or_cond(blank_name, cmp_(ref("inp_2_2"), "OEq", stored("fld_1_3"))))
    case("a refusal under an OR with one side on the record", w_case, [
        (RENAME, [NOT, ""], "refused invalid-name"), (RENAME, ["L1", ""], "refused invalid-name"), (RENAME, [NOT, "b"], "refused invalid-request"),
        (RENAME, ["L2", "u"], "refused unknown-list"), (RENAME, ["L1", "u"], "refused invalid-name"), (RENAME, ["L1", "b"], f"answered member ok [{put('L1', 'b', 'u')}]")])
    # X: a call with fewer inputs than the signature has one that is no string; one with more has them no more
    # (an input the call leaves out is blank, GRACE-lang Term blank: the page's rule on a blank input answers it, Operation 1 to 3)
    case("a call with fewer inputs than its signature", lambda v: None, [
        (MAKE, ["x"], "refused invalid-author"), (MAKE, [], "refused invalid-name"), (RENAME, ["L1"], "refused invalid-name"),
        (RENAME, [], "refused invalid-id"), (DELETE, [], "refused invalid-id"),
        (MAKE, ["x", "y", "z"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x,fld_1_3=y)]")])
    # an input left out, and one that is no string, beside each other: the first is blank, the second is refused whatever the page says of a blank
    case("an input left out is blank and one that is no string is not", lambda v: None, [
        (MAKE, [LEFT, "y"], "refused invalid-name"), (MAKE, ["x", LEFT], "refused invalid-author"), (MAKE, [LEFT, LEFT], "refused invalid-name"),
        (MAKE, [NOT, "y"], "refused invalid-request"), (MAKE, [LEFT, NOT], "refused invalid-request"),
        (RENAME, [LEFT, "b"], "refused invalid-id"), (RENAME, ["L1", LEFT], "refused invalid-name"), (RENAME, [LEFT, LEFT], "refused invalid-id"),
        (DELETE, [LEFT], "refused invalid-id"), (DELETE, [NOT], "refused invalid-request"), (READ, [LEFT], "answered member none []"), (READ, [NOT], "answered member none []"),
        (RENAME, ["L1", ""], "refused invalid-name"), (MAKE, ["x", "y"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x,fld_1_3=y)]")])

    # an input marked optional: the signature keeps the mark, and a blank or left-out one is no refusal (Input 8 speaks of the others alone); no field is recorded of it (Input 18)
    def optional_author(v):
        author_optional(v)
        drop_carry(v, "fld_1_3")                                 # a list may have no author then, so no rule says every list carries one
    case("an input marked optional", optional_author, [
        (MAKE, ["x", LEFT], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x)]"), (MAKE, ["x", ""], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x)]"),
        (MAKE, ["x", "y"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x,fld_1_3=y)]"), (MAKE, ["x", NOT], "refused invalid-request"),
        (MAKE, ["x", "!y"], "refused invalid-request"), (MAKE, [LEFT, "y"], "refused invalid-name"), (MAKE, ["x"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x)]")])

    # a field every list carries, given by a rule: with no condition and a value that cannot be nothing, from another input, from its own, or from an optional one whose blank a refusal names
    give_author = lambda val: do("act_1", e_set("VGive", "rec_1", "fld_1_3", V("Src", "SVal", ref(val))))

    def author_from_name(v):
        author_optional(v)
        rs(v).append(give_author("inp_1_1"))
    case("a rule gives the author the name, whatever the author sent", author_from_name, [
        (MAKE, ["x", "y"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x,fld_1_3=x)]"), (MAKE, ["x", LEFT], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x,fld_1_3=x)]")])
    case("a rule gives the author the author", lambda v: rs(v).append(give_author("inp_1_2")), [
        (MAKE, ["x", "y"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x,fld_1_3=y)]"), (MAKE, ["x", ""], "refused invalid-author")])

    def author_refused(v):
        sigc_of(ops_of(v)[0])["snake2"][1]["tag"] = "MkSnakeOpt"
        rs(v).append(give_author("inp_1_2"))
    case("a rule gives the author the author, which is marked optional and whose blank a refusal names", author_refused, [
        (MAKE, ["x", "y"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x,fld_1_3=y)]"), (MAKE, ["x", LEFT], "refused invalid-author"), (MAKE, ["x", ""], "refused invalid-author")])

    # unit `spec-first: every rule that sets a field is read as a list of fields set`, step 5: the name may be left out or blank where a refusal of Rename names a blank name: the replace
    # never sets the name to nothing, because the call is refused first
    def name_optional_refused(v):
        sigc_of(ops_of(v)[1])["snake2"][1]["tag"] = "MkSnakeOpt"
    case("an input marked optional that a refusal names blank", name_optional_refused, [
        (RENAME, ["L1", LEFT], "refused invalid-name"), (RENAME, ["L1", ""], "refused invalid-name"), (RENAME, ["L1", "b"], f"answered member ok [{put('L1', 'b', 'u')}]")])

    # the replace says its own value is not blank: the name may be left out or blank and the list keeps its name, because the rule does not hold
    def name_optional_guarded(v):
        name_optional(v)
        rs(v)[6]["value"]["value"]["cnd"] = V("Cnd", "CIf", C1(cmp_(ref("inp_2_2"), "ONeq", V("Val", "VBlank"))))
        for x in rs(v):     # Rename's rule that says NOT write: where the name is blank, the other side of the replace
            if x["value"]["tag"] == "RDo" and x["value"]["value"]["a"] == "act_2" and eff_of(x)["tag"] == "ENoWrite":
                x["value"]["value"]["cnd"] = V("Cnd", "CIf", C1(cmp_(ref("inp_2_2"), "OEq", V("Val", "VBlank"))))
    case("an input marked optional that the replace of it says is not blank", name_optional_guarded, [
        (RENAME, ["L1", LEFT], "answered member ok []"), (RENAME, ["L1", ""], "answered member ok []"), (RENAME, ["L1", "b"], f"answered member ok [{put('L1', 'b', 'u')}]")])

    # a field the record lacks is blank, where the record stands: a rule of Rename on the list's author answers for a list that has none
    def author_blank(v):
        refusals(v, [3, 2, 0, 1, 4])
        i = next(i for i, x in enumerate(rs(v)) if refuses(x, "rfs_2_2"))
        rs(v)[i]["value"]["value"]["cnd"] = V("Cnd", "CIf", or_cond(blank_name, cmp_(stored("fld_1_3"), "OEq", V("Val", "VBlank"))))
    case("a field the record lacks is blank", author_blank, [
        (RENAME, ["L1", "b"], "refused invalid-name"), (RENAME, ["L2", "b"], "refused unknown-list"), (RENAME, [NOT, "b"], "refused invalid-request")],
         store=[{"rec": "rec_1", "cells": [["fld_1_1", "L1"], ["fld_1_2", "a"]]}])
    out.append({**out[-1], "name": "a field the record has is not blank", "store": STORE, "calls": [
        {"action": RENAME, "inputs": ["L1", "b"], "allocated": "N1", "expect": f"answered member ok [{put('L1', 'b', 'u')}]"}]})
    # a record that lacks the field a rule replaces is put with the field
    case("a record lacking the field a rule replaces", lambda v: None, [(RENAME, ["L1", "b"], "answered member ok [put rec_1(fld_1_1=L1,fld_1_3=u,fld_1_2=b)]")],
         store=[{"rec": "rec_1", "cells": [["fld_1_1", "L1"], ["fld_1_3", "u"]]}])
    # P, U: an answer of a field the record does not have is no outcome
    case("an answer that carries a field the record lacks", lambda v: None, [(READ, ["L1"], "unreadable"), (READ, ["L2"], "answered member none []")],
         store=[{"rec": "rec_1", "cells": [["fld_1_1", "L1"], ["fld_1_2", "a"]]}])
    # AA: Rename answers the list's author: the check passes, and a stored list that has none gives no outcome
    def rename_answers_author(v):
        ops_of(v)[1]["sig"]["value"]["siga"]["value"][0] = V("Arm", "ArmFld", R("ArmFldArgs", r="rec_1", fld="fld_1_3"))
    case("a rename that answers the list's author", rename_answers_author, [(RENAME, ["L1", "b"], f"answered value u [{put('L1', 'b', 'u')}]")])
    case("a rename that answers the author of a list that has none", rename_answers_author, [(RENAME, ["L1", "b"], "unreadable")],
         store=[{"rec": "rec_1", "cells": [["fld_1_1", "L1"], ["fld_1_2", "a"]]}])
    # O: the page has one Term bounds line and the host hands over two values
    case("a page's bounds are counted by the page", lambda v: None, [(DELETE, ["LLLL"], "refused invalid-request"), (DELETE, ["L1"], "answered member ok [remove rec_1 L1]")], bounds=(3, 5))
    # unit `spec-first: every rule that sets a field is read as a list of fields set`, step 4 (credential-meanings.md, 1): the new record's one put has the key, each field a rule of the
    # action gives whose condition holds (with its value), and each field no rule of the action names, from the input of its name. A field whose rules all fail is not there, and neither
    # is one whose value is nothing.
    def gives_author(*rules):
        def edit(v):
            drop_carry(v, "fld_1_3")
            for cond, val in rules:
                rs(v).append(do("act_1", e_set("VGive", "rec_1", "fld_1_3", V("Src", "SVal", val)), cond))
        return edit
    same = C1(cmp_(ref("inp_1_1"), "OEq", ref("inp_1_2")))
    differ = C1(cmp_(ref("inp_1_1"), "ONeq", ref("inp_1_2")))
    case("a value given to a field of the new record", gives_author((None, ref("inp_1_1"))),
         [(MAKE, ["x", "y"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x,fld_1_3=x)]"), (MAKE, ["x", ""], "refused invalid-author")])
    case("a value given where its condition holds, and the field left out where it fails", gives_author((same, ref("inp_1_1"))),
         [(MAKE, ["x", "x"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x,fld_1_3=x)]"), (MAKE, ["x", "y"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x)]")])
    case("a value that is nothing gives no field", gives_author((None, V("Val", "VBlank"))), [(MAKE, ["x", "y"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x)]")])
    case("two rules of one field, exclusive, each with its value", gives_author((same, ref("inp_1_1")), (differ, ref("inp_1_2"))),
         [(MAKE, ["x", "x"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x,fld_1_3=x)]"), (MAKE, ["x", "y"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x,fld_1_3=y)]")])
    # the cover by cases: answers of one action, each rule a conjunction of signed atoms, and every way of giving the atoms yes or no has a rule (the plants above say each with one thing changed)
    ok_rename = [(RENAME, ["L1", "b"], f"answered member ok [{put('L1', 'b', 'u')}]"), (RENAME, ["L2", "b"], "refused unknown-list")]
    def named_by_named(v):
        one = lambda n, p: V("Line", "LDef", V("Def", "DefOne", R("DefOneArgs", nmv=n, r="rec_1", dcn=V("Dcn", "DcOne", R("DcOneArgs", r="rec_1", dprt=p)))))
        v["lines"].extend([one("nmv_2", V("DPrt", "DpCmp", R("DpCmpArgs", r="rec_1", fld="fld_1_2", op=V("Op", "OEq"), dval=V("DVal", "DvBlank", "rec_1")))),
                           one("nmv_1", V("DPrt", "DpIs", R("DpIsArgs", r="rec_1", nmv="nmv_2")))])
    case("a name defined by the line of a name above it", named_by_named, ok_rename)
    case("three answers that cover", lambda v: answers_by(v, [(0, True)], [(0, False), (1, True)], [(0, False), (1, False)]), ok_rename)
    case("four answers of two atoms that cover", lambda v: answers_by(v, [(0, True), (1, True)], [(0, True), (1, False)], [(0, False), (1, True)], [(0, False), (1, False)]), ok_rename)
    case("a conjunction and its denial said as three rules", lambda v: answers_by(v, [(0, True), (1, True)], [(0, False)], [(0, True), (1, False)]), ok_rename)
    case("eight atoms that cover, each rule one more literal", lambda v: answers_by(v, *[[(j, False) for j in range(i)] + [(i, True)] for i in range(8)], [(j, False) for j in range(8)]), ok_rename)

    # Step 7 of `spec-first: a condition is its parts under one joiner, and the proofs open the part`: a refusal of Read by parts, each part decided apart under OR and the whole
    # under AND (Refusal 2; Input 8, Input 10). The id is malformed where it starts with `!` and over its cap where it is longer than 3.
    def read_refusing(cond, reads_list=True):
        def edit(v):
            op = ops_of(v)[3]["sig"]["value"]
            ops_of(v)[3]["sig"] = V("Sig", "SigOf", R("SigOfArgs", sigc=op["sigc"], siga=op["siga"],
                                                      sigr=V("SigR", "SigRefuses", [V("Rf", "RfOf", "invalid-request"), V("Rf", "RfOf", "unknown-list")])))
            rs(v)[20] = run("RRefuse", a=READ, cond=cond, rfs="rfs_4_2")
            rs(v)[21] = run("RAnswer", a=READ, pay="pay_4_1" if reads_list else "pay_4_2")
        return edit
    read_id = V("Ref", "RBare", "inp_4_1")
    no_list = V("Prt", "PNoEx", R("PNoExArgs", r="rec_1", ref=read_id))
    a_list = V("Prt", "PEx", R("PExArgs", r="rec_1", ref=read_id))
    over_cap = V("Prt", "PCmp", cmp_(ref("inp_4_1"), "OExc", V("Val", "VBound", "bnd_1")))
    orr = lambda a, b: V("Cond", "COr", R("COrArgs", prt=a, prto=[V("PrtO", "PrtOOf", b)]))
    andd = lambda a, b: V("Cond", "CAnd", R("CAndArgs", prt=a, prta=[V("PrtA", "PrtAOf", b)]))
    bang_store = STORE + [{"rec": "rec_1", "cells": [["fld_1_1", "!x"], ["fld_1_2", "a"], ["fld_1_3", "u"]]}, {"rec": "rec_1", "cells": [["fld_1_1", "abcd"], ["fld_1_2", "a"], ["fld_1_3", "u"]]}]
    case("a list read behind no list EXISTS for the id or the id EXCEEDS the cap", read_refusing(orr(no_list, over_cap)), [
        (READ, ["L1"], "answered found found(a,u) []"), (READ, ["L2"], "refused unknown-list"), (READ, ["abcd"], "refused unknown-list"),
        (READ, ["!x"], "refused invalid-request"), (READ, [NOT], "refused invalid-request")])
    case("a list EXISTS for the id or the id EXCEEDS the cap: the side on the list put aside for a bad id, the other side answering", read_refusing(orr(a_list, over_cap), False), [
        (READ, ["L1"], "refused unknown-list"), (READ, ["L2"], "answered member none []"), (READ, ["abcd"], "refused unknown-list"), (READ, ["!x"], "refused invalid-request")], store=bang_store)
    case("a list EXISTS for the id and the id EXCEEDS the cap", read_refusing(andd(a_list, over_cap), False), [
        (READ, ["L1"], "answered member none []"), (READ, ["L2"], "answered member none []"), (READ, ["abcd"], "refused invalid-request"), (READ, ["!x"], "refused invalid-request")], store=bang_store)
    # a record MAY carry a field: true of every outcome, it lays no duty on a call and no action is refused for it (step 2 of `spec-first: [Revoke] of Credential has its meaning, and both theorems are said of it`)
    case("a record MAY carry a field no rule says every record carries", lambda v: (drop_carry(v, "fld_1_3"), rs(v).append(V("Rule", "PChk", V("Chk", "BMayCarry", R("BMayCarryArgs", r="rec_1", fld="fld_1_3"))))),
         [(MAKE, ["x", "y"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x,fld_1_3=y)]"), (READ, ["L1"], "answered found found(a) []")])
    # step 4 of `spec-first: [Revoke] of Credential has its meaning, and both theorems are said of it`: now, and the order of two instants. The host's instant is a text that starts with `t`
    # (its key the text itself); a call carries one reading of now
    now = V("Val", "VLat", V("UVal", "UNow"))
    case("a refusal says now PRECEDES an instant the call carries",
         lambda v: rs(v).append(run("RRefuse", a=RENAME, cond=C1(cmp_(now, "OPre", ref("inp_2_2"))), rfs="rfs_2_4")), [
        (RENAME, ["L1", "t2"], "refused unknown-list", "t1"), (RENAME, ["L1", "t2"], f"answered member ok [{put('L1', 't2', 'u')}]", "t3"),
        (RENAME, ["L1", "t2"], f"answered member ok [{put('L1', 't2', 'u')}]", "t2"), (RENAME, ["L1", "t9"], "refused unknown-list", "t10"),
        (RENAME, ["L1", "t10"], f"answered member ok [{put('L1', 't10', 'u')}]", "t9"), (RENAME, ["L1", "t2"], f"answered member ok [{put('L1', 't2', 'u')}]"),
        (RENAME, ["L1", "zz"], f"answered member ok [{put('L1', 'zz', 'u')}]", "t1"), (RENAME, ["L1", "t2"], f"answered member ok [{put('L1', 't2', 'u')}]", "zz")])
    case("a refusal says now DOES NOT PRECEDE an instant the call carries",
         lambda v: rs(v).append(run("RRefuse", a=RENAME, cond=C1(cmp_(now, "ONpre", ref("inp_2_2"))), rfs="rfs_2_4")), [
        (RENAME, ["L1", "t2"], f"answered member ok [{put('L1', 't2', 'u')}]", "t1"), (RENAME, ["L1", "t2"], "refused unknown-list", "t3"),
        (RENAME, ["L1", "t2"], "refused unknown-list", "t2"), (RENAME, ["L1", "t2"], "refused unknown-list"),
        (RENAME, ["L1", "zz"], "refused unknown-list", "t1"), (RENAME, ["L1", "t2"], "refused unknown-list", "zz")])
    # step 5: a name a Term line defines is its condition, read of the record the call names, and a name on a line above is leaned on
    is_ = lambda n: V("DPrt", "DpIs", R("DpIsArgs", r="rec_1", nmv=n))
    blank_of = lambda f: V("DPrt", "DpCmp", R("DpCmpArgs", r="rec_1", fld=f, op=V("Op", "OEq"), dval=V("DVal", "DvBlank", "rec_1")))
    defn = lambda n, *ps: V("Line", "LDef", V("Def", "DefOne", R("DefOneArgs", nmv=n, r="rec_1", dcn=V("Dcn", "DcAnd", R("DcAndArgs", r="rec_1", dprt=list(ps))))))
    found = lambda qn, n, i: run("RRefuse", a=RENAME, cond=V("Cond", "COne", V("Prt", "PU", V("UPrt", "UFound", R("UFoundArgs", qn=V("Qn", qn), nmv=n, ref=V("Ref", "RBare", i))))), rfs="rfs_2_4")
    lean_is = lambda kind, n: run("RRefuse", a=RENAME, cond=V("Cond", "COne", V("Prt", "PU", V("UPrt", kind, R(kind + "Args", r="rec_1", nmv=n)))), rfs="rfs_2_4")
    unnamed = [{"rec": "rec_1", "cells": [["fld_1_1", "L1"], ["fld_1_2", ""], ["fld_1_3", "u"]]}]
    for what, kind, blank_says in (("is", "UIs", "refused invalid-name"), ("is not", "UIsNot", f"answered member ok [{put('L1', 'b', 'u')}]")):
        for where, store, says in (("the record has a blank name", unnamed, blank_says), ("the record has a name", STORE, f"answered member ok [{put('L1', 'b', 'u')}]" if kind == "UIs" else "refused invalid-name")):
            case(f"a refusal says the record {what} a name a line defines by a name above it, and {where}",
                 lambda v, k=kind: (refusals(v, [3, 0, 1, 2, 4]), v["lines"].extend([defn("nmv_1", blank_of("fld_1_2")), defn("nmv_2", is_("nmv_1"))]), rs(v).append(lean_is(k, "nmv_2"))),
                 [(RENAME, ["L1", "b"], says)], store=store)
    for what, qn in (("a", "QnA"), ("no", "QnNo")):
        for where, store in (("the record has a blank name", unnamed), ("the record has a name", STORE), ("no record stands under the id", [])):
            holds = (where == "the record has a blank name") == (qn == "QnA")
            case(f"a refusal says {what} record EXISTS for the list id and is a name a line defines, and {where}",
                 lambda v, q=qn: (refusals(v, [3, 0, 1, 2, 4]), v["lines"].append(defn("nmv_1", blank_of("fld_1_2"))), rs(v).append(found(q, "nmv_1", "inp_2_1"))),
                 [(RENAME, ["L1", "b"], "refused invalid-name" if holds and where != "no record stands under the id" else ("refused unknown-list" if where == "no record stands under the id" else f"answered member ok [{put('L1', 'b', 'u')}]"))], store=store)
    # step 7: a name a Term line says as a list, and a rule that says a string input of it EXCEEDS a bound (or DOES NOT): any input the list covers, by its field or by the list a name in it is.
    # The refusal the rule gives is put first on the refuses line, ahead of the contract's, so that what the rule covers is what answers; a list stands under the id `LLLL`, over the cap
    lst_of = lambda n, *items: V("Line", "LList", R("LListArgs", nmv=n, ite=list(items)))
    it_fld = lambda f: V("Ite", "ItFld", R("ItFldArgs", r="rec_1", fld=f))
    any_over = lambda op, n: run("RRefuse", a=RENAME, cond=C1(V("Cmp", "CLat", V("UCmp", "UAny", R("UAnyArgs", nmv=n, op=V("Op", op), val=V("Val", "VBound", "bnd_1"))))), rfs="rfs_2_1")
    long_id = STORE + [{"rec": "rec_1", "cells": [["fld_1_1", "LLLL"], ["fld_1_2", "b"], ["fld_1_3", "u"]]}]
    put_name = lambda i, n: f"answered member ok [{put(i, n, 'u')}]"

    def any_case(name, op, lines, calls):
        case(name, lambda v: (refusals(v, [3, 0, 1, 2, 4]), v["lines"].extend(lines), rs(v).append(any_over(op, "nmv_2" if len(lines) == 2 else "nmv_1"))), calls, store=long_id)
    any_case("a refusal says a string input of a name that lists the id's field EXCEEDS a bound", "OExc", [lst_of("nmv_1", it_fld("fld_1_1"))],
             [(RENAME, ["L1", "b"], put_name("L1", "b")), (RENAME, ["LLLL", "c"], "refused unknown-list"), (RENAME, ["L1", "bbbb"], "refused invalid-name")])
    any_case("a refusal says a string input of a name that lists the name's field EXCEEDS a bound", "OExc", [lst_of("nmv_1", it_fld("fld_1_2"))],
             [(RENAME, ["L1", "b"], put_name("L1", "b")), (RENAME, ["LLLL", "c"], "refused invalid-request"), (RENAME, ["L1", "bbbb"], "refused unknown-list")])
    any_case("a refusal says a string input of a name that lists the name's field DOES NOT EXCEED a bound", "ONexc", [lst_of("nmv_1", it_fld("fld_1_2"))],
             [(RENAME, ["L1", "b"], "refused unknown-list"), (RENAME, ["L1", "bbbb"], "refused invalid-name"), (RENAME, ["LLLL", "c"], "refused unknown-list")])
    any_case("a refusal says a string input of a name that lists a name above it EXCEEDS a bound", "OExc",
             [lst_of("nmv_1", it_fld("fld_1_1")), lst_of("nmv_2", V("Ite", "ItNmv", "nmv_1"), it_fld("fld_1_2"))],
             [(RENAME, ["L1", "b"], put_name("L1", "b")), (RENAME, ["LLLL", "c"], "refused unknown-list"), (RENAME, ["L1", "bbbb"], "refused unknown-list")])
    case("a line lists names no line lists, and no rule says its name: no fault", lambda v: v["lines"].append(lst_of("nmv_2", V("Ite", "ItNmv", "nmv_1"), V("Ite", "ItNmv", "nmv_3"))),
         [(RENAME, ["L1", "b"], put_name("L1", "b"))])
    # a value that is a member of a value set is the member's word
    case("a refusal says a name EQUALS a member of a value set",
         lambda v: (refusals(v, [3, 0, 1, 2, 4]), rs(v).append(run("RRefuse", a=RENAME, cond=C1(cmp_(ref("inp_2_2"), "OEq", V("Val", "VLat", V("UVal", "UMember", "mem_1")))), rfs="rfs_2_4"))),
         [(RENAME, ["L1", "invalid-id"], "refused invalid-name"), (RENAME, ["L1", "b"], f"answered member ok [{put('L1', 'b', 'u')}]")])
    case("an entry of Kind: Parameter whose Projection is a word of a signature, and one whose Projection is now", lambda v: v["entries"].extend([parameter_of("name"), parameter_of("now")]),
         [(MAKE, ["x", "y"], "answered value N1 [put rec_1(fld_1_1=N1,fld_1_2=x,fld_1_3=y)]"), (READ, ["L1"], "answered found found(a,u) []")])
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
