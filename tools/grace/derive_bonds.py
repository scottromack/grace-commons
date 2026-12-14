#!/usr/bin/env python3
"""tools/grace/derive_bonds.py — an app's or a composition's bonds, derived from its atoms alone.

Unit `proof: Shared Todo's bonds derived from its atoms alone` (Scott, 2026-12-07 10:05 PM Central, on "small
pieces self joined": "It has to work though. otherwise we just have a nice spec lang."). The test of the claim
that atoms join themselves: read only the atoms a page names, their need and offer lines and the shared
vocabulary, pair each need with the offers it meets, and print the bonds found.

What it reads, and nothing else, to derive: the page's list of atoms (its `## Atoms` or `## Composes` section:
each bullet's link to an atom; a composition named there is read for its own list, so its atoms count), each
atom's `Term need <kind>:` and `Term offer <kind>:` lines, the bond kinds' fields on bonds.md and the words of
shared-vocabulary.md. A need meets an offer by bonds.md Bond 1 to Bond 3, as the gate reads them
(check.bond_lines, check.bond_meets): no second parser. It reads nothing from the page's bond lines, neither its
`Bond instance` lines nor its own need lines.

Each need is sorted: exact (it meets one offer: Bonds Bond 8), ambiguous (it meets more than one: what would
decide it is printed, the declared words that, in place of the need's declaration type, meet one offer alone),
or unmet (it meets none; a follow-up or an outcome need that meets none is allowed, Bonds Follow-up 6 and
Outcome 3). The derived bonds are drawn as a graph from offer to need, and its cycles are named (Bonds
Direction 1, Scott 2026-12-07 11:17 PM Central: "one beautiful flat wide tree of root level atoms in a one way
data flow"), once for the exact bonds and once with every offer an ambiguous need meets.

`--compare`, after the derivation and apart from it, reads the page's bond lines: its `Bond instance` lines and,
where the page has one, its connector page's Edges table (connections.md beside it, which lists the bonds that
wire themselves). Each is sorted: derived exactly, derived with ambiguity, missed (the page has it, no derivation
gives it) or extra (derived, the page lacks it).

Usage:
  python3 tools/grace/derive_bonds.py <page>              # the derived bonds and the cycle check
  python3 tools/grace/derive_bonds.py <page> --compare    # and each of the page's bonds sorted
  python3 tools/grace/derive_bonds.py <page> --json       # the same, as JSON
Exit 0; 2 where the page names no atom list.
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check  # noqa: E402

LIST_SECTION = re.compile(r"^## (Atoms|Composes)[ \t]*\n(.*?)(?=^## |\Z)", re.S | re.M)
BULLET_LINK = re.compile(r"^\s*[-*]\s+\**\[([^\]]+)\]\(([^)#\s]+)(?:#[^)]*)?\)")


def find_root(page: Path) -> Path:
    """The repository root: the nearest parent holding library/bonds.md."""
    for p in [page.resolve().parent, *page.resolve().parents]:
        if (p / "library" / "bonds.md").exists():
            return p
    raise SystemExit(f"{page}: no library/bonds.md above the page")


def atom_list(page: Path, seen: set | None = None) -> list[tuple[str, Path]] | None:
    """The atoms a page names in its `## Atoms` or `## Composes` section, as (name, path), in the page's order.
    A composition named there is read for its own list, each page once. An atom the page lists twice is kept twice,
    once for each atom instance, its name the link text, the instance name (bonds.md Term atom instance, Term instance
    name; unit `app: lists keep the person's order, a new list at the bottom`, Scott 2026-12-08 3:48 PM Central, shape
    A: the to-do apps list Ordering twice, as task Ordering and list Ordering). None where the page has no such
    section."""
    seen = set() if seen is None else seen
    seen.add(page.resolve())
    m = LIST_SECTION.search(page.read_text(encoding="utf-8"))
    if not m:
        return None
    out: list[tuple[str, Path]] = []
    for line in m.group(2).splitlines():
        b = BULLET_LINK.match(line)
        if not b:
            continue
        name, href = b.group(1).strip("*").strip(), b.group(2)
        target = (page.parent / href).resolve()
        if not target.exists():
            continue
        if target.parent.name == "atoms":
            if (name, target) not in out:
                out.append((name, target))
            continue
        if target in seen:
            continue
        elif target.parent.name == "compositions":
            inner = atom_list(target, seen)
            out += inner or []
    return out


def word(b: dict) -> str:
    """The declared word that names a line: a key need's key, a journal's records, a permission's subject, a
    follow-up's runs or after action, an outcome's case (catalog.py's word, with the outcome's case added)."""
    for f in {"follow-up": ("runs", "after"), "outcome": ("case",)}.get(b["kind"], ("key", "records", "subject")):
        v = b["fields"].get(f)
        if v:
            return v if isinstance(v, str) else ", ".join(sorted(v))
    return ""


def pairs(b: dict) -> str:
    v = b["fields"].get("pairs")
    return ", ".join(sorted(v)) if v else ""


def deciders(need: dict, offers: list[dict], words: dict[str, str], types: set[str]) -> list[dict]:
    """What would decide an ambiguous need: for each typed field the need fills with a declaration type, each word
    an offer it meets names there that, in the type's place, would meet one offer alone."""
    out = []
    for f in check.BOND_TYPED:
        value = need["fields"].get(f)
        if value not in types:
            continue
        for w in sorted({o["fields"].get(f) for o in offers if isinstance(o["fields"].get(f), str)}):
            trial = dict(need, fields=dict(need["fields"], **{f: w}))
            met = [o for o in offers if check.bond_meets(trial, o, words, types)]
            if len(met) == 1:
                out.append({"field": f, "from": value, "word": w, "offer": met[0]})
    return out


