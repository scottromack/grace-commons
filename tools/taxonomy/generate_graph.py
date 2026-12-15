#!/usr/bin/env python3
"""
tools/taxonomy/generate_graph.py — emit the generated composition-graph page and
the per-pattern card data.

Two artifacts, both DERIVED from the corpus (never hand-edited — regenerate):

  graph.md            The "Composition Graph" site page: reverse-leverage tables
                      (atom fan-in; substrate fan-in), the substrate spine as a
                      Mermaid diagram, and the full atom→composition graph
                      (collapsed by default). Executes the substrate-composing
                      overlay + reverse-leverage view (open-questions.md) and the
                      graph half of the pattern-cards initiative
                      (working-ideas/site-improvement-plan.md item 2).

  _data/patterns.json Per-pattern card data consumed by _includes/pattern-card.html
                      at Jekyll render time, so the canonical pattern files are
                      NEVER edited — the card is a view injected by layout, the
                      same discipline as diagrams-are-views-not-truth.

  _data/stats.json    The corpus's size and progress as numbers (patterns, atoms,
                      compositions, done of each kind, commits, and the states and Alloy commands
                      the harness has checked, from tools/harness/states.tsv), written with
                      patterns.json from the same cards, so a site page states a
                      count as {{ site.data.stats.patterns }} and cannot drift from
                      the library (unit `site: live numbers`, Scott 2026-11-06).
                      The done counts are `done`, `done_atoms` and
                      `done_compositions`, which Start Here prints (the keys said
                      `grounded` until unit `site: one done count`, 2026-11-23); a
                      card's `done` is true when its Status token is `done`.

Every field is read off the files (Status token, Invariant headers, the
pattern's .tla/.als models and their -buggy twins in its folder's models folder,
Composes edges) or off the usage-derived
index (overlays, fan-in) — nothing is asserted that is not derivable, so nothing
here can drift without the source having changed. Substrate (composition →
composition) edges are parsed here from each composition's Composes section; if a
second consumer appears, graduate that parse into reverse_index.py.

Usage:  python3 tools/taxonomy/generate_graph.py [repo-root]
        # writes <root>/graph.md, <root>/_data/patterns.json and <root>/_data/stats.json
"""
import sys, re, json, pathlib, subprocess
from collections import defaultdict

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "grace"))
import catalog  # noqa: E402  (tools/grace: the catalog and the bond graph)
import layout  # noqa: E402
from reverse_index import build_index, frontmatter_audience  # noqa: E402  (same directory)

# Mirrors tools/linter/lint.py's conventions so the two tools cannot disagree
# about what counts as an invariant header or a status token.
INVARIANT_HEADER = re.compile(r"^\s*-?\s*\*\*Invariant\s+(\d+)\s+[—-]", re.M)
INVARIANT_RULE = re.compile(r"^\s*Invariant\s+(\d+)(?:\.\d+)?[a-z]?:", re.M)


def invariant_count(text):
    """Bold bullet headings and `Invariant N.M` rule labels — lint.py's
    invariant_numbers, mirrored."""
    return len(set(INVARIANT_HEADER.findall(text)) | set(INVARIANT_RULE.findall(text)))
# a section heading is `## Name`, or the <h2> a section folded into a <details>
# carries at the start of its line (Cart's Decisions, 2026-10-28)
H2_FOLDED = re.compile(r"^\s*<h2\b[^>]*>\s*(.*?)\s*</h2>\s*$")
STATUS_SECTION = re.compile(r"^(?:## Status\s*\.?|[ \t]*<h2\b[^>]*>[ \t]*Status\.?[ \t]*</h2>)\s*$", re.M)
LEADING_TOKEN = re.compile(r"`([^`]+)`")


def frontmatter_title(text, fallback):
    if text.startswith("---"):
        end = text.find("\n---", 3)
        m = re.search(r"^\s*title:\s*(.+?)\s*$", text[3:end if end != -1 else len(text)], re.M)
        if m:
            return m.group(1).strip()
    return fallback


def status_token(text):
    m = STATUS_SECTION.search(text)
    if not m:
        return None
    for line in text[m.end():].splitlines():
        if line.strip():
            t = LEADING_TOKEN.search(line)
            return t.group(1) if t else None
    return None


