#!/usr/bin/env python3
"""tools/grace/cql_colimit.py — an app as a CQL schema colimit over its atoms and the shared vocabulary.

Unit `proof: Shared Todo as a CQL colimit — the solo half` (Scott, 2026-12-08 1:24 PM Central, "Yes"). The question
it asks of category theory: if each atom is a schema and the shared vocabulary is the schema they share, does the
colimit of that diagram glue the atoms where the bonds say they join? derive_bonds.py is the answer key.

What it prints, and nothing written by hand, written as CQL's own colimit examples write one (FinanceColim1 most
nearly: several source schemas, one `quotient`, an entity equation per overlap; unit `proof: the colimit is written as
CQL's own examples write it`, Scott 2026-12-22):
  - a head comment saying what an atom is, what a bond is and what the colimit shows;
  - one schema per atom instance on CQL's built-in `sql` typeside (as PharmaColim2): its records as entities and
    their fields as attributes of their base types (lower_types.py, which reads the page through resolve.py's lexicon
    and the grammar trees); for each key need, an entity standing for the referent, named by the need's word (`list
    id` is List, `item` is Item), with a foreign key from the record its `pairs` names; for each journal need, an
    entity Journal;
  - the app as `schema_colimit <App> = quotient <the atoms' schemas> : sql { entity_equations ... }`: one equation
    for each glued reference, the need's referent equal to the record whose `carried by` offers the word, each with
    the bond in the page's words as a comment. A kind word is never glued: it names a type several records share, and
    gluing on it would identify those records with one another (a colimit is transitive). A kind need's referent is
    glued instead to the record of the one offer that serves it: the offer the page's `Bond instance` line names
    (bonds.md Bond 7), or, where the kind reaches one offer alone, that offer (Bond 8). Which offers a kind reaches
    is read from the shared vocabulary (a word's declaration type; item and party narrow opaque), not printed;
  - the colimit's entities renamed to the pages' words with `modify` (as Demo and PharmaColim2): a glued class takes
    the offering record's name (CQL's own is `<schema>_<entity>` of its member in the first schema).

The need and offer lines are read by check.bond_lines, the reader the gate and derive_bonds use: the IR keeps one
term per name, so an atom's second `Term need key:` line is not in it.

Then it runs CQL (tools/cql, CqlPrint) and reads the bonds back from CQL's own answer, the mapping of each atom into
the colimit: a need is identified with every offer whose entity lands on the entity its referent lands on. A kind
need no glue settles (an ambiguous need with no bond instance) is read from the shared vocabulary instead: the stated
offers whose word's type reaches the kind. What CQL cannot state
(a follow-up, a permission, an outcome, which are acts and screens, not data) is listed, not filled.

A follow-up bond (unit `proof: follow-up bonds as rules over history rows in CQL`) is stated as an embedded
dependency over journal rows: every row of the leading act with the offer's answer has a row of the following act
with the same carried values, no earlier in the journal's order. It is stated only where the pages declare the rows,
the act and the values on a row, and one order for both acts; each fact a bond lacks is printed. --assume-rows
assumes the missing facts and has CQL check the rule against three generated histories: one that keeps it, one
with the following row missing, one with it recorded first.

A follow-up whose A row the store holds (unit `proof: Shared Todo's follow-ups checked as front/back queries on the
store`) is checked there instead: --sql prints its front and back queries, read off the two lines, which Shared
Todo's tests run on XTDB (demos/todo/app/app.test.ts); the report names it checked, not unstated.

Usage:
  python3 tools/grace/cql_colimit.py <app page> [--out <dir>] [--json] [--no-run] [--assume-rows]
  python3 tools/grace/cql_colimit.py <app page> --sql      # the follow-ups' front and back queries, as JSON
Writes <dir>/<app>.cql (default build/cql/) and, unless --no-run, <dir>/<app>.out; prints the comparison with
derive_bonds. Exit 0; 2 where the page names no atom list; 3 where CQL fails or is not installed.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import textwrap
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check  # noqa: E402
import derive_bonds  # noqa: E402
import lower_types  # noqa: E402
import resolve  # noqa: E402

CQL_DIR = HERE.parent / "cql"
KINDS = ("item", "party", "opaque")
# unit `tooling: no Java run takes the window focus` (Scott 2026-12-08 10:03 PM Central): no Dock icon, no focus
JAVA_HEADLESS = ["-Djava.awt.headless=true", "-Dapple.awt.UIElement=true"]
STATED = ("key", "journal")          # the bond kinds a schema can state: a reference, a journal of records
BASE = {"string": "String", "binary": "Binary", "instant": "Timestamp"}   # CQL's built-in sql typeside
SETTLED = "same, settled by a bond instance"   # an ambiguous need the colimit identifies with the page's pick
IDENTIFIED = ("same", SETTLED)                 # the verdicts the colimit itself states
FROM_VOCABULARY = "same, from the shared vocabulary's kinds"   # a kind need no glue settles


# CQL's reserved words that are one plain word (release 20261124, CombinatorParser's res, ops and opts lists): a name
# among them is printed in double quotes, which CQL reads as that name (Event Log's field `data`)
RESERVED = frozenset("""
    aggregate all anonymize attributes back base bindings case chase check coequalize coeval colimit constants
    copivot coproduct core counit data delta distinct ed edges elements empty entities entity equalize equations
    eval excel except exists forall from fromConstraints fromCoSpan fromInstance fromSchema front frozen fst
    functions generators getMapping getPseudo getSchema html identity imports include infer inl inr label labels
    lambda learn literal match md modify nodes options params pi pivot prefix prover quotient random rdf
    reformulate remove rename return rext schemaOf sigma simple simplify skolem snd spanify sql sqlNull subseteq
    timeout tinkerpop toCoQuery toQuery types typesideOf union unique unit void where wrap