def sccs(nodes: list[str], edges: dict[str, set[str]]) -> list[list[str]]:
    """Tarjan's strongly connected components; only those holding a cycle (two or more nodes, or a loop)."""
    index: dict[str, int] = {}
    low: dict[str, int] = {}
    stack: list[str] = []
    on: set[str] = set()
    out: list[list[str]] = []

    def visit(v: str) -> None:
        index[v] = low[v] = len(index)
        stack.append(v)
        on.add(v)
        for w in sorted(edges.get(v, ())):
            if w not in index:
                visit(w)
                low[v] = min(low[v], low[w])
            elif w in on:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            comp = []
            while True:
                w = stack.pop()
                on.discard(w)
                comp.append(w)
                if w == v:
                    break
            if len(comp) > 1 or v in edges.get(v, ()):
                out.append(sorted(comp))

    for n in sorted(nodes):
        if n not in index:
            visit(n)
    return out


def one_cycle(comp: list[str], edges: dict[str, set[str]]) -> list[str]:
    """One cycle inside a strongly connected component, as nodes from start back to start."""
    start, inside = comp[0], set(comp)
    trail, seen = [start], {start}

    def walk(v: str) -> list[str] | None:
        for w in sorted(edges.get(v, ()) & inside):
            if w == start:
                return trail + [start]
            if w not in seen:
                seen.add(w)
                trail.append(w)
                found = walk(w)
                if found:
                    return found
                trail.pop()
        return None

    return walk(start) or []


def cycle_check(nodes: list[str], bonds: list[tuple[str, str, str]]) -> list[dict]:
    """bonds as (offering atom, needing atom, label): each cycle of the graph from offer to need, with the bonds
    that run along it and the bond and atom that close it."""
    edges: dict[str, set[str]] = {}
    labels: dict[tuple[str, str], list[str]] = {}
    for o, n, label in bonds:
        edges.setdefault(o, set()).add(n)
        labels.setdefault((o, n), []).append(label)
    out = []
    for comp in sccs(nodes, edges):
        cyc = one_cycle(comp, edges)
        steps = [(a, b, labels[(a, b)]) for a, b in zip(cyc, cyc[1:])]
        out.append({"atoms": comp, "cycle": cyc, "bonds": steps,
                    "closed by": {"bond": steps[-1][2], "atom": cyc[-1]} if steps else None})
    return out