def is_done(token):
    """The Status token is `done — YYYY-MM-DD` (pressure-testing.md, *What DONE means*)."""
    return bool(re.match(r"done\b", token or ""))


# A pattern's formal models sit in its folder's models folder (`atoms/models/`,
# `compositions/models/`; Scott, 2026-11-13, ruling 6).
MODEL_HOMES = ("models",)


def models_of(path):
    """The pattern's formal-model artifacts, by filesystem fact alone."""
    stem = path.stem
    homes = [path.parent / h for h in MODEL_HOMES]
    out = {"tla": any((h / f"{stem}.tla").exists() for h in homes),
           "als": any((h / f"{stem}.als").exists() for h in homes)}
    out["twins"] = sum(len(list(h.glob(f"{stem}-buggy*.tla"))) + len(list(h.glob(f"{stem}-buggy*.als")))
                       for h in homes)
    return out


def substrates_of(text, comp_slugs):
    """Composition → composition (substrate) edges: Composes-section CONSTITUENT
    list items linking a sibling composition — the same `- **[Name](path)** — role`
    shape reverse_index requires for atom edges. Prose mentions inside the section
    (named peers, deliberate non-compositions like Compensable Workflow's "Audit
    Trail is deliberately not composed") do not count as edges."""
    lines, grab, tree, out = text.splitlines(), False, False, []
    item = re.compile(r"^\s*-\s+\*{0,2}\[[^\]]+\]\(\./([a-z0-9-]+)\.(?:md|idd)\)\*{0,2}\s*[—-]")
    for line in lines:
        folded = H2_FOLDED.match(line)
        if folded:
            line = "## " + folded.group(1)
        if re.match(r"^## ", line) or (grab and tree and re.match(r"^### ", line)):
            if grab:
                break
            grab = bool(re.match(r"^## Composes\b", line))
            continue
        if re.match(r"^### Composes\b", line):
            grab, tree = True, True      # the tree order's `### Composes` (spec-format.md, The tree order)
            continue
        if grab:
            m = item.match(line)
            if m and m.group(1) in comp_slugs and m.group(1) not in out:
                out.append(m.group(1))
    return out


def node_id(slug):
    return slug.replace("-", "_")


def states_ledger_stats(root):
    """The totals of tools/harness/states.tsv (tools/harness/ledger.mjs writes it, one
    line per model check). Each file counts its latest line only, so a model
    rechecked is counted once, at its latest size; a latest line whose verdict is
    ERROR counts nothing (a run the 200,000-state cap stopped is one). States are
    kept apart for models and twins; Alloy counts its commands, models and twins
    together. `models` counts the models whose latest verdict is HOLDS and `twins` the
    twins whose latest verdict is CAUGHT (unit `site: Why says less`: the home page
    prints them), and `states_millions` is both state totals in millions to one decimal,
    as text, rounded half up in integers so it cannot drift on a float. `states_counted` is
    the newest date among the lines counted, the date the totals stand at (unit `site: the
    front and the docs split, Home first`: Proof prints it beside them), or "" when none is.
    `states_models_millions` is the models' own total alone, to one decimal the same way, and
    `states_counted_from` the oldest date among the lines counted (unit `site: the front's
    preview takes Scott's notes`: Proof's first line reads the models' own count, and its date
    the span of the counted lines, from `states_counted_from` to `states_counted`)."""
    latest = {}
    path = pathlib.Path(root) / "tools" / "harness" / "states.tsv"
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            c = line.split("\t")
            if line.startswith("#") or len(c) < 12:
                continue
            # a row written before `library: the files match the tree` names the model's old path;
            # read under its path now, it is the same file's line (tools/grace/layout.py)
            latest[layout.new_path(c[1], str(root))] = c
    out = {"states_models": 0, "states_twins": 0, "alloy_commands": 0, "models": 0, "twins": 0}
    counted = ""
    first = ""
    for c in latest.values():
        if c[11] == "ERROR":
            continue
        counted = max(counted, c[0])
        first = min(first, c[0]) if first else c[0]
        if c[2] == "model" and c[11] == "HOLDS":
            out["models"] += 1
        elif c[2] == "twin" and c[11] == "CAUGHT":
            out["twins"] += 1
        if c[3] == "tla" and c[4].isdigit():
            out["states_twins" if c[2] == "twin" else "states_models"] += int(c[4])
        elif c[3] == "als" and c[6].isdigit():
            out["alloy_commands"] += int(c[6])
    out["states_millions"] = millions(out["states_models"] + out["states_twins"])
    out["states_models_millions"] = millions(out["states_models"])
    out["states_counted"] = counted
    out["states_counted_from"] = first
    return out