""".split())


def q(name: str) -> str:
    """A name as CQL reads it: quoted where it is a reserved word."""
    return f'"{name}"' if name in RESERVED else name


def ident(s: str) -> str:
    """A CQL name: letters, digits and underscores, starting with a letter."""
    s = re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")
    return s if s[:1].isalpha() else "N_" + s


def camel(s: str) -> str:
    parts = re.split(r"[^A-Za-z0-9]+", s.strip())
    return parts[0].lower() + "".join(p[:1].upper() + p[1:] for p in parts[1:]) if parts else s


def first(v) -> str:
    """A line field's one value: bond_lines gives list fields as sets of words."""
    if isinstance(v, (set, list, tuple)):
        return sorted(v)[0] if v else ""
    return v or ""


def singular(word: str) -> str:
    w = word.strip()
    if w.endswith("ies"):
        return w[:-3] + "y"
    if w.endswith("s") and not w.endswith("ss"):
        return w[:-1]
    return w


def field_type(t) -> str:
    """lower_types' Hydra type to a type of CQL's sql typeside; an optional field keeps its inner type."""
    if isinstance(t, dict):
        if "optional" in t:
            return field_type(t["optional"])
        if "annotated" in t:
            ann = json.dumps(t["annotated"].get("annotation", {}))
            return "Timestamp" if '"instant"' in ann else field_type(t["annotated"]["body"])
        if "literal" in t:
            lit = t["literal"]
            if isinstance(lit, dict) and "integer" in lit:
                return "Integer"
            return BASE.get(lit, "String") if isinstance(lit, str) else "String"
    return "String"


def record_name(name: str) -> str:
    """lower_types' `grace.<module>.<record>` as a CQL entity name: the whole record name after the module, made an
    identifier. A record named by a term with a placeholder, `` `<kind>.intended` `` (Sweep, Durable Intent,
    Escalation), holds a dot and backticks; the last dotted part alone left ``intended` ``, which CQL cannot parse."""
    parts = name.split(".", 2)
    return ident(parts[2] if len(parts) == 3 and parts[0] == "grace" else name)


def records(page: Path) -> list[tuple[str, list[tuple[str, str]]]]:
    """The atom's record types as (entity, [(field, base type)]), from lower_types (state unions are not records)."""
    out = []
    for d in lower_types.lower(page)["definitions"]:
        t = d["type"]
        body = t["body"]["body"]
        body = body.get("annotated", {}).get("body", body)
        if "record" in body and record_name(t["name"]) != "None":     # an atom with no record (a screen's) lowers to `None()`
            out.append((record_name(t["name"]), [(f["name"], field_type(f["type"])) for f in body["record"]]))
    return out


def entity_named(ents: list[str], plural: str) -> str | None:
    """The entity a `pairs` or `carried by` value names: `tasks` is Task, `due dates` is DueDate."""
    want = singular(plural).replace(" ", "").lower()
    return next((e for e in ents if e.lower() == want), None)


def noun(word: str) -> str:
    """A need's word as the entity standing for its referent: `list id` is List, `item` is Item."""
    w = re.sub(r"\s+id$", "", word.strip())
    return ident("_".join(x[:1].upper() + x[1:] for x in w.split()))


def app_name(page: Path) -> str:
    """The app's name as a CQL name, from its folder: shared-todo is Shared_Todo."""
    name = page.parent.name if page.name == "index.md" else page.stem
    return ident("_".join(x[:1].upper() + x[1:] for x in re.split(r"[-_ ]+", name)))


