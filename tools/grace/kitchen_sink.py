#!/usr/bin/env python3
"""tools/grace/kitchen_sink.py — every grounded atom joined at once, and an evil atom that tries to break the join.

Unit `proof: the kitchen sink — every atom joined at once` (Scott, 2026-12-08 11:43 AM Central: "we need a kitchen
sink app. Simply dump every atom into a page and test?!"). The fixture tools/grace/fixtures/kitchen-sink.md is not an
app and not a library page: its `## Atoms` section lists every atom in library/atoms whose Ledger reads `status: done`,
and it has no purpose of its own. This script writes it from the library (so it follows the library), then reads it:

  - the derivation (derive_bonds.derive): needs that meet one offer, several (with each need's candidate count) or
    none, the offers no need meets, sorted by bond kind, and the cycles of the whole library's bond graph;
  - collisions: a shared vocabulary word an atom defines again with its own Term line (two meanings for one word at
    the join), and a word on a bond line (a key, a takes or carries value) that two atoms define differently and the
    vocabulary does not declare;
  - id words with no kind: a key word ending in `id` on a need or offer line whose vocabulary type is plain opaque, or
    which the vocabulary does not declare at all;
  - the evil atom (evil.py): its seven planted sins, each alone, and the mutating variants, each judged by the gate,
    the lint, derive_bonds and its cycle check;
  - the order (unit `proof: the kitchen sink prints every order, on every new atom`, Scott 2026-12-22): what
    derive_bonds already met, printed from the atoms' follow-up and key lines alone in the three parts of the council's
    hand print (assets/design/order-hand-test.md): A follow-up, B on end, C key. Each need is marked by its producing
    atoms (an atom's offers merged): forced (one), several (named), dormant (a follow-up need no offer meets, Bonds
    Follow-up 6) or unmet; an offer no need meets is idle. A cycle among the forced edges fails the run, naming the
    edge that closes it. The last print is stored in fixtures/kitchen-sink-order.txt.
  - the chains (unit `tooling: the chain of owed calls is printed`; the council's assets/plan.md, *Chains of owed
    calls*, Scott 2026-12-24 9:52 AM Central): for each action of an app, the chain of calls it sets off, derived
    from the bond lines (chains below): each call, its place in the order, and the bond line that owes it. Where one
    call owes two calls of one atom instance and no line orders them (Bonds Follow-up 11), the print fails and names
    the two. Nothing caps a chain; measure.py prints each action's length and the longest.

Usage:
  python3 tools/grace/kitchen_sink.py --write            # write the fixture from the library
  python3 tools/grace/kitchen_sink.py [--json]           # the derivation, collisions, kindless ids and the order
  python3 tools/grace/kitchen_sink.py --order            # the fast part alone: the order's difference from the last run
  python3 tools/grace/kitchen_sink.py --evil [--variants N] [--seed S] [--jobs J] [--json]   # and the evil atom
  python3 tools/grace/kitchen_sink.py --chains [<app page>] [--json]   # each action's chain (default Shared Todo)
Exit 1 on a cycle among forced edges, or on two owed calls no line orders; 2 where the fixture is stale against the
library.
"""
from __future__ import annotations

import difflib
import json
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check  # noqa: E402
import derive_bonds  # noqa: E402

ROOT = HERE.parent.parent
SHARED_TODO = ROOT / "library" / "apps" / "shared-todo" / "index.md"
FIXTURE = HERE / "fixtures" / "kitchen-sink.md"
ORDER_STORE = HERE / "fixtures" / "kitchen-sink-order.txt"
TERM = re.compile(r"^Term ([^:\n]+): (.+)$", re.M)


def grounded_atoms(root: Path = ROOT) -> list[tuple[str, Path]]:
    """Every atom page of library/atoms whose Ledger reads `status: done`, as (title, path), by file name."""
    out = []
    for p in sorted([*(root / "library" / "atoms").glob("*.idd"), *(root / "library" / "atoms").glob("*.md")]):
        if p.name.startswith("_"):
            continue
        text = p.read_text(encoding="utf-8")
        if re.search(r"^status: done\b", text, re.M):
            m = re.search(r"^title: (.+)$", text, re.M)
            out.append(((m.group(1) if m else p.stem).strip(), p))
    return out


