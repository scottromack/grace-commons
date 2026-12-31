#!/usr/bin/env python3
"""Shared Todo's measure: the lines the unit `shape: Shared Todo and its twenty atoms at the final shape` is done by,
each read from the pages and the tools and none typed (unit `tooling: Shared Todo's measure`; the council's
assets/plan.md, *The measure*). Every landing of the unit prints it before and after.

    python3 tools/grace/measure.py [--json]          # the command (measure.py hands a call with no page here)
    python3 tools/grace/shape_measure.py [--json]    # the same

The twenty atoms are the links of the app page's `## Atoms` section, an atom used twice counted once. Each line prints
its target beside it, then `at target` or the gap. What the measure reads that no page says (the kind of each app rule,
the pairs the maintainer has ruled on, the shapes planning has ruled on by change 8 of the council's rewrite, the joining lines
that stay and why) is in tools/grace/shape-measure.txt, a judgment a reader made, never a count.

1. App rules by kind. Every rule the app page labels `App permission N`, `App check N` or `App answer N`, sorted by
   the kinds of shape-measure.txt; a rule on the page that no kind holds prints as unsorted. Target: SETTING only.
2. Statements, atom by atom. A statement is a `Definition <name> : Prop` of one of the five statement modules
   rocq_statements.py prints into demos/todo/<atom>/proof (<atom>_statements.v and _effect_, _answer_, _frame_ and
   _invariant_statements.v). A `Theorem` or `Lemma` of the folder's other files whose type is the statement, after
   any hypotheses (`H -> ...`), is its proof: proved by a form's name where the proof is a form's one tactic (`refusal_form.`, `call_form.`, ...),
   proved by a proof of its own otherwise; one whose type is `~ <statement>` shows it false; `Admitted` proves
   nothing. A statement with neither is open, whether or not QuickChick's generated checks (proof/checks) test it:
   a test is no proof, and the line says which atoms have them. Then rocq_statements.py is run on the page and the printed modules the
   folder holds, and each rule it states no statement for prints as a refusal, with its why. Target: open 0, false 0.
3. Twins and shared shapes. A rule's shape is its line with the atom's own nouns blanked: citations in parentheses and
   `PER ...` tails dropped, every `[Name]` one name, every Term the page defines and its title one noun, every number
   one number. The shapes more than half the library's atoms state are left out. A pair's score is the share of the
   two atoms' remaining rule lines whose shape the other atom states too. The threshold is the score of the fixture
   pair, Due Date and Scheduled Publish as they stood at 969ea0d4 (tools/grace/fixtures/twin-*.txt), against the
   library as it stands; Delegation and Registered Client is the pair it must not report. Every pair of the twenty at
   or above it with no ruling prints, side by side by shape. Then every shape three or more of the twenty state,
   where a line of it cites no home (`PER`, or a citation of the Execution Contract, Bonds or the Shared
   vocabulary) and no ruling keeps it. Target: 0 and 0.
4. Bonds and rules over time. The bond kinds are the rows of the Kind table of library/bonds.md. A kind is proved
   where a proof folder holds a file `bond_<kind>*.v` with a `Qed` and no `Admitted`. Rules over a run are the
   invariants rocq_statements.py reads as a history or a transition; clock rules are the twenty's rule lines that
   say WITHIN or until. Each is proved where a statement of its label is proved, else parked with what blocks it.
   Targets: 7 of 7 kinds; every rule over time proved or parked with its block named.
5. Pages read once on final text and grounded, of the twenty, the app and Bonds. Grounded: the Status says done.
   Read on final text: the last round the Status names was clean, and the page's rules are, label and text, the
   rules of the first commit after the round's freeze that touched the page (its settle). Target: every page.
6. Joining lines not printed from a page, by file (demos/todo/app/app.ts, connector.ts, oauth.ts, clients.ts and
   host.ts, and demos/todo/store/runner.ts). A code line is one neither blank nor a comment. A file under a `gen/` folder is printed. Every top-level declaration of a
   file the stays list does not name is joining lines not printed; a named one is the host's own, or outside every
   app action, stays and is printed with its reason. Target: 0, the stays named.
7. Settings. Each `The deployment MAY declare <setting>` rule of the twenty is a setting. Its default is stated
   where its Term's definition says what holds where a deployment declares none (or ir.py reads one). Its bounds
   are stated where the declaring rule says ONLY IF or cites Execution Contract Input 2 (caps, which Input 2
   bounds), another rule names the setting with MUST NOT declare or ONLY IF, its Term lists the values it may take,
   or its definition compares (no less than, no more than, EXCEEDS, at least, at most). Target: every setting with
   both. A setting said another way is a setting and a finding, not no setting (unit `tooling: the shape check`,
   step 3): `The deployment MAY supply <setting>`; `The deployment MUST supply <thing>` where the thing's Term says
   the deployment declares it (`the deployment's declared map`, `the duration the deployment declares`), which
   keeps out a capability such as now; and a `MAY declare` rule that names two things (`a material bound and the
   bound's measure`). A `The deployment MUST declare <thing>` rule whose thing's Term says so is a required
   setting: it prints under its own heading and is not counted. For each setting the measure also reads change 3's
   two tests (assets/the-rewrite.md, section 1), which shape_check.py prints: a bound that admits `unbounded` or
   another value meaning none or never, and a rule conditioned on the setting's value (`IF the holding rule EQUALS
   one-per-item THEN ...`; a bound on a set's members, `a member of the reaction set`, is no condition on its value).
9. The grammar's three locks (unit `tooling: the grammar's three locks are counted, and no page's count may rise`), the totals
   tools/grammar/locks.tsv holds over the atoms: rules whose printed sentence is not the written one; the code-bearing rules
   of a page with a printed proof folder that the statement printer leaves out, and those it leaves out with no reason; the
   words the English dictionary supplied. grammar.py's pretest fails a page whose count rose against the file. Target: none rises.
"""
from __future__ import annotations

