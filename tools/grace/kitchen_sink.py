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
    the lint, derive_bonds and its cycle check.

Usage:
  python3 tools/grace/kitchen_sink.py --write            # write the fixture from the library
  python3 tools/grace/kitchen_sink.py [--json]           # the derivation, collisions and kindless ids
  python3 tools/grace/kitchen_sink.py --evil [--variants N] [--seed S] [--jobs J] [--json]   # and the evil atom
"""
from __future__ import annotations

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
FIXTURE = HERE / "fixtures" / "kitchen-sink.md"
TERM = re.compile(r"^Term ([^:\n]+): (.+)$", re.M)


def grounded_atoms(root: Path = ROOT) -> list[tuple[str, Path]]:
    """Every atom page of library/atoms whose Ledger reads `status: done`, as (title, path), by file name."""
    out = []
    for p in sorted([*(root / "library" / "atoms").glob("*.idd"), *(root / "library" / "atoms").glob("*.md")]):
        if p.name.endswith(".hist.md") or p.name.startswith("_"):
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
    cyc = [" -> ".join(c.get("cycle", [])) + (f" (closed by {c.get('closing')})" if c.get("closing") else "")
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


def main(argv: list[str]) -> int:
    if "--write" in argv:
        print(f"wrote {write_fixture().relative_to(ROOT)}")
        return 0
    if not FIXTURE.exists() or FIXTURE.read_text(encoding="utf-8") != fixture_text(grounded_atoms()):
        print("kitchen-sink.md is stale against the library: run with --write", file=sys.stderr)
        return 2
    atoms = grounded_atoms()
    t0 = time.perf_counter()
    res = {"derivation": derivation(), "collisions": collisions(atoms), "kindless ids": kindless_ids(atoms)}
    res["derivation"].pop("raw")
    if "--evil" in argv:
        import evil
        n = int(argv[argv.index("--variants") + 1]) if "--variants" in argv else 5
        seed = int(argv[argv.index("--seed") + 1]) if "--seed" in argv else None
        jobs = int(argv[argv.index("--jobs") + 1]) if "--jobs" in argv else 3
        res["evil"] = evil.run(variants=n, seed=seed, jobs=jobs)
    res["seconds"] = round(time.perf_counter() - t0, 1)
    print(json.dumps(res, indent=1, default=list))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
