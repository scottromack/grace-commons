#!/usr/bin/env python3
"""tools/grace/boundaries.py — an atom stays inside its own boundary: the gate's checks the evil atom found missing.

Unit `gate: close the evil atom's four holes` (from the kitchen sink, rounds/side/kitchen-sink/report.md). Each
check is proven by the evil atom's copies
(tools/grace/fixtures/evil-atom/), which are its fixtures, and was measured over the library before it gated.

Gating, over every atom page in library/atoms (check.py runs them on a whole-library gate):
  B-sideways-read       a rule outside the families that name other atoms by design (Non-goal, Composition note,
                        External check) names another atom by its title, except to cite that atom's rule by label
                        (`Lease Capability requirement 7`): an atom reaches another only through its declared needs.
  B-shared-word-redefined  a `Term <word>:` line for a word or declaration type Shared Vocabulary owns, on an atom
                        that does not mint it (its key offer): the atom cites the word (`Term cited: ...: Shared
                        vocabulary.`) and does not define it anew. The vocabulary's categories are its structure.
  B-two-purposes        the atom's records (its `Term records:` line, each record before its dash) and its actions
                        (its signatures) drawn as a graph, an edge where a rule or a signature names an action with a
                        record or one of its fields: two parts that each hold a record are two purposes. An action that
                        touches no record is a computation, not a part.
  B-offer-not-minted    a key offer of an id the atom does not mint: no rule identifies its records by the id, and
                        none allocates, mints or injects it (Bonds Key 15, the minting atom's seam).
  B-candidate-cycle     a cycle among candidate bonds over the library (every offer each need meets), reported on the
                        atom whose need closes it (Bonds Direction 1).

A finding on a real atom found when the check landed is listed in KNOWN with the cure unit it waits for (a delta
round on an unchanged page reads nothing, so the unit's commit queues it), and prints as an advisory (`queued`) until
the cure lands; a listed finding that no longer fires prints
`B-known-stale`, so the list is pruned. A new atom, or a new finding, gates.

Not gating, run by the kitchen sink (it needs every atom's grammar trees, minutes of work, cached by page hash):
  stolen_rules()        one proposition, two owners: two atoms whose rules have the same grammar tree once each
                        bracketed action is renamed to one common word.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

NAMES_OTHERS = ("Non-goal", "Composition note", "External check")
CITATION = re.compile(r" [A-Z]?[a-z]+(?: [a-z]+)? \d")       # `Lease Capability requirement 7`, `Escalation Check 3.5`
MINT = r"(?:allocate|allocates|allocated|mint|mints|minted|inject|injects|injected)"

# Found when the checks landed (2026-12-09), each waiting for the cure unit named (its commit queues the atom's
# delta round); prints as advisory until then.
KNOWN = {
}


def _strip(t: str) -> str:
    """A rule's text without its bracketed action names and its parenthesised citations."""
    return re.sub(r"\([^()]*\)", "", re.sub(r"\[[^\]]*\]", "", t))


def _word(w: str, low: str):
    return re.search(r"(?<![\w-])" + re.escape(w.lower()) + r"(?:s|es)?(?![\w-])", low)


def atom_pages(root: Path) -> list[Path]:
    return sorted(p for p in [*(root / "library" / "atoms").glob("*.idd"), *(root / "library" / "atoms").glob("*.md")]
                  if not p.name.startswith("_") and p.name != "index.md")  # index.md is the folder's page


def field_entries_of(text: str, record: str) -> list[str]:
    """The fields of a record the page says in its Field entries (a declaration is said once: unit `spec-first: a declaration is said once,
    first on List, Credential and Task`): the headings, lower-cased, of the entries of Kind: Field whose `Field of:` is the heading of the
    entry of Kind: Type whose Projection is the record's name, in the order they stand."""
    entries = re.findall(r"^#### (.+)\n\n((?:[A-Za-z][A-Za-z ]*:[ \t]*.+\n?)+)", text, re.M)
    kinds = [(h.strip(), dict((k.strip(), v.strip()) for k, v in re.findall(r"^([A-Za-z][A-Za-z ]*):[ \t]*(.+)$", body, re.M))) for h, body in entries]
    want = record.replace(" ", "_")
    heads = [h for h, k in kinds if k.get("Kind") == "Type" and k.get("Projection") == want]
    return [h.lower() for h, k in kinds if k.get("Kind") == "Field" and heads and k.get("Field of") == heads[0]]


