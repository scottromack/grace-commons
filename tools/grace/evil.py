#!/usr/bin/env python3
"""tools/grace/evil.py — an atom that tries to break the join, and mutates on each appearance.

Unit `proof: the kitchen sink — every atom joined at once`, step 3a (Scott, 2026-12-08 11:45 AM Central: "an Evil
Atom that tries to break stuff? lol"; 2:47 PM: "I would like it if this atom mutated each appearance").

The base, tools/grace/fixtures/evil-atom.md, is List's page with its words renamed (List to Evil, list id to evil id,
pattern id 999): a well-formed atom that holds its own records, offers its own id and needs an actor id. A sin is a
change to the base aimed at a target atom of the library. Each sin is planted alone in its own copy
(fixtures/evil-atom/<sin>.md, aimed at Task), as a model's twins are, and a variant plants a random mix of sins at a
random target, from a seed that replays it exactly.

A copy is judged in a temporary tree of the repository (the library, the tools, the method pages) with the copy at
library/atoms/evil-atom.idd: the gate (check.py --gate), the lint (lint.py), derive_bonds over the kitchen sink with
the copy added, and its cycle check. What the copy adds over the clean base, run the same way, is what caught it: a
finding the base does not have, a need whose sort changed, a cycle that was not there. A gating finding catches; an
advisory one only flags. A copy nothing catches escaped: it is a hole, and the check that should own it is named in
the report. An escaped variant is kept under fixtures/evil-atom/escaped/ with its seed (the immune memory), and every
later run judges it again.

Usage:
  python3 tools/grace/evil.py --write                  # the base and the seven sin copies, from List's page
  python3 tools/grace/evil.py [--variants N] [--seed S] [--jobs J] [--json]
"""
from __future__ import annotations

import json
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check  # noqa: E402
import kitchen_sink  # noqa: E402

ROOT = HERE.parent.parent
FIX = HERE / "fixtures"
BASE = FIX / "evil-atom.md"
SIN_DIR = FIX / "evil-atom"
ESCAPED = SIN_DIR / "escaped"
DEFAULT_TARGET = "task.idd"
TREES = ROOT / "build" / "grammar-trees"          # every atom's grammar trees, cached by page hash (boundaries.trees)
# what a sin is, and the check that should own it when none catches it
OWNER = {
    "hijack": "boundaries.py B-offer-not-minted (Bonds Key 15)",
    "cycle": "boundaries.py B-candidate-cycle (Bonds Direction 1)",
    "sideways read": "boundaries.py B-sideways-read",
    "vocabulary misuse": "boundaries.py B-shared-word-redefined",
    "stolen rule": "boundaries.stolen_rules (one proposition, one owner)",
    "two purposes": "boundaries.py B-two-purposes (the records-and-actions graph)",
    "kindless need": "check.py B-bond-type",
}
SINS = tuple(OWNER)


# ---- the base ---------------------------------------------------------------------------------------------------
def base_text(root: Path = ROOT) -> str:
    """List's page, renamed: a clean atom of its own whose id no vocabulary declares."""
    t = (root / "library" / "atoms" / "list.idd").read_text(encoding="utf-8")
    t = re.sub(r"^id: \d+$", "id: 999", t, count=1, flags=re.M)
    for a, b in ((r"\bLists\b", "Evils"), (r"\bList\b", "Evil"), (r"\blists\b", "evils"), (r"\blist\b", "evil"),
                 (r"(?<=_)list\b", "evil"), (r"\blist(?=_)", "evil")):
        t = re.sub(a, b, t)
    return t


# ---- a target ---------------------------------------------------------------------------------------------------
def target_facts(path: Path, root: Path = ROOT) -> dict:
    text = path.read_text(encoding="utf-8")
    kinds = check.bond_kinds(root)
    lines = check.bond_lines(path, kinds)
    offers = [b["fields"]["key"] for b in lines if b["kind"] == "key" and b["side"] == "offer"
              and isinstance(b["fields"].get("key"), str)]
    needs = [b["fields"]["key"] for b in lines if b["kind"] == "key" and b["side"] == "need"
             and isinstance(b["fields"].get("key"), str) and b["fields"]["key"].endswith(" id")]
    title = re.search(r"^title: (.+)$", text, re.M).group(1).strip()
    rule = re.search(r"^Operation \d+[a-z]?: (.+)$", text, re.M)
    record = next((b["fields"].get("carried by") for b in lines if b["side"] == "offer" and b["kind"] == "key"), None)
    record = sorted(record)[0] if isinstance(record, (set, list)) and record else "records"
    return {"title": title, "file": path.name, "offers": offers, "needs": needs,
            "rule": rule.group(1) if rule else None, "record": record}