def build(page: Path, root: Path | None = None) -> dict:
    """The CQL program for the page's atoms, and what it states and leaves unstated."""
    root = root or derive_bonds.find_root(page)
    atoms = derive_bonds.atom_list(page)
    if atoms is None:
        return {"page": str(page), "error": "the page has no `## Atoms` or `## Composes` section"}
    kinds = check.bond_kinds(root)
    words, types = check.declared_words(root)
    narrows = getattr(types, "narrows", {})
    lines = [dict(b, instance=n) for n, p in atoms for b in check.bond_lines(p, kinds) if b["kind"] in kinds]

    id_words = sorted({b["fields"]["key"] for b in lines
                       if b["kind"] == "key" and b["fields"].get("key") and b["fields"]["key"] not in types})
    unstated, notes = [], []
    nodes, glues = {}, []          # node -> {"atom", "entities", "fks", "attrs"}; glue: (node, entity, word)
    stated_needs, stated_offers = [], []

    for n, p in atoms:
        node = ident(n)
        recs = records(p)
        ents = [e for e, _ in recs]
        fks, attrs = [], []
        for e, fields in recs:
            attrs += [(f, e, base) for f, base in fields]
        extra, kind_refs = [], {}      # kind_refs: a kind need's entity, by (kind, pairs)

        def fresh(name: str) -> str:
            """A name no record or other referent of this atom holds."""
            while name in ents or name in extra:
                name += "_ref"
            return name
        for b in (x for x in lines if x["instance"] == n):
            f = b["fields"]
            if b["kind"] not in STATED:
                unstated.append(b)
                continue
            if b["kind"] == "key" and b["side"] == "offer":
                carrier = entity_named(ents, first(f.get("carried by")))
                if carrier is None:
                    carrier = fresh(noun(f["key"]))
                    extra.append(carrier)
                    notes.append(f"{n}'s key offer of {f['key']}: its `carried by` names no record; stated as {carrier}")
                glues.append((node, carrier, ident(f["key"])))
                stated_offers.append(dict(b, entity=carrier, node=node))
            elif b["kind"] == "key":
                key = f.get("key", "")
                pairs = first(f.get("pairs"))
                if key in types:
                    ref = kind_refs.get((key, pairs))
                    if ref is None:
                        ref = noun(key) if noun(key) not in ents + extra else fresh(noun(key) + "_" + ident(pairs))
                        kind_refs[(key, pairs)] = ref
                        extra.append(ref)
                else:
                    ref = kind_refs.get((key, None))     # two needs of one id word share one stand-in
                    if ref is None:
                        ref = fresh(noun(key))
                        kind_refs[(key, None)] = ref
                        extra.append(ref)
                        glues.append((node, ref, ident(key)))
                holder = entity_named(ents, pairs)
                if holder:
                    fk = ident(noun(key).lower())
                    taken = {a for a, e, _ in attrs if e == holder} | {a for a, e, _ in fks if e == holder}
                    while fk in taken:
                        fk += "_ref"
                    fks.append((fk, holder, ref))
                else:
                    notes.append(f"{n}'s key need of {key}: `pairs {pairs}` names no record; {ref} stands alone")
                stated_needs.append(dict(b, entity=ref, node=node, glued=key not in types,
                                         glue=None if key in types else ident(key)))
            elif b["side"] == "need":           # journal need
                ref = kind_refs.get(("journal", None))
                if ref is None:
                    ref = fresh("Journal")
                    kind_refs[("journal", None)] = ref
                    extra.append(ref)
                    glues.append((node, ref, "journal"))
                stated_needs.append(dict(b, entity=ref, node=node, glued=True, glue="journal"))
            else:                               # journal offer: no record named as carrying it
                ref = fresh("Journal")
                extra.append(ref)
                glues.append((node, ref, "journal"))
                stated_offers.append(dict(b, entity=ref, node=node))
                notes.append(f"{n}'s journal offer: the line names no record that carries it; stated as {ref}")
        nodes[node] = {"atom": n, "path": str(p), "entities": ents + extra, "fks": fks, "attrs": attrs}

    # the kinds, from the shared vocabulary: every id word carries its kind; item and party narrow opaque
    fns = []
    for w in id_words:
        t = words.get(w)
        if t in KINDS:
            fns.append((f"{ident(w)}_as_{t}", ident(w), t))
    for k, v in narrows.items():
        if k in KINDS:
            fns.append((f"{k}_as_{v}", k, v))
    glue_kind_needs(page, stated_needs, stated_offers, fns, glues, notes)
    equations = entity_equations(stated_needs, stated_offers)

    app = app_name(page)
    derived = derive_bonds.derive(page, root)
    total = len(derived["needs"])
    glued_lines = sum(1 for x in stated_needs if x["glued"])
    store = {derive_bonds.describe(n, n["instance"]) for n, o in follow_up_bonds(derived) if "front" in follow_up_sql(n, o)}
    left = [derive_bonds.describe(x["line"], x["atom"]) for x in derived["needs"] if x["line"]["kind"] not in STATED]
    paras = [f"{app.replace('_', ' ')} as a CQL schema colimit. Generated by tools/grace/cql_colimit.py from "
             f"{page.resolve().relative_to(root)}; nothing here is written by hand. It runs as it is, on CQL's sql "
             "typeside.",
             "An atom is one freestanding concept with its own records: each schema below is one atom, its records "
             "the entities. An atom never names another; where it needs one, it holds a stand-in of its own, named "
             "by the word of its need (Task's List is the list a task's list id names).",
             "A bond joins one atom's need to the offer of another that meets it. Each entity equation in the "
             "colimit is one bond: the need's stand-in is the offering atom's record.",
             f"The colimit glues the atoms along those {len(equations)} equations into the app's one schema, and each "
             f"getMapping shows where an atom lands in it: {glued_lines} of the app's {total} bonds."]
    if left:
        paras[-1] += (" Not here: " + "; ".join(x + (" (checked instead by front/back queries on the store)"
                                                     if x in store else "") for x in left)
                      + ". A follow-up's place is an answer inside one transaction, not a row, so a schema cannot see "
                      "it: a limit of this proof, not of the bond.")
    out = [y for x in paras for y in textwrap.wrap(x, 116, initial_indent="# ", subsequent_indent="# ",
                                                    break_on_hyphens=False)]
    for node, s in nodes.items():
        out += ["", f"schema {node} = literal : sql {{"]
        if s["entities"]:
            out += ["\tentities", "\t\t" + " ".join(map(q, s["entities"]))]
        if s["fks"]:
            out += ["\tforeign_keys", *[f"\t\t{q(a)} : {q(e)} -> {q(t)}" for a, e, t in s["fks"]]]
        if s["attrs"]:
            out.append("\tattributes")
            for e in s["entities"]:
                xs = [(a, t) for a, x, t in s["attrs"] if x == e]
                for t in dict.fromkeys(t for _, t in xs):
                    out.append(f"\t\t{' '.join(q(a) for a, y in xs if y == t)} : {q(e)} -> {t}")
        out.append("}")
    out += ["", f"schema_colimit {app} = quotient",
            *textwrap.wrap(" + ".join(nodes) + " : sql {", 116, initial_indent="\t", subsequent_indent="\t",
                           break_on_hyphens=False)]
    if equations:
        out.append("\tentity_equations")
        for (na, ea), (nb, eb), why in equations:
            out.append(f"\t\t{q(na)}.{q(ea)} = {q(nb)}.{q(eb)}  # {why}")
    out.append("}")
    return finish({"page": str(page), "root": str(root), "atoms": atoms, "body": out, "app": app,
                   "nodes": nodes, "glues": glues, "equations": equations, "kinds": fns, "needs": stated_needs,
                   "offers": stated_offers, "unstated": unstated, "notes": notes})