import itertools
import json
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import ir  # noqa: E402
import spec_pages  # noqa: E402

APP = Path("library/apps/shared-todo/index.md")
BONDS = Path("library/bonds.md")
DATA = HERE / "shape-measure.txt"
FIXTURE_PAIR = (HERE / "fixtures" / "twin-due-date.txt", HERE / "fixtures" / "twin-scheduled-publish.txt")
MUST_NOT_PAIR = ("delegation", "registered-client")
JOIN_FILES = ("demos/todo/app/app.ts", "demos/todo/store/runner.ts", "demos/todo/app/connector.ts",
              "demos/todo/app/oauth.ts", "demos/todo/app/clients.ts", "demos/todo/app/host.ts")
FAMILY = {"permission": "P", "check": "C", "answer": "A"}
STATEMENT_MODULES = ("statements", "effect_statements", "answer_statements", "frame_statements",
                     "invariant_statements")
HOME = re.compile(r"\bPER\b|\((?:[^()]*\b)?(?:Execution Contract|Bonds|Shared vocabulary)\b")


def gap(have: int, want: int, more_is_better: bool = False) -> str:
    if (have >= want) if more_is_better else (have <= want):
        return "at target"
    return f"gap {abs(want - have)}"


# --- what the measure reads that no page says ----------------------------------------------------------------------

def read_data(path: Path = DATA) -> dict:
    out = {"kinds": {}, "pairs": {}, "shapes": {}, "stays": {}}
    sec = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line.startswith("## "):
            sec = line[3:].strip().lower()
            continue
        if not line or line.startswith("#"):
            continue
        if sec == "kinds":
            kind, _, labels = line.partition(":")
            for lab in labels.split():
                out["kinds"][lab] = kind.strip()
        elif sec == "ruled pairs":
            pair, _, why = line.partition(":")
            a, _, b = pair.partition("|")
            out["pairs"][frozenset((a.strip(), b.strip()))] = why.strip()
        elif sec == "ruled shapes":
            shape, _, why = line.rpartition(":")
            out["shapes"][shape.strip()] = why.strip()
        elif sec == "stays":
            head, _, why = line.partition(": ")
            file, _, decl = head.partition(" ")
            kind, _, reason = why.partition(" — ")
            out["stays"].setdefault(file, {})[decl.strip()] = (kind.strip(), reason.strip())
    return out


def twenty(root: Path) -> list[str]:
    text = (root / APP).read_text(encoding="utf-8")
    sec = text.split("\n## Atoms", 1)[1].split("\n## ", 1)[0]
    out: list[str] = []
    for slug in re.findall(r"\]\(\.\./\.\./atoms/([a-z0-9-]+)\.(?:idd|md)\)", sec):
        if slug not in out:
            out.append(slug)
    return out


def page_of(root: Path, slug: str) -> Path:
    p = root / "library" / "atoms" / f"{slug}.idd"
    return p if p.exists() else p.with_suffix(".md")


def parse(path: Path, root: Path) -> dict:
    return ir.parse(path, root)


# --- 1. app rules by kind -------------------------------------------------------------------------------------------

def app_rules(root: Path, data: dict) -> dict:
    text = (root / APP).read_text(encoding="utf-8")
    labels = []
    for fam, n in re.findall(r"^App (permission|check|answer) (\d+):", text, re.M):
        lab = f"{FAMILY[fam]}{n}"
        if lab not in labels:
            labels.append(lab)
    by: dict[str, list[str]] = defaultdict(list)
    unsorted = []
    for lab in labels:
        kind = data["kinds"].get(lab)
        (by[kind].append(lab) if kind else unsorted.append(lab))
    order = list(dict.fromkeys(data["kinds"].values()))
    rows = [{"kind": k, "rules": by.get(k, []), "target": "any" if k == "SETTING" else 0} for k in order]
    return {"total": len(labels), "rows": rows, "unsorted": unsorted,
            "gap": sum(len(r["rules"]) for r in rows if r["kind"] != "SETTING") + len(unsorted)}


# --- 2. statements ---------------------------------------------------------------------------------------------------

THEOREM = re.compile(r"^(?:Theorem|Lemma|Corollary)\s+(\w+)\s*:(.*?)Proof\.(.*?)\b(Qed|Defined|Admitted)\.",
                     re.M | re.S)


def proof_status(folder: Path, mod: str) -> dict:
    """Every statement of the folder's five modules, and what proves it, read from the folder's other files."""
    defs: list[str] = []
    for m in STATEMENT_MODULES:
        f = folder / f"{mod}_{m}.v"
        if f.exists():
            defs += re.findall(r"^Definition\s+(\w+)\s*:\s*Prop\b", f.read_text(encoding="utf-8"), re.M)
    known = set(defs)
    proved: dict[str, str] = {}
    false: set[str] = set()
    for f in sorted(folder.glob("*.v")):
        if any(f.name == f"{mod}_{m}.v" for m in STATEMENT_MODULES):
            continue
        for _, typ, body, end in THEOREM.findall(f.read_text(encoding="utf-8")):
            t = " ".join(typ.split()).rstrip(".").strip()
            m = re.fullmatch(r"(?:.*->\s*)?(~\s*)?(?:\w+\.)?(\w+)(?:\s+grace\.\w+\.\w+)*", t)  # hypotheses first, as Task's disproofs
            if not m or m[2] not in known or end == "Admitted":
                continue
            if m[1]:
                false.add(m[2])
            else:
                b = " ".join(body.split())
                proved[m[2]] = "form" if re.fullmatch(r"\w+_form\.", b) else "own"
    rows = {"generated": len(defs), "form": sum(1 for d in defs if proved.get(d) == "form" and d not in false),
            "own": sum(1 for d in defs if proved.get(d) == "own" and d not in false),
            "false": sorted(false), "open": [d for d in defs if d not in proved and d not in false]}
    return rows