def records_of(text: str) -> dict[str, list[str]]:
    """The atom's records from its `Term records:` line: each record before its dash, with the fields it carries (the carrying clause's, or,
    for a record said by its name and gloss alone, the page's Field entries)."""
    m = re.search(r"^Term records: (.+)$", text, re.M)
    out: dict[str, list[str]] = {}
    if not m:
        return out
    for part in re.split(r";|\. (?=[a-z`\[])", m.group(1)):
        if " — " not in part:
            continue
        name, rest = part.split(" — ", 1)
        c = re.search(r"carrying (.+)$", rest)
        fields = [w.strip(" .") for w in re.split(r",| and ", c.group(1)) if w.strip(" .")] if c else field_entries_of(text, name.strip().strip("`"))
        out[name.strip().strip("`")] = [f for f in fields if len(f) > 2]
    return out


def graph(doc: dict, text: str) -> tuple[dict[str, list[str]], list[str], list[tuple[str, str, str]]]:
    """The page's record-and-action graph: its records (`Term records:`), its actions (its signatures) and its edges,
    each (node, node, what joins them: a rule's label or `signature`); a record's node is `R:<record>`."""
    recs = records_of(text)
    acts = [s["action"] for s in doc["signatures"]]
    edges: list[tuple[str, str, str]] = []
    if not acts or not recs:
        return recs, acts, edges
    names = {a: a.replace("_", " ").lower() for a in acts}

    def touches(low):
        return ["R:" + r for r, fs in recs.items() if _word(r, low) or any(_word(f, low) for f in fs)]

    for r in doc["rules"]:
        low = r["text"].lower()
        nodes = [a for a in acts if "[" + names[a] + "]" in low] + touches(low)
        for x in nodes[1:]:
            edges.append((nodes[0], x, r["label"]))
    for s in doc["signatures"]:
        # the signature's values, not its JSON keys (a key `name` is no field)
        said = " ".join([s["action"], *[i.get("name") or "" for i in s.get("inputs") or []], *(s.get("answers") or [])])
        for x in touches(said.lower().replace("_", " ")):
            edges.append((s["action"], x, "signature"))
    return recs, acts, edges


def parts(doc: dict, text: str) -> list[list[str]]:
    """The parts of the page's record-and-action graph that each hold a record."""
    recs, acts, edges = graph(doc, text)
    if not acts or not recs:
        return []
    par: dict[str, str] = {}

    def find(x):
        par.setdefault(x, x)
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for a in acts:
        find(a)
    for r in recs:
        find("R:" + r)
    for a, b, _ in edges:
        par[find(b)] = find(a)
    comps = defaultdict(list)
    for x in list(par):
        comps[find(x)].append(x)
    return [sorted(c) for c in comps.values() if any(y.startswith("R:") for y in c)]


def page_parts(page: Path) -> dict:
    """`boundaries.py --parts <page>`: the parts of one page, an atom or a composition (a composition's records are its
    own, its `Term records:` line's, not its constituents'), with the graph's edges and a Mermaid drawing. A
    measurement, never a gate (unit `measure: two purposes on Preference-Aware Notification Fan-out`)."""
    import ir
    root = HERE.parent.parent
    doc = ir.parse(page, root)
    text = page.read_text(encoding="utf-8")
    recs, acts, edges = graph(doc, text)
    ps = parts(doc, text)
    joined = {}
    for a, b, lab in edges:
        joined.setdefault(tuple(sorted((a, b))), []).append(lab)
    lines = ["flowchart LR"]
    ids = {n: f"n{i}" for i, n in enumerate([*acts, *("R:" + r for r in recs)])}
    for n, i in ids.items():
        lines.append(f'  {i}["{n[2:]}"]' if n.startswith("R:") else f'  {i}(["{n}"])')
    for (a, b), labs in sorted(joined.items()):
        if a == b:
            continue
        lines.append(f'  {ids[a]} --- {ids[b]}')
    return {"page": str(page), "records": recs, "actions": acts,
            "parts": [{"records": [x[2:] for x in p if x.startswith("R:")], "actions": [x for x in p if not x.startswith("R:")]}
                      for p in ps],
            "loose actions": [a for a in acts if not any(a in p for p in ps)],
            "edges": [{"between": list(k), "by": sorted(set(v))} for k, v in sorted(joined.items()) if k[0] != k[1]],
            "mermaid": "\n".join(lines)}


