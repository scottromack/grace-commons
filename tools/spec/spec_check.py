#!/usr/bin/env python3
"""The well-formedness check, as one Hydra module (unit `spec-first: the tree's type, the check and the interpreter are Hydra modules`,
step 4; assets/design/spec-first/step-1.md, item 8).

    python3 tools/spec/spec_check.py <out dir>          writes <out dir>/grace/spec_check.json

`check(spec)` answers the list of problems a spec has, none for a well-formed one. A problem is a point, an action and the places
(counted from one, in the order of the spec's rules) of the rules it is of. The points, each its own reason:

  answer-missing        an action has no answer rule
  answer-not-total      its one answer rule holds only where a condition does, and nothing covers the rest
  answer-twice          two answer rules of an action can both hold: a call is answered twice
  answer-uncovered      its answer rules cannot both hold, and are not a condition and its denial: no cover is shown
  two-writes-one-field  two effect rules can give one field two values
  nowrite-over-effect   a MUST NOT write rule and an effect rule of one action can both hold
  read-unguarded        a rule reads a field of the addressed record, and no refusal for the missing record stands behind it and the rule
                        does not say EXISTS itself
  refusal-no-rule       a refusal on the refuses line is no rule's and not the contract's
  no-key-input          a rule addresses a record by an input, and no input of the action is spelled as the record's key
  not-canonical         a pair of conditions is not of the form the check decides (a rule with OR), refused and named, never guessed

A condition is put in one canonical form: a conjunction of literals, a literal being an atom and its sign: `a list EXISTS for the
key` and its denial, a comparison and the comparison it is denied by (EQUALS, DOES NOT EQUAL; EXCEEDS, DOES NOT EXCEED), the two sides
in the order the rule says them. An effect rule that takes out, or replaces a field of, the record the call names stands where that record
exists: `EXISTS` is a literal of its form. Two conditions cannot both hold where one has a literal whose denial the other has. It is of the
condition's shape alone and gives one answer for one tree; no phrase is said again (a second way of saying a thing does not parse).

What the contract refuses, and so needs no rule: `invalid-request` (Input 3, 8, 10) and `storage-failure` (Read 4, Input 17).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import interpreter as I  # noqa: E402
from interpreter import (B, F, I32, L, NONE, O, S, SOME, TRUE, FALSE, UNIT, V, and_, any_of, all_of, ite, lam, lit, lst, match, not_, num,  # noqa: E402
                         or_, prim, tcases, tget, TT, let)

NS = "grace.spec_check"
TR = I.TR
INT = I.NS


def TYC(n): return {"variable": f"{NS}.{n}"}
def TYI(n): return {"variable": f"{INT}.{n}"}
def ccall(name, *args): return I.app(V(f"{NS}.{name}"), *args)
def icall(name, *args): return I.app(V(f"{INT}.{name}"), *args)
def crec(_t, /, **fields): return I.LA.record(f"{NS}.{_t}", list(fields.items()))
def cget(name, f, of): return I.LA.project(f"{NS}.{name}", f, of)
def CF(name, params, result, body, desc): return I.LA.term_def(f"{NS}.{name}", params, result, body, desc)
def cdef(name, body, desc): return {"type": {"name": f"{NS}.{name}", "body": {"variables": [], "body": I.LA.annotated(body, desc), "constraints": []}}}
def fld(n, t): return {"name": n, "type": t}
def cat(*xs): return prim("strings.concat", lst(*xs))
def concat2(a, b): return prim("lists.concat2", a, b)
def ltZ(a, b): return icall("gtZ", b, a)
def eqs(a, b): return icall("eqStr", a, b)


def types() -> list[dict]:
    return [
        cdef("Lit", {"record": [fld("atom", S), fld("positive", B)]}, "a literal of a canonical condition: an atom and its sign"),
        cdef("RInfo", {"record": [fld("at", I32), fld("action", S), fld("kind", S), fld("rec", S), fld("fld", S), fld("rfs", S),
                                  fld("canon", B), fld("lits", L(TYC("Lit"))), fld("reads", L(S)), fld("addr", L(S))]},
             "what the check takes of a rule of one call: its place, its action, its kind, the record and field it writes, the refusal it gives, "
             "whether its condition is canonical, the condition as literals, the records whose field it reads, the records it addresses"),
        cdef("Problem", {"record": [fld("point", S), fld("action", S), fld("at", L(I32))]}, "a problem: the point, the action and the places of the rules"),
    ]


def lit_defs() -> list[dict]:
    c, v = V("c"), V("v")
    out = []
    out.append(CF("showVal", [("v", TT("Val"))], S,
                  tcases("Val", v, [
                      ("VRef", "r", TT("Ref"), cat(lit("in:"), icall("refName", V("r")))),
                      ("VStored", "x", TT("VStoredArgs"), cat(lit("st:"), tget("VStoredArgs", "r", V("x")), lit("."), tget("VStoredArgs", "fld", V("x")))),
                      ("VBlank", "u", UNIT, lit("blank")),
                      ("VBound", "b", S, cat(lit("bnd:"), V("b")))]), "a value as a word of an atom"))
    out.append(CF("litOfCmp", [("c", TT("Cmp"))], TYC("Lit"),
                  tcases("Cmp", c, [("CmpOf", "x", TT("CmpOfArgs"), let(
                      [("op", tget("CmpOfArgs", "op", V("x")))],
                      crec("Lit", atom=cat(tcases("Op", V("op"), [("OEq", "u", UNIT, lit("eq ")), ("ONeq", "u", UNIT, lit("eq ")),
                                                                  ("OExc", "u", UNIT, lit("exc ")), ("ONexc", "u", UNIT, lit("exc "))]),
                                           ccall("showVal", tget("CmpOfArgs", "val", V("x"))), lit(" "), ccall("showVal", tget("CmpOfArgs", "val2", V("x")))),
                           positive=tcases("Op", V("op"), [("OEq", "u", UNIT, TRUE), ("ONeq", "u", UNIT, FALSE), ("OExc", "u", UNIT, TRUE), ("ONexc", "u", UNIT, FALSE)]))))]),
                  "a comparison as a literal: the two sides in the order the rule says them, and the sign the operator gives"))
    conj_lit = lambda: lam("y", TT("Conj"), tcases("Conj", V("y"), [("ConjOf", "m", TT("Cmp"), ccall("litOfCmp", V("m")))]))
    out.append(CF("condLits", [("c", TT("Cond"))], L(TYC("Lit")),
                  tcases("Cond", c, [
                      ("CCmp", "m", TT("Cmp"), lst(ccall("litOfCmp", V("m")))),
                      ("CAnd", "x", TT("CAndArgs"), concat2(lst(ccall("litOfCmp", tget("CAndArgs", "cmp", V("x")))),
                                                            prim("lists.map", conj_lit(), tget("CAndArgs", "conj", V("x"))))),
                      ("COr", "x", TT("COrArgs"), lst()),
                      ("CExists", "x", TT("CExistsArgs"), lst(crec("Lit", atom=cat(lit("E "), tget("CExistsArgs", "r", V("x"))), positive=TRUE))),
                      ("CNoExists", "x", TT("CNoExistsArgs"), lst(crec("Lit", atom=cat(lit("E "), tget("CNoExistsArgs", "r", V("x"))), positive=FALSE)))]),
                  "a condition as the literals of a conjunction (none for a condition with OR: it is not canonical)"))
    out.append(CF("condCanon", [("c", TT("Cond"))], B, tcases("Cond", c, [("COr", "x", TT("COrArgs"), FALSE)], default=TRUE), "a condition is of the form the check decides"))
    valreads = lambda v_: tcases("Val", v_, [("VStored", "x", TT("VStoredArgs"), lst(tget("VStoredArgs", "r", V("x"))))], default=lst())
    cmpreads = lambda m_: tcases("Cmp", m_, [("CmpOf", "x", TT("CmpOfArgs"),
                                              concat2(valreads(tget("CmpOfArgs", "val", V("x"))), valreads(tget("CmpOfArgs", "val2", V("x")))))])
    out.append(CF("cmpReads", [("m", TT("Cmp"))], L(S), cmpreads(V("m")), "the records whose field a comparison reads"))
    out.append(CF("valReads", [("v", TT("Val"))], L(S), valreads(V("v")), "the records whose field a value reads"))
    out.append(CF("condReads", [("c", TT("Cond"))], L(S),
                  tcases("Cond", c, [
                      ("CCmp", "m", TT("Cmp"), ccall("cmpReads", V("m"))),
                      ("CAnd", "x", TT("CAndArgs"), concat2(ccall("cmpReads", tget("CAndArgs", "cmp", V("x"))),
                                                            prim("lists.bind", tget("CAndArgs", "conj", V("x")),
                                                                 lam("y", TT("Conj"), tcases("Conj", V("y"), [("ConjOf", "m", TT("Cmp"), ccall("cmpReads", V("m")))]))))),
                      ("COr", "x", TT("COrArgs"), concat2(ccall("cmpReads", tget("COrArgs", "cmp", V("x"))),
                                                          prim("lists.bind", tget("COrArgs", "disj", V("x")),
                                                               lam("y", TT("Disj"), tcases("Disj", V("y"), [("DisjOf", "m", TT("Cmp"), ccall("cmpReads", V("m")))])))))],
                         default=lst()), "the records whose field a condition reads"))
    out.append(CF("condAddr", [("c", TT("Cond"))], L(S),
                  concat2(ccall("condReads", V("c")), tcases("Cond", V("c"), [
                      ("CExists", "x", TT("CExistsArgs"), lst(tget("CExistsArgs", "r", V("x")))),
                      ("CNoExists", "x", TT("CNoExistsArgs"), lst(tget("CNoExistsArgs", "r", V("x"))))], default=lst())),
                  "the records a condition addresses: those whose field it reads and those it says EXISTS of"))
    return out


def info_defs() -> list[dict]:
    u, a = V("u"), V("a")
    exists = lambda r: crec("Lit", atom=cat(lit("E "), r), positive=TRUE)

    def info(kind, act, rec="", fld_="", rfs="", cond=None, extra=None, reads=None, addr=None):
        lits = concat2(ccall("condLits", cond), extra or lst()) if cond is not None else (extra or lst())
        canon = ccall("condCanon", cond) if cond is not None else TRUE
        rd = reads if reads is not None else (ccall("condReads", cond) if cond is not None else lst())
        return crec("RInfo", at=V("n"), action=act, kind=lit(kind), rec=rec if rec != "" else lit(""), fld=fld_ if fld_ != "" else lit(""),
                    rfs=rfs if rfs != "" else lit(""), canon=canon, lits=lits, reads=rd,
                    addr=addr if addr is not None else (ccall("condAddr", cond) if cond is not None else lst()))
    ra = lambda n, f: tget(n, f, V("x"))
    body = tcases("Run", u, [
        ("RRefuse", "x", TT("RRefuseArgs"), info("refuse", ra("RRefuseArgs", "a"), rfs=ra("RRefuseArgs", "rfs"), cond=ra("RRefuseArgs", "cond"))),
        ("RAnswer", "x", TT("RAnswerArgs"), info("answer", ra("RAnswerArgs", "a"))),
        ("RAnswerIf", "x", TT("RAnswerIfArgs"), info("answer", ra("RAnswerIfArgs", "a"), cond=ra("RAnswerIfArgs", "cond"))),
        ("RGive", "x", TT("RGiveArgs"), info("give", ra("RGiveArgs", "a"), rec=ra("RGiveArgs", "r"))),
        ("RReplace", "x", TT("RReplaceArgs"),
         info("replace", ra("RReplaceArgs", "a"), rec=ra("RReplaceArgs", "r"), fld_=ra("RReplaceArgs", "f"), extra=lst(exists(ra("RReplaceArgs", "r"))),
              reads=ccall("valReads", ra("RReplaceArgs", "val")), addr=concat2(lst(ra("RReplaceArgs", "r")), ccall("valReads", ra("RReplaceArgs", "val"))))),
        ("RReplaceIf", "x", TT("RReplaceIfArgs"),
         info("replace", ra("RReplaceIfArgs", "a"), rec=ra("RReplaceIfArgs", "r"), fld_=ra("RReplaceIfArgs", "f"), cond=ra("RReplaceIfArgs", "cond"),
              extra=lst(exists(ra("RReplaceIfArgs", "r"))),
              reads=concat2(ccall("condReads", ra("RReplaceIfArgs", "cond")), ccall("valReads", ra("RReplaceIfArgs", "val"))),
              addr=concat2(lst(ra("RReplaceIfArgs", "r")), concat2(ccall("condAddr", ra("RReplaceIfArgs", "cond")), ccall("valReads", ra("RReplaceIfArgs", "val")))))),
        ("RTakeOut", "x", TT("RTakeOutArgs"), info("takeout", ra("RTakeOutArgs", "a"), rec=ra("RTakeOutArgs", "rec"), extra=lst(exists(ra("RTakeOutArgs", "rec"))),
                                                           addr=lst(ra("RTakeOutArgs", "rec")))),
        ("RNoWrite", "x", S, info("nowrite", V("x"))),
        ("RNoWriteIf", "x", TT("RNoWriteIfArgs"), info("nowrite", ra("RNoWriteIfArgs", "a"), cond=ra("RNoWriteIfArgs", "cond")))])
    out = [CF("runInfo", [("n", I32), ("u", TT("Run"))], TYC("RInfo"), body, "what the check takes of a rule of one call, placed at n")]
    out.append(CF("infosOf", [("rs", L(TT("Rule")))], L(TYC("RInfo")),
                  prim("lists.bind", prim("lists.zipWith", lam("n", I32, lam("r", TT("Rule"),
                                                                           tcases("Rule", V("r"), [("PRun", "u", TT("Run"), lst(ccall("runInfo", V("n"), V("u"))))], default=lst()))),
                                          I.indices(prim("lists.length", V("rs"))), V("rs")),
                       lam("x", L(TYC("RInfo")), V("x"))),
                  "the rules of one call of a spec, each placed where it stands among the spec's rules"))
    return out


def point_defs() -> list[dict]:
    out = []
    p = lambda point, act, *ats: crec("Problem", point=lit(point), action=act, at=lst(*ats))
    same_lit = lambda x, y: and_(eqs(cget("Lit", "atom", x), cget("Lit", "atom", y)),
                                 or_(and_(cget("Lit", "positive", x), not_(cget("Lit", "positive", y))), and_(not_(cget("Lit", "positive", x)), cget("Lit", "positive", y))))
    out.append(CF("exclusive", [("a", L(TYC("Lit"))), ("b", L(TYC("Lit")))], B,
                  any_of(prim("lists.map", lam("x", TYC("Lit"), any_of(prim("lists.map", lam("y", TYC("Lit"), same_lit(V("x"), V("y"))), V("b")))), V("a"))),
                  "two conjunctions cannot both hold: a literal of one is denied in the other"))
    out.append(CF("complement", [("a", L(TYC("Lit"))), ("b", L(TYC("Lit")))], B,
                  and_(and_(icall("eqZ", prim("lists.length", V("a")), num(1)), icall("eqZ", prim("lists.length", V("b")), num(1))), ccall("exclusive", V("a"), V("b"))),
                  "one condition is exactly the denial of the other"))
    ofkind = lambda act, infos, kind: prim("lists.filter", lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), act), eqs(cget("RInfo", "kind", V("r")), lit(kind)))), infos)
    # points 2: answers
    r0, r1 = V("r0"), V("r1")
    at = lambda r: cget("RInfo", "at", r)
    pairs = lambda xs, ys, cond, mk: prim("lists.bind", xs, lam("r0", TYC("RInfo"), prim("lists.bind", ys, lam("r1", TYC("RInfo"),
                                                                                                           ite(and_(ltZ(at(r0), at(r1)), cond), lst(mk), lst())))))
    out.append(CF("answerPoints", [("act", S), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  let([("ans", ofkind(V("act"), V("infos"), "answer"))],
                      let([("n", prim("lists.length", V("ans")))],
                          concat2(
                              ite(icall("eqZ", V("n"), num(0)), lst(p("answer-missing", V("act"))), lst()),
                              concat2(
                                  match(prim("lists.head", V("ans")),  lst(), "r", TYC("RInfo"),
                                        ite(and_(icall("eqZ", V("n"), num(1)), and_(cget("RInfo", "canon", V("r")),
                                                 not_(icall("eqZ", prim("lists.length", cget("RInfo", "lits", V("r"))), num(0))))),
                                            lst(p("answer-not-total", V("act"), at(V("r")))), lst())),
                                  concat2(
                                      pairs(V("ans"), V("ans"), and_(and_(cget("RInfo", "canon", r0), cget("RInfo", "canon", r1)), not_(ccall("exclusive", cget("RInfo", "lits", r0), cget("RInfo", "lits", r1)))),
                                            p("answer-twice", V("act"), at(r0), at(r1))),
                                      concat2(
                                          pairs(V("ans"), V("ans"), or_(not_(cget("RInfo", "canon", r0)), not_(cget("RInfo", "canon", r1))), p("not-canonical", V("act"), at(r0), at(r1))),
                                          ite(and_(not_(icall("eqZ", V("n"), num(1))), and_(not_(icall("eqZ", V("n"), num(0))),
                                                                                         all_of(prim("lists.map", lam("r", TYC("RInfo"), cget("RInfo", "canon", V("r"))), V("ans"))))),
                                              # two or more: each pair exclusive (else answer-twice above), and exactly two that are each other's denial cover
                                              ite(and_(icall("eqZ", V("n"), num(2)), all_of(prim("lists.bind", V("ans"), lam("r0", TYC("RInfo"), prim("lists.map", lam("r1", TYC("RInfo"),
                                                                                                                                                          or_(icall("eqZ", at(r0), at(r1)), ccall("complement", cget("RInfo", "lits", r0), cget("RInfo", "lits", r1)))), V("ans")))))),
                                                  lst(),
                                                  ite(all_of(prim("lists.bind", V("ans"), lam("r0", TYC("RInfo"), prim("lists.map", lam("r1", TYC("RInfo"),
                                                                                                                                       or_(icall("eqZ", at(r0), at(r1)), ccall("exclusive", cget("RInfo", "lits", r0), cget("RInfo", "lits", r1)))), V("ans"))))),
                                                      prim("lists.map", lam("r", TYC("RInfo"), p("answer-uncovered", V("act"), at(V("r")))), V("ans")),
                                                      lst())),
                                              lst()))))))),
                  "point 2: an action's answer rules cover an admitted call exactly once"))
    eff = lambda act, infos: prim("lists.filter", lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), act),
                                                                              or_(or_(eqs(cget("RInfo", "kind", V("r")), lit("replace")), eqs(cget("RInfo", "kind", V("r")), lit("give"))),
                                                                                  eqs(cget("RInfo", "kind", V("r")), lit("takeout"))))), infos)
    out.append(CF("writePoints", [("act", S), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  let([("replaces", ofkind(V("act"), V("infos"), "replace")), ("nows", ofkind(V("act"), V("infos"), "nowrite")), ("effs", eff(V("act"), V("infos")))],
                      concat2(
                          pairs(V("replaces"), V("replaces"),
                                and_(and_(eqs(cget("RInfo", "rec", r0), cget("RInfo", "rec", r1)), eqs(cget("RInfo", "fld", r0), cget("RInfo", "fld", r1))),
                                     and_(and_(cget("RInfo", "canon", r0), cget("RInfo", "canon", r1)), not_(ccall("exclusive", cget("RInfo", "lits", r0), cget("RInfo", "lits", r1))))),
                                p("two-writes-one-field", V("act"), at(r0), at(r1))),
                          prim("lists.bind", V("nows"), lam("r0", TYC("RInfo"), prim("lists.bind", V("effs"), lam("r1", TYC("RInfo"),
                                ite(and_(and_(cget("RInfo", "canon", r0), cget("RInfo", "canon", r1)), not_(ccall("exclusive", cget("RInfo", "lits", r0), cget("RInfo", "lits", r1)))),
                                    lst(p("nowrite-over-effect", V("act"), at(r0), at(r1))),
                                    ite(or_(not_(cget("RInfo", "canon", r0)), not_(cget("RInfo", "canon", r1))), lst(p("not-canonical", V("act"), at(r0), at(r1))), lst())))))))),
                  "points 3 and 4: no two effect rules give one field two values; a MUST NOT write rule and an effect rule cannot both hold"))
    # point 5: a read of a record's field is guarded
    guard = lambda act, infos, rec: prim("lists.filter", lam("g", TYC("RInfo"),
                                                              and_(and_(eqs(cget("RInfo", "action", V("g")), act), eqs(cget("RInfo", "kind", V("g")), lit("refuse"))),
                                                                   any_of(prim("lists.map", lam("l", TYC("Lit"), and_(eqs(cget("Lit", "atom", V("l")), cat(lit("E "), rec)), not_(cget("Lit", "positive", V("l"))))),
                                                                               cget("RInfo", "lits", V("g")))))), infos)
    own_says = lambda r, rec: any_of(prim("lists.map", lam("l", TYC("Lit"), and_(eqs(cget("Lit", "atom", V("l")), cat(lit("E "), rec)), cget("Lit", "positive", V("l")))),
                                          cget("RInfo", "lits", r)))
    in_act = lambda: lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), V("act")), not_(eqs(cget("RInfo", "kind", V("r")), lit("refuse")))))
    guarded = lambda: not_(icall("eqZ", prim("lists.length", guard(V("act"), V("infos"), V("rec"))), num(0)))
    unguarded = lambda: ite(or_(own_says(V("r"), V("rec")), guarded()), lst(), lst(p("read-unguarded", V("act"), at(V("r")))))
    per_rec = lambda: lam("rec", S, unguarded())
    per_rule = lambda: lam("r", TYC("RInfo"), prim("lists.bind", cget("RInfo", "reads", V("r")), per_rec()))
    out.append(CF("readPoints", [("act", S), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  prim("lists.bind", prim("lists.filter", in_act(), V("infos")), per_rule()),
                  "point 5: a rule that reads a field of the addressed record stands behind a refusal for the missing record, or says EXISTS itself"))
    return out


def action_defs() -> list[dict]:
    out = []
    act = V("a")
    out.append(CF("hasKeyInput", [("ds", TYI("Decls")), ("a", TYI("ActDecl")), ("r", S)], B,
                  match(prim("lists.find", lam("k", TYI("Keyed"), eqs(I.get("Keyed", "rec", V("k")), V("r"))), I.get("Decls", "keys", V("ds"))), FALSE, "k", TYI("Keyed"),
                        match(prim("lists.find", lam("d", TYI("RecDecl"), eqs(I.get("RecDecl", "name", V("d")), V("r"))), I.get("Decls", "recs", V("ds"))), FALSE, "d", TYI("RecDecl"),
                              match(prim("lists.find", lam("g", TYI("FldDecl"), eqs(I.get("FldDecl", "name", V("g")), I.get("Keyed", "fld", V("k")))), I.get("RecDecl", "fields", V("d"))), FALSE,
                                    "g", TYI("FldDecl"),
                                    any_of(prim("lists.map", lam("w", L(S), icall("eqWords", V("w"), I.get("FldDecl", "words", V("g")))), I.get("ActDecl", "ins", act)))))),
                  "an input of the action is spelled as the key of the record r is (Execution Contract Input 4: an input and a field sharing a name)"))
    out.append(CF("keyPoints", [("ds", TYI("Decls")), ("a", TYI("ActDecl")), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  prim("lists.bind", prim("lists.filter", lam("r", TYC("RInfo"), eqs(cget("RInfo", "action", V("r")), I.get("ActDecl", "name", act))), V("infos")),
                       lam("r", TYC("RInfo"), prim("lists.bind", cget("RInfo", "addr", V("r")), lam("rec", S,
                           ite(ccall("hasKeyInput", V("ds"), act, V("rec")), lst(),
                               lst(crec("Problem", point=lit("no-key-input"), action=I.get("ActDecl", "name", act), at=lst(cget("RInfo", "at", V("r")))))))))),
                  "point 7: a rule that addresses a record names it by an input spelled as the record's key"))
    contract = lambda w: prim("logic.or", eqs(w, lit("invalid-request")), eqs(w, lit("storage-failure")))
    out.append(CF("refusalPoints", [("a", TYI("ActDecl")), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  prim("lists.bind", prim("lists.zipWith", lam("j", I32, lam("w", S, crec("Lit", atom=cat(lit("rfs_"), I.get("ActDecl", "no", act), lit("_"), prim("literals.printInt32", V("j"))), positive=not_(contract(V("w")))))),
                                          I.indices(prim("lists.length", I.get("ActDecl", "refuses", act))), I.get("ActDecl", "refuses", act)),
                       lam("l", TYC("Lit"), ite(and_(cget("Lit", "positive", V("l")),
                                                     icall("eqZ", prim("lists.length", prim("lists.filter", lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), I.get("ActDecl", "name", act)),
                                                                                                                                       eqs(cget("RInfo", "rfs", V("r")), cget("Lit", "atom", V("l"))))), V("infos"))), num(0))),
                                                lst(crec("Problem", point=lit("refusal-no-rule"), action=I.get("ActDecl", "name", act), at=lst())), lst()))),
                  "point 6: every refusal on a refuses line is a rule's or the contract's"))
    out.append(CF("checkAction", [("ds", TYI("Decls")), ("a", TYI("ActDecl")), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  concat2(ccall("answerPoints", I.get("ActDecl", "name", act), V("infos")),
                          concat2(ccall("writePoints", I.get("ActDecl", "name", act), V("infos")),
                                  concat2(ccall("readPoints", I.get("ActDecl", "name", act), V("infos")),
                                          concat2(ccall("refusalPoints", act, V("infos")), ccall("keyPoints", V("ds"), act, V("infos")))))),
                  "every point of one action"))
    out.append(CF("check", [("sp", TYI("Spec"))], L(TYC("Problem")),
                  let([("ds", icall("declsOf", V("sp")))],
                      prim("lists.bind", I.get("Decls", "acts", V("ds")), lam("a", TYI("ActDecl"),
                                                                                ccall("checkAction", V("ds"), V("a"), ccall("infosOf", I.get("Spec", "rules", V("sp"))))))),
                  "the problems of a spec: none where it is well formed"))
    return out


def module() -> dict:
    defs = types() + lit_defs() + info_defs() + point_defs() + action_defs()
    return {"name": NS,
            "metadata": {"description": "Generated by tools/spec/spec_check.py; never edited", "comments": [], "seeAlso": [], "provisions": []},
            "dependencies": [{"module": TR}, {"module": INT}], "definitions": defs}


def main(argv: list[str]) -> int:
    out = Path(argv[0]) / "grace"
    out.mkdir(parents=True, exist_ok=True)
    m = module()
    (out / "spec_check.json").write_text(json.dumps(m, indent=1) + "\n", encoding="utf-8")
    nt = sum(1 for d in m["definitions"] if "type" in d)
    print(f"{NS}: {nt} types, {len(m['definitions']) - nt} terms -> {out / 'spec_check.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