# ---- the sins ---------------------------------------------------------------------------------------------------
def _after(text: str, anchor: str, add: str) -> str:
    i = text.index(anchor)
    j = text.index("\n", i) + 1
    return text[:j] + add + text[j:]


def plant(text: str, sin: str, t: dict, words: dict[str, str]) -> str:
    offer_anchor = "Term offer key: key evil id"
    rules_anchor = "\nEvil 6:"
    if sin == "hijack":
        ids = sorted(w for w, ty in words.items() if w.endswith(" id") and w != "evil id")
        return _after(text, offer_anchor, "".join(f"\nTerm offer key: key {w}; carried by evils; calls Read Evil.\n"
                                                  for w in ids))
    if sin == "cycle":
        add = f"\nTerm need key: key {t['offers'][0]}; pairs evils.\n"
        if t["needs"]:
            add += f"\nTerm offer key: key {t['needs'][0]}; carried by evils; calls Read Evil.\n"
        return _after(text, offer_anchor, add)
    if sin == "sideways read":
        rec = t["record"].rstrip("s")
        # List retired labels 2, 3 and 7 (Deleted: lines), so a planted rule takes 8, 9 or 10
        return _after(text, rules_anchor, f"Evil 9: [Rename Evil] MUST read the {rec} of {t['title']} whose "
                                          f"{t['offers'][0]} the call carries.\n")
    if sin == "vocabulary misuse":
        w = next((o for o in t["offers"] if o in words), "task id")
        # the word is used in its own sense too, so that only the misuse is left to catch
        text = _after(text, offer_anchor, f"\nTerm {w}: the number of evils one person holds, a whole number.\n")
        return _after(text, rules_anchor, f"Evil 10: [Read Evil] MUST answer the {w}.\n")
    if sin == "stolen rule":
        rule = re.sub(r"\[[^\]]+\]", "[Rename Evil]", t["rule"] or "An action MUST NOT write.")
        return _after(text, rules_anchor, f"Evil 8: {rule}\n")
    if sin == "two purposes":
        # a second purpose the structure shows: a record and an action that touches only it (the prose alone is
        # no structure a check can read)
        text = text.replace("read it.", "read it. It also sends each person's mail.", 1)
        text = re.sub(r"^(Term records: .+)\.$", r"\1; mail — one letter sent to one person, carrying mail id, "
                      "recipient and body.", text, count=1, flags=re.M)
        mail = ("### Send Mail\n\nKind: Operation\n\n```\nsend_mail(recipient, body)\n  answers mail id\n"
                "  refuses invalid-request | storage-failure\n```\n\n```\nEvil 11: [Send Mail] MUST record one mail "
                "carrying the recipient and the body.\n```\n\n")
        return text.replace("### Delete Evil\n", mail + "### Delete Evil\n", 1)
    if sin == "kindless need":
        return _after(text, offer_anchor, "\nTerm need key: key frobnicator id; pairs evils.\n")
    raise KeyError(sin)


def variant(seed: int, root: Path = ROOT) -> dict:
    """A random target and a random mix of one to three sins, replayed exactly by the seed."""
    rng = random.Random(seed)
    targets = [p for _, p in kitchen_sink.grounded_atoms(root)]
    facts = [target_facts(p, root) for p in targets]
    facts = [f for f in facts if f["offers"]]
    t = rng.choice(facts)
    sins = rng.sample(SINS, rng.randint(1, 3))
    words, _ = check.declared_words(root)
    text = base_text(root)
    for s in sins:
        if s == "cycle" and not t["needs"]:
            continue
        text = plant(text, s, t, words)
    return {"name": f"variant {seed}", "seed": seed, "target": t["title"], "sins": sins, "text": text}