def rocq_refusals(root: Path, slug: str, printed: Path) -> dict:
    r = subprocess.run([sys.executable, str(HERE / "rocq_statements.py"), str(page_of(root, slug)), str(printed),
                        "--json"], capture_output=True, text=True, cwd=root)
    if r.returncode != 0:
        return {"error": (r.stderr.strip().splitlines() or ["?"])[-1]}
    return json.loads(r.stdout)


def refusals_of(js: dict) -> list[dict]:
    out = []
    for k in ("unstated", "effects_unstated", "answers_unstated", "frames_unstated", "kept_unstated"):
        for u in js.get(k, []):
            out.append({"label": u["label"], "why": u["why"]})
    for o in js.get("others", []):
        out.append({"label": o["label"], "why": o.get("why") or f"no statement form for `{o['form']}`"})
    return out


def statements(root: Path, atoms: list[str], run=rocq_refusals) -> dict:
    rows = []
    for slug in atoms:
        folder = root / "demos" / "todo" / slug / "proof"
        mod = slug.replace("-", "_")
        if not (folder / f"{mod}_statements.v").exists():
            rows.append({"atom": slug, "none": True})
            continue
        st = proof_status(folder, mod)
        js = run(root, slug, folder / "printed")
        st.update({"atom": slug, "none": False, "refused": refusals_of(js), "error": js.get("error"),
                   "json": js, "quickchick": any((folder / "checks").glob("*_gen.v"))})
        rows.append(st)
    have = [r for r in rows if not r["none"]]
    tot = {k: sum(r[k] for r in have) for k in ("generated", "form", "own")}
    tot.update({k: sum(len(r[k]) for r in have) for k in ("false", "open", "refused")})
    tot["no statements"] = [r["atom"] for r in rows if r["none"]]
    return {"rows": rows, "total": tot}


# --- 3. twins and shared shapes --------------------------------------------------------------------------------------

def shape(text: str, nouns: list[str]) -> str:
    t = re.sub(r"\s*\((?:[^()]|\([^()]*\))*\)", "", text)
    t = re.sub(r"\bPER [^,;.]*", "", t)
    t = re.sub(r"\[[^\]]+\]", "[A]", t)
    for n in nouns:
        t = re.sub(r"(?i)\b" + re.escape(n) + r"s?\b", "N", t)
    t = re.sub(r"\d[\d,.]*", "#", t)
    return re.sub(r"\s+", " ", t).strip(" .").lower()


def shapes_of(doc: dict) -> list[tuple[str, str, str]]:
    """(shape, label, text) for every rule of the page, its own nouns blanked; a rule the IR reads from a signature
    (`implied`, GRACE-lang Closed vocabulary 36) is no line of the page."""
    nouns = sorted({t["name"] for t in doc["terms"] if t["name"]} | {doc["title"].lower()}, key=len, reverse=True)
    return [(shape(r["text"], nouns), r["label"], r["text"]) for r in doc["rules"] if not r.get("implied")]


def score(a: list[tuple], b: list[tuple], common: set[str]) -> float:
    sa = [s for s, _, _ in a if s not in common]
    sb = [s for s, _, _ in b if s not in common]
    seta, setb = set(sa), set(sb)
    same = sum(1 for s in sa if s in setb) + sum(1 for s in sb if s in seta)
    return same / max(1, len(sa) + len(sb))


def library_shapes(root: Path) -> dict[str, list[tuple]]:
    pages = sorted([*(root / "library" / "atoms").glob("*.idd"), *(root / "library" / "atoms").glob("*.md")])
    return {p.stem: shapes_of(parse(p, root)) for p in pages if p.name != "index.md"}


def twins(root: Path, atoms: list[str], data: dict, lib: dict | None = None,
          fixture: tuple[Path, Path] = FIXTURE_PAIR) -> dict:
    lib = lib if lib is not None else library_shapes(root)
    df = Counter(s for v in lib.values() for s in {x[0] for x in v})
    common = {s for s, n in df.items() if n > len(lib) / 2}
    fa, fb = (shapes_of(parse(p, root)) for p in fixture)
    threshold = score(fa, fb, common)
    must_not = score(lib[MUST_NOT_PAIR[0]], lib[MUST_NOT_PAIR[1]], common) if all(
        a in lib for a in MUST_NOT_PAIR) else None
    pairs = []
    for a, b in itertools.combinations([x for x in atoms if x in lib], 2):
        s = score(lib[a], lib[b], common)
        if s >= threshold:
            ruled = data["pairs"].get(frozenset((a, b)))
            sb = {x[0] for x in lib[b]}
            side = [(lab, txt, next(lb for sh, lb, _ in lib[b] if sh == shp))
                    for shp, lab, txt in lib[a] if shp in sb and shp not in common]
            pairs.append({"a": a, "b": b, "score": s, "ruled": ruled, "same": side})
    pairs.sort(key=lambda p: -p["score"])
    # shapes three or more of the twenty state
    where: dict[str, dict[str, list[tuple[str, str]]]] = defaultdict(lambda: defaultdict(list))
    for a in atoms:
        for shp, lab, txt in lib.get(a, []):
            where[shp][a].append((lab, txt))
    shared = []
    for shp, by in where.items():
        if len(by) < 3:
            continue
        lines = [x for v in by.values() for x in v]
        homed = all(HOME.search(txt) for _, txt in lines)
        reason = data["shapes"].get(shp)
        shared.append({"shape": shp, "atoms": sorted(by), "lines": len(lines), "home": homed, "reason": reason})
    shared.sort(key=lambda s: (-len(s["atoms"]), -s["lines"], s["shape"]))
    return {"threshold": threshold, "must_not": must_not, "pairs": pairs, "shared": shared,
            "open_pairs": [p for p in pairs if not p["ruled"]],
            "open_shapes": [s for s in shared if not s["home"] and not s["reason"]]}