def fixture_text(atoms: list[tuple[str, Path]], extra: list[tuple[str, str]] = ()) -> str:
    lines = ["# Kitchen sink", "",
             "A test fixture, not an app and not a library page: it has no purpose of its own. Written by "
             "tools/grace/kitchen_sink.py --write from every atom in library/atoms whose Ledger reads `status: done` "
             "(unit `proof: the kitchen sink — every atom joined at once`).", "", "## Atoms", ""]
    lines += [f"- [{t}](../../../library/atoms/{p.name})" for t, p in atoms]
    lines += [f"- [{t}]({href})" for t, href in extra]
    return "\n".join(lines) + "\n"


def write_fixture(root: Path = ROOT) -> Path:
    FIXTURE.parent.mkdir(parents=True, exist_ok=True)
    FIXTURE.write_text(fixture_text(grounded_atoms(root)), encoding="utf-8")
    return FIXTURE


def derivation(page: Path = FIXTURE, root: Path = ROOT) -> dict:
    """The counts of the whole library's join."""
    d = derive_bonds.derive(page, root)
    sorts = Counter(n["sort"] for n in d["needs"])
    ambiguous = sorted(((derive_bonds.describe(n["line"], n["atom"]), len(n["offers"]))
                        for n in d["needs"] if n["sort"] == "ambiguous"), key=lambda x: (-x[1], x[0]))
    unmet = [derive_bonds.describe(n["line"], n["atom"]) + (" (allowed)" if n["sort"] == "unmet, allowed" else "")
             for n in d["needs"] if n["sort"].startswith("unmet")]
    idle = defaultdict(list)
    for o in d["idle offers"]:
        idle[o["kind"]].append(derive_bonds.describe(o, o["instance"]))
    cyc = [" -> ".join(c.get("cycle", [])) + (f" (closed by {'; '.join(c['closed by']['bond'])})"
                                               if c.get("closed by") else "")
           if isinstance(c, dict) else str(c) for c in d["cycles"]]
    cyc_all = [" -> ".join(c.get("cycle", [])) if isinstance(c, dict) else str(c) for c in d["cycles with every candidate"]]
    return {"atoms": len(d["atoms"]), "needs": len(d["needs"]), "exact": sorts["exact"],
            "ambiguous": sorts["ambiguous"], "unmet": sorts["unmet"], "unmet, allowed": sorts["unmet, allowed"],
            "ambiguous needs": ambiguous, "unmet needs": unmet,
            "idle offers by kind": {k: sorted(v) for k, v in sorted(idle.items())},
            "cycles": cyc, "cycles with every candidate": cyc_all, "seconds": d["seconds"], "raw": d}


def collisions(atoms: list[tuple[str, Path]], root: Path = ROOT) -> dict:
    """Shared words an atom defines again, and bond-line words two atoms define differently."""
    words, types = check.declared_words(root)
    vocab_text = (root / "library" / "shared-vocabulary.md").read_text(encoding="utf-8")
    shared = {m.group(1).strip() for m in TERM.finditer(vocab_text)}
    kinds = check.bond_kinds(root)
    defs = defaultdict(dict)              # word -> {atom: definition}
    seam = defaultdict(set)               # word -> atoms whose bond lines carry it
    for title, p in atoms:
        text = p.read_text(encoding="utf-8")
        for m in TERM.finditer(text):
            w = m.group(1).strip()
            if w.startswith(("need ", "offer ")):
                continue
            defs[w][title] = re.sub(r"\s+—\s+an? \[[^\]]+\]\.?$", "", m.group(2).strip())
        for b in check.bond_lines(p, kinds):
            f = b["fields"]
            for v in [f.get("key"), *(f.get("takes") or []), *(f.get("carries") or [])]:
                if isinstance(v, str) and v:
                    seam[v].add(title)
    # a vocabulary category (`Term records:`, `Term actors:` ...) is the page's structure, declared on every page
    categories = set(check.vocabulary_categories())
    vocab_def = {m.group(1).strip(): m.group(2).strip() for m in TERM.finditer(vocab_text)}
    offered = defaultdict(set)            # an id word -> the atoms whose key offer mints it
    for title, p in atoms:
        for b in check.bond_lines(p, kinds):
            if b["side"] == "offer" and isinstance(b["fields"].get("key"), str):
                offered[b["fields"]["key"]].add(title)
    shadowed, owned = [], []
    for w, by in sorted(defs.items()):
        if w not in shared or w in categories:
            continue
        for a, meaning in sorted(by.items()):
            row = {"word": w, "atom": a, "atom says": meaning, "vocabulary says": vocab_def.get(w, "")}
            (owned if a in offered.get(w, ()) else shadowed).append(row)
    seam_clash = []
    for w, users in sorted(seam.items()):
        if w in words or w in types:
            continue
        meanings = {a: defs[w][a] for a in users if a in defs.get(w, {})}
        if len(users) >= 2 and len(set(meanings.values())) != 1:
            seam_clash.append((w, sorted(users), meanings))
    multi = {w: a for w, a in defs.items() if len(a) >= 2}
    differing = sum(1 for a in multi.values() if len(set(a.values())) > 1)
    return {"shared words defined again": shadowed, "an id defined again by the atom that mints it": len(owned),
            "bond words with two meanings": seam_clash,
            "words defined by two or more atoms": len(multi), "of them, with different definitions": differing}


