#!/usr/bin/env python3
"""Group the resolved rules: one action, one function, in the order the Execution Contract gives
(assets/design/lowering-task.md, *One action, one function*; unit `build: Task lowers by form`, step 3).

    python3 tools/grace/group.py library/atoms/task.idd [--json]
    python3 tools/grace/group.py library/apps/shared-todo/index.md [--json]     (an app page: group_app)

Each code-bearing rule that resolve.py resolved goes to every action its subject names, in one role:
  read     the addressed record, read inside the transaction (Execution Contract Database 1, 2; Read 1)
  guard    IF ... THEN the action MUST answer a refusal of its refuses line; guards stand in the
           order of that line (Execution Contract Refusal 1)
  effect   a step: record, stand, stamp, give, replace, take out, append (GRACE-lang Term effect verbs)
  answer   the action MUST answer something that is no refusal
  frame    MUST NOT write, MUST NOT stamp, or leave: checked on the way out
  bind     a default the call takes where it omits an optional input (`MUST take the X as the Y`)
A rule that resolved nothing is listed under its action as `stopped`, never placed.

An action whose refuses line names invalid-request takes one more guard, the seam's, labelled `Execution Contract
Input 3` and carrying its condition in the group (`seam`: it is no rule of the page): invalid-request where an input
is malformed (Input 1, Input 3: no string, or text that is not well formed) and the page states no answer of its
own for a malformed value of that input, or where an input is over a cap a Term of the page states on its length
(Input 2) and no guard of the action reads that cap. Its place is invalid-request's in the refuses line.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import resolve as R  # noqa: E402


def role(shapes: list[dict], act: R.Action) -> tuple[str, int]:
    if any(s["shape"] == "binding" for s in shapes):
        return "bind", 0
    eff = next(s for s in shapes if s["shape"] == "effect")
    verb, modal = eff["detail"]["verb"], eff["detail"]["modal"]
    after = shapes[shapes.index(eff) + 1:]
    if modal == "MustNot" or verb in ("leave", "accept"):
        return "frame", 0
    # `IF the database refuses the write THEN [A] MUST answer storage-failure` (Notification Operation 7, 15): the
    # runner's answer where the commit fails (Execution Contract Read 4), placed with the frames and decided by no guard
    if any((s.get("detail") or {}).get("predicate") == "commit refused" for s in shapes):
        return "frame", 0
    if verb == "answer":
        m = after[0] if after else None
        # a refusal that carries a value is matched by its name (Invitation's `already-resolved(stored terminal)`)
        stems = [x.split("(")[0] for x in act.refuses]
        if m and m["shape"] == "member" and m["detail"]["member"] in stems:
            return "guard", stems.index(m["detail"]["member"])
        return "answer", 0
    return "effect", 0


SEAM = "Execution Contract Input 3"


def _input(i: str) -> dict:
    return {"shape": "input", "text": f"the {i}", "detail": {"input": i}}


def _reads(cond: dict, form: str, i: str) -> bool:
    """Whether a page guard's condition reads the input in the form (malformed, or EXCEEDS a bound)."""
    if "and" in cond or "or" in cond:
        return any(_reads(c, form, i) for c in cond.get("and", []) + cond.get("or", []))
    if form == "malformed" and "pred" in cond:
        d = cond["pred"].get("detail") or {}
        return d.get("predicate") == "malformed" and (d.get("of") or {}).get("detail", {}).get("input") == i
    if form == "exceeds" and cond.get("cmp") == "Exceeds":
        return (cond["left"].get("detail") or {}).get("input") == i
    return False