# --- 4. bonds and rules over time ------------------------------------------------------------------------------------

def bond_kinds(root: Path) -> list[str]:
    text = spec_pages.text(root / BONDS)
    m = re.search(r"^\| Kind \|.*\n\|[-| ]+\|\n((?:\|.*\n)+)", text, re.M)
    return [row.split("|")[1].strip() for row in m[1].splitlines()] if m else []


def bond_proofs(root: Path, kinds: list[str]) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for k in kinds:
        stem = "bond_" + re.sub(r"[^a-z0-9]+", "_", k.lower()).strip("_")
        hits = []
        for f in sorted((root / "demos").glob(f"**/proof/{stem}*.v")):
            t = f.read_text(encoding="utf-8")
            if "Qed." in t and "Admitted." not in t:
                hits.append(str(f.relative_to(root)))
        out[k] = hits
    return out


def over_time(root: Path, atoms: list[str], st: dict) -> dict:
    run_rules, clock = [], []
    by_atom = {r["atom"]: r for r in st["rows"]}
    for a in atoms:
        r = by_atom.get(a, {})
        js = r.get("json") or {}
        proved_labels = set()
        for k in ("stated", "effects", "answers", "frames"):
            proved_labels |= set(js.get(k, []))
        for u in js.get("kept_unstated", []):
            if "(a history)" in u["why"] or "(a transition)" in u["why"]:
                run_rules.append({"atom": a, "label": u["label"], "kind": "history" if "history" in u["why"]
                                  else "transition", "proved": False,
                                  "block": "no statement form for a run of calls (`proof: the run form`)"})
        doc = parse(page_of(root, a), root)
        for rule in doc["rules"]:
            if re.search(r"\bWITHIN\b|\b[Uu]ntil\b|\bUNTIL\b", rule["text"]):
                deadline = "WITHIN" in rule["text"]
                clock.append({"atom": a, "label": rule["label"], "proved": False,
                              "block": ("a deadline needs the clock's readings and the host's scheduled legs in the "
                                        "run (parked after the first unit)") if deadline else
                              "no statement form reads what the render keeps or shows"})
    return {"run": run_rules, "clock": clock}


# --- 5. pages read once on final text and grounded -------------------------------------------------------------------

def status_of(text: str) -> tuple[str | None, str | None, bool]:
    """(status word, frozen-at commit of the last round, whether that round was clean)."""
    sec = text.split("\n## Status", 1)[1] if "\n## Status" in text else ""
    m = re.search(r"^status: (\w+)", sec, re.M) or re.search(r"^`(\w+)", sec.lstrip(), re.M)
    word = m[1] if m else None
    g = re.search(r"^last gate:(.*)$", sec, re.M)
    gate = g[1] if g else (re.search(r"The last round:(.*?)(?:\n|$)", sec) or [None, ""])[1]
    f = re.search(r"frozen at ([0-9a-f]{7,40})", gate or "")
    clean = bool(re.search(r"\bclean\b", gate or "")) and not re.search(r"foundational count [1-9]", gate or "")
    return word, (f[1] if f else None), clean


def git(root: Path, *args: str) -> str:
    return subprocess.run(["git", "--no-optional-locks", *args], cwd=root, capture_output=True, text=True).stdout


def rules_at(root: Path, rel: str, rev: str | None) -> list[tuple[str, str]]:
    if rev is None:
        path = root / rel
        return [(r["label"], r["text"]) for r in parse(path, root)["rules"]]
    text = git(root, "show", f"{rev}:{rel}")
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / Path(rel).name
        p.write_text(text, encoding="utf-8")
        return [(r["label"], r["text"]) for r in parse(p, root)["rules"]]


def pages_read(root: Path, atoms: list[str]) -> dict:
    pages = [str(page_of(root, a).relative_to(root)) for a in atoms] + [str(APP), str(BONDS)]
    rows = []
    for rel in pages:
        word, frozen, clean = status_of(spec_pages.text(root / rel))
        row = {"page": rel, "status": word, "frozen": frozen, "clean": clean, "grounded": word == "done",
               "final": False, "why": ""}
        if not frozen:
            row["why"] = "no round named in its Status"
        elif not clean:
            row["why"] = f"its last round (frozen at {frozen}) was not clean"
        else:
            after = git(root, "log", "--format=%H", "--reverse", f"{frozen}..HEAD", "--", rel).split()
            settle = after[0] if after else frozen
            try:
                row["final"] = rules_at(root, rel, settle) == rules_at(root, rel, None)
            except Exception as e:  # a page the reader cannot read at that commit
                row["why"] = f"its rules at {settle[:8]} cannot be read: {e}"
            if not row["final"] and not row["why"]:
                row["why"] = f"its rules changed after its last round's settle ({settle[:8]})"
        if not row["grounded"] and not row["why"]:
            row["why"] = f"status {word}"
        rows.append(row)
    return {"rows": rows, "read": [r["page"] for r in rows if r["grounded"] and r["final"]], "of": len(rows)}


# --- 6. joining lines not printed from a page ------------------------------------------------------------------------

DECL = re.compile(r"^(?:export\s+)?(?:declare\s+)?(?:async\s+)?(?:function\*?|const|let|var|class|type|interface|enum)"
                  r"\s+([A-Za-z_$][\w$]*)")
IMPORT = re.compile(r"^import\b.*?from\s+[\"']([^\"']+)[\"']", re.S)


def code_lines(lines: list[str]) -> list[int]:
    """The indexes of the lines that are neither blank nor a comment."""
    out, block = [], False
    for i, ln in enumerate(lines):
        s = ln.strip()
        if block:
            if "*/" in s:
                block = False
                s = s.split("*/", 1)[1].strip()
            else:
                continue
        if s.startswith("/*"):
            if "*/" not in s:
                block = True
            continue
        if not s or s.startswith("//"):
            continue
        out.append(i)
    return out


