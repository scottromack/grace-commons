#!/usr/bin/env python3
"""The ghost check: every invariant of an app and its atoms against the place in the built code that enforces it
(unit `build: the live app takes sharing`, step 2; Scott, 2026-12-08 3:06 PM Central, recalling the Mongo ghost render's
invariant-to-enforcer table). Any invariant with no enforcer fails the build.

    python3 tools/grace/ghost.py <render> [--out <table.md>]

<render> is the app's render (demos/todo). Its `.grace/pins.tsv` names the app page and each atom the render builds at
its pin; the page and each atom are read at their pins (git show), never as they stand, so the table is the build's.

The invariants:
- of each atom: every `Invariant N.M` rule of the atom's page at its pin;
- of the app: every labelled rule of the app page (App permission, App check, App answer, Bond instance).

The enforcers, each found in the built code, never assumed:
- `store key`: an invariant that two records never share a field, where the field is the key of the atom's table in its
  generated store (`<atom>/gen/<atom>_store.ts`): the store refuses a second record under a key, a commit's check
  failing (store.sdd, Database 2);
- `guard`: an invariant that two records in a state never share a field that is no key, or that a status never moves
  out of a state: each generated action that writes a record of that state compares the field or the status first;
- `copy`: an invariant that a field never changes: every record a generated action writes again carries the field
  copied from the record it read (`<field> : <record>.<field>`), never a new value;
- `no removal`: an invariant that the atom never deletes, removes or shrinks its records: no generated action writes a
  take-out or an erase of the atom's records;
- `stamp`: an invariant that a record carries an instant, or that one instant never precedes another: every write of
  the instant takes it from the call's one reading of the injected clock (`reads.now`), which the runner reads once per
  call and the store orders by commit (Execution Contract Logic confinement 10, 11);
- `answer`: an invariant on what an action answers, or what it rests on: the action's generated function, and its read
  plan, which reads the atom's own table alone;
- `read time`: an invariant that a lapse writes nothing and the effective status is computed at each read: no stored
  member of the status names the lapse, and the read computes it;
- `transaction`: an app rule the flow interpreter holds for one action (`app/app.ts`, its label in the flow
  `app/gen/*_flow.ts` or at the line that enforces it), each action one transaction through the runner;
- `host`, `deployment`: an app rule of the host or the deployment, at the place that declares it (`app/host.ts`,
  `runtime/runtime.ts`, `screen/serve.ts`, the Fly configs), by the rule's label or the Term it names.

An app rule whose subject names only actions of another module waits for that module's build and is listed apart, not
counted as unenforced. Standard library only, plus resolve.py's lexicon of an atom page.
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

RULE = re.compile(r"^ *((?:Invariant|App permission|App check|App answer|Bond instance) \d+(?:\.\d+)?): (.*)$", re.M)


def at_pin(path: str, commit: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), "show", f"{commit}:{path}"], capture_output=True, text=True, check=True).stdout


def camel(proj: str) -> str:
    return re.sub(r"_(.)", lambda m: m.group(1).upper(), proj)


def functions(src: str) -> dict[str, str]:
    """Each generated function's body, by name."""
    out, names = {}, [(m.start(), m.group(1)) for m in re.finditer(r"^export function (\w+) ", src, re.M)]
    for i, (at, name) in enumerate(names):
        out[name] = src[at:names[i + 1][0] if i + 1 < len(names) else len(src)]
    return out


def record_literals(body: str) -> list[tuple[str, str]]:
    """Each record literal a generated function builds: `const <name> = { ... };`, its name and text."""
    out = []
    for m in re.finditer(r"const (\w+) = \{", body):
        depth, i = 1, m.end()
        while depth and i < len(body):
            depth += (body[i] == "{") - (body[i] == "}")
            i += 1
        out.append((m.group(1), body[m.end():i - 1]))
    return out


def field_value(lit: str, field: str) -> str | None:
    """The text a record literal gives one field (to the next field at the literal's top level)."""
    m = re.search(rf"(?:^|\n)\s*{re.escape(field)} : ", lit)
    if not m:
        return None
    depth, i = 0, m.end()
    while i < len(lit):
        ch = lit[i]
        if ch in "({[":
            depth += 1
        elif ch in ")}]":
            if depth == 0:
                break
            depth -= 1
        elif ch == "," and depth == 0:
            break
        i += 1
    return lit[m.end():i].strip()