def finish(b: dict, renames: list[tuple[str, str]] = ()) -> dict:
    """The program: the quotient, then, where there are renames, `modify` to the pages' words, getSchema and one
    getMapping per atom."""
    app, out = b["app"], list(b["body"])
    if renames:
        out[out.index(f"schema_colimit {app} = quotient")] = f"schema_colimit {app}_Quotient = quotient"
        out += ["", f"schema_colimit {app} = modify {app}_Quotient {{", "\trename entities",
                *[f"\t\t{q(a)} -> {q(c)}" for a, c in renames], "}"]
    out += ["", f"schema {app}_Schema = getSchema {app}"]
    out += [f"mapping into_{x} = getMapping {app} {x}" for x in b["nodes"]]
    return dict(b, program="\n".join(out) + "\n", renames=list(renames))


def run_named(b: dict, prog: Path) -> tuple[dict, int, str, float]:
    """Write and run the program; then, as a person writes Demo's `modify` after reading the colimit CQL computed,
    rename its entities to the pages' words (colimit_names) and write and run it again."""
    prog.write_text(b["program"], encoding="utf-8")
    code, text, secs = run_cql(prog)
    renames = colimit_names(b, mappings(text)) if code == 0 else []
    if renames:
        b = finish(b, renames)
        prog.write_text(b["program"], encoding="utf-8")
        code, text, more = run_cql(prog)
        secs += more
    return b, code, text, secs


def colimit_names(b: dict, maps: dict) -> list[tuple[str, str]]:
    """The colimit's entities, as CQL named them, renamed to the pages' words (as Demo and PharmaColim2 do with
    `modify`): a class of glued entities takes the name of the offer's record in it; an entity glued to nothing keeps
    its record's name; a name two classes would take stays CQL's."""
    members = {}
    for node, m in maps.items():
        for ent, cls in m.items():
            members.setdefault(cls, []).append((node, ent))
    offered = {(o["node"], o["entity"]) for o in b["offers"]}
    want = {}
    for cls, xs in members.items():
        rec = next((e for x, e in xs if (x, e) in offered), xs[0][1] if len(xs) == 1 else None)
        want[cls] = rec or cls
    taken = {}
    for cls, w in want.items():
        taken.setdefault(w, []).append(cls)
    return sorted((cls, w) for cls, w in want.items() if w != cls and len(taken[w]) == 1 and w not in members)


def entity_equations(needs: list[dict], offers: list[dict]) -> list[tuple[tuple, tuple, str]]:
    """One entity equation for each glued reference: the need's stand-in equals the record of each offer of another
    atom on the word it is glued to; one equation where two needs of one atom share a stand-in."""
    eqs = {}
    for need in needs:
        if not need["glued"]:
            continue
        for o in offers:
            word = "journal" if o["kind"] == "journal" else ident(o["fields"].get("key", ""))
            if o["instance"] == need["instance"] or word != need["glue"]:
                continue
            k = ((need["node"], need["entity"]), (o["node"], o["entity"]))
            why = derive_bonds.describe(need, need["instance"])
            if k in eqs:
                eqs[k][0].append(why)
            else:
                eqs[k] = ([why], derive_bonds.describe(o, o["instance"]) + (f", {need['by']}" if need.get("by") else ""))
    return [(a, b, " and ".join(dict.fromkeys(ws)) + ", met by " + by) for (a, b), (ws, by) in eqs.items()]


def kinds_reached(fns: list[tuple[str, str, str]]):
    """The shared vocabulary's reach: a word to every kind its `<a>_as_<b>` pairs lead to (task id to item to opaque)."""
    reach = {}
    for _, a, c in fns:
        reach.setdefault(a, set()).add(c)

    def kinds_of(t: str) -> set[str]:
        seen, todo = set(), [t]
        while todo:
            for y in reach.get(todo.pop(), ()):
                if y not in seen:
                    seen.add(y)
                    todo.append(y)
        return seen
    return kinds_of


def vocabulary_offers(need: dict, offers: list[dict], kinds_of) -> list[dict]:
    """The key offers of other atom instances whose word's type reaches the kind a kind need is keyed on."""
    k = need["fields"]["key"]
    return [o for o in offers if o["instance"] != need["instance"] and o["kind"] == "key"
            and k in kinds_of(ident(o["fields"]["key"]))]