def declarations(text: str) -> list[tuple[str, int, int]]:
    """(name, first line index, end index) for every top-level declaration; an import is named `import <module>`."""
    lines = text.splitlines()
    starts = []
    for i, ln in enumerate(lines):
        if ln.startswith("import"):
            j = i
            while j < len(lines) and not re.search(r"from\s+[\"'][^\"']+[\"']|^import\s+[\"']", lines[j]):
                j += 1
            m = IMPORT.match("\n".join(lines[i:j + 1]))
            starts.append((f"import {m[1]}" if m else "import ?", i))
        else:
            m = DECL.match(ln)
            if m:
                starts.append((m[1], i))
    return [(n, s, starts[k + 1][1] if k + 1 < len(starts) else len(lines)) for k, (n, s) in enumerate(starts)]


def join_lines(root: Path, data: dict, files: tuple[str, ...] = JOIN_FILES) -> dict:
    rows = []
    for rel in files:
        path = root / rel
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        code = set(code_lines(lines))
        stays = data["stays"].get(rel, {})
        printed = "gen" in Path(rel).parts
        row = {"file": rel, "code": len(code), "printed": printed, "join": 0, "stays": [], "host": 0,
               "unknown": [], "decls": []}
        if printed:
            rows.append(row)
            continue
        if "*" in stays:
            kind, why = stays["*"]
            row["stays" if kind == "outside" else "host"] = ([{"decl": "*", "lines": len(code), "why": why}]
                                                             if kind == "outside" else len(code))
            rows.append(row)
            continue
        decls = declarations(text)
        covered = set()
        for name, s, e in decls:
            n = sum(1 for i in range(s, e) if i in code)
            covered |= set(range(s, e))
            kind, why = stays.get(name, ("join", ""))
            if kind == "host":
                row["host"] += n
            elif kind == "outside":
                row["stays"].append({"decl": name, "lines": n, "why": why})
            else:
                row["join"] += n
                row["decls"].append({"decl": name, "lines": n})
        loose = sum(1 for i in code if i not in covered)
        row["join"] += loose
        row["unknown"] = [d for d in stays if d != "*" and d not in {x[0] for x in decls}]
        rows.append(row)
    return {"rows": rows, "join": sum(r["join"] for r in rows),
            "stays": sum(x["lines"] for r in rows for x in (r["stays"] if isinstance(r["stays"], list) else []))}


# --- 7. settings -----------------------------------------------------------------------------------------------------

COMPARE = re.compile(r"\bno (?:less|more|fewer) than\b|\bEXCEEDS?\b|\bat (?:least|most)\b|\bbetween\b", re.I)


def setting_name(text: str) -> str | None:
    m = re.match(r"The deployment MAY declare (?:the |a |an )?(.+?)(?: PER\b| ONLY IF\b| per\b| \(|[;.]|$)", text)
    return m[1].strip() if m else None


OTHER_FORM = re.compile(r"The deployment (MAY supply|MUST supply|MUST declare) (?:the |a |an )?(.+?)"
                        r"(?: PER\b| ONLY IF\b| at the seam\b| per\b| for\b| with\b|[;,.(]|$)")
DECLARED = re.compile(r"\b(?:the|a) deployment(?:'s)? (?:declares|declared|declaration)\b|\bdeclared by the deployment\b",
                      re.I)
NONE_VALUE = re.compile(r"`(?:unbounded|never|none|infinite|forever|no-[a-z-]+)`|\bunbounded\b|\bno limit\b"
                        r"|\bwithout (?:a )?(?:limit|bound)\b", re.I)


def setting_form(text: str, terms: dict[str, str]) -> tuple[str, str, str] | None:
    """(the setting's name, its form, why it is said another way) for a rule that states a setting; None for one
    that does not. The form is `declare` (the one form), `another way` or `required`."""
    name = setting_name(text)
    if name:
        return (name, "another way", "names two things") if " and " in name else (name, "declare", "")
    m = OTHER_FORM.match(text)
    if not m:
        return None
    verb, name = m[1], m[2].strip()
    if verb == "MAY supply":
        return name, "another way", "`MAY supply`"
    if not DECLARED.search(terms.get(name.lower(), "")):
        return None                       # a capability the deployment supplies (now, its records), not a setting
    return (name, "another way", "`MUST supply`") if verb == "MUST supply" else (name, "required", "`MUST declare`")


def switches(doc: dict, name: str, rule: dict) -> list[str]:
    """The labels of the rules a setting's value conditions: `IF the holding rule EQUALS one-per-item THEN ...`."""
    test = re.compile(r"(?<!member of )\bthe " + re.escape(name) + r"\s+(?:EQUALS|DOES NOT EQUAL|IS NOT|IS)\b", re.I)
    out = []
    for x in doc["rules"]:
        if x is rule:
            continue
        for c in re.finditer(r"\b(?:IF|WHERE|WHEN|UNLESS)\b(.*?)(?:\bTHEN\b|$)", x["text"]):
            if test.search(c[1]) and x["label"] not in out:
                out.append(x["label"])
    return out