def seam_guard(lx, act, page_conds: list[dict]) -> dict | None:
    """Execution Contract Input 1 to 3 as the action's first guard, where its refuses line names invalid-request."""
    if "invalid-request" not in act.refuses:
        return None
    ors = []
    for i in act.inputs:
        # an input the page declares opaque content (Notification's Term payload: `the opaque content the notification
        # carries`) is held to no type: Input 3 does not reach it, and its page forbids validating it (Non-goal 10)
        if re.match(r"the opaque content\b", lx.terms.get(i, "")):
            continue
        if not any(_reads(c, "malformed", i) for c in page_conds):
            det = {"predicate": "malformed", "of": _input(i)}
            if i in act.optional:
                det["optional"] = True  # an optional input: malformed only where the call carries one
            ors.append({"pred": {"shape": "predicate", "text": f"the {i} is malformed", "detail": det}})
    for i in act.inputs:
        # the cap of the input itself (`a description's length`), not of a value derived from it (Profile's email
        # cap: `a normalized email's length`, measured in Operation 2 in place of Input 2's count)
        cap = next((t for t, d in lx.terms.items() if t.endswith("cap")
                    and re.search(rf"\b(?:an?|the) {re.escape(i)}'s length", d)), None)
        if cap and not any(_reads(c, "exceeds", i) for c in page_conds):
            ors.append({"cmp": "Exceeds", "left": _input(i),
                        "right": {"shape": "constant", "text": f"the {cap}",
                                  "detail": {"bound": cap, "term": lx.terms[cap]}}})
    if not ors:
        return None
    order, ahead = act.refuses.index("invalid-request"), False
    if re.search(rf"^\| \[{re.escape(act.name)}\] \|[^|]*\bthat is not a string\b[^|]*\| \[Invalid Request\] \|", lx.text, re.M):
        # a case row of the action answering invalid-request for an input that is not a string (Permissions' Grant,
        # Final Critique 27; Deletion Record's Record Destruction): the type test ahead of the action's other guards of
        # that refusal, which measure and compare the input as text (Execution Contract Input 1, Refusal 1: one refusal)
        ahead = True
    return {"label": SEAM, "order": order, "seam": True, **({"ahead": True} if ahead else {}),
            "cond": ors[0] if len(ors) == 1 else {"or": ors}}


def group(page: Path, pretest: dict) -> dict:
    lx = R.build_lexicon(page)
    res = R.run(page, pretest)
    trees = {r["label"]: R.parse_tree(r["tree"]) for r in pretest["rows"] if r.get("tree")}
    out: dict[str, dict] = {a: {"signature": f"{v.sig}({', '.join(v.inputs)})", "refuses": v.refuses,
                                "read": [], "bind": [], "guard": [], "effect": [], "answer": [], "frame": [], "stopped": []}
                            for a, v in lx.actions.items()}
    for r in res:
        if r["kind"] != "code":
            continue
        t = trees[r["label"]]
        subj = t[2] if t[0] == "RIf" else t[1]
        acts = R.subject_actions(R.words_of(subj[1]), lx)
        for a in acts:
            g = out[a.name]
            if r["verdict"] != "resolved":
                g["stopped"].append({"label": r["label"], "phrase": r["phrase"], "why": r["why"]})
                continue
            k, order = role(r["shapes"], a)
            g[k].append({"label": r["label"], "order": order})
    conds = {r["label"]: r.get("cond") for r in res}
    pl = R.pair_list(lx)
    for a, g in out.items():
        if pl:
            # the list of pairs malformed (Deletion Record Operation 33: `the call's key values are malformed`) stands
            # first among its refusal's guards, ahead of those that read each pair of it (Operation 28 to 32)
            def shape(c):
                d = (c or {}).get("pred", {}).get("detail") or {}
                return d.get("predicate") == "malformed" and (d.get("of") or {}).get("shape") == "input" \
                    and d["of"]["detail"].get("input") == pl["input"] and not d["of"]["detail"].get("each")
            g["guard"].sort(key=lambda x: not shape(conds.get(x["label"])))
        sg = seam_guard(lx, lx.actions[a], [conds[x["label"]] for x in g["guard"] if conds.get(x["label"])])
        if sg:
            # (a guard `ahead` stands first among its refusal's guards: the sort below keeps the list's order)
            g["guard"].insert(0, sg) if sg.get("ahead") else g["guard"].append(sg)
    for g in out.values():
        g["guard"].sort(key=lambda x: x["order"])
        # every action that names a record by its key reads it first (the pipeline's Step 1)
        g["read"] = ["the addressed record, by the key the call carries"] if any(
            i.endswith(" id") for i in g["signature"].split("(")[1].rstrip(")").split(", ")) else []
    return out