def glue_kind_needs(page: Path, needs: list[dict], offers: list[dict], fns: list, glues: list, notes: list) -> None:
    """Glue each kind need to the id word of the one offer that serves it, so the colimit itself states it (Scott
    2026-12-21 8:08 AM Central, "let's get it to those 2 left"; council escalations 14:08Z and 14:27Z): the offer the page's `Bond
    instance` line names for an ambiguous need (bonds.md Bond 7), or, where the kind reaches one offer alone, that
    offer (Bond 8; an exact need takes no bond instance, Bond 4). The need's referent is glued to the offer's id word,
    never to the kind word, so no two records of the kind are identified. An ambiguous need no line settles stays
    unglued, read from the shared vocabulary's kinds."""
    kinds_of = kinds_reached(fns)
    names = {x["instance"] for x in needs + offers}

    def instance(name: str) -> str:
        if name in names:
            return name
        ends = {x for x in names if x.endswith(" " + name)}
        return next(iter(ends)) if len(ends) == 1 else name

    settles = []                     # (label, need instance, kind, pairs, need key, offer instance, offer kind, key)
    for line in page.read_text(encoding="utf-8").splitlines():
        g = check.bond_instance(line)
        if g:
            label, n_atom, n_kind, prs, o_atom, o_kind, key = g
            settles.append((label, instance(n_atom), n_kind, prs, check.instance_need_key(line),
                            instance(o_atom), o_kind, key))
    for need in needs:
        if need["glued"]:
            continue
        met = vocabulary_offers(need, offers, kinds_of)
        f = need["fields"]
        line = next((s for s in settles if s[1] == need["instance"] and s[2] == need["kind"]
                     and (s[3] is None or s[3] in (f.get("pairs") or ()))
                     and (s[4] is None or s[4] == f.get("key"))), None)
        if line:
            label, *_, o_inst, o_kind, key = line
            served = [o for o in met if o["instance"] == o_inst and o["kind"] == o_kind
                      and (key is None or o["fields"].get("key") == key)]
            if len(served) != 1:
                notes.append(f"Bond instance {label} names no offer {derive_bonds.describe(need, need['instance'])} "
                             "meets; the need is read from the shared vocabulary's kinds")
                continue
            by = f"Bond instance {label}"
        elif len(met) == 1:
            served, by = met, "Bond 8"
        else:
            continue
        glues.append((need["node"], need["entity"], ident(served[0]["fields"]["key"])))
        need.update(glued=True, by=by, glue=ident(served[0]["fields"]["key"]))


def java(tool: str = "java") -> str | None:
    """`java` or `javac` from JAVA_HOME, else Homebrew's openjdk@17 (the Mac's), else the PATH's."""
    for home in (os.environ.get("JAVA_HOME"), "/opt/homebrew/opt/openjdk@17"):
        if home and (Path(home) / "bin" / tool).exists():
            return str(Path(home) / "bin" / tool)
    found = shutil.which(tool)
    if found and subprocess.run([found, "-version"], capture_output=True).returncode == 0:
        return found
    return None


def run_cql(program: Path) -> tuple[int, str, float]:
    """Run CQL on the program through CqlPrint; (exit code, its output, seconds)."""
    jar = CQL_DIR / "cql.jar"
    if not jar.exists():
        return 3, f"{jar} is missing: run tools/cql/fetch.sh", 0.0
    if java() is None or java("javac") is None:
        return 3, "no Java 17: set JAVA_HOME (tools/cql/README.md)", 0.0
    if not (CQL_DIR / "CqlPrint.class").exists():
        done = subprocess.run([java("javac"), *[f"-J{f}" for f in JAVA_HEADLESS], "-cp", str(jar), "-d", str(CQL_DIR), str(CQL_DIR / "CqlPrint.java")],
                              capture_output=True, text=True)
        if done.returncode:
            return 3, done.stderr, 0.0
    t0 = time.perf_counter()
    done = subprocess.run([java(), *JAVA_HEADLESS, "-Dpolyglot.engine.WarnInterpreterOnly=false", "-cp", f"{jar}:{CQL_DIR}",
                           "CqlPrint", str(program)], capture_output=True, text=True)
    return (0 if done.returncode == 0 else 3), done.stdout + (done.stderr if done.returncode else ""), \
        time.perf_counter() - t0


def mappings(out: str) -> dict[str, dict[str, str]]:
    """Each `mapping into_<node>` CQL printed: the node's entities to the colimit's."""
    maps, cur, section = {}, None, None
    for line in out.splitlines():
        if line.startswith("== "):
            m = re.match(r"== mapping into_(\S+)$", line)
            cur = m.group(1) if m else None
            if cur:
                maps[cur] = {}
            section = None
            continue
        if cur is None:
            continue
        if not line.startswith("\t"):
            section = line.strip()
            continue
        if section == "entity" and " -> " in line:
            a, b = line.strip().split(" -> ", 1)
            maps[cur][a] = b
    return maps


def colimit_schema(out: str, app: str) -> dict[str, list[str]]:
    """The colimit's entities and foreign keys as CQL printed them (`schema <app>_Schema = getSchema <app>`)."""
    m = re.search(rf"^== schema {re.escape(app)}_Schema\n(.*?)(?=^== |\Z)", out, re.S | re.M)
    res, section = {"entities": [], "foreign_keys": []}, None
    for line in (m.group(1).splitlines() if m else []):
        if not line.startswith("\t"):
            section = line.strip()
        elif section == "entities":
            res["entities"] += line.split()
        elif section == "foreign_keys":
            res["foreign_keys"].append(line.strip())
    return res


def read_bonds(b: dict, maps: dict) -> list[dict]:
    """Every stated need with the offers the colimit identifies with it, or, for a kind need no glue settles, the
    shared vocabulary's kinds."""
    kinds_of = kinds_reached(b["kinds"])
    out = []
    for need in b["needs"]:
        landed = maps.get(need["node"], {}).get(need["entity"])
        if need["glued"]:
            met = [o for o in b["offers"] if o["instance"] != need["instance"] and o["kind"] == need["kind"]
                   and landed is not None and maps.get(o["node"], {}).get(o["entity"]) == landed]
            how = "identified"
        else:
            met = vocabulary_offers(need, b["offers"], kinds_of)
            how = "vocabulary"
        sort = "exact" if len(met) == 1 else "ambiguous" if met else "unmet"
        out.append({"need": need, "colimit entity": landed, "how": how, "offers": met, "sort": sort,
                    "by": need.get("by")})
    return out