def settings(root: Path, atoms: list[str]) -> dict:
    rows = []
    for a in atoms:
        doc = parse(page_of(root, a), root)
        ir.carry(doc, root)
        terms = {t["name"].lower(): t["definition"] for t in doc["terms"] if t["name"]}
        read = {s["term"].lower(): s for s in doc.get("settings", [])}
        for r in doc["rules"]:
            said = setting_form(r["text"], terms)
            if not said:
                continue
            name, form, why = said
            key = name.lower()
            term = terms.get(key) or next((d for t, d in terms.items() if key.endswith(t) or t.endswith(key)), "")
            default = bool(read.get(key, {}).get("default")) or bool(re.search(
                r"where (?:a|the) deployment declares none|unless the deployment declares|if (?:a|the) deployment "
                r"declares none", term, re.I))
            others = [x["text"] for x in doc["rules"] if x is not r and re.search(re.escape(name), x["text"], re.I)]
            bounds = bool(re.search(r"\bONLY IF\b|Execution Contract Input 2\b", r["text"])) or bool(
                read.get(key, {}).get("values")) or bool(COMPARE.search(term)) or any(
                re.search(r"MUST NOT declare|ONLY IF", x) for x in others)
            none = NONE_VALUE.search(term + " " + r["text"])
            rows.append({"atom": a, "setting": name, "rule": r["label"], "line": r.get("line"), "default": default,
                         "bounds": bounds, "form": form, "why": why, "none_value": none[0] if none else None,
                         "switches": switches(doc, name, r)})
    counted = [r for r in rows if r["form"] != "required"]
    return {"rows": counted, "both": sum(1 for r in counted if r["form"] == "declare" and r["default"] and r["bounds"]),
            "another_way": sum(1 for r in counted if r["form"] == "another way"),
            "required": [r for r in rows if r["form"] == "required"]}


DECLARES = re.compile(r"The deployment (?:MAY|MUST) (?:declare|supply) (?:the |a |an )?(?:deployment's )?(.+?)"
                      r"(?: PER (?:the |a |an )?(.+?))?(?= PER\b| ONLY IF\b| at the seam\b|[,;.(]|$)")
WORD_NUM = {"zero": 0, "one": 1}
NONE_WORDS = re.compile(r"(?:none|never|unbounded|infinite|forever|no limit|no bound)", re.I)


def number(s: str) -> int | None:
    s = s.strip().lower()
    return WORD_NUM.get(s, int(s.replace(",", "")) if re.fullmatch(r"\d[\d,]*", s) else None)


def bound_of(text: str) -> tuple[str, object] | None:
    """The bound a setting's Term (or its rule) states, where it is numbers or a set of names: ("numbers", (low,
    low_is_open, high)) or ("names", {names}); None where it states neither."""
    m = re.match(r"\s*((?:`[^`]+`\s*\|\s*)+`[^`]+`)\s+—", text)
    if m:
        return "names", set(re.findall(r"`([^`]+)`", m.group(1)))
    lo = hi = None
    open_lo = False
    if (x := re.search(r"\b(zero|one|\d[\d,]*) or more\b", text)) or (x := re.search(
            r"\bno (?:less|fewer) than (zero|one|\d[\d,]*)\b|\bat least (zero|one|\d[\d,]*)\b", text)):
        lo = number(next(g for g in x.groups() if g))
    if (x := re.search(r"\bEXCEEDS (zero|one|\d[\d,]*)\b", text)):
        lo, open_lo = number(x.group(1)), True
    if (x := re.search(r"\bno more than (\d[\d,]*)\b|\bat most (\d[\d,]*)\b", text)):
        hi = number(next(g for g in x.groups() if g))
    return ("numbers", (lo, open_lo, hi)) if lo is not None or hi is not None else None


def settings_table(text: str) -> tuple[str, list[list[str]]] | None:
    """The app page's settings table, found by its three columns (Atom, Setting, Value): the prose above it and its
    rows, each three cells."""
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        cells = [c.strip().lower() for c in ln.strip().strip("|").split("|")]
        if cells == ["atom", "setting", "value"]:
            j, rows = i + 2, []
            while j < len(lines) and lines[j].startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            above = "\n".join(lines[max(0, i - 6):i])
            return above, rows
    return None


def app_settings(root: Path) -> dict:
    """The app's settings table (the rewrite's change 2, owed with stage E; unit `build: the join is printed in join.md's
    order`, step 7). Each row's atom is one the Atoms section lists, or the Execution Contract where the page's sentence
    above the table says it stands in the atom column; its setting is one that atom's page declares (`The deployment MAY
    declare <setting>`, MUST declare or supply; a setting declared PER a value names it, `<setting> of `<value>``); its
    value is inside the bound the declaring page states, where the bound is numbers or a set of names; and no value
    means none, never or unbounded (change 3). A row the tool cannot read is printed as not read, never passed."""
    text = (root / APP).read_text(encoding="utf-8")
    found = settings_table(text)
    if found is None:
        return {"rows": [], "findings": [], "not_read": [], "read": [], "unbound": [], "table": False}
    above, rows = found
    sec = text.split("\n## Atoms", 1)[1].split("\n## ", 1)[0] if "\n## Atoms" in text else ""
    named = {n.lower(): s for n, s in re.findall(r"\*\*\[([^\]]+)\]\(\.\./\.\./atoms/([a-z0-9-]+)\.(?:idd|md)\)\*\*", sec)}
    contract = bool(re.search(r"\bThe Execution Contract stands in the atom column\b", above + text))
    findings, not_read, read, unbound = [], [], [], []
    for cells in rows:
        if len(cells) != 3:
            not_read.append({"row": " | ".join(cells), "why": "not three cells"})
            continue
        atom, setting, value = cells
        where = f"{atom} | {setting}"
        if atom == "Execution Contract" and contract:
            ec = (root / "library" / "execution-contract.md").read_text(encoding="utf-8")
            stem = re.sub(r"s$", "", setting)
            if not re.search(rf"^\*\*[^*\n]*\b{re.escape(stem)}", ec, re.M | re.I):
                findings.append({"row": where, "why": f"no rule of the Execution Contract names the {setting}"})
            elif NONE_WORDS.fullmatch(value.strip("` ")):
                findings.append({"row": where, "why": f"the value {value} means none, never or unbounded"})
            else:
                unbound.append(where)
            continue
        slug = named.get(atom.lower())
        if slug is None:
            findings.append({"row": where, "why": f"{atom} is no atom the Atoms section lists"})
            continue
        doc = parse(page_of(root, slug), root)
        terms = {t["name"].lower(): t["definition"] for t in doc["terms"] if t["name"]}
        declared = {}
        for r in doc["rules"]:
            if (m := DECLARES.match(r["text"])):
                declared[m.group(1).strip().lower()] = (r, m.group(2))
        m = re.fullmatch(r"(.+?) of `([^`]+)`", setting)
        key = setting.lower() if setting.lower() in declared else (m.group(1).lower() if m else None)
        if key not in declared or (key != setting.lower() and not declared[key][1]):
            findings.append({"row": where, "why": f"no rule of {atom}'s page declares the {setting}"})
            continue
        if NONE_WORDS.fullmatch(value.strip("` ")):
            findings.append({"row": where, "why": f"the value {value} means none, never or unbounded"})
            continue
        rule = declared[key][0]
        b = bound_of(terms.get(key, "")) or bound_of(rule["text"])
        if b is None:
            unbound.append(where)    # no bound of numbers or names stated: the value is not held against one
            continue
        if b[0] == "numbers":
            v = re.fullmatch(r"(\d[\d,]*)(?: [a-z]+)?", value.strip())
            if not v:
                not_read.append({"row": where, "why": f"the value {value} is no number, and its bound is numbers"})
                continue
            n, (lo, open_lo, hi) = number(v.group(1)), b[1]
            if (lo is not None and (n <= lo if open_lo else n < lo)) or (hi is not None and n > hi):
                findings.append({"row": where, "why": f"the value {n} is outside the bound {atom}'s page states "
                                 f"({'above' if open_lo else 'from'} {lo}, to {hi})"})
                continue
        else:
            names = re.findall(r"`([^`]+)`", value)
            if not names or re.sub(r"`[^`]+`|,|\band\b|\s", "", value):
                not_read.append({"row": where, "why": f"the value {value} is no list of names, and its bound is names"})
                continue
            if (out := [x for x in names if x not in b[1]]):
                findings.append({"row": where, "why": f"{', '.join(out)} is none of the names {atom}'s page states"})
                continue
        read.append(where)
    return {"rows": rows, "findings": findings, "not_read": not_read, "read": read, "unbound": unbound, "table": True}