def mints(text: str, word: str) -> bool:
    w = re.escape(word)
    return bool(re.search(r"identif(?:y|ies) [^.\n]*\bby (?:the|its|their) [^.\n]*\b" + w + r"\b", text)
                or re.search(MINT + r"[^.\n]{0,40}\b" + w + r"\b", text)
                or re.search(r"\b" + w + r"\b[^.\n]{0,60}" + MINT, text))


def raw_findings(root: Path) -> list[tuple[Path, int, str, str, str]]:
    """(path, line, code, key, message) for every boundary finding, KNOWN ones included."""
    import check
    import derive_bonds
    import ir
    pages = atom_pages(root)
    docs = {p: ir.parse(p, root) for p in pages}
    titles = {p: docs[p]["title"] for p in pages}
    words, types = check.declared_words(root)
    cats = set(check.vocabulary_categories())
    kinds = check.bond_kinds(root)
    lines = {p: check.bond_lines(p, kinds) for p in pages}
    out = []
    for p in pages:
        d, text = docs[p], p.read_text(encoding="utf-8")
        # sideways read
        for r in d["rules"]:
            if r["label"].startswith(NAMES_OTHERS):
                continue
            s = _strip(r["text"])
            for q in pages:
                t = titles[q]
                if q == p or t == d["title"]:
                    continue
                for m in re.finditer(r"(?<![\w-])" + re.escape(t) + r"(?![\w-])", s):
                    if CITATION.match(s[m.end():m.end() + 40]):
                        continue
                    out.append((p, r["line"], "B-sideways-read", t,
                                f"{r['label']} names {t}, another atom: an atom reaches another only through its "
                                "declared needs (Bonds Direction 1)"))
                    break
        # a shared word defined anew
        offered = {b["fields"].get("key") for b in lines[p] if b["side"] == "offer"}
        for m in re.finditer(r"^Term ([^:\n]+):", text, re.M):
            w = m.group(1).strip()
            if (w in words or w in types) and w not in cats and w not in offered:
                out.append((p, text.count("\n", 0, m.start()) + 1, "B-shared-word-redefined", w,
                            f"`Term {w}` defines a word Shared Vocabulary owns: cite it (`Term cited: {w}: Shared "
                            "vocabulary.`) and do not define it anew"))
        # two purposes
        ps = parts(d, text)
        if len(ps) > 1:
            shown = "; ".join(", ".join(x.removeprefix("R:") for x in c) for c in ps)
            out.append((p, 1, "B-two-purposes", str(len(ps)),
                        f"its records and actions fall into {len(ps)} parts with nothing between them ({shown}): "
                        "two purposes"))
        # an offer of an id the atom does not mint
        for b in lines[p]:
            w = b["fields"].get("key")
            if b["side"] == "offer" and b["kind"] == "key" and isinstance(w, str) and not mints(text, w):
                out.append((p, b.get("line", 1) if isinstance(b.get("line"), int) else 1, "B-offer-not-minted", w,
                            f"the key offer of {w} names an id the atom does not mint (Bonds Key 15)"))
    # cycles among candidate bonds, over the library
    named = [(titles[p], p) for p in pages]
    flat = [dict(b, instance=n) for n, p in named for b in lines[p] if b["kind"] in kinds]
    offers = [b for b in flat if b["side"] == "offer"]
    edges = []
    for need in (b for b in flat if b["side"] == "need"):
        for o in offers:
            if check.bond_meets(need, o, words, types):
                edges.append((o["instance"], need["instance"], derive_bonds.describe(need, need["instance"])))
    by_title = {t: p for t, p in named}
    for c in derive_bonds.cycle_check([t for t, _ in named], edges):
        closer = (c.get("closed by") or {}).get("atom")
        p = by_title.get(closer)
        if p:
            out.append((p, 1, "B-candidate-cycle", " -> ".join(c.get("cycle", [])),
                        f"its need closes a cycle among candidate bonds: {' -> '.join(c.get('cycle', []))} "
                        "(Bonds Direction 1)"))
    return out