class Atom:
    def __init__(self, render: Path, name: str, path: str, commit: str):
        self.name, self.commit = name, commit
        self.text = at_pin(path, commit)
        tmp = Path(tempfile.mkdtemp()) / Path(path).name
        tmp.write_text(self.text, encoding="utf-8")
        self.lx = R.build_lexicon(tmp)
        u = name.replace("-", "_")
        self.service_path = render / name / "gen" / f"{u}_service.ts"
        self.store_path = render / name / "gen" / f"{u}_store.ts"
        self.service = self.service_path.read_text(encoding="utf-8")
        self.store = self.store_path.read_text(encoding="utf-8")
        self.fns = functions(self.service)
        tm = re.search(r"export const table[^=]*= (\{.*?\});\n", self.store)
        self.table = json.loads(tm.group(1))
        key = self.table["key"]
        self.key = key if isinstance(key, list) else [key]
        self.others = {}
        if (om := re.search(r"export const tables[^=]*= (\{.*?\});\n", self.store)):
            self.others = json.loads(om.group(1))
        self.rel = lambda p: str(p.relative_to(render.parent.parent)) if p.is_absolute() else str(p)

    def fields_named(self, words: str) -> list[str]:
        """The record's fields the words name, longest first, as the generated code spells them."""
        out = []
        words = re.sub(r"\bMUST(?: NOT)? \w+", "MUST", words)   # the verb after the modal names no field (`MUST NOT name`)
        for f in sorted(self.lx.fields, key=len, reverse=True):
            if re.search(rf"\b{re.escape(f)}s?\b", words) and not any(f in o for o in out):
                out.append(f)
        return [camel(self.lx.fields[f]) for f in out]

    def writers(self) -> dict[str, list[tuple[str, str]]]:
        """Each generated function that writes a record, with the record literals it builds."""
        out = {}
        for n, b in self.fns.items():
            if 'tag : "record"' in b:
                out[n] = record_literals(b)
        return out

    def where(self, fn: str | None = None) -> str:
        return f"{self.rel(self.service_path)}" + (f" `{fn}`" if fn else "")