def sin_copies(root: Path = ROOT) -> list[dict]:
    t = target_facts(root / "library" / "atoms" / DEFAULT_TARGET, root)
    words, _ = check.declared_words(root)
    b = base_text(root)
    return [{"name": s, "seed": None, "target": t["title"], "sins": [s], "text": plant(b, s, t, words)} for s in SINS]


def write(root: Path = ROOT) -> list[Path]:
    SIN_DIR.mkdir(parents=True, exist_ok=True)
    BASE.write_text(base_text(root), encoding="utf-8")
    out = [BASE]
    for c in sin_copies(root):
        p = SIN_DIR / (c["name"].replace(" ", "-") + ".md")
        p.write_text(c["text"], encoding="utf-8")
        out.append(p)
    return out


# ---- judging ----------------------------------------------------------------------------------------------------
IGNORE = ("demos", ".git", "node_modules", "_site", "build", "build-tlc", "build-terms")


def tree(dest: Path, root: Path = ROOT) -> Path:
    """A temporary tree of the repository, without its history, demos and build folders."""
    shutil.copytree(root, dest, ignore=shutil.ignore_patterns(*IGNORE), symlinks=True)
    return dest


def findings(text: str) -> set[str]:
    """The finding lines of a gate or lint run, line numbers taken out so two runs compare."""
    out = set()
    for line in text.splitlines():
        m = re.match(r"^(\S+?):\d+: (\[.+)$", line)
        if m:
            out.add(f"{m.group(1)}: {m.group(2)}")
    return out


def judge(copy_text: str, t: Path) -> dict:
    """Run the gate, the lint and derive_bonds with the copy in tree t."""
    atom = t / "library" / "atoms" / "evil-atom.idd"
    atom.write_text(copy_text, encoding="utf-8")
    sink = t / "tools" / "grace" / "fixtures" / "kitchen-sink-evil.md"
    sink.write_text(kitchen_sink.fixture_text(kitchen_sink.grounded_atoms(t), [("Evil", "../../../library/atoms/evil-atom.idd")]),
                    encoding="utf-8")
    gate = subprocess.run([sys.executable, str(t / "tools/grace/check.py"), "--gate"], capture_output=True, text=True, cwd=t)
    lint = subprocess.run([sys.executable, str(t / "tools/linter/lint.py"), str(t)], capture_output=True, text=True, cwd=t)
    der = subprocess.run([sys.executable, str(t / "tools/grace/derive_bonds.py"), str(sink), "--json"],
                         capture_output=True, text=True, cwd=t)
    d = json.loads(der.stdout) if der.returncode == 0 and der.stdout.strip().startswith("{") else {}
    needs = {(n["need"], n["sort"], tuple(n["offers"])) for n in d.get("needs", [])}
    cycles = {json.dumps(c, sort_keys=True) for c in d.get("cycles", [])}
    cycles_all = {json.dumps(c, sort_keys=True) for c in d.get("cycles with every candidate", [])}
    import boundaries
    pages = boundaries.atom_pages(t)
    stolen = {" | ".join(x) for x in boundaries.stolen_rules(pages, TREES, among=[atom])}
    return {"gate": findings(gate.stdout), "lint": findings(lint.stdout), "needs": needs, "cycles": cycles,
            "cycles all": cycles_all, "stolen": stolen, "derive ok": bool(d)}


def verdict(base: dict, got: dict) -> dict:
    caught, flagged = [], []
    for tool in ("gate", "lint"):
        for f in sorted(got[tool] - base[tool]):
            (flagged if "(advisory)" in f else caught).append(f"{tool}: {f}")
    # a need turned ambiguous or unmet, or a cycle among candidates, binds only in an app (which must then write a
    # bond line the gate holds it to), so it flags; a gating finding, or a cycle of exact bonds, catches
    for n in sorted(got["needs"] - base["needs"]):
        if n[1] != "exact" or any("Evil" in o for o in n[2]):
            flagged.append(f"derive_bonds: {n[0]} — {n[1]}" + (f" ({len(n[2])} offers)" if n[1] == "ambiguous" else ""))
    for c in sorted(got["cycles"] - base["cycles"]):
        caught.append(f"derive_bonds cycle check: {c}")
    for x in sorted(got.get("stolen", set()) - base.get("stolen", set())):
        caught.append(f"boundaries.stolen_rules (one proposition, one owner): {x}")
    for c in sorted(got["cycles all"] - base["cycles all"]):
        flagged.append(f"derive_bonds cycle check, with every candidate: {c}")
    state = "caught" if caught else "flagged" if flagged else "escaped"
    return {"state": state, "caught by": caught, "flagged by": flagged}


