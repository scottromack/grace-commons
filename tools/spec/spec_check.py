#!/usr/bin/env python3
"""The well-formedness check, as one Hydra module (unit `spec-first: the tree's type, the check and the interpreter are Hydra modules`,
step 4; assets/design/spec-first/step-1.md, item 8).

    python3 tools/spec/spec_check.py <out dir>          writes <out dir>/grace/spec_check.json

`check(spec)` answers the list of problems a spec has, none for a well-formed one. A problem is a point, an action and the places
(counted from one, in the order of the spec's rules) of the rules it is of. The points, each its own reason:

  answer-missing        an action has no answer rule
  answer-not-total      its one answer rule holds only where a condition does, and nothing covers the rest
  answer-twice          two answer rules of an action can both hold: a call is answered twice
  answer-uncovered      its answer rules cannot both hold, and some way of giving their atoms yes or no has no rule that holds in it: the case is the problem's
                        `missing`, each atom with its sign, and the places are those of every answer rule
  answer-atoms-over-cap the atoms of its answer rules are more than eight (over 256 cases): refused under a name of its own, never guessed
  two-writes-one-field  two effect rules can give one field two values
  nowrite-over-effect   a MUST NOT write rule and an effect rule of one action can both hold
  read-unguarded        a rule (a refusal, an effect, an answer or its arm) reads a field of the record the call names, and no refusal for the
                        missing record by the key's own input stands ahead of it (on the refuses line, for a refusal) and it does not say EXISTS
                        of the key's own input itself
  refusal-no-rule       a refusal on the refuses line is no rule's and not the contract's
  no-key-input          a rule addresses a record by an input, and no input of the action is spelled as the record's key and no rule of the action gives the record
                        with no condition of its own (a give under a condition leaves the record unnamed on a call where it does not hold, and an answer that reads it unread)
  not-canonical         a pair of conditions is not of the form the check decides (a rule with OR), refused and named, never guessed:
                        the one answer rule of an action, two answer rules, two rules replacing one field, a take out and a replace
  takeout-and-replace   a take out and a replace of one record in one action can both hold
  replace-not-text      a field is replaced with a bound: the interpreter leaves it unwritten and no meaning is made for it (a blank leaves the field with nothing)
  no-invalid-request    an action has an effect rule, or a rule or an answer arm that reads the record the call names behind a refusal for it, or an
                        input that no answer rule of it looks up (EXISTS or no EXISTS), and its refuses line does not list invalid-request
                        (Execution Contract Input 3, 8, 10)
  carry-broken          an action makes a record that may lack a field a rule says EVERY record MUST carry: the field is not the key the host allocates,
                        no rule of the action gives it wherever the record is made, a value that cannot be nothing, and it is not an input no rule names, which
                        the signature does not mark optional or whose blank a refusal names an answer for; or replaces such a field with a value that can be nothing (an optional input,
                        a stored field, blank) where neither a refusal of the action nor the rule's own condition shuts out the blank input
  take-from-caller      an input of an action is spelled as the field a rule says the action MUST NOT take from the business caller
  identify-twice        two rules say the atom identifies one record by two different fields
  carry-both-ways       one field is said both to be one a record MAY carry (no duty on a call: true of every outcome) and one EVERY record MUST carry
  bound-unnamed         the page declares more than one bound and an input of an action has no rule naming an answer over its cap
  replace-key           a rule replaces the field a record is identified by (the put would go in under the new key and the old record stand)
  host-gives-nonkey     a rule has the host give a field of a record other than the one the record is identified by
  give-and-name         one action gives a record and a rule of it names a record of the same kind: `the list` would mean two lists
  read-uncarried        an answer arm reads a field no rule says EVERY record of its kind carries
  input-unrecorded      an action replaces a field of a record, and an input of it is spelled as another field of that record (the key apart) that no
                        replace rule of the action writes: the input would be dropped (Execution Contract Input 4, Term kept input)
  refusal-off-line      a refusal rule gives a refusal that stands at no place of its action's refuses line
  record-undeclared     an action gives a record that no Term records line declares
  answer-of-taken-out   an answer arm of an action reads a field of a record the action takes out: a record taken out is not left, and an answer is read
                        of the records as the call leaves them (the execution pipeline, Step 4)
  arm-missing           an answer rule of an action names an arm the action's signature does not have: no answer is read, the call has no outcome
  member-undeclared     an answer arm names a member no entry of Kind: Member declares: its word is nowhere, the call has no outcome
  unread-form           a line or an entry of a form the interpreter has no reading of, named by its form: a Term records line of a record no Type
                        entry's Projection names, an entry of Kind: Parameter, a Member entry whose Projection is of several words, a Field entry with
                        no Projection (the interpreter passed them over in silence; unit `spec-first: a declaration is said once, first on List, Credential and Task`)
  bound-undeclared      a refusal rule names an answer for an input over a bound the page does not declare: the bound has no value, the rule never holds,
                        and an input over the page's one cap is bad with no refusal given (unit `spec-first: every call of a spec the check passes is refused or answered`)
  refusal-no-condition  a rule that refuses has no condition: it would hold of every call and give no call another outcome (unit `spec-first: a rule is one
                        condition and one effect`)
  replace-new-record    a rule replaces a field of a record the action gives: replace sets a field that holds a value (GRACE-lang, Term effect verbs), and a new record holds none
  definition-order      a name a Term line defines by a condition leans on a name no line above its own defines, or on one that does not itself stand so: a name that leans on itself, straight
                        or by another name, on a name a line below its own defines, or on a name no line defines; or two lines define it; or a part of its line is said of a record that is
                        not the line's own (the problem's action is the name's constant). The names are read in
                        one pass down the page, each from its own parts and the names above it. A rule whose condition leans on a name so refused, or says a name of a record its line does not define it of, has no meaning either (form-without-a-meaning);
                        nor has one that says a string input of a name EXCEEDS a bound where two lines say the name, or where its line lists a name no line above lists
                        (units `spec-first: a name a Term line defines by a condition is read as that condition` and `spec-first: [Revoke] of Credential has its meaning, and both theorems are said of it`, step 5)
  form-without-a-meaning an arm of an answers line is a form the grammar reads and no run gives a meaning yet (`every credential`, a record whole, a member and a
                        value set, a cited name, a term): the call has no outcome (unit `spec-first: what an action answers has one form for each thing`)
                        Also a rule of the fifth kind (PLat: a rule of one call no run gives a meaning yet), a give of a value, and a replace with what the host allocates (unit
                        `spec-first: a rule with no meaning yet stands beside the rules that run, and no page can say one unheard`)
  give-held-field       a rule gives a field of a record the action does not give, where a rule says EVERY record of its kind carries the field: give sets a field from an
                        input or the host, and a field every record carries holds a value (replace's sense)

A condition is put in one canonical form: a conjunction of literals, a literal being an atom and its sign: `a list EXISTS for the
input` (the literal carries its input: EXISTS for one input is no denial of EXISTS for another, and only the input the record's key is
spelled as guards a read of the record) and its denial, a comparison and the comparison it is denied by (EQUALS, DOES NOT EQUAL; EXCEEDS, DOES NOT EXCEED), the two sides
in the order the rule says them. An effect rule that takes out, or replaces a field of, the record the call names stands where that record
exists: `EXISTS` is a literal of its form. Two conditions cannot both hold where one has a literal whose denial the other has. It is of the
condition's shape alone and gives one answer for one tree; no phrase is said again (a second way of saying a thing does not parse).

The answers of an action are covered case by case (unit `spec-first: an action with three answers or more is shown covered, case by case`): the atoms of its
answer rules, each once; for each way of giving each atom yes or no, one of the rules has all its literals true. The rule for two, a condition and its denial, is
one instance of it. What the form alone does not know is not taken as known: three answers of one host function (matches, does not, refuses) are three atoms, and
a case that cannot come about is named as uncovered.

What the check refuses though the page may be right, and keeps refusing (a shape it does not decide is refused and named, never guessed): two answer rules that are
a conjunction of more than one comparison and its denial said as one rule with OR (`not-canonical`; said as several rules it is covered by cases); a rule with OR where
it stands on a pair the check decides (the one answer rule, two answer rules, two rules replacing one field, a take out and a replace). A refusal
rule with OR stands: it is run, never compared. What no check here decides, and so is left to the host's own statements: that a history rule
(a field no action changes, an author that never changes) holds of the effect rules.

`no-invalid-request` also refuses the many right actions whose own rule answers a malformed id with not-known and that list no invalid-request
(Task, Cart, Gift Card): the form that says so comes with the first of them. `give-and-name` refuses Credential's [Rotate]: until a form says which of
two records `the credential` means, it is refused under its own name.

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
def crec(_t, /, **fields):
    if _t == "Problem" and "missing" not in fields:      # a problem of any point but the answers' cover names no case missed
        fields["missing"] = lst()
    return I.LA.record(f"{NS}.{_t}", list(fields.items()))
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
        cdef("Lit", {"record": [fld("atom", L(S)), fld("positive", B)]}, "a literal of a canonical condition: an atom, a list of words, and its sign"),
        cdef("RInfo", {"record": [fld("at", I32), fld("action", S), fld("kind", S), fld("rec", S), fld("fld", S), fld("rfs", S),
                                  fld("canon", B), fld("lits", L(TYC("Lit"))), fld("reads", L(S)), fld("addr", L(S)),
                                  fld("cmps", L(TT("Cmp"))), fld("textual", B), fld("nothing", B), fld("vname", S), fld("guard", S), fld("guards", L(TYC("Lit")))]},
             "what the check takes of a rule of one call: its place, its action, its kind, the record and field it writes, the refusal it gives, "
             "whether its condition is canonical, the condition as literals, the records whose field it reads, the records it addresses, "
             "the comparisons of its condition, the literals of the parts that alone make it hold, whether the value it gives a field is no bound, whether that value can be nothing (blank, left out) and the input it names"),
        cdef("Ident", {"record": [fld("at", I32), fld("rec", S), fld("fld", S)]}, "a rule that says the atom identifies a record by a field, and its place"),
        cdef("Problem", {"record": [fld("point", S), fld("action", S), fld("at", L(I32)), fld("missing", L(TYC("Lit")))]},
             "a problem: the point, the action, the places of the rules and, for an answer no rule covers, the case missed: each atom of the answer rules with its sign"),
    ]


def lit_defs() -> list[dict]:
    c, v = V("c"), V("v")
    out = []
    out.append(CF("showVal", [("v", TT("Val"))], L(S),
                  tcases("Val", v, [
                      ("VRef", "r", TT("Ref"), lst(lit("in"), icall("refName", V("r")))),
                      ("VStored", "x", TT("VStoredArgs"), lst(lit("st"), tget("VStoredArgs", "r", V("x")), tget("VStoredArgs", "fld", V("x")))),
                      ("VBlank", "u", UNIT, lst(lit("blank"))),
                      ("VBound", "b", S, lst(lit("bnd"), V("b"))),
                      I.lat_val_case(lst(lit("now")), lambda m: lst(lit("mem"), m), lst(lit("lat")))]), "a value as the words of an atom: its kind and what names it, one word each"))
    out.append(CF("litOfCmp", [("c", TT("Cmp"))], TYC("Lit"),
                  tcases("Cmp", c, [("CmpOf", "x", TT("CmpOfArgs"), let(
                      [("op", tget("CmpOfArgs", "op", V("x")))],
                      crec("Lit", atom=concat2(lst(tcases("Op", V("op"), [("OEq", "u", UNIT, lit("eq")), ("ONeq", "u", UNIT, lit("eq")),
                                                                      ("OExc", "u", UNIT, lit("exc")), ("ONexc", "u", UNIT, lit("exc")),
                                                                      ("OPre", "u", UNIT, lit("pre")), ("ONpre", "u", UNIT, lit("pre"))] + I.new_op_cases(lit("?")))),
                                                 concat2(ccall("showVal", tget("CmpOfArgs", "val", V("x"))), ccall("showVal", tget("CmpOfArgs", "val2", V("x"))))),
                           positive=tcases("Op", V("op"), [("OEq", "u", UNIT, TRUE), ("ONeq", "u", UNIT, FALSE), ("OExc", "u", UNIT, TRUE), ("ONexc", "u", UNIT, FALSE),
                                                                                ("OPre", "u", UNIT, TRUE), ("ONpre", "u", UNIT, FALSE)] + I.new_op_cases(TRUE)))))]
                         + [("CLat", "y", TT("UCmp"), tcases("UCmp", V("y"), [("UAny", "a", TT("UAnyArgs"), tcases("Op", tget("UAnyArgs", "op", V("a")), [
                             ("OExc", "u", UNIT, crec("Lit", atom=concat2(lst(lit("any"), tget("UAnyArgs", "nmv", V("a"))), ccall("showVal", tget("UAnyArgs", "val", V("a")))), positive=TRUE)),
                             ("ONexc", "u", UNIT, crec("Lit", atom=concat2(lst(lit("any"), tget("UAnyArgs", "nmv", V("a"))), ccall("showVal", tget("UAnyArgs", "val", V("a")))), positive=FALSE))],
                             default=crec("Lit", atom=lst(lit("?")), positive=TRUE)))], default=crec("Lit", atom=lst(lit("?")), positive=TRUE)))]),
                  "a comparison as a literal: the two sides in the order the rule says them, and the sign the operator gives"))
    out.append(CF("partLit", [("p", TT("Prt"))], TYC("Lit"),
                  tcases("Prt", V("p"), [
                      ("PCmp", "m", TT("Cmp"), ccall("litOfCmp", V("m"))),
                      ("PEx", "x", TT("PExArgs"), crec("Lit", atom=lst(lit("E"), tget("PExArgs", "r", V("x")), icall("refName", tget("PExArgs", "ref", V("x")))), positive=TRUE)),
                      ("PNoEx", "x", TT("PNoExArgs"), crec("Lit", atom=lst(lit("E"), tget("PNoExArgs", "r", V("x")), icall("refName", tget("PNoExArgs", "ref", V("x")))), positive=FALSE)),
                      ("PU", "u", TT("UPrt"), tcases("UPrt", V("u"), [
                          ("UIs", "x", TT("UIsArgs"), crec("Lit", atom=lst(lit("is"), tget("UIsArgs", "nmv", V("x"))), positive=TRUE)),
                          ("UIsNot", "x", TT("UIsNotArgs"), crec("Lit", atom=lst(lit("is"), tget("UIsNotArgs", "nmv", V("x"))), positive=FALSE)),
                          ("UFound", "x", TT("UFoundArgs"), tcases("Qn", tget("UFoundArgs", "qn", V("x")), [
                              ("QnA", "w", UNIT, crec("Lit", atom=lst(lit("located"), tget("UFoundArgs", "nmv", V("x")), icall("refName", tget("UFoundArgs", "ref", V("x")))), positive=TRUE)),
                              ("QnNo", "w", UNIT, crec("Lit", atom=lst(lit("located"), tget("UFoundArgs", "nmv", V("x")), icall("refName", tget("UFoundArgs", "ref", V("x")))), positive=FALSE))],
                              default=crec("Lit", atom=lst(lit("?")), positive=TRUE)))],
                          default=crec("Lit", atom=lst(lit("?")), positive=TRUE)))]),
                  "a part of a condition as a literal: a comparison's, an EXISTS (its sign the part's), a name the record is (its sign the part's), a part no run gives a meaning yet an atom of its own"))
    part_lit = lambda: lam("p", TT("Prt"), ccall("partLit", V("p")))
    out.append(CF("condLits", [("c", TT("Cond"))], L(TYC("Lit")),
                  tcases("Cond", c, [
                      ("COne", "p", TT("Prt"), lst(ccall("partLit", V("p")))),
                      ("CAnd", "x", TT("CAndArgs"), prim("lists.map", part_lit(), icall("condParts", c))),
                      ("COr", "x", TT("COrArgs"), lst())]),
                  "a condition as the literals of a conjunction: its one part, each part under AND (none for a condition with OR: it is not canonical)"))
    # the parts that alone make a condition hold: the one part, each part under OR; under AND none does (a refusal stands guard by such a part, Refusal 2)
    out.append(CF("condGuards", [("c", TT("Cond"))], L(TYC("Lit")),
                  tcases("Cond", c, [
                      ("COne", "p", TT("Prt"), lst(ccall("partLit", V("p")))),
                      ("CAnd", "x", TT("CAndArgs"), lst()),
                      ("COr", "x", TT("COrArgs"), prim("lists.map", part_lit(), icall("condParts", c)))]),
                  "the literals of the parts that alone make a condition hold: its one part, each part under OR, none under AND"))
    out.append(CF("condCanon", [("c", TT("Cond"))], B, tcases("Cond", c, [("COr", "x", TT("COrArgs"), FALSE)], default=TRUE), "a condition is of the form the check decides"))
    valreads = lambda v_: tcases("Val", v_, [("VStored", "x", TT("VStoredArgs"), lst(tget("VStoredArgs", "r", V("x"))))], default=lst())
    cmpreads = lambda m_: tcases("Cmp", m_, [("CmpOf", "x", TT("CmpOfArgs"),
                                              concat2(valreads(tget("CmpOfArgs", "val", V("x"))), valreads(tget("CmpOfArgs", "val2", V("x")))))] + I.new_cmp_cases(lst()))
    out.append(CF("cmpReads", [("m", TT("Cmp"))], L(S), cmpreads(V("m")), "the records whose field a comparison reads"))
    out.append(CF("valReads", [("v", TT("Val"))], L(S), valreads(V("v")), "the records whose field a value reads"))
    out.append(CF("partReads", [("p", TT("Prt"))], L(S), tcases("Prt", V("p"), [("PCmp", "m", TT("Cmp"), ccall("cmpReads", V("m"))),
                                                                              ("PU", "u", TT("UPrt"), tcases("UPrt", V("u"), [("UIs", "x", TT("UIsArgs"), lst(tget("UIsArgs", "r", V("x")))),
                                                                                                                          ("UIsNot", "x", TT("UIsNotArgs"), lst(tget("UIsNotArgs", "r", V("x"))))], default=lst()))], default=lst()),
                  "the records whose field a part reads: a comparison's, and the record a name is said of"))
    out.append(CF("condReads", [("c", TT("Cond"))], L(S),
                  prim("lists.bind", icall("condParts", c), lam("p", TT("Prt"), ccall("partReads", V("p")))), "the records whose field a condition reads"))
    out.append(CF("partAddr", [("p", TT("Prt"))], L(S),
                  tcases("Prt", V("p"), [("PEx", "x", TT("PExArgs"), lst(tget("PExArgs", "r", V("x")))), ("PNoEx", "x", TT("PNoExArgs"), lst(tget("PNoExArgs", "r", V("x"))))], default=lst()),
                  "the record a part says EXISTS of"))
    out.append(CF("condAddr", [("c", TT("Cond"))], L(S),
                  concat2(ccall("condReads", V("c")), prim("lists.bind", icall("condParts", c), lam("p", TT("Prt"), ccall("partAddr", V("p"))))),
                  "the records a condition addresses: those whose field it reads and those it says EXISTS of"))
    # a rule's condition or none: what a rule with none says is what an empty conjunction says
    kk = V("k")
    out.append(CF("cndLits", [("k", TT("Cnd"))], L(TYC("Lit")), tcases("Cnd", kk, [("CNone", "u", UNIT, lst()), ("CIf", "c", TT("Cond"), ccall("condLits", V("c")))]),
                  "a rule's condition as literals: none for a rule with none"))
    out.append(CF("cndCanon", [("k", TT("Cnd"))], B, tcases("Cnd", kk, [("CNone", "u", UNIT, TRUE), ("CIf", "c", TT("Cond"), ccall("condCanon", V("c")))]),
                  "a rule's condition is of the form the check decides: a rule with none is"))
    out.append(CF("cndGuards", [("k", TT("Cnd"))], L(TYC("Lit")), tcases("Cnd", kk, [("CNone", "u", UNIT, lst()), ("CIf", "c", TT("Cond"), ccall("condGuards", V("c")))]),
                  "the literals of the parts of a rule's condition that alone make it hold: none for a rule with none"))
    out.append(CF("cndReads", [("k", TT("Cnd"))], L(S), tcases("Cnd", kk, [("CNone", "u", UNIT, lst()), ("CIf", "c", TT("Cond"), ccall("condReads", V("c")))]),
                  "the records whose field a rule's condition reads"))
    out.append(CF("cndAddr", [("k", TT("Cnd"))], L(S), tcases("Cnd", kk, [("CNone", "u", UNIT, lst()), ("CIf", "c", TT("Cond"), ccall("condAddr", V("c")))]),
                  "the records a rule's condition addresses"))
    out.append(CF("srcReads", [("s", TT("Src"))], L(S), tcases("Src", V("s"), [("SVal", "v", TT("Val"), ccall("valReads", V("v")))], default=lst()),
                  "the records whose field a source reads: none for what the host allocated"))
    out.append(CF("srcTextual", [("s", TT("Src"))], B,
                  tcases("Src", V("s"), [("SVal", "v", TT("Val"), tcases("Val", V("v"), [("VBound", "w", S, FALSE)], default=TRUE))], default=TRUE),
                  "a source is no bound: a blank is a field left with nothing, a bound no text"))
    out.append(CF("srcName", [("s", TT("Src"))], S,
                  tcases("Src", V("s"), [("SVal", "v", TT("Val"), tcases("Val", V("v"), [("VRef", "r", TT("Ref"), icall("refName", V("r")))], default=lit("")))], default=lit("")),
                  "the input constant a source's value names, none (empty) where it names none"))
    x_ = V("x")
    says_not_blank = and_(tcases("Op", tget("CmpOfArgs", "op", x_), [("ONeq", "u", UNIT, TRUE)], default=FALSE),
                          tcases("Val", tget("CmpOfArgs", "val2", x_), [("VBlank", "w", UNIT, TRUE)], default=FALSE))
    of_input = tcases("Val", tget("CmpOfArgs", "val", x_), [("VRef", "r", TT("Ref"), icall("refName", V("r")))], default=lit(""))
    by_cmp = tcases("Cmp", V("m"), [("CmpOf", "x", TT("CmpOfArgs"), ite(says_not_blank, of_input, lit("")))], default=lit(""))
    by_cond = tcases("Cond", V("c"), [("COne", "q", TT("Prt"), tcases("Prt", V("q"), [("PCmp", "m", TT("Cmp"), by_cmp)], default=lit("")))], default=lit(""))
    out.append(CF("condGuard", [("k", TT("Cnd"))], S, tcases("Cnd", V("k"), [("CIf", "c", TT("Cond"), by_cond)], default=lit("")),
                  "the input a rule's own condition says is not blank, where the condition is that one comparison alone (none, empty, otherwise)"))
    return out


def decl_helpers() -> list[dict]:
    """What the check reads of the declarations: the input an action spells as a record's key, the words of a field, an action's arms."""
    ds, a, r, f = V("ds"), V("a"), V("r"), V("f")
    out = []
    out.append(CF("actOf", [("ds", TYI("Decls")), ("a", S)], I.O(TYI("ActDecl")),
                  prim("lists.find", lam("d", TYI("ActDecl"), eqs(I.get("ActDecl", "name", V("d")), a)), I.get("Decls", "acts", ds)),
                  "an action's declaration"))
    out.append(CF("fldWords", [("ds", TYI("Decls")), ("r", S), ("f", S)], I.O(L(S)),
                  match(prim("lists.find", lam("d", TYI("RecDecl"), eqs(I.get("RecDecl", "name", V("d")), r)), I.get("Decls", "recs", ds)), NONE(), "d", TYI("RecDecl"),
                        match(prim("lists.find", lam("g", TYI("FldDecl"), eqs(I.get("FldDecl", "name", V("g")), f)), I.get("RecDecl", "fields", V("d"))),
                              NONE(), "g", TYI("FldDecl"), SOME(I.get("FldDecl", "words", V("g"))))),
                  "the words of a record's field"))
    out.append(CF("keyFld", [("ds", TYI("Decls")), ("r", S)], I.O(S),
                  match(prim("lists.find", lam("k", TYI("Keyed"), eqs(I.get("Keyed", "rec", V("k")), r)), I.get("Decls", "keys", ds)), NONE(), "k", TYI("Keyed"),
                        SOME(I.get("Keyed", "fld", V("k")))), "the field a record is identified by"))
    out.append(CF("spelled", [("a", TYI("ActDecl")), ("w", L(S))], B,
                  any_of(prim("lists.map", lam("x", L(S), icall("eqWords", V("x"), V("w"))), I.get("ActDecl", "ins", a))),
                  "an input of the action is spelled with these words"))
    out.append(CF("keyOf", [("ds", TYI("Decls")), ("a", S), ("r", S)], S,
                  match(ccall("actOf", ds, a), lit(""), "d", TYI("ActDecl"),
                        match(ccall("keyFld", ds, r), lit(""), "kf", S,
                              match(ccall("fldWords", ds, r, V("kf")), lit(""), "w", L(S),
                                    match(prim("lists.find", lam("j", I32, match(I.nth(I.get("ActDecl", "ins", V("d")), V("j")), FALSE, "x", L(S), icall("eqWords", V("x"), V("w")))),
                                               I.indices(prim("lists.length", I.get("ActDecl", "ins", V("d"))))),
                                          lit(""), "j", I32, cat(lit("inp_"), I.get("ActDecl", "no", V("d")), lit("_"), prim("literals.printInt32", V("j"))))))),
                  "the input of the action spelled as the key of the record r, as its constant (nothing where none is)"))
    out.append(CF("armReads", [("ds", TYI("Decls")), ("a", S), ("p", S)], L(S),
                  match(ccall("actOf", ds, a), lst(), "d", TYI("ActDecl"),
                        match(I.named(cat(lit("pay_"), I.get("ActDecl", "no", V("d")), lit("_")), I.get("ActDecl", "arms", V("d")), V("p"), TT("Arm")), lst(), "m", TT("Arm"),
                              tcases("Arm", V("m"), [("ArmMem", "w", S, lst()),
                                                     ("ArmFld", "x", TT("ArmFldArgs"), lst(tget("ArmFldArgs", "r", V("x")))),
                                                     ("ArmCall", "x", TT("ArmCallArgs"), lst(tget("ArmCallArgs", "r", V("x"))))] + I.new_arm_cases(lst())))),
                  "the record whose fields an answer arm reads"))
    out.append(CF("srcNothing", [("ds", TYI("Decls")), ("act", S), ("s", TT("Src"))], B,
                  tcases("Src", V("s"), [("SVal", "v", TT("Val"), tcases("Val", V("v"), [
                      ("VRef", "r", TT("Ref"), match(ccall("actOf", V("ds"), V("act")), FALSE, "d", TYI("ActDecl"),
                          any_of(prim("lists.map", lam("j", I32, and_(eqs(cat(lit("inp_"), I.get("ActDecl", "no", V("d")), lit("_"), prim("literals.printInt32", V("j"))), icall("refName", V("r"))),
                                                                      match(I.nth(I.get("ActDecl", "opts", V("d")), V("j")), FALSE, "o", B, V("o")))),
                                       I.indices(prim("lists.length", I.get("ActDecl", "ins", V("d")))))))),
                      ("VBound", "w", S, FALSE)], default=TRUE))], default=FALSE),
                  "the value a source gives can be nothing: an input the signature marks optional, a field of a record (which may lack it) or the word blank; an input that is not optional is text the contract lets pass (Input 8)"))
    return out


def info_defs() -> list[dict]:
    u, a = V("u"), V("a")
    n_ = lambda: V("n")
    exists = lambda ds_, act_, r: crec("Lit", atom=lst(lit("E"), r, ccall("keyOf", ds_, act_, r)), positive=TRUE)
    ds = V("ds")

    def info(kind, act, rec="", fld_="", rfs="", cond=None, extra=None, reads=None, addr=None, textual=None, more_reads=None, nothing=None, vname=None, guard=None):
        lits = concat2(ccall("cndLits", cond), extra or lst())
        canon = ccall("cndCanon", cond)
        rd = reads if reads is not None else ccall("cndReads", cond)
        if more_reads is not None:
            rd = concat2(rd, more_reads)
        return crec("RInfo", at=V("n"), action=act, kind=lit(kind), rec=rec if rec != "" else lit(""), fld=fld_ if fld_ != "" else lit(""),
                    rfs=rfs if rfs != "" else lit(""), canon=canon, lits=lits, reads=rd,
                    addr=addr if addr is not None else ccall("cndAddr", cond),
                    cmps=icall("cndNameCmps", cond), textual=textual if textual is not None else TRUE,
                    nothing=nothing if nothing is not None else FALSE, vname=vname if vname is not None else lit(""),
                    guard=guard if guard is not None else lit(""), guards=ccall("cndGuards", cond))
    ra = lambda n, f: tget(n, f, V("x"))
    a_, k_ = ra("RDoArgs", "a"), ra("RDoArgs", "cnd")
    ry = lambda f: tget("ESetArgs", f, V("y"))
    rec_exists = lambda r_: exists(ds, a_, r_)
    replace = info("replace", a_, rec=ry("r"), fld_=ry("fld"), cond=k_, extra=lst(rec_exists(ry("r"))), textual=ccall("srcTextual", ry("src")),
                   nothing=ccall("srcNothing", ds, a_, ry("src")), vname=ccall("srcName", ry("src")), guard=ccall("condGuard", k_),
                   reads=concat2(ccall("cndReads", k_), ccall("srcReads", ry("src"))),
                   addr=concat2(lst(ry("r")), concat2(ccall("cndAddr", k_), ccall("srcReads", ry("src")))))
    # a give from the host is a record made (the key the host allocates); a give of a value is a field set no run gives a meaning, and newFormPoints refuses it (verbPoints reads a give of a value beside it: a held field)
    give = tcases("Src", ry("src"), [("SHost", "h", UNIT, info("give", a_, rec=ry("r"), fld_=ry("fld"), cond=k_)),
                                      ("SVal", "v", TT("Val"), info("giveval", a_, rec=ry("r"), fld_=ry("fld"), cond=k_, more_reads=ccall("srcReads", ry("src")), nothing=ccall("srcNothing", ds, a_, ry("src")), vname=ccall("srcName", ry("src")),
                                                                    addr=concat2(ccall("cndAddr", k_), ccall("srcReads", ry("src")))))])
    body = tcases("Run", u, [("RDo", "x", TT("RDoArgs"), tcases("Eff", ra("RDoArgs", "eff"), [
        ("ERefuse", "w", S, info("refuse", a_, rfs=V("w"), cond=k_)),
        ("EAnswer", "p", S, info("answer", a_, cond=k_, more_reads=ccall("armReads", ds, a_, V("p")),
                                 addr=concat2(ccall("cndAddr", k_), ccall("armReads", ds, a_, V("p"))))),
        ("ESet", "y", TT("ESetArgs"), tcases("Verb", ry("verb"), [("VGive", "u", UNIT, give), ("VReplace", "u", UNIT, replace)])),
        ("ETakeOut", "rc", S, info("takeout", a_, rec=V("rc"), cond=k_, extra=lst(rec_exists(V("rc"))), addr=lst(V("rc")))),
        ("ENoWrite", "u", UNIT, info("nowrite", a_, cond=k_))]))])
    out = [CF("runInfo", [("ds", TYI("Decls")), ("n", I32), ("u", TT("Run"))], TYC("RInfo"), body, "what the check takes of a rule of one call, placed at n")]
    out.append(CF("infosOf", [("ds", TYI("Decls")), ("rs", L(TT("Rule")))], L(TYC("RInfo")),
                  prim("lists.bind", prim("lists.zipWith", lam("n", I32, lam("r", TT("Rule"),
                                                                           tcases("Rule", V("r"), [("PRun", "u", TT("Run"), lst(ccall("runInfo", ds, V("n"), V("u"))))], default=lst()))),
                                          I.indices(prim("lists.length", V("rs"))), V("rs")),
                       lam("x", L(TYC("RInfo")), V("x"))),
                  "the rules of one call of a spec, each placed where it stands among the spec's rules"))
    return out


def point_defs() -> list[dict]:
    out = []
    p = lambda point, act, *ats: crec("Problem", point=lit(point), action=act, at=lst(*ats), missing=lst())
    Lt, Ws, Cs = TYC("Lit"), L(S), L(L(TYC("Lit")))
    # the cover by cases (unit `spec-first: an action with three answers or more is shown covered, case by case`): the atoms of the answer rules, each once;
    # every way of giving each atom yes or no is a case; a rule holds in a case where each of its literals is the case's
    out.append(CF("answerLits", [("ans", L(TYC("RInfo")))], L(Lt), prim("lists.bind", V("ans"), lam("r", TYC("RInfo"), cget("RInfo", "lits", V("r")))),
                  "the literals of the answer rules, rule by rule"))
    out.append(CF("atomsOf", [("lits", L(Lt))], L(Ws),
                  prim("lists.foldl", lam("acc", L(Ws), lam("l", Lt, ite(any_of(prim("lists.map", lam("a", Ws, icall("eqWords", V("a"), cget("Lit", "atom", V("l")))), V("acc"))),
                                                                       V("acc"), concat2(V("acc"), lst(cget("Lit", "atom", V("l"))))))), lst(), V("lits")),
                  "the atoms of some literals, each once, in the order they are first said"))
    out.append(CF("casesOf", [("atoms", L(Ws))], Cs,
                  prim("lists.foldl", lam("acc", Cs, lam("a", Ws, prim("lists.bind", V("acc"), lam("c", L(Lt), lst(concat2(V("c"), lst(crec("Lit", atom=V("a"), positive=TRUE))),
                                                                                                                 concat2(V("c"), lst(crec("Lit", atom=V("a"), positive=FALSE)))))))),
                       lst(lst()), V("atoms")),
                  "every way of giving each atom yes or no: a case is one literal of each atom"))
    out.append(CF("inCase", [("case", L(Lt)), ("l", Lt)], B,
                  any_of(prim("lists.map", lam("x", Lt, and_(icall("eqWords", cget("Lit", "atom", V("x")), cget("Lit", "atom", V("l"))),
                                                             or_(and_(cget("Lit", "positive", V("x")), cget("Lit", "positive", V("l"))),
                                                                 and_(not_(cget("Lit", "positive", V("x"))), not_(cget("Lit", "positive", V("l"))))))), V("case"))),
                  "a literal is one of a case's"))
    out.append(CF("holdsIn", [("case", L(Lt)), ("lits", L(Lt))], B, all_of(prim("lists.map", lam("l", Lt, ccall("inCase", V("case"), V("l"))), V("lits"))),
                  "a rule with these literals holds in the case: each of its literals is the case's"))
    out.append(CF("coveredBy", [("ans", L(TYC("RInfo"))), ("case", L(Lt))], B,
                  any_of(prim("lists.map", lam("r", TYC("RInfo"), ccall("holdsIn", V("case"), cget("RInfo", "lits", V("r")))), V("ans"))),
                  "one of the answer rules holds in the case"))
    out.append(CF("uncovered", [("ans", L(TYC("RInfo")))], Cs,
                  prim("lists.filter", lam("c", L(Lt), not_(ccall("coveredBy", V("ans"), V("c")))), ccall("casesOf", ccall("atomsOf", ccall("answerLits", V("ans"))))),
                  "the cases of the answer rules' atoms that no answer rule holds in"))
    same_lit = lambda x, y: and_(icall("eqWords", cget("Lit", "atom", x), cget("Lit", "atom", y)),
                                 or_(and_(cget("Lit", "positive", x), not_(cget("Lit", "positive", y))), and_(not_(cget("Lit", "positive", x)), cget("Lit", "positive", y))))
    out.append(CF("exclusive", [("a", L(TYC("Lit"))), ("b", L(TYC("Lit")))], B,
                  any_of(prim("lists.map", lam("x", TYC("Lit"), any_of(prim("lists.map", lam("y", TYC("Lit"), same_lit(V("x"), V("y"))), V("b")))), V("a"))),
                  "two conjunctions cannot both hold: a literal of one is denied in the other"))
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
                                            lst(p("answer-not-total", V("act"), at(V("r")))),
                                            ite(and_(icall("eqZ", V("n"), num(1)), not_(cget("RInfo", "canon", V("r")))),
                                                lst(p("not-canonical", V("act"), at(V("r")))), lst()))),
                                  concat2(
                                      pairs(V("ans"), V("ans"), and_(and_(cget("RInfo", "canon", r0), cget("RInfo", "canon", r1)), not_(ccall("exclusive", cget("RInfo", "lits", r0), cget("RInfo", "lits", r1)))),
                                            p("answer-twice", V("act"), at(r0), at(r1))),
                                      concat2(
                                          pairs(V("ans"), V("ans"), or_(not_(cget("RInfo", "canon", r0)), not_(cget("RInfo", "canon", r1))), p("not-canonical", V("act"), at(r0), at(r1))),
                                          ite(and_(not_(icall("eqZ", V("n"), num(1))), and_(not_(icall("eqZ", V("n"), num(0))),
                                                                                         all_of(prim("lists.map", lam("r", TYC("RInfo"), cget("RInfo", "canon", V("r"))), V("ans"))))),
                                              # two or more, each of the form the check decides: each pair exclusive (else answer-twice above), and for each way of giving each atom yes or no
                                              # one rule holds; over eight atoms (256 cases) the action is refused under a name of its own
                                              ite(all_of(prim("lists.bind", V("ans"), lam("r0", TYC("RInfo"), prim("lists.map", lam("r1", TYC("RInfo"),
                                                                                                                                  or_(icall("eqZ", at(r0), at(r1)), ccall("exclusive", cget("RInfo", "lits", r0), cget("RInfo", "lits", r1)))), V("ans"))))),
                                                  ite(icall("gtZ", prim("lists.length", ccall("atomsOf", ccall("answerLits", V("ans")))), num(8)),
                                                      lst(crec("Problem", point=lit("answer-atoms-over-cap"), action=V("act"), at=prim("lists.map", lam("r", TYC("RInfo"), at(V("r"))), V("ans")), missing=lst())),
                                                      prim("lists.map", lam("c", L(TYC("Lit")), crec("Problem", point=lit("answer-uncovered"), action=V("act"),
                                                                                                     at=prim("lists.map", lam("r", TYC("RInfo"), at(V("r"))), V("ans")), missing=V("c"))),
                                                           ccall("uncovered", V("ans")))),
                                                  lst()),
                                              lst()))))))),
                  "point 2: an action's answer rules cover an admitted call exactly once"))
    eff = lambda act, infos: prim("lists.filter", lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), act),
                                                                              or_(or_(eqs(cget("RInfo", "kind", V("r")), lit("replace")), eqs(cget("RInfo", "kind", V("r")), lit("give"))),
                                                                                  eqs(cget("RInfo", "kind", V("r")), lit("takeout"))))), infos)
    both_canon = lambda: and_(cget("RInfo", "canon", r0), cget("RInfo", "canon", r1))
    can_both = lambda: and_(both_canon(), not_(ccall("exclusive", cget("RInfo", "lits", r0), cget("RInfo", "lits", r1))))
    cross = lambda xs, ys, cond, mk: prim("lists.bind", xs, lam("r0", TYC("RInfo"), prim("lists.bind", ys, lam("r1", TYC("RInfo"), ite(cond, lst(mk), lst())))))
    same_field = lambda: and_(eqs(cget("RInfo", "rec", r0), cget("RInfo", "rec", r1)), eqs(cget("RInfo", "fld", r0), cget("RInfo", "fld", r1)))
    out.append(CF("writePoints", [("act", S), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  let([("gvals", ofkind(V("act"), V("infos"), "giveval")), ("replaces", ofkind(V("act"), V("infos"), "replace")), ("nows", ofkind(V("act"), V("infos"), "nowrite")), ("effs", eff(V("act"), V("infos"))),
                       ("takeouts", ofkind(V("act"), V("infos"), "takeout"))],
                      concat2(
                          pairs(V("gvals"), V("gvals"), and_(same_field(), can_both()), p("two-writes-one-field", V("act"), at(r0), at(r1))),
                      concat2(
                          pairs(V("gvals"), V("gvals"), and_(same_field(), not_(both_canon())), p("not-canonical", V("act"), at(r0), at(r1))),
                      concat2(
                          pairs(V("replaces"), V("replaces"), and_(same_field(), can_both()), p("two-writes-one-field", V("act"), at(r0), at(r1))),
                          concat2(
                              pairs(V("replaces"), V("replaces"), and_(same_field(), not_(both_canon())), p("not-canonical", V("act"), at(r0), at(r1))),
                              concat2(
                                  cross(V("takeouts"), V("replaces"), and_(eqs(cget("RInfo", "rec", r0), cget("RInfo", "rec", r1)), can_both()),
                                        p("takeout-and-replace", V("act"), at(r0), at(r1))),
                                  concat2(
                                      cross(V("takeouts"), V("replaces"), and_(eqs(cget("RInfo", "rec", r0), cget("RInfo", "rec", r1)), not_(both_canon())),
                                            p("not-canonical", V("act"), at(r0), at(r1))),
                                      concat2(
                                          prim("lists.bind", V("replaces"), lam("r", TYC("RInfo"), ite(cget("RInfo", "textual", V("r")), lst(), lst(p("replace-not-text", V("act"), at(V("r"))))))),
                                          prim("lists.bind", V("nows"), lam("r0", TYC("RInfo"), prim("lists.bind", V("effs"), lam("r1", TYC("RInfo"),
                                                ite(and_(and_(cget("RInfo", "canon", r0), cget("RInfo", "canon", r1)), not_(ccall("exclusive", cget("RInfo", "lits", r0), cget("RInfo", "lits", r1)))),
                                                    lst(p("nowrite-over-effect", V("act"), at(r0), at(r1))),
                                                    ite(or_(not_(cget("RInfo", "canon", r0)), not_(cget("RInfo", "canon", r1))), lst(p("not-canonical", V("act"), at(r0), at(r1))), lst())))))))))))))),
                  "points 3 and 4: no two effect rules give one field two values (a give of a value to a field of the new record too), a take out and a replace of one record cannot both hold, a field is replaced with a text, "
                  "a MUST NOT write rule and an effect rule cannot both hold"))
    # point 5: a read of a record's field is guarded
    out.append(CF("rfsPos", [("ds", TYI("Decls")), ("act", S), ("w", S)], I32,
                  match(ccall("actOf", V("ds"), V("act")), num(0), "d", TYI("ActDecl"),
                        match(prim("lists.find", lam("j", I32, eqs(cat(lit("rfs_"), I.get("ActDecl", "no", V("d")), lit("_"), prim("literals.printInt32", V("j"))), V("w"))),
                                   I.indices(prim("lists.length", I.get("ActDecl", "refuses", V("d"))))), num(0), "j", I32, V("j"))),
                  "the place of a refusal's constant on its action's refuses line (none: 0)"))
    keyatom = lambda rec: lst(lit("E"), rec, ccall("keyOf", V("ds"), V("act"), rec))
    lit_in = lambda field, r, rec, sign: any_of(prim("lists.map", lam("l", TYC("Lit"), and_(icall("eqWords", cget("Lit", "atom", V("l")), keyatom(rec)), sign(cget("Lit", "positive", V("l"))))),
                                                     cget("RInfo", field, r)))
    lit_is = lambda r, rec, sign: lit_in("lits", r, rec, sign)
    own_says = lambda r, rec: lit_is(r, rec, lambda x: x)
    # a refusal for the missing record by the key's own input stands behind the rule: ahead of it on the refuses line where the rule is a refusal
    guard_ahead = lambda r, rec: any_of(prim("lists.map", lam("g", TYC("RInfo"),
        and_(and_(eqs(cget("RInfo", "action", V("g")), V("act")), eqs(cget("RInfo", "kind", V("g")), lit("refuse"))),
             and_(lit_in("guards", V("g"), rec, lambda x: not_(x)),
                  or_(not_(eqs(cget("RInfo", "kind", r), lit("refuse"))),
                      and_(icall("gtZ", ccall("rfsPos", V("ds"), V("act"), cget("RInfo", "rfs", V("g"))), num(0)),
                           icall("gtZ", ccall("rfsPos", V("ds"), V("act"), cget("RInfo", "rfs", r)), ccall("rfsPos", V("ds"), V("act"), cget("RInfo", "rfs", V("g"))))))))), V("infos")))
    # an answer reads the record its own action gives; a give that stands for the record holds on every call (it has no condition of its own: no literal, and a form the check decides)
    uncond = lambda g: and_(icall("eqZ", prim("lists.length", cget("RInfo", "lits", g)), num(0)), cget("RInfo", "canon", g))
    given_here = lambda r, rec: and_(eqs(cget("RInfo", "kind", r), lit("answer")),
                                     any_of(prim("lists.map", lam("g", TYC("RInfo"), and_(and_(and_(eqs(cget("RInfo", "action", V("g")), V("act")), eqs(cget("RInfo", "kind", V("g")), lit("give"))),
                                                                                           eqs(cget("RInfo", "rec", V("g")), rec)), uncond(V("g")))), V("infos"))))
    unguarded = lambda: ite(or_(eqs(ccall("keyOf", V("ds"), V("act"), V("rec")), lit("")),      # no input is spelled as the key: no-key-input says it
                                or_(own_says(V("r"), V("rec")), or_(guard_ahead(V("r"), V("rec")), given_here(V("r"), V("rec"))))), lst(),
                            lst(p("read-unguarded", V("act"), at(V("r")))))
    per_rule = lambda: lam("r", TYC("RInfo"), prim("lists.bind", cget("RInfo", "reads", V("r")), lam("rec", S, unguarded())))
    out.append(CF("readPoints", [("ds", TYI("Decls")), ("act", S), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  prim("lists.bind", prim("lists.filter", lam("r", TYC("RInfo"), eqs(cget("RInfo", "action", V("r")), V("act"))), V("infos")), per_rule()),
                  "point 5: a rule that reads a field of the record the call names stands behind a refusal for the missing record by the key's own input "
                  "(ahead of it on the refuses line, where the rule is a refusal), or says EXISTS of that input itself"))
    # a refuses line that lists invalid-request where an action has an effect rule
    behind_refusal = lambda r: any_of(prim("lists.map", lam("rec", S, and_(not_(eqs(ccall("keyOf", V("ds"), V("act"), V("rec")), lit(""))), guard_ahead(r, V("rec")))), cget("RInfo", "reads", r)))
    names_record = lambda act, infos: prim("lists.filter", lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), act),
                                                                                    or_(or_(or_(eqs(cget("RInfo", "kind", V("r")), lit("replace")), eqs(cget("RInfo", "kind", V("r")), lit("give"))),
                                                                                            eqs(cget("RInfo", "kind", V("r")), lit("takeout"))),
                                                                                        behind_refusal(V("r"))))), infos)
    looked_ref = lambda c_: prim("lists.bind", icall("condParts", c_), lam("q", TT("Prt"), tcases("Prt", V("q"), [
        ("PEx", "x", TT("PExArgs"), lst(icall("refName", tget("PExArgs", "ref", V("x"))))),
        ("PNoEx", "x", TT("PNoExArgs"), lst(icall("refName", tget("PNoExArgs", "ref", V("x")))))], default=lst())))
    # the constants of the inputs an answer rule of the action looks up: EXISTS or no EXISTS for the input
    looked = lambda d_: prim("lists.bind", V("rs"), lam("r", TT("Rule"), tcases("Rule", V("r"), [("PRun", "u", TT("Run"), tcases("Run", V("u"), [
        ("RDo", "x", TT("RDoArgs"), ite(eqs(tget("RDoArgs", "a", V("x")), V("act")),
                                        tcases("Eff", tget("RDoArgs", "eff", V("x")), [("EAnswer", "p", S, tcases("Cnd", tget("RDoArgs", "cnd", V("x")), [("CIf", "c", TT("Cond"), looked_ref(V("c")))], default=lst()))],
                                               default=lst()), lst()))],
        default=lst()))], default=lst())))
    unlooked = lambda d_: any_of(prim("lists.map", lam("j", I32, not_(any_of(prim("lists.map", lam("w", S, eqs(V("w"), cat(lit("inp_"), I.get("ActDecl", "no", d_), lit("_"), prim("literals.printInt32", V("j"))))),
                                                                                  looked(d_))))), I.indices(prim("lists.length", I.get("ActDecl", "ins", d_)))))
    out.append(CF("effectPoints", [("ds", TYI("Decls")), ("act", S), ("rs", L(TT("Rule"))), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  match(ccall("actOf", V("ds"), V("act")), lst(), "d", TYI("ActDecl"),
                        ite(any_of(prim("lists.map", lam("w", S, eqs(V("w"), lit("invalid-request"))), I.get("ActDecl", "refuses", V("d")))), lst(),
                            match(prim("lists.head", names_record(V("act"), V("infos"))),
                                  ite(unlooked(V("d")), lst(p("no-invalid-request", V("act"))), lst()), "r", TYC("RInfo"),
                                  lst(p("no-invalid-request", V("act"), at(V("r"))))))),
                  "point 8: an action with an effect rule, or a rule or an answer arm that reads the record the call names behind a refusal for it, or an input that no answer rule "
                  "looks up, lists invalid-request on its refuses line (Execution Contract Input 3, 8, 10): else a bad input names no record, no refusal is decided and the call is answered"))
    return out


def chk_defs() -> list[dict]:
    """The rules checked against the declarations (the rule's own place, the grammar's PChk): carry, no take, identify."""
    out = []
    ds, act, rs = V("ds"), V("act"), V("rs")
    over = lambda body: prim("lists.bind", prim("lists.zipWith", lam("n", I32, lam("r", TT("Rule"), body)), I.indices(prim("lists.length", rs)), rs), lam("x", L(TYC("Problem")), V("x")))
    out.append(CF("takePoints", [("ds", TYI("Decls")), ("act", S), ("rs", L(TT("Rule")))], L(TYC("Problem")),
                  match(ccall("actOf", ds, act), lst(), "d", TYI("ActDecl"),
                        over(tcases("Rule", V("r"), [("PChk", "c", TT("Chk"), tcases("Chk", V("c"), [("BNoTake", "x", TT("BNoTakeArgs"),
                            ite(and_(eqs(tget("BNoTakeArgs", "a", V("x")), act),
                                     match(ccall("fldWords", ds, tget("BNoTakeArgs", "r", V("x")), tget("BNoTakeArgs", "fld", V("x"))), FALSE, "w", L(S), ccall("spelled", V("d"), V("w")))),
                                lst(crec("Problem", point=lit("take-from-caller"), action=act, at=lst(V("n")))), lst()))], default=lst()))], default=lst()))),
                  "point 9: no input of an action is spelled as a field a rule says the action MUST NOT take from the business caller"))
    # a record an action makes carries every field a rule says EVERY record of it carries, on every call: the key the host allocates; or a field a rule of the action gives
    # wherever the record is made (it has no condition, or each part of it is a part of the condition the record is made under) and whose value cannot be nothing; or, where no rule of the action names the field, the input of its name, which the signature does not mark optional or whose blank a
    # refusal names an answer for. A field given only under a condition of its own is refused and named, whatever the other rules say: the cover by cases is not read for a give
    out.append(CF("blankShut", [("act", S), ("infos", L(TYC("RInfo"))), ("i", S)], B,
                  any_of(prim("lists.bind", prim("lists.filter", lam("q", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("q")), V("act")), eqs(cget("RInfo", "kind", V("q")), lit("refuse")))), V("infos")),
                              lam("q", TYC("RInfo"), prim("lists.map", lam("m", TT("Cmp"), icall("cmpSays", V("m"), V("i"), TRUE)), cget("RInfo", "cmps", V("q")))))),
                  "a refusal of the action names an answer for this input where it is blank"))
    out.append(CF("inputGives", [("d", TYI("ActDecl")), ("act", S), ("infos", L(TYC("RInfo"))), ("w", L(S))], B,
                  match(prim("lists.find", lam("j", I32, match(I.nth(I.get("ActDecl", "ins", V("d")), V("j")), FALSE, "x", L(S), icall("eqWords", V("x"), V("w")))),
                             I.indices(prim("lists.length", I.get("ActDecl", "ins", V("d"))))), FALSE, "j", I32,
                        or_(not_(match(I.nth(I.get("ActDecl", "opts", V("d")), V("j")), FALSE, "o", B, V("o"))),
                            ccall("blankShut", V("act"), V("infos"), cat(lit("inp_"), I.get("ActDecl", "no", V("d")), lit("_"), prim("literals.printInt32", V("j")))))),
                  "an input is spelled with these words, and it is not blank on any call the action admits: the signature does not mark it optional, or a refusal names the blank"))
    out.append(CF("refGiven", [("d", TYI("ActDecl")), ("act", S), ("infos", L(TYC("RInfo"))), ("n", S)], B,
                  any_of(prim("lists.map", lam("j", I32, and_(eqs(cat(lit("inp_"), I.get("ActDecl", "no", V("d")), lit("_"), prim("literals.printInt32", V("j"))), V("n")),
                                                              or_(not_(match(I.nth(I.get("ActDecl", "opts", V("d")), V("j")), FALSE, "o", B, V("o"))), ccall("blankShut", V("act"), V("infos"), V("n"))))),
                               I.indices(prim("lists.length", I.get("ActDecl", "ins", V("d")))))),
                  "the input constant names an input of the action, and it is not blank on any call the action admits: the signature does not mark it optional, or a refusal names the blank"))
    out.append(CF("givesOf", [("act", S), ("infos", L(TYC("RInfo"))), ("r", S), ("f", S)], L(TYC("RInfo")),
                  prim("lists.filter", lam("v", TYC("RInfo"), and_(and_(eqs(cget("RInfo", "action", V("v")), V("act")), eqs(cget("RInfo", "kind", V("v")), lit("giveval"))),
                                                                   and_(eqs(cget("RInfo", "rec", V("v")), V("r")), eqs(cget("RInfo", "fld", V("v")), V("f"))))), V("infos")),
                  "the rules of the action that give this field of the record it makes a value"))
    # the value the rule gives is an input of the action (its source names one, and only a reference does) that no call the action admits leaves blank: text the contract lets pass
    always = lambda v: and_(and_(cget("RInfo", "canon", v), ccall("holdsIn", cget("RInfo", "lits", V("g")), cget("RInfo", "lits", v))),
                            and_(not_(eqs(cget("RInfo", "vname", v), lit(""))), ccall("refGiven", V("d"), V("act"), V("infos"), cget("RInfo", "vname", v))))
    out.append(CF("fieldGiven", [("ds", TYI("Decls")), ("d", TYI("ActDecl")), ("act", S), ("infos", L(TYC("RInfo"))), ("g", TYC("RInfo")), ("f", S)], B,
                  or_(eqs(V("f"), cget("RInfo", "fld", V("g"))),
                      let([("gs", ccall("givesOf", V("act"), V("infos"), cget("RInfo", "rec", V("g")), V("f")))],
                          ite(icall("eqZ", prim("lists.length", V("gs")), num(0)),
                              match(ccall("fldWords", ds, cget("RInfo", "rec", V("g")), V("f")), FALSE, "w", L(S), ccall("inputGives", V("d"), V("act"), V("infos"), V("w"))),
                              any_of(prim("lists.map", lam("v", TYC("RInfo"), always(V("v"))), V("gs")))))),
                  "the record the action makes has this field on every call it admits"))
    broken = lambda g, infos_: any_of(prim("lists.bind", rs, lam("r", TT("Rule"), tcases("Rule", V("r"), [("PChk", "c", TT("Chk"), tcases("Chk", V("c"), [("BCarry", "x", TT("BCarryArgs"),
        ite(eqs(tget("BCarryArgs", "r", V("x")), cget("RInfo", "rec", g)),
            prim("lists.map", lam("e", TT("FaE"), tcases("FaE", V("e"), [("FaOf", "y", TT("FaOfArgs"),
                not_(ccall("fieldGiven", ds, V("d"), act, infos_, g, tget("FaOfArgs", "fld", V("y")))))])),
                     tget("BCarryArgs", "fae", V("x"))), lst()))], default=lst()))], default=lst()))))
    # a replace of a field every record carries leaves the field with nothing where its value can be nothing (an optional input left out or blank, a field the record lacks, the word
    # blank) and no refusal of the action names an answer for that blank input: the field stands in no record then
    fae_has = prim("lists.map", lam("e", TT("FaE"), tcases("FaE", V("e"), [("FaOf", "y", TT("FaOfArgs"), eqs(tget("FaOfArgs", "fld", V("y")), V("f")))])),
                   tget("BCarryArgs", "fae", V("x")))
    carry_rule = tcases("Rule", V("q"), [("PChk", "c", TT("Chk"), tcases("Chk", V("c"), [("BCarry", "x", TT("BCarryArgs"),
                                                                   ite(eqs(tget("BCarryArgs", "r", V("x")), V("r")), fae_has, lst()))], default=lst()))], default=lst())
    out.append(CF("carriedBy", [("rs", L(TT("Rule"))), ("r", S), ("f", S)], B,
                  any_of(prim("lists.bind", V("rs"), lam("q", TT("Rule"), carry_rule))),
                  "a rule says EVERY record of the kind carries the field"))
    out.append(CF("shutOut", [("act", S), ("infos", L(TYC("RInfo"))), ("g", TYC("RInfo"))], B,
                  and_(not_(eqs(cget("RInfo", "vname", V("g")), lit(""))), ccall("blankShut", V("act"), V("infos"), cget("RInfo", "vname", V("g")))),
                  "a refusal of the action names an answer for the blank input the value of the rule is"))
    out.append(CF("replBroken", [("act", S), ("rs", L(TT("Rule"))), ("infos", L(TYC("RInfo"))), ("g", TYC("RInfo"))], B,
                  and_(and_(and_(cget("RInfo", "nothing", V("g")), ccall("carriedBy", V("rs"), cget("RInfo", "rec", V("g")), cget("RInfo", "fld", V("g")))), not_(ccall("shutOut", V("act"), V("infos"), V("g")))),
                       not_(and_(not_(eqs(cget("RInfo", "vname", V("g")), lit(""))), eqs(cget("RInfo", "guard", V("g")), cget("RInfo", "vname", V("g")))))),
                  "a replace takes away a field every record carries: its value can be nothing, no refusal of the action shuts that out and the rule's own condition does not"))
    out.append(CF("carryPoints", [("ds", TYI("Decls")), ("act", S), ("rs", L(TT("Rule"))), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  match(ccall("actOf", ds, act), lst(), "d", TYI("ActDecl"),
                        concat2(prim("lists.bind", prim("lists.filter", lam("g", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("g")), act), eqs(cget("RInfo", "kind", V("g")), lit("give")))), V("infos")),
                                     lam("g", TYC("RInfo"), ite(broken(V("g"), V("infos")), lst(crec("Problem", point=lit("carry-broken"), action=act, at=lst(cget("RInfo", "at", V("g"))))), lst()))),
                                prim("lists.bind", prim("lists.filter", lam("g", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("g")), act), eqs(cget("RInfo", "kind", V("g")), lit("replace")))), V("infos")),
                                     lam("g", TYC("RInfo"), ite(ccall("replBroken", act, rs, V("infos"), V("g")),
                                                                lst(crec("Problem", point=lit("carry-broken"), action=act, at=lst(cget("RInfo", "at", V("g"))))), lst()))))),
                  "point 10: an action gives a record every field a rule says every record carries, as the key the host allocates or as an input, and no replace takes one away"))
    idents = prim("lists.bind", prim("lists.zipWith", lam("n", I32, lam("r", TT("Rule"), tcases("Rule", V("r"), [("PChk", "c", TT("Chk"), tcases("Chk", V("c"), [("BIdentify", "x", TT("BIdentifyArgs"),
        lst(crec("Ident", at=V("n"), rec=tget("BIdentifyArgs", "r", V("x")), fld=tget("BIdentifyArgs", "fld", V("x")))))], default=lst()))], default=lst()))),
                                     I.indices(prim("lists.length", rs)), rs), lam("x", L(TYC("Ident")), V("x")))
    # A <record> MAY carry a <field> lays no duty on a call (it is true of every outcome), and EVERY <record> MUST carry it says the opposite: a place of each
    by_rules = lambda pick: prim("lists.bind", prim("lists.zipWith", lam("n", I32, lam("r", TT("Rule"), tcases("Rule", V("r"), [("PChk", "c", TT("Chk"), pick(V("c")))], default=lst()))),
                                                  I.indices(prim("lists.length", rs)), rs), lam("x", L(TYC("Ident")), V("x")))
    mays = by_rules(lambda c: tcases("Chk", c, [("BMayCarry", "x", TT("BMayCarryArgs"),
        lst(crec("Ident", at=V("n"), rec=tget("BMayCarryArgs", "r", V("x")), fld=tget("BMayCarryArgs", "fld", V("x")))))], default=lst()))
    musts = by_rules(lambda c: tcases("Chk", c, [("BCarry", "z", TT("BCarryArgs"),
        prim("lists.bind", tget("BCarryArgs", "fae", V("z")), lam("e", TT("FaE"), tcases("FaE", V("e"), [("FaOf", "q", TT("FaOfArgs"),
            lst(crec("Ident", at=V("n"), rec=tget("BCarryArgs", "r", V("z")), fld=tget("FaOfArgs", "fld", V("q")))))]))))], default=lst()))
    out.append(CF("specPoints", [("rs", L(TT("Rule")))], L(TYC("Problem")),
                  let([("ids", idents)],
                      concat2(prim("lists.bind", V("ids"), lam("x0", TYC("Ident"), prim("lists.bind", V("ids"), lam("x1", TYC("Ident"),
                          ite(and_(ltZ(cget("Ident", "at", V("x0")), cget("Ident", "at", V("x1"))),
                                   and_(eqs(cget("Ident", "rec", V("x0")), cget("Ident", "rec", V("x1"))), not_(eqs(cget("Ident", "fld", V("x0")), cget("Ident", "fld", V("x1")))))),
                              lst(crec("Problem", point=lit("identify-twice"), action=lit(""), at=lst(cget("Ident", "at", V("x0")), cget("Ident", "at", V("x1"))))), lst()))))),
                              prim("lists.bind", mays, lam("m", TYC("Ident"), prim("lists.bind", musts, lam("k", TYC("Ident"),
                                  ite(and_(eqs(cget("Ident", "rec", V("m")), cget("Ident", "rec", V("k"))), eqs(cget("Ident", "fld", V("m")), cget("Ident", "fld", V("k")))),
                                      lst(crec("Problem", point=lit("carry-both-ways"), action=lit(""), at=lst(cget("Ident", "at", V("m")), cget("Ident", "at", V("k"))))), lst()))))))),
                  "points 11 and 11a: no two rules identify one record by two fields; no field is said both to be one a record MAY carry and one EVERY record MUST carry"))
    # the key: not replaced, not given by the host except as the key, not named by a call that gives a record of its kind
    mine = lambda kind: prim("lists.filter", lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), act), eqs(cget("RInfo", "kind", V("r")), lit(kind)))), V("infos"))
    pr = lambda point, r: crec("Problem", point=lit(point), action=act, at=lst(cget("RInfo", "at", r)))
    names_given = lambda g: prim("lists.bind", prim("lists.filter", lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), act),
                                                    or_(or_(eqs(cget("RInfo", "kind", V("r")), lit("refuse")), eqs(cget("RInfo", "kind", V("r")), lit("replace"))),
                                                        or_(eqs(cget("RInfo", "kind", V("r")), lit("takeout")), eqs(cget("RInfo", "kind", V("r")), lit("giveval")))))), V("infos")),
                                 lam("r", TYC("RInfo"), ite(any_of(prim("lists.map", lam("x", S, eqs(V("x"), cget("RInfo", "rec", g))), cget("RInfo", "addr", V("r")))),
                                                            lst(pr("give-and-name", V("r"))), lst())))
    out.append(CF("identityPoints", [("ds", TYI("Decls")), ("act", S), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  concat2(prim("lists.bind", concat2(mine("replace"), mine("giveval")), lam("r", TYC("RInfo"),
                                match(ccall("keyFld", V("ds"), cget("RInfo", "rec", V("r"))), lst(), "k", S,
                                      ite(eqs(V("k"), cget("RInfo", "fld", V("r"))), lst(pr("replace-key", V("r"))), lst())))),
                          concat2(prim("lists.bind", mine("give"), lam("g", TYC("RInfo"),
                                      match(ccall("keyFld", V("ds"), cget("RInfo", "rec", V("g"))), lst(pr("host-gives-nonkey", V("g"))), "k", S,
                                            ite(eqs(V("k"), cget("RInfo", "fld", V("g"))), lst(), lst(pr("host-gives-nonkey", V("g"))))))),
                                  prim("lists.bind", mine("give"), lam("g", TYC("RInfo"), names_given(V("g")))))),
                  "points 13 to 15: the field a record is identified by is never replaced or given a value; the host gives a record's key and no other field; "
                  "one action does not give a record and name another of its kind"))
    # an answer reads only fields a rule says every record carries
    idf = lambda r_, f_: crec("Ident", at=num(0), rec=r_, fld=f_)
    arm_flds = lambda m: tcases("Arm", m, [("ArmMem", "w", S, lst()),
                                           ("ArmFld", "x", TT("ArmFldArgs"), lst(idf(tget("ArmFldArgs", "r", V("x")), tget("ArmFldArgs", "fld", V("x"))))),
                                           ("ArmCall", "x", TT("ArmCallArgs"),
                                            prim("lists.map", lam("e", TT("FlE"), tcases("FlE", V("e"), [("FlOf", "y", TT("FlOfArgs"), idf(tget("ArmCallArgs", "r", V("x")), tget("FlOfArgs", "fld", V("y"))))])),
                                                 tget("ArmCallArgs", "fle", V("x"))))] + I.new_arm_cases(lst()))
    fae_has = lambda y, x: any_of(prim("lists.map", lam("e", TT("FaE"), tcases("FaE", V("e"), [
        ("FaOf", "z", TT("FaOfArgs"), eqs(tget("FaOfArgs", "fld", V("z")), cget("Ident", "fld", x)))])), tget("BCarryArgs", "fae", y)))
    carry_says = lambda y, x: and_(eqs(tget("BCarryArgs", "r", y), cget("Ident", "rec", x)), fae_has(y, x))
    chk_says = lambda c, x: tcases("Chk", c, [("BCarry", "y", TT("BCarryArgs"), carry_says(V("y"), x))], default=FALSE)
    carried = lambda x: any_of(prim("lists.map", lam("r", TT("Rule"), tcases("Rule", V("r"), [("PChk", "c", TT("Chk"), chk_says(V("c"), x))], default=FALSE)), V("rs")))
    uncarried = lambda d, n, a_, pay: ite(eqs(a_, act),
        match(I.named(cat(lit("pay_"), I.get("ActDecl", "no", d), lit("_")), I.get("ActDecl", "arms", d), pay, TT("Arm")), lst(), "m", TT("Arm"),
              prim("lists.bind", arm_flds(V("m")), lam("x", TYC("Ident"),
                   ite(carried(V("x")), lst(), lst(crec("Problem", point=lit("read-uncarried"), action=act, at=lst(n))))))), lst())
    out.append(CF("uncarriedPoints", [("ds", TYI("Decls")), ("act", S), ("rs", L(TT("Rule")))], L(TYC("Problem")),
                  match(ccall("actOf", ds, act), lst(), "d", TYI("ActDecl"),
                        over(tcases("Rule", V("r"), [("PRun", "u", TT("Run"), tcases("Run", V("u"), [
                            ("RDo", "x", TT("RDoArgs"), tcases("Eff", tget("RDoArgs", "eff", V("x")), [("EAnswer", "p", S, uncarried(V("d"), V("n"), tget("RDoArgs", "a", V("x")), V("p")))], default=lst()))],
                                                                          default=lst()))], default=lst()))),
                  "point 16: an answer arm reads only fields a rule says EVERY record of its kind carries"))
    # a page of more than one bound: each input of an action has a rule that names an answer over its cap
    d = lambda: V("d")
    inp_c = lambda: cat(lit("inp_"), I.get("ActDecl", "no", d()), lit("_"), prim("literals.printInt32", V("j")))
    refuse_infos = prim("lists.filter", lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), act), eqs(cget("RInfo", "kind", V("r")), lit("refuse")))), V("infos"))
    # a rule that says a string input of a named list EXCEEDS a bound names an answer for each input the list covers (String 9)
    covers = lambda y, d_, j_: match(prim("lists.find", lam("e", TYI("ListDecl"), eqs(I.get("ListDecl", "name", V("e")), tget("UAnyArgs", "nmv", y))), I.get("Decls", "lists", ds)), FALSE, "e", TYI("ListDecl"),
        any_of(prim("lists.map", lam("i", TT("Ite"), tcases("Ite", V("i"), [
            ("ItFld", "f", TT("ItFldArgs"), match(ccall("fldWords", ds, tget("ItFldArgs", "r", V("f")), tget("ItFldArgs", "fld", V("f"))), FALSE, "w", L(S),
                                                  match(I.nth(I.get("ActDecl", "ins", d_), j_), FALSE, "y2", L(S), icall("eqWords", V("w"), V("y2"))))),
            ("ItPrm", "f", TT("ItPrmArgs"), eqs(tget("ItPrmArgs", "prm", V("f")), cat(lit("prm_"), I.get("ActDecl", "no", d_), lit("_"), prim("literals.printInt32", j_))))], default=FALSE)),
                    I.get("ListDecl", "items", V("e")))))
    out.append(CF("anySays", [("ds", TYI("Decls")), ("d", TYI("ActDecl")), ("j", I32), ("m", TT("Cmp"))], B,
                  tcases("Cmp", V("m"), [("CLat", "u", TT("UCmp"), tcases("UCmp", V("u"), [("UAny", "y", TT("UAnyArgs"),
                       tcases("Op", tget("UAnyArgs", "op", V("y")), [("OExc", "w", UNIT, covers(V("y"), V("d"), V("j")))], default=FALSE))], default=FALSE))], default=FALSE),
                  "a comparison says that a string input of a named list, the j-th input of the action among them, EXCEEDS a bound"))
    says_over = lambda: prim("lists.bind", refuse_infos, lam("r", TYC("RInfo"),
                                                           prim("lists.map", lam("m", TT("Cmp"), or_(icall("cmpSays", V("m"), inp_c(), FALSE), ccall("anySays", ds, d(), V("j"), V("m")))), cget("RInfo", "cmps", V("r")))))
    unnamed = any_of(prim("lists.map", lam("j", I32, not_(any_of(says_over()))), I.indices(prim("lists.length", I.get("ActDecl", "ins", d())))))
    out.append(CF("boundPoints", [("ds", TYI("Decls")), ("act", S), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  match(ccall("actOf", ds, act), lst(), "d", TYI("ActDecl"),
                        ite(and_(icall("gtZ", prim("lists.length", I.get("Decls", "bounds", ds)), num(1)), unnamed),
                            lst(crec("Problem", point=lit("bound-unnamed"), action=act, at=lst())), lst())),
                  "point 12: where the page declares more than one bound, a rule of the action names an answer for each input over its cap"))
    # an input an action takes is recorded as the field it is spelled as (Input 4): a replacing action writes every field of the record an input is spelled as
    reps = lambda: prim("lists.filter", lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), act), eqs(cget("RInfo", "kind", V("r")), lit("replace")))), V("infos"))
    out.append(CF("unrecordedPoints", [("ds", TYI("Decls")), ("act", S), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  match(ccall("actOf", ds, act), lst(), "d", TYI("ActDecl"),
                        prim("lists.bind", reps(), lam("r", TYC("RInfo"),
                             ite(any_of(prim("lists.map", lam("r2", TYC("RInfo"), and_(eqs(cget("RInfo", "rec", V("r2")), cget("RInfo", "rec", V("r"))),
                                                                                        ltZ(cget("RInfo", "at", V("r2")), cget("RInfo", "at", V("r"))))), reps())), lst(),
                                 match(prim("lists.find", lam("e", TYI("RecDecl"), eqs(I.get("RecDecl", "name", V("e")), cget("RInfo", "rec", V("r")))), I.get("Decls", "recs", ds)), lst(), "e", TYI("RecDecl"),
                                       prim("lists.bind", I.get("RecDecl", "fields", V("e")), lam("g", TYI("FldDecl"),
                                            ite(and_(and_(not_(eqs(I.get("FldDecl", "name", V("g")), match(ccall("keyFld", ds, cget("RInfo", "rec", V("r"))), lit(""), "k", S, V("k")))),
                                                          ccall("spelled", V("d"), I.get("FldDecl", "words", V("g")))),
                                                      not_(any_of(prim("lists.map", lam("r3", TYC("RInfo"), and_(eqs(cget("RInfo", "rec", V("r3")), cget("RInfo", "rec", V("r"))),
                                                                                                                  eqs(cget("RInfo", "fld", V("r3")), I.get("FldDecl", "name", V("g"))))), reps())))),
                                                lst(crec("Problem", point=lit("input-unrecorded"), action=act, at=lst(cget("RInfo", "at", V("r"))))), lst())))))))),
                  "point 17: an input spelled as a field of a record the action replaces, the key apart, is written by a replace rule of the action (Input 4)"))
    # an answer reads the records as the call leaves them: a record the action takes out is not left (the execution pipeline, Step 4)
    takes = lambda: prim("lists.filter", lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), act), eqs(cget("RInfo", "kind", V("r")), lit("takeout")))), V("infos"))
    taken = lambda n, a_, pay: ite(eqs(a_, act),
        prim("lists.bind", ccall("armReads", ds, act, pay), lam("rec", S,
             ite(any_of(prim("lists.map", lam("t", TYC("RInfo"), eqs(cget("RInfo", "rec", V("t")), V("rec"))), takes())),
                 lst(crec("Problem", point=lit("answer-of-taken-out"), action=act, at=lst(n))), lst()))), lst())
    out.append(CF("takenOutPoints", [("ds", TYI("Decls")), ("act", S), ("rs", L(TT("Rule"))), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  over(tcases("Rule", V("r"), [("PRun", "u", TT("Run"), tcases("Run", V("u"), [
                      ("RDo", "x", TT("RDoArgs"), tcases("Eff", tget("RDoArgs", "eff", V("x")), [("EAnswer", "p", S, taken(V("n"), tget("RDoArgs", "a", V("x")), V("p")))], default=lst()))],
                                                                    default=lst()))], default=lst())),
                  "point 18: an answer arm of an action reads no field of a record the action takes out"))
    # an answer rule's arm is the action's, and its member is declared: the answer can be read (unit `spec-first: every call of a spec the check passes is refused or answered`)
    decl_mem = lambda m_: any_of(prim("lists.map", lam("d", TYI("MemDecl"), eqs(I.get("MemDecl", "name", V("d")), m_)), I.get("Decls", "mems", ds)))
    armchk = lambda d_, n, a_, pay: ite(eqs(a_, act),
        match(I.named(cat(lit("pay_"), I.get("ActDecl", "no", d_), lit("_")), I.get("ActDecl", "arms", d_), pay, TT("Arm")),
              lst(crec("Problem", point=lit("arm-missing"), action=act, at=lst(n))), "m", TT("Arm"),
              tcases("Arm", V("m"), [
                  ("ArmMem", "w", S, ite(decl_mem(V("w")), lst(), lst(crec("Problem", point=lit("member-undeclared"), action=act, at=lst(n))))),
                  ("ArmFld", "x", TT("ArmFldArgs"), lst()),
                  ("ArmCall", "x", TT("ArmCallArgs"), ite(decl_mem(tget("ArmCallArgs", "mem", V("x"))), lst(), lst(crec("Problem", point=lit("member-undeclared"), action=act, at=lst(n)))))]
                  + I.new_arm_cases(lst()))),
        lst())
    out.append(CF("armPoints", [("ds", TYI("Decls")), ("act", S), ("rs", L(TT("Rule")))], L(TYC("Problem")),
                  match(ccall("actOf", ds, act), lst(), "d", TYI("ActDecl"),
                        over(tcases("Rule", V("r"), [("PRun", "u", TT("Run"), tcases("Run", V("u"), [
                            ("RDo", "x", TT("RDoArgs"), tcases("Eff", tget("RDoArgs", "eff", V("x")), [("EAnswer", "p", S, armchk(V("d"), V("n"), tget("RDoArgs", "a", V("x")), V("p")))], default=lst()))],
                                                                          default=lst()))], default=lst()))),
                  "points 27 and 28: an answer rule names an arm of its action, and an answer arm names a member a Kind: Member entry declares"))
    # an answers line has a form the interpreter runs: a member, a field, a member and fields (the others are read by the grammar and run by nothing yet)
    out.append(CF("formPoints", [("a", TYI("ActDecl"))], L(TYC("Problem")),
                  prim("lists.bind", I.get("ActDecl", "arms", V("a")), lam("m", TT("Arm"),
                       tcases("Arm", V("m"), [("ArmMem", "w", S, lst()), ("ArmFld", "x", TT("ArmFldArgs"), lst()), ("ArmCall", "x", TT("ArmCallArgs"), lst())]
                              + I.new_arm_cases(lst(crec("Problem", point=lit("form-without-a-meaning"), action=I.get("ActDecl", "name", V("a")), at=lst())))))),
                  "point 30: every arm of an answers line is a form some run gives a meaning"))
    # a rule of one call that has an operator, a comparison or a value no run gives a meaning yet (interpreter.py NEW_OPS, NEW_CMPS, NEW_VALS): the grammar reads it, the
    # call has no meaning, and the check refuses it where the rule would be trusted (unit `spec-first: every rule of Credential and Task has one tree, or is named`)
    val_new = lambda v_: tcases("Val", v_, [I.lat_val_case(FALSE, lambda m: FALSE, TRUE)], default=FALSE)
    cmp_new = lambda m_: tcases("Cmp", m_, [("CmpOf", "x", TT("CmpOfArgs"), or_(or_(val_new(tget("CmpOfArgs", "val", V("x"))), val_new(tget("CmpOfArgs", "val2", V("x")))),
                                                                              tcases("Op", tget("CmpOfArgs", "op", V("x")), I.new_op_cases(TRUE), default=FALSE)))]
                                + [("CLat", "y", TT("UCmp"), tcases("UCmp", V("y"), [("UAny", "a", TT("UAnyArgs"), or_(
                                    not_(tcases("Op", tget("UAnyArgs", "op", V("a")), [("OExc", "u", UNIT, TRUE), ("ONexc", "u", UNIT, TRUE)], default=FALSE)),
                                    not_(any_of(prim("lists.map", lam("e", TYI("ListDecl"), eqs(I.get("ListDecl", "name", V("e")), tget("UAnyArgs", "nmv", V("a")))), I.get("Decls", "lists", V("ds")))))))],
                                    default=TRUE))])
    unread_name = lambda n_: not_(any_of(prim("lists.map", lam("k", S, eqs(V("k"), n_)), I.get("Decls", "oks", V("ds")))))
    unread_of = lambda n_, r_: or_(unread_name(n_), not_(icall("nameOf", I.get("Decls", "nrecs", V("ds")), n_, r_)))      # said of a record that is not the one its line defines it of
    part_new = lambda q_: tcases("Prt", q_, [("PCmp", "m", TT("Cmp"), cmp_new(V("m"))),
                                             ("PU", "u", TT("UPrt"), tcases("UPrt", V("u"), [("UIs", "x", TT("UIsArgs"), unread_of(tget("UIsArgs", "nmv", V("x")), tget("UIsArgs", "r", V("x")))),
                                                                                           ("UIsNot", "x", TT("UIsNotArgs"), unread_of(tget("UIsNotArgs", "nmv", V("x")), tget("UIsNotArgs", "r", V("x")))),
                                                                                           ("UFound", "x", TT("UFoundArgs"), or_(or_(tcases("Qn", tget("UFoundArgs", "qn", V("x")), [("QnAnother", "w", UNIT, TRUE)], default=FALSE),
                                                                                                                                      unread_name(tget("UFoundArgs", "nmv", V("x")))),
                                                                                                                                  match(prim("lists.find", lam("nr", I.TY("NameRec"), eqs(I.get("NameRec", "name", V("nr")), tget("UFoundArgs", "nmv", V("x")))),
                                                                                                                                              I.get("Decls", "nrecs", V("ds"))), TRUE, "nr", I.TY("NameRec"),
                                                                                                                                        not_(eqs(icall("refName", tget("UFoundArgs", "ref", V("x"))), ccall("keyOf", V("ds"), act, I.get("NameRec", "rec", V("nr"))))))))],
                                                                                           default=TRUE))], default=FALSE)
    cond_new = lambda c_: any_of(prim("lists.map", lam("q", TT("Prt"), part_new(V("q"))), icall("condParts", c_)))
    # a verb sets a field in the one sense GRACE-lang's Term effect verbs gives it: replace sets a field that holds a value to another value, so it is of a record that stands and
    # not of one the action makes; give sets a field from an input or the host, so it is not of a field every record of its kind carries, unless the action makes the record
    sets = lambda f_: prim("lists.map", lam("r2", TT("Rule"), tcases("Rule", V("r2"), [("PRun", "u", TT("Run"), tcases("Run", V("u"), [("RDo", "x", TT("RDoArgs"),
        ite(eqs(tget("RDoArgs", "a", V("x")), act),
            tcases("Eff", tget("RDoArgs", "eff", V("x")), [("ESet", "y", TT("ESetArgs"), f_(V("y")))], default=FALSE), FALSE))], default=FALSE))], default=FALSE)), rs)
    gives = lambda y, q: tcases("Verb", tget("ESetArgs", "verb", y), [("VGive", "w", UNIT, q), ("VReplace", "w", UNIT, FALSE)])
    makes = lambda r_: any_of(sets(lambda y2: gives(y2, and_(eqs(tget("ESetArgs", "r", y2), r_),
                                                              match(ccall("keyFld", ds, r_), FALSE, "k", S, eqs(tget("ESetArgs", "fld", y2), V("k")))))))
    held = lambda r_, f_: any_of(prim("lists.map", lam("r3", TT("Rule"), tcases("Rule", V("r3"), [("PChk", "c", TT("Chk"), tcases("Chk", V("c"), [("BCarry", "z", TT("BCarryArgs"),
        ite(eqs(tget("BCarryArgs", "r", V("z")), r_),
            any_of(prim("lists.map", lam("e", TT("FaE"), tcases("FaE", V("e"), [("FaOf", "q", TT("FaOfArgs"), eqs(tget("FaOfArgs", "fld", V("q")), f_))])), tget("BCarryArgs", "fae", V("z")))),
            FALSE))], default=FALSE))], default=FALSE)), rs))
    out.append(CF("newFormPoints", [("ds", TYI("Decls")), ("act", S), ("rs", L(TT("Rule")))], L(TYC("Problem")),
                  over(tcases("Rule", V("r"), [("PChk", "c", TT("Chk"), lst()),      # a check (a MAY carry among them) lays no duty on a call: a MAY carry is true of every outcome (`carry-both-ways` says it beside a MUST)
                      # the fifth kind: a rule of one call no run gives a meaning yet, said of an action
                      ("PLat", "l", TT("PLatArgs"), ite(eqs(tget("PLatArgs", "a", V("l")), act),
                                                        lst(crec("Problem", point=lit("form-without-a-meaning"), action=act, at=lst(V("n")))), lst())),
                      ("PRun", "u", TT("Run"), tcases("Run", V("u"), [("RDo", "x", TT("RDoArgs"),
                      ite(and_(eqs(tget("RDoArgs", "a", V("x")), act),
                               or_(tcases("Cnd", tget("RDoArgs", "cnd", V("x")), [("CIf", "c", TT("Cond"), cond_new(V("c")))], default=FALSE),
                                   tcases("Eff", tget("RDoArgs", "eff", V("x")), [("ESet", "y", TT("ESetArgs"),
                                       tcases("Verb", tget("ESetArgs", "verb", V("y")), [
                                           # a give of a value in an action that makes no such record, and a replace with what the host allocates: no run gives either a meaning (a give of a value where the action makes the record is a set of the new record)
                                           ("VGive", "w", UNIT, tcases("Src", tget("ESetArgs", "src", V("y")), [("SVal", "v", TT("Val"), not_(makes(tget("ESetArgs", "r", V("y")))))], default=FALSE)),
                                           ("VReplace", "w", UNIT, tcases("Src", tget("ESetArgs", "src", V("y")), [("SHost", "h", UNIT, TRUE), ("SVal", "v", TT("Val"), val_new(V("v")))], default=FALSE))]))],
                                       default=FALSE))),
                          lst(crec("Problem", point=lit("form-without-a-meaning"), action=act, at=lst(V("n")))),
                          lst()))]))], default=lst())),
                  "point 32: a rule of one call says no operator, comparison or value some run gives no meaning yet, and none gives a value in an action that makes no such record or replaces by what the host allocates, and none is a rule of the fifth kind (PLat)"))
    # a rule of one call is an action, a condition or none, and one effect (rule-forms.md, *The two compared, and settled*, 2): a refusal needs a condition
    out.append(CF("refusalCondPoints", [("ds", TYI("Decls")), ("act", S), ("rs", L(TT("Rule")))], L(TYC("Problem")),
                  over(tcases("Rule", V("r"), [("PRun", "u", TT("Run"), tcases("Run", V("u"), [("RDo", "x", TT("RDoArgs"),
                      ite(and_(eqs(tget("RDoArgs", "a", V("x")), act),
                               tcases("Eff", tget("RDoArgs", "eff", V("x")), [("ERefuse", "w", S, TRUE)], default=FALSE)),
                          tcases("Cnd", tget("RDoArgs", "cnd", V("x")), [("CNone", "w", UNIT, lst(crec("Problem", point=lit("refusal-no-condition"), action=act, at=lst(V("n")))))], default=lst()),
                          lst()))]))], default=lst())),
                  "point 29: a rule that refuses has a condition: a refusal that holds of every call gives the call no other outcome"))
    out.append(CF("verbPoints", [("ds", TYI("Decls")), ("act", S), ("rs", L(TT("Rule")))], L(TYC("Problem")),
                  over(tcases("Rule", V("r"), [("PRun", "u", TT("Run"), tcases("Run", V("u"), [("RDo", "x", TT("RDoArgs"),
                      ite(eqs(tget("RDoArgs", "a", V("x")), act),
                          tcases("Eff", tget("RDoArgs", "eff", V("x")), [("ESet", "y", TT("ESetArgs"),
                              tcases("Verb", tget("ESetArgs", "verb", V("y")), [
                                  ("VReplace", "w", UNIT, ite(makes(tget("ESetArgs", "r", V("y"))),
                                                              lst(crec("Problem", point=lit("replace-new-record"), action=act, at=lst(V("n")))), lst())),
                                  ("VGive", "w", UNIT, ite(and_(not_(makes(tget("ESetArgs", "r", V("y")))), held(tget("ESetArgs", "r", V("y")), tget("ESetArgs", "fld", V("y")))),
                                                           lst(crec("Problem", point=lit("give-held-field"), action=act, at=lst(V("n")))), lst()))]))], default=lst()),
                          lst()))]))], default=lst())),
                  "points 30 and 31: a replace is of a record the action does not give, and a give of a field every record carries is of a record the action makes"))
    # a refusal rule that names an answer for an input over a bound names a bound the page declares
    refuse_of = lambda act_, infos_: prim("lists.filter", lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), act_), eqs(cget("RInfo", "kind", V("r")), lit("refuse")))), infos_)
    declared_bound = lambda w_: any_of(prim("lists.map", lam("b", S, eqs(V("b"), w_)), I.get("Decls", "bounds", ds)))
    out.append(CF("boundNamePoints", [("ds", TYI("Decls")), ("act", S), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  prim("lists.bind", refuse_of(act, V("infos")), lam("r", TYC("RInfo"),
                       prim("lists.bind", cget("RInfo", "cmps", V("r")), lam("m", TT("Cmp"), tcases("Cmp", V("m"), [("CmpOf", "x", TT("CmpOfArgs"),
                           tcases("Val", tget("CmpOfArgs", "val2", V("x")), [
                               ("VBound", "w", S, ite(declared_bound(V("w")), lst(), lst(crec("Problem", point=lit("bound-undeclared"), action=act, at=lst(cget("RInfo", "at", V("r")))))))],
                                  default=lst()))] + I.new_cmp_cases(lst())))))),
                  "point 29: a refusal rule that names an answer for an input over a bound names a bound the page declares"))
    return out


def definition_defs() -> list[dict]:
    """Point 33 (unit `spec-first: [Revoke] of Credential has its meaning, and both theorems are said of it`, step 5): a name a line defines leans on a line above its own. The
    names are worked out in one pass down the page's lines, each from its own parts and the names above it, so a name that leans on itself, straight or by another name, on a
    name a line below its own defines, or on a name no line defines, is read by no one (Decls.oks holds the names that are read). The one point says it of the name, and a rule
    whose condition leans on a name that is not read is refused for the action (form-without-a-meaning, newFormPoints)."""
    out = []
    add = lam("acc", L(S), lam("n", S, ite(any_of(prim("lists.map", lam("x", S, eqs(V("x"), V("n"))), V("acc"))), V("acc"), concat2(V("acc"), lst(V("n"))))))
    out.append(CF("distinctNames", [("ns", L(S))], L(S), prim("lists.foldl", add, lst(), V("ns")), "a list of names without its repeats, in the order of first saying"))
    out.append(CF("definedNames", [("ls", L(TT("Line")))], L(S),
                  prim("lists.map", lam("nd", TYI("NameDef"), I.get("NameDef", "name", V("nd"))), icall("definedLines", V("ls"))),
                  "the names the lines of a spec define, each as its line says it"))
    out.append(CF("definitionPoints", [("sp", TYI("Spec"))], L(TYC("Problem")),
                  let([("ds", icall("declsOf", V("sp")))],
                      prim("lists.bind", ccall("distinctNames", ccall("definedNames", I.get("Spec", "lines", V("sp")))), lam("n", S,
                          ite(any_of(prim("lists.map", lam("m", S, eqs(V("m"), V("n"))), I.get("Decls", "oks", V("ds")))), lst(),
                              lst(crec("Problem", point=lit("definition-order"), action=V("n"), at=lst())))))),
                  "point 33: a name a line defines leans on names a line above its own defines, and those are read"))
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
                           ite(or_(ccall("hasKeyInput", V("ds"), act, V("rec")),
                                   any_of(prim("lists.map", lam("g", TYC("RInfo"), and_(and_(and_(eqs(cget("RInfo", "action", V("g")), I.get("ActDecl", "name", act)), eqs(cget("RInfo", "kind", V("g")), lit("give"))),
                                                                                         eqs(cget("RInfo", "rec", V("g")), V("rec"))),
                                                                                         and_(icall("eqZ", prim("lists.length", cget("RInfo", "lits", V("g"))), num(0)), cget("RInfo", "canon", V("g"))))), V("infos")))), lst(),
                               lst(crec("Problem", point=lit("no-key-input"), action=I.get("ActDecl", "name", act), at=lst(cget("RInfo", "at", V("r")))))))))),
                  "point 7: a rule that addresses a record the action does not give names it by an input spelled as the record's key"))
    contract = lambda w: prim("logic.or", eqs(w, lit("invalid-request")), eqs(w, lit("storage-failure")))
    out.append(CF("refusalPoints", [("a", TYI("ActDecl")), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  prim("lists.bind", prim("lists.zipWith", lam("j", I32, lam("w", S, crec("Lit", atom=lst(cat(lit("rfs_"), I.get("ActDecl", "no", act), lit("_"), prim("literals.printInt32", V("j")))), positive=not_(contract(V("w")))))),
                                          I.indices(prim("lists.length", I.get("ActDecl", "refuses", act))), I.get("ActDecl", "refuses", act)),
                       lam("l", TYC("Lit"), ite(and_(cget("Lit", "positive", V("l")),
                                                     icall("eqZ", prim("lists.length", prim("lists.filter", lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), I.get("ActDecl", "name", act)),
                                                                                                                                       icall("eqWords", lst(cget("RInfo", "rfs", V("r"))), cget("Lit", "atom", V("l"))))), V("infos"))), num(0))),
                                                lst(crec("Problem", point=lit("refusal-no-rule"), action=I.get("ActDecl", "name", act), at=lst())), lst()))),
                  "point 6: every refusal on a refuses line is a rule's or the contract's"))
    # a refusal rule names a place of its action's refuses line: the n-th refusal of the line of the action numbered k is `rfs_k_n`
    nm = I.get("ActDecl", "name", act)
    out.append(CF("offLinePoints", [("a", TYI("ActDecl")), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  prim("lists.bind", prim("lists.filter", lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), nm), eqs(cget("RInfo", "kind", V("r")), lit("refuse")))), V("infos")),
                       lam("r", TYC("RInfo"),
                           ite(any_of(prim("lists.map", lam("j", I32, eqs(cget("RInfo", "rfs", V("r")), cat(lit("rfs_"), I.get("ActDecl", "no", act), lit("_"), prim("literals.printInt32", V("j"))))),
                                           I.indices(prim("lists.length", I.get("ActDecl", "refuses", act))))), lst(),
                               lst(crec("Problem", point=lit("refusal-off-line"), action=nm, at=lst(cget("RInfo", "at", V("r")))))))),
                  "point 25: every refusal rule gives a refusal that stands on its action's refuses line"))
    out.append(CF("undeclaredPoints", [("ds", TYI("Decls")), ("a", TYI("ActDecl")), ("infos", L(TYC("RInfo")))], L(TYC("Problem")),
                  prim("lists.bind", prim("lists.filter", lam("r", TYC("RInfo"), and_(eqs(cget("RInfo", "action", V("r")), nm), eqs(cget("RInfo", "kind", V("r")), lit("give")))), V("infos")),
                       lam("r", TYC("RInfo"),
                           ite(any_of(prim("lists.map", lam("d", TYI("RecDecl"), eqs(I.get("RecDecl", "name", V("d")), cget("RInfo", "rec", V("r")))), I.get("Decls", "recs", V("ds")))), lst(),
                               lst(crec("Problem", point=lit("record-undeclared"), action=nm, at=lst(cget("RInfo", "at", V("r")))))))),
                  "point 26: an action gives only a record a Term records line declares"))
    cs = [ccall("answerPoints", nm, V("infos")), ccall("writePoints", nm, V("infos")), ccall("readPoints", V("ds"), nm, V("infos")),
          ccall("refusalPoints", act, V("infos")), ccall("keyPoints", V("ds"), act, V("infos")), ccall("effectPoints", V("ds"), nm, V("rs"), V("infos")),
          ccall("takePoints", V("ds"), nm, V("rs")), ccall("carryPoints", V("ds"), nm, V("rs"), V("infos")), ccall("boundPoints", V("ds"), nm, V("infos")),
          ccall("identityPoints", V("ds"), nm, V("infos")), ccall("uncarriedPoints", V("ds"), nm, V("rs")),
          ccall("unrecordedPoints", V("ds"), nm, V("infos")), ccall("takenOutPoints", V("ds"), nm, V("rs"), V("infos")),
          ccall("offLinePoints", act, V("infos")), ccall("undeclaredPoints", V("ds"), act, V("infos")),
          ccall("armPoints", V("ds"), nm, V("rs")), ccall("boundNamePoints", V("ds"), nm, V("infos")),
          ccall("refusalCondPoints", V("ds"), nm, V("rs")), ccall("verbPoints", V("ds"), nm, V("rs")),
          ccall("newFormPoints", V("ds"), nm, V("rs")), ccall("formPoints", act)]
    body = cs[-1]
    for c in reversed(cs[:-1]):
        body = concat2(c, body)
    out.append(CF("unreadPoints", [("sp", TYI("Spec"))], L(TYC("Problem")),
                  prim("lists.map", lam("f", S, crec("Problem", point=lit("unread-form"), action=V("f"), at=lst())), icall("unreadForms", V("sp"))),
                  "point 27: every line and entry of the spec is a form the interpreter has a reading of"))
    out.append(CF("checkAction", [("ds", TYI("Decls")), ("rs", L(TT("Rule"))), ("a", TYI("ActDecl")), ("infos", L(TYC("RInfo")))], L(TYC("Problem")), body,
                  "every point of one action"))
    out.append(CF("check", [("sp", TYI("Spec"))], L(TYC("Problem")),
                  let([("ds", icall("declsOf", V("sp")))],
                      let([("rs", icall("unfoldRules", V("ds"), I.get("Spec", "rules", V("sp"))))],
                          let([("infos", ccall("infosOf", V("ds"), V("rs")))],
                              concat2(prim("lists.bind", I.get("Decls", "acts", V("ds")), lam("a", TYI("ActDecl"),
                                                                                               ccall("checkAction", V("ds"), V("rs"), V("a"), V("infos")))),
                                      concat2(ccall("specPoints", V("rs")), concat2(ccall("unreadPoints", V("sp")), ccall("definitionPoints", V("sp")))))))),
                  "the problems of a spec: none where it is well formed"))
    return out


def module() -> dict:
    defs = types() + lit_defs() + decl_helpers() + info_defs() + point_defs() + chk_defs() + definition_defs() + action_defs()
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