def enforce_atom(a: Atom, label: str, text: str) -> tuple[str, str] | None:
    """The kind and place of the enforcer of one invariant, found in the generated code, or None."""
    t = re.sub(r"\s*\([^)]*\)\s*\.?$", "", text).rstrip(".")
    fields = a.fields_named(t)
    if not fields and re.search(r"\bAn instant\b|\binstants?\b|\bstamps?\b", t):
        # `An instant an assignment carries`: every instant field of the record
        fields = [c["field"] for c in a.table["columns"] if c["field"].endswith("At")]
    writers = a.writers()
    fresh = lambda v, l: v.startswith(("new", "successor")) or "reads.allocated" in l
    rewriters = {n: [(v, l) for v, l in lits if not fresh(v, l)] for n, lits in writers.items()}
    rewriters = {n: l for n, l in rewriters.items() if l}
    keys = {tuple(a.key): a.table["name"], **{tuple(t2["key"] if isinstance(t2["key"], list) else [t2["key"]]): t2["name"]
                                              for t2 in a.others.values()}}
    acts = re.findall(r"\[([A-Z][A-Za-z ]+)\]", t)
    fn_of = lambda x: R.snake(x) if hasattr(R, "snake") else x
    # store key: two records never share the key (or the key names one record, or resolves to exactly one)
    # store key, the commit's own wording: `the database MUST NOT commit a write recording a second <record> for one <field>
    # and one <field>` (Deletion Record Invariant 2.2): the fields the rule names are the table's key, so a second record
    # under the key fails the commit's check
    m2 = re.search(r"MUST NOT commit a write recording a second [a-z ]+? for one ([a-z ]+?)(?: and one ([a-z ]+?))?$", t)
    if m2:
        named = {camel(re.sub(r" ", "_", w)) for w in m2.groups() if w}
        for k, tname in keys.items():
            if named and named <= set(k):
                return "store key", f"{a.rel(a.store_path)} table `{tname}` key {list(k)} (a second record under the key fails the commit's check)"
    # signature: `The atom MUST NOT accept an input whose name EQUALS a field name of <the destroyed record> other than <A>
    # and <B>` (Deletion Record Invariant 3.2): every input of every action's read plan is a field of the atom's own
    # table, so the atom takes no input named for a field of the record it records the destruction of
    m3 = re.search(r"MUST NOT accept an input whose name EQUALS a field name of .+? other than ", t)
    if m3:
        own = {c["field"] for c in a.table["columns"]}
        ins = {i for m in re.finditer(r'\{"inputs": \[([^\]]*)\]', a.store_path.read_text()) for i in re.findall(r'"(\w+)"', m.group(1))}
        paging = {"windowStart", "windowEnd", "continuationKey"}   # the list read's own window and continuation, no record field
        if ins and ins <= own | paging | {"keyValues"}:
            return "signature", f"{a.rel(a.store_path)} (every action's read plan takes inputs that are fields of the atom's own table or the list read's window and continuation, {sorted(ins)}: no input is named for a field of the destroyed record)"
    if (re.search(r"MUST NOT share an? ", t) or re.search(r"MUST NOT name two|MUST NOT allocate", t) or "EXACTLY ONE" in t):
        other_keys = [c for c in [camel(re.sub(r" ", "_", w)) for w in re.findall(r"share an? ([a-z ]+?)$", t)] if c]
        # `Two favorites MUST NOT share a pair` (Favorite Invariant 1.1): a Term of the page naming the record's key
        # fields (Term pair: `the person reference and the item reference a favorite carries`) is that key
        for w in re.findall(r"share an? ([a-z ]+?)$", t):
            d = a.lx.terms.get(w) or ""
            named = [camel(a.lx.fields[f]) for f in a.lx.fields if re.search(rf"\bthe {re.escape(f)}\b", d)]
            if named and fields == []:
                fields = named
        for k, tname in keys.items():
            if (fields and set(fields) <= set(k)) or (len(fields) == 1 and fields[0] in k) or any(o in k for o in other_keys):
                return "store key", f"{a.rel(a.store_path)} table `{tname}` key {list(k)} (a second record under a key fails the commit's check)"
    if (re.search(r"MUST NOT share an? ", t) or "EXACTLY ONE" in t) and fields:
        # not the key: each writer of a record in the state compares the field first
        g = [n for n in writers if re.search(rf"equal \(r\.{fields[-1]}, ", a.fns[n]) or re.search(rf"\.{fields[-1]}\b", a.fns[n])
             and '"left"' in a.fns[n]]
        if g:
            return "guard", f"{a.where()} " + ", ".join(f"`{n}`" for n in g) + f" (each compares `{fields[-1]}` and refuses before it writes)"
    # no removal: no write takes a record out, erases it, or shrinks the set
    if re.search(r"MUST NOT (?:delete|remove|offer a removal|reduce)|MUST NOT shrink", t):
        outs = [n for n, b in a.fns.items() if 'tag : "takeOut"' in b or 'tag : "erase"' in b]
        if not outs:
            return "no removal", f"{a.where()} (no generated action writes a take-out or an erase)"
        return None
    # status: never moves out of a state, never to a state from a terminal one
    if re.search(r"status MUST NOT (?:change|move)|MUST NOT leave|MUST NOT stand in|MUST NOT reach two|MUST NOT carry two|"
                 r"MUST stand in \w+ once", t) or re.search(r"status MUST NOT", t):
        st = camel(a.lx.state_proj) if getattr(a.lx, "state_proj", None) else "status"
        g = [n for n, lits in rewriters.items() if any(field_value(l, st) for _, l in lits)]
        guarded = [n for n in g if re.search(rf"\.{st}, \(\{{", a.fns[n]) or re.search(rf"r\.{st}", a.fns[n])]
        if g and set(guarded) == set(g):
            return "guard", f"{a.where()} " + ", ".join(f"`{n}`" for n in guarded) + f" (each writes `{st}` only after comparing the record's `{st}`)"
    # copy: a field never changes, so every record written again copies it
    if re.search(r"MUST NOT change|MUST NOT reinterpret", t) and not rewriters:
        return "copy", f"{a.where()} (no generated action writes a record it read again: each record is written once, when made)"
    if re.search(r"MUST NOT change|MUST NOT reinterpret", t) and fields:
        bad, seen = [], 0
        for n, lits in writers.items():
            for var, lit in lits:
                for f in fields:
                    v = field_value(lit, f)
                    if v is None:
                        continue
                    seen += 1
                    # an instant set once from the clock, by an action that first compares the stored status (so it
                    # writes only from the one state the instant is unset in)
                    once = "reads.now" in v and f.endswith(("At", "Instant")) and re.search(r"\.status, \(\{", a.fns[n])
                    new = fresh(var, lit) or "allocated" in v or once
                    if not (re.fullmatch(rf"\w+\.{f}", v) or new or re.fullmatch(r"\w+", v)):
                        bad.append(f"{n}.{var}.{f} = {v[:40]}")
        if seen and not bad:
            return "copy", f"{a.where()} (every record a generated action writes copies {', '.join(f'`{f}`' for f in fields)} from the record it read, or sets it once when it creates the record)"
    # stamp: an instant comes from the call's one reading of the clock
    if re.search(r"MUST NOT PRECEDE|MUST carry an? [a-z ]*instant|MUST stamp|carry (?:a |an )?(?:revocation|expiry|creation) instant", t) and fields:
        bad, seen = [], 0
        for n, lits in writers.items():
            for var, lit in lits:
                for f in fields:
                    v = field_value(lit, f)
                    if v is None:
                        continue
                    seen += 1
                    if not ("reads.now" in v or re.fullmatch(rf"\w+\.{f}", v) or '"none"' in v or "instantPlus" in v
                            or re.fullmatch(r"\w+", v)):
                        bad.append(f"{n}.{f}")
        if seen and not bad:
            return "stamp", f"{a.where()} (every write of {', '.join(f'`{f}`' for f in fields)} takes the call's one reading of the injected clock, `reads.now`, or copies the stored one)"
    # a refusal the invariant names (`EVERY already-resolved answer`): the guards that answer it
    for ref in re.findall(r"\b([a-z]+(?:-[a-z]+)+) answer", t):
        tag = camel(ref.replace("-", "_"))
        g = [n for n, b in a.fns.items() if f'tag : "{tag}"' in b]
        if g:
            return "guard", f"{a.where()} " + ", ".join(f"`{n}`" for n in g) + f" (each answers `{ref}` from the stored status it compares)"
    # material never answered: no column of the table holds it (the atom keeps the verifier alone)
    if re.search(r"MUST NOT answer [a-z ]*material", t):
        if not [c for c in a.table["columns"] if "material" in c["field"].lower()]:
            return "store", f"{a.rel(a.store_path)} (no column of `{a.table['name']}` holds material; the seam derives the verifier)"
    # a read: the generated functions that write nothing
    if re.match(r"A read\b|An admitted read\b", t) or "AUTHORITATIVE FOR" in t:
        word = fields[0] if fields else None
        reads = [n for n, b in a.fns.items() if 'tag : "record"' not in b and (not word or word in b)]
        if reads:
            return "answer", f"{a.where()} " + ", ".join(f"`{n}`" for n in reads) + " (the reads, each answering from the atom's own records at one snapshot)"
    if not acts:   # an action named by its verb: `MUST NOT verify`, `merge two validate answers`, `verifications`
        acts = [n for n in a.fns if len(n) > 4 and re.search(
            rf"\b(?:{re.escape(n)}(?:s|ed)?|{re.escape(n[:-1] if n.endswith('y') else n)}(?:ied|ies|ication|ications))\b", t, re.I)]
    # answer: what an action answers or rests on
    if acts:
        fns = [n for x in acts for n in a.fns if n.lower().rstrip("_") == x.replace(" ", "").lower()]
        if fns:
            return "answer", f"{a.where()} " + ", ".join(f"`{n}`" for n in fns) + " (the generated function and its read plan, the atom's own table alone)"
    # carry: every record carries a field set when the record is made
    if re.search(r"MUST (?:carry|set|record|stand)", t) and fields:
        made = [n for n, lits in writers.items() if any(all(field_value(l, f) for f in fields) for _, l in lits)]
        if made:
            return "effect", f"{a.where()} " + ", ".join(f"`{n}`" for n in made) + f" (each record written carries {', '.join(f'`{f}`' for f in fields)})"
    # read time: a lapse writes nothing; the effective status is computed at each read
    if re.search(r"lapse|effective status|stored expired|expiry time stamp", t):
        members = next((c.get("members") for c in a.table["columns"] if c["field"] == "status"), []) or []
        if "expired" not in members and "lapsed" not in members:
            return "read time", f"{a.rel(a.store_path)} (the stored status holds no lapse member: {members}); the read computes the effective status"
    return None