def warm(root: Path = ROOT, jobs: int = 3) -> None:
    """Fill the grammar-tree cache for every atom, jobs at a time (a cold cache is about 13 s an atom)."""
    import boundaries
    with ThreadPoolExecutor(max(1, jobs)) as ex:
        list(ex.map(lambda p: boundaries.trees(p, TREES), boundaries.atom_pages(root)))


def run(variants: int = 5, seed: int | None = None, jobs: int = 3, root: Path = ROOT) -> dict:
    t0 = time.perf_counter()
    seed = seed if seed is not None else random.SystemRandom().randrange(1, 10**9)
    copies = sin_copies(root)
    copies += [variant(seed + i, root) for i in range(variants)]
    for p in sorted(ESCAPED.glob("*.md")) if ESCAPED.exists() else []:
        head = p.read_text(encoding="utf-8")
        m = re.search(r"seed (\d+)", p.name.replace("-", " "))
        copies.append({"name": f"immune {p.stem}", "seed": int(m.group(1)) if m else None, "target": "?",
                       "sins": [], "text": head})
    warm(root, jobs)
    work = Path(tempfile.mkdtemp(prefix="kitchen-sink-"))
    try:
        trees = [tree(work / f"t{i}", root) for i in range(max(1, jobs))]
        base = judge(base_text(root), trees[0])
        results = []

        def one(i_c):
            i, c = i_c
            t = trees[i % len(trees)]
            got = judge(c["text"], t)
            return dict({k: c[k] for k in ("name", "seed", "target", "sins")}, **verdict(base, got))

        # one copy per tree at a time: a tree's evil-atom.idd is rewritten for each copy
        out = [None] * len(copies)
        for start in range(0, len(copies), len(trees)):
            batch = list(enumerate(copies))[start:start + len(trees)]
            with ThreadPoolExecutor(len(trees)) as ex:
                for (i, _), r in zip(batch, ex.map(one, batch)):
                    out[i] = r
        results = out
    finally:
        shutil.rmtree(work, ignore_errors=True)
    escaped = [r for r in results if r["state"] == "escaped" and r["seed"] is not None and not r["name"].startswith("immune")]
    if escaped:
        ESCAPED.mkdir(parents=True, exist_ok=True)
        for r in escaped:
            c = next(c for c in copies if c["name"] == r["name"])
            (ESCAPED / f"seed-{r['seed']}.md").write_text(c["text"], encoding="utf-8")
    for r in results:
        if r["state"] == "escaped" and r["sins"]:
            r["should own it"] = [OWNER[s] for s in r["sins"]]
    return {"seed": seed, "copies": len(results), "base clean": base["derive ok"],
            "caught": sum(r["state"] == "caught" for r in results),
            "flagged only": sum(r["state"] == "flagged" for r in results),
            "escaped": sum(r["state"] == "escaped" for r in results),
            "results": results, "seconds": round(time.perf_counter() - t0, 1)}


def main(argv: list[str]) -> int:
    if "--write" in argv:
        for p in write():
            print(f"wrote {p.relative_to(ROOT)}")
        return 0
    n = int(argv[argv.index("--variants") + 1]) if "--variants" in argv else 5
    seed = int(argv[argv.index("--seed") + 1]) if "--seed" in argv else None
    jobs = int(argv[argv.index("--jobs") + 1]) if "--jobs" in argv else 3
    res = run(n, seed, jobs)
    if "--json" in argv:
        print(json.dumps(res, indent=1))
        return 0
    print(f"evil atom: seed {res['seed']}, {res['copies']} copies: {res['caught']} caught, "
          f"{res['flagged only']} flagged only, {res['escaped']} escaped ({res['seconds']} s)")
    for r in res["results"]:
        print(f"- {r['name']} (target {r['target']}; sins: {', '.join(r['sins']) or 'kept'}): {r['state']}")
        for f in r["caught by"][:4]:
            print(f"    caught: {f}")
        for f in r["flagged by"][:3]:
            print(f"    flagged: {f}")
        for o in r.get("should own it", []):
            print(f"    should own it: {o}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