def kindless_ids(atoms: list[tuple[str, Path]], root: Path = ROOT) -> dict:
    """Id words on need and offer lines with no kind: plain opaque, or not declared."""
    words, _ = check.declared_words(root)
    kinds = check.bond_kinds(root)
    used = defaultdict(set)
    for title, p in atoms:
        for b in check.bond_lines(p, kinds):
            k = b["fields"].get("key")
            if isinstance(k, str) and re.search(r"\bid$", k):
                used[k].add(title)
    return {"opaque": sorted((w, sorted(a)) for w, a in used.items() if words.get(w) == "opaque"),
            "undeclared": sorted((w, sorted(a)) for w, a in used.items() if w not in words),
            "with a kind": sorted((w, words[w]) for w in used if words.get(w) not in (None, "opaque"))}


def order(d: dict) -> tuple[list[str], list[dict]]:
    """The order section, printed from derive_bonds.derive's result alone, and the cycles among its forced edges."""
    def v(b: dict, f: str) -> str:
        x = b["fields"].get(f) or ""
        return x if isinstance(x, str) else ", ".join(x if isinstance(x, list) else sorted(x))

    def makers(n: dict) -> list[str]:
        return sorted({o["instance"] for o in n["offers"]})

    def mark(n: dict) -> str:
        m = makers(n)
        return (("dormant" if n["line"]["kind"] == "follow-up" else "unmet") if not m else "forced" if len(m) == 1
                else "several: " + ", ".join(m))

    offers = {(o["instance"], o["line"]): o for o in [o for n in d["needs"] for o in n["offers"]] + d["idle offers"]}
    met = {(o["instance"], o["line"]) for n in d["needs"] for o in n["offers"]}
    count = lambda ns: ", ".join(f"{k} {sum(1 for n in ns if mark(n).split(':')[0] == k)}"
                                 for k in ("forced", "several", "dormant", "unmet"))
    # A. follow-up
    fo = [o for o in offers.values() if o["kind"] == "follow-up"]
    fn = [n for n in d["needs"] if n["line"]["kind"] == "follow-up"]
    idle = [o for o in fo if (o["instance"], o["line"]) not in met]
    out = [f"A. After, chosen (follow-up lines): {len(fo)} offers, {len(fn)} needs; {count(fn)}; idle {len(idle)}"]
    for n in fn:
        for o in n["offers"] or [None]:
            head = f"{o['instance']}.{v(o, 'after')} [{v(o, 'answering')}]" if o else "no offer"
            out.append(f"   {head}  ->  {n['atom']}.{v(n['line'], 'runs')}   {v(n['line'], 'takes')}   "
                       f"producers {len(makers(n))}   {mark(n)}   consume")
    out += [f"   {o['instance']}.{v(o, 'after')} [{v(o, 'answering')}]  ->  no need   carries {v(o, 'carries')}   idle"
            for o in idle]
    # B. on end
    ends = [(o, e) for o in offers.values() if o["kind"] == "key" for e in sorted(o["fields"].get("ends") or ())]
    on_end = [n for n in d["needs"] if n["line"]["kind"] == "key" and n["line"]["fields"].get("on end")]
    out.append(f"B. After, forced, out of the net (ends and on end lines; Bonds Key 3 owes each call): {len(ends)} "
               f"ending actions, {len(on_end)} on end needs; {count(on_end)}")
    step = {}                                            # an ending action -> the on end actions its forced needs run
    for o, e in ends:
        reach = [f"{n['atom']}.{v(n['line'], 'on end')}" for n in on_end if mark(n) == "forced" and o in n["offers"]]
        step[f"{o['instance']}.{e}"] = reach
        out.append(f"   {o['instance']}.{e}  ({v(o, 'key')})  ->  {', '.join(reach) or 'no need meets it alone'}")
    for n in on_end:
        if mark(n) != "forced":
            cands = [f"{o['instance']}.{e}" for o, e in ends if o in n["offers"]]
            out.append(f"   {n['atom']}.{v(n['line'], 'on end')}  ({v(n['line'], 'key')})  <-  "
                       + (f"several, producers {len(makers(n))}, bound per app: {', '.join(cands)}"
                          if cands else mark(n)))
    walk, chains = [[a] for a in step if not any(a in r for r in step.values())], []
    while walk:                                          # follow each ending action's forced steps to their end
        c = walk.pop()
        nxt = [b for b in step.get(c[-1], []) if b not in c]
        walk += [c + [b] for b in nxt]
        chains += [] if nxt else [c]
    out += [f"   chain:  {' -> '.join(c)}" for c in sorted(chains) if len(c) > 2]
    # C. key
    kn = [n for n in d["needs"] if n["line"]["kind"] == "key"]
    kidle = [o for o in offers.values() if o["kind"] == "key" and (o["instance"], o["line"]) not in met]
    out.append(f"C. Before (key lines): a write of a key owes the offer's existence check first (Bonds Key 21 to 24): "
               f"{len(kn)} key needs; {count(kn)}; idle offers {len(kidle)}")
    for n in kn:
        reads = sorted({f"{o['instance']}.{v(o, 'calls')}" for o in n["offers"]})
        out.append(f"   {n['atom']} ({v(n['line'], 'key')}; pairs {v(n['line'], 'pairs')})  <-  "
                   + (f"{reads[0]}   read   forced" if mark(n) == "forced" else
                      f"several, producers {len(makers(n))}: {', '.join(reads)}" if reads else mark(n)))
    out += [f"   {o['instance']}.{v(o, 'calls')} ({v(o, 'key')})  <-  no need   idle" for o in kidle]
    edges = [(makers(n)[0], n["atom"], derive_bonds.describe(n["line"], n["atom"]))
             for n in fn + kn if mark(n) == "forced"]
    cycles = derive_bonds.cycle_check([a for a, _ in d["atoms"]], edges)
    out += [f"CYCLE among forced edges: {' -> '.join(c['cycle'])}; closed by {'; '.join(c['closed by']['bond'])}, "
            f"into {c['closed by']['atom']}" for c in cycles]
    return out, cycles