def group_app(page: Path, pretest: dict) -> dict:
    """An app page's actions, one each, in its Actions table's order: the atom calls its row names, in the row's order;
    its gate (or `ungated`); the checks and the answers whose rules name it, in the page's order; and the rules that
    name it but stopped. A stopped rule whose subject names no action of the table is listed once, under `stopped`."""
    lx = R.build_app_lexicon(page)
    res = R.run_app(page, pretest)
    trees = {r["label"]: R.parse_tree(r["tree"]) for r in pretest["rows"] if r.get("tree")}
    out = {a.name: {"calls": [f"{R.possessive(c.atom)} {c.action}" for c in a.calls], "gate": None,
                    "check": [], "answer": [], "stopped": []} for a in lx.actions.values()}
    loose = []
    for r in res:
        if r["kind"] != "code":
            continue
        if r["verdict"] != "resolved":
            t = trees[r["label"]]
            subj = t[2] if t[0] == "RIf" else t[1]
            acts = R.app_subject(R.app_words(subj[1]), lx) if subj[0] == "SAtom" else None
            stop = {"label": r["label"], "phrase": r["phrase"], "why": r["why"]}
            for a in acts or []:
                out[a]["stopped"].append(stop)
            if not acts:
                loose.append(stop)
            continue
        for a in r["actions"]:
            g = out[a]
            if r["form"] in ("gate", "ungated"):
                g["gate"] = {"label": r["label"], **({"scope": r["scope"], "asks": r["asks"]} if r["form"] == "gate"
                                                     else {"ungated": True})}
            elif r["form"] in ("confirm", "refuse where"):
                g["check"].append({"label": r["label"], "form": r["form"]})
            else:
                g["answer"].append({"label": r["label"], "form": r["form"]})
    # where the need line names each action's scopes (bonds.md Term per-action field), it gates the actions it names and
    # leaves every other one ungated (Bonds Bond 22 (b)); a rule that ungates one of the others keeps its own label
    if lx.gates is not None:
        asks = [{"atom": a, "action": x, "subject": lx.need.get("subject", ""), "arms": lx.need.get("arms", [])}
                for c in lx.need.get("calls", []) for a, alx in lx.atoms.items() for x in alx.actions
                if x.lower() == c.lower()]
        for a, g in out.items():
            if a in lx.gates:
                g["gate"] = {"label": "Term need permission", "scope": ", ".join(s["scope"] for s in lx.gates[a]),
                             **({"asks": asks[0]} if len(asks) == 1 else {})}
            elif not g["gate"]:
                g["gate"] = {"label": "Term need permission", "ungated": True}
    return {"actions": out, "stopped": loose}


def main(argv: list[str]) -> int:
    page = Path(argv[1])
    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page), "--no-locks"],
                       capture_output=True, text=True, check=True)
    if R.is_app_page(page.read_text(encoding="utf-8")):
        g = group_app(page, json.loads(p.stdout))
        if "--json" in argv:
            print(json.dumps(g, indent=1, ensure_ascii=False))
            return 0
        for a, x in g["actions"].items():
            gate = x["gate"]
            print(f"{a}: {' ; '.join(x['calls'])}")
            print(f"  gate    " + ("none" if not gate else gate["label"] + (" (ungated)" if gate.get("ungated") else f" {gate['scope']}")))
            for k in ("check", "answer"):
                if x[k]:
                    print(f"  {k:7} " + ", ".join(i["label"] for i in x[k]))
            for s in x["stopped"]:
                print(f"  stopped {s['label']}: {s['phrase']!r}")
        for s in g["stopped"]:
            print(f"stopped {s['label']}: {s['phrase']!r}")
        return 0
    g = group(page, json.loads(p.stdout))
    if "--json" in argv:
        print(json.dumps(g, indent=1))
        return 0
    for a, x in g.items():
        print(f"{a}: {x['signature']}")
        for k in ("bind", "guard", "effect", "answer", "frame"):
            if x[k]:
                print(f"  {k:7} " + ", ".join(i["label"] for i in x[k]))
        for s in x["stopped"]:
            print(f"  stopped {s['label']}: {s['phrase']!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
