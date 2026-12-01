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
    n_tests = 18
    print(f"test_resolve: {n_tests - len(problems)} of {n_tests} pass")
    for p in problems:
        print("  " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
