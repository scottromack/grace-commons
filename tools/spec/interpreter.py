#!/usr/bin/env python3
"""The interpreter, as one Hydra module (unit `spec-first: the tree's type, the check and the interpreter are Hydra modules,
printed to Rocq and to TypeScript`, step 3).

    python3 tools/spec/interpreter.py <out dir>      writes <out dir>/grace/spec_interp.json

`interpret(spec, host, call, store)` runs one call of one action of one spec, over the tree tools/spec/tree.py types:

  1. the refuses line, in order: the first refusal on it that holds. A refusal holds where a rule of the action gives it and the
     rule's condition holds, and `invalid-request` holds, at its own place on the line, also where the contract refuses (Execution
     Contract Input 3, Input 8, Input 10: Refusal 1). A refusal a rule gives on the record the call names (no record EXISTS for an
     input, or a field of it is read) is not decided where the input that names that record is no string, is malformed or is over
     its cap (Refusal 2): where that input is blank it is. Of a rule with OR only the sides decided on that record are put aside, and a
     side that reads the inputs alone still holds the rule. A comparison under AND names no answer for a blank or an over-long input
     (Input 8, Input 10), so the contract refuses that input where no other rule says it;
  2. every effect rule of the action whose condition holds, one write for each record: a record that rules replace two fields of is
     put once, with each field replaced, every value and condition read from the record as the call found it;
  3. the answer rule whose condition holds. An answer that carries a field the record does not have is no answer: the call has no outcome
     (`unreadable`), as a call that names no action does.

A call has the inputs its action's signature has: an input the call does not carry is LEFT OUT, and a value that is absent is blank (GRACE-lang Term blank),
so a left-out input is blank, is not malformed (Input 1), names no record, and is refused with what the page's rule on a blank input says or else invalid-request
(Input 8); an input handed over as nothing at all is left out, and one handed over as a value that is no string is still no string (Input 3). An input the signature
marks `optional` is not refused for being blank (Input 8 speaks of the others alone), and no field is recorded of it where it is blank, left out or a text the host
calls blank (Input 4, Input 18). A field a record that stands lacks is blank too; where no record stands the operand is absent, and reads as nothing. One the signature
does not have is no input of the action.

The interpreter is handed the spec's own term and nothing else. It holds no table of frames and no table of names:
a constant of the tree is the place of a declaration (`act_2`: the second action entry; `inp_2_1`: its first input; `rfs_2_3`;
`pay_2_1`; `rec_1`; `fld_1_2`; `mem_4`; `bnd_1`; tools/grammar/typed.py), and a declaration is found by counting the
declarations of the same term. A record's key is the field a rule says the atom identifies the record by; the input that
names it is the one the signature spells as the key spells (Execution Contract Input 4: an input and a field sharing a name).

No partial operation and no `hydra_fix`: every lookup answers given or none, no function calls itself (a tree is read to its
leaves by one case each, a list by map, bind, find and fold), and equality is by structure and a function of this module:
`hydra.lib.equality` and `hydra.lib.ordering` are axioms in Hydra's Rocq library, so a string is equal to another where
their code points are, whole numbers by `math.sub`, and nothing else is asked of the library that Hydra's Rocq library does
not define (tools/spec/test_interpreter.py reads the printed Rocq for an axiom).

A call is `{action: "act_2", inputs: [text | notText | leftOut], allocated}` and a store a list of records, each a record constant
and its cells by field constant. The host's own judgments (a text blank, a text malformed, a text's length, the value of
each bound) are the arguments of `host`: they are the host rules of Execution Contract Input 1, Input 2 and GRACE-lang
Term blank, taken as given and named in the report.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[0] / "grace"))
import lower_actions as LA  # noqa: E402
import tree as T  # noqa: E402

V, app, prim, lam, let, fn = LA.V, LA.app, LA.prim, LA.lam, LA.let, LA.fn
S, B, I32 = LA.S, LA.B, LA.I32
NS = "grace.spec_interp"
TR = T.MODULE
UNIT = "unit"
TRUE, FALSE = {"literal": {"boolean": True}}, {"literal": {"boolean": False}}


# ------------------------------------------------------------------------------------------------ small forms
def L(t): return {"list": t}
def O(t): return {"optional": t}
def TY(n): return {"variable": f"{NS}.{n}"}
def TT(n): return {"variable": f"{TR}.{n}"}
def lit(s): return {"literal": {"string": s}}
def num(n): return LA.i32(n) if hasattr(LA, "i32") else {"literal": {"integer": {"int32": n}}}
def lst(*xs): return {"list": list(xs)}
def NONE(): return {"optional": None}
def SOME(x): return {"optional": x}
def ite(c, t, e): return LA.if_else(c, t, e)
def and_(a, b): return prim("logic.and", a, b)
def or_(a, b): return prim("logic.or", a, b)
def not_(a): return prim("logic.not", a)
def call(name, *args): return app(V(f"{NS}.{name}"), *args)
def rec(_t, /, **fields): return LA.record(f"{NS}.{_t}", list(fields.items()))
def get(name, f, of): return LA.project(f"{NS}.{name}", f, of)
def tget(name, f, of): return LA.project(f"{TR}.{name}", f, of)
def inj(name, f, term=UNIT): return LA.inject(f"{NS}.{name}", f, term)
def tinj(name, f, term=UNIT): return LA.inject(f"{TR}.{name}", f, term)
def trec(_t, /, **fields): return LA.record(f"{TR}.{_t}", list(fields.items()))


def lams(params, body):
    for p, t in reversed(params):
        body = lam(p, t, body)
    return body


def cases(type_name, scrutinee, alts, default=None):
    """A union taken apart: each alternative is (variant, parameter, parameter type, body)."""
    return app({"cases": {"typeName": type_name, "default": default,
                          "cases": [{"name": n, "handler": lam(p, t, b)} for n, p, t, b in alts]}}, scrutinee)


def tcases(name, scrutinee, alts, default=None):
    return cases(f"{TR}.{name}", scrutinee, alts, default)


def match(opt, none, p, pt, body):
    return prim("optionals.match", opt, none, lam(p, pt, body))


def F(name, params, result, body, desc):
    return LA.term_def(f"{NS}.{name}", params, result, body, desc)


def tdef(name, body, desc):
    return {"type": {"name": f"{NS}.{name}", "body": {"variables": [], "body": LA.annotated(body, desc), "constraints": []}}}


def fld(n, t, d=None):
    return {"name": n, "type": t}


def all_of(xs):
    return prim("lists.foldl", lam("a", B, lam("b", B, and_(V("a"), V("b")))), TRUE, xs)


def any_of(xs):
    return prim("lists.foldl", lam("a", B, lam("b", B, or_(V("a"), V("b")))), FALSE, xs)


# ------------------------------------------------------------------------------------------------ the types
def types() -> list[dict]:
    Words = L(S)
    return [
        tdef("NameVal", {"record": [fld("name", S), fld("rec", S), fld("holds", B)]},
             "what a name a Term line defines comes to on one call: the name (the constant the rules say it by), the record it is said of and whether the record the call names is what the name says"),
        tdef("NameDef", {"record": [fld("name", S), fld("rec", S), fld("body", TY("DefParts"))]}, "a Term line that defines a name by a condition: the name, the record it is said of, and the condition's parts and joiner"),
        tdef("NameRec", {"record": [fld("name", S), fld("rec", S)]}, "a name a Term line defines and the record it is said of"),
        tdef("DefParts", {"record": [fld("andJoin", B), fld("parts", L(TT("Prt")))]},
             "what a Term line that defines a name by a condition says, as a rule's condition says it: its parts, each a comparison of a stored field (PCmp, CmpOf) or a named "
             "condition of the record (PU, UIs), and whether they hold together (AND) or one is enough (OR)"),
        tdef("Input", {"union": [fld("text", S), fld("notText", UNIT), fld("leftOut", UNIT)]},
             "one input of a call: a string, a value that is no string, or nothing at all, the place the call carries nothing in (left out: blank, GRACE-lang Term blank)"),
        tdef("Host", {"record": [fld("isBlank", fn(S, B)), fld("isMalformed", fn(S, B)), fld("length", fn(S, I32)),
                                 fld("bounds", L(I32)), fld("instantKey", fn(S, O(S)))]},
             "what the host judges (GRACE-lang Term blank; Execution Contract Input 1 and Input 2): a string blank, a string malformed, "
             "a string's length in code points, the value of each bound the page declares, in the order of the page's Term bounds lines, and an instant's key: a text whose order is the order of time, "
             "or none where the text is no instant of the host's"),
        tdef("Call", {"record": [fld("action", S), fld("inputs", L(TY("Input"))), fld("allocated", S), fld("now", O(S))]},
             "a call: the action's constant, its inputs in the order of its signature, the id the host allocated for it, and the one reading of now it carries (the clock at the call, "
             "as the host says an instant; none where the host gives none)"),
        tdef("Cell", {"record": [fld("name", S), fld("value", S)]}, "a field of a stored record: the field's constant and its value"),
        tdef("Stored", {"record": [fld("rec", S), fld("cells", L(TY("Cell")))]}, "a record in the store: the record's constant and its cells"),
        tdef("Repl", {"record": [fld("rec", S), fld("fld", S), fld("value", O(S))]}, "a field of a record a rule sets: the record, the field, the text it becomes (nothing: the field is left out)"),
        tdef("Becomes", {"union": [fld("allocated", UNIT), fld("value", TT("Val"))]},
             "what a field set becomes: the id the host allocated, or the value a rule gives it"),
        tdef("FieldSet", {"record": [fld("rec", S), fld("fld", S), fld("made", B), fld("becomes", TY("Becomes"))]},
             "a field of a record a rule sets: which record (the one the call names, or the one the action makes: made), the field, and what it becomes"),
        tdef("Removal", {"record": [fld("rec", S), fld("key", S)]}, "a record taken out: its constant and its key"),
        tdef("Write", {"union": [fld("put", TY("Stored")), fld("remove", TY("Removal"))]}, "what a call writes: put a record, take one out"),
        tdef("Found", {"record": [fld("member", S), fld("values", L(S))]}, "an answer that carries fields: the member and the values, in the signature's order"),
        tdef("Answer", {"union": [fld("member", S), fld("value", S), fld("found", TY("Found"))]},
             "what a call answers: a member's word, a field's value, or a member with fields"),
        tdef("Answered", {"record": [fld("answer", TY("Answer")), fld("writes", L(TY("Write")))]}, "an admitted call's answer and its writes"),
        tdef("Outcome", {"union": [fld("refused", S), fld("answered", TY("Answered")), fld("unreadable", UNIT)]},
             "a call's end: refused with a word, answered, or no outcome (a call that names no action of the spec, an answer no rule holds)"),
        tdef("Spec", {"record": [fld("lines", L(TT("Line"))), fld("entries", L(TT("Entry"))), fld("rules", L(TT("Rule")))]},
             "a spec: the trees of its lines, of its entries and of its rules, each in the order of the page"),
        tdef("ActDecl", {"record": [fld("name", S), fld("no", S), fld("ins", L(Words)), fld("opts", L(B)), fld("arms", L(TT("Arm"))), fld("refuses", Words)]},
             "an action's declaration: its constant, its place, the words of each input, its answers, its refuses line"),
        tdef("FldDecl", {"record": [fld("name", S), fld("words", Words), fld("head", Words)]}, "a field's declaration: its constant, its words (its Projection) and the words of its entry's heading"),
        tdef("RecDecl", {"record": [fld("name", S), fld("words", Words), fld("fields", L(TY("FldDecl")))]}, "a record's declaration: its constant, its words and its fields"),
        tdef("RecSrc", {"record": [fld("name", Words), fld("clause", L(TT("FldE"))), fld("carried", B)]},
             "a record as a Term records line says it: its name, and the fields of its carrying clause where it has one (the older form)"),
        tdef("MemDecl", {"record": [fld("name", S), fld("word", S), fld("set", Words)]}, "a member's declaration: its constant, its word and the words of the set its entry says it is a member of"),
        tdef("Decls", {"record": [fld("acts", L(TY("ActDecl"))), fld("recs", L(TY("RecDecl"))), fld("mems", L(TY("MemDecl"))),
                                  fld("keys", L(TY("Keyed"))), fld("bounds", L(S)), fld("oks", L(S)), fld("nrecs", L(TY("NameRec"))), fld("lists", L(TY("ListDecl")))]},
             "the declarations of a spec, found by counting, and the names its Term lines define that are read: each leans only on names a line above its own defines, and those are read"),
        tdef("ListDecl", {"record": [fld("name", S), fld("items", L(TT("Ite")))]},
             "a name a Term line says as a list: its constant, and the items of the list, a name whose own line lists more said by the items of that line"),
        tdef("Keyed", {"record": [fld("rec", S), fld("fld", S)]}, "a record and the field the atom identifies it by"),
        tdef("Operand", {"union": [fld("text", S), fld("blank", UNIT), fld("bound", I32), fld("absent", UNIT), fld("instant", S)]},
             "what a place of a rule comes to: a text, blank (an input left out, a field a record that stands lacks, or the word blank), a bound's value, nothing (absent), or now, as the key the host gives it"),
        tdef("Ctx", {"record": [fld("host", TY("Host")), fld("decls", TY("Decls")), fld("rules", L(TT("Rule"))), fld("act", TY("ActDecl")),
                                fld("inputs", L(TY("Input"))), fld("store", L(TY("Stored"))), fld("allocated", S), fld("now", O(S)),
                                fld("names", L(TY("NameVal")))]},
             "what one call is read in (the names a Term line defines are worked out for it once, down the page's lines)"),
    ]


# ------------------------------------------------------------------------------------------------ the equality of the module
def equality_defs() -> list[dict]:
    a, b, x, y = V("a"), V("b"), V("x"), V("y")
    z = lambda t, u: call("eqZ", t, u)
    return [
        F("eqZ", [("a", I32), ("b", I32)], B, call("isZero", prim("math.sub", a, b)),
          "whole numbers are equal where their difference is zero (Hydra's Rocq library defines equality.equal as an axiom, and so is not used)"),
        F("isZero", [("d", I32)], B, prim("optionals.isNone", prim("math.div", num(1), V("d"))),
          "a whole number is zero where dividing by it answers none (the TypeScript library has no math.signum or math.even, the Rocq library has)"),
        F("gtZ", [("a", I32), ("b", I32)], B,
          let([("d", prim("math.sub", a, b))], and_(not_(call("isZero", V("d"))), call("isZero", prim("math.sub", prim("math.abs", V("d")), V("d"))))),
          "a is greater than b: their difference is not zero and is its own absolute value"),
        F("indices", [("n", I32)], L(I32),
          prim("lists.filter", lam("i", I32, not_(call("gtZ", V("i"), V("n")))), prim("math.range", num(1), prim("math.add", V("n"), num(1)))),
          "the numbers from one to n: Hydra's TypeScript math.range stops before its second argument and Rocq's stops at it, so the one past n it may give is filtered out"),
        F("eqStr", [("a", S), ("b", S)], B,
          and_(z(prim("strings.length", a), prim("strings.length", b)),
               all_of(prim("lists.zipWith", lam("x", I32, lam("y", I32, z(x, y))), prim("strings.toList", a), prim("strings.toList", b)))),
          "two strings are equal where their code points are, one for one"),
        F("beforeStr", [("a", S), ("b", S)], B,
          match(prim("lists.head", prim("optionals.givens", prim("lists.zipWith", lam("x", I32, lam("y", I32, ite(z(x, y), NONE(), SOME(call("gtZ", y, x))))),
                                                                prim("strings.toList", a), prim("strings.toList", b)))),
                call("gtZ", prim("strings.length", b), prim("strings.length", a)), "d", B, V("d")),
          "a text comes before another, code point for code point (Execution Contract Logic confinement 10): the first place where the two differ decides; where there is none, the shorter comes first"),
        F("eqWords", [("a", L(S)), ("b", L(S))], B,
          and_(z(prim("lists.length", a), prim("lists.length", b)),
               all_of(prim("lists.zipWith", lam("x", S, lam("y", S, call("eqStr", x, y))), a, b))),
          "two lists of words are equal where their words are, one for one"),
        F("lowerCp", [("x", I32)], I32, ite(and_(call("gtZ", x, num(64)), call("gtZ", num(91), x)), prim("math.add", x, num(32)), x),
          "a code point with its capital letter of the ASCII range made small"),
        F("eqStrFold", [("a", S), ("b", S)], B,
          and_(z(prim("strings.length", a), prim("strings.length", b)),
               all_of(prim("lists.zipWith", lam("x", I32, lam("y", I32, z(call("lowerCp", x), call("lowerCp", y)))), prim("strings.toList", a), prim("strings.toList", b)))),
          "two strings are equal where their code points are, one for one, a capital letter of the ASCII range and its small one the same"),
        F("eqWordsFold", [("a", L(S)), ("b", L(S))], B,
          and_(z(prim("lists.length", a), prim("lists.length", b)),
               all_of(prim("lists.zipWith", lam("x", S, lam("y", S, call("eqStrFold", x, y))), a, b))),
          "two lists of words are equal where their words are, capitals and small letters the same"),
        F("afterFirst", [("a", L(S))], L(S),
          prim("optionals.givens", prim("lists.map", lam("k", I32, ite(z(V("k"), num(1)), NONE(), nth(a, V("k")))), call("indices", prim("lists.length", a)))),
          "the words after the first: the article a name opens with is not one of the words the name is said by"),
    ]


def eqs(a, b): return call("eqStr", a, b)


def indices(n):
    return call("indices", n)


def nth(xs, i):
    """The i-th item (from one) of a list, given or none."""
    return prim("lists.at", prim("math.sub", i, num(1)), xs)


def named(prefix, xs, name, xt):
    """The item of a list that a constant `<prefix><i>` names, i counting from one, given or none."""
    i = V("i")
    return match(prim("lists.find", lam("i", I32, eqs(prim("strings.concat2", prefix, prim("literals.printInt32", i)), name)),
                      indices(prim("lists.length", xs))),
                 NONE(), "i", I32, nth(xs, i))


# ------------------------------------------------------------------------------------------------ the declarations
def decl_defs() -> list[dict]:
    e, a, s, w = V("e"), V("a"), V("s"), V("w")
    snake_words = F("snakeWords", [("s", TT("Snake"))], L(S),
                    tcases("Snake", s, [(k, "ws", L(TT("Sw")),
                                         prim("lists.map", lam("w", TT("Sw"), tcases("Sw", w, [("SwOf", "t", S, V("t"))])), V("ws")))
                                        for k in ("MkSnake", "MkSnakeOpt")]),
                    "the words of an identifier")
    nm_words = F("nmWords", [("n", TT("Nm"))], L(S), tcases("Nm", V("n"), [("MkNm", "ws", L(S), V("ws"))]), "the words of a name")
    sig_call = F("sigCall", [("g", TT("Sig"))], TT("SigC"),
                 tcases("Sig", V("g"), [("SigOf", "x", TT("SigOfArgs"), tget("SigOfArgs", "sigc", V("x"))),
                                        ("SigNoRefuses", "x", TT("SigNoRefusesArgs"), tget("SigNoRefusesArgs", "sigc", V("x")))]),
                 "an action's call line")
    sig_arms = F("sigArms", [("g", TT("Sig"))], L(TT("Arm")),
                 tcases("Sig", V("g"), [
                     ("SigOf", "x", TT("SigOfArgs"), tcases("SigA", tget("SigOfArgs", "siga", V("x")), [("SigAnswers", "r", L(TT("Arm")), V("r"))])),
                     ("SigNoRefuses", "x", TT("SigNoRefusesArgs"),
                      tcases("SigA", tget("SigNoRefusesArgs", "siga", V("x")), [("SigAnswers", "r", L(TT("Arm")), V("r"))]))]),
                 "an action's answers")
    sig_refuses = F("sigRefuses", [("g", TT("Sig"))], L(S),
                    tcases("Sig", V("g"), [("SigOf", "x", TT("SigOfArgs"),
                                            tcases("SigR", tget("SigOfArgs", "sigr", V("x")), [
                                                ("SigRefuses", "r", L(TT("Rf")),
                                                 prim("lists.map", lam("f", TT("Rf"), tcases("Rf", V("f"), [("RfOf", "t", S, V("t"))])), V("r")))]))],
                           default=lst()),
                    "an action's refuses line, in order (none where the signature has no refuses line)")
    ops = F("opEntries", [("es", L(TT("Entry")))], L(TT("EntryOpArgs")),
            prim("lists.bind", V("es"), lam("e", TT("Entry"),
                                            tcases("Entry", e, [("EntryOp", "x", TT("EntryOpArgs"), lst(V("x")))], default=lst()))),
            "the action entries, in the order of the page")
    acts = F("actsOf", [("es", L(TT("Entry")))], L(TY("ActDecl")),
             let([("os", call("opEntries", V("es")))],
                 prim("lists.zipWith", lam("n", I32, lam("x", TT("EntryOpArgs"), let(
                     [("sg", tget("EntryOpArgs", "sig", V("x"))), ("c", call("sigCall", tget("EntryOpArgs", "sig", V("x"))))],
                     rec("ActDecl",
                         name=prim("strings.concat2", lit("act_"), prim("literals.printInt32", V("n"))),
                         no=prim("literals.printInt32", V("n")),
                         ins=prim("lists.map", lam("sn", TT("Snake"), call("snakeWords", V("sn"))),
                                  tcases("SigC", V("c"), [("SigCall", "k", TT("SigCallArgs"), tget("SigCallArgs", "snake2", V("k"))),
                                                 ("SigCall0", "k", TT("Snake"), lst())])),
                         opts=prim("lists.map", lam("sn", TT("Snake"), tcases("Snake", V("sn"), [("MkSnake", "ws", L(TT("Sw")), FALSE), ("MkSnakeOpt", "ws", L(TT("Sw")), TRUE)])),
                                   tcases("SigC", V("c"), [("SigCall", "k", TT("SigCallArgs"), tget("SigCallArgs", "snake2", V("k"))),
                                                  ("SigCall0", "k", TT("Snake"), lst())])),
                         arms=call("sigArms", V("sg")), refuses=call("sigRefuses", V("sg")))))),
                     indices(prim("lists.length", V("os"))), V("os"))),
             "the actions of a spec: the n-th action entry is `act_n`")
    proj_of = F("projOf", [("ls", L(TT("ELn")))], L(L(S)),
                prim("lists.bind", V("ls"), lam("l", TT("ELn"), tcases("ELn", V("l"), [
                    ("EProj", "p", S, lst(lst(V("p")))),
                    ("EProjSn", "p", L(TT("Sx")), lst(prim("lists.map", lam("x", TT("Sx"), tcases("Sx", V("x"), [("SxOf", "t", S, V("t"))])), V("p"))))],
                    default=lst()))),
                "the words of each Projection line of an entry: a word, or the words of a name said as a signature's input is")
    hd_words = F("hdWords", [("h", TT("Hd"))], L(S),
                 tcases("Hd", V("h"), [("H3", "n", TT("Nm"), call("nmWords", V("n"))), ("H4", "n", TT("Nm"), call("nmWords", V("n")))]),
                 "the words of an entry's heading")
    is_type = F("isType", [("k", TT("KindV"))], B, tcases("KindV", V("k"), [("KType", "u", UNIT, TRUE)], default=FALSE), "Kind: Type")
    is_field = F("isField", [("k", TT("KindV"))], B, tcases("KindV", V("k"), [("KField", "u", UNIT, TRUE)], default=FALSE), "Kind: Field")
    type_heads = F("typeHeads", [("es", L(TT("Entry"))), ("name", L(S))], L(L(S)),
                   prim("lists.bind", V("es"), lam("e", TT("Entry"), tcases("Entry", e, [
                       ("EntryOf", "x", TT("EntryOfArgs"),
                        ite(and_(call("isType", tget("EntryOfArgs", "kindv", V("x"))),
                                 match(prim("lists.head", call("projOf", tget("EntryOfArgs", "eln", V("x")))), FALSE, "p", L(S), call("eqWords", V("p"), V("name")))),
                            lst(call("hdWords", tget("EntryOfArgs", "hd", V("x")))), lst()))], default=lst()))),
                   "the headings of the Type entries whose Projection is the record's name: the tie of a record to its entry, by the Projection and by no likeness of names")
    field_words = F("entryFieldWords", [("es", L(TT("Entry"))), ("name", L(S))], L(L(S)),
                    match(prim("lists.head", call("typeHeads", V("es"), V("name"))), lst(), "hh", L(S),
                          prim("lists.bind", V("es"), lam("e", TT("Entry"), tcases("Entry", e, [
                              ("EntryOf", "x", TT("EntryOfArgs"),
                               ite(and_(call("isField", tget("EntryOfArgs", "kindv", V("x"))),
                                        any_of(prim("lists.map", lam("l", TT("ELn"), tcases("ELn", V("l"), [
                                            ("EFieldOf", "n", TT("Nm"), call("eqWords", call("nmWords", V("n")), V("hh")))], default=FALSE)),
                                            tget("EntryOfArgs", "eln", V("x"))))),
                                   match(prim("lists.head", call("projOf", tget("EntryOfArgs", "eln", V("x")))), lst(), "p", L(S), lst(V("p"))),
                                   lst()))], default=lst())))),
                    "the fields of a record whose line says its gloss only: the Field entries of its Type entry, in the order of the page, each by the words a signature spells it with")
    field_heads = F("entryFieldHeads", [("es", L(TT("Entry"))), ("name", L(S))], L(L(S)),
                    match(prim("lists.head", call("typeHeads", V("es"), V("name"))), lst(), "hh", L(S),
                          prim("lists.bind", V("es"), lam("e", TT("Entry"), tcases("Entry", e, [
                              ("EntryOf", "x", TT("EntryOfArgs"),
                               ite(and_(call("isField", tget("EntryOfArgs", "kindv", V("x"))),
                                        any_of(prim("lists.map", lam("l", TT("ELn"), tcases("ELn", V("l"), [
                                            ("EFieldOf", "n", TT("Nm"), call("eqWords", call("nmWords", V("n")), V("hh")))], default=FALSE)),
                                            tget("EntryOfArgs", "eln", V("x"))))),
                                   match(prim("lists.head", call("projOf", tget("EntryOfArgs", "eln", V("x")))), lst(), "p", L(S), lst(call("hdWords", tget("EntryOfArgs", "hd", V("x"))))),
                                   lst()))], default=lst())))),
                    "the headings of those Field entries, in the same order: the words a field is named by")
    rec_srcs = F("recSrcs", [("ls", L(TT("Line")))], L(TY("RecSrc")),
                 prim("lists.bind", V("ls"), lam("l", TT("Line"), tcases("Line", V("l"), [
                     ("LRecords", "x", TT("LRecordsArgs"), lst(rec("RecSrc", name=call("nmWords", tget("LRecordsArgs", "nm", V("x"))),
                                                                   clause=tget("LRecordsArgs", "flde", V("x")), carried=TRUE))),
                     ("LRecordsGloss", "x", TT("LRecordsGlossArgs"), lst(rec("RecSrc", name=call("nmWords", tget("LRecordsGlossArgs", "nm", V("x"))), clause=lst(), carried=FALSE))),
                     ("LRecordsMany", "x", L(TT("Rc")), prim("lists.map", lam("c", TT("Rc"), tcases("Rc", V("c"), [
                         ("RcGloss", "y", TT("RcGlossArgs"), rec("RecSrc", name=call("nmWords", tget("RcGlossArgs", "nm", V("y"))), clause=lst(), carried=FALSE)),
                         ("RcCarry", "y", TT("RcCarryArgs"), rec("RecSrc", name=call("nmWords", tget("RcCarryArgs", "nm", V("y"))),
                                                                  clause=tget("RcCarryArgs", "flde", V("y")), carried=TRUE))])), V("x")))],
                     default=lst()))),
                 "the records the Term records lines declare, in the order of the page")
    recs = F("recsOf", [("ls", L(TT("Line"))), ("es", L(TT("Entry")))], L(TY("RecDecl")),
             let([("rs", call("recSrcs", V("ls")))],
                 prim("lists.zipWith", lam("n", I32, lam("x", TY("RecSrc"), let(
                     [("ns", prim("literals.printInt32", V("n")))],
                     rec("RecDecl", name=prim("strings.concat2", lit("rec_"), V("ns")), words=get("RecSrc", "name", V("x")),
                         fields=ite(get("RecSrc", "carried", V("x")),
                                    prim("lists.zipWith", lam("k", I32, lam("f", TT("FldE"),
                                                                            rec("FldDecl",
                                                                                name=prim("strings.concat", lst(lit("fld_"), V("ns"), lit("_"), prim("literals.printInt32", V("k")))),
                                                                                words=tcases("FldE", V("f"), [("FldOf", "m", TT("Nm"), call("nmWords", V("m")))]),
                                                                                head=tcases("FldE", V("f"), [("FldOf", "m", TT("Nm"), call("nmWords", V("m")))])))),
                                         indices(prim("lists.length", get("RecSrc", "clause", V("x")))), get("RecSrc", "clause", V("x"))),
                                    let([("ws", call("entryFieldWords", V("es"), get("RecSrc", "name", V("x")))), ("hs", call("entryFieldHeads", V("es"), get("RecSrc", "name", V("x"))))],
                                        prim("lists.zipWith", lam("k", I32, lam("w", L(S),
                                                                                rec("FldDecl",
                                                                                    name=prim("strings.concat", lst(lit("fld_"), V("ns"), lit("_"), prim("literals.printInt32", V("k")))),
                                                                                    words=V("w"), head=match(nth(V("hs"), V("k")), lst(), "h", L(S), V("h"))))),
                                             indices(prim("lists.length", V("ws"))), V("ws")))))))),
                     indices(prim("lists.length", V("rs"))), V("rs"))),
             "the records of a spec: the n-th record a Term records line says is `rec_n`, its k-th field `fld_n_k`: of its carrying clause (the older form), or of the Field entries of its Type entry")
    is_member = F("isMember", [("k", TT("KindV"))], B, tcases("KindV", V("k"), [("KMember", "u", UNIT, TRUE)], default=FALSE), "Kind: Member")
    mems = F("memsOf", [("es", L(TT("Entry")))], L(TY("MemDecl")),
             let([("ms", prim("lists.bind", V("es"), lam("e", TT("Entry"), tcases("Entry", e, [
                 ("EntryOf", "x", TT("EntryOfArgs"),
                  ite(call("isMember", tget("EntryOfArgs", "kindv", V("x"))),
                      let([("set", match(prim("lists.head", prim("lists.bind", tget("EntryOfArgs", "eln", V("x")),
                                                                  lam("l", TT("ELn"), tcases("ELn", V("l"), [("EMemberOf", "n", TT("Nm"), lst(call("nmWords", V("n"))))], default=lst())))),
                                         lst(), "w", L(S), V("w")))],
                          prim("lists.bind", tget("EntryOfArgs", "eln", V("x")),
                               lam("l", TT("ELn"), tcases("ELn", V("l"), [("EProj", "p", S, lst(rec("MemDecl", name=lit(""), word=V("p"), set=V("set"))))], default=lst())))),
                      lst()))], default=lst()))))],
                 prim("lists.concat2",
                      prim("lists.zipWith", lam("n", I32, lam("m", TY("MemDecl"), rec("MemDecl", name=prim("strings.concat2", lit("mem_"), prim("literals.printInt32", V("n"))),
                                                                                     word=get("MemDecl", "word", V("m")), set=get("MemDecl", "set", V("m"))))),
                           indices(prim("lists.length", V("ms"))), V("ms")),
                      # `ok` is the one member no page declares: the Execution Contract says it for every specification (the paragraph on return values), and a page
                      # whose own entry declares it has the constant already
                      ite(any_of(prim("lists.map", lam("m", TY("MemDecl"), eqs(get("MemDecl", "word", V("m")), lit("ok"))), V("ms"))), lst(), lst(rec("MemDecl", name=lit("mem_ok"), word=lit("ok"), set=lst()))))),
             "the members of a spec: the n-th Projection line of an entry of Kind: Member is `mem_n`, with the words of the set its entry says it is a member of, and `ok`, which the contract says, is `mem_ok` where no entry declares it")
    keys = F("keysOf", [("rs", L(TT("Rule")))], L(TY("Keyed")),
             prim("lists.bind", V("rs"), lam("r", TT("Rule"), tcases("Rule", V("r"), [
                 ("PChk", "c", TT("Chk"), tcases("Chk", V("c"), [
                     ("BIdentify", "x", TT("BIdentifyArgs"), lst(rec("Keyed", rec=tget("BIdentifyArgs", "r", V("x")), fld=tget("BIdentifyArgs", "fld", V("x")))))],
                                               default=lst()))], default=lst()))),
             "the field each record is identified by (a rule The atom MUST identify a record by a field)")
    bnds = F("boundsOf", [("ls", L(TT("Line")))], L(S),
             let([("bs", prim("lists.bind", V("ls"), lam("l", TT("Line"),
                                                          tcases("Line", V("l"), [("LBounds", "x", TT("LBoundsArgs"), lst(lit(""))),
                                                                        ("LBounds1", "x", TT("Nm"), lst(lit(""))),
                                                                        ("LBoundsN", "x", TT("LBoundsNArgs"),
                                                                         prim("lists.concat2", lst(lit("")),
                                                                              prim("lists.map", lam("q", TT("Bq"), lit("")), tget("LBoundsNArgs", "bq", V("x")))))],
                                                          default=lst()))))],
                 prim("lists.map", lam("n", I32, prim("strings.concat2", lit("bnd_"), prim("literals.printInt32", V("n")))), indices(prim("lists.length", V("bs"))))),
             "the bounds the page declares: the n-th bound of the Term bounds lines, one line's several bounds in turn, is `bnd_n`")
    is_param = F("isParameter", [("k", TT("KindV"))], B, tcases("KindV", V("k"), [("KParameter", "u", UNIT, TRUE)], default=FALSE), "Kind: Parameter")
    several = F("severalWords", [("ls", L(TT("ELn")))], B,
                any_of(prim("lists.map", lam("l", TT("ELn"), tcases("ELn", V("l"), [("EProjSn", "p", L(TT("Sx")), TRUE)], default=FALSE)), V("ls"))),
                "a Projection line of several words, said as a signature's input is")
    # Kind: Parameter is the entry of an input (step 2 of `spec-first: [Revoke] of Credential has its meaning, and both theorems are said of it`): its
    # Projection is a word of a signature (the words an input is spelled with), or `now`, the reading of the clock a call carries; any other is no form the interpreter reads
    param_read = F("parameterRead", [("es", L(TT("Entry"))), ("ls", L(TT("ELn")))], B,
                   match(prim("lists.head", call("projOf", V("ls"))), FALSE, "p", L(S),
                         or_(call("eqWords", V("p"), lst(lit("now"))),
                             any_of(prim("lists.map", lam("a", TY("ActDecl"), any_of(prim("lists.map", lam("w", L(S), call("eqWords", V("w"), V("p"))), get("ActDecl", "ins", V("a"))))),
                                         call("actsOf", V("es")))))),
                   "an entry of Kind: Parameter is read where its Projection is the words of an input of some signature, or `now`")
    unread = F("unreadForms", [("sp", TY("Spec"))], L(S),
               let([("es", get("Spec", "entries", V("sp")))],
                   prim("lists.concat2",
                        prim("lists.map", lam("r", TY("RecSrc"), lit("term-records-untied")),
                             prim("lists.filter", lam("r", TY("RecSrc"), and_(not_(get("RecSrc", "carried", V("r"))),
                                                                              prim("logic.not", match(prim("lists.head", call("typeHeads", V("es"), get("RecSrc", "name", V("r")))), FALSE, "h", L(S), TRUE)))),
                                       call("recSrcs", get("Spec", "lines", V("sp"))))),
                        prim("lists.bind", V("es"), lam("e", TT("Entry"), tcases("Entry", e, [
                            ("EntryOf", "x", TT("EntryOfArgs"),
                             ite(and_(call("isParameter", tget("EntryOfArgs", "kindv", V("x"))), not_(call("parameterRead", V("es"), tget("EntryOfArgs", "eln", V("x"))))), lst(lit("kind-parameter")),
                                 ite(and_(call("isMember", tget("EntryOfArgs", "kindv", V("x"))), call("severalWords", tget("EntryOfArgs", "eln", V("x")))),
                                     lst(lit("member-projection-several")),
                                     ite(and_(call("isField", tget("EntryOfArgs", "kindv", V("x"))),
                                              match(prim("lists.head", call("projOf", tget("EntryOfArgs", "eln", V("x")))), TRUE, "p", L(S), FALSE)),
                                         lst(lit("field-no-projection")), lst())))),
                            ("EntryKind", "x", TT("EntryKindArgs"),
                             ite(call("isParameter", tget("EntryKindArgs", "kindv", V("x"))), lst(lit("kind-parameter")),
                                 ite(call("isField", tget("EntryKindArgs", "kindv", V("x"))), lst(lit("field-no-projection")), lst())))],
                            default=lst()))))),
               "the forms of a spec's lines and entries that the interpreter has no reading of, each named by its form (none for a spec it reads whole)")
    # the set a member is of is the field's heading, or the record's words and the field's heading: the words of the member's line open with an article the
    # field's own words do not have, and a heading opens with a capital
    named_by = lambda md_, rd_: lam("g", TY("FldDecl"), or_(
        or_(call("eqWordsFold", get("FldDecl", "head", V("g")), call("afterFirst", get("MemDecl", "set", md_))), call("eqWordsFold", get("FldDecl", "head", V("g")), get("MemDecl", "set", md_))),
        or_(call("eqWordsFold", prim("lists.concat2", get("RecDecl", "words", rd_), get("FldDecl", "head", V("g"))), call("afterFirst", get("MemDecl", "set", md_))),
            call("eqWordsFold", prim("lists.concat2", get("RecDecl", "words", rd_), get("FldDecl", "head", V("g"))), get("MemDecl", "set", md_)))))
    of_rec = lambda md_, rd_: prim("lists.map", lam("g", TY("FldDecl"), get("FldDecl", "name", V("g"))), prim("lists.filter", named_by(md_, rd_), get("RecDecl", "fields", rd_)))
    mem_fields = F("memFields", [("ds", TY("Decls")), ("r", S), ("m", S)], L(S),
                   match(prim("lists.find", lam("d", TY("MemDecl"), eqs(get("MemDecl", "name", V("d")), V("m"))), get("Decls", "mems", V("ds"))), lst(), "md", TY("MemDecl"),
                         match(prim("lists.find", lam("d", TY("RecDecl"), eqs(get("RecDecl", "name", V("d")), V("r"))), get("Decls", "recs", V("ds"))), lst(), "rd", TY("RecDecl"),
                               of_rec(V("md"), V("rd")))),
                   "the fields of a record whose name is the set a member is of: the field's own name (the task state), or the record's and then the field's (the credential status)")
    # the derived forms (step 8): a rule of the fifth kind that stands a record in a member, or records fields of one record, is read as the rules of one
    # field each that run, in the place of the rule, each a replace of the record the call names. One that names no field, or two, or a field no input is spelled as, stays as it is.
    spell_of = F("spellInput", [("ds", TY("Decls")), ("a", S), ("r", S), ("f", S)], O(TT("Val")),
                 match(prim("lists.find", lam("d", TY("RecDecl"), eqs(get("RecDecl", "name", V("d")), V("r"))), get("Decls", "recs", V("ds"))), NONE(), "rd", TY("RecDecl"),
                       match(prim("lists.find", lam("g", TY("FldDecl"), eqs(get("FldDecl", "name", V("g")), V("f"))), get("RecDecl", "fields", V("rd"))), NONE(), "g", TY("FldDecl"),
                             match(prim("lists.find", lam("d", TY("ActDecl"), eqs(get("ActDecl", "name", V("d")), V("a"))), get("Decls", "acts", V("ds"))), NONE(), "ad", TY("ActDecl"),
                                   match(prim("lists.find", lam("k", I32, match(nth(get("ActDecl", "ins", V("ad")), V("k")), FALSE, "x", L(S), call("eqWords", V("x"), get("FldDecl", "words", V("g"))))),
                                              indices(prim("lists.length", get("ActDecl", "ins", V("ad"))))),
                                         NONE(), "k", I32, SOME(tinj("Val", "VRef", tinj("Ref", "RBare", prim("strings.concat", lst(lit("inp_"), get("ActDecl", "no", V("ad")), lit("_"), prim("literals.printInt32", V("k"))))))))))),
                 "the value a field is recorded by its own name: the input the action's signature spells as the field")
    stand_of = F("standField", [("ds", TY("Decls")), ("r", S), ("m", S)], O(S),
                 let([("fs", call("memFields", V("ds"), V("r"), V("m")))], ite(call("eqZ", prim("lists.length", V("fs")), num(1)), prim("lists.head", V("fs")), NONE())),
                 "the one field the set of a member names, of a record (none, or two, is none)")
    repl_eff = lambda r_, f_, v_: tinj("Eff", "ESet", trec("ESetArgs", verb=tinj("Verb", "VReplace"), r=r_, fld=f_, src=tinj("Src", "SVal", v_)))
    run_rule = lambda a_, c_, e_: tinj("Rule", "PRun", tinj("Run", "RDo", trec("RDoArgs", a=a_, cnd=c_, eff=e_)))
    item_eff = F("itemEff", [("ds", TY("Decls")), ("a", S), ("c", TT("RcE"))], O(TT("Eff")),
                 tcases("RcE", V("c"), [
                     ("RcAs", "z", TT("RcAsArgs"), SOME(repl_eff(tget("RcAsArgs", "r", V("z")), tget("RcAsArgs", "fld", V("z")), tget("RcAsArgs", "val", V("z"))))),
                     ("RcF", "z", TT("RcFArgs"), match(call("spellInput", V("ds"), V("a"), tget("RcFArgs", "r", V("z")), tget("RcFArgs", "fld", V("z"))), NONE(), "v", TT("Val"),
                                                       SOME(repl_eff(tget("RcFArgs", "r", V("z")), tget("RcFArgs", "fld", V("z")), V("v")))))]),
                 "one item of a list of fields recorded, as the replace of its field")
    unfold_rule = F("unfoldRule", [("ds", TY("Decls")), ("ru", TT("Rule"))], L(TT("Rule")),
                    tcases("Rule", V("ru"), [("PLat", "l", TT("PLatArgs"), tcases("Lat", tget("PLatArgs", "lat", V("l")), [("LEff", "y", TT("LEffArgs"), tcases("UEff", tget("LEffArgs", "ueff", V("y")), [
                        ("UStand", "z", TT("UStandArgs"),
                         match(call("standField", V("ds"), tget("UStandArgs", "r", V("z")), tget("UStandArgs", "mem", V("z"))), lst(V("ru")), "f", S,
                               lst(run_rule(tget("PLatArgs", "a", V("l")), tget("LEffArgs", "cnd", V("y")),
                                            repl_eff(tget("UStandArgs", "r", V("z")), V("f"), tinj("Val", "VLat", tinj("UVal", "UMember", tget("UStandArgs", "mem", V("z"))))))))),
                        ("URecList", "z", TT("URecListArgs"),
                         let([("es", prim("lists.map", lam("c", TT("RcE"), call("itemEff", V("ds"), tget("PLatArgs", "a", V("l")), V("c"))), tget("URecListArgs", "rce", V("z"))))],
                             ite(all_of(prim("lists.map", lam("o", O(TT("Eff")), match(V("o"), FALSE, "e1", TT("Eff"), TRUE)), V("es"))),
                                 prim("lists.bind", V("es"), lam("o", O(TT("Eff")), match(V("o"), lst(), "e1", TT("Eff"),
                                                                                           lst(run_rule(tget("PLatArgs", "a", V("l")), tget("LEffArgs", "cnd", V("y")), V("e1")))))),
                                 lst(V("ru")))))],
                        default=lst(V("ru"))))], default=lst(V("ru"))))], default=lst(V("ru"))),
                    "a rule as the rules that run in its place: a form of the fifth kind that sets fields is one replace of a field each, and every other rule is itself")
    unfold_rules = F("unfoldRules", [("ds", TY("Decls")), ("rs", L(TT("Rule")))], L(TT("Rule")),
                     prim("lists.bind", V("rs"), lam("ru", TT("Rule"), call("unfoldRule", V("ds"), V("ru")))),
                     "the rules of a spec as they run: each rule as the rules in its place")
    decls = F("declsOf", [("sp", TY("Spec"))], TY("Decls"),
              rec("Decls", acts=call("actsOf", get("Spec", "entries", V("sp"))), recs=call("recsOf", get("Spec", "lines", V("sp")), get("Spec", "entries", V("sp"))),
                  mems=call("memsOf", get("Spec", "entries", V("sp"))), keys=call("keysOf", get("Spec", "rules", V("sp"))),
                  bounds=call("boundsOf", get("Spec", "lines", V("sp"))), oks=call("okNames", get("Spec", "lines", V("sp"))), nrecs=call("nameRecs", get("Spec", "lines", V("sp"))), lists=call("listsOf", get("Spec", "lines", V("sp")))),
              "every declaration of a spec, counted")
    return [snake_words, nm_words, sig_call, sig_arms, sig_refuses, ops, acts, proj_of, hd_words, is_type, is_field, type_heads, field_words, field_heads, rec_srcs, recs, is_member, is_param, param_read, several, mems, keys, bnds, mem_fields, spell_of, stand_of, item_eff, unfold_rule, unfold_rules, decls, unread]


# ------------------------------------------------------------------------------------------------ reading the call
def read_defs() -> list[dict]:
    cx = V("cx")
    host = lambda: get("Ctx", "host", cx)
    act = lambda: get("Ctx", "act", cx)
    decls = lambda: get("Ctx", "decls", cx)
    prefix_of = lambda p: prim("strings.concat", lst(lit(p), get("ActDecl", "no", act()), lit("_")))
    out = []
    out.append(F("inputOf", [("cx", TY("Ctx")), ("c", S)], O(TY("Input")),
                 named(prefix_of("inp_"), get("Ctx", "inputs", cx), V("c"), TY("Input")), "the input a constant `inp_n_k` names: the k-th of the call"))
    out.append(F("operandOfInput", [("i", O(TY("Input")))], TY("Operand"),
                 match(V("i"), inj("Operand", "absent"), "x", TY("Input"),
                       cases(f"{NS}.Input", V("x"), [("text", "t", S, inj("Operand", "text", V("t"))), ("notText", "u", UNIT, inj("Operand", "absent")),
                                                      ("leftOut", "u", UNIT, inj("Operand", "blank"))])),
                 "an input as an operand: a text, nothing (an input that is no string), or blank (an input left out: GRACE-lang Term blank, a value that is absent)"))
    out.append(F("refName", [("r", TT("Ref"))], S,
                 tcases("Ref", V("r"), [("RBare", "s", S, V("s")), ("RCarried", "s", S, V("s"))]), "the input constant a reference names"))
    out.append(F("refOperand", [("cx", TY("Ctx")), ("r", TT("Ref"))], TY("Operand"),
                 call("operandOfInput", call("inputOf", cx, call("refName", V("r")))), "what a reference comes to"))
    out.append(F("recDecl", [("cx", TY("Ctx")), ("n", S)], O(TY("RecDecl")),
                 prim("lists.find", lam("d", TY("RecDecl"), eqs(get("RecDecl", "name", V("d")), V("n"))), get("Decls", "recs", decls())),
                 "a record's declaration"))
    out.append(F("keyField", [("cx", TY("Ctx")), ("n", S)], O(S),
                 match(prim("lists.find", lam("k", TY("Keyed"), eqs(get("Keyed", "rec", V("k")), V("n"))), get("Decls", "keys", decls())),
                       NONE(), "k", TY("Keyed"), SOME(get("Keyed", "fld", V("k")))),
                 "the field a record is identified by"))
    out.append(F("fieldWords", [("cx", TY("Ctx")), ("r", S), ("f", S)], O(L(S)),
                 match(call("recDecl", cx, V("r")), NONE(), "d", TY("RecDecl"),
                       match(prim("lists.find", lam("g", TY("FldDecl"), eqs(get("FldDecl", "name", V("g")), V("f"))), get("RecDecl", "fields", V("d"))),
                             NONE(), "g", TY("FldDecl"), SOME(get("FldDecl", "words", V("g"))))),
                 "a field's words"))
    # the input that names the key: the one whose words are the key field's words
    out.append(F("inputByWords", [("cx", TY("Ctx")), ("w", L(S))], O(TY("Input")),
                 match(prim("lists.find", lam("k", I32, match(nth(get("ActDecl", "ins", act()), V("k")), FALSE, "x", L(S), call("eqWords", V("x"), V("w")))),
                            indices(prim("lists.length", get("ActDecl", "ins", act())))),
                       NONE(), "k", I32, nth(get("Ctx", "inputs", cx), V("k"))),
                 "the input of the call whose words are these (Execution Contract Input 4: an input and a field sharing a name)"))
    out.append(F("optionalByWords", [("cx", TY("Ctx")), ("w", L(S))], B,
                 match(prim("lists.find", lam("k", I32, match(nth(get("ActDecl", "ins", act()), V("k")), FALSE, "x", L(S), call("eqWords", V("x"), V("w")))),
                            indices(prim("lists.length", get("ActDecl", "ins", act())))),
                       FALSE, "k", I32, match(nth(get("ActDecl", "opts", act()), V("k")), FALSE, "o", B, V("o"))),
                 "the input whose words are these is marked optional in the action's declaration"))
    out.append(F("keyText", [("cx", TY("Ctx")), ("r", S)], O(S),
                 match(call("keyField", cx, V("r")), NONE(), "kf", S,
                       match(call("fieldWords", cx, V("r"), V("kf")), NONE(), "w", L(S),
                             match(call("inputByWords", cx, V("w")), NONE(), "i", TY("Input"),
                                   cases(f"{NS}.Input", V("i"), [("text", "t", S, SOME(V("t"))), ("notText", "u", UNIT, NONE()), ("leftOut", "u", UNIT, NONE())])))),
                 "the key the call names the record of r by: none where the input is no string or is left out (it names no record)"))
    out.append(F("cellOf", [("s", TY("Stored")), ("f", S)], O(S),
                 match(prim("lists.find", lam("c", TY("Cell"), eqs(get("Cell", "name", V("c")), V("f"))), get("Stored", "cells", V("s"))),
                       NONE(), "c", TY("Cell"), SOME(get("Cell", "value", V("c")))), "a cell of a stored record"))
    out.append(F("storedFor", [("cx", TY("Ctx")), ("r", S), ("k", S)], O(TY("Stored")),
                 match(call("keyField", cx, V("r")), NONE(), "kf", S,
                       prim("lists.find", lam("s", TY("Stored"),
                                              and_(eqs(get("Stored", "rec", V("s")), V("r")),
                                                   match(call("cellOf", V("s"), V("kf")), FALSE, "v", S, eqs(V("v"), V("k"))))),
                            get("Ctx", "store", cx))),
                 "the stored record of r whose key is k"))
    out.append(F("addressed", [("cx", TY("Ctx")), ("r", S)], O(TY("Stored")),
                 match(call("keyText", cx, V("r")), NONE(), "k", S, call("storedFor", cx, V("r"), V("k"))),
                 "the record of r the call names by its key"))
    out.append(F("memWord", [("cx", TY("Ctx")), ("m", S)], O(S),
                 match(prim("lists.find", lam("d", TY("MemDecl"), eqs(get("MemDecl", "name", V("d")), V("m"))), get("Decls", "mems", get("Ctx", "decls", cx))),
                       NONE(), "d", TY("MemDecl"), SOME(get("MemDecl", "word", V("d")))), "a member's word"))
    return out


# ------------------------------------------------------------------------------------------------ conditions
def cond_defs() -> list[dict]:
    cx = V("cx")
    out = []
    out.append(F("operandOf", [("cx", TY("Ctx")), ("v", TT("Val"))], TY("Operand"),
                 tcases("Val", V("v"), [
                     ("VRef", "r", TT("Ref"), call("refOperand", cx, V("r"))),
                     ("VStored", "x", TT("VStoredArgs"),
                      match(call("addressed", cx, tget("VStoredArgs", "r", V("x"))), inj("Operand", "absent"), "s", TY("Stored"),
                            match(call("cellOf", V("s"), tget("VStoredArgs", "fld", V("x"))), inj("Operand", "blank"), "t", S, inj("Operand", "text", V("t"))))),
                     ("VBlank", "u", UNIT, inj("Operand", "blank")),
                     ("VBound", "b", S,
                      match(named(lit("bnd_"), get("Host", "bounds", get("Ctx", "host", cx)), V("b"), I32), inj("Operand", "absent"), "n", I32,
                            inj("Operand", "bound", V("n"))))] +
                 [lat_val_case(match(get("Ctx", "now", cx), inj("Operand", "absent"), "t", S,
                                     ite(app(get("Host", "isBlank", get("Ctx", "host", cx)), V("t")), inj("Operand", "absent"), inj("Operand", "text", V("t")))),
                               lambda m: match(call("memWord", cx, m), inj("Operand", "absent"), "w", S,
                                                ite(app(get("Host", "isBlank", get("Ctx", "host", cx)), V("w")), inj("Operand", "absent"), inj("Operand", "text", V("w")))),
                               inj("Operand", "absent"))]),
                 "what a value of a rule comes to in this call"))
    out.append(F("isBlankOp", [("cx", TY("Ctx")), ("o", TY("Operand"))], B,
                 cases(f"{NS}.Operand", V("o"), [("text", "t", S, app(get("Host", "isBlank", get("Ctx", "host", cx)), V("t"))),
                                                  ("blank", "u", UNIT, TRUE)], default=FALSE), "an operand is blank"))
    out.append(F("sameOp", [("cx", TY("Ctx")), ("l", TY("Operand")), ("r", TY("Operand"))], B,
                 cases(f"{NS}.Operand", V("r"), [
                     ("blank", "u", UNIT, call("isBlankOp", cx, V("l"))),
                     ("text", "t", S, cases(f"{NS}.Operand", V("l"), [("text", "s", S, eqs(V("s"), V("t"))),
                                                                       ("blank", "u", UNIT, app(get("Host", "isBlank", get("Ctx", "host", cx)), V("t")))], default=FALSE)),
                     ("bound", "n", I32, cases(f"{NS}.Operand", V("l"), [("bound", "m", I32, call("eqZ", V("m"), V("n")))], default=FALSE))],
                       default=FALSE), "EQUALS: both sides are one text, or one side is blank and the other blank; a blank is a blank text"))
    out.append(F("exceedsOp", [("cx", TY("Ctx")), ("l", TY("Operand")), ("r", TY("Operand"))], B,
                 cases(f"{NS}.Operand", V("l"), [("text", "s", S, cases(f"{NS}.Operand", V("r"), [
                     ("bound", "n", I32, call("gtZ", app(get("Host", "length", get("Ctx", "host", cx)), V("s")), V("n")))], default=FALSE))], default=FALSE),
                 "EXCEEDS: a text's length is over a bound"))
    # the order of two instants: each side has a key (a text's through the host, now's already), and the first key is before the second; no key on a side, and it does not hold
    out.append(F("keyOfOp", [("cx", TY("Ctx")), ("o", TY("Operand"))], O(S),
                 cases(f"{NS}.Operand", V("o"), [("text", "t", S, app(get("Host", "instantKey", get("Ctx", "host", cx)), V("t"))), ("instant", "k", S, SOME(V("k")))], default=NONE()),
                 "the key of an operand: a text's, the host's; now's, given; none for blank, a bound or nothing"))
    out.append(F("precedesOp", [("cx", TY("Ctx")), ("l", TY("Operand")), ("r", TY("Operand"))], B,
                 match(call("keyOfOp", cx, V("l")), FALSE, "a", S, match(call("keyOfOp", cx, V("r")), FALSE, "b", S, call("beforeStr", V("a"), V("b")))),
                 "PRECEDES: both sides have a key and the first is before the second"))
    cx0 = cx
    # a string input over a bound (UAny): the inputs a named list covers, and whether one of them is a text over the bound
    prm_name = lambda k: prim("strings.concat", lst(lit("prm_"), get("ActDecl", "no", get("Ctx", "act", cx0)), lit("_"), prim("literals.printInt32", k)))
    out.append(F("itemCovers", [("cx", TY("Ctx")), ("i", TT("Ite")), ("k", I32)], B,
                 tcases("Ite", V("i"), [
                     ("ItFld", "x", TT("ItFldArgs"),
                      match(call("fieldWords", cx0, tget("ItFldArgs", "r", V("x")), tget("ItFldArgs", "fld", V("x"))), FALSE, "w", L(S),
                            match(nth(get("ActDecl", "ins", get("Ctx", "act", cx0)), V("k")), FALSE, "y", L(S), call("eqWords", V("w"), V("y"))))),
                     ("ItPrm", "x", TT("ItPrmArgs"), eqs(tget("ItPrmArgs", "prm", V("x")), prm_name(V("k"))))], default=FALSE),
                 "an item of a list covers the k-th input of the action: the field it names is spelled as that input, or it is the parameter of that input (an item that is itself a name was said by its own line's items)"))
    out.append(F("listCovers", [("cx", TY("Ctx")), ("n", S), ("k", I32)], B,
                 match(prim("lists.find", lam("d", TY("ListDecl"), eqs(get("ListDecl", "name", V("d")), V("n"))), get("Decls", "lists", get("Ctx", "decls", cx0))), FALSE, "d", TY("ListDecl"),
                       any_of(prim("lists.map", lam("i", TT("Ite"), call("itemCovers", cx0, V("i"), V("k"))), get("ListDecl", "items", V("d"))))),
                 "a named list covers the k-th input of the action"))
    out.append(F("anyExceeds", [("cx", TY("Ctx")), ("n", S), ("r", TY("Operand"))], B,
                 any_of(prim("lists.map", lam("k", I32, and_(call("listCovers", cx0, V("n"), V("k")),
                                                             match(nth(get("Ctx", "inputs", cx0), V("k")), FALSE, "i", TY("Input"),
                                                                   cases(f"{NS}.Input", V("i"), [("text", "t", S, call("exceedsOp", cx0, inj("Operand", "text", V("t")), V("r")))], default=FALSE)))),
                             indices(prim("lists.length", get("Ctx", "inputs", cx0))))),
                 "a string input of a named list's covering is a text over the bound"))
    out.append(F("anyHolds", [("cx", TY("Ctx")), ("u", TT("UCmp"))], B,
                 tcases("UCmp", V("u"), [("UAny", "x", TT("UAnyArgs"), tcases("Op", tget("UAnyArgs", "op", V("x")), [
                     ("OExc", "w", UNIT, call("anyExceeds", cx0, tget("UAnyArgs", "nmv", V("x")), call("operandOf", cx0, tget("UAnyArgs", "val", V("x"))))),
                     ("ONexc", "w", UNIT, not_(call("anyExceeds", cx0, tget("UAnyArgs", "nmv", V("x")), call("operandOf", cx0, tget("UAnyArgs", "val", V("x"))))))], default=FALSE))],
                       default=FALSE),
                 "a comparison of any input of a named list: one of them exceeds a bound (EXCEEDS), or none does (DOES NOT EXCEED)"))
    out.append(F("cmpHolds", [("cx", TY("Ctx")), ("c", TT("Cmp"))], B,
                 tcases("Cmp", V("c"), [("CmpOf", "x", TT("CmpOfArgs"), let(
                     [("l", call("operandOf", cx, tget("CmpOfArgs", "val", V("x")))), ("r", call("operandOf", cx, tget("CmpOfArgs", "val2", V("x"))))],
                     tcases("Op", tget("CmpOfArgs", "op", V("x")), [
                         ("OEq", "u", UNIT, call("sameOp", cx, V("l"), V("r"))),
                         ("ONeq", "u", UNIT, not_(call("sameOp", cx, V("l"), V("r")))),
                         ("OExc", "u", UNIT, call("exceedsOp", cx, V("l"), V("r"))),
                         ("ONexc", "u", UNIT, not_(call("exceedsOp", cx, V("l"), V("r")))),
                         ("OPre", "u", UNIT, call("precedesOp", cx, V("l"), V("r"))),
                         ("ONpre", "u", UNIT, not_(call("precedesOp", cx, V("l"), V("r"))))] + new_op_cases(FALSE))))] + [("CLat", "x", TT("UCmp"), call("anyHolds", cx, V("x")))]),
                 "a comparison of a rule holds"))
    out.append(F("existsFor", [("cx", TY("Ctx")), ("r", S), ("ref", TT("Ref"))], B,
                 cases(f"{NS}.Operand", call("refOperand", cx, V("ref")), [
                     ("text", "t", S, match(call("storedFor", cx, V("r"), V("t")), FALSE, "s", TY("Stored"), TRUE))], default=FALSE),
                 "a record of r exists for the key the reference names"))
    out.append(F("nameHolds", [("cx", TY("Ctx")), ("n", S)], B,
                 match(prim("lists.find", lam("v", TY("NameVal"), eqs(get("NameVal", "name", V("v")), V("n"))), get("Ctx", "names", cx)), FALSE, "v", TY("NameVal"), get("NameVal", "holds", V("v"))),
                 "a name holds on the call: the first entry of the call's table of names that says it; a name the table has not (no line above defines it) holds nowhere"))
    out.append(F("foundHolds", [("cx", TY("Ctx")), ("n", S), ("r", TT("Ref"))], B,
                 match(prim("lists.find", lam("v", TY("NameVal"), eqs(get("NameVal", "name", V("v")), V("n"))), get("Ctx", "names", cx)), FALSE, "v", TY("NameVal"),
                       and_(call("existsFor", cx, get("NameVal", "rec", V("v")), V("r")), get("NameVal", "holds", V("v")))),
                 "a record found by its id and a name: the record of the name's kind the id names is there, and it is what the name says (the name's own value on the record the call names, which the check holds to be the one the id names)"))
    # a condition is its parts under one joiner (unit `spec-first: a condition is its parts under one joiner, and the proofs open the part`): one function for each thing asked of
    # a part, and what a condition is asked is a fold of that over its parts
    out.append(F("condParts", [("c", TT("Cond"))], L(TT("Prt")),
                 tcases("Cond", V("c"), [
                     ("COne", "p", TT("Prt"), lst(V("p"))),
                     ("CAnd", "x", TT("CAndArgs"), prim("lists.concat2", lst(tget("CAndArgs", "prt", V("x"))),
                                                         prim("lists.map", lam("y", TT("PrtA"), tcases("PrtA", V("y"), [("PrtAOf", "p", TT("Prt"), V("p"))])), tget("CAndArgs", "prta", V("x"))))),
                     ("COr", "x", TT("COrArgs"), prim("lists.concat2", lst(tget("COrArgs", "prt", V("x"))),
                                                      prim("lists.map", lam("y", TT("PrtO"), tcases("PrtO", V("y"), [("PrtOOf", "p", TT("Prt"), V("p"))])), tget("COrArgs", "prto", V("x")))))]),
                 "the parts of a condition, in the order the rule says them"))
    out.append(F("partHolds", [("cx", TY("Ctx")), ("p", TT("Prt"))], B,
                 tcases("Prt", V("p"), [
                     ("PCmp", "m", TT("Cmp"), call("cmpHolds", cx, V("m"))),
                     ("PEx", "x", TT("PExArgs"), call("existsFor", cx, tget("PExArgs", "r", V("x")), tget("PExArgs", "ref", V("x")))),
                     ("PNoEx", "x", TT("PNoExArgs"), not_(call("existsFor", cx, tget("PNoExArgs", "r", V("x")), tget("PNoExArgs", "ref", V("x"))))),
                     ("PU", "u", TT("UPrt"), tcases("UPrt", V("u"), [
                         ("UIs", "x", TT("UIsArgs"), call("nameHolds", cx, tget("UIsArgs", "nmv", V("x")))),
                         ("UIsNot", "x", TT("UIsNotArgs"), not_(call("nameHolds", cx, tget("UIsNotArgs", "nmv", V("x"))))),
                         ("UFound", "x", TT("UFoundArgs"), tcases("Qn", tget("UFoundArgs", "qn", V("x")), [
                             ("QnA", "w", UNIT, call("foundHolds", cx, tget("UFoundArgs", "nmv", V("x")), tget("UFoundArgs", "ref", V("x")))),
                             ("QnNo", "w", UNIT, not_(call("foundHolds", cx, tget("UFoundArgs", "nmv", V("x")), tget("UFoundArgs", "ref", V("x")))))], default=FALSE))], default=FALSE))]),
                 "a part of a rule's condition holds; a name a Term line defines holds where the record is what the name says (the call's own table of names), a part no run gives a meaning yet holds nowhere"))
    part_holds = lambda: lam("p", TT("Prt"), call("partHolds", cx, V("p")))
    out.append(F("condHolds", [("cx", TY("Ctx")), ("c", TT("Cond"))], B,
                 tcases("Cond", V("c"), [
                     ("COne", "p", TT("Prt"), call("partHolds", cx, V("p"))),
                     ("CAnd", "x", TT("CAndArgs"), all_of(prim("lists.map", part_holds(), call("condParts", V("c"))))),
                     ("COr", "x", TT("COrArgs"), any_of(prim("lists.map", part_holds(), call("condParts", V("c")))))]),
                 "a condition of a rule holds: its one part, every part under AND, a part under OR"))
    return out


def names_defs() -> list[dict]:
    """The names a Term line defines, worked out for one call in one pass down the page's lines: each from its own parts and the names above it (unit `spec-first: [Revoke] of
    Credential has its meaning, and both theorems are said of it`, step 5)."""
    out = []
    cx0 = V("cx")
    out.append(F("withNames", [("cx", TY("Ctx")), ("ns", L(TY("NameVal")))], TY("Ctx"),
                 rec("Ctx", host=get("Ctx", "host", cx0), decls=get("Ctx", "decls", cx0), rules=get("Ctx", "rules", cx0), act=get("Ctx", "act", cx0), inputs=get("Ctx", "inputs", cx0),
                     store=get("Ctx", "store", cx0), allocated=get("Ctx", "allocated", cx0), now=get("Ctx", "now", cx0), names=V("ns")),
                 "the call's reading with the table of names put in"))
    here, body = V("here"), V("b")
    entry = rec("NameVal", name=get("NameDef", "name", V("nd")), rec=get("NameDef", "rec", V("nd")), holds=ite(get("DefParts", "andJoin", body), all_of(prim("lists.map", lam("p", TT("Prt"), call("partHolds", here, V("p"))), get("DefParts", "parts", body))),
                                                                             any_of(prim("lists.map", lam("p", TT("Prt"), call("partHolds", here, V("p"))), get("DefParts", "parts", body)))))
    step = lam("acc", L(TY("NameVal")), lam("nd", TY("NameDef"), let([("here", call("withNames", cx0, V("acc"))), ("b", get("NameDef", "body", V("nd")))],
                                                                    prim("lists.concat2", V("acc"), lst(entry)))))
    out.append(F("nameTable", [("cx", TY("Ctx")), ("ls", L(TT("Line")))], L(TY("NameVal")), prim("lists.foldl", step, lst(), call("definedLines", V("ls"))),
                 "the names the page defines, worked out in one pass down its lines: each name from its own parts, read of the record the call names and of now, and the names above it"))
    return out


def definition_defs() -> list[dict]:
    """A name a Term line defines by a condition (unit `spec-first: a name a Term line defines by a condition is read as that condition`, step 6): one function from the
    name to its parts, each as the part of a rule's condition it is, so that what reads a condition after sees no form of its own for a definition. No run asks it yet:
    `the task is removed` and `an effective-active credential EXISTS` have no meaning before Credential's and Task's own units."""
    out = []
    out.append(F("definedVal", [("r", S), ("v", TT("DVal"))], TT("Val"),
                 tcases("DVal", V("v"), [
                     ("DvBlank", "u", S, tinj("Val", "VBlank")),
                     ("DvMem", "x", TT("DvMemArgs"), tinj("Val", "VLat", tinj("UVal", "UMember", tget("DvMemArgs", "mem", V("x"))))),
                     ("DvBnd", "x", TT("DvBndArgs"), tinj("Val", "VBound", tget("DvBndArgs", "bnd", V("x")))),
                     ("DvFld", "x", TT("DvFldArgs"), tinj("Val", "VStored", trec("VStoredArgs", r=V("r"), fld=tget("DvFldArgs", "fld", V("x")))))]),
                 "the value a definition's comparison names, as a rule's value"))
    field = lambda r, f: tinj("Val", "VStored", trec("VStoredArgs", r=r, fld=f))
    window = lambda op, x: tinj("Prt", "PCmp", tinj("Cmp", "CmpOf", trec("CmpOfArgs", val=tinj("Val", "VLat", tinj("UVal", "UNow")), op=tinj("Op", op),
                                                                      val2=field(tget("DpPreArgs", "r", x), tget("DpPreArgs", "fld", x)))))
    out.append(F("definedPart", [("p", TT("DPrt"))], TT("Prt"),
                 tcases("DPrt", V("p"), [
                     ("DpCmp", "x", TT("DpCmpArgs"), tinj("Prt", "PCmp", tinj("Cmp", "CmpOf", trec(
                         "CmpOfArgs", val=field(tget("DpCmpArgs", "r", V("x")), tget("DpCmpArgs", "fld", V("x"))), op=tget("DpCmpArgs", "op", V("x")),
                         val2=call("definedVal", tget("DpCmpArgs", "r", V("x")), tget("DpCmpArgs", "dval", V("x"))))))),
                     ("DpPre", "x", TT("DpPreArgs"), window("OPre", V("x"))),
                     ("DpNpre", "x", TT("DpNpreArgs"), tinj("Prt", "PCmp", tinj("Cmp", "CmpOf", trec(
                         "CmpOfArgs", val=tinj("Val", "VLat", tinj("UVal", "UNow")), op=tinj("Op", "ONpre"),
                         val2=field(tget("DpNpreArgs", "r", V("x")), tget("DpNpreArgs", "fld", V("x"))))))),
                     ("DpIs", "x", TT("DpIsArgs"), tinj("Prt", "PU", tinj("UPrt", "UIs", trec("UIsArgs", r=tget("DpIsArgs", "r", V("x")), nmv=tget("DpIsArgs", "nmv", V("x")))))),
                     ("DpIsNot", "x", TT("DpIsNotArgs"), tinj("Prt", "PU", tinj("UPrt", "UIsNot", trec("UIsNotArgs", r=tget("DpIsNotArgs", "r", V("x")),
                                                                                                      nmv=tget("DpIsNotArgs", "nmv", V("x"))))))]),
                 "one part of a definition, as a part of a rule's condition: `whose expiry instant EQUALS blank` a comparison of the stored field (CmpOf), `now PRECEDES its expiry instant` the "
                 "same of an instant (OPre, ONpre), `that is live` a named condition of the record (UIs, UIsNot)"))
    parts = lambda xs: prim("lists.map", lam("p", TT("DPrt"), call("definedPart", V("p"))), xs)
    out.append(F("definedBody", [("c", TT("Dcn"))], TY("DefParts"),
                 tcases("Dcn", V("c"), [
                     ("DcOne", "x", TT("DcOneArgs"), rec("DefParts", andJoin=TRUE, parts=lst(call("definedPart", tget("DcOneArgs", "dprt", V("x")))))),
                     ("DcAnd", "x", TT("DcAndArgs"), rec("DefParts", andJoin=TRUE, parts=parts(tget("DcAndArgs", "dprt", V("x"))))),
                     ("DcOr", "x", TT("DcOrArgs"), rec("DefParts", andJoin=FALSE, parts=parts(tget("DcOrArgs", "dprt", V("x")))))]),
                 "the parts of a definition's condition and the joiner they are under"))
    here = lambda nm, c: ite(eqs(nm, V("n")), lst(call("definedBody", c)), lst())
    out.append(F("definitionOf", [("ls", L(TT("Line"))), ("n", S)], O(TY("DefParts")),
                 prim("lists.head", prim("lists.bind", V("ls"), lam("l", TT("Line"), tcases("Line", V("l"), [
                     ("LDef", "d", TT("Def"), tcases("Def", V("d"), [
                         ("DefOne", "x", TT("DefOneArgs"), here(tget("DefOneArgs", "nmv", V("x")), tget("DefOneArgs", "dcn", V("x")))),
                         ("DefAll", "x", TT("DefAllArgs"), here(tget("DefAllArgs", "nmv", V("x")), tget("DefAllArgs", "dcn", V("x")))),
                         ("DefAllOf", "x", TT("DefAllOfArgs"), here(tget("DefAllOfArgs", "nmv", V("x")), tget("DefAllOfArgs", "dcn", V("x"))))]))],
                     default=lst())))),
                 "the definition a Term line gives a name (the name is the constant the rules say it by), none where no line defines it"))
    # the lines that define a name, in the order of the page (a name is worked out from its own parts and the names above it)
    at_line = lambda nm, r, c: lst(rec("NameDef", name=nm, rec=r, body=call("definedBody", c)))
    out.append(F("definedLines", [("ls", L(TT("Line")))], L(TY("NameDef")),
                 prim("lists.bind", V("ls"), lam("l", TT("Line"), tcases("Line", V("l"), [
                     ("LDef", "d", TT("Def"), tcases("Def", V("d"), [
                         ("DefOne", "x", TT("DefOneArgs"), at_line(tget("DefOneArgs", "nmv", V("x")), tget("DefOneArgs", "r", V("x")), tget("DefOneArgs", "dcn", V("x")))),
                         ("DefAll", "x", TT("DefAllArgs"), at_line(tget("DefAllArgs", "nmv", V("x")), tget("DefAllArgs", "r", V("x")), tget("DefAllArgs", "dcn", V("x")))),
                         ("DefAllOf", "x", TT("DefAllOfArgs"), at_line(tget("DefAllOfArgs", "nmv", V("x")), tget("DefAllOfArgs", "r", V("x")), tget("DefAllOfArgs", "dcn", V("x"))))]))],
                     default=lst()))),
                 "the names the Term lines define, each with its condition, in the order of the page"))
    out.append(F("nameRecs", [("ls", L(TT("Line")))], L(TY("NameRec")),
                 prim("lists.map", lam("nd", TY("NameDef"), rec("NameRec", name=get("NameDef", "name", V("nd")), rec=get("NameDef", "rec", V("nd")))), call("definedLines", V("ls"))),
                 "the names the Term lines define, each with the record it is said of"))
    out.append(F("partLeans", [("p", TT("Prt"))], L(S),
                 tcases("Prt", V("p"), [("PU", "u", TT("UPrt"), tcases("UPrt", V("u"), [
                     ("UIs", "x", TT("UIsArgs"), lst(tget("UIsArgs", "nmv", V("x")))), ("UIsNot", "x", TT("UIsNotArgs"), lst(tget("UIsNotArgs", "nmv", V("x"))))], default=lst()))],
                       default=lst()),
                 "the name a part of a condition says the record is (or is not)"))
    val_recs = lambda v_: tcases("Val", v_, [("VStored", "x", TT("VStoredArgs"), lst(tget("VStoredArgs", "r", V("x"))))], default=lst())
    out.append(F("partRecs", [("p", TT("Prt"))], L(S),
                 tcases("Prt", V("p"), [
                     ("PCmp", "m", TT("Cmp"), tcases("Cmp", V("m"), [("CmpOf", "x", TT("CmpOfArgs"), prim("lists.concat2", val_recs(tget("CmpOfArgs", "val", V("x"))), val_recs(tget("CmpOfArgs", "val2", V("x")))))], default=lst())),
                     ("PU", "u", TT("UPrt"), tcases("UPrt", V("u"), [
                         ("UIs", "x", TT("UIsArgs"), lst(tget("UIsArgs", "r", V("x")))), ("UIsNot", "x", TT("UIsNotArgs"), lst(tget("UIsNotArgs", "r", V("x"))))], default=lst()))],
                       default=lst()),
                 "the records a part of a definition is said of"))
    out.append(F("nameOf", [("nrs", L(TY("NameRec"))), ("n", S), ("r", S)], B,
                 any_of(prim("lists.map", lam("nr", TY("NameRec"), and_(eqs(get("NameRec", "name", V("nr")), V("n")), eqs(get("NameRec", "rec", V("nr")), V("r")))), V("nrs"))),
                 "a line defines the name, and of this record"))
    parts = get("DefParts", "parts", get("NameDef", "body", V("nd")))
    out.append(F("saidNames", [("ls", L(TT("Line")))], L(S),
                 prim("lists.concat2", prim("lists.map", lam("nr", TY("NameRec"), get("NameRec", "name", V("nr"))), call("nameRecs", V("ls"))),
                      prim("lists.bind", V("ls"), lam("l", TT("Line"), tcases("Line", V("l"), [("LList", "x", TT("LListArgs"), lst(tget("LListArgs", "nmv", V("x"))))], default=lst())))),
                 "the names the Term lines say, by a condition or as a list, each as often as a line says it"))
    out.append(F("saidOnce", [("ls", L(TT("Line"))), ("n", S)], B,
                 call("eqZ", prim("lists.length", prim("lists.filter", lam("m", S, eqs(V("m"), V("n"))), call("saidNames", V("ls")))), num(1)),
                 "one line alone says the name"))
    once = call("saidOnce", V("ls"), get("NameDef", "name", V("nd")))
    own = all_of(prim("lists.map", lam("r", S, eqs(V("r"), get("NameDef", "rec", V("nd")))), prim("lists.bind", parts, lam("p", TT("Prt"), call("partRecs", V("p"))))))
    above = all_of(prim("lists.map", lam("m", S, and_(call("nameOf", call("nameRecs", V("ls")), V("m"), get("NameDef", "rec", V("nd"))), any_of(prim("lists.map", lam("k", S, eqs(V("k"), V("m"))), V("acc"))))),
                        prim("lists.bind", parts, lam("p", TT("Prt"), call("partLeans", V("p"))))))
    out.append(F("okNames", [("ls", L(TT("Line")))], L(S),
                 prim("lists.foldl", lam("acc", L(S), lam("nd", TY("NameDef"),
                      ite(and_(and_(once, own), above), prim("lists.concat2", V("acc"), lst(get("NameDef", "name", V("nd")))), V("acc")))),
                      lst(), call("definedLines", V("ls"))),
                 "the names that are read: a name one line alone defines, each of whose parts is said of the line's own record and leans only on names of that record an earlier line of the page defines and that are read themselves "
                 "(a name two lines define, one that reads another record, one that leans on itself, on a line below its own or on a name no line defines is not)"))
    # the names a Term line says as a list (step 7): each line's items, a name whose own line lists more said by that line's items. A line is read where it alone says its name and each name among its
    # items is one a line above lists and that is read itself; a line that is not read is no list, so a rule that says its name has no meaning (form-without-a-meaning). The line by itself is no fault:
    # a page lists calls in the same form (Party Identity's reasoned action: an admitted suspend, an admitted reinstate OR an admitted close), and no comparison of an input leans on those
    items_of = lambda acc, n: match(prim("lists.find", lam("d", TY("ListDecl"), eqs(get("ListDecl", "name", V("d")), n)), acc), lst(), "d", TY("ListDecl"), get("ListDecl", "items", V("d")))
    flat = lambda acc, is_: prim("lists.bind", is_, lam("i", TT("Ite"), tcases("Ite", V("i"), [("ItNmv", "m", S, items_of(acc, V("m")))], default=lst(V("i")))))
    listed = lambda acc, i_: tcases("Ite", i_, [("ItNmv", "m", S, any_of(prim("lists.map", lam("d", TY("ListDecl"), eqs(get("ListDecl", "name", V("d")), V("m"))), acc)))], default=TRUE)
    out.append(F("listsOf", [("ls", L(TT("Line")))], L(TY("ListDecl")),
                 prim("lists.foldl", lam("acc", L(TY("ListDecl")), lam("l", TT("Line"), tcases("Line", V("l"), [
                     ("LList", "x", TT("LListArgs"), ite(and_(call("saidOnce", V("ls"), tget("LListArgs", "nmv", V("x"))), all_of(prim("lists.map", lam("i", TT("Ite"), listed(V("acc"), V("i"))), tget("LListArgs", "ite", V("x"))))),
                         prim("lists.concat2", V("acc"), lst(rec("ListDecl", name=tget("LListArgs", "nmv", V("x")), items=flat(V("acc"), tget("LListArgs", "ite", V("x")))))), V("acc")))],
                     default=V("acc")))), lst(), V("ls")),
                 "the names the Term lines say as a list that are read, each with its items, in the order of the page (a name two lines say, and one that leans on a name no line above lists, is not)"))
    return out


# ------------------------------------------------------------------------------------------------ the call
def run_defs() -> list[dict]:
    cx = V("cx")
    act = lambda: get("Ctx", "act", cx)
    out = []
    # the rules of one call the action has, each with its condition (or none) and its one effect
    out.append(F("actionRules", [("cx", TY("Ctx"))], L(TT("RDoArgs")),
                 prim("lists.bind", get("Ctx", "rules", cx), lam("r", TT("Rule"), tcases("Rule", V("r"), [
                     ("PRun", "u", TT("Run"), tcases("Run", V("u"), [
                         ("RDo", "x", TT("RDoArgs"), ite(eqs(tget("RDoArgs", "a", V("x")), get("ActDecl", "name", act())), lst(V("x")), lst()))],
                                                 default=lst()))], default=lst()))),
                 "the rules of one call the action has"))
    # the refusal a rule gives, where its effect is a refusal
    out.append(F("refusalWord", [("x", TT("RDoArgs"))], O(S),
                 tcases("Eff", tget("RDoArgs", "eff", V("x")), [("ERefuse", "w", S, SOME(V("w")))], default=NONE()),
                 "the refusal a rule of one call gives, where its effect is one"))
    out.append(F("refusalWordOf", [("x", TT("RDoArgs"))], S,
                 match(call("refusalWord", V("x")), lit(""), "w", S, V("w")),
                 "the refusal a refusal rule gives (a rule that gives none says none)"))
    out.append(F("refusalRules", [("cx", TY("Ctx"))], L(TT("RDoArgs")),
                 prim("lists.filter", lam("x", TT("RDoArgs"), not_(prim("optionals.isNone", call("refusalWord", V("x"))))), call("actionRules", cx)),
                 "the refusal rules of the action"))
    # the comparisons of a condition that name an answer: the one a rule is, and each side of an OR (where it holds the rule does); a comparison
    # under AND names nothing, for the rule holds only where a second thing does too (Input 8, Input 10). An EXISTS is no comparison: it names none.
    out.append(F("partNameCmps", [("p", TT("Prt"))], L(TT("Cmp")),
                 tcases("Prt", V("p"), [("PCmp", "m", TT("Cmp"), lst(V("m")))], default=lst()),
                 "the comparison a part names an answer by: its own, where it is one"))
    out.append(F("nameCmps", [("c", TT("Cond"))], L(TT("Cmp")),
                 tcases("Cond", V("c"), [
                     ("COne", "p", TT("Prt"), call("partNameCmps", V("p"))),
                     ("COr", "x", TT("COrArgs"), prim("lists.bind", call("condParts", V("c")), lam("p", TT("Prt"), call("partNameCmps", V("p")))))],
                       default=lst()), "the comparisons a condition names an answer by: the one comparison of a rule, each side of an OR; none under AND"))
    out.append(F("cndNameCmps", [("k", TT("Cnd"))], L(TT("Cmp")),
                 tcases("Cnd", V("k"), [("CNone", "u", UNIT, lst()), ("CIf", "c", TT("Cond"), call("nameCmps", V("c")))]),
                 "the comparisons a rule's condition names an answer by: none where it has none"))
    out.append(F("cndHolds", [("cx", TY("Ctx")), ("k", TT("Cnd"))], B,
                 tcases("Cnd", V("k"), [("CNone", "u", UNIT, TRUE), ("CIf", "c", TT("Cond"), call("condHolds", cx, V("c")))]),
                 "a rule's condition holds: it has none, or the one it has holds"))
    # does a comparison say of the input `n`: (blank) it equals blank, (cap) it exceeds a bound
    out.append(F("cmpSays", [("c", TT("Cmp")), ("n", S), ("blank", B)], B,
                 tcases("Cmp", V("c"), [("CmpOf", "x", TT("CmpOfArgs"),
                                         and_(tcases("Val", tget("CmpOfArgs", "val", V("x")), [
                                             ("VRef", "r", TT("Ref"), eqs(call("refName", V("r")), V("n")))], default=FALSE),
                                              tcases("Op", tget("CmpOfArgs", "op", V("x")), [
                                                  ("OEq", "u", UNIT, and_(V("blank"), tcases("Val", tget("CmpOfArgs", "val2", V("x")), [("VBlank", "w", UNIT, TRUE)], default=FALSE))),
                                                  ("OExc", "u", UNIT, and_(not_(V("blank")), tcases("Val", tget("CmpOfArgs", "val2", V("x")), [("VBound", "w", S, TRUE)], default=FALSE)))],
                                                    default=FALSE)))] + new_cmp_cases(FALSE)),
                 "a comparison says of the input `n` that it equals blank (blank), or that it exceeds a bound"))
    out.append(F("named", [("cx", TY("Ctx")), ("n", S), ("blank", B)], B,
                 any_of(prim("lists.map", lam("c", TT("Cmp"), call("cmpSays", V("c"), V("n"), V("blank"))),
                             prim("lists.bind", call("refusalRules", cx), lam("x", TT("RDoArgs"), call("cndNameCmps", tget("RDoArgs", "cnd", V("x"))))))),
                 "a refusal rule of the action names an answer for the input `n` blank (blank), or over its bound (Input 8, Input 10)"))
    # the contract's refusals
    out.append(F("optionalAt", [("cx", TY("Ctx")), ("k", I32)], B,
                 match(nth(get("ActDecl", "opts", get("Ctx", "act", cx)), V("k")), FALSE, "o", B, V("o")),
                 "the k-th input of the action is marked optional in its declaration (Execution Contract Input 8 speaks of the others alone)"))
    nm = lambda: prim("strings.concat", lst(lit("inp_"), get("ActDecl", "no", act()), lit("_"), prim("literals.printInt32", V("k"))))
    per_input = lambda body: any_of(prim("lists.zipWith", lam("k", I32, lam("i", TY("Input"), body)),
                                         indices(prim("lists.length", get("Ctx", "inputs", cx))), get("Ctx", "inputs", cx)))
    host = lambda: get("Ctx", "host", cx)
    out.append(F("contractRefuses", [("cx", TY("Ctx"))], B,
                 per_input(cases(f"{NS}.Input", V("i"), [
                     ("notText", "u", UNIT, TRUE),
                     ("leftOut", "u", UNIT, and_(not_(call("optionalAt", cx, V("k"))), not_(call("named", cx, nm(), TRUE)))),
                     ("text", "t", S, or_(or_(app(get("Host", "isMalformed", host()), V("t")),
                                              and_(and_(call("oneBound", cx), not_(call("named", cx, nm(), FALSE))),
                                                   match(prim("lists.head", get("Host", "bounds", host())), FALSE, "cap", I32,
                                                         call("gtZ", app(get("Host", "length", host()), V("t")), V("cap"))))),
                                          and_(and_(app(get("Host", "isBlank", host()), V("t")), not_(call("optionalAt", cx, V("k")))), not_(call("named", cx, nm(), TRUE)))))])),
                 "Input 3 and Input 10: an input is no string or is malformed, or over the page's one bound with no rule naming an answer for it; "
                 "Input 8: an input, left out or a text the host calls blank, that the signature does not mark optional, with no rule naming an answer for it"))
    return out


def run2_defs() -> list[dict]:
    cx = V("cx")
    act = lambda: get("Ctx", "act", cx)
    host = lambda: get("Ctx", "host", cx)
    out = []
    out.append(F("oneBound", [("cx", TY("Ctx"))], B, call("eqZ", prim("lists.length", get("Decls", "bounds", get("Ctx", "decls", cx))), num(1)),
                 "the page declares exactly one bound, by its own Term bounds lines (not by how many the host hands over): the cap an input is held to where no rule says (a page of more is not guessed at)"))
    inp_name = lambda k: prim("strings.concat", lst(lit("inp_"), get("ActDecl", "no", act()), lit("_"), prim("literals.printInt32", k)))
    inputs = lambda: get("Ctx", "inputs", cx)
    out.append(F("overCap", [("cx", TY("Ctx")), ("n", S), ("t", S)], B,
                 or_(and_(call("oneBound", cx), match(prim("lists.head", get("Host", "bounds", host())), FALSE, "cap", I32,
                                                       call("gtZ", app(get("Host", "length", host()), V("t")), V("cap")))),
                     any_of(prim("lists.map", lam("c", TT("Cmp"), and_(call("cmpSays", V("c"), V("n"), FALSE), call("cmpHolds", cx, V("c")))),
                                 prim("lists.bind", call("refusalRules", cx), lam("x", TT("RDoArgs"), call("cndNameCmps", tget("RDoArgs", "cnd", V("x")))))))),
                 "a text is over the cap of the input n: over the page's one bound, or a refusal rule of the action says the input exceeds a bound and does"))
    out.append(F("inputBad", [("cx", TY("Ctx")), ("n", S), ("i", TY("Input"))], B,
                 cases(f"{NS}.Input", V("i"), [("notText", "u", UNIT, TRUE), ("leftOut", "u", UNIT, FALSE),
                                               ("text", "t", S, or_(app(get("Host", "isMalformed", host()), V("t")), call("overCap", cx, V("n"), V("t"))))]),
                 "an input is no string, is malformed, or is over its cap (Execution Contract Input 3, Input 10); an input left out is none of the three, it is blank"))
    out.append(F("refBad", [("cx", TY("Ctx")), ("r", TT("Ref"))], B,
                 match(call("inputOf", cx, call("refName", V("r"))), FALSE, "i", TY("Input"), call("inputBad", cx, call("refName", V("r")), V("i"))),
                 "the input a reference names is bad"))
    out.append(F("keyIndex", [("cx", TY("Ctx")), ("r", S)], O(I32),
                 match(call("keyField", cx, V("r")), NONE(), "kf", S,
                       match(call("fieldWords", cx, V("r"), V("kf")), NONE(), "w", L(S),
                             prim("lists.find", lam("k", I32, match(nth(get("ActDecl", "ins", act()), V("k")), FALSE, "x", L(S), call("eqWords", V("x"), V("w")))),
                                  indices(prim("lists.length", get("ActDecl", "ins", act())))))),
                 "the place of the input that names the record r by its key"))
    out.append(F("keyBad", [("cx", TY("Ctx")), ("r", S)], B,
                 match(call("keyIndex", cx, V("r")), FALSE, "k", I32,
                       match(nth(inputs(), V("k")), FALSE, "i", TY("Input"), call("inputBad", cx, inp_name(V("k")), V("i")))),
                 "the input that names the record r by its key is bad: no string, malformed or over its cap"))
    val_bad = lambda v: tcases("Val", v, [("VStored", "x", TT("VStoredArgs"), call("keyBad", cx, tget("VStoredArgs", "r", V("x"))))], default=FALSE)
    out.append(F("cmpBad", [("cx", TY("Ctx")), ("m", TT("Cmp"))], B,
                 tcases("Cmp", V("m"), [("CmpOf", "x", TT("CmpOfArgs"), or_(val_bad(tget("CmpOfArgs", "val", V("x"))), val_bad(tget("CmpOfArgs", "val2", V("x")))))] + new_cmp_cases(FALSE)),
                 "a comparison reads a field of the record the call names, by an input that is bad"))
    out.append(F("partBad", [("cx", TY("Ctx")), ("p", TT("Prt"))], B,
                 tcases("Prt", V("p"), [
                     ("PCmp", "m", TT("Cmp"), call("cmpBad", cx, V("m"))),
                     ("PEx", "x", TT("PExArgs"), call("refBad", cx, tget("PExArgs", "ref", V("x")))),
                     ("PNoEx", "x", TT("PNoExArgs"), call("refBad", cx, tget("PNoExArgs", "ref", V("x")))),
                     ("PU", "u", TT("UPrt"), tcases("UPrt", V("u"), [("UIs", "x", TT("UIsArgs"), call("keyBad", cx, tget("UIsArgs", "r", V("x")))),
                                                                     ("UIsNot", "x", TT("UIsNotArgs"), call("keyBad", cx, tget("UIsNotArgs", "r", V("x")))),
                                                                     ("UFound", "x", TT("UFoundArgs"), call("refBad", cx, tget("UFoundArgs", "ref", V("x"))))], default=FALSE))]),
                 "a part is decided on the record the call names (EXISTS for an input, a field of the record read) by an input that is bad (Refusal 2)"))
    out.append(F("condBad", [("cx", TY("Ctx")), ("c", TT("Cond"))], B,
                 any_of(prim("lists.map", lam("p", TT("Prt"), call("partBad", cx, V("p"))), call("condParts", V("c")))),
                 "a part of a condition is decided by an input that is bad (Refusal 2)"))
    # a condition holds and is decided: a side of an OR that is decided on the record by a bad input is put aside, and the others still count (Refusal 2);
    # under AND, or alone, the whole is decided where no part of it is put aside
    out.append(F("condHeld", [("cx", TY("Ctx")), ("c", TT("Cond"))], B,
                 tcases("Cond", V("c"), [
                     ("COr", "x", TT("COrArgs"),
                      any_of(prim("lists.map", lam("p", TT("Prt"), and_(call("partHolds", cx, V("p")), not_(call("partBad", cx, V("p"))))), call("condParts", V("c")))))],
                       default=and_(call("condHolds", cx, V("c")), not_(call("condBad", cx, V("c"))))),
                 "a condition holds, and is decided: a part of an OR, by an input that is bad, is put aside, and a part that is not still counts; under AND the whole is decided where no part is put aside (Refusal 2)"))
    out.append(F("cndHeld", [("cx", TY("Ctx")), ("k", TT("Cnd"))], B,
                 tcases("Cnd", V("k"), [("CNone", "u", UNIT, TRUE), ("CIf", "c", TT("Cond"), call("condHeld", cx, V("c")))]),
                 "a rule's condition holds and is decided: it has none, or the one it has does (Refusal 2)"))
    # the refuses line, in order
    out.append(F("refusalHolds", [("cx", TY("Ctx")), ("n", S)], B,
                 any_of(prim("lists.map", lam("x", TT("RDoArgs"),
                                              and_(eqs(call("refusalWordOf", V("x")), V("n")),
                                                   call("cndHeld", cx, tget("RDoArgs", "cnd", V("x"))))),
                             call("refusalRules", cx))),
                 "a rule of the action gives this refusal and its condition holds and is decided (Refusal 2)"))
    out.append(F("holdsAt", [("cx", TY("Ctx")), ("j", I32)], B,
                 or_(call("refusalHolds", cx, prim("strings.concat", lst(lit("rfs_"), get("ActDecl", "no", act()), lit("_"), prim("literals.printInt32", V("j"))))),
                     and_(match(nth(get("ActDecl", "refuses", act()), V("j")), FALSE, "w", S, eqs(V("w"), lit("invalid-request"))), call("contractRefuses", cx))),
                 "the refusal at the j-th place of the refuses line holds: a rule gives it, or it is invalid-request and the contract refuses (Refusal 1, Input 8)"))
    out.append(F("refusalOf", [("cx", TY("Ctx"))], O(S),
                 match(prim("lists.find", lam("j", I32, call("holdsAt", cx, V("j"))), indices(prim("lists.length", get("ActDecl", "refuses", act())))),
                       NONE(), "j", I32, nth(get("ActDecl", "refuses", act()), V("j"))),
                 "the first refusal on the refuses line that holds, each at its own place"))
    # the effects
    out.append(F("operandText", [("o", TY("Operand"))], O(S),
                 cases(f"{NS}.Operand", V("o"), [("text", "t", S, SOME(V("t")))], default=NONE()), "an operand that is a text"))
    out.append(F("operandSet", [("cx", TY("Ctx")), ("o", TY("Operand"))], O(S),
                 cases(f"{NS}.Operand", V("o"), [("text", "t", S, ite(app(get("Host", "isBlank", get("Ctx", "host", cx)), V("t")), NONE(), SOME(V("t"))))], default=NONE()),
                 "an operand that is a text and not blank: what a field is set to (blank, in a text or left out, is nothing)"))
    out.append(F("replaceCell", [("cs", L(TY("Cell"))), ("f", S), ("v", S)], L(TY("Cell")),
                 ite(any_of(prim("lists.map", lam("c", TY("Cell"), eqs(get("Cell", "name", V("c")), V("f"))), V("cs"))),
                     prim("lists.map", lam("c", TY("Cell"), ite(eqs(get("Cell", "name", V("c")), V("f")), rec("Cell", name=V("f"), value=V("v")), V("c"))), V("cs")),
                     prim("lists.concat2", V("cs"), lst(rec("Cell", name=V("f"), value=V("v"))))),
                 "a cell replaced: the record's own cell of that field changed, or the cell put at its end where the record has none"))
    out.append(F("dropCell", [("cs", L(TY("Cell"))), ("f", S)], L(TY("Cell")),
                 prim("lists.filter", lam("c", TY("Cell"), not_(eqs(get("Cell", "name", V("c")), V("f")))), V("cs")),
                 "a cell taken away: the record's cells without the one of that field"))
    out.append(F("setCell", [("cs", L(TY("Cell"))), ("f", S), ("o", O(S))], L(TY("Cell")),
                 match(V("o"), call("dropCell", V("cs"), V("f")), "v", S, call("replaceCell", V("cs"), V("f"), V("v"))),
                 "a cell set: the record's cell of that field changed or put at its end, or taken away where the field is set to nothing"))
    out.append(F("setsOf", [("e", TT("Eff"))], L(TY("FieldSet")),
                 tcases("Eff", V("e"), [
                     ("ESet", "y", TT("ESetArgs"), tcases("Verb", tget("ESetArgs", "verb", V("y")), [
                         ("VGive", "u", UNIT, tcases("Src", tget("ESetArgs", "src", V("y")), [
                             ("SHost", "h", UNIT, lst(rec("FieldSet", rec=tget("ESetArgs", "r", V("y")), fld=tget("ESetArgs", "fld", V("y")), made=TRUE,
                                                          becomes=inj("Becomes", "allocated")))),
                             ("SVal", "v", TT("Val"), lst(rec("FieldSet", rec=tget("ESetArgs", "r", V("y")), fld=tget("ESetArgs", "fld", V("y")), made=TRUE,
                                                              becomes=inj("Becomes", "value", V("v")))))], default=lst())),
                         ("VReplace", "u", UNIT, tcases("Src", tget("ESetArgs", "src", V("y")), [
                             ("SVal", "v", TT("Val"), lst(rec("FieldSet", rec=tget("ESetArgs", "r", V("y")), fld=tget("ESetArgs", "fld", V("y")), made=FALSE,
                                                              becomes=inj("Becomes", "value", V("v")))))], default=lst()))],
                                                  default=lst()))],
                       default=lst()),
                 "a rule's effect read into its list of fields set: a give of what the host allocates is one, the new record's key; a give of a value is one, of the new record; "
                 "a replace is one, of the record the call names; any other effect gives none (a replace with what the host allocates is no form the interpreter runs)"))
    given_sets = lambda cx_, r_: prim("lists.bind", call("actionRules", cx_), lam("x", TT("RDoArgs"), prim("lists.bind", call("setsOf", tget("RDoArgs", "eff", V("x"))), lam("f", TY("FieldSet"),
                                ite(and_(get("FieldSet", "made", V("f")), eqs(get("FieldSet", "rec", V("f")), r_)), lst(V("f")), lst())))))
    out.append(F("givenNamed", [("cx", TY("Ctx")), ("r", S), ("g", S)], B,
                 any_of(prim("lists.map", lam("f", TY("FieldSet"), and_(eqs(get("FieldSet", "fld", V("f")), V("g")),
                                                                        cases(f"{NS}.Becomes", get("FieldSet", "becomes", V("f")), [("value", "v", TT("Val"), TRUE)], default=FALSE))),
                                  given_sets(cx, V("r")))),
                 "a rule of the action, whatever its condition, gives this field of the new record a value"))
    out.append(F("givenSteps", [("cx", TY("Ctx")), ("r", S)], L(TY("Repl")),
                 prim("lists.bind", call("actionRules", cx), lam("x", TT("RDoArgs"),
                     ite(call("cndHolds", cx, tget("RDoArgs", "cnd", V("x"))),
                         prim("lists.bind", call("setsOf", tget("RDoArgs", "eff", V("x"))), lam("f", TY("FieldSet"),
                             ite(and_(get("FieldSet", "made", V("f")), eqs(get("FieldSet", "rec", V("f")), V("r"))),
                                 cases(f"{NS}.Becomes", get("FieldSet", "becomes", V("f")), [
                                     ("value", "v", TT("Val"), match(call("operandSet", cx, call("operandOf", cx, V("v"))), lst(), "t", S,
                                                                      lst(rec("Repl", rec=V("r"), fld=get("FieldSet", "fld", V("f")), value=SOME(V("t"))))))], default=lst()),
                                 lst()))),
                         lst()))),
                 "each field of the new record a rule of the action gives a value, whose condition holds, with the text it becomes: a value that is nothing (blank, left out) gives none"))
    out.append(F("givenCells", [("cx", TY("Ctx")), ("r", S), ("kf", S), ("k", S)], L(TY("Cell")),
                 match(call("recDecl", cx, V("r")), lst(), "d", TY("RecDecl"),
                       prim("lists.foldl", lam("cs", L(TY("Cell")), lam("p", TY("Repl"), call("setCell", V("cs"), get("Repl", "fld", V("p")), get("Repl", "value", V("p"))))),
                            prim("lists.concat2", lst(rec("Cell", name=V("kf"), value=V("k"))),
                                 prim("optionals.givens", prim("lists.map", lam("g", TY("FldDecl"),
                                                                                match(call("inputByWords", cx, get("FldDecl", "words", V("g"))), NONE(), "i", TY("Input"),
                                                                                      cases(f"{NS}.Input", V("i"), [
                                                                                          ("text", "t", S, ite(and_(call("optionalByWords", cx, get("FldDecl", "words", V("g"))),
                                                                                                                    app(get("Host", "isBlank", get("Ctx", "host", cx)), V("t"))), NONE(),
                                                                                                               SOME(rec("Cell", name=get("FldDecl", "name", V("g")), value=V("t"))))),
                                                                                          ("notText", "u", UNIT, NONE()), ("leftOut", "u", UNIT, NONE())]))),
                                                           prim("lists.filter", lam("g", TY("FldDecl"), and_(not_(eqs(get("FldDecl", "name", V("g")), V("kf"))),
                                                                                                             not_(call("givenNamed", cx, V("r"), get("FldDecl", "name", V("g")))))),
                                                                get("RecDecl", "fields", V("d")))))),
                            call("givenSteps", cx, V("r")))),
                 "the cells a new record carries: the key the host allocated, each input the signature spells as a field that no rule of the action gives a value, and each value a rule of the action gives whose condition holds"))
    step = lambda r_, f_, v_: match(call("operandSet", cx, call("operandOf", cx, v_)),
                                    ite(call("isBlankOp", cx, call("operandOf", cx, v_)),
                                        match(call("addressed", cx, r_), lst(), "s", TY("Stored"), lst(rec("Repl", rec=r_, fld=f_, value=NONE()))), lst()),
                                    "t", S, match(call("addressed", cx, r_), lst(), "s", TY("Stored"), lst(rec("Repl", rec=r_, fld=f_, value=SOME(V("t"))))))
    out.append(F("replSteps", [("cx", TY("Ctx"))], L(TY("Repl")),
                 prim("lists.bind", call("actionRules", cx), lam("x", TT("RDoArgs"),
                     ite(call("cndHolds", cx, tget("RDoArgs", "cnd", V("x"))),
                         prim("lists.bind", call("setsOf", tget("RDoArgs", "eff", V("x"))), lam("f", TY("FieldSet"),
                             ite(get("FieldSet", "made", V("f")), lst(),
                                 cases(f"{NS}.Becomes", get("FieldSet", "becomes", V("f")), [
                                     ("value", "v", TT("Val"), step(get("FieldSet", "rec", V("f")), get("FieldSet", "fld", V("f")), V("v")))],
                                       default=lst())))),
                         lst()))),
                 "each field a rule of the action sets to a value whose condition holds, with the text it becomes: every value and condition read from the record as the call found it"))
    out.append(F("replRecs", [("cx", TY("Ctx"))], L(S),
                 prim("lists.foldl", lam("acc", L(S), lam("p", TY("Repl"),
                                                          ite(any_of(prim("lists.map", lam("y", S, eqs(V("y"), get("Repl", "rec", V("p")))), V("acc"))), V("acc"),
                                                              prim("lists.concat2", V("acc"), lst(get("Repl", "rec", V("p"))))))), lst(), call("replSteps", cx)),
                 "the records a rule of the action sets a field of (to a text or to nothing), each once, in the order the rules say them"))
    out.append(F("replacedPut", [("cx", TY("Ctx")), ("r", S)], L(TY("Write")),
                 match(call("addressed", cx, V("r")), lst(), "s", TY("Stored"),
                       lst(inj("Write", "put", rec("Stored", rec=V("r"), cells=prim("lists.foldl", lam("cs", L(TY("Cell")), lam("p", TY("Repl"),
                           ite(eqs(get("Repl", "rec", V("p")), V("r")), call("setCell", V("cs"), get("Repl", "fld", V("p")), get("Repl", "value", V("p"))), V("cs")))),
                                                                            get("Stored", "cells", V("s")), call("replSteps", cx)))))),
                 "the one put of a record whose fields rules set: the record as the call found it, each field set to its text or left out"))
    out.append(F("writesOf", [("cx", TY("Ctx"))], L(TY("Write")),
                 prim("lists.concat2", prim("lists.bind", call("actionRules", cx), lam("x", TT("RDoArgs"),
                     ite(call("cndHolds", cx, tget("RDoArgs", "cnd", V("x"))),
                         prim("lists.concat2",
                              prim("lists.bind", call("setsOf", tget("RDoArgs", "eff", V("x"))), lam("f", TY("FieldSet"),
                                  cases(f"{NS}.Becomes", get("FieldSet", "becomes", V("f")), [
                                      ("allocated", "u", UNIT,
                                       lst(inj("Write", "put", rec("Stored", rec=get("FieldSet", "rec", V("f")),
                                                                    cells=call("givenCells", cx, get("FieldSet", "rec", V("f")), get("FieldSet", "fld", V("f")),
                                                                               get("Ctx", "allocated", cx))))))],
                                        default=lst()))),
                              tcases("Eff", tget("RDoArgs", "eff", V("x")), [
                                  ("ETakeOut", "rc", S,
                                   match(call("keyText", cx, V("rc")), lst(), "k", S,
                                         match(call("storedFor", cx, V("rc"), V("k")), lst(), "s", TY("Stored"),
                                               lst(inj("Write", "remove", rec("Removal", rec=V("rc"), key=V("k")))))))],
                                     default=lst())),
                         lst()))),
                                  prim("lists.bind", call("replRecs", cx), lam("r", S, call("replacedPut", cx, V("r"))))),
                 "every effect rule of the action whose condition holds, as a write: a record given as its list of fields set says, or taken out, a record replaced in is put once"))
    return out




# The arms of an answers line that no run gives a meaning yet (unit `spec-first: what an action answers has one form for each thing`): the
# grammar reads them and the interpreter does not run them. A clause that matches on an arm has no `_`, so each of these says what it takes
# (nothing, false, no answer), and the check refuses a spec that has one (point `form-without-a-meaning`).
NEW_ARMS = [("ArmSet", "ArmSetArgs"), ("ArmRec", "ArmRecArgs"), ("ArmRecCall", "ArmRecCallArgs"), ("ArmEveryRec", "ArmEveryRecArgs"),
            ("ArmEveryFld", "ArmEveryFldArgs"), ("ArmEveryCall", "ArmEveryCallArgs"), ("ArmCite", None), ("ArmCiteCall", "ArmCiteCallArgs"),
            ("ArmTrm", None)]


# The operators, comparisons and values no run gives a meaning yet (unit `spec-first: every rule of Credential and Task has one tree, or is named`): the grammar
# reads them and the interpreter does not run them. A clause that matches on one has no `_`, so each says what it takes (false, an absent operand), and the
# check refuses a spec that has one (point `form-without-a-meaning`). tests/test_tree.py holds each list to the grammar's own constructors.
NEW_OPS: list[str] = []
NEW_CMPS = [("CLat", "UCmp")]
NEW_VALS = [("VLat", "UVal")]


def new_op_cases(value) -> list[tuple]:
    return [(c, "u", UNIT, value) for c in NEW_OPS]


def new_cmp_cases(value) -> list[tuple]:
    return [(c, "x", TT(a), value) for c, a in NEW_CMPS]


def new_val_cases(value) -> list[tuple]:
    return [(c, "x", TT(a) if a else S, value) for c, a in NEW_VALS]


def lat_val_case(now_value, member_value, other_value) -> tuple:
    """The case of a match on a value for VLat, the one of the values no run gives a meaning yet that two do: its `now` (UNow) is what the interpreter reads of the clock a
    call carries, and a member of a value set (UMember) is that member's word (`member_value` takes the member's constant); every other is `other_value`."""
    return ("VLat", "x", TT("UVal"), tcases("UVal", V("x"), [("UNow", "u", UNIT, now_value), ("UMember", "m", S, member_value(V("m")))], default=other_value))


def new_arm_cases(value) -> list[tuple]:
    """The cases of a match on an arm for the arms no run gives a meaning yet, each with the one value."""
    return [(c, "x", TT(a) if a else S, value) for c, a in NEW_ARMS]


def run3_defs() -> list[dict]:
    cx = V("cx")
    act = lambda: get("Ctx", "act", cx)
    out = []
    out.append(F("leftRecord", [("cx", TY("Ctx")), ("ws", L(TY("Write"))), ("r", S)], O(TY("Stored")),
                 match(prim("lists.head", prim("lists.bind", V("ws"), lam("w", TY("Write"), cases(f"{NS}.Write", V("w"), [
                     ("put", "s", TY("Stored"), ite(eqs(get("Stored", "rec", V("s")), V("r")), lst(V("s")), lst()))], default=lst())))),
                       call("addressed", cx, V("r")), "s", TY("Stored"), SOME(V("s"))),
                 "the record of r as the call leaves it: the one it puts, else the one it names"))
    cell_of = lambda r_, f_: match(call("leftRecord", cx, V("ws"), r_), NONE(), "s", TY("Stored"), call("cellOf", V("s"), f_))
    def arm_call():
        field_value = lam("e", TT("FlE"), tcases("FlE", V("e"), [
            ("FlOf", "y", TT("FlOfArgs"), cell_of(tget("ArmCallArgs", "r", V("x")), tget("FlOfArgs", "fld", V("y"))))]))
        vs = prim("lists.map", field_value, tget("ArmCallArgs", "fle", V("x")))
        found = inj("Answer", "found", rec("Found", member=V("w"), values=prim("optionals.givens", vs)))
        # a field the record does not have is no answer: the call has no outcome
        return ite(any_of(prim("lists.map", lam("o", O(S), prim("optionals.isNone", V("o"))), vs)), NONE(),
                   match(call("memWord", cx, tget("ArmCallArgs", "mem", V("x"))), NONE(), "w", S, SOME(found)))
    out.append(F("payAnswer", [("cx", TY("Ctx")), ("ws", L(TY("Write"))), ("arm", TT("Arm"))], O(TY("Answer")),
                 tcases("Arm", V("arm"), [
                     ("ArmMem", "m", S, match(call("memWord", cx, V("m")), NONE(), "w", S, SOME(inj("Answer", "member", V("w"))))),
                     ("ArmFld", "x", TT("ArmFldArgs"),
                      match(cell_of(tget("ArmFldArgs", "r", V("x")), tget("ArmFldArgs", "fld", V("x"))), NONE(), "v", S, SOME(inj("Answer", "value", V("v"))))),
                     ("ArmCall", "x", TT("ArmCallArgs"), arm_call())] + new_arm_cases(NONE())),
                 "what an answer arm says in this call: a member's word, a field of the record the call leaves, or a member and fields"))
    out.append(F("answerPay", [("cx", TY("Ctx"))], O(S),
                 prim("lists.head", prim("lists.bind", call("actionRules", cx), lam("x", TT("RDoArgs"),
                     ite(call("cndHolds", cx, tget("RDoArgs", "cnd", V("x"))),
                         tcases("Eff", tget("RDoArgs", "eff", V("x")), [("EAnswer", "p", S, lst(V("p")))], default=lst()),
                         lst())))),
                 "the answer rule of the action whose condition holds: the arm it names"))
    out.append(F("answerOf", [("cx", TY("Ctx")), ("ws", L(TY("Write")))], O(TY("Answer")),
                 match(call("answerPay", cx), NONE(), "p", S,
                       match(named(prim("strings.concat", lst(lit("pay_"), get("ActDecl", "no", act()), lit("_"))), get("ActDecl", "arms", act()), V("p"), TT("Arm")),
                             NONE(), "arm", TT("Arm"), call("payAnswer", cx, V("ws"), V("arm")))),
                 "the answer of the call"))
    out.append(F("callInputs", [("a", TY("ActDecl")), ("is", L(TY("Input")))], L(TY("Input")),
                 prim("lists.map", lam("k", I32, match(nth(V("is"), V("k")), inj("Input", "leftOut"), "i", TY("Input"), V("i"))),
                      indices(prim("lists.length", get("ActDecl", "ins", V("a"))))),
                 "the inputs of a call, as the action's signature has them: an input the call does not carry is left out, which is blank (GRACE-lang Term blank; Execution Contract Input 8), and one the signature does not have is not an input of the action"))
    out.append(F("interpret", [("sp", TY("Spec")), ("host", TY("Host")), ("call", TY("Call")), ("store", L(TY("Stored")))], TY("Outcome"),
                 let([("ds", call("declsOf", V("sp")))],
                     match(prim("lists.find", lam("a", TY("ActDecl"), eqs(get("ActDecl", "name", V("a")), get("Call", "action", V("call")))), get("Decls", "acts", V("ds"))),
                           inj("Outcome", "unreadable"), "a", TY("ActDecl"),
                           let([("cx0", rec("Ctx", host=V("host"), decls=V("ds"), rules=call("unfoldRules", V("ds"), get("Spec", "rules", V("sp"))), act=V("a"),
                                            inputs=call("callInputs", V("a"), get("Call", "inputs", V("call"))), store=V("store"), allocated=get("Call", "allocated", V("call")),
                                            now=get("Call", "now", V("call")), names=lst()))],
                               let([("cx", call("withNames", V("cx0"), call("nameTable", V("cx0"), get("Spec", "lines", V("sp")))))],
                               match(call("refusalOf", cx),
                                     let([("ws", call("writesOf", cx))],
                                         match(call("answerOf", cx, V("ws")), inj("Outcome", "unreadable"), "ans", TY("Answer"),
                                               inj("Outcome", "answered", rec("Answered", answer=V("ans"), writes=V("ws"))))),
                                     "w", S, inj("Outcome", "refused", V("w"))))))),
                 "one call of one action of a spec: the refuses line in order (each refusal at its own place), the effect rules that hold, the answer rule that holds"))
    return out


def module() -> dict:
    defs = types() + equality_defs() + definition_defs() + decl_defs() + read_defs() + cond_defs() + names_defs() + run_defs() + run2_defs() + run3_defs()
    return {"name": NS,
            "metadata": {"description": "Generated by tools/spec/interpreter.py; never edited", "comments": [], "seeAlso": [], "provisions": []},
            "dependencies": [{"module": TR}], "definitions": defs}


def main(argv: list[str]) -> int:
    out = Path(argv[0]) / "grace"
    out.mkdir(parents=True, exist_ok=True)
    m = module()
    (out / "spec_interp.json").write_text(json.dumps(m, indent=1) + "\n", encoding="utf-8")
    nt = sum(1 for d in m["definitions"] if "type" in d)
    print(f"{NS}: {nt} types, {len(m['definitions']) - nt} terms -> {out / 'spec_interp.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