# --- the print -------------------------------------------------------------------------------------------------------

def grammar_locks(root: Path) -> dict:
    """The grammar's three locks, the totals over the atoms that tools/grammar/locks.tsv holds (unit `tooling: the grammar's three
    locks are counted, and no page's count may rise`): print back, said or listed, closed words. The file is printed by
    `python3 tools/grammar/locks.py write`, and grammar.py's pretest fails a page whose count rose against it."""
    sys.path.insert(0, str(root / "tools" / "grammar"))
    import locks
    return locks.totals(root)


def measure(root: Path = ROOT, data_path: Path = DATA) -> dict:
    data = read_data(data_path)
    atoms = twenty(root)
    st = statements(root, atoms)
    kinds = bond_kinds(root)
    return {"atoms": atoms, "rules": app_rules(root, data), "statements": st, "twins": twins(root, atoms, data),
            "bonds": {"kinds": kinds, "proofs": bond_proofs(root, kinds)}, "time": over_time(root, atoms, st),
            "pages": pages_read(root, atoms), "join": join_lines(root, data), "settings": settings(root, atoms),
            "app_settings": app_settings(root), "locks": grammar_locks(root)}


def render(m: dict) -> list[str]:
    out = [f"Shared Todo's measure: the app and its {len(m['atoms'])} atoms ({', '.join(m['atoms'])})", ""]
    r = m["rules"]
    out.append(f"1. App rules by kind: {r['total']} rules on the page. Target: SETTING only. "
               f"{gap(r['gap'], 0)} ({r['gap']} not SETTING)")
    for row in r["rows"]:
        tgt = "target any" if row["kind"] == "SETTING" else f"target 0, {gap(len(row['rules']), 0)}"
        out.append(f"   {row['kind']:<9} {len(row['rules']):3d}  ({tgt})  {' '.join(row['rules'])}")
    if r["unsorted"]:
        out.append(f"   unsorted  {len(r['unsorted']):3d}  (no kind in shape-measure.txt, a finding)  "
                   f"{' '.join(r['unsorted'])}")
    t = m["statements"]["total"]
    out += ["", f"2. Statements for the twenty atoms: {t['generated']} generated, {t['form']} proved by a form's name, "
            f"{t['own']} by a proof of its own, {t['false']} shown false, {t['open']} open; {t['refused']} rules "
            f"refused a statement. Target: open 0 ({gap(t['open'], 0)}), false 0 ({gap(t['false'], 0)}), "
            f"refused 0 ({gap(t['refused'], 0)})."]
    for row in m["statements"]["rows"]:
        if row["none"]:
            out.append(f"   {row['atom']:<18} no statements (no proof folder)")
            continue
        out.append(f"   {row['atom']:<18} {row['generated']:3d} generated, {row['form']:3d} by form, {row['own']:2d} "
                   f"own, {len(row['false'])} false, {len(row['open'])} open, {len(row['refused'])} refused"
                   + ("  (QuickChick's generated checks test it: tests, not proofs)" if row.get("quickchick") else "")
                   + (f"  (rocq_statements.py stopped: {row['error']})" if row.get("error") else ""))
        for f in row["false"]:
            out.append(f"      false: {f}")
        for o in row["open"]:
            out.append(f"      open: {o}")
        for u in row["refused"]:
            out.append(f"      refused: {u['label']}: {u['why']}")
    w = m["twins"]
    out += ["", f"3. Twins and shared shapes. Threshold: {w['threshold']:.0%}, the fixture pair Due Date and Scheduled "
            f"Publish (969ea0d4); Delegation and Registered Client score "
            f"{w['must_not']:.0%} and must fall under it"
            f" ({'it does' if w['must_not'] is not None and w['must_not'] < w['threshold'] else 'IT DOES NOT'}).",
            f"   Twin pairs of the twenty at or above it with no ruling: {len(w['open_pairs'])}. Target 0, "
            f"{gap(len(w['open_pairs']), 0)}."]
    for p in w["pairs"]:
        out.append(f"   {p['score']:.0%} {p['a']} and {p['b']}" + (f" (ruled: {p['ruled']})" if p["ruled"] else ""))
        for la, txt, lb in p["same"]:
            out.append(f"      {la} | {lb}: {txt}")
    out.append(f"   Shapes three or more of the twenty state: {len(w['shared'])}; with no home and no reason: "
               f"{len(w['open_shapes'])}. Target 0, {gap(len(w['open_shapes']), 0)}.")
    for s in w["open_shapes"]:
        out.append(f"      {len(s['atoms']):2d} atoms, {s['lines']:2d} lines: {s['shape']}  ({', '.join(s['atoms'])})")
    b = m["bonds"]
    proved = [k for k, v in b["proofs"].items() if v]
    tm = m["time"]
    out += ["", f"4. Bond kinds with one bond proved: {len(proved)} of {len(b['kinds'])}. Target {len(b['kinds'])}, "
            f"{gap(len(proved), len(b['kinds']), True)}."]
    for k, v in b["proofs"].items():
        out.append(f"   {k:<10} {'proved: ' + ', '.join(v) if v else 'no bond proof'}")
    for name, rows in (("Rules over a run", tm["run"]), ("Clock rules", tm["clock"])):
        n_proved = sum(1 for x in rows if x["proved"])
        unnamed = sum(1 for x in rows if not x["proved"] and not x["block"])
        out.append(f"   {name}: {len(rows)}, {n_proved} proved, {len(rows) - n_proved} parked; parked with no block "
                   f"named: {unnamed}. Target 0, {gap(unnamed, 0)}.")
        blocks = Counter(x["block"] for x in rows if not x["proved"])
        for blk, n in blocks.most_common():
            out.append(f"      {n:3d} parked: {blk}: " + ", ".join(
                f"{x['atom']} {x['label']}" for x in rows if x["block"] == blk))
    pg = m["pages"]
    out += ["", f"5. Pages read once on final text and grounded: {len(pg['read'])} of {pg['of']}. Target {pg['of']}, "
            f"{gap(len(pg['read']), pg['of'], True)}."]
    for row in pg["rows"]:
        ok = row["grounded"] and row["final"]
        out.append(f"   {'yes' if ok else 'no ':<3} {row['page']}" + ("" if ok else f": {row['why']}"))
    j = m["join"]
    out += ["", f"6. Joining lines not printed from a page: {j['join']}, by file. Target 0, {gap(j['join'], 0)}; "
            f"{j['stays']} more stay, named."]
    for row in j["rows"]:
        if row["printed"]:
            out.append(f"   {row['file']}: printed")
            continue
        out.append(f"   {row['file']}: {row['code']} code lines; {row['join']} joining lines not printed, "
                   f"{row['host']} the host's own")
        for x in row["stays"] if isinstance(row["stays"], list) else []:
            out.append(f"      stays, {x['lines']:3d} lines: {x['decl']}: {x['why']}")
        for d in row["unknown"]:
            out.append(f"      the stays list names {d}, which the file no longer declares (a finding)")
    s = m["settings"]
    out += ["", f"7. Settings of the twenty: {len(s['rows'])}; with bounds and a default stated: {s['both']}; said "
            f"another way: {s['another_way']}. Target {len(s['rows'])}, {gap(s['both'], len(s['rows']), True)}."]
    for row in s["rows"]:
        how = f", said another way ({row['why']})" if row["form"] == "another way" else ""
        out.append(f"   {row['atom']:<18} {row['setting']} ({row['rule']}): bounds {'yes' if row['bounds'] else 'no'}, "
                   f"default {'yes' if row['default'] else 'no'}{how}")
    if s["required"]:
        out.append(f"   Required settings (`MUST declare`), not counted: {len(s['required'])}")
        for row in s["required"]:
            out.append(f"   {row['atom']:<18} {row['setting']} ({row['rule']}): bounds "
                       f"{'yes' if row['bounds'] else 'no'}, default {'yes' if row['default'] else 'no'}")
    a = m.get("app_settings") or {}
    if a.get("table"):
        out.append(f"   The app's settings table: {len(a['rows'])} rows; {len(a['read'])} held inside their bound, "
                   f"{len(a['unbound'])} of a setting with no bound of numbers or names, {len(a['findings'])} findings, "
                   f"{len(a['not_read'])} not read")
        for f in a["findings"]:
            out.append(f"   finding: {f['row']}: {f['why']}")
        for f in a["not_read"]:
            out.append(f"   not read: {f['row']}: {f['why']}")
    else:
        out.append("   The app's settings table: none found by its three columns (Atom, Setting, Value)")
    k = m.get("locks") or {}
    if k.get("atoms"):
        out += ["", f"9. The grammar's three locks, over {k['atoms']} atoms ({k['rules']} rules; tools/grammar/locks.tsv). Target: none rises "
                    f"(the pretest fails a page whose count rose). Print back: {k['print back']} rules whose printed sentence is not the "
                    f"written one. Said or listed: {k['said or listed']} code-bearing rules the statement printer leaves out, over "
                    f"{k['atoms with a proof folder']} atoms with a proof folder, {k['silent']} with no reason given. Closed words: "
                    f"{k['closed words']} words the English dictionary supplied, counted a page at a time."]
    return out


def main(argv: list[str]) -> int:
    m = measure()
    if "--json" in argv:
        for row in m["statements"]["rows"]:
            row.pop("json", None)
        print(json.dumps(m, indent=1, default=lambda o: sorted(o) if isinstance(o, (set, frozenset)) else str(o)))
        return 0
    print("\n".join(render(m)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