def compare(b: dict, read: list[dict], derived: dict) -> list[dict]:
    """Each need derive_bonds sorts, beside what CQL gives: same, missing (CQL does not give it) or differs."""
    mine = {(r["need"]["instance"], r["need"]["line"]): r for r in read}
    rows = []
    for n in derived["needs"]:
        key = (n["atom"], n["line"]["line"])
        d_offers = sorted((o["instance"], o["line"]) for o in n["offers"])
        r = mine.get(key)
        if r is None:
            verdict, cql = "not stated", "—"
        else:
            c_offers = sorted((o["instance"], o["line"]) for o in r["offers"])
            if r["how"] == "identified" and c_offers == d_offers and r["sort"] == n["sort"]:
                verdict = "same"
            elif (r["how"] == "identified" and (r["by"] or "").startswith("Bond instance") and n["sort"] == "ambiguous"
                  and r["sort"] == "exact" and c_offers[0] in d_offers):
                verdict = SETTLED            # one of the derived candidates, the one the page's bond instance names
            elif c_offers == d_offers and r["sort"] == n["sort"]:
                verdict = FROM_VOCABULARY
            elif not c_offers:
                verdict = "missing"
            else:
                verdict = "differs"
            cql = f"{r['sort']} ({r['how']}" + (f", {r['by']}" if r["by"] and r["how"] == "identified" else "") \
                + ")" + (": " + ", ".join(derive_bonds.describe(o, o["instance"])
                                                                   for o in r["offers"]) if r["offers"] else "")
        rows.append({"need": derive_bonds.describe(n["line"], n["atom"]), "derived": n["sort"],
                     "derived offers": [derive_bonds.describe(o, o["instance"]) for o in n["offers"]],
                     "cql": cql, "verdict": verdict})
    return rows


def extras(b: dict, maps: dict) -> list[str]:
    """Offers of different atoms the colimit lands on one entity: an identification no bond makes."""
    by = {}
    for o in b["offers"]:
        by.setdefault(maps.get(o["node"], {}).get(o["entity"]), []).append(o)
    return [" and ".join(derive_bonds.describe(o, o["instance"]) for o in os_) + f" land on {e}"
            for e, os_ in by.items() if e and len({o["instance"] for o in os_}) > 1]


# Follow-up bonds as rules over history rows (unit `proof: follow-up bonds as rules over history rows in CQL`, Scott
# 2026-12-08 8:45 PM Central: "can't we just fast forward time and continue play?"). A follow-up is stated as an
# embedded dependency over the journals: for every row of the leading act, a row of the following act exists with
# the same carried values, recorded no earlier in the journal's order. It is stated only where the pages declare
# what that needs; each fact a bond lacks is named. With --assume-rows the missing facts are assumed, named, and the
# dependency is checked by CQL against a history that keeps it and two that break it.
HISTORIES = ("keep", "following row missing", "recorded before")


def follow_up_bonds(derived: dict) -> list[tuple[dict, dict]]:
    """The exact follow-up bonds derive_bonds gives, as (need line, offer line)."""
    return [(n["line"], n["offers"][0]) for n in derived["needs"]
            if n["line"]["kind"] == "follow-up" and n["sort"] == "exact"]


def journal_facts(root: Path, atoms: list[tuple[str, Path]]) -> dict:
    """What the pages declare of the journals: which atom instances journal, the journal offer's order, and the
    fields of Event Log's event record (an act's name or a carried value must be one of them to be read)."""
    kinds = check.bond_kinds(root)
    journaled, order, event_fields = set(), [], []
    for n, p in atoms:
        for b in check.bond_lines(p, kinds):
            if b["kind"] == "journal" and b["side"] == "need":
                journaled.add(n)
            if b["kind"] == "journal" and b["side"] == "offer":
                order = sorted(b["fields"].get("order") or [])
                event_fields = [f for e, fs in records(p) for f, _ in fs if e == "Event"]
    return {"journaled": journaled, "order": order, "event fields": event_fields}


def missing_facts(need: dict, offer: dict, facts: dict) -> list[str]:
    """The facts the pages do not declare that a history-row statement of this follow-up needs."""
    lead, follow = offer["instance"], need["instance"]
    act, carried = first(offer["fields"].get("after")), list(offer["fields"].get("carries") or [])
    out = []
    for atom, what in ((lead, act), (follow, first(need["fields"].get("runs")))):
        if atom not in facts["journaled"]:
            out.append(f"{atom} keeps no journal, so its {what} leaves no row")
    ef = {camel(x).lower() for x in facts["event fields"]}
    if not ({"act", "action", "kind", "type", "name"} & ef):
        out.append("Event Log's event names no act (its fields: " + ", ".join(facts["event fields"]) + ")")
    if any(camel(w).lower() not in ef for w in carried):
        out.append("Event Log's event carries none of " + ", ".join(carried) + " but in its opaque data")
    if lead != follow and not any("per stream" not in o for o in facts["order"]):
        out.append("Event Log orders events per stream (" + "; ".join(facts["order"]) + "), and the two acts "
                   "are two atoms' journals, so no journal order says which came first")
    return out