def derive(page: Path, root: Path | None = None) -> dict:
    """The derivation: the page's atoms, every need with the offers it meets and its sort, the graph's cycles."""
    t0 = time.perf_counter()
    root = root or find_root(page)
    atoms = atom_list(page)
    if atoms is None:
        return {"page": str(page), "atoms": None, "error": "the page has no `## Atoms` or `## Composes` section"}
    kinds = check.bond_kinds(root)
    words, types = check.declared_words(root)
    name_of = {}
    for n, p in atoms:
        name_of.setdefault(p, n)
    # each atom instance's lines its own: an atom the page lists twice brings its need and offer lines twice
    lines = [dict(b, instance=n) for n, p in atoms for b in check.bond_lines(p, kinds) if b["kind"] in kinds]
    offers = [b for b in lines if b["side"] == "offer"]
    needs = []
    for need in (b for b in lines if b["side"] == "need"):
        met = [o for o in offers if check.bond_meets(need, o, words, types)]
        if len(met) == 1:
            sort = "exact"
        elif met:
            sort = "ambiguous"
        elif need["kind"] in ("follow-up", "outcome"):
            sort = "unmet, allowed"
        else:
            sort = "unmet"
        needs.append({"atom": need["instance"], "line": need, "offers": met, "sort": sort,
                      "deciders": deciders(need, offers, words, types) if sort == "ambiguous" else []})
    served = {(o["instance"], o["line"]) for n in needs if n["sort"] == "exact" for o in n["offers"]}
    candidate = {(o["instance"], o["line"]) for n in needs if n["sort"] == "ambiguous" for o in n["offers"]}
    idle = [o for o in offers if (o["instance"], o["line"]) not in served | candidate]
    candidate_only = [o for o in offers if (o["instance"], o["line"]) in candidate - served]
    names = [n for n, _ in atoms]
    exact_edges = [(n["offers"][0]["instance"], n["atom"], describe(n["line"], n["atom"]))
                   for n in needs if n["sort"] == "exact"]
    every_edge = exact_edges + [(o["instance"], n["atom"], describe(n["line"], n["atom"]) + " (if served by "
                                 + describe(o, o["instance"]) + ")")
                                for n in needs if n["sort"] == "ambiguous" for o in n["offers"]]
    return {"page": str(page), "root": str(root), "atoms": atoms, "needs": needs, "idle offers": idle,
            "candidate-only offers": candidate_only, "name of": name_of, "cycles": cycle_check(names, exact_edges),
            "cycles with every candidate": cycle_check(names, every_edge),
            "seconds": time.perf_counter() - t0}


def possessive(name: str) -> str:
    """`Task's`, and `Permissions'` for a name that ends in s, as the pages write it."""
    return name + ("'" if name.endswith("s") else "'s")


def describe(b: dict, atom: str) -> str:
    """A line as a bond instance names it: `Favorite's key need of opaque that pairs favorites`,
    `Task's key offer of task id`."""
    w = word(b)
    out = f"{possessive(atom)} {b['kind']} {b['side']}"
    if w:
        out += f" of {w}"
    if b["side"] == "need" and pairs(b):
        out += f" that pairs {pairs(b)}"
    return out


def name_line(b: dict, lines: list, atom: str, kinds: dict) -> str | None:
    """A line as Term bond instance's steps name it among `lines`, the lines of one atom instance: `<atom>'s <kind>
    <side>`, then `that pairs <records>` where a need names pairs, and `of <words>` where the atom has more than one
    line of the kind and the pairs do not alone name this one (the values of the fields in which the lines of that
    kind differ, in the bond kind's field order, taken until they name the line alone, a blank one written
    `no <field>`). None where the atom's lines of the kind agree on every field, which Bond 16 and Bond 17 forbid."""
    same = [l for l in lines if l["kind"] == b["kind"] and l["side"] == b["side"]]

    def val(l: dict, f: str) -> str:
        v = l["fields"].get(f)
        if not v:
            return f"no {f}"
        return v if isinstance(v, str) else ", ".join(sorted(v))

    head = f"{possessive(atom)} {b['kind']} {b['side']}"
    mine = pairs(b) if b["side"] == "need" else ""
    tail = f" that pairs {mine}" if mine else ""
    if len(same) == 1:
        return head + tail
    others = [l for l in same if l is not b]
    if mine and all(pairs(o) != mine for o in others):
        return head + tail
    order = kinds[b["kind"]][b["side"]]
    differing = [f for f in order if len({val(l, f) for l in same}) > 1]
    for i in range(1, len(differing) + 1):
        taken = differing[:i]
        if not any(all(val(o, f) == val(b, f) for f in taken) for o in others):
            return head + " of " + "; ".join(val(b, f) for f in taken) + tail
    return None


# --- the comparison: reads the page's bond lines, after the derivation and apart from it ---