# Words that put an app rule in a module of Shared Todo after sharing, where its text names no action of the build
# (the Status section's modules: sign in with a provider, your account, due dates and the completed view, AI members)
MODULE_WORDS = [
    (r"\bprovider\b", "social sign-in"),
    (r"\bagent\b|agents|agent key|key token|connector|bearer", "AI members"),
    (r"Deletion Record|account deleted|delete account", "your account"),
]


def labels_in(src: str) -> dict[str, int]:
    """Every rule label a source names, with its line, lists expanded: `App answer 2, 13, 14`, `App check 33 to App
    check 37`, `App permission 13 and 23`; a family named again in the list starts its own."""
    out: dict[str, int] = {}
    fam = r"(App permission|App check|App answer|Bond instance)"
    for m in re.finditer(rf"{fam} (\d+)", src):
        line = src[:m.start()].count("\n") + 1
        f, n = m.group(1), int(m.group(2))
        out.setdefault(f"{f} {n}", line)
        pos = m.end()
        while True:
            more = re.compile(r"(?:,| and|, and) (\d+)\b").match(src, pos)
            rng = re.compile(rf" to (?:{fam} )?(\d+)\b").match(src, pos)
            if rng and (rng.group(1) in (None, f)):
                for k in range(n, int(rng.group(2)) + 1):
                    out.setdefault(f"{f} {k}", line)
                pos = rng.end()
                continue
            if not more:
                break
            n = int(more.group(1))
            out.setdefault(f"{f} {n}", line)
            pos = more.end()
    return out