def follow_up_program(need: dict, offer: dict, history: str) -> str:
    """The history schema, the dependency and one generated history, from the two lines alone; a check command."""
    lead, follow = ident(first(offer["fields"].get("after"))).lower(), ident(first(need["fields"].get("runs"))).lower()
    answer = ident(first(offer["fields"].get("answering")) or "answered").lower()
    carried = [ident(w) for w in (offer["fields"].get("carries") or [])]
    takes = [ident(w) for w in (need["fields"].get("takes") or [])]
    attrs = "  ".join(f"{w} : Row -> String" for w in carried)
    same = "  ".join(f"b.{t} = a.{w}" for t, w in zip(takes, carried))
    vals = {w: f"{w}_1" for w in carried}
    row = lambda g, act, seq: (f"{g}.act = {act}  {g}.answer = {answer if act == lead else 'done'}  {g}.seq = {seq}  "
                               + "  ".join(f"{g}.{w} = {v}" for w, v in vals.items()))
    rows = {"keep": [("r1", lead, 1), ("r2", follow, 2)],
            "following row missing": [("r1", lead, 1)],
            "recorded before": [("r1", follow, 1), ("r2", lead, 2)]}[history]
    return "\n".join([
        f"# Generated by tools/grace/cql_colimit.py: {derive_bonds.describe(need, need['instance'])}, served by "
        f"{derive_bonds.describe(offer, offer['instance'])}; history: {history}.",
        "typeside Ty = literal {",
        '\texternal_types String -> "java.lang.String"  Int -> "java.lang.Integer"  Bool -> "java.lang.Boolean"',
        '\texternal_parsers String -> "x => x"  Int -> "x => java.lang.Integer.parseInt(x)"  '
        'Bool -> "x => java.lang.Boolean.parseBoolean(x)"',
        '\texternal_functions leq : Int, Int -> Bool = "(x, y) => x <= y"', "}",
        "schema History = literal : Ty {", "\tentities Row",
        f"\tattributes act : Row -> String  answer : Row -> String  seq : Row -> Int  {attrs}", "}",
        "constraints FollowUp = literal : History {",
        f"\tforall a:Row where a.act = {lead}  a.answer = {answer} -> exists b:Row where b.act = {follow}  {same}  leq(a.seq, b.seq) = true",
        "}", "instance H = literal : History {", "\tgenerators " + " ".join(g for g, _, _ in rows) + ":Row",
        "\tequations " + "  ".join(row(g, a, s) for g, a, s in rows), "}",
        "command c = check FollowUp H", ""])


def follow_ups(page: Path, root: Path, derived: dict, assume: bool, out_dir: Path) -> list[dict]:
    """Each follow-up bond: stated or not, the facts it lacks, and with assume the three histories' verdicts."""
    facts = journal_facts(root, derive_bonds.atom_list(page))
    res = []
    for need, offer in follow_up_bonds(derived):
        lacks = missing_facts(need, offer, facts)
        r = {"bond": f"{derive_bonds.describe(need, need['instance'])} served by "
                     f"{derive_bonds.describe(offer, offer['instance'])}",
             "stated": not lacks, "lacks": lacks, "histories": {}, "store": follow_up_sql(need, offer),
             "lines": (derive_bonds.describe(need, need["instance"]), derive_bonds.describe(offer, offer["instance"]))}
        if not lacks or assume:
            for h in HISTORIES:
                prog = out_dir / f"follow-up-{ident(need['instance'])}-{ident(h)}.cql"
                prog.write_text(follow_up_program(need, offer, h), encoding="utf-8")
                code, text, _ = run_cql(prog)
                ok = code == 0 and "Satisfied" in text
                r["histories"][h] = ("satisfied" if ok else "caught") if code in (0, 1, 3) and (
                    ok or "failing triggers" in text) else "error: " + text[-300:]
        res.append(r)
    return res


# Follow-up bonds as two queries on the store (unit `proof: Shared Todo's follow-ups checked as front/back queries on
# the store`, Ryan Wisnesky and Scott 2026-12-21 18:10Z): a rule "for every A there is a B" holds in a database exactly
# when two conjunctive queries agree, front = back, run as plain SQL; no chase. Both are read off the two lines: the
# A row is a version of the offer atom's table whose state is the offer's answer, carrying the answer's fields in the
# line's order (Bonds Follow-up 2); the B row a version of the need atom's table whose first inputs of the run action
# hold those values, in the takes' order, written no earlier in the one commit order (XTDB's system time).
HISTORY = "FOR ALL SYSTEM_TIME FOR VALID_TIME AS OF TIMESTAMP '9999-12-31T23:59:59Z'"   # every version (store/xtdb.ts)
STORE_CHECK = "checked by the store's front/back queries (demos/todo/app/app.test.ts, on XTDB)"


def follow_up_sql(need: dict, offer: dict) -> dict:
    """The front and back queries of one follow-up, `{prefix}` before each table; or what keeps the store from them."""
    a, b = resolve.build_lexicon(Path(offer["path"])), resolve.build_lexicon(Path(need["path"]))
    act, answer, run = first(offer["fields"].get("after")), first(offer["fields"].get("answering")), \
        first(need["fields"].get("runs"))
    carried, takes = list(offer["fields"].get("carries") or []), list(need["fields"].get("takes") or [])
    out = {"bond": f"{derive_bonds.describe(need, need['instance'])} served by "
                   f"{derive_bonds.describe(offer, offer['instance'])}"}
    if a.members.get(answer) != a.state:
        out["lacks"] = (f"{offer['instance']}'s {a.records} keep no {a.state} {answer}, so its {act} leaves no row "
                        "on the store to read")
        return out
    arm = next(x for x in a.actions[act].answers if x.split("(")[0].strip() == answer)
    fields = [f.strip() for f in arm.split("(", 1)[1].rstrip(")").split(",")][:len(carried)]
    inputs = [x.replace(" ", "_") for x in b.actions[run].inputs][:len(takes)]
    col = lambda lx, f: "_id" if f == lx.fields.get(lx.key) else f   # noqa: E731 (a key field is the row's id)
    table = lambda lx: "{prefix}" + lx.records.replace(" ", "_")     # noqa: E731
    front = (f"SELECT a._id AS a_row, " + ", ".join(f"a.{col(a, f)} AS {ident(w)}" for w, f in zip(carried, fields))
             + f" FROM {table(a)} {HISTORY} AS a WHERE a.{a.state_proj} = '{answer}'")
    same = " AND ".join(f"b.{col(b, i)} = a.{col(a, f)}" for i, f in zip(inputs, fields))
    out.update(front=front, back=front + f" AND EXISTS (SELECT 1 FROM {table(b)} {HISTORY} AS b WHERE {same} "
                                         "AND b._system_from >= a._system_from)")
    return out