EDGE_ROW = re.compile(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$")


def page_bonds(page: Path) -> list[dict]:
    """The page's bonds: each `Bond instance` line, and each self-wired row of the Edges table of the connector
    page beside it (connections.md), glue and the rows that restate a bond instance left out."""
    out = []
    for i, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
        g = check.bond_instance(line)
        if g:
            label, n_atom, n_kind, prs, o_atom, o_kind, key = g
            out.append({"source": f"Bond instance {label}", "where": f"{page.name}:{i}", "need atom": n_atom,
                        "kind": n_kind, "pairs": prs, "need key": check.instance_need_key(line),
                        "offer atom": o_atom, "offer key": key, "word": None, "text": line.strip()})
    conn = page.parent / "connections.md"
    if conn.exists():
        in_edges = False
        for i, line in enumerate(conn.read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("## "):
                in_edges = line.strip() == "## Edges"
                continue
            m = EDGE_ROW.match(line) if in_edges else None
            if not m or m.group(1) in ("From",) or set(m.group(1)) <= set("-: "):
                continue
            frm, to, kind, w, drawn = m.groups()
            if kind == "glue" or drawn.startswith("bond instance"):
                continue
            out.append({"source": f"connections.md, {drawn}", "where": f"{conn.name}:{i}", "need atom": frm,
                        "kind": kind, "pairs": None, "need key": None, "offer atom": to, "offer key": None,
                        "word": w, "text": f"{frm} -> {to}, {kind} {w}"})
    return out


def compare(derived: dict, page: Path) -> dict:
    """Each of the page's bonds sorted against the derivation, and each derived bond the page lacks."""
    rows, used = [], set()
    name_of = derived["name of"]
    for pb in page_bonds(page):
        cands = [n for n in derived["needs"] if n["atom"] == pb["need atom"] and n["line"]["kind"] == pb["kind"]
                 and (pb["pairs"] is None or pb["pairs"] in n["line"]["fields"].get("pairs", set()))
                 and (pb["need key"] is None or n["line"]["fields"].get("key") == pb["need key"])
                 and (pb["word"] is None or word(n["line"]) == pb["word"])]
        note = ""
        if len(cands) > 1:
            note = (f"the line fits {len(cands)} needs of {pb['need atom']} "
                    + "; ".join(describe(n["line"], n["atom"]) for n in cands))

        def offered(o: dict) -> bool:
            return o["instance"] == pb["offer atom"] and (pb["offer key"] is None
                                                                or o["fields"].get("key") == pb["offer key"])

        hit = [n for n in cands if any(offered(o) for o in n["offers"])]
        if not hit:
            sort = "missed"
        elif len(cands) == 1 and hit[0]["sort"] == "exact":
            sort = "exact"
        else:
            sort = "ambiguous"
        for n in hit:
            used.add(id(n))
        if sort == "ambiguous" and len(hit) == 1:
            picked = [o for o in hit[0]["offers"] if offered(o)]
            note = "; ".join(x for x in (note, f"the page picks {describe(picked[0], pb['offer atom'])} of the "
                                         f"{len(hit[0]['offers'])} offers the need meets") if x)
        need = (hit or cands or [None])[0]
        rows.append({"page": pb, "sort": sort, "need": need, "note": note})
    extra = [n for n in derived["needs"] if id(n) not in used and n["sort"] in ("exact", "ambiguous")]
    return {"rows": rows, "extra": extra}


# --- printing ---

def mermaid(derived: dict) -> str:
    """The derived bonds as a Mermaid graph from offer to need: a solid arrow for each exact bond, labelled by its
    word, and for each ambiguous need a dotted arrow from a node that counts the offers it meets."""
    name_of = derived["name of"]
    node = {n: f"a{i}" for i, (n, _) in enumerate(derived["atoms"])}
    out = ["```mermaid", "flowchart LR"]
    out += [f'  {node[n]}["{n}"]' for n, _ in derived["atoms"]]
    for k, n in enumerate(derived["needs"]):
        label = f"{n['line']['kind']} {word(n['line'])}".strip()
        if n["sort"] == "exact":
            out.append(f'  {node[n["offers"][0]["instance"]]} -->|"{label}"| {node[n["atom"]]}')
        elif n["sort"] == "ambiguous":
            out.append(f'  q{k}(("? {len(n["offers"])} offers")) -.->|"{label}"| {node[n["atom"]]}')
    out.append("```")
    return "\n".join(out)


def report(derived: dict, compared: dict | None = None) -> str:
    out = [f"# Bonds derived from the atoms of {derived['page']}", ""]
    if derived["atoms"] is None:
        return "\n".join(out + [derived["error"]])
    name_of = derived["name of"]
    out.append(f"Atoms read ({len(derived['atoms'])}): " + ", ".join(n for n, _ in derived["atoms"]))
    counts: dict[str, int] = {}
    for n in derived["needs"]:
        counts[n["sort"]] = counts.get(n["sort"], 0) + 1
    out.append(f"Needs: {len(derived['needs'])}; " + "; ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    out += ["", "## Derived bonds", "", "| Need | Sort | Offer(s) it meets |", "|---|---|---|"]
    for n in derived["needs"]:
        met = ", ".join(describe(o, o["instance"]) for o in n["offers"]) or "none"
        out.append(f"| {describe(n['line'], n['atom'])} | {n['sort']} | {met} |")
    amb = [n for n in derived["needs"] if n["sort"] == "ambiguous"]
    if amb:
        out += ["", "## What would decide each ambiguous need", ""]
        for n in amb:
            by_field: dict[str, list[dict]] = {}
            for d in n["deciders"]:
                by_field.setdefault(d["field"], []).append(d)
            said = [f"{f}: a declared word in place of `{ds[0]['from']}` decides it, each of these meeting one offer "
                    "alone: " + ", ".join(f"`{d['word']}` ({d['offer']['instance']})" for d in ds)
                    for f, ds in by_field.items()]
            out.append(f"- {describe(n['line'], n['atom'])} meets {len(n['offers'])} offers. "
                       + ("; ".join(said) or "no single typed word decides it") + ".")
    if derived["idle offers"]:
        out += ["", "## Offers no need meets", ""]
        out += [f"- {describe(o, o['instance'])}" for o in derived["idle offers"]]
    if derived["candidate-only offers"]:
        out += ["", "## Offers met only as one candidate of an ambiguous need", ""]
        out += [f"- {describe(o, o['instance'])}" for o in derived["candidate-only offers"]]
    out += ["", "## One-way flow: the graph from offer to need", "", mermaid(derived), ""]
    for key, title in (("cycles", "the exact bonds"), ("cycles with every candidate",
                                                       "the exact bonds and every offer an ambiguous need meets")):
        cyc = derived[key]
        if not cyc:
            out.append(f"- Over {title}: no cycle.")
        for c in cyc:
            out.append(f"- Over {title}: a cycle through {', '.join(c['atoms'])}: " + " -> ".join(c["cycle"])
                       + f"; closed by {'; '.join(c['closed by']['bond'])}, into {c['closed by']['atom']}.")
    if compared is not None:
        rows = compared["rows"]
        exact = sum(1 for r in rows if r["sort"] == "exact")
        out += ["", "## The page's bonds, sorted", "",
                f"Derived exactly: {exact} of {len(rows)}.", "",
                "| Page bond | Where | Sort | Derived need | Note |", "|---|---|---|---|---|"]
        for r in rows:
            need = describe(r["need"]["line"], r["need"]["atom"]) if r["need"] else "none"
            out.append(f"| {r['page']['text']} | {r['page']['where']} | {r['sort']} | {need} | {r['note']} |")
        out += ["", "Extra (derived, the page lacks it): "
                + ("; ".join(f"{describe(n['line'], n['atom'])} ({n['sort']})" for n in compared["extra"]) or "none")
                + "."]
    out += ["", f"Derivation time: {derived['seconds'] * 1000:.1f} ms."]
    return "\n".join(out)


def as_json(derived: dict, compared: dict | None = None) -> dict:
    if derived["atoms"] is None:
        return {"page": derived["page"], "error": derived["error"]}
    name_of = derived["name of"]
    out = {"page": derived["page"], "atoms": [n for n, _ in derived["atoms"]],
           "needs": [{"need": describe(n["line"], n["atom"]), "sort": n["sort"],
                      "offers": [describe(o, o["instance"]) for o in n["offers"]],
                      "deciders": [{"field": d["field"], "word": d["word"],
                                    "offer": describe(d["offer"], d["offer"]["instance"])} for d in n["deciders"]]}
                     for n in derived["needs"]],
           "idle offers": [describe(o, o["instance"]) for o in derived["idle offers"]],
           "candidate-only offers": [describe(o, o["instance"]) for o in derived["candidate-only offers"]],
           "cycles": derived["cycles"], "cycles with every candidate": derived["cycles with every candidate"],
           "seconds": derived["seconds"]}
    if compared is not None:
        out["compared"] = {"rows": [{"page bond": r["page"]["text"], "where": r["page"]["where"], "sort": r["sort"],
                                     "need": describe(r["need"]["line"], r["need"]["atom"]) if r["need"] else None,
                                     "note": r["note"]} for r in compared["rows"]],
                           "extra": [describe(n["line"], n["atom"]) for n in compared["extra"]]}
    return out


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__.strip().split("Usage:")[1], file=sys.stderr)
        return 2
    page = Path(args[0])
    derived = derive(page)
    compared = compare(derived, page) if "--compare" in argv and derived["atoms"] is not None else None
    if "--json" in argv:
        print(json.dumps(as_json(derived, compared), indent=2))
    else:
        print(report(derived, compared))
    return 2 if derived["atoms"] is None else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
