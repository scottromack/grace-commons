#!/usr/bin/env python3
"""Tests for tools/grace/resolve.py: one for each of the eight shapes, read on Task's own rules, and one for
the stop (a phrase nothing on the page reads stops the build at its rule and names it; it never guesses).

    python3 tools/grace/test_resolve.py
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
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
    ran: list[str] = []

    def check(name: str, ok: bool, got) -> None:
        ran.append(name)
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
    # `a list EXISTS for the list id` (List Operation 10) is the condition `a list carries the list id` is, and no other
    # form of existence is read there (unit `spec-first: Operation 10 of List says existence as Operation 11 does, once
    # the tools read it`): the absence form `no list EXISTS`, a word that is not the record, a part that is not the key, a
    # key of two parts, an EXISTS with no `for`, and EVERY list answer as they did
    rl = [llx.actions["Read List"]]
    tr = lambda s: R.parse_tree(s)
    ex = lambda head, *keys: tr("(CExistsFor " + " ".join(f"(AWords {x})" for x in (head, *keys)) + ")")
    w = lambda *ws: " ".join(f"(ConsW w_{x} " for x in ws[:-1]) + f"(BaseW w_{ws[-1]})" + ")" * (len(ws) - 1)
    carries = R.resolve_pred("a list carries the list id".split(), llx, rl)
    got = R.exists_by_key(ex(w("a", "list"), w("the", "list", "id")), llx, rl)
    check("existence said by the key is the condition the key carried", got is not None and got.shape == "predicate"
          and got.detail == carries.detail, (got, carries))
    check("existence by the key, said with an", R.exists_by_key(ex(w("an", "list"), w("the", "list", "id")), llx, rl) is not None, None)
    for what, node in (("the absence form", ex(w("no", "list"), w("the", "list", "id"))),
                       ("a word that is not the record", ex(w("a", "name"), w("the", "list", "id"))),
                       ("every list", ex(w("EVERY", "list"), w("the", "list", "id"))),
                       ("a part that is not the key", ex(w("a", "list"), w("the", "name"))),
                       ("a key of two parts", ex(w("a", "list"), w("the", "list", "id"), w("the", "name"))),
                       ("an EXISTS with no for", tr("(CExists (AWords " + w("a", "list") + "))"))):
        check(f"existence by the key leaves out {what}", R.exists_by_key(node, llx, rl) is None, what)
    lp = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(lpage)],
                        capture_output=True, text=True, check=True)
    lres = R.run(lpage, json.loads(lp.stdout))
    l10 = next(r for r in lres if r["label"] == "Operation 10")
    l11 = next(r for r in lres if r["label"] == "Operation 11")
    check("List Operation 10, said as Operation 11 says it, resolves to the carries condition",
          l10["verdict"] == "resolved" and l10["cond"]["pred"]["detail"] == carries.detail, l10)
    check("List Operation 11 stays the absence form", l11["verdict"] == "resolved" and "exists" in l11["cond"], l11)
    # the same words joined to a second condition keep their reading, whose consumers read the lookup (Due Date Operation 6
    # and 7, Actor Identity Operation 16): only a rule whose whole condition is the existence is read as the key carried
    dpage = ROOT / "library" / "atoms" / "due-date.idd"
    dp = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(dpage)],
                        capture_output=True, text=True, check=True)
    dres = R.run(dpage, json.loads(dp.stdout))
    d6 = next(r for r in dres if r["label"] == "Operation 6")
    check("an existence joined to a second condition keeps its lookup reading",
          d6["verdict"] == "resolved" and "and" in d6["cond"] and "exists" in d6["cond"]["and"][0], d6["cond"])
    # Event Log's page: a value the app supplies at the seam, a field of one owner per stream, omitted and empty,
    # and an event of the supplied stream that carries an id
    epage = ROOT / "library" / "atoms" / "event-log.idd"
    elx = R.build_lexicon(epage)
    ap = [elx.actions["Append"]]
    check("a Field of another owner", elx.field_of.get("next sequence number") == "Event Log", elx.field_of)
    # a field two records carry, `Field of: A and B`: another owner's where neither is the page's record, the page's own where one is
    ptext = epage.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as td:
        for owners, want, many in (("Event Log and Stream", "Event Log", ["Event Log", "Stream"]), ("Event and Event Log", None, None), ("Event Log, Stream and Extra", "Event Log", ["Event Log", "Stream", "Extra"])):
            q = Path(td) / "event-log.idd"
            q.write_text(re.sub(r"(Kind:\s+Field\nField of:\s+)Event Log(\nProjection: next_sequence_number)", lambda m: m.group(1) + owners + m.group(2), ptext, count=1), encoding="utf-8")
            qlx = R.build_lexicon(q)
            check(f"Field of: {owners}", (qlx.field_of.get("next sequence number"), qlx.fields_of.get("next sequence number")) == (want, many), (qlx.field_of, qlx.fields_of))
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
    # Ordering: a key of two parts, another record's key, the writing action, a key part's owner (since the unit `app:
    # lists keep the person's order, a new list at the bottom`, 2026-12-08, Ordering names a sequence by its own sequence
    # key, where it named it by the shared list id: the fixture's words follow the page)
    opage = ROOT / "library" / "atoms" / "ordering.idd"
    olx = R.build_lexicon(opage)
    check("a key of two parts", olx.keys == ["sequence key", "item id"] and olx.records == "entries"
          and olx.identities == {"sequence": "sequence key"} and olx.writing == "storage-failure", (olx.keys, olx.identities))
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
    check("the record a key part's owner holds", ie.shape == "lookup" and ie.detail.get("by") == ["sequence key", "item id"], ie)
    hp = R.resolve_pred("the item holds no entry in the sequence".split(), olx, [olx.actions["Remove Item"]])
    check("holds no entry in the sequence", hp.detail.get("predicate") == "exists" and hp.detail.get("negated") is True
          and set(hp.detail["where"]) == {"sequence key", "item id"}, hp)
    ins = R.resolve("the item in the sequence".split(), olx, mv)
    check("a key part's owner in the other record", ins.detail.get("input") == "item id"
          and ins.detail.get("in") == {"record": "sequence", "field": "sequence key"}, ins)
    rg = R.resolve("the whole numbers from the first place to the last".split(), olx, mv)
    check("a range between two Terms", rg.detail.get("range") == {"from": "first place", "to": "last place"}, rg)
    nw = R.resolve("the entry 's new place".split(), olx, mv)
    check("a field as the call leaves it", nw.detail.get("new") is True and nw.detail.get("field") == "place", nw)
    ro = [olx.actions["Read Order"]]
    ev6 = R.resolve("EVERY entry 's item id , first place to last".split(), olx, ro)
    check("every record's field in a Term's order", ev6.detail.get("which") == "every"
          and ev6.detail.get("order") == {"field": "place", "dir": "rising"}, ev6)
    e7 = R.resolve("an empty list for a sequence key whose sequence holds no entry".split(), olx, ro)
    check("an empty list for an unmatched input", e7.detail == {"constant": "empty", "unmatched": "sequence key"}, e7)
    ores = R.run(opage, json.loads(subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest",
                                                  str(opage)], capture_output=True, text=True, check=True).stdout))
    op1 = next(r for r in ores if r["label"] == "Operation 1")
    check("a bare noun phrase shares the comparison after it", op1["verdict"] == "resolved"
          and [c["cmp"] for c in op1["cond"]["or"]] == ["Equals", "Equals"]
          and [c["left"]["detail"]["input"] for c in op1["cond"]["or"]] == ["sequence key", "item id"], op1)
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
    # Task's Restore (unit `build: Task takes Restore, and the screen offers Undo`): a Term naming a record that carries
    # an optional field, the take-out that names it both ways, the answered ids in order, an empty answer, and what a
    # journal record carries
    rm = R.resolve_pred("the task is removed".split(), lx, [lx.actions["Edit"]])
    check("`the task is removed` reads Term removed: the removal instant present",
          rm.detail.get("predicate") == "present" and rm.detail.get("field") == "removal instant"
          and rm.detail.get("negated") is False, rm)
    dlt = [lx.actions["Delete List Tasks"]]
    to = R.effect_object("take out", "EVERY task carrying the list id out of the tasks , pending AND done , removed AND "
                                     "not removed".split(), lx, dlt)
    check("a take-out names a Term both ways", [x.shape for x in to] == ["lookup", "member", "member", "qualifier",
                                                                          "qualifier"]
          and [x.detail.get("negated") for x in to[3:]] == [False, True], to)
    ids = R.resolve("the task id of EVERY task the call takes out , in order of addition instant , earliest first , "
                    "then by task id ascending".split(), lx, dlt)
    check("the taken records' ids, in a stated order", ids.detail.get("taken out") is True
          and ids.detail.get("project") == "task id"
          and ids.detail.get("order") == [{"field": "addition instant", "dir": "rising"},
                                          {"field": "task id", "dir": "rising"}], ids)
    none = R.resolve("no task ids".split(), lx, dlt)
    check("`no task ids` is an empty answer", none.detail == {"constant": "empty list", "of": "task id"}, none)
    by = {r["label"]: r for r in res}
    for lab, want in (("Operation 75", ["effect", "constant", "lookup"]), ("Operation 76", ["effect", "constant", "field"])):
        check(f"{lab}: what a task events record carries", by[lab]["verdict"] == "resolved"
              and [s["shape"] for s in by[lab]["shapes"]] == want, by[lab])
    o28 = [s for s in by["Operation 28"]["shapes"] if s["shape"] == "lookup"]
    # Task at the final shape (bb99f9c8) took back Operation 28's words of before Final Critique 34 (1382c67a): the
    # active set spelled out, a pending task of the list id that carries no removal instant, so the lookup again reads
    # the second relative clause and not Term active set
    check("Operation 28: a pending task of the list id the call carries, no removal instant", len(o28) == 1
          and o28[0]["detail"]["record"] == "task"
          and o28[0]["detail"]["filter"].get("state") == "pending"
          and o28[0]["detail"]["filter"].get("carrying", {}).get("detail", {}).get("input") == "list id"
          and o28[0]["detail"]["filter"].get("absent") == "removal instant", o28)
    tcode = [r for r in res if r.get("kind") == "code"]
    # Task at the final shape (bb99f9c8) added Read Active, Operation 93 to 98, in cross.md's words (planning,
    # 2026-12-24 20:50Z); Operation 94's "task outside the active set of the list id" reads as a record outside a set
    # the page's Term defines (unit `tooling: Task, Permissions and Assignment lower whole again`)
    # GRACE-lang Closed vocabulary 36 (unit `tooling: an action's one answer is read from its signature`): Complete,
    # Reopen, Delete, Restore and Move answer ok from their signatures, five rules more, each resolved
    check("Task resolves every code-bearing rule but the seam rule", len(tcode) == 98
          and [r["label"] for r in tcode if r["verdict"] != "resolved"] == ["Identity 4"],
          [(r["label"], r.get("phrase")) for r in tcode if r["verdict"] != "resolved"])
    # Permissions (unit `build: Permissions lowers by form`): the record named `grant record` in Term records is the
    # `grant` the rules say; its state is `status` (Term value sets), not `grant state`
    # Permissions as its demo was built from it (built_page; FC27 moved the page ahead of its build, b8ef3b6a)
    import built_page
    ppage = built_page.page("permissions")
    plx = R.build_lexicon(ppage)
    check("a record named `X record` is X, and a status value set is its state",
          plx.record == "grant" and plx.records == "grants" and plx.state == "status" and plx.state_proj == "status"
          and lx.state == "task state" and lx.state_proj == "state", (plx.record, plx.state, plx.state_proj, lx.state))
    pres = R.run(ppage, json.loads(subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest",
                                                    str(ppage), "--json"], capture_output=True, text=True,
                                                   check=True).stdout))
    rev = [plx.actions["Revoke"]]
    st = R.effect_object("stand", "the grant in revoked".split(), plx, rev)
    check("stand sets the page's state, status", st[1].detail == {"member": "revoked", "sets": "status"}, st)
    act = R.resolve("an active grant".split(), plx, [plx.actions["Grant"]])
    check("a member before the record filters on its state", act.shape == "lookup"
          and act.detail["filter"] == {"state": "active"}, act)
    i8 = R.effect_object("leave", "EVERY grant other than the grant the grant id identifies".split(), plx, rev)
    check("leave every record but the one the key addresses", i8[0].shape == "lookup"
          and i8[0].detail["every"] is True and i8[0].detail["except"] == "addressed", i8)
    o33 = R.resolve("the grant id of that grant".split(), plx, [plx.actions["Grant"]])
    check("the field of that record", o33.shape == "field" and o33.detail["field"] == "grant id"
          and o33.detail["which"] == "that", o33)
    resolved = {r["label"] for r in pres if r["kind"] == "code" and r["verdict"] == "resolved"}
    check("Permissions resolves Identity 8, Operation 1, 10, 27, 33, 34, 36 and 37",
          {"Identity 8", "Operation 1", "Operation 10", "Operation 27", "Operation 33", "Operation 34",
           "Operation 36", "Operation 37"} <= resolved, sorted(resolved))
    perm = [plx.actions["Permitted"]]
    o16 = R.resolve("EXACTLY ONE OF permitted , denied".split(), plx, perm)
    check("EXACTLY ONE OF the action's answer arms", o16.shape == "arms" and o16.detail["one of"] == ["permitted", "denied"], o16)
    o18 = R.resolve("denied for a pair no active grant matches".split(), plx, perm)
    check("an answer where no record matches the Term", o18.shape == "member" and o18.detail["member"] == "denied"
          and o18.detail["where"]["matches"] == "pair" and o18.detail["where"]["none"]["filter"] == {"state": "active"}, o18)
    si = R.resolve("a string input".split(), plx, perm)
    check("a string input is every string input of the action", si.shape == "inputs"
          and si.detail["inputs"] == ["subject ref", "action scope"] and si.detail["any"] is True, si)
    psr = R.resolve("the pair 's subject reference".split(), plx, perm)
    check("a member of Term pair is the input the field projects", psr.shape == "input"
          and psr.detail["input"] == "subject ref" and psr.detail["member of"] == "pair", psr)
    psc = R.resolve("the pair 's action scope".split(), plx, perm)
    check("a member of Term pair named as the input is the input", psc.shape == "input"
          and psc.detail["input"] == "action scope", psc)
    gc1 = R.effect_object("record", "EXACTLY ONE grant in all".split(), plx, [plx.actions["Grant"]])
    check("record EXACTLY ONE record in all", gc1[0].shape == "lookup" and gc1[0].detail.get("in all") is True
          and gc1[0].detail["new"] is True, gc1)
    pcode = [r for r in pres if r["kind"] == "code"]
    # (since Final Critique 27 to 31, the page the demo is built from at cb2c034a, whose Read takes a filter, Operation
    # 40 and 41 resolved: Grant concurrency 3 and 4, String 9 and 10 stop here and the lowering holds each by its form,
    # lower_actions.held_stopped; every other resolves)
    held = ["Grant concurrency 3", "Grant concurrency 4", "String 9", "String 10"]
    # Revoke answers ok from its signature (GRACE-lang Closed vocabulary 36), one rule more, resolved
    check("Permissions resolves every code-bearing rule but the four the lowering holds by form", len(pcode) == 34
          and sorted(r["label"] for r in pcode if r["verdict"] != "resolved") == sorted(held),
          (len(pcode), [(r["label"], r.get("phrase")) for r in pcode if r["verdict"] != "resolved"]))
    # an app page (unit `tooling: the resolver reads an app page's actions and gates`): its actions are the rows of its
    # Actions table and each row's atom calls; the gate form; the checks and the answers the first slice needs
    apage = ROOT / "library" / "apps" / "shared-todo" / "index.md"   # the plain Todo's page left at a7d4b40e
    check("an app page is one by its Actions table, and an atom page is not",
          R.is_app_page(apage.read_text(encoding="utf-8")) and not R.is_app_page(PAGE.read_text(encoding="utf-8")), None)
    alx = R.build_app_lexicon(apage)
    names = list(alx.actions)
    arows = [ln for ln in apage.read_text(encoding="utf-8").split("\n## Actions\n", 1)[1].split("\n## ", 1)[0].splitlines()
             if ln.startswith("| ") and not ln.startswith("| Action |")]   # the count, read from the page's own table
    dl = [(c.atom, c.action) for c in alx.actions["delete list"].calls]
    ad = [(c.atom, c.action) for c in alx.actions["add task"].calls]
    check("an app's actions are its table's rows, each with its atom calls in the row's order",
          len(names) == len(arows) and names[0] == "make list" and dl == [("List", "Delete List")]
          and ad == [("Task", "Add"), ("task Ordering", "Place Item"), ("list Ordering", "Place Item")], (names, dl, ad))
    # an atom the page lists twice is two atom instances, each named by its instance name (unit `app: lists keep the
    # person's order, a new list at the bottom`, 2026-12-08: task Ordering and list Ordering)
    check("an atom listed twice is two instances, each by its instance name",
          [a for a in alx.atoms if a.endswith("Ordering")] == ["task Ordering", "list Ordering"], list(alx.atoms))
    rc, _ = R.row_calls("task Ordering's Move Item (App check 1), counted in the sequence task Ordering's Read Order gives",
                        alx.atoms)
    check("a call named in a noun's relative clause is no call of the row", [(c.atom, c.action) for c in rc]
          == [("task Ordering", "Move Item")], rc)
    rs = alx.actions["request sign up"].calls
    rr = alx.actions["request reset"].calls
    check("a branch on a call's answer: `where it answers none,` puts the calls after it under the last call's answer, "
          "and `no further call` admits none",
          [c.when for c in rs] == [None, (0, "none"), (0, "none"), (0, "none")]
          and [c.when for c in rr] == [None] + [(0, "found")] * 3
          # reassign (unit `to-do app: one Assignee control`): Reassign For Task under Active For's answer of an assignment,
          # Assign under its none (Assignment Operation 26), the reads and the list touch under neither
          and [c.when for c in alx.actions["reassign"].calls] == [None, None, None, (2, "assignment"), (2, "none"), None]
          and all(c.when is None for n, a in alx.actions.items()
                  if n not in ("request sign up", "request reset", "make list", "invite", "sign in with a provider",
                               "set my place", "move to list", "delete account", "reassign")
                  for c in a.calls), ([c.when for c in rs], [c.when for c in rr]))
    apre = json.loads(subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(apage)],
                                     capture_output=True, text=True, check=True).stdout)
    ares = {r["label"]: r for r in R.run(apage, apre)}
    # Shared Todo's need line names each action's scopes (bonds.md Term per-action field); the `MUST NOT gate` form
    # (`ungated`) and the check of it went with the plain Todo's page (a7d4b40e): Shared Todo's App permission 3 left on
    # 2026-12-25, so no standing page holds the form (report.md, *For planning: code no page reaches*)
    cov = R.gate_cover(alx, list(ares.values()))
    check("the need gates its actions on the scopes it names, every other action ungated, none gated twice",
          alx.gates is not None and len(alx.gates) == 30
          and cov["need"]["rename list"] == ["<list id>:author"] and cov["need"]["read list"] == ["<list id>:member"]
          and alx.gates["complete"] == [{"scope": "<list id>:member", "of": "list id", "standing": "member"}]
          and sum(g == ["<list id>:author"] for g in cov["need"].values()) == 14
          and "make list" in cov["ungated"] and cov["none"] == [] and cov["twice"] == [] and cov["faults"] == [],
          (alx.gates, cov))
    c1 = ares["App check 1"]
    check("a check confirms an atom call's answer: the read each action's row names, the record it answers",
          c1.get("form") == "confirm" and c1["call"] == {"atom": "Task", "action": "the read the row names"}
          and c1["per action"]["edit task"] == {"action": "Read"} and c1["per action"]["move task"] == {"action": "Read Active"}
          and c1["answers"]["record carrying"] == "task id", c1)
    # a check's refusal where a call answers none (App check 8, 5) and `answer a field` / `answer none where` (App check
    # 20, 21) went with the plain Todo's page (a7d4b40e): Shared Todo holds neither form (report.md)
    a3 = ares["App answer 3"]
    check("an action that writes answers its first writing call's answer, the rules' exceptions out",
          a3.get("form") == "answer of a call" and a3["per action"]["rename list"]["answer of"] == ["List", "Rename List"]
          and "add task" in a3["but"] and "request sign up" in a3["but"]
          and "sign in" in a3["but"] and "sign in" not in a3["actions"], a3)    # sign in's row names its answer (Session's Issue)
    # a confirm of one record's field (App check 17) and carry a count (App check 19) went with the plain Todo's page
    # (a7d4b40e): Shared Todo holds neither form (report.md)
    # make list answers a Make List's id too, but its row names the answer itself (the list id List's Make List answers, the first
    # call's where the call is a repeat: unit `app: a repeat after a lost answer makes no second list, agent or invitation`), so
    # App answer 3 leaves it to the row, as it leaves make agent and invite
    check("make list, make agent and invite answer as their rows say, not as App answer 3's first writing call",
          all(x in a3["but"] and x not in a3["per action"] for x in ("make list", "make agent", "invite")), a3["but"])
    check("delete list answers its first writing call's answer, List's Delete List",
          a3["per action"]["delete list"] == {"answer of": ["List", "Delete List"]}, a3["per action"]["delete list"])
    # unit `app: Todo names each action's inputs and answers`: the Inputs column, two calls of one action, the joins
    check("the Inputs column: each action's inputs in the call's order, optional marked, none for none",
          alx.actions["edit task"].inputs == [{"name": n, "optional": False} for n in ("list id", "task id", "new description")]
          + [{"name": "new note", "optional": True}]
          and alx.actions["finish sign up"].inputs[-1] == {"name": "user name", "optional": True}
          and alx.actions["sign out"].inputs == [], (alx.actions["edit task"].inputs, alx.actions["sign out"].inputs))
    check("a row naming one atom action twice is two calls", [(c.atom, c.action) for c in alx.actions["make list"].calls]
          == [("Idempotency Result Memo", "Read Result"), ("List", "Make List"), ("Actor Identity", "Read Actor"),
              ("Permissions", "Read"), ("Permissions", "Grant"), ("Permissions", "Grant"), ("Permissions", "Grant"),
              ("Permissions", "Grant"), ("list Ordering", "Place Item"), ("list Ordering", "Place Item"),
              ("Idempotency Result Memo", "Keep Result")],
          alx.actions["make list"].calls)
    # read my lists' records come from its row (lower_app.py's from_bonds): Permissions' Read of a filter (unit `tooling:
    # the tools read Permissions' Read of a filter, and its designs land`, 2026-12-25); the plain Todo's App check 6, the
    # `EVERY <record> whose <key> an active grant of the caller names` that stopped, went with its page (a7d4b40e), and
    # Shared Todo's App check 6 left on 2026-12-25 (report.md)
    import lower_app as LA
    trm = LA.from_bonds(R, alx, "read my lists", apage.read_text(encoding="utf-8"), {})
    tnb = trm["every"]["where"][0]["named by"]
    check("the row's records: Permissions' Read of a filter naming the caller and active, the key the scope `member` "
          "names, the record the key's call answers found",
          (tnb["atom"], tnb["read"]) == ("Permissions", "Read")
          and tnb["filter"] == {"subject reference": "the caller", "status": "active"}
          and tnb["scope"]["standing"] == "member" and tnb["state"]["member"] == "active"
          and trm["every"]["where"][1]["answers"] == {"arm": "found"}
          and trm["none outside"] == {"rule": "the read my lists row", "of": "the read my lists row"}, trm)
    # `answer every` (App check 13), none outside and `order` (App check 10, 11, 15) and `carry` (App check 12, 16) went
    # with the plain Todo's page (a7d4b40e): Shared Todo holds none of the forms (report.md)
    a1 = ares["App answer 1"]
    check("a rule needing a choice the page makes in no form stops and names it",
          a1["verdict"] == "stop" and a1["phrase"] == "the action" and "prose" in a1["why"], a1)
    try:
        R.call_args(R.Call("Task", "Read", 0), "of the description the call carries".split(), alx)
        stopped = False
    except R.Stop:
        stopped = True
    check("an input no input of the atom's action reads stops", stopped, None)
    # Session (unit `build: Session lowers by form`, sitting 2)
    slx = R.build_lexicon(ROOT / "library" / "atoms" / "session.idd")
    # since `atom: Session at the final shape` (1dadd2b1) the page's maximum length carries its default in a Term
    # entry of its own, and Term bounds names it with a plain parenthesis: the resolver reads the entry first
    # (and since `spec-first: the tools read a set where the page says it once` Term bounds is the bare list: the bound's words are its Term line's)
    check("Term bounds names Session's four bounds, maximum length's words at its own Term entry",
          slx.bounds == {"token entropy", "default session duration", "zero duration", "maximum length"}
          and slx.terms["maximum length"].startswith("the cap per string input")
          and "1,024 code points where a deployment declares none" in slx.terms["maximum length"],
          (sorted(slx.bounds), slx.bound_text.get("maximum length"), slx.terms.get("maximum length")))
    # a set said where the page says it once (unit `spec-first: the tools read a set where the page says it once, and the pages the script left follow`):
    # `listed` gives a Term line with the vocabulary line's members in front, a name with no Term line its members alone, and `terms` is as it was
    ilx = R.build_lexicon(ROOT / "library" / "atoms" / "invitation.idd")
    alx = R.build_lexicon(ROOT / "library" / "atoms" / "actor-identity.idd")
    check("a set's Term line is read with its members in front, and a name the page gives no Term line has them alone",
          alx.listed("registry answer").startswith("material | unknown-actor | unreachable \u2014 ")
          and alx.listed("registry answer").split(" \u2014 ", 1)[1] == alx.terms["registry answer"]
          and "attestation field" not in alx.terms and alx.listed("attestation field").startswith("attestation id | action reference |")
          and ilx.listed("stored terminal") == "accepted | declined | revoked" and "stored terminal" not in ilx.terms
          and alx.listed("no such set") == "",
          (alx.listed("registry answer")[:70], alx.listed("attestation field")[:50], ilx.listed("stored terminal")))
    # a record named for its record, answered as its signature spells it (`answers deletion_record | none`), reads `the deletion record`
    dlx = R.build_lexicon(ROOT / "library" / "atoms" / "deletion-record.idd")
    check("a record named for its record is answered as the page's signature spells it, and read as `the deletion record` was",
          dlx.record == "deletion record" and dlx.actions["Read Deletion Record"].answers[0] == "the deletion record",
          (dlx.record, dlx.actions["Read Deletion Record"].answers))
    # a declaration is said once (unit `spec-first: a declaration is said once, first on List, Credential and Task`): a bound's words are its
    # own Term line's, and a page whose Term bounds line puts them in a parenthesis and has no such line has them from there
    check("a bound's words are its Term line's, and the parenthesis where the page has no such line",
          slx.bound_words("maximum length") == slx.terms["maximum length"]
          and R.Lexicon(bounds={"a"}, bound_text={"a": "the cap"}).bound_words("a") == "the cap"
          and R.Lexicon(bounds={"a"}, bound_text={"a": "the cap"}, terms={"a": "the floor"}).bound_words("a") == "the floor",
          (slx.bound_words("maximum length"),))
    llx = R.build_lexicon(ROOT / "library" / "atoms" / "list.idd")
    check("List's one bound has its words from its own Term line, the Term bounds line naming it alone",
          llx.bounds == {"string cap"} and not llx.bound_text and llx.bound_words("string cap").startswith("the bound on a list id's length"),
          (llx.bounds, llx.bound_text))
    tlx = R.build_lexicon(ROOT / "library" / "atoms" / "task.idd")
    check("Task's state set is the value set's, its Term line saying what the state is and no member",
          tlx.fields["task state"] == "state" and tlx.members.get("pending") == "task state" and tlx.members.get("done") == "task state"
          and "recorded and unfinished, or finished" not in tlx.members,
          (tlx.fields.get("task state"), sorted(tlx.members)[:6]))
    # the split at the top level, on a page of the test's own: a comma or a semicolon inside a parenthesis splits nothing
    with tempfile.TemporaryDirectory() as d:
        tp = Path(d) / "bounds.idd"
        tp.write_text("# Bounds\n\nTerm bounds: zero duration (the floor a duration must exceed); maximum length "
                      "(the cap per string input, 1,024 where a deployment declares none; a filter's value takes "
                      "the cap of its field), page size.\n", encoding="utf-8")
        blx = R.build_lexicon(tp)
    check("Term bounds split at its top level", blx.bounds == {"zero duration", "maximum length", "page size"}
          and "1,024 where a deployment declares none; a filter's value" in blx.bound_text["maximum length"],
          (sorted(blx.bounds), blx.bound_text))
    iss, rev = [slx.actions["Issue"]], [slx.actions["Revoke"]]
    g50 = R.effect_object("give", "the session the principal reference the call carries".split(), slx, iss)
    check("give from the input the field projects to", g50[0].detail["field"] == "principal reference"
          and g50[1].detail["input"] == "principal ref", g50)
    g31 = R.effect_object("give", "the session the reason the call carries as the revocation reason".split(), slx, rev)
    check("give ... as the field", g31[0].detail["field"] == "revocation reason" and g31[1].detail["input"] == "reason", g31)
    g62 = R.resolve("the session id the host allocated for the call".split(), slx, iss)
    check("a second value the host allocates (an Identity rule names it)", g62.detail == {"constant": "allocated",
          "field": "session id"}, g62)
    c19 = R.carry_object("principal reference and expiry instant in a valid answer".split(), slx)
    check("carry: the fields an answer member holds", c19.detail["fields"] == ["principal reference", "expiry instant"]
          and c19.detail["in member"] == "valid", c19)
    # sitting 3 and 4
    rd = [slx.actions["Read"]]
    n14 = R.resolve_pred("the session token digest names no session".split(), slx, [slx.actions["Validate"]])
    check("names no <record>: the key's lookup, negated", n14.detail["predicate"] == "exists" and n14.detail["negated"]
          and "session token digest" in n14.detail["where"], n14)
    l16 = R.resolve_pred("the session is lapsed".split(), slx, [slx.actions["Validate"]])
    check("the <record> is <Term>: the Term's condition", l16.detail["predicate"] == "term" and l16.detail["term"] == "lapsed", l16)
    m37 = R.resolve("EVERY session the filter matches".split(), slx, rd)
    check("the records a structured input matches", m37.shape == "lookup" and m37.detail["matches input"] == "filter", m37)
    e53 = R.resolve("no session".split(), slx, rd)
    check("no <record>: the empty answer", e53.detail == {"constant": "empty"}, e53)
    o64 = R.resolve("the sessions in issuance instant order , earliest first , then by session id ascending".split(), slx, rd)
    check("the page's named order", o64.shape == "order" and o64.detail["by"] == ["issuance instant", "session id"], o64)
    c60 = R.carry_object("revoked by reference and revocation reason on EVERY answered session [Revoke] stood in revoked".split(), slx)
    check("carry: each answered record an action put in a state", c60 is not None and c60.detail["stood by"] == "Revoke", c60)
    scode = [r for r in R.run(ROOT / "library" / "atoms" / "session.idd", json.loads(subprocess.run(
        [sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(ROOT / "library/atoms/session.idd"), "--json"],
        capture_output=True, text=True, check=True).stdout)) if r["kind"] == "code"]
    check("Session resolves every code-bearing rule but Identity 14, the seam check", [r["label"] for r in scode
          if r["verdict"] != "resolved"] == ["Identity 14"], [(r["label"], r.get("phrase")) for r in scode if r["verdict"] != "resolved"])
    # Actor Identity (unit `build: Actor Identity lowers by form`, sitting 2)
    alx = R.build_lexicon(ROOT / "library" / "atoms" / "actor-identity.idd")
    check("Term value sets joined by full stops", alx.members.get("held") and alx.members.get("material") == "registry answer",
          {k: v for k, v in alx.members.items() if k in ("held", "material")})
    # a set named for an action splits as one named in lower case does (unit `proof: generated checks for Permissions`:
    # `status = active | revoked; the Grant rejection — ...; the Revoke rejection — not-known | not-active | ...` once
    # gave not-active to the status, and the printed state union a member no grant stands in)
    qlx = R.build_lexicon(ROOT / "library" / "atoms" / "permissions.idd")
    check("Term value sets: a set named for an action splits from the set ahead of it",
          qlx.members.get("not-active") == "the Revoke rejection" and qlx.members.get("revoked") == "status"
          and [m for m, of in qlx.members.items() if of == "status"] == ["active", "revoked"],
          {k: v for k, v in qlx.members.items()})
    att = [alx.actions["Attest"]]
    p1 = R.resolve("the proof the deployment supplies at the seam".split(), alx, att)
    check("a field the seam supplies, the rule saying so", p1.detail == {"constant": "supplied", "term": "proof",
          "field": "proof"}, p1)
    a47 = R.resolve("the actor 's actor id".split(), alx, [alx.actions["Read Actor"]])
    check("a field of the page's other record", a47.detail.get("record") == "actor" and a47.detail.get("field") == "actor id", a47)
    # Actor Identity, sitting 3
    o2 = R.effect_object("record", "EXACTLY ONE attestation per admitted attest".split(), alx, att)
    check("EXACTLY ONE <record> per admitted <action>", o2[0].detail.get("new") and o2[0].detail["record"] == "attestation", o2)
    o43 = R.effect_object("record", "EXACTLY ONE actor per admitted call".split(), alx, [alx.actions["Mint Actor Id"]])
    check("EXACTLY ONE of the page's other record per admitted call", o43[0].detail.get("record") == "actor", o43)
    p36 = R.resolve_pred("a revocation status names the credential revoked".split(), alx, att)
    check("<Term value> names <thing> <word>", p36.detail.get("predicate") == "names" and p36.detail["as"] == "revoked", p36)
    c32 = R.resolve("no cached verification result".split(), alx, [alx.actions["Verify"]])
    check("a cache the page says an implementation MAY keep", c32.detail.get("cache") == "verification result"
          and c32.detail["may"] == "Verification caching 1", c32)
    a5 = R.resolve("the cached result without the seam 's proof check".split(), alx, [alx.actions["Verify"]])
    check("the cache's answer, a seam value not taken", a5.detail.get("answer") and a5.detail.get("without") == "proof check", a5)
    ares_ = {r["label"]: r for r in R.run(ROOT / "library" / "atoms" / "actor-identity.idd", json.loads(subprocess.run(
        [sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(ROOT / "library/atoms/actor-identity.idd")],
        capture_output=True, text=True, check=True).stdout))}
    r42 = ares_["Operation 42"]
    check("a record verb the page declares, with `as of`", r42["shapes"][0]["detail"].get("verb") == "read"
          and r42["shapes"][1]["detail"]["as of"]["detail"]["field"] == "attestation instant", r42)
    acode = [r for r in ares_.values() if r["kind"] == "code"]
    check("Actor Identity resolves every code-bearing rule but Identity 12, the seam check",
          [r["label"] for r in acode if r["verdict"] != "resolved"] == ["Identity 12"],
          [(r["label"], r.get("phrase")) for r in acode if r["verdict"] != "resolved"])
    # Profile (build: Profile lowers by form, sitting 2)
    plx = R.build_lexicon(ROOT / "library" / "atoms" / "profile.idd")
    check("State 1's fields split at AND", sorted(plx.fields) == ["creation instant", "email", "owner", "user name"],
          plx.fields)
    pcr = [plx.actions["Create"]]
    o4 = R.resolve_pred("a profile carries the actor id as the profile 's owner".split(), plx, pcr)
    check("<input> as the <record>'s <field>", o4.detail.get("where", {}).get("owner", {}).get("detail", {})
          .get("input") == "actor id", o4)
    g1 = R.effect_object("give", "the profile the normalized email".split(), plx, pcr)
    check("a derived value given to the field it is held as", g1[0].detail.get("field") == "email", g1)
    p12 = R.resolve_pred("the profile carries a user name".split(), plx, [plx.actions["Set User Name"]])
    check("an optional field's presence", p12.detail.get("predicate") == "present" and not p12.detail["negated"]
          and p12.detail["field"] == "user name", p12)
    p23 = R.resolve_pred("the profile carries no user name".split(), plx, [plx.actions["Set User Name"]])
    check("an optional field's absence", p23.detail.get("negated") is True, p23)
    o8 = R.effect_object("record", "the profile with no user name".split(), plx, pcr)
    check("record the <record> with no <field>", o8[0].detail.get("new") and o8[1].detail.get("absent"), o8)
    p19 = R.resolve_pred("the email the call carries is no string".split(), plx, [plx.actions["Find By Email"]])
    check("<input> is no string", p19.detail.get("predicate") == "malformed" and p19.detail["by type"] == "string", p19)
    pres = {r["label"]: r for r in R.run(ROOT / "library" / "atoms" / "profile.idd", json.loads(subprocess.run(
        [sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(ROOT / "library/atoms/profile.idd")],
        capture_output=True, text=True, check=True).stdout))}
    r15 = pres["Operation 15"]
    m15 = next(x for x in r15["shapes"] if x["shape"] == "member")
    check("answer <member>, carrying <values>", m15["detail"]["member"] == "found"
          and [c["detail"].get("field") or c["detail"].get("term") for c in m15["detail"]["carries"]]
          == ["email", "user name", "display name", "creation instant"], m15)
    after = lambda r, verb: r["shapes"][[x["detail"].get("verb") for x in r["shapes"]].index(verb) + 1]["detail"]
    check("the page's own verb erase, every version", after(pres["Profile 6"], "erase").get("versions") == "every",
          pres["Profile 6"])
    check("the page's own verb clear, an optional field", after(pres["Operation 12"], "clear").get("absent"),
          pres["Operation 12"])
    check("the page's own verb identify, a lookup by a field", after(pres["Identity 2"], "identify").get("by")
          == ["email"], pres["Identity 2"])
    check("stamp the record's own field, the possessive taken off", pres["Profile 2"]["shapes"][1]["detail"]["field"]
          == "creation instant", pres["Profile 2"])
    pcode = [r for r in pres.values() if r["kind"] == "code"]
    check("Profile resolves every code-bearing rule", all(r["verdict"] == "resolved" for r in pcode),
          [(r["label"], r.get("phrase")) for r in pcode if r["verdict"] != "resolved"])
    # Credential (build: Credential lowers by form, sitting 2)
    clx = R.build_lexicon(ROOT / "library" / "atoms" / "credential.idd")
    creg, crot, crd = [clx.actions["Register"]], [clx.actions["Rotate"]], [clx.actions["Read"]]
    check("an admitted <signature> names the action", R.subject_actions("An admitted register".split(), clx) == creg,
          R.subject_actions("An admitted register".split(), clx))
    check("a Term naming the actions it covers", [a.name for a in R.subject_actions("a transitioning write".split(), clx)]
          == ["Rotate", "Revoke"], R.subject_actions("a transitioning write".split(), clx))
    e5 = R.resolve("a supplied expiry instant".split(), clx, creg)
    check("a supplied <field>, the input that fills it", e5.detail == {"input": "expires at", "field": "expiry instant",
          "supplied": True, "optional": True}, e5)
    m2 = R.resolve("the empty materials".split(), clx, creg)
    check("a Term's plural, its set", m2.detail.get("term") == "empty material" and m2.detail.get("set"), m2)
    # The answers of 7605cb33 took `unbounded` off Term default validity, which now only EXCEEDS zero; a call that
    # wants no deadline carries `no-expiry` (Term no expiry), so nothing on the page reads `unbounded` and it stops
    try:
        R.resolve(["unbounded"], clx, creg)
        check("`unbounded` stops: no bound's Term allows it", False, "resolved a value the page no longer holds")
    except R.Stop as e:
        check("`unbounded` stops: no bound's Term allows it", e.phrase == "unbounded", e)
    v11 = R.effect_object("record", "the verifier derived from the credential material as the verifier".split(), clx, creg)
    check("record the <field> derived from the <input> as the <field>, by the page's derivation Term",
          len(v11) == 1 and v11[0].detail == {"by": "derive", "field": "verifier", "function": "derivation function"}, v11)
    v59 = R.effect_object("record", "the verifier derived from the new credential material as the successor 's verifier"
                          .split(), clx, crot)
    check("... as the <role>'s <field>, into the record in the role", len(v59) == 1 and v59[0].detail.get("field") == "verifier"
          and v59[0].detail["on"]["role"] == "successor" and v59[0].detail["on"]["which"] == "new", v59)
    try:
        R.effect_object("record", "the verifier derived from the new credential material as the verifier".split(), clx, creg)
        check("... from an input the action lacks stops", False, "resolved")
    except R.Stop as e:
        check("... from an input the action lacks stops", "no input of the action" in str(e), e)
    n14 = R.resolve("now as registration instant".split(), clx, creg)
    check("<value> as <field>", n14.detail.get("as") == "registration instant", n14)
    o43 = R.effect_object("record", "revoked by reference , reason as revocation reason and now as revocation instant"
                          .split(), clx, [clx.actions["Revoke"]])
    check("record a list of values, each into its field", [R.held_field(x, clx) for x in o43]
          == ["revoked by reference", "revocation reason", "revocation instant"], o43)
    o71 = R.effect_object("record", "no expiry instant".split(), clx, creg)
    check("record no <field>", o71[0].detail.get("absent") and o71[0].detail["field"] == "expiry instant", o71)
    d13 = R.effect_object("record", "the default expiry as the expiry instant".split(), clx, creg)
    check("a declared-arithmetic Term into the field the rule names", R.held_field(d13[0], clx) == "expiry instant", d13)
    d62 = R.effect_object("record", "the default expiry as the successor 's expiry instant".split(), clx, crot)
    check("... in the record of a role", R.held_field(d62[0], clx) == "expiry instant" and d62[0].detail["on"]["role"]
          == "successor", d62)
    f26 = R.effect_object("record", "a field".split(), clx, [clx.actions["Verify"]])
    check("MUST NOT record a field, a frame over every field", f26[0].detail.get("any") is True, f26)
    r51 = R.resolve("EVERY matching credential".split(), clx, crd)
    check("EVERY matching <record>, by the filter's Term", r51.detail == {"record": "credential", "every": True,
          "matches input": "filter"}, r51)
    cres = {r["label"]: r for r in R.run(ROOT / "library" / "atoms" / "credential.idd", json.loads(subprocess.run(
        [sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(ROOT / "library/atoms/credential.idd")],
        capture_output=True, text=True, check=True).stdout))}
    # `another effective-active credential EXISTS for the pair` (Operation 65), as `no effective-active credential EXISTS for the pair` (Operation 18) is said
    p65 = next((x["detail"] for x in cres["Operation 65"]["shapes"] if x["shape"] == "predicate" and x["detail"].get("predicate") == "exists"), {})
    check("another record than the addressed one, holding a Term", p65.get("except") == "addressed" and p65["term"] == "effective-active credential"
          and p65["for"] == "pair" and p65["record"] == "credential", cres["Operation 65"])
    cw = lambda *ws: " ".join(f"(ConsW w_{x} " for x in ws[:-1]) + f"(BaseW w_{ws[-1]})" + ")" * (len(ws) - 1)
    cex = lambda head, *keys: R.parse_tree("(CExistsFor " + " ".join(f"(AWords {x})" for x in (head, *keys)) + ")")
    for what, node in (("a record that is not the page's", cex(cw("another", "effective-active", "task"), cw("the", "pair"))),
                       ("a class the page has no Term for", cex(cw("another", "credential"), cw("the", "pair"))),
                       ("a pair the page has no Term for", cex(cw("another", "effective-active", "credential"), cw("the", "nothing"))),
                       ("no article before the pair", cex(cw("another", "effective-active", "credential"), cw("pair"))),
                       ("the absence form", cex(cw("no", "effective-active", "credential"), cw("the", "pair"))),
                       ("a key of two parts", cex(cw("another", "effective-active", "credential"), cw("the", "pair"), cw("the", "credential", "id")))):
        check(f"`another ... EXISTS for the pair` leaves out {what}", R.exists_another(node, clx) is None, what)
    check("`another effective-active credential EXISTS for the pair` is read", R.exists_another(
        cex(cw("another", "effective-active", "credential"), cw("the", "pair")), clx) is not None, None)
    check("retain, a frame with what is kept beyond it", after(cres["Operation 17"], "retain").get("beyond", {})
          .get("detail", {}).get("field") == "verifier", cres["Operation 17"])
    check("check BEFORE, a frame on the order of steps", after(cres["Operation 20"], "check").get("before", {})
          .get("detail", {}).get("term") == "window reading", cres["Operation 20"])
    check("order the answer by a field, then a tie-break", after(cres["Operation 69"], "order").get("by")
          == ["registration instant", "credential id"], cres["Operation 69"])
    check("assign the key a Term's value", after(cres["Operation 9"], "assign").get("as") == "credential id",
          cres["Operation 9"])
    # Credential, sitting 3: Rotate's two records, by the roles Term actors names
    check("the prior credential, the record the key addresses", (R.role_of("the prior credential".split(), clx, crot)
          or {}).get("which") == "addressed", R.role_of("the prior credential".split(), clx, crot))
    check("the successor, the new record its id field names", (R.role_of("the successor".split(), clx, crot)
          or {}).get("which") == "new", R.role_of("the successor".split(), clx, crot))
    check("a state is no role", R.role_of("the revoked credential".split(), clx, crot) is None,
          R.role_of("the revoked credential".split(), clx, crot))
    p35 = R.resolve("the prior credential 's pair".split(), clx, crot)
    check("a role's Term of two fields together", p35.detail.get("fields") == ["credential type", "presented id"]
          and p35.detail.get("role") == "prior", p35)
    o39 = R.resolve("the successor 's credential id as the prior credential 's successor credential id".split(), clx, crot)
    check("a role's field as another role's field", o39.detail.get("role") == "successor"
          and o39.detail.get("as") == "successor credential id" and o39.detail["on"]["role"] == "prior", o39)
    o72 = R.effect_object("record", "no expiry instant on the successor".split(), clx, crot)
    check("record no <field> on a role", o72[0].detail.get("absent") and o72[0].detail["which"] == "new", o72)
    check("assign a role a Term's value", after(cres["Operation 58"], "assign").get("on", {}).get("role")
          == "successor", cres.get("Operation 58"))
    check("the status set keeps its members against later sets", clx.state == "status" and clx.members["revoked"]
          == "status" and clx.members["expired"] == "effective status", (clx.state, clx.members))
    # Credential, sitting 4: the seam's functions, Operation 65, 70, 84, 19
    cver = [clx.actions["Verify"]]
    p4 = R.resolve_pred("the credential type names no derivation function".split(), clx, creg)
    check("<input> names no <seam function>", p4.detail.get("predicate") == "declares" and p4.detail["negated"], p4)
    p66 = R.resolve_pred("the derivation function refuses the credential material".split(), clx, creg)
    check("the <seam function> refuses <input>", p66.detail.get("predicate") == "refuses"
          and p66.detail["of"]["detail"]["input"] == "credential material", p66)
    p22 = R.resolve_pred("the check function answers no match".split(), clx, cver)
    check("the <seam function> answers no <word>", p22.detail.get("answer") == "match" and p22.detail["negated"], p22)
    check("check ... against the record a choice names", after(cres["Operation 70"], "check").get("latest")
          == "registration instant" and after(cres["Operation 70"], "check").get("tie") == "credential id", cres["Operation 70"])
    check("check <input> against <field> PER the <input>'s <seam function>", cres["Operation 21"]["shapes"][-1]["detail"]
          .get("function") == "check function", cres["Operation 21"])
    c84 = after(cres["Operation 84"], "carry")
    check("an answering subject's carried values, in order", c84.get("member") == "verified"
          and [c["detail"].get("field") for c in c84["carries"]] == ["principal reference", "credential id"]
          and c84["carries"][1]["detail"].get("by rule") == "Operation 70", c84)
    check("distinguish, a frame over a clause", after(cres["Operation 19"], "distinguish").get("for") == "pair",
          cres["Operation 19"])
    # `IF expiry instant EQUALS no expiry` (Operation 85): the Term naming the value a call carries to ask for none,
    # read before the determiners strip `no`, never a member of Term property
    nx = cres["Operation 85"]["cond"]["right"]
    check("a Term naming the value an input carries to ask", nx["shape"] == "constant"
          and nx["detail"] == {"constant": "asked value", "term": "no expiry", "field": "expiry instant"}, nx)
    check("a phrase opening with no that names no such Term is not one", R.asked_value("no expiry instant".split(), clx)
          is None, R.asked_value("no expiry instant".split(), clx))
    ccode = [r for r in cres.values() if r["kind"] == "code"]
    check("a rule addressed to the deployment is contract", cres["External check 12"]["kind"] == "contract",
          cres["External check 12"])
    # Credential at the final shape (7605cb33): Composition note 12, 14 and 15 say "EVERY call of [Register] MUST come
    # ...", read as the atom's own code and left unresolved, the lowering holding each as the caller's (held_stopped);
    # Operation 87 and 88 ask for the credential type's own default validity, a setting per value (unit `tooling:
    # Credential lowers whole again`)
    check("Credential resolves every code-bearing rule but Composition note 12, 14 and 15",
          [r["label"] for r in ccode if r["verdict"] != "resolved"]
          == ["Composition note 12", "Composition note 14", "Composition note 15"],
          [(r["label"], r.get("phrase")) for r in ccode if r["verdict"] != "resolved"])
    p87 = next(x for x in cres["Operation 87"]["shapes"] if x["shape"] == "predicate")["detail"]
    check("<input> names no <bound declared for each value of a word> is a setting per value",
          p87.get("predicate") == "declares" and p87.get("negated") and p87.get("setting") == "default validity"
          and p87["for"]["detail"].get("input") == "credential type", p87)
    p88 = next(x for x in cres["Operation 88"]["shapes"] if x["shape"] == "predicate")["detail"]
    check("<record>'s <field> names no <setting per value>: the addressed record's field", p88.get("setting")
          == "default validity" and p88["for"]["detail"].get("which") == "addressed", p88)
    # Credential, found by the id it presents (unit `atom: Credential, found by the id it presents`): a connected account
    # carries no verifier; the seam's third function, the renewal test; and the one write of Verify
    p2 = R.resolve_pred("the credential type names a derivation function".split(), clx, creg)
    check("<input> names a <seam function>", p2.detail.get("predicate") == "declares" and not p2.detail["negated"], p2)
    p4c = R.resolve_pred("the credential type names no check function".split(), clx, creg)
    check("<input> names no <check function>", p4c.detail.get("predicate") == "declares" and p4c.detail["negated"]
          and p4c.detail["function"] == "check function", p4c)
    check("check <input> PER the <seam function>, with no record to check against (Operation 95)",
          cres["Operation 95"]["shapes"][1]["detail"].get("seam") and cres["Operation 95"]["shapes"][-1]["detail"]
          .get("function") == "check function" and cres["Operation 95"]["shapes"][0]["detail"]["negated"], cres["Operation 95"])
    p89 = [x["detail"] for x in cres["Operation 89"]["shapes"] if x["shape"] == "predicate"]
    check("the <seam function> answers <word>, a function of the recorded field alone (Operation 89)",
          p89[1] == {"predicate": "answers", "function": "renewal test", "answer": "outdated", "negated": False}, p89)
    check("the <seam function> takes <input> (Operation 89)", p89[2].get("predicate") == "takes"
          and p89[2]["function"] == "derivation function" and p89[2]["of"]["detail"]["input"] == "presented material", p89)
    d89 = next(x["detail"] for x in cres["Operation 89"]["shapes"] if x["shape"] == "derived")
    check("record the <field> derived from the <input> as the <record>'s <field>", d89 == {
        "by": "derive", "field": "verifier", "function": "derivation function", "from": "presented material"}, d89)
    check("MUST NOT record a field beside the <field>", after(cres["Operation 26"], "record").get("beside") == "verifier",
          cres["Operation 26"])
    check("record the prior <record>'s <field> and <field> on the successor", [
        x["detail"].get("role") or x["detail"].get("on", {}).get("role") for x in cres["Operation 93"]["shapes"][1:]]
          == ["prior", "successor"], cres["Operation 93"])
    # ... and each of the five actions lowers, Verify's one write holding the chosen record with the verifier changed,
    # the derivation asked for inside the renewal test's arm (a match on its answer, never an `and` or a binding ahead)
    with tempfile.TemporaryDirectory() as td:
        done = subprocess.run([sys.executable, str(ROOT / "tools/grace/lower_actions.py"), str(ROOT / "library/atoms/credential.idd"),
                               td], capture_output=True, text=True)
        lowered = [x.split()[1].rstrip(":") for x in done.stdout.splitlines() if x.startswith("lowered ")]
        check("Credential's five actions lower whole", lowered == ["Register", "Verify", "Rotate", "Revoke", "Read"]
              and "stopped" not in done.stdout, done.stdout[-400:] + done.stderr[-400:])
        svc = json.loads((Path(td) / "grace" / "credential_service.json").read_text(encoding="utf-8"))
        vj = json.dumps([d for d in svc["definitions"] if d["term"]["name"] == "grace.credential_service.verify"])
        rn, dv = vj.find("renewalTest"), vj.find("derivedVerifierFromPresentedMaterial")
        check("Verify asks the renewal test, then derives, only where it holds", 0 < rn < dv
              and vj.count("derivedVerifierFromPresentedMaterial") == 1 and vj.count("derivationFunction") == 0, (rn, dv))
    # Notification (build: Notification lowers by form)
    nlx = R.build_lexicon(ROOT / "library" / "atoms" / "notification.idd")
    nres = {r["label"]: r for r in R.run(ROOT / "library" / "atoms" / "notification.idd", json.loads(subprocess.run(
        [sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(ROOT / "library/atoms/notification.idd")],
        capture_output=True, text=True, check=True).stdout))}
    check("the database refuses the write, the runner's commit failure",
          nres["Operation 15"]["cond"]["pred"]["detail"] == {"predicate": "commit refused"}, nres["Operation 15"])
    check("accept an empty <input>", nres["Operation 5"]["shapes"][-1]["detail"] == {"input": "payload", "case": "empty"},
          nres["Operation 5"])
    check("MUST NOT accept the host's key from a caller", nres["Identity 4"]["shapes"][-1]["detail"].get("from")
          == "business caller" and nres["Identity 4"]["shapes"][-1]["detail"]["field"] == "notification id", nres["Identity 4"])
    check("MUST NOT require a thing a Term says is another's", nres["Operation 13"]["shapes"][-1]["detail"].get("owned by")
          == "composing pattern", nres["Operation 13"])
    check("the record's stored fields", nres["Operation 17"]["shapes"][-1]["detail"].get("stored") is True,
          nres["Operation 17"])
    o19 = nres["Operation 19"]["shapes"][-1]["detail"]
    check("<field> of EVERY <records>, a list", o19.get("project") == "notification id" and o19["filter"]["state"]
          == "pending" and o19["filter"]["carrying"]["detail"]["input"] == "recipient ref", o19)
    check("a state adjective the members' entries give", nlx.state_adjs.get("terminal") == ["delivered", "failed", "expired"]
          and nres["Operation 20"]["shapes"][-1]["detail"].get("states") == ["delivered", "failed", "expired"],
          (nlx.state_adjs, nres["Operation 20"]))
    check("answer an empty list", nres["Operation 33"]["shapes"][-1]["detail"] == {"constant": "empty"}, nres["Operation 33"])
    check("read an over-length input as matching nothing", nres["String 8"]["cond"]["cmp"] == "Exceeds"
          and nres["String 8"]["cond"]["right"]["detail"]["bound"] == "string cap", nres["String 8"])
    check("read a blank input as matching nothing", nres["String 9"]["cond"]["cmp"] == "Equals"
          and nres["String 9"]["shapes"][-1]["detail"] == {"constant": "empty"}, nres["String 9"])
    s8 = next(x for x in nres["State 8"]["shapes"] if x["shape"] == "field")["detail"]
    check("stamp a Term of fields, the one each action's entry names", s8.get("per action") == {
        "Deliver": "delivery instant", "Fail": "failure instant", "Expire": "lapse instant"}, s8)
    ncode = [r for r in nres.values() if r["kind"] == "code"]
    check("Notification resolves every code-bearing rule", [r["label"] for r in ncode if r["verdict"] != "resolved"] == [],
          [(r["label"], r.get("phrase")) for r in ncode if r["verdict"] != "resolved"])
    # Assignment (build: Assignment lowers by form), the page its demo was built from
    apage = built_page.page("assignment")
    ares = {r["label"]: r for r in R.run(apage, json.loads(subprocess.run(
        [sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(apage)],
        capture_output=True, text=True, check=True).stdout))}

    def obj(label, i=-1):
        return ares[label]["shapes"][i]["detail"]
    check("the old <record>, the addressed one in an action answering new <key>",
          obj("Operation 18", 1) == {"record": "assignment", "which": "addressed", "role": "old"}, ares["Operation 18"])
    o19 = ares["Operation 19"]["shapes"]
    check("record EXACTLY ONE <state> <record> for <value>, the new one",
          o19[1]["detail"].get("role") == "new" and o19[2]["detail"] == {"member": "active", "sets": "status"}
          and o19[3]["detail"].get("role") == "old" and o19[3]["detail"]["field"] == "task reference", o19)
    check("stamp the new <record>'s field", obj("Operation 30b", 1).get("role") == "new"
          and obj("Operation 30b", 1)["field"] == "assignment instant", ares["Operation 30b"])
    check("own verb set <field> to <value>, a Parameter entry read as the input",
          obj("Operation 38", 1)["field"] == "assignee reference" and obj("Operation 38")["input"] == "new assignee ref",
          ares["Operation 38"])
    check("a Parameter entry's Projection is the input", ares["Operation 17"]["cond"]["left"]["detail"].get("input")
          == "new assignee ref", ares["Operation 17"])
    check("the database refuses either write", ares["Operation 22"]["cond"]["pred"]["detail"]
          == {"predicate": "commit refused"}, ares["Operation 22"])
    check("leave <field> with no <state> <record>", obj("Operation 12") == {
        "record": "assignment", "filter": {"state": "active"}, "quant": "none", "carrying field": "task reference"},
          ares["Operation 12"])
    check("IF [A] stands a <record> in <member>", ares["Operation 50"]["cond"]["pred"]["detail"] == {
        "predicate": "stands", "action": "Recall For Task", "record": "assignment", "member": "recalled"},
          ares["Operation 50"])
    o25 = obj("Operation 25")
    check("<state> <record> for <value>", o25["filter"]["state"] == "active"
          and o25["filter"]["carrying"]["detail"]["input"] == "task ref", o25)
    o26 = obj("Operation 26")
    check("<member> for a <input> with no <lookup>", o26["member"] == "none" and o26["where"]["none"]["filter"]["state"]
          == "active" and o26.get("included") == ["a blank one"], o26)
    o27 = obj("Operation 27")
    check(", none for a blank one, a case the lookup covers", o27.get("included") == ["a blank one"]
          and o27["quant"] == "every", o27)
    check("order the answer by <field>, earliest first", obj("Operation 28") == {
        "record": "assignment", "by": ["assignment instant"], "ascending": True}, ares["Operation 28"])
    check("order two <records> sharing a <field> by recording commit", obj("Operation 28a") == {
        "record": "assignment", "tie of": "assignment instant", "by commit": "recording commit", "ascending": True},
          ares["Operation 28a"])
    acode = [r for r in ares.values() if r["kind"] == "code"]
    # the live page, where Operation 73 carries the old assignment as the call leaves it (unit `tooling: [Reassign] and
    # [List Destroyed] lower again, and a function a page stops lowering is a red`): the append hands over the record the
    # call addresses, which on [Reassign] is the old one, so a carry rule of an action that also makes a new record names
    # which, or stops with the words
    live = ROOT / "library" / "atoms" / "assignment.idd"

    def run_page(page: Path) -> dict:
        return {r["label"]: r for r in R.run(page, json.loads(subprocess.run(
            [sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)],
            capture_output=True, text=True, check=True).stdout))}
    lres = run_page(live)
    o73 = lres["Operation 73"]
    check("a carry rule of the old assignment as the call leaves the old assignment resolves, the addressed one's role old",
          o73["verdict"] == "resolved" and o73["shapes"][-1]["shape"] == "lookup"
          and o73["shapes"][-1]["detail"] == {"record": "assignment", "which": "left", "role": "old"}, o73)
    # one stamp of two records' fields (Operation 62, of [Reassign For Task], which takes no key): the new record's and the
    # old one's, the one the call looks up; the same words with the second field bare are the same rule
    want62 = [{"record": "assignment", "field": "assignment instant", "which": "new", "role": "new"},
              {"record": "assignment", "field": "transfer instant", "which": "addressed", "role": "old"}]
    o62 = lres["Operation 62"]
    check("a stamp of the new record's field AND the old one's is two fields, each of its record",
          o62["verdict"] == "resolved" and [x["detail"] for x in o62["shapes"][1:3]] == want62, o62)
    (ROOT / "build").mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=ROOT / "build") as td:   # the grammar reads a page inside the tree; build/ is ignored
        bare = Path(td) / "assignment.idd"
        bare.write_text(live.read_text(encoding="utf-8").replace(
            "the old assignment as the call leaves the old assignment", "the assignment as the call leaves the assignment"),
            encoding="utf-8")
        b73 = run_page(bare)["Operation 73"]
    check("where the action makes a new record beside the addressed one, a carry rule naming neither stops, with the words",
          b73["verdict"] != "resolved" and b73.get("phrase") == "the assignment as the call leaves the assignment"
          and "names neither" in b73.get("why", ""), b73)
    check("Assignment resolves every code-bearing rule", [r["label"] for r in acode if r["verdict"] != "resolved"] == [],
          [(r["label"], r.get("phrase")) for r in acode if r["verdict"] != "resolved"])
    # Invitation (unit `proof: generated checks for Invitation`): the matching records in one instant's order, then by
    # a field ascending (Operation 66)
    ipage = ROOT / "library" / "atoms" / "invitation.idd"
    ires = {r["label"]: r for r in R.run(ipage, json.loads(subprocess.run(
        [sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(ipage)],
        capture_output=True, text=True, check=True).stdout))}
    check("the matching <records> in <instant> order, earliest first, then by <field> ascending",
          ires["Operation 66"]["shapes"][-1]["detail"] == {"record": "invitation", "by": ["initiation instant",
                                                                                         "invitation id"], "ascending": True},
          ires["Operation 66"])
    icode = [r for r in ires.values() if r["kind"] == "code"]
    check("Invitation resolves every code-bearing rule", [r["label"] for r in icode if r["verdict"] != "resolved"] == [],
          [(r["label"], r.get("phrase")) for r in icode if r["verdict"] != "resolved"])
    # Favorite (unit `proof: generated checks for Favorite`): the key a Term names as two fields (Term pair), `for the
    # pair` as that key, a record carrying the call's two inputs (Operation 3), an order by two fields (Operation 25),
    # and the empty lists of a list of the action's own member (Operation 18, 24)
    fpage = ROOT / "library" / "atoms" / "favorite.idd"
    flx = R.build_lexicon(fpage)
    check("a key a Term names as two fields: Term pair's person reference and item reference",
          (flx.key_term, flx.keys) == ("pair", ["person reference", "item reference"]) and "pair" not in flx.fields,
          (flx.key_term, flx.keys))
    fres = {r["label"]: r for r in R.run(fpage, json.loads(subprocess.run(
        [sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(fpage)],
        capture_output=True, text=True, check=True).stdout))}
    check("record EXACTLY ONE <record> carrying the <a> AND the <b> of the call: one new record, the call's two inputs",
          [(x["shape"], (x.get("detail") or {}).get("input")) for x in fres["Operation 3"]["shapes"][-3:]]
          == [("lookup", None), ("input", "person reference"), ("input", "item reference")]
          and sorted(fres["Operation 3"]["cond"]["exists"][1]["detail"]["parts"]) == ["item reference", "person reference"],
          fres["Operation 3"])
    check("<records> by <instant>, earliest first, then by <field>",
          fres["Operation 25"]["shapes"][-1]["detail"] == {"record": "favorite", "by": ["first marked instant",
                                                                                     "item reference"], "ascending": True},
          fres["Operation 25"])
    check("an empty list, and one for a <input> no <member> <record> carries",
          fres["Operation 24"]["shapes"][-1]["detail"] == {"constant": "empty"}
          and fres["Operation 18"]["shapes"][-1]["detail"] == {"constant": "empty", "unmatched": "person reference",
                                                                "state": "marked"},
          (fres["Operation 18"], fres["Operation 24"]))
    fcode = [r for r in fres.values() if r["kind"] == "code"]
    check("Favorite resolves every code-bearing rule", [r["label"] for r in fcode if r["verdict"] != "resolved"] == [],
          [(r["label"], r.get("phrase")) for r in fcode if r["verdict"] != "resolved"])
    # Due Date (unit `proof: generated checks for Due Date`): a record carrying the call's key and another of its fields
    # (Operation 5, its key of one field, Identity 1), every code-bearing rule resolved
    dpage = ROOT / "library" / "atoms" / "due-date.idd"
    dres = {r["label"]: r for r in R.run(dpage, json.loads(subprocess.run(
        [sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(dpage)],
        capture_output=True, text=True, check=True).stdout))}
    check("record EXACTLY ONE <record> carrying the <key> AND the <field> the call carries: one new record, the call's "
          "two inputs",
          [(x["shape"], (x.get("detail") or {}).get("input")) for x in dres["Operation 5"]["shapes"][-3:]]
          == [("lookup", None), ("input", "item reference"), ("input", "due day")]
          and dres["Operation 5"]["cond"]["exists"][0]["text"] == "no due date", dres["Operation 5"])
    dcode = [r for r in dres.values() if r["kind"] == "code"]
    check("Due Date resolves every code-bearing rule", [r["label"] for r in dcode if r["verdict"] != "resolved"] == [],
          [(r["label"], r.get("phrase")) for r in dcode if r["verdict"] != "resolved"])
    # Deletion Record (unit `proof: generated checks for Deletion Record`): a field the call supplies as a list of pairs
    # (Term key values, Term key value), each pair's word and value tested on its own (Operation 29, 30), the count of
    # them (32), two sharing a word (31), the list malformed (33), and the string inputs of Term string input that are a
    # pair's parts (28); every code-bearing rule resolved
    rpage = ROOT / "library" / "atoms" / "deletion-record.idd"
    rlx = R.build_lexicon(rpage)
    check("a field the call supplies as a list of pairs: Term key values, each a key word and a value",
          R.pair_list(rlx) == {"input": "key values", "element": "key value", "parts": ["key word", "value"]},
          R.pair_list(rlx))
    rres = {r["label"]: r for r in R.run(rpage, json.loads(subprocess.run(
        [sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(rpage)],
        capture_output=True, text=True, check=True).stdout))}
    check("`a key word`, `a key value's value`: a part of any one pair of the list",
          [x["left"]["detail"] for x in rres["Operation 29"]["cond"]["or"]]
          == [{"input": "key values", "each": "key word"}, {"input": "key values", "each": "value"}], rres["Operation 29"])
    check("`the count of the call's key values`: how many pairs the call supplies",
          rres["Operation 32"]["cond"]["left"]["detail"] == {"count of": "key values"}, rres["Operation 32"])
    check("`two key values of the call share a key word`, `the call's key values are malformed`",
          rres["Operation 31"]["cond"]["pred"]["detail"]["predicate"] == "share"
          and rres["Operation 31"]["cond"]["pred"]["detail"]["part"] == "key word"
          and rres["Operation 33"]["cond"]["pred"]["detail"] == {"predicate": "malformed", "of": {
              "shape": "input", "text": "the call 's key values", "detail": {"input": "key values"}}},
          (rres["Operation 31"], rres["Operation 33"]))
    check("a string input of the call: a pair's word and value too, where the action takes the list",
          rres["Operation 28"]["cond"]["pred"]["detail"]["of"]["detail"].get("each")
          == [{"input": "key values", "each": "key word"}, {"input": "key values", "each": "value"}]
          and "each" not in rres["Operation 14"]["shapes"][-3]["detail"]["of"]["detail"], rres["Operation 28"])
    rcode = [r for r in rres.values() if r["kind"] == "code"]
    check("Deletion Record resolves every code-bearing rule", [r["label"] for r in rcode if r["verdict"] != "resolved"] == [],
          [(r["label"], r.get("phrase")) for r in rcode if r["verdict"] != "resolved"])
    # Shared Todo, the sharing build's forms (unit `build: sharing reaches staging`)
    st = ROOT / "library" / "apps" / "shared-todo" / "index.md"
    slx = R.build_app_lexicon(st)
    check("a list of action names reads a name that holds `and` (`accept and sign up`)",
          R.name_list("finish sign up , accept and sign up and finish reset".split(), slx.actions)
          == ["finish sign up", "accept and sign up", "finish reset"]
          and R.name_list("accept and sign up".split(), slx.actions) == ["accept and sign up"]
          and R.name_list("accept , decline and sign in".split(), slx.actions) == ["accept", "decline", "sign in"],
          R.name_list("finish sign up , accept and sign up and finish reset".split(), slx.actions))
    iv = slx.actions["invite"].calls
    check("a branch ends at its clause's `;`; `or, where it answers ...,` opens none; `where the <x> was minted,` takes "
          "Mint Actor Id's branch",
          [(c.action, c.when) for c in iv] == [("Read Result", None), ("Find By Email", None), ("Mint Actor Id", (1, "none")),
                                                ("Initiate", None), ("Create", None), ("Place Item", None), ("Keep Result", None)],
          [(c.action, c.when) for c in iv])
    asu = [(c.atom, c.action) for c in slx.actions["accept and sign up"].calls]
    fsu = [(c.atom, c.action) for c in slx.actions["finish sign up"].calls]
    check("`<action>'s calls but its last <call> and the <call> following it` stands that row's calls in place",
          asu == [("Invitation", "Read"), ("Actor Identity", "Mint Actor Id"), ("Invitation", "Accept"), ("Permissions", "Grant"),
                  ("Profile", "Create"), ("Credential", "Register"), ("list Ordering", "Place Item"), ("Credential", "Verify"),
                  ("Session", "Issue")], asu)
    fr = [(c.atom, c.action) for c in slx.actions["finish reset"].calls]
    check("`<Atom>'s <Action> answering ...` names a call's answer, and no call",
          fr.count(("Credential", "Read")) == 1, fr)
    stp = json.loads(subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(st)],
                                    capture_output=True, text=True, check=True).stdout)
    sres = {r["label"]: r for r in R.run_app(st, stp)}
    # App answer 3's exception reads `the actions whose row names the action's answer and the action App answer 28 names`
    # since the unit `app: the designs' moves that need no ruling` (2026-12-25, chain.md): issue agent key is out by App
    # answer 28's stopped subject, as before, and move to list by its row's `the action answers`
    # App check 6 named its grants by `Permissions' active grant set`, which no one read of every grant answers since
    # Permissions' Read takes a filter (unit `tooling: the tools read Permissions' Read of a filter, and its designs
    # land`, 2026-12-25, read.md *Tools*); it retired with the rules that filter covers (unit `app: the designs' moves
    # ruled yes`, 2026-12-25), read my lists' records coming from its row, below, and the stop stays pinned on
    # Todo's page's App check 6 above
    check("App check 6 retired: Permissions' Read answers the grants a filter matches; App answer 3 excludes a stopped "
          "rule's actions and the actions whose row names their answer",
          "App check 6" not in sres and "App check 11" not in sres
          and sres["App answer 3"].get("verdict") == "resolved"
          and "issue agent key" in sres["App answer 3"]["but"] and "move to list" in sres["App answer 3"]["but"]
          and sres["App answer 16"].get("but") == sres["App answer 3"]["but"], sres["App answer 3"])
    # the need line names each action's scopes (unit `bonds: the permission need names each action's scopes`,
    # 2026-12-24; bonds.md Term per-action field): the need gates the actions it names, on the scopes it names, and
    # every action outside it is ungated; the unit `app: the plain cure for the author's override` (2026-12-25, marks.md)
    # made three actions six: drop, set reaction and clear reaction on `member`, and their pairs unassign, replace
    # reaction and clear any reaction on `author`, so the need gates 30 actions; who I act for left it with the grant on
    # `is-agent` (unit `app: Shared Todo reads actor type, and the is-agent grant goes`), so 29; remove person
    # (unit `app: the owner takes a person off a list`) gates on `author`, so 30; delete task and restore task went to `member` (unit `app: anyone on a list removes a task from it and brings it back`), so 14 on `author`
    scov = R.gate_cover(slx, list(sres.values()))
    check("the need line's per-action field: each action's scopes, the inputs they are formed of, every other action "
          "ungated, and none gated twice",
          slx.gates is not None and slx.need["actions"] == list(slx.gates) and len(slx.gates) == 30
          and all(slx.gates[a] == [{"scope": "<list id>:member", "of": "list id", "standing": "member"}]
                  for a in ("drop", "set reaction", "clear reaction"))
          and all(slx.gates[a] == [{"scope": "<list id>:author", "of": "list id", "standing": "author"}]
                  for a in ("unassign", "replace reaction", "clear any reaction"))
          and slx.gates["read invitations"] == [{"scope": "<list id>:author", "of": "list id", "standing": "author"}]
          and scov["need"]["move to list"] == ["<list id>:author", "<new list id>:author"]
          and scov["need"]["add agent"] == ["<list id>:author", "<agent>:keeper"]
          and "who I act for" not in scov["need"]
          and slx.gates["issue agent key"] == [{"scope": "<agent>:keeper", "of": "agent", "standing": "keeper"}]
          and "make list" in scov["ungated"] and "who I act for" in scov["ungated"]
          and scov["none"] == [] and scov["twice"] == [] and scov["faults"] == [],
          (slx.gates, scov))
    # App permission 3 (the app MUST NOT gate ...) retired into Bonds Bond 22 (b) with the unit `app: the designs' moves
    # that need no ruling` (gate.md): an ungating rule is made here, of the form resolve.py reads
    sp3 = {"label": "again", "verdict": "resolved", "form": "ungated", "actions": ["rename list"]}
    check("a rule that ungates an action the need gates names it twice; a need entry over an input its row lacks is a "
          "fault",
          "App permission 3" not in sres
          and not any(r.get("form") in ("gate", "ungated") for r in sres.values())
          and R.gate_cover(slx, list(sres.values()) + [sp3])["twice"] == ["rename list"]
          and R.gate_cover(type(slx)(**{**slx.__dict__, "gates": {**slx.gates, "take": [
              {"scope": "<agent>:keeper", "of": "agent", "standing": "keeper"}]}}), list(sres.values()))["faults"]
          == ["take: <agent>:keeper names no input of the take row"], sp3)
    # App check 1 confirms `the read of Task the action's row names` (Task's Read Active, or Task's Read with a window of
    # one week) since the unit `app: the designs' moves that need no ruling` (cross.md, C5's home), and App check 5 is gone:
    # Read Active answers no done task. The confirm's call is each row's one read of Task (unit `tooling: the step
    # printer reads the rows the designs wrote`); Todo as an app's App check 1 and App check 5 keep the forms, above
    s1 = sres["App check 1"]
    check("App check 1 confirms the read of Task each row names, the one read of Task the row calls, and App check 5 is "
          "gone",
          s1.get("form") == "confirm" and s1["call"]["atom"] == "Task" and "App check 5" not in sres
          and s1["per action"]["take"] == {"action": "Read Active"} and s1["per action"]["edit task"] == {"action": "Read"}
          and s1["answers"] == {"record carrying": "task id", "value": "the call's", "of": "task"}
          and "Task's Read Active of the list id (App check 1)" in next(c for a, c, _ in R.app_rows(st.read_text(
              encoding="utf-8")) if a == "take"), s1)
    # Shared Todo's reads come from the bonds (unit `app: Shared Todo's reads come from the bonds`, 2026-12-23): where
    # a read's rules no longer say its join or its fields, lower_app.py takes them from the bonds and the read's row
    import lower_app as LA
    slx = R.build_app_lexicon(st)
    stext = st.read_text(encoding="utf-8")
    rl = LA.from_bonds(R, slx, "read list", stext, {})
    check("a read of one record: its records the atom read the row calls, joined on the foreign key instance 5 pairs, in "
          "the joined Read Order's order, each with its place",
          rl["every"]["where"][0]["source"]["call"] == {"atom": "Task", "action": "Read"}
          and rl["every"]["where"][0]["source"]["inputs"]["window"]["term"] == "one week"
          and rl["every"]["where"][1]["key"] == "task id"
          and rl["order"]["answer of"]["call"] == {"atom": "task Ordering", "action": "Read Order"}
          and rl["carries"]["items"][0]["field of the call"] == "place", rl)
    # read my lists' records, from its row: Permissions' Read of a filter naming the caller and active, the list id each
    # grant on a scope `member` names, the lists List's Read List answers found, and none outside them (read.md, *Tools*)
    rm = LA.from_bonds(R, slx, "read my lists", stext, {})
    nb = rm["every"]["where"][0]["named by"]
    check("a read of the records a grant names: Permissions' Read of a filter naming the caller and active, the key the "
          "scope `member` names, the record the key's call answers found, none outside them",
          rm["every"]["rule"] == "the read my lists row" and rm["every"]["record"] == "list"
          and (nb["atom"], nb["read"]) == ("Permissions", "Read")
          and nb["filter"] == {"subject reference": "the caller", "status": "active"}
          and nb["scope"]["bytes"] == "<list id>:member" and rm["every"]["where"][0]["key"] == "list id"
          and rm["every"]["where"][1]["call"] == {"atom": "List", "action": "Read List"}
          and rm["every"]["where"][1]["answers"] == {"arm": "found"}
          and rm["none outside"] == {"rule": "the read my lists row", "of": "the read my lists row"}, rm)
    check("over the records a rule answers: the record read's own fields, the shown name, the mark author and the count the row names",
          [i.get("field") for i in rm["carries"]["items"][:3]] == ["list id", "name", "author"]
          and rm["carries"]["items"][3].get("term") == "shown name" and rm["carries"]["items"][3].get("of field") == "author"
          and rm["carries"]["items"][4].get("mark") == "author" and rm["carries"]["items"][4].get("bytes") == "<list id>:author"
          and rm["carries"]["items"][4].get("of field") == "list id"
          and rm["carries"]["items"][5].get("count of") == "task" and rm["carries"]["items"][5].get("state") == "pending",
          rm)
    re_ = LA.from_bonds(R, slx, "read my email", stext, {})
    check("a read of one field: the one call of the caller, the field its row names, none where it answers none",
          re_["field"]["field"] == "email" and re_["field"]["inputs"] == {"actor id": {"from": "the caller"}}
          and re_["none where"]["answers"] == {"arm": "none"}, re_)
    # Shared Todo's owed calls are printed from the bond lines (unit `build: Shared Todo's owed calls are printed from the
    # bond lines`, 2026-12-24): the on end calls (Key 3), the follow-up calls (Follow-up 1) and their checks (Key 22)
    ends, follows, left = LA.owed_calls(st)
    check("the on end calls of an ending action, from the needs its offer serves, a bond instance's included, in the "
          "order the page lists the atom instances; the deleted parent keys an input or the answer",
          [(c["atom"], c["action"]) for c in ends["List Delete List"]["calls"]]
          == [("Task", "Delete List Tasks"), ("task Ordering", "Remove List Sequence"),
              ("list Ordering", "Remove Item Everywhere"), ("Invitation", "Revoke List Invitations")]
          and ends["List Delete List"]["key"] == {"input": 0} and ends["Task Delete List Tasks"]["key"] == {"answer": True}
          and [c["atom"] for c in ends["Task Delete List Tasks"]["calls"]] == ["task Ordering", "Assignment", "Due Date"]
          and [c["atom"] for c in ends["Credential Revoke"]["calls"]] == ["Session", "Delegation"], ends)
    fv = follows["Credential Verify"][0]
    check("a follow-up call: the answer the offer names, its values by place, the checks of the keys it takes, and the "
          "values each row names beside them (Follow-up 8)",
          fv["answering"] == "verified" and fv["takes"] == ["principalRef", "credentialId"]
          and (fv["atom"], fv["action"]) == ("Session", "Issue")
          and [(k["atom"], k["action"], k["place"], k.get("filter")) for k in fv["checks"]]
          == [("Actor Identity", "Read Actor", 0, None), ("Credential", "Read", 1, "credentialId")]
          and fv["supplied"]["sign in"] == ["shared todo", None] and len(fv["supplied"]) == 6
          # App permission 49's rule stands for a row (unit `build: the join is printed in join.md's order`, step 3)
          and fv["supplied"]["App permission 49 (a deployment action)"] == ["shared todo", None]
          and follows["Invitation Accept"][0]["supplied"] == {"accept": [], "accept and sign up": []} and left == [],
          (follows, left))
    # Shared Todo's steps are printed from its rows (unit `build: Shared Todo's steps are printed from its rows`,
    # 2026-12-24): each step's moves in Term refusal order, the arguments read from the row's words, and an action no
    # form prints yet left with the rule or the row's words it stops at
    stl = LA.step_lexicon(st)
    sflows, _ = LA.lower_flows(st, set(stl["lx"].atoms) | {i.split(" ")[-1] for i in stl["lx"].atoms}, None)
    moves = {}
    for nm in ("take", "cancel invitation", "add agent", "revoke agent key", "accept", "set my place", "read my email",
               "who am I", "who I act for", "remove agent", "delete account"):
        try:
            moves[nm] = LA.step_moves(stl, nm, sflows[nm])
        except LA.Unprinted as e:
            moves[nm] = str(e)
    calls = lambda nm: [(m["atom"], m["action"], tuple(m.get("args") or ())) for m in moves[nm] if m["kind"] == "call"]
    tk = calls("take")
    # the read App check 1 confirms is the row's own call since the unit `app: the designs' moves that need no ruling`:
    # take's row names Task's Read Active, which answers no done task (App check 5 is gone), and App check 1's not-known
    # follows it (Bonds Key 24); edit task's row names Task's Read with the window of Term one week
    rd = next(i for i, m in enumerate(moves["take"]) if m["kind"] == "call" and m["atom"] == "Task")
    check("a step's moves in Term refusal order: Validate, the gate, the row's read of the record App check 1 confirms and "
          "its not-known, the row's calls with the arguments its words give (`the caller as assignee`), the answer",
          [m["kind"] for m in moves["take"]][:5] == ["no session", "call", "refuse", "call", "refuse"]
          # the key checks the row's calls owe come ahead of the row's first call (unit `tooling: a row's calls print
          # the key checks the bonds owe`): List's Read List of the list id, Actor Identity's Read Actor of the caller
          and tk[2:4] == [("List", "Read List", (("input", "list id"),)), ("Actor Identity", "Read Actor", (("caller",),))]
          and tk[4] == ("Task", "Read Active", (("input", "list id"),))
          and moves["take"][rd + 1]["code"] == "not-known" and moves["take"][rd + 1]["if"][:2] == ("no record", moves["take"][rd]["place"])
          and tk[5] == ("Assignment", "Assign", (("input", "task id"), ("caller",)))
          and not any(m.get("code") == "no" for m in moves["take"])
          and moves["take"][-1]["kind"] == "answer", moves["take"])
    ci, ad, rk = calls("cancel invitation"), calls("add agent"), calls("revoke agent key")
    check("a filter naming an input (`of a filter naming the invitation id`), Bonds Key 33's confirm of the record it "
          "answers, a second gate read from the need line (Term need permission), a grant's scope by the page's form, and a "
          "call made for each record a Term holds of (`of each effective-active one`)",
          ci[3] == ("Invitation", "Read", (("filter", [("invitationId", ("input", "invitation id"))]),))
          and any(m.get("rule") == "Bonds Key 33, Key 34" for m in moves["cancel invitation"])
          and [m["rule"] for m in moves["add agent"] if m["kind"] == "call" and m["action"] == "Permitted"]
          == ["Term need permission", "Term need permission"]       # App check 43's call is Actor Identity's Read Actor
          and [(m["atom"], m["action"], m["rule"]) for m in moves["add agent"] if m["kind"] == "call"][1]
          == ("Actor Identity", "Read Actor", "App check 43")
          and ad[7] == ("Permissions", "Grant", (("input", "agent"), ("join", [("input", "list id"), ("text", ":member")])))
          and next(m for m in moves["revoke agent key"] if m["kind"] == "call" and m["action"] == "Revoke")["each"]
          == {"over": 3, "field": "effectiveStatus", "arm": "active", "rule": "Credential Term effective-active credential"}
          and rk[3][2][0][0] == "filter", (ci, ad, rk))
    check("a follow-up the bonds owe takes its row's place after the call it follows (`Permissions' Grant follows it`), "
          "and an action no form prints yet is left with the rule it stops at",
          # List's Read List of the offered scope's list id, after Accept answers it (Bond instance 7, Bonds Key 22)
          [m["kind"] for m in moves["accept"] if m["kind"] in ("call", "followed")][-4:] == ["call", "followed", "call", "call"]
          # App permission 61 retired with the app place (unit `app: the designs' moves ruled yes`, settings.md
          # S3); delete account's row branches on what Destroy answers (read since the unit `build: the join prints a
          # branch on what an answer holds`) and stops at the first repeat no form reads: a call made for each list id an
          # active grant of the caller on a scope names
          and moves["delete account"] == ("the delete account row: List's Delete List of `each list id an active grant of "
                                          "the caller on a scope `author` names`: no value the row's words name"),
          (moves["accept"], moves["delete account"]))
    # unit `build: the join prints a branch and a repeat over an answer`: set my place's row calls Change seeing its
    # refusal and Open where it answers not-known, every other refusal passed through (Execution Contract Partial
    # failure 1); remove agent's Revoke of the grant its Read found, made where one stands, and its repeats over Read
    # Order's items and over the answers of two calls made for each of them, item by item
    sp = [m for m in moves["set my place"] if m["kind"] == "call" and m["atom"] == "Calendar Time"]
    ra = {m["action"]: m for m in moves["remove agent"] if m["kind"] == "call"}
    check("a branch on a named call's refusal, a value found in an earlier answer, and a repeat over an answer's items "
          "and over two calls' answers for the same items",
          [(m["action"], m["see"]) for m in sp] == [("Change", True), ("Open", False)]
          and sp[1]["when"] == (sp[0]["place"], ("refusal", "not-known"))
          and any(m.get("pass") and m["if"][0] == "refused but" for m in moves["set my place"])
          and ra["Revoke"]["if found"][0] == "found" and ra["Revoke"]["if found"][1] == ("answer", ra["Read"]["place"])
          and [pv[0] for pv in ra["Revoke"]["if found"][2]] == ["status", "subjectRef", "actionScope"]
          and ra["Read"]["args"][0][1][2] == ("status", ("text", "active"))
          and ra["Read Task"]["each"]["over"] == ra["Active For"]["each"]["over"] == [ra["Read Order"]["place"]]
          and ra["Read Task"]["args"] == ra["Active For"]["args"] == [("item",)]
          and ra["Recall"]["each"]["over"] == [ra["Active For"]["place"], ra["Read Task"]["place"]]
          and ra["Recall"]["each"]["test"] == ("and", [
              ("tag", ("part", 0), "assignment"),
              ("same", ("field", "assigneeRef", ("value", ("part", 0))), ("input", "agent")),
              ("same", ("field", "listId", ("part", 1)), ("input", "list id")),
              ("blank", ("field", "completedAt", ("part", 1)))])
          and ra["Recall"]["args"] == [("field", "assignmentId", ("value", ("part", 0)))],
          (sp, moves["remove agent"]))
    # unit `build: the join prints a branch on what an answer holds`: `where it answers <arm>,`, `where <call> does not
    # answer <arm>,` and `where <call> answers a <noun> of one or more <names>,` (move to list, make list), read against
    # the signature of the call they name; a word that is no arm and no list stops the print naming the row and the word
    mm = {nm: LA.step_moves(stl, nm, sflows[nm]) for nm in ("move to list", "make list")}
    mc = {}
    for m in mm["move to list"]:
        if m["kind"] == "call":
            mc.setdefault(m["action"], []).append(m)
    af, pm1, pm2 = mc["Active For"][0], mc["Permitted"][-2], mc["Permitted"][-1]
    ct = mc["Count"][0]
    mk = [m for m in mm["make list"] if m["kind"] == "call"]
    rd = next(m for m in mk if m["action"] == "Read")
    ks = [m for m in mk if m["atom"] == "Permissions" and m["action"] == "Grant" and m["when"] == (rd["place"], ("holds one",))]
    check("a branch on an arm (`where it answers an assignment,`), on an arm denied (`where Permitted does not answer "
          "permitted,`) and on a list holding one (`where Count answers a tally of one or more reaction names,`), the "
          "setter of Term task's reaction, and a call made for each of two inputs",
          pm1["when"] == (af["place"], "assignment")
          and mc["Recall For Task"][0]["when"] == (pm1["place"], ("not", "permitted"))
          and pm1["args"][0] == ("field", "assigneeRef", ("value", ("answer", af["place"])))
          and mc["Read"][0]["when"] == (ct["place"], ("holds one",))
          and mc["Look Up"][0]["each"]["over"] == mc["Read"][0]["place"] and mc["Look Up"][0]["when"] == (ct["place"], ("holds one",))
          and pm2["args"][0][0] == "setter" and pm2["when"] == (ct["place"], ("holds one",))
          and mc["Clear"][0]["when"] == (pm2["place"], ("not", "permitted"))
          and [m for m in mm["move to list"] if m["kind"] == "call" and m["action"] == "Place Item"][-1]["each"]["values"]
          == [("input", "list id"), ("input", "new list id")]
          and len(ks) == 2 and mk[-2]["when"] == (rd["place"], ("holds one",)) and mk[-3]["when"] is None
          and (mk[1]["action"], mk[1]["when"]) == ("Read Result", (None, ("carries", "request key")))
          and (mk[-1]["action"], mk[-1]["when"]) == ("Keep Result", (None, ("carries", "request key"))),
          (mm["move to list"], mm["make list"]))
    # App check 74 is the keeper's two Grants (unit `proof: move to list is reached by the witness's second mode`, step 5): the
    # step names it at those two calls and nowhere else, and a rule that names other scopes than the row grants stops the print
    check("make list's two Grants to the agent's keeper name App check 74, and no other call of the row does",
          [m["rule"] for m in mk if "App check 74" in m["rule"]] == [m["rule"] for m in ks] and len(ks) == 2
          and all(m["rule"] == "the make list row, App check 74" for m in ks), [m["rule"] for m in mk])
    stl74 = dict(stl, rules=dict(stl["rules"], **{"App check 74": stl["rules"]["App check 74"].replace("Grant of `member`", "Grant of `owner`")}))
    try:
        LA.step_moves(stl74, "make list", sflows["make list"])
        check("a rule that names a scope the row does not grant to the keeper stops the print", False, "")
    except LA.Unprinted as e:
        check("a rule that names a scope the row does not grant to the keeper stops the print",
              "App check 74" in str(e) and "`owner`" in str(e), str(e))
    # unit `app: a repeat after a lost answer makes no second list, agent or invitation`: the five forms the three rows and App
    # answer 39 and App answer 40 read, each with its test (Idempotency Result Memo Composition note 1, note 2)
    memo = {nm: [m for m in LA.step_moves(stl, nm, sflows[nm]) if m["kind"] == "call" and m["atom"] == "Idempotency Result Memo"]
            for nm in ("make list", "make agent", "invite")}
    both = lambda f: all(f(nm, m) for nm, ms in memo.items() for m in ms)
    check("each of the three rows makes the memo's two calls, Read Result ahead of the row's own calls and Keep Result last",
          all([m["action"] for m in ms] == ["Read Result", "Keep Result"] for ms in memo.values()), memo)
    check("form 1, `the caller's request key`: the caller's actor id, a colon, then the key the call carries (Term caller's request key)",
          both(lambda nm, m: m["args"][0] == ("join", [("caller",), ("text", ":"), ("input", "request key")])), memo)
    check("form 2, `the request digest`: the host's, worked out at the seam of the call and drawn from no draws (Term request digest)",
          both(lambda nm, m: m["args"][1] == ("injected", "request digest")), memo)
    check("form 3, `where the call carries a request key,` ahead of a call: the call is made where the input is there and not blank",
          both(lambda nm, m: m["when"] == (None, ("carries", "request key"))), memo)
    am = {nm: LA.step_moves(stl, nm, sflows[nm]) for nm in ("make list", "make agent", "invite")}
    ifs = {nm: [m for m in ms if m["kind"] == "answer if"] for nm, ms in am.items()}
    check("form 4, `IF <a call answers an arm> THEN <actions> MUST answer <word> ahead of every later call the row names`: the arm as the answer of an action whose answer is one arm (invite's ok), and a refusal that carries nothing",
          ifs["invite"][0]["value"] == ("arm", "ok") and ifs["invite"][0]["rule"] == "App answer 40"
          and all(any(m["kind"] == "refuse" and m["code"] == "mismatch" and m["rule"] == "App answer 39" and m["if"][2] == "mismatch"
                      and "carry" not in m for m in ms) for ms in am.values()), am["invite"])
    check("form 5, `MUST answer the <field> <Action> answers`: the result the memo kept, the text the action's own answer was kept as (make list's list id, make agent's actor id)",
          all(len(ifs[nm]) == 1 and ifs[nm][0]["value"][:2] == ("field", "result") and ifs[nm][0]["rule"] == "App answer 40"
              for nm in ("make list", "make agent")), ifs)
    # the answer ahead of every later call: the kept answer and the mismatch stand right after Read Result, ahead of every call the row
    # makes itself, and Keep Result is the row's last call
    def order(ms):
        at = lambda f: next(i for i, m in enumerate(ms) if f(m))
        r = at(lambda m: m["kind"] == "call" and m["action"] == "Read Result")
        own = [i for i, m in enumerate(ms) if m["kind"] == "call" and m["atom"] != "Idempotency Result Memo" and i > r
               and m["action"] not in ("Validate", "Permitted", "Read List")]
        return (r < at(lambda m: m["kind"] == "answer if") < at(lambda m: m["kind"] == "refuse" and m.get("code") == "mismatch")
                < min(own) and own[-1] < at(lambda m: m["kind"] == "call" and m["action"] == "Keep Result")
                and [m["action"] for m in ms if m["kind"] == "call"][-1] == "Keep Result")
    check("the answer of a call made again and the mismatch stand ahead of every call the row makes itself, and Keep Result is the last call",
          all(order(ms) for ms in am.values()), {nm: [(m["kind"], m.get("action")) for m in ms] for nm, ms in am.items()})
    for lab, old, new, why in (("App answer 40", "answers kept THEN", "answers settled THEN", "answers no `settled` that carries a result alone"),
                               ("App answer 40", "the result Read Result answers", "the answer Read Result answers", "answers no `kept` that carries a answer alone")):
        bad = dict(stl, rules=dict(stl["rules"], **{lab: stl["rules"][lab].replace(old, new)}))
        try:
            LA.step_moves(bad, "make agent", sflows["make agent"])
            check(f"a rule of form 4 or 5 that names an arm or a field the call does not answer stops the print ({new})", False, "")
        except LA.Unprinted as e:
            check(f"a rule of form 4 or 5 that names an arm or a field the call does not answer stops the print ({new})", why in str(e) or lab in str(e), str(e))
    # Bond 25 (unit `bonds: the order of an app's calls, in six rules`, step 2): a key check stands after every earlier call of
    # the row that changes whether a record of the offering atom carries the key. row_key_checks puts the check of a value the
    # call carries ahead of the row's first call, so a planted row that ends a list (List's Delete List, an action the list
    # offer names under ends) and then takes the list id stops the print, naming the row; no row of Shared Todo is one
    pl = lambda place, atom, action, args: {"kind": "call", "place": place, "atom": atom, "action": action, "args": args,
                                            "see": False, "each": None, "when": None, "rule": "the planted row"}
    add_args = [("input", "list id"), ("input", "description"), ("input", "note")]
    kept, _ = LA.row_key_checks(stl, "planted", [pl(0, "Task", "Add", add_args)])
    check("a row that takes a list id and ends no list has the key check ahead of its first call, as before",
          [(m.get("atom"), m.get("action")) for m in kept if m["kind"] == "call"] == [("List", "Read List"), ("Task", "Add")], kept)
    try:
        LA.row_key_checks(stl, "planted", [pl(0, "List", "Delete List", [("input", "list id")]), pl(1, "Task", "Add", add_args)])
        check("a row that ends a list and then takes its id stops the print, naming the row and Bond 25", False, "")
    except LA.Unprinted as e:
        check("a row that ends a list and then takes its id stops the print, naming the row and Bond 25",
              "the planted row" in str(e) and "Bond 25" in str(e) and "List's Delete List" in str(e), str(e))
    # read invitations' answer joins two reads (unit `build: the join prints a read whose answer joins two reads`): the
    # pending invitations Invitation's Read answers, those whose effective status is pending (Term pending invitation) and
    # whose invitee reference no email Profile's Read Profile answers for a person on the list (App check 62), the
    # Read Profile made once for each subject Permissions' Read answers; the print reads it from the row, the rule and the
    # Terms, never from the action's name, and App check 62 is a check of the moves
    ri = LA.step_moves(stl, "read invitations", sflows["read invitations"])
    rj = LA.read_join(stl, "read invitations")
    ria = ri[-1]
    rcalls = [m for m in ri if m["kind"] == "call"]
    check("a read's answer carries each record of one call's answer with the fields the row names, those whose status is the "
          "Term's and whose field no value a call made for each subject answers (App check 62)",
          [(m["atom"], m["action"]) for m in rcalls[-4:]] == [("List", "Read List"), ("Invitation", "Read"),
                                                             ("Permissions", "Read"), ("Profile", "Read Profile")]
          and rcalls[-1]["each"]["over"] == [rcalls[-2]["place"]] and rcalls[-1]["args"] == [("item field", "subjectRef")]
          and ria["kind"] == "answer" and ria["value"][0] == "carry each" and ria["value"][1] == rcalls[-3]["place"]
          and ria["value"][2][0] == ("tag", ("item field", "effectiveStatus"), "pending")
          and ria["value"][2][1][0] == "none among" and ria["value"][2][1][2] == rcalls[-1]["place"]
          and ria["value"][3] == [("invitedEmail", ("value", ("item field", "inviteeRef"))),
                                  ("invitationId", ("item field", "invitationId"))]
          and "App check 62" in ria["rule"] and rj["rule"] == "App check 62", ri[-5:])
    bare = {**ria, "value": (ria["value"][0], ria["value"][1], ria["value"][2][:1], ria["value"][3])}
    try:
        LA.read_join_checked("read invitations", rj, ri[:-1] + [bare])
        check("a print that answers an invitation without App check 62's test stops, naming the rule", False, "")
    except LA.Unprinted as e:
        check("a print that answers an invitation without App check 62's test stops, naming the rule",
              "App check 62" in str(e) and "read invitations" in str(e), str(e))
    stl62 = dict(stl, rules=dict(stl["rules"], **{"App check 62": stl["rules"]["App check 62"].replace("for a person on the list", "for a stranger")}))
    try:
        LA.step_moves(stl62, "read invitations", sflows["read invitations"])
        check("a rule that names another Term than the Term's stops the print, naming the row", False, "")
    except LA.Unprinted as e:
        check("a rule that names another Term than the Term's stops the print, naming the row",
              "read invitations row" in str(e) and "person on the list" in str(e), str(e))
    # read list calls for each record it answers (unit `build: the join prints a read that calls for each record it answers`):
    # the calls and the answer are read from the row's words, and a print that moves one of them stops, naming it
    import copy
    rl = LA.step_moves(stl, "read list", sflows["read list"])
    LA.list_read_checked("read list", rl)
    rcalls = [m for m in rl if m["kind"] == "call"]
    check("the read list print makes each call the row names once, the ones for each record over a list worked out",
          [(m["atom"], m["action"]) for m in rcalls if m.get("each")].count(("Profile", "Read Profile")) == 4
          and sum(1 for m in rcalls if m.get("each")) == 12 and rl[-1]["kind"] == "answer", [m["action"] for m in rcalls])

    def tampered(edit):
        t = copy.deepcopy(rl)
        edit(t)
        try:
            LA.list_read_checked("read list", t)
        except LA.Unprinted as e:
            return str(e)
        return ""

    def lets(t, n):
        return next(m for m in t if m["kind"] == "let" and m["name"] == n)

    def order(t):       # the tasks the calls are made for are the places of Read Order, not the tasks Task's Read answered
        ro = next(m for m in t if m["kind"] == "call" and m["action"] == "Read Order")
        lets(t, "tasks")["value"] = ("items", ("answer", ro["place"]))
    check("a call made for a task Task's Read did not answer stops the print",
          "Task's Read answered" in tampered(order), tampered(order))

    def look(t):        # a Look Up made for every task, not the tasks whose Count answers one
        lets(t, "asked")["value"] = ("pairs", ("list var", "taskIds"), ("list var", "subjects"))
    check("a Look Up made where Count answers none stops the print", "Look Up" in tampered(look) and "Count" in tampered(look),
          tampered(look))

    def left_out(t):    # the tasks in the order Task's Read gave them, not the sequence's
        out = t[-1]["value"][1][0][1][1]
        keep = out[2]
        t[-1]["value"][1][0] = (t[-1]["value"][1][0][0], ("list of", (out[0], out[1], ("keep list", keep[1], ("list var", "tasks"), keep[3]), out[3])))
    check("a task left out of its order stops the print", "in the order" in tampered(left_out), tampered(left_out))

    def renumbered(t):  # the places counted after the tasks Task's Read did not answer are left out
        out = t[-1]["value"][1][0][1][1]
        keep = out[2]
        placed = ("placed", ("map list", "q", keep[2], ("var", "q")))
        t[-1]["value"][1][0] = (t[-1]["value"][1][0][0], ("list of", (out[0], out[1], ("keep list", keep[1], placed, keep[3]), out[3])))
    check("a place renumbered stops the print", "its own number" in tampered(renumbered), tampered(renumbered))

    def no_keeper(t):   # the keeper of each actor id is not read
        i = next(j for j, m in enumerate(t) if m["kind"] == "call" and m["action"] == "Read" and m["atom"] == "Permissions"
                 and m.get("each") and m["each"]["list"] == ("list var", "actors"))
        del t[i]
    check("a keeper not read stops the print", "keeper" in tampered(no_keeper), tampered(no_keeper))
    # the words of a branch are read against the call's signature: a word that is no arm of it fails the print
    try:
        LA.branch_test(stl["lx"], "make list", {"atom": "Permissions", "action": "Permitted"}, "granted")
        check("a word that is no arm of the named call's answers stops the print, naming the row and the word", False, "")
    except LA.Unprinted as e:
        check("a word that is no arm of the named call's answers stops the print, naming the row and the word",
              "make list row" in str(e) and "`granted`" in str(e) and "permitted | denied" in str(e), str(e))
    try:
        LA.branch_test(stl["lx"], "read list", {"atom": "Reaction", "action": "Count"}, "holds a tally of one or more grants")
        check("a list the call does not answer stops the print", False, "")
    except LA.Unprinted as e:
        check("a list the call does not answer stops the print", "not that list" in str(e), str(e))
    # an action's answer is its row's `the action answers ...` since App answer 4 and App answer 15 went into the rows
    # (chain.md): `ok`, an arm, for the three App answer 4 named on main
    check("a row's `the action answers ok` is the step's answer, read from the row",
          all(moves[nm][-1]["kind"] == "answer" and moves[nm][-1]["value"] == ("arm", "ok")
              and moves[nm][-1]["rule"] == f"the {nm} row" for nm in ("cancel invitation", "add agent", "revoke agent key")),
          [moves[nm][-1] for nm in ("cancel invitation", "add agent", "revoke agent key")])
    # the form `answer none where` (unit `build: the to-do app is built again, once`, step 4): `the answer carries
    # <items>, or none where Read Profile answers none`; none where the call answers none, else the items from its found
    # answer: one item is the answer (read my email), more a record (who am I); a Term an earlier call finds is a field of
    # the one record it answers (who I act for: `which finds the agent's keeper (Term agent's keeper)`)
    rp = lambda nm: next(m["place"] for m in moves[nm] if m["kind"] == "call" and m["action"] == "Read Profile")
    found = lambda nm: ("value", ("answer", rp(nm)))
    pr = next((m for m in moves["who I act for"] if m["kind"] == "call" and m["action"] == "Read"), None)
    check("a read's answer of the found arm's fields, or none where the call answers none (the form `answer none where`)",
          all(not isinstance(moves[nm], str) and moves[nm][-2] == {
              "kind": "answer if", "if": ("tag is", rp(nm), "none"), "value": ("arm", "none"), "rule": moves[nm][-1]["rule"]}
              for nm in ("read my email", "who am I", "who I act for"))
          and moves["read my email"][-1]["value"] == ("field", "email", found("read my email"))
          and moves["who am I"][-1]["value"] == ("record", [
              ("actorId", ("caller",)), ("shownName", ("field", "displayName", found("who am I"))),
              ("email", ("field", "email", found("who am I")))])
          and moves["who am I"][-1]["rule"] == "the who am I row, Term shown name"
          and moves["who I act for"][-1]["value"] == ("record", [
              ("shownName", ("field", "displayName", found("who I act for"))),
              ("email", ("field", "email", found("who I act for")))])
          and pr is not None and calls("who I act for")[-1] == (
              "Profile", "Read Profile", (("field", "subjectRef", ("only", ("answer", pr["place"]))),)),
          [moves[nm] for nm in ("read my email", "who am I", "who I act for")])
    n_tests = len(ran)   # the checks that ran, counted, never typed (213 on the plain Todo's page, before a7d4b40e)
    print(f"test_resolve: {n_tests - len(problems)} of {n_tests} pass")
    for p in problems:
        print("  " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