def app_rules(page: str) -> list[tuple[str, str]]:
    return [(m.group(1), m.group(2)) for m in RULE.finditer(page) if not m.group(1).startswith("Invariant")]


def enforce_app(label: str, text: str, module: set[str], all_actions: set[str], resolved: dict,
                code: dict[str, dict[str, int]]) -> tuple[str, str]:
    """The enforcer of one app rule, or `waits` where it names only other modules' actions or words."""
    named = {a for a in all_actions if re.search(rf"(?<![\w-]){re.escape(a)}(?![\w-])", text)}
    named = {a for a in named if not any(a != b and a in b for b in named)}
    if named and not (named & module):
        return "waits", "another module: " + ", ".join(sorted(named))
    if not (named & module):
        for pat, mod in MODULE_WORDS:
            if re.search(pat, text):
                return "waits", f"another module: {mod}"
    for path, labels in code.items():
        if label in labels:
            kind = ("host" if path.endswith(("host.ts", "serve.ts")) or "fly" in path else "deployment" if "runtime" in path
                    else "screen" if "screen" in path else "transaction")
            return kind, f"{path}:{labels[label]}"
    for pat, mod in MODULE_WORDS:   # a rule of a later module, on an action this build has (read list's due day)
        if re.search(pat, text):
            return "waits", f"another module: {mod}"
    r = resolved.get(label)
    if r and r.get("verdict") == "resolved" and set(r.get("actions") or []) & module:
        return "transaction", (f"demos/todo/app/gen/shared_todo_flow.ts (the form `{r['form']}` the resolver reads, lowered into the "
                               f"flow) run by demos/todo/app/app.ts, each action one transaction through store/runner.ts runApp")
    for path, labels in code.items():
        if label in labels:
            kind = ("host" if path.endswith(("host.ts", "serve.ts")) or "fly" in path else "deployment" if "runtime" in path
                    else "screen" if "screen" in path else "transaction")
            return kind, f"{path}:{labels[label]}"
    return "", ""