def millions(states):
    """A state total in millions to one decimal, as text, rounded half up in integers."""
    tenths = (states + 50_000) // 100_000
    return f"{tenths // 10}.{tenths % 10}"


def corpus_stats(root, cards):
    """The numbers a site page may state about the corpus, all read off the cards and
    the repository as built. `commits` counts the commits at HEAD when the file is
    written, so it trails the commit that carries it by one."""
    atoms = [c for c in cards.values() if c["kind"] == "atom"]
    comps = [c for c in cards.values() if c["kind"] == "composition"]
    try:
        commits = int(subprocess.run(
            ["git", "-C", str(root), "rev-list", "--count", "HEAD"],
            capture_output=True, text=True, check=True).stdout.strip())
    except (OSError, ValueError, subprocess.CalledProcessError):
        commits = None
    # `apps` and `done_apps` count library/apps/<name>/index.md by its Status token (unit `tooling: an app
    # page takes the done form`)
    apps = [is_done(status_token(p.read_text(encoding="utf-8")))
            for p in sorted(pathlib.Path(root).glob("library/apps/*/index.md"))]
    # unit `tooling: compositions are frozen until they dissolve` (Scott 2026-11-29 10:19 AM Central): the
    # compositions take no more rounds, so `patterns` and `done` count the atoms and the app pages, and
    # `frozen` counts the compositions, outside the done count's denominator
    return {
        "patterns": len(atoms) + len(apps), "atoms": len(atoms), "compositions": len(comps),
        "frozen": len(comps),
        "done": sum(c["done"] for c in atoms) + sum(apps),
        "done_atoms": sum(c["done"] for c in atoms),
        "done_compositions": sum(c["done"] for c in comps),
        "apps": len(apps), "done_apps": sum(apps),
        "commits": commits,
        **states_ledger_stats(root),
    }


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    root = pathlib.Path(args[0]) if args else pathlib.Path(".")
    index, comps = build_index(root)
    comp_slugs = {c["name"] for c in comps}
    atoms = sorted(index)

    # ---- per-pattern card data --------------------------------------------
    cards, substrate_edges = {}, []          # (composer, substrate)
    for a in atoms:
        p = root / "library" / "atoms" / f"{a}.md"
        if not p.exists():                     # a pattern's file may take .idd (Scott 2026-11-26)
            p = p.with_suffix(".idd")
        text = p.read_text(encoding="utf-8")
        e = index[a]
        stds = sorted({s for ss in e["overlays"]["standards_by_composer"].values() for s in ss})
        cards[a] = {
            "title": frontmatter_title(text, a), "kind": "atom",
            "audience": e["audience"],
            "recordless": e["recordless"],
            "status": status_token(text),
            "done": is_done(status_token(text)),
            "invariants": invariant_count(text),
            "models": models_of(p),
            "composed_by": e["composed_by"], "domain": e["domain"],
            "regulated_by": e["overlays"]["regulated_by"],
            "security": e["overlays"]["security"], "standards": stds,
        }
    for c in comps:
        p = root / "library" / "compositions" / f"{c['name']}.md"
        if not p.exists():
            p = p.with_suffix(".idd")
        text = p.read_text(encoding="utf-8")
        subs = substrates_of(text, comp_slugs)
        substrate_edges += [(c["name"], s) for s in subs]
        cards[c["name"]] = {
            "title": frontmatter_title(text, c["name"]), "kind": "composition",
            "audience": frontmatter_audience(text),
            "status": status_token(text),
            "done": is_done(status_token(text)),
            "invariants": invariant_count(text),
            "models": models_of(p),
            "composes": c["atoms"], "substrates": subs,
            "regulated": c["regulated"], "standards": c["standards"],
        }
    substrate_of = defaultdict(list)
    for composer, sub in substrate_edges:
        substrate_of[sub].append(composer)
    for slug, users in substrate_of.items():
        cards[slug]["substrate_of"] = sorted(users)

    data_dir = root / "_data"
    data_dir.mkdir(exist_ok=True)
    (data_dir / "patterns.json").write_text(
        json.dumps(cards, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    (data_dir / "stats.json").write_text(
        json.dumps(corpus_stats(root, cards), indent=1, sort_keys=True) + "\n",
        encoding="utf-8")

    # ---- graph.md ----------------------------------------------------------
    def alink(s):
        return f"[{cards[s]['title']}](./atoms/{s}.html)"

    def clink(s):
        return f"[{cards[s]['title']}](./compositions/{s}.html)"

    L = []
    P = L.append
    P("---")
    P("title: Composition Graph")
    P("nav_order: 7")
    P("---")
    P("")
    P("<!-- GENERATED by tools/taxonomy/generate_graph.py — do not hand-edit; regenerate with")
    P("     `python3 tools/taxonomy/generate_graph.py .`. Every edge and count below is derived")
    P("     from the corpus (Composes sections, Status lines, the patterns' model files; the bond")
    P("     graph from the atoms' need and offer lines, by tools/grace/catalog.py). -->")
    P("")
    P("# Composition Graph")
    P("")
    P("The Intent Graph, rendered. Every diagram and count on this page is **derived** from the")
    P("corpus — the `## Composes` edges, the Status lines, the patterns' formal-model files — and")
    P("regenerated by tooling, never hand-maintained (text is canonical; visuals are views). Visual")
    P("weight here is *semantic leverage*: how many compositions rest on a pattern — not lines of code.")
    P("")

    # -- the bond graph, first (unit `tooling: the catalog`): the compositions' graph stays below it
    bonds = catalog.corpus(root.resolve())
    L.extend(catalog.bond_graph(root.resolve(), bonds))

    # -- reverse leverage: atoms ---------------------------------------------
    P("## Reverse leverage — atoms by fan-in")
    P("")
    P("How many done compositions compose each atom. A stale or wrong atom propagates exactly")
    P("this far — fan-in is the risk weight the rescan queue tie-breaks on, and the reuse a flat")
    P("pattern count hides.")
    P("")
    P("| Atom | Fan-in | Composed by |")
    P("|---|---|---|")
    for a in sorted(atoms, key=lambda x: (-len(index[x]["composed_by"]), x)):
        cb = index[a]["composed_by"]
        P(f"| {alink(a)} | {len(cb)} | {', '.join(cb) if cb else '*(none yet)*'} |")
    P("")

    # -- reverse leverage: substrates ----------------------------------------
    P("## Reverse leverage — compositions as substrates")
    P("")
    P("Compositions other compositions name in their `## Composes` (the substrate pattern —")
    P("constituents reached transitively). This is the load-bearing spine of the library.")
    P("")
    P("| Substrate | Named by | Composers |")
    P("|---|---|---|")
    for s in sorted(substrate_of, key=lambda x: (-len(substrate_of[x]), x)):
        users = sorted(substrate_of[s])
        P(f"| {clink(s)} | {len(users)} | {', '.join(users)} |")
    P("")

    # -- substrate spine diagram ---------------------------------------------
    P("## The substrate spine")
    P("")
    P("Compositions that build on other compositions. Arrows point from the composer to the")
    P("substrate it names; constituents of the substrate are reached transitively.")
    P("")
    P("```mermaid")
    P('%%{init: {"theme": "dark", "flowchart": {"htmlLabels": true}} }%%')
    P("flowchart LR")
    spine_nodes = set(substrate_of) | {c for c, _ in substrate_edges}
    for n in sorted(spine_nodes):
        fan = len(substrate_of.get(n, []))
        label = cards[n]["title"] + (f" · {fan}" if fan else "")
        P(f'  {node_id(n)}["{label}"]')
    for composer, sub in sorted(substrate_edges):
        P(f"  {node_id(composer)} -.-> {node_id(sub)}")
    P("  classDef comp fill:#3b2a52,stroke:#c7a8e8,color:#f2ebfa;")
    P("  classDef spine fill:#52341f,stroke:#f0b27a,color:#fdf2e9;")
    P(f"  class {','.join(node_id(n) for n in sorted(spine_nodes))} comp;")
    if substrate_of:
        P(f"  class {','.join(node_id(n) for n in sorted(substrate_of))} spine;")
    P("```")
    P("")

    # -- full graph (collapsed) ----------------------------------------------
    P("## The full graph")
    P("")
    P('<details markdown="block">')
    P(f"<summary>Every composition → atom edge ({sum(len(c['atoms']) for c in comps)} edges — expand)</summary>")
    P("")
    P("```mermaid")
    P('%%{init: {"theme": "dark", "flowchart": {"htmlLabels": true}} }%%')
    P("flowchart LR")
    P("  subgraph ATOMS[Atoms]")
    for a in atoms:
        fan = len(index[a]["composed_by"])
        label = cards[a]["title"] + (f" · {fan}" if fan else "")
        P(f'    a_{node_id(a)}["{label}"]')
    P("  end")
    P("  subgraph COMPS[Compositions]")
    for c in sorted(comp_slugs):
        P(f'    c_{node_id(c)}["{cards[c]["title"]}"]')
    P("  end")
    for c in comps:
        for a in c["atoms"]:
            if a in index:
                P(f"  c_{node_id(c['name'])} --> a_{node_id(a)}")
    for composer, sub in sorted(substrate_edges):
        P(f"  c_{node_id(composer)} -.-> c_{node_id(sub)}")
    P("  classDef atom fill:#16394a,stroke:#85c1e9,color:#eaf6fc;")
    P("  classDef atomSec fill:#16394a,stroke:#f7dc6f,color:#fdfbef;")
    P("  classDef comp fill:#3b2a52,stroke:#c7a8e8,color:#f2ebfa;")
    P("  classDef compReg fill:#52341f,stroke:#f0b27a,color:#fdf2e9;")
    sec = [a for a in atoms if index[a]["overlays"]["security"]]
    reg = sorted(c["name"] for c in comps if c["regulated"])
    P(f"  class {','.join('a_' + node_id(a) for a in atoms)} atom;")
    if sec:
        P(f"  class {','.join('a_' + node_id(a) for a in sec)} atomSec;")
    P(f"  class {','.join('c_' + node_id(c) for c in sorted(comp_slugs))} comp;")
    if reg:
        P(f"  class {','.join('c_' + node_id(c) for c in reg)} compReg;")
    P("```")
    P("")
    P("</details>")
    P("")
    P("**Legend.** Blue nodes: atoms (yellow border: the derived *security* overlay). Purple nodes:")
    P("compositions (orange fill: regulated — the composition carries a Generation acceptance bar;")
    P("in the spine diagram, orange marks compositions used as substrates). Dotted arrows: substrate")
    P("edges. `· N` on a node is its fan-in.")
    P("")
    P("---")
    P("")
    P("Catalogs: [Atomic Concepts](./atoms/) · [Conceptual Compositions](./compositions/). The")
    P("classification lenses behind the coloring are documented in the")
    P("[taxonomy note](./atoms/_TAXONOMY.html).")
    P("")

    (root / "library" / "graph.md").write_text("\n".join(L), encoding="utf-8")
    # the catalog is regenerated with the views, from the same bond lines (tools/grace/catalog.py)
    (root / "library" / "catalog.md").write_text(catalog.catalog(root.resolve(), bonds), encoding="utf-8")
    # each app's connector diagram, from the same bond lines (unit `site: an app's connector diagram, generated`)
    for app in catalog.CONNECTOR_APPS:
        page = root / "library" / "apps" / app / "index.md"
        if page.exists():
            (page.parent / "connections.md").write_text(
                catalog.connections_page(page.resolve(), bonds), encoding="utf-8")
    sys.stderr.write(
        f"wrote graph.md ({len(atoms)} atoms, {len(comps)} compositions, "
        f"{len(substrate_edges)} substrate edges) and _data/patterns.json and stats.json "
        f"({len(cards)} cards), and library/catalog.md\n")


if __name__ == "__main__":
    main()