def chains(page: Path = SHARED_TODO) -> dict:
    """For each action of the app, the chain of calls it sets off, derived from the bond lines. The row's own calls, in
    the row's order (resolve.py's lexicon of the page), are the chain's roots; after each call come the calls the bonds
    owe for it, as lower_app.owed_calls derives them from the atoms' need and offer lines (the on end calls, Key 3; the
    follow-up calls, Follow-up 1, each after the referential integrity checks of the keys it takes, Key 22), each owed
    call's own owed calls with it, in the order Term owed call gives: instance by instance in the order the page lists
    the atom instances, all the calls owed to one instance before any owed to the next, one instance's on end calls in
    code-point order of the deleted parent keys (Key 32). A row call that names a follow-up call already owed in the
    chain is that call, and is not made twice. Where one call owes two calls of one atom instance (two follow-up calls,
    a follow-up call and an on end call, or two on end calls for one deleted parent key), no line orders them (Bonds
    Follow-up 11): the chain names the two as a fault. A call met again inside its own owed calls is a fault too.

    A deployment action (Bonds Term deployment action) prints among the actions, under its rule's label: each rule of
    the page that says its calls are `one action of the deployment`, its calls the rule's `<Atom>'s <Action>` phrases
    in order, resolved against the page's lexicon as a row's calls are, `call` or `calls` before a phrase opening it as
    a clause does, and a phrase naming a call the rule has named already being that call. Its owed calls follow as a
    row's do, the page's rule standing for its row (Follow-up 8). A rule whose phrases resolve to no action is a fault
    naming the rule."""
    import lower_app
    import resolve
    ends, follows, left = lower_app.owed_calls(page)
    order = [n for n, _ in derive_bonds.derive(page)["atoms"]]
    lx = resolve.build_app_lexicon(page)

    def owed(atom: str, action: str) -> list[dict]:
        """The calls one call owes, grouped by the instance they are owed to, in the page's order of instances."""
        groups: dict[str, list[dict]] = defaultdict(list)
        e = ends.get(f"{atom} {action}")
        for c in (e["calls"] if e else []):
            groups[c["atom"]].append({"kind": "on end", "atom": c["atom"], "action": c["action"], "bond": c["bond"],
                                      "when": "for each value it ends, in code-point order of the keys (Key 32)"})
        for f in follows.get(f"{atom} {action}", []):
            checks = [{"kind": "check", "atom": k["atom"], "action": k["action"], "bond": k["bond"],
                       "when": f"before the follow-up, of the value in place {k['place'] + 1} of what it takes, once "
                               "per key value per app action (Term referential integrity check)"}
                      for k in f["checks"]]
            groups[f["atom"]].append({"kind": "follow-up", "atom": f["atom"], "action": f["action"], "bond": f["bond"],
                                      "when": f"where it answers {f['answering']}", "checks": checks})
        return [c for a in sorted(groups, key=lambda a: order.index(a) if a in order else len(order))
                for c in groups[a]]

    out: dict[str, dict] = {}
    runs = list(lx.actions.items()) + deployment_actions(page, lx)
    for name, act in runs:
        calls: list[dict] = []
        faults: list[str] = []
        pending: list[tuple[str, str]] = []           # follow-up calls made, which a later row call may name

        def walk(atom: str, action: str, kind: str, bond: str, when: str, depth: int, stack: tuple) -> None:
            calls.append({"place": len(calls) + 1, "depth": depth, "kind": kind, "atom": atom, "action": action,
                          "bond": bond, "when": when})
            if (atom, action) in stack:
                faults.append(f"{atom} {action} is owed again inside its own owed calls: "
                              + " -> ".join(f"{a} {x}" for a, x in stack + ((atom, action),)))
                return
            got = owed(atom, action)
            by: dict[str, list[dict]] = defaultdict(list)
            for c in got:
                by[c["atom"]].append(c)
            for inst, cs in by.items():
                if len(cs) > 1:
                    faults.append(f"{atom} {action} owes {inst} two calls no line orders (Bonds Follow-up 11): "
                                  + "; ".join(f"{c['kind']} {c['action']} ({c['bond']})" for c in cs))
            for c in got:
                for k in c.get("checks", []):
                    calls.append({"place": len(calls) + 1, "depth": depth + 1, **k})
                if c["kind"] == "follow-up":
                    pending.append((c["atom"], c["action"]))
                walk(c["atom"], c["action"], c["kind"], c["bond"], c["when"], depth + 1, stack + ((atom, action),))

        if getattr(act, "deployment", False) and not act.calls:
            faults.append(f"{name} says its calls are one action of the deployment, and its phrases resolve to no "
                          "action of an atom of the page")
        for c in act.calls:
            if (c.atom, c.action) in pending:
                pending.remove((c.atom, c.action))
                continue
            walk(c.atom, c.action, "row", "the row", f"when {c.when}" if c.when else "", 0, ())
        out[name] = {"calls": calls, "owed": sum(1 for c in calls if c["kind"] != "row"), "faults": faults}
    return {"page": str(page.relative_to(ROOT) if page.is_absolute() else page), "actions": out, "left": left}