def main(argv: list[str]) -> int:
    render = Path(argv[1]).resolve()
    out = Path(argv[argv.index("--out") + 1]) if "--out" in argv else None
    pins = [l.split("\t") for l in (render / ".grace" / "pins.tsv").read_text().splitlines()[1:] if l.strip()]
    rows, bad, waits = [], [], []
    app_pin = next(p for p in pins if p[1].startswith("library/apps/"))
    built = [p for p in pins if p[1].startswith("library/atoms/") and (render / p[0] / "gen").is_dir()]
    # an atom AI-built where its form has no lowering yet (Calendar Time: `<atom>/<atom>.service.ts` under its .sdd, no
    # gen/): each invariant at the line of the piece that names its label, or, where it binds an action the piece does
    # not hold (its contract's Must not), waiting for the atom's lowering
    for name, path, commit, _sha in [p for p in pins if p[1].startswith("library/atoms/") and not (render / p[0] / "gen").is_dir()
                                     and (render / p[0] / f"{p[0]}.service.ts").is_file()]:
        src = (render / name / f"{name}.service.ts").read_text(encoding="utf-8")
        held = set(re.findall(r"^export function (\w+) ", src, re.M))
        for m in RULE.finditer(at_pin(path, commit)):
            if not m.group(1).startswith("Invariant"):
                continue
            hit = re.search(rf"\b{re.escape(m.group(1))}\b", src)
            acts = [a for a in re.findall(r"\[([A-Z][A-Za-z ]+)\]", m.group(2))]
            if hit:
                row = (f"{name} {m.group(1)}", m.group(2), "guard",
                       f"demos/todo/{name}/{name}.service.ts:{src[:hit.start()].count(chr(10)) + 1} (AI-built, {name}.sdd), "
                       f"each call one transaction through store/runner.ts")
            elif acts and not any(a[0].lower() + a[1:].replace(" ", "") in held for a in acts):
                waits.append((f"{name} {m.group(1)}", m.group(2), "waits",
                              f"the atom's lowering: {', '.join(acts)}, which no action of the app calls ({name}.sdd, Must not)"))
                continue
            else:
                row = (f"{name} {m.group(1)}", m.group(2), "", "")
                bad.append(row)
            rows.append(row)
    for name, path, commit, _sha in built:
        a = Atom(render, name, path, commit)
        tests = (render / name / "gen" / f"{name}.test.ts").read_text()
        for m in RULE.finditer(a.text):
            if not m.group(1).startswith("Invariant"):
                continue
            e = enforce_atom(a, m.group(1), m.group(2))
            if not e:
                # the atom's writing actions, each one transaction through the runner, where a generated Check of the
                # invariant holds over seeded sequences of every action on both stores
                n = m.group(1).split(" ")[1]
                ck = re.search(rf"// (Check [\d.]+): [^\n]*\(Invariant {re.escape(n)}\b", tests) or \
                     re.search(rf"// (Check [\d.]+): [^\n]*Invariant {re.escape(n)}\b", tests)
                if ck:
                    w = ", ".join(f"`{x}`" for x in a.writers()) or "its actions"
                    e = ("transaction", f"{a.where()} {w}, each one transaction through store/runner.ts; "
                                        f"{ck.group(1)} of {name}/gen/{name}.test.ts holds it over seeded sequences on both stores")
                elif re.search(rf"\bInvariant {re.escape(n)}\b[^\n]*\bhold for each call\b[^\n]*\bthe tests the operations "
                               rf"compile to test them\b", a.text):
                    # an invariant the page says holds per call, its Check retired (Ordering Invariant 2.1 and 2.2 since
                    # Final Critique 9: one app action may commit several calls on one sequence together): the generated
                    # case-row tests whose row's Effect cites it, each a call of one transaction
                    lines = a.text.splitlines()
                    cited = [i + 1 for i, ln in enumerate(lines) if ln.startswith("| [") and ln.count("|") >= 5
                             and re.search(rf"\bInvariant {re.escape(n)}\b", ln.rstrip().rstrip("|").rsplit("|", 1)[-1])]
                    hit = [r for r in cited if re.search(rf'^test\("case row {r}(?:\.\d+)?:', tests, re.M)]
                    if hit:
                        w = ", ".join(f"`{x}`" for x in a.writers()) or "its actions"
                        e = ("transaction", f"{a.where()} {w}, each one transaction through store/runner.ts; case row "
                                            f"{', '.join(map(str, hit))} of {name}/gen/{name}.test.ts tests it per call, "
                                            f"as the page says it holds")
            row = (f"{name} {m.group(1)}", m.group(2), *(e or ("", "")))
            rows.append(row)
            if not e:
                bad.append(row)
    page = at_pin(app_pin[1], app_pin[2])
    flow_file = next((render / "app" / "gen").glob("*_flow.ts"))
    flow = flow_file.read_text()
    fl = json.loads(flow.split("export const flows = ", 1)[1].split(" as const;")[0])
    module = set(fl)
    with tempfile.TemporaryDirectory() as td:
        pinned = Path(td) / "library" / "apps" / Path(app_pin[1]).parent.name / "index.md"
        pinned.parent.mkdir(parents=True)
        pinned.write_text(page, encoding="utf-8")
        all_actions = set(R.build_app_lexicon(ROOT / app_pin[1]).actions)
    pre = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(ROOT / app_pin[1])],
                         capture_output=True, text=True, check=True)
    resolved = {r["label"]: r for r in R.run_app(ROOT / app_pin[1], json.loads(pre.stdout))}
    code = {}
    # app/gen/shared_todo_owed.ts: the calls the bonds owe, printed from the bond lines, each naming the bond it keeps;
    # app/gen/shared_todo_service.ts: the printed steps, each naming the rules its moves make
    for p in ["app/app.ts", "app/gen/shared_todo_owed.ts", "app/gen/shared_todo_service.ts", "app/host.ts", "app/mail.ts", "screen/serve.ts", "screen/screen.tsx",
              "store/runner.ts"]:
        f = render / p
        if f.exists():
            code[f"demos/todo/{p}"] = labels_in(f.read_text())
    for label, text in app_rules(page):
        kind, where = enforce_app(label, text, module, all_actions, resolved, code)
        row = (f"app {label}", text, kind, where)
        if kind == "waits":
            waits.append(row)
        else:
            rows.append(row)
            if not kind:
                bad.append(row)
    lines = ["# Ghost table: every invariant against its enforcer",
             "",
             f"Generated by tools/grace/ghost.py from {app_pin[1]} at {app_pin[2]} and the atoms at their pins "
             f"({render.name}/.grace/pins.tsv), against the built code in demos/todo. Never edited.",
             "",
             f"Invariants: {len(rows)}; enforced: {len(rows) - len(bad)}; unenforced: {len(bad)}; app rules waiting for "
             f"another module: {len(waits)}.",
             "",
             "| Invariant | Rule | Enforcer | Where |", "|---|---|---|---|"]
    esc = lambda s: s.replace("|", "\\|")
    for r in rows:
        lines.append(f"| {r[0]} | {esc(r[1][:160])} | {r[2] or '**none**'} | {esc(r[3])} |")
    lines += ["", "## Waiting for another module", "", "| Rule | Text | Module |", "|---|---|---|"]
    for r in waits:
        lines.append(f"| {r[0]} | {esc(r[1][:160])} | {esc(r[3])} |")
    text = "\n".join(lines) + "\n"
    if out:
        out.write_text(text, encoding="utf-8")
    print(f"ghost: {len(rows)} invariants, {len(rows) - len(bad)} enforced, {len(bad)} unenforced; {len(waits)} app rules wait for another module")
    for r in bad:
        print(f"  unenforced: {r[0]}: {r[1][:120]}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
