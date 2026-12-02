#!/usr/bin/env python3
"""Tests for tools/grace/resolve.py: one for each of the eight shapes, read on Task's own rules, and one for
the stop (a phrase nothing on the page reads stops the build at its rule and names it; it never guesses).

    python3 tools/grace/test_resolve.py
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import resolve as R  # noqa: E402

PAGE = ROOT / "library" / "atoms" / "task.idd"


def pretest() -> dict:
    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(PAGE)],
                       capture_output=True, text=True, check=True)
    return json.loads(p.stdout)


def shapes_of(res: list[dict], label: str) -> list[tuple[str, str]]:
    row = next(r for r in res if r["label"] == label)
    assert row["verdict"] == "resolved", (label, row)
    return [(s["shape"], s["text"]) for s in row["shapes"]]


def main() -> int:
    res = R.run(PAGE, pretest())
    lx = R.build_lexicon(PAGE)
    add = [lx.actions["Add"]]
    problems: list[str] = []

    def check(name: str, ok: bool, got) -> None:
        print(("ok   " if ok else "FAIL ") + name)
        if not ok:
            problems.append(f"{name}: {got}")

    # input: a name on the action's signature (Earned vocabulary 27) and its long spelling (28)
    r1 = R.resolve(["the", "list", "id"], lx, add)
    r2 = R.resolve(["the", "list", "id", "the", "call", "carries"], lx, add)
    check("input", r1.shape == "input" and r2.shape == "input" and r1.detail["input"] == r2.detail["input"] == "list id",
          (r1, r2))
    # field: of the addressed record, with and without its owner
    f1 = R.resolve(["the", "task", "'s", "description"], lx, add)
    f2 = R.resolve(["addition", "instant"], lx, add)
    check("field", f1.shape == "field" and f2.shape == "field" and f1.detail["which"] == "addressed", (f1, f2))
    # derived: the normalized description (the page normalizes, Term record verbs)
    d = R.resolve(["the", "normalized", "description"], lx, add)
    check("derived", d.shape == "derived" and d.detail["by"] == "normalize", d)
    # constant: blank, the injected now, a bound
    c = [R.resolve(w, lx, add).shape for w in (["blank"], ["the", "injected", "now"])]
    check("constant", c == ["constant", "constant"], c)
    # member: a state and a refusal
    m = [R.resolve([w], lx, add) for w in ("pending", "invalid-description")]
    check("member", all(x.shape == "member" for x in m) and m[0].detail["of"] == "task state", m)
    # lookup: a set by a page Term, keyed by the call's input
    lk = R.resolve("a task in the active set of the list id the call carries".split(), lx, add)
    check("lookup", lk.shape == "lookup" and lk.detail["filter"]["in"] == "active set", lk)
    # predicate: malformed (Shared vocabulary) and matches (the page's Term matches)
    p1 = R.resolve_pred("the list id is malformed".split(), lx, add)
    p2 = R.resolve_pred("the normalized description matches a task in the active set of the list id the call carries".split(), lx, add)
    check("predicate", p1.detail["predicate"] == "malformed" and p2.detail["predicate"] == "matches", (p1, p2))
    # effect: a verb from GRACE-lang Term effect verbs, in a whole rule
    sh = shapes_of(res, "Operation 2")
    check("effect", ("effect", "stand") in sh, sh)
    # the stop: a phrase nothing on the page reads
    try:
        R.resolve(["the", "colour", "of", "the", "task"], lx, add)
        check("stop", False, "resolved a phrase the page does not hold")
    except R.Stop as e:
        check("stop", "colour" in e.phrase, e)
    # a rule's stop names the rule
    stops = [r for r in res if r["verdict"] == "stop"]
    check("stop names its rule", all(r["label"] and r["phrase"] for r in stops), stops[:1])
    # sitting 10, Read's forms: the input as the call carries or takes it (the page's take rule), the take
    # itself as a binding, a predicate on the action's own answer, a state member on a possessive's owner
    rd = [lx.actions["Read"]]
    w = R.resolve("the window the call carries or takes".split(), lx, rd)
    check("carries or takes", w.shape == "input" and w.detail.get("defaulted") == "default window", w)
    try:
        R.resolve("the list id the call carries or takes".split(), lx, rd)
        check("carries or takes, no take rule", False, "resolved an input the page gives no default")
    except R.Stop as e:
        check("carries or takes, no take rule", "list id" in e.phrase, e)
    sh = shapes_of(res, "Operation 44")
    check("binding", ("binding", "take") in sh, sh)
    a29 = R.resolve_pred("[Read] answers a task".split(), lx, rd)
    check("answers", a29.detail.get("predicate") == "answers" and a29.detail.get("action") == "Read", a29)
    o = R.resolve("a done task 's completion instant".split(), lx, rd)
    check("owner with a state", o.shape == "field" and o.detail.get("state") == "done", o)
    # List's page: the key read from "by the list's list id", and give's "a value the host allocates"
    lpage = ROOT / "library" / "atoms" / "list.idd"
    llx = R.build_lexicon(lpage)
    check("key with the record's possessive", llx.key == "list id", llx.key)
    mk = [llx.actions["Make List"]]
    al = R.resolve("the list id the host allocated for the call".split(), llx, mk)
    check("host allocated", al.shape == "constant" and al.detail == {"constant": "allocated", "field": "list id"}, al)
    try:
        R.resolve("the name the host allocated for the call".split(), llx, mk)
        check("host allocated stops on a non-key", False, "no stop")
    except R.Stop as e:
        check("host allocated stops on a non-key", "not the record's key" in e.why, e.why)
    # Event Log's page: a value the app supplies at the seam, a field of one owner per stream, omitted and empty,
    # and an event of the supplied stream that carries an id
    epage = ROOT / "library" / "atoms" / "event-log.idd"
    elx = R.build_lexicon(epage)
    ap = [elx.actions["Append"]]
    check("a Field of another owner", elx.field_of.get("next sequence number") == "Event Log", elx.field_of)
    sup = R.resolve("the supplied stream".split(), elx, ap)
    check("supplied at the seam", sup.shape == "constant" and sup.detail.get("constant") == "supplied"
          and sup.detail.get("field") == "stream", sup)
    nx = R.resolve("the next sequence number of the supplied stream".split(), elx, ap)
    check("a field per stream", nx.shape == "field" and nx.detail.get("per") == "stream"
          and nx.detail.get("names") == "sequence number" and nx.detail["of"]["detail"].get("constant") == "supplied", nx)
    ev = R.resolve("the next sequence number of EVERY stream other than the supplied stream".split(), elx, ap)
    check("every stream but one", ev.detail.get("every") is True and ev.detail["except"]["detail"].get("field") == "stream", ev)
    om = R.resolve_pred("data is omitted".split(), elx, ap)
    em = R.resolve_pred("data is empty".split(), elx, ap)
    check("omitted and empty", om.detail.get("predicate") == "omitted" and em.detail.get("predicate") == "empty", (om, em))
    re_ = [elx.actions["Read Event"]]
    ex = R.resolve_pred("a landed event of the supplied stream carries the event id the call carries".split(), elx, re_)
    check("an event of the supplied stream carries", ex.detail.get("predicate") == "exists"
          and set(ex.detail.get("where", {})) == {"stream", "event id"} and ex.detail.get("qualifiers") == ["landed"], ex)
    inc = R.resolve("none , a blank or malformed event id and a malformed supplied stream included".split(), elx, re_)
    check("an answer with its included cases", inc.shape == "member" and inc.detail.get("member") == "none"
          and inc.detail.get("included") == ["a blank or malformed event id", "a malformed supplied stream"], inc)
    rd = [elx.actions["Read"]]
    em16 = R.resolve("an empty sequence for a well-formed query matching nothing".split(), elx, rd)
    check("an empty sequence for an unmatched input", em16.detail == {"constant": "empty", "unmatched": "query"}, em16)
    o52 = R.resolve("the events by sequence number , rising".split(), elx, [])
    check("an order by a field", o52.detail.get("order") == {"field": "sequence number", "dir": "rising"}, o52)
    n54 = R.resolve("an event of a stream other than the supplied stream".split(), elx, [])
    check("a field other than a supplied value", n54.detail["filter"]["not carrying"]["field"] == "stream", n54)
    e51 = R.resolve("EVERY landed event of the supplied stream the read 's query matches".split(), elx, [])
    check("a qualified record of the supplied value, matching an input", e51.detail["filter"].get("qualifiers") == ["landed"]
          and e51.detail["filter"]["carrying"]["field"] == "stream" and e51.detail["filter"].get("matches") == "query", e51)
    # Ordering: a key of two parts, another record's key, the writing action, a key part's owner
    opage = ROOT / "library" / "atoms" / "ordering.idd"
    olx = R.build_lexicon(opage)
    check("a key of two parts", olx.keys == ["list id", "item id"] and olx.records == "entries"
          and olx.identities == {"sequence": "list id"} and olx.writing == "storage-failure", (olx.keys, olx.identities))
    writing = R.subject_actions("the writing action".split(), olx)
    check("the writing action", sorted(a.name for a in writing) == ["Move Item", "Place Item", "Remove Item",
                                                                   "Remove Item Everywhere", "Remove List Sequence"],
          writing)
    mv = [olx.actions["Move Item"]]
    pl = R.resolve("the place".split(), olx, mv)
    check("an answer arm spelled as a field reads as the field", pl.shape == "field", pl)
    ds = R.resolve("the destination".split(), olx, mv)
    check("an input named for its job", ds.shape == "input" and ds.detail.get("input") == "destination", ds)
    po = R.resolve("the place of the item 's entry".split(), olx, [olx.actions["Place Item"]])
    check("a field of the record a key part's owner holds", po.shape == "field" and po.detail.get("owner") == "item id", po)
    ie = R.resolve("the item 's entry".split(), olx, [olx.actions["Remove Item"]])
    check("the record a key part's owner holds", ie.shape == "lookup" and ie.detail.get("by") == ["list id", "item id"], ie)
    hp = R.resolve_pred("the item holds no entry in the sequence".split(), olx, [olx.actions["Remove Item"]])
    check("holds no entry in the sequence", hp.detail.get("predicate") == "exists" and hp.detail.get("negated") is True
          and set(hp.detail["where"]) == {"list id", "item id"}, hp)
    ins = R.resolve("the item in the sequence".split(), olx, mv)
    check("a key part's owner in the other record", ins.detail.get("input") == "item id"
          and ins.detail.get("in") == {"record": "sequence", "field": "list id"}, ins)
    rg = R.resolve("the whole numbers from the first place to the last".split(), olx, mv)
    check("a range between two Terms", rg.detail.get("range") == {"from": "first place", "to": "last place"}, rg)
    nw = R.resolve("the entry 's new place".split(), olx, mv)
    check("a field as the call leaves it", nw.detail.get("new") is True and nw.detail.get("field") == "place", nw)
    ro = [olx.actions["Read Order"]]
    ev6 = R.resolve("EVERY entry 's item id , first place to last".split(), olx, ro)
    check("every record's field in a Term's order", ev6.detail.get("which") == "every"
          and ev6.detail.get("order") == {"field": "place", "dir": "rising"}, ev6)
    e7 = R.resolve("an empty list for a list id whose sequence holds no entry".split(), olx, ro)
    check("an empty list for an unmatched input", e7.detail == {"constant": "empty", "unmatched": "list id"}, e7)
    ores = R.run(opage, json.loads(subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest",
                                                  str(opage)], capture_output=True, text=True, check=True).stdout))
    op1 = next(r for r in ores if r["label"] == "Operation 1")
    check("a bare noun phrase shares the comparison after it", op1["verdict"] == "resolved"
          and [c["cmp"] for c in op1["cond"]["or"]] == ["Equals", "Equals"]
          and [c["left"]["detail"]["input"] for c in op1["cond"]["or"]] == ["list id", "item id"], op1)
    code = [r for r in ores if r["kind"] == "code"]
    check("Ordering resolves every code-bearing rule", len(code) == 21 and all(r["verdict"] == "resolved" for r in code),
          [(r["label"], r.get("phrase")) for r in code if r["verdict"] != "resolved"])
    # Task's Reopen (unit `build: Task takes Reopen`): replace over several fields of the addressed record, and a frame
    # over every field of it but the named ones (Event Log State 10's `leave ... EVERY ... other than`)
    rep = R.effect_object("replace", "the completion instant , the completer with blank".split(), lx, add)
    check("replace sets several fields of the addressed record to one value",
          rep[0].shape == "fields" and rep[0].detail["fields"] == ["completion instant", "completer"]
          and rep[1].detail == {"constant": "blank"}, rep)
    lv = R.effect_object("leave", "EVERY field of the task other than completion instant , completer".split(), lx, add)
    check("leave every field of the record but the named ones",
          lv[0].shape == "fields" and lv[0].detail["every"] is True
          and lv[0].detail["except"] == ["completion instant", "completer"], lv)
    n_tests = 46
    print(f"test_resolve: {n_tests - len(problems)} of {n_tests} pass")
    for p in problems:
        print("  " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
