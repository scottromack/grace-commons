#!/usr/bin/env python3
"""The runner as one pure Hydra module (unit `proof: the runner is one printed function, on accept alone`, step 2).

A protocol core that does no input or output, driven by a small loop that does (assets/design/bond-proof/runner.md in the
council: the form of the network libraries' "sans I/O" cores). The core is asked what to put to the world next, is told
the world's reply, and is asked again. `advance` moves by one reply and never calls itself, so Hydra holds it without
`hydra_fix`; a run is a left fold of `advance` over the replies.

The module names no app, no atom and no action. It takes the step, the owed calls, the none test, the code of a check that
found no record and the value a refusal read as an answer shows as arguments. Its Hydra terms are printed by the tools that
print the step (lower_app.py --step and --step-rocq), to TypeScript and to Rocq, and never typed twice.

    runner_module(slug, source)   the module's JSON and its twins' (the planted bugs), over the printed seam module's Value and Call

The five functions are `load`, `settle`, `stop`, `start` and `advance`; the types are Tag, Owed, Entry, Reply, Said, Stop, Ending, Plan
and St. Their meaning, and what is proved of them, is demos/todo/app/proof/runner_form.v.
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lower_actions as LA  # noqa: E402
from lower_types import annotated  # noqa: E402

V, app, prim, lam, let = LA.V, LA.app, LA.prim, LA.lam, LA.let
UNIT = "unit"
S, B = LA.S, LA.B
NONE = {"optional": None}


def runner_module(slug: str, source: str) -> tuple[dict, dict]:
    seam, rn = f"grace.{slug}_seam", f"grace.{slug}_runner"
    rn_twin = f"{rn}_twins"
    T = lambda n: {"variable": f"{rn}.{n}"}
    Val, Call = {"variable": f"{seam}.Value"}, {"variable": f"{seam}.Call"}
    L = lambda t: {"list": t}
    fn = LA.fn

    def tdef(n, body, d):
        return {"type": {"name": f"{rn}.{n}", "body": {"variables": [], "body": annotated(body, d)}, "constraints": []}}

    def fld(n, t, d):
        return {"name": n, "type": annotated(t, d)}

    def cases(type_name, scrutinee, alts, default=None):
        """A union taken apart: each alternative is (variant, parameter, parameter type, body)."""
        return app({"cases": {"typeName": f"{rn}.{type_name}", "default": default,
                              "cases": [{"name": n, "handler": lam(p, t, b)} for n, p, t, b in alts]}}, scrutinee)

    def rec(n, **fields):
        return LA.record(f"{rn}.{n}", list(fields.items()))

    def get(n, f, of):
        return LA.project(f"{rn}.{n}", f, of)

    def inj(n, f, term=UNIT):
        return LA.inject(f"{rn}.{n}", f, term)

    lst = lambda *xs: {"list": list(xs)}
    cat = lambda a, b: prim("lists.concat2", a, b)
    ite = LA.if_else
    St_ = lambda **kw: rec("St", **{k: kw[k] for k in ("done", "asked", "todo", "own", "kept", "said", "over")})

    types = [
        tdef("Tag", {"union": [fld("own", UNIT, "the step's own call"), fld("onEnd", UNIT, "a call a bond owes where a record ends"),
                               fld("followUp", UNIT, "a call a bond owes after a call, its answer an answer of the action's"),
                               fld("check", UNIT, "a read that finds no record answers not-known")]},
             "why the runner asks a call: the step's own, or one a bond owes"),
        tdef("Owed", {"record": [fld("tag", T("Tag"), "why it asks"), fld("ask", Call, "the call")]}, "a call still to be made"),
        tdef("Entry", {"record": [fld("own", L(Val), "the answers of one step's own calls"),
                                  fld("kept", L(Val), "the answers of the follow-up calls they owed")]},
             "what one asking of the step was answered"),
        tdef("Reply", {"union": [fld("ok", Val, "the call answered this"), fld("refused", S, "the call was refused with this code")]},
             "the world's reply to a call"),
        tdef("Said", {"record": [fld("ask", Call, "the call"), fld("reply", T("Reply"), "its reply")]}, "a call and the reply it got"),
        tdef("Stop", {"record": [fld("code", S, "the refusal"), fld("carries", {"optional": Val}, "the value it carries, if it carries one")]},
             "a refusal of the action"),
        tdef("Ending", {"union": [fld("stopped", T("Stop"), "the action refused and commits nothing"),
                               fld("answered", Val, "the action answered this")]}, "how an action ended"),
        tdef("Plan", {"union": [fld("make", L(Call), "make these calls"), fld("refuse", T("Stop"), "the action refuses"),
                                fld("answer", Val, "the action answers this value")]},
             "what a step says over the entries so far"),
        tdef("St", {"record": [
            fld("done", L(T("Entry")), "the entries the step has been answered"),
            fld("asked", L(L(Call)), "the calls each asking of the step named"),
            fld("todo", L(T("Owed")), "the calls still to make, in order"),
            fld("own", L(Val), "the answers so far of this asking's own calls"),
            fld("kept", L(Val), "the answers so far of the follow-up calls they owed"),
            fld("said", L(T("Said")), "every call made and its reply"),
            fld("over", {"optional": T("Ending")}, "how the action ended, once it has")]}, "the runner's state"),
    ]
    Step = fn(L(T("Entry")), T("Plan"))
    Owing = fn(Call, fn(Val, L(T("Owed"))))
    Own = lambda q: rec("Owed", tag=inj("Tag", "own"), ask=q)
    st, d, a, s = V("st"), V("d"), V("a"), V("s")
    done_, asked_, todo_, own_, kept_, said_ = (get("St", f, st) for f in ("done", "asked", "todo", "own", "kept", "said"))

    def ended(plan_over):
        return St_(done=d, asked=a, todo=lst(), own=lst(), kept=lst(), said=s, over={"optional": plan_over})

    load = LA.term_def(f"{rn}.load", [("step", Step), ("d", L(T("Entry"))), ("a", L(L(Call))), ("s", L(T("Said")))], T("St"),
                       cases("Plan", app(V("step"), d), [
                           ("make", "qs", L(Call), St_(done=d, asked=cat(a, lst(V("qs"))), todo=prim("lists.map", lam("q", Call, Own(V("q"))), V("qs")),
                                                       own=lst(), kept=lst(), said=s, over=NONE)),
                           ("refuse", "c", T("Stop"), ended(inj("Ending", "stopped", V("c")))),
                           ("answer", "v", Val, ended(inj("Ending", "answered", V("v"))))]),
                       "the state after the step is asked over the entries so far: the calls it makes, or how it ended")
    settle_params = [("step", Step), ("st", T("St")), ("td", L(T("Owed"))), ("o", L(Val)), ("k", L(Val)), ("s", L(T("Said")))]
    settle = LA.term_def(f"{rn}.settle", settle_params, T("St"),
                         ite(prim("optionals.isNone", prim("lists.uncons", V("td"))),
                             app(V(f"{rn}.load"), V("step"), cat(done_, lst(rec("Entry", own=V("o"), kept=V("k")))), asked_, s),
                             St_(done=done_, asked=asked_, todo=V("td"), own=V("o"), kept=V("k"), said=s, over=NONE)),
                         "where no call is left, the asking is one entry and the step is asked again; else the calls left")
    stop = LA.term_def(f"{rn}.stop", [("st", T("St")), ("c", S), ("s", L(T("Said")))], T("St"),
                       St_(done=done_, asked=asked_, todo=lst(), own=own_, kept=kept_, said=s, over={"optional": inj("Ending", "stopped", rec("Stop", code=V("c"), carries=NONE))}),
                       "the action refuses with this code and nothing is asked after it")
    start = LA.term_def(f"{rn}.start", [("step", Step)], T("St"), app(V(f"{rn}.load"), V("step"), lst(), lst(), lst()),
                        "the state before any reply: the step asked over no entries")

    r, step, owed, none_, notk, shown = V("r"), V("step"), V("owed"), V("none"), V("notKnown"), V("shown")
    item, rest = V("item"), V("rest")
    tg, q = get("Owed", "tag", item), get("Owed", "ask", item)
    sees = LA.project(f"{seam}.Call", "answersRefusal", q)
    said_after = cat(said_, lst(rec("Said", ask=q, reply=r)))
    TRUE, FALSE = {"literal": {"boolean": True}}, {"literal": {"boolean": False}}
    is_tag = lambda tag: cases("Tag", tg, [(tag, "u", UNIT, TRUE)], default=FALSE)

    def settle_(td, o, k, sd):
        return app(V(f"{rn}.settle"), step, st, td, o, k, sd)

    def advance_def(name, planted=None, description=None):
        """`advance`, or a copy of it with one planted bug (the module `{rn}_twins`, shown false in runner_form.v)."""
        grows_own = lambda tags, x: cases("Tag", tg, [(t, "u", UNIT, cat(own_, lst(x))) for t in tags], default=own_)
        own_plus = lambda x: grows_own(("own", "followUp") if planted == "follow_up_among_own" else ("own",), x)
        kept_plus = lambda x: (kept_ if planted == "follow_up_among_own"
                               else cases("Tag", tg, [("followUp", "u", UNIT, cat(kept_, lst(x)))], default=kept_))
        owing = app(owed, q, V("v"))
        if planted == "follow_up_dropped":
            owing = prim("lists.filter", lam("o", T("Owed"), prim("logic.not", cases("Tag", get("Owed", "tag", V("o")),
                                                                                   [("followUp", "u", UNIT, TRUE)], default=FALSE))), owing)
        refused_settle = settle_(rest, own_plus(app(shown, V("c"))), kept_, said_after)
        refused_stop = app(V(f"{rn}.stop"), st, notk if planted == "refusal_wrong_code" else V("c"), said_after)
        refused = (refused_settle if planted == "goes_on_after_refusal" else
                   refused_stop if planted == "seen_refusal_ends" else ite(sees, refused_settle, refused_stop))
        check = FALSE if planted == "check_goes_on" else prim("logic.and", is_tag("check"), app(none_, V("v")))
        reply = cases("Reply", r, [
            ("refused", "c", S, refused),
            ("ok", "v", Val, ite(check, app(V(f"{rn}.stop"), st, notk, said_after),
                                 settle_(cat(ite(sees, lst(), owing), rest), own_plus(V("v")), kept_plus(V("v")), said_after)))])
        empty = st if planted == "empty_stuck" else settle_(lst(), own_, kept_, said_)
        return LA.term_def(
            f"{rn_twin if planted else rn}.{name}", [("step", Step), ("owed", Owing), ("none", fn(Val, B)), ("notKnown", S), ("shown", fn(S, Val)),
                              ("st", T("St")), ("r", T("Reply"))], T("St"),
            ite(prim("optionals.isNone", get("St", "over", st)),
                ite(prim("optionals.isNone", prim("lists.uncons", todo_)), empty,
                    prim("optionals.match", prim("lists.uncons", todo_), st,
                         lam("p", {"pair": {"first": T("Owed"), "second": L(T("Owed"))}},
                             let([("item", prim("pairs.first", V("p"))), ("rest", prim("pairs.second", V("p")))], reply)))),
                st),
            description or ("moves by one reply: the next call's reply read as an answer or a refusal, the calls it owes put before the "
                            "rest, the step asked again where none is left; once the action is over it moves no more"))

    meta = {"comments": [], "seeAlso": [], "provisions": []}
    module = {"name": rn, "metadata": {"description": f"Generated by tools/grace/lower_runner.py from {source}; never edited", **meta},
              "dependencies": [{"module": seam}], "definitions": types + [load, settle, stop, start, advance_def("advance")]}
    bugs = {"goes_on_after_refusal": "a refusal nobody reads as an answer does not end the action: the next call is made",
            "refusal_wrong_code": "a refusal nobody reads as an answer ends the action, but with the code of a record not found and not the code told",
            "seen_refusal_ends": "a refusal the step reads as an answer ends the action",
            "check_goes_on": "a check that finds no record goes on",
            "follow_up_dropped": "the follow-up calls a call owes are dropped",
            "follow_up_among_own": "a follow-up's answer is put among the step's own answers",
            "empty_stuck": "a step that asked for a call of each of nothing never goes on"}
    twins = {"name": rn_twin, "metadata": {"description": f"Generated by tools/grace/lower_runner.py --step-rocq: the runner's planted bugs, each `advance` "
                                                          f"with one change, shown false in runner_form.v", **meta},
             "dependencies": [{"module": seam}, {"module": rn}],
             "definitions": [advance_def(f"advance_{k}", k, f"advance, with one planted bug: {v}") for k, v in bugs.items()]}
    return module, twins