def main(argv: list[str]) -> int:
    if "--sql" in argv:     # the follow-ups' front and back queries, as JSON, for the store's tests to run
        page = Path(next(a for a in argv if a != "--sql"))
        derived = derive_bonds.derive(page, derive_bonds.find_root(page))
        print(json.dumps([follow_up_sql(n, o) for n, o in follow_up_bonds(derived)], indent=1))
        return 0
    as_json, run, assume = "--json" in argv, "--no-run" not in argv, "--assume-rows" in argv
    argv = [a for a in argv if a not in ("--json", "--no-run", "--assume-rows")]
    out_dir = None
    if "--out" in argv:
        i = argv.index("--out")
        out_dir = Path(argv[i + 1])
        del argv[i:i + 2]
    if len(argv) != 1:
        sys.exit(__doc__)
    page = Path(argv[0])
    b = build(page)
    if "error" in b:
        print(b["error"], file=sys.stderr)
        return 2
    root = Path(b["root"])
    out_dir = out_dir or root / "build" / "cql"
    out_dir.mkdir(parents=True, exist_ok=True)
    name = page.parent.name if page.name == "index.md" else page.stem
    prog = out_dir / f"{name}.cql"
    if not run:
        prog.write_text(b["program"], encoding="utf-8")
        print(f"wrote {prog} (the colimit's entities as CQL names them: renaming them needs a run)")
        return 0
    b, code, text, secs = run_named(b, prog)
    (out_dir / f"{name}.out").write_text(text, encoding="utf-8")
    if code:
        print(text, file=sys.stderr)
        return code
    maps = mappings(text)
    read = read_bonds(b, maps)
    derived = derive_bonds.derive(page, root)
    rows = compare(b, read, derived)
    extra = extras(b, maps)
    schema = colimit_schema(text, b["app"])
    total = len(rows)
    same = sum(r["verdict"] == "same" for r in rows)
    settled = sum(r["verdict"] == SETTLED for r in rows)
    fus = follow_ups(page, root, derived, assume, out_dir)
    stated = sum(r["verdict"] in (*IDENTIFIED, FROM_VOCABULARY) for r in rows) \
        + sum(f["stated"] or "front" in f["store"] for f in fus)
    checked = {x for f in fus if "front" in f["store"] for x in f["lines"]}
    for r in rows:      # a follow-up need the store's queries check is no longer listed as not stated
        if r["verdict"] == "not stated" and r["need"] in checked:
            r["verdict"] = "checked by the store's front/back queries"
    res = {"page": str(page), "program": str(prog), "cql seconds": round(secs, 1),
           "colimit entities": len(schema["entities"]), "colimit foreign keys": len(schema["foreign_keys"]),
           "same": same, "settled": settled, "identified": same + settled, "of": total, "stated": stated,
           "rows": rows, "extra": extra, "follow-ups": fus,
           "unstated": [d for d in (derive_bonds.describe(x, x["instance"]) for x in b["unstated"]) if d not in checked],
           "notes": b["notes"]}
    if as_json:
        print(json.dumps(res, indent=1, default=str))
        return 0
    print(f"# {page}: the colimit, against derive_bonds\n")
    print(f"CQL ran {secs:.1f} s on {prog}: the colimit has {res['colimit entities']} entities and "
          f"{res['colimit foreign keys']} foreign keys.\n")
    print(f"Identified by the colimit: {same + settled} of {total} ({same} the same as derived, {settled} the one "
          "offer of the derived candidates the page's bond instance names).\n")
    print("| Need | derive_bonds | CQL | Verdict |\n|---|---|---|---|")
    for r in rows:
        print(f"| {r['need']} | {r['derived']}: {', '.join(r['derived offers']) or '—'} | {r['cql']} | {r['verdict']} |")
    print("\nExtra identifications (offers of two atoms glued): " + ("; ".join(extra) if extra else "none") + ".")
    print("\nNot stated (a form CQL has no schema for): " + ("; ".join(res["unstated"]) or "none") + ".")
    print(f"\nStated, by the colimit, the shared vocabulary's kinds, a history rule or the store's front/back queries: {stated} of {total}.")
    for f in fus:
        if "front" in f["store"]:
            print(f"\nFollow-up: {f['bond']}: {STORE_CHECK}.")
            continue
        print(f"\nFollow-up: {f['bond']}: " + ("stated as a rule over history rows" if f["stated"] else
                                               "not stated; the pages do not declare:"))
        for x in f["lacks"] + [f["store"]["lacks"]]:
            print(f"- {x}")
        if f["histories"]:
            print(("Assumed (--assume-rows), " if f["lacks"] else "") + "checked by CQL: "
                  + "; ".join(f"{h}: {v}" for h, v in f["histories"].items()) + ".")
    if b["notes"]:
        print("\nNotes:\n" + "\n".join(f"- {x}" for x in b["notes"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