DEPLOYMENT_RULE = re.compile(r"^((?:App|Bond) [a-z]+ \d+): (.*one action of the deployment.*)$", re.M)


def deployment_actions(page: Path, lx, text: str | None = None) -> list[tuple[str, object]]:
    """Each rule of the app's page that says its calls are `one action of the deployment` (Bonds Term deployment
    action), as an action whose calls are the rule's `<Atom>'s <Action>` phrases in order: resolve.row_calls reads them
    as it reads a row's, `call` or `calls` before a phrase opening it as a clause (`the connector MUST call Credential's
    Verify of ...`), and a phrase naming a call the rule has named already is that call (App permission 87's `none of
    Delegation's Grant, ...` speaks of the calls it has named), not a second one."""
    import resolve
    text = resolve.above_status(page.read_text(encoding="utf-8") if text is None else text)
    names = "|".join(re.escape(resolve.possessive(a)) for a in sorted(lx.atoms, key=len, reverse=True))
    out = []
    for m in DEPLOYMENT_RULE.finditer(text):
        rule = re.sub(rf"\bcalls? (?=(?:{names}) )", lambda x: x.group(0).rstrip() + ": ", m.group(2)) if names \
            else m.group(2)
        calls, unread = resolve.row_calls(rule, lx.atoms)
        seen, kept = set(), []
        for c in calls:
            if (c.atom, c.action) not in seen:
                seen.add((c.atom, c.action))
                kept.append(c)
        act = resolve.AppAction(f"{m.group(1)} (a deployment action)", m.group(2), kept, unread)
        act.deployment = True
        out.append((act.name, act))
    return out