def findings(root: Path):
    """check.Finding for each boundary finding; a KNOWN one as an advisory, a stale KNOWN entry as B-known-stale."""
    import check
    out, seen = [], set()
    for p, line, code, key, msg in raw_findings(root):
        k = (code, p.name, key)
        if k in KNOWN:
            seen.add(k)
            out.append(check.Finding(p, line, "B-known-queued", f"[{code}] {msg} — queued: {KNOWN[k]}"))
        else:
            out.append(check.Finding(p, line, code, msg))
    for k, why in KNOWN.items():
        if k not in seen and (root / "library" / "atoms" / k[1]).exists():
            out.append(check.Finding(root / "library" / "atoms" / k[1], 1, "B-known-stale",
                                     f"{k[0]} on `{k[2]}` no longer fires ({why}): take it out of boundaries.KNOWN"))
    return out


# ---- one proposition, two owners (not gating) -------------------------------------------------------------------
def trees(page: Path, cache: Path) -> dict[str, str]:
    """label -> grammar tree of the page's rules, from grammar.py pretest, cached by the page's hash."""
    import hashlib
    h = hashlib.sha256(page.read_bytes()).hexdigest()[:16]
    cache.mkdir(parents=True, exist_ok=True)
    f = cache / f"{page.stem}-{h}.json"
    if not f.exists() or f.stat().st_size == 0:
        # the grammar of the page's own tree: grammar.py takes its root from where it stands (an evil copy is judged
        # in a temporary tree of the repository)
        root = next((q for q in page.resolve().parents if (q / "tools" / "grammar" / "grammar.py").exists()), HERE.parent.parent)
        # grammar.py joins its argument onto its root, so the page goes relative to that root (resolved: /var is
        # /private/var on the Mac)
        rel = str(page.resolve().relative_to(root.resolve()))
        done = subprocess.run([sys.executable, str(root / "tools" / "grammar" / "grammar.py"), "pretest", rel, "--no-locks"],
                              capture_output=True, text=True, cwd=root)
        f.write_text(done.stdout, encoding="utf-8")
    try:
        doc = json.loads(f.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    return {r["label"]: r["tree"] for r in doc.get("rows", []) if r.get("tree")}


ACTION_WORD = re.compile(r"w__5b_[A-Za-z0-9_]+?_5d_")


def common(tree: str) -> str:
    """The tree with each bracketed action renamed to one word."""
    return ACTION_WORD.sub("w_ACTION", tree)


def stolen_rules(pages: list[Path], cache: Path, among: list[Path] | None = None) -> list[tuple[str, str, str, str]]:
    """(atom, label, owner, owner's label) for each rule that states, in the same common tree, a proposition about an
    id another atom alone mints (its key offer): the id's minter owns it. Boilerplate every atom states (a
    deployment requirement, a citation) names no owned id and is not reported. With among, only rules of those pages.
    Measured over the library 2026-12-09: 5,050 pairs share a tree, none of them about an id another atom mints."""
    import check
    root = HERE.parent.parent
    kinds = check.bond_kinds(root)
    minters = defaultdict(set)
    for p in pages:
        for b in check.bond_lines(p, kinds):
            if b["side"] == "offer" and b["kind"] == "key" and isinstance(b["fields"].get("key"), str):
                minters[b["fields"]["key"]].add(p)
    owned = {w: next(iter(ps)) for w, ps in minters.items() if len(ps) == 1}
    seen: dict[str, list[tuple[Path, str]]] = defaultdict(list)
    for p in pages:
        for label, t in trees(p, cache).items():
            seen[common(t)].append((p, label))
    out = []
    for t, stated in seen.items():
        if len({p for p, _ in stated}) < 2:
            continue
        seq = " " + " ".join(re.findall(r"w_[A-Za-z0-9_]+", t)) + " "
        for w, o in owned.items():
            if " " + " ".join("w_" + x for x in w.split()) + " " not in seq:
                continue
            mine = [l for p, l in stated if p == o]
            if not mine:
                continue
            for p, l in stated:
                if p != o and (among is None or p in among):
                    out.append((p.stem, l, o.stem, mine[0]))
    return sorted(set(out))

if __name__ == "__main__":
    root = HERE.parent.parent
    if "--parts" in sys.argv:
        out = page_parts(Path(sys.argv[sys.argv.index("--parts") + 1]).resolve())
        print(json.dumps(out, indent=1, ensure_ascii=False))
    elif "--stolen" in sys.argv:
        for row in stolen_rules(atom_pages(root), root / "build" / "grammar-trees"):
            print(" | ".join(row))
    else:
        for f in findings(root):
            print(f"{f.path.name}:{f.line}: [{f.code}] {f.message}")