def chain_lines(ch: dict) -> list[str]:
    """The chains as text: each action, then its calls in order, indented by how deep each is owed."""
    lines = []
    for name, a in ch["actions"].items():
        lines.append(f"{name}: {len(a['calls'])} calls, {a['owed']} owed")
        for c in a["calls"]:
            lines.append(f"  {c['place']:>3}. {'  ' * c['depth']}{c['atom']} {c['action']}   {c['kind']}"
                         + (f", {c['when']}" if c["when"] else "") + ("" if c["kind"] == "row" else f"   {c['bond']}"))
        lines += [f"  FAULT: {f}" for f in a["faults"]]
    lengths = {n: len(a["calls"]) for n, a in ch["actions"].items()}
    top = max(lengths.values(), default=0)
    lines.append(f"Longest chain: {top} calls ({', '.join(n for n, v in lengths.items() if v == top)}). No cap.")
    lines += [f"Not derived (the bond lines do not say it): {x}" for x in ch["left"]]
    return lines


def main(argv: list[str]) -> int:
    if "--chains" in argv:
        rest = [a for a in argv[argv.index("--chains") + 1:] if not a.startswith("--")]
        ch = chains(Path(rest[0]) if rest else SHARED_TODO)
        print(json.dumps(ch, indent=1) if "--json" in argv else "\n".join(chain_lines(ch)))
        return 1 if any(a["faults"] for a in ch["actions"].values()) else 0
    if "--write" in argv:
        print(f"wrote {write_fixture().relative_to(ROOT)}")
        return 0
    if not FIXTURE.exists() or FIXTURE.read_text(encoding="utf-8") != fixture_text(grounded_atoms()):
        print("kitchen-sink.md is stale against the library: run with --write", file=sys.stderr)
        return 2
    if "--order" in argv:
        t0 = time.perf_counter()
        lines, cycles = order(derive_bonds.derive(FIXTURE, ROOT))
        last = ORDER_STORE.read_text(encoding="utf-8").splitlines() if ORDER_STORE.exists() else []
        diff = list(difflib.unified_diff(last, lines, "the last run", "this run", lineterm="", n=0))
        print("\n".join(diff or ["The order: no difference from the last run."]))
        print("\n".join(l for l in lines if l.startswith(("A.", "B.", "C.", "CYCLE"))))
        if not cycles:
            ORDER_STORE.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"Order run: {time.perf_counter() - t0:.2f} s.")
        return 1 if cycles else 0
    atoms = grounded_atoms()
    t0 = time.perf_counter()
    res = {"derivation": derivation(), "collisions": collisions(atoms), "kindless ids": kindless_ids(atoms)}
    res["order"], cycles = order(res["derivation"].pop("raw"))
    if "--evil" in argv:
        import evil
        n = int(argv[argv.index("--variants") + 1]) if "--variants" in argv else 5
        seed = int(argv[argv.index("--seed") + 1]) if "--seed" in argv else None
        jobs = int(argv[argv.index("--jobs") + 1]) if "--jobs" in argv else 3
        res["evil"] = evil.run(variants=n, seed=seed, jobs=jobs)
    res["seconds"] = round(time.perf_counter() - t0, 1)
    print(json.dumps(res, indent=1, default=list))
    return 1 if cycles else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
