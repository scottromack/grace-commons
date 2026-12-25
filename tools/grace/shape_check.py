#!/usr/bin/env python3
"""The shape check: what one atom's page still owes the final shape (unit `tooling: the shape check`; the council's
assets/the-rewrite.md, section 1, the final shape's changes, and stage A3). Its total over the library is the size of
stage D and the rewrite's one progress number.

    python3 tools/grace/shape_check.py library/atoms/task.idd [--json]   # one atom's findings; exit 1 when it has one
    python3 tools/grace/shape_check.py [--json]                          # every atom's total, by change, and the library's

It reads a page only through what exists and is a second reader of none:

- change 2 and 3, from shape_measure.py's line 7 (`settings`): a setting with no bound, or with no default; a setting
  said another way (`MAY supply`, `MUST supply`, a requirement naming two things); a bound that admits `unbounded` or
  another value meaning none or never; a rule conditioned on a setting's value.
- change 8, from shape_measure.py's line 3 (`twins`), run on every atom of library/atoms: each shape three or more atoms
  state that names this page and cites no home. Printed apart and counted apart: the lane chooses a home, a page's
  unit does not.
- change 9: each line of the page that names a retired composition. The names are the titles of the compositions git
  holds at da67c463^ (`library: the compositions retire`), never typed; a name a live page under library/ still carries
  as its title (`Shared Todo as an app`) names that page, not the composition, and is not read.
- change 11: each typed count, by the linter's N-typed-count (tools/linter/lint.py `typed_counts`), an advisory there.
- change 13, where the atom has demos/todo/<atom>/proof/printed: each rule tools/grace/rocq_statements.py states no
  statement for (shape_measure.py `rocq_refusals`, the generator alone; no Rocq runs) that no why line names, in the
  form how/spec-format.md gives: `NOTE: why <label>[, <label> and <label>] has no statement — <the reason>`. A rule
  unstated only because the printed code lacks a name (`the printed modules define no ...`) is printed apart, as
  waiting for stage F, and is no finding. Where the atom is not printed, one line says change 13 is not checked.

A setting the page requires (`The deployment MUST declare ...`) prints under its own heading and is not counted
(shape_measure.py, line 7). It stands beside the gate: tools/grace/check.py --gate does not call it. A unit of stage D
takes `shape_check.py <its page>` printing no finding outside the lists printed apart as a receipt.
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
sys.path.insert(0, str(HERE.parent / "linter"))
import shape_measure as sm  # noqa: E402
import lint  # noqa: E402

RETIRED_AT = "da67c463^"
CHANGES = (2, 3, 9, 11, 13)
WHY_LINE = re.compile(r"^NOTE: why (.+?) ha(?:s|ve) no statement —")
LABEL = re.compile(r"^(.*?\d+(?:\.\d+)*[a-z]?)\b")
STAGE_F = "the printed modules define no "


# --- what the check reads ----------------------------------------------------------------------------------------------

def atoms_of(root: Path) -> list[str]:
    return sorted(p.stem for p in [*(root / "library" / "atoms").glob("*.idd"), *(root / "library" / "atoms").glob("*.md")]
                  if p.name != "index.md")


def git(root: Path, *args: str) -> str:
    return subprocess.run(["git", "--no-optional-locks", *args], cwd=root, capture_output=True, text=True).stdout


def retired_compositions(root: Path, at: str = RETIRED_AT) -> list[str]:
    """The titles of the compositions git holds at `at`, but each a live page under library/ still takes as its title."""
    names = []
    for rel in git(root, "ls-tree", "--name-only", at, "library/compositions/").split():
        if not rel.endswith(".md") or rel.endswith((".hist.md", "README.md")):
            continue
        m = re.search(r"^title:\s*(.+?)\s*$", git(root, "show", f"{at}:{rel}"), re.M)
        if m:
            names.append(m[1])
    live = [m[1] for p in sorted((root / "library").rglob("*")) if p.suffix in (".md", ".idd")
            for m in [re.search(r"^title:\s*(.+?)\s*$", p.read_text(encoding="utf-8"), re.M)] if m]
    return sorted(n for n in names if not any(t.startswith(n) for t in live))


def why_labels(text: str) -> set[str]:
    """Every label a `NOTE: why <label> ... has no statement —` line names; `Operation 4 through 6` names each."""
    out: set[str] = set()
    for line in text.splitlines():
        m = WHY_LINE.match(line)
        if not m:
            continue
        for part in re.split(r",\s*|\s+and\s+", m[1]):
            r = re.fullmatch(r"(.+?) (\d+) through (\d+)", part.strip())
            if r:
                out |= {f"{r[1]} {n}" for n in range(int(r[2]), int(r[3]) + 1)}
            elif part.strip():
                out.add(part.strip())
    return out


def label_of(raw: str) -> str:
    """`Operation 48 [Move]` and `Identity 5, [Move]` are Operation 48 and Identity 5."""
    m = LABEL.match(raw.strip())
    return m[1] if m else raw.strip()


# --- one page ----------------------------------------------------------------------------------------------------------

def finding(change: int, what: str, line: int | None, label: str | None = None) -> dict:
    return {"change": change, "what": what, "line": line, "label": label}


def settings_findings(root: Path, slug: str, lines: dict[str, int]) -> tuple[list[dict], list[dict]]:
    s = sm.settings(root, [slug])
    out = []
    for r in s["rows"]:
        name = f"the {r['setting']} ({r['rule']})"
        if r["form"] == "another way":
            out.append(finding(2, f"a setting said another way, {r['why']}: {name}", r["line"], r["rule"]))
        if not r["bounds"]:
            out.append(finding(2, f"a setting with no bound: {name}", r["line"], r["rule"]))
        if not r["default"]:
            out.append(finding(2, f"a setting with no default: {name}", r["line"], r["rule"]))
        if r["none_value"]:
            out.append(finding(3, f"a bound that admits {r['none_value']}: {name}", r["line"], r["rule"]))
        for lab in r["switches"]:
            out.append(finding(3, f"a rule conditioned on the {r['setting']}'s value ({r['rule']})", lines.get(lab), lab))
    required = [finding(2, f"a required setting with no default: the {r['setting']} ({r['rule']})", r["line"], r["rule"])
                for r in s["required"] if not r["default"]]
    return out, required


def shapes_apart(slug: str, w: dict, lib: dict, lines: dict[str, int]) -> list[dict]:
    """One entry for each shape, at its first line on the page, naming every rule of the page that states it."""
    out = []
    for s in w["shared"]:
        if slug not in s["atoms"] or s["home"] or s["reason"]:
            continue
        labs = [lab for shp, lab, _ in lib[slug] if shp == s["shape"]]
        first = min((lines[x] for x in labs if x in lines), default=None)
        out.append(finding(8, f"{len(s['atoms'])} atoms state it, no home cited: {s['shape']}", first, ", ".join(labs)))
    return out


def statement_findings(root: Path, slug: str, text: str, lines: dict[str, int], run=sm.rocq_refusals) -> dict:
    printed = root / "demos" / "todo" / slug / "proof" / "printed"
    if not printed.is_dir():
        return {"printed": False, "findings": [], "stage_f": [], "error": None}
    js = run(root, slug, printed)
    if js.get("error"):
        return {"printed": True, "findings": [], "stage_f": [], "error": js["error"]}
    named = why_labels(text)
    seen: dict[str, str] = {}
    for u in sm.refusals_of(js):
        seen.setdefault(label_of(u["label"]), u["why"])
    found, waiting = [], []
    for lab, why in seen.items():
        if why.startswith(STAGE_F):
            waiting.append(finding(13, f"waits for stage F: {why}", lines.get(lab), lab))
        elif lab not in named:
            found.append(finding(13, f"no statement and no why line naming it: {why}", lines.get(lab), lab))
    waiting.sort(key=lambda f: f["line"] or 0)
    return {"printed": True, "findings": found, "stage_f": waiting, "error": None}


def check_page(root: Path, slug: str, lib: dict, w: dict, retired: list[str], run=sm.rocq_refusals) -> dict:
    page = sm.page_of(root, slug)
    text = page.read_text(encoding="utf-8")
    doc = sm.parse(page, root)
    lines = {r["label"]: r["line"] for r in doc["rules"]}
    found, required = settings_findings(root, slug, lines)
    for i, raw in enumerate(text.splitlines(), 1):
        taken: list[tuple[int, int]] = []     # the longest name first: Notification Fanout inside Preference-Aware ...
        for name in sorted(retired, key=len, reverse=True):
            for m in re.finditer(r"(?<![\w-])" + re.escape(name) + r"(?![\w-])", raw):
                if not any(a <= m.start() and m.end() <= b for a, b in taken):
                    taken.append(m.span())
                    found.append(finding(9, f"names the retired composition {name}", i))
                    break
    found += [finding(11, f.message, f.line) for f in lint.typed_counts(root, [page])]
    st = statement_findings(root, slug, text, lines, run)
    found += st["findings"]
    found.sort(key=lambda f: (f["change"], f["line"] or 0))
    return {"atom": slug, "page": str(page.relative_to(root)), "findings": found,
            "apart": {"shapes": shapes_apart(slug, w, lib, lines), "stage_f": st["stage_f"], "required": required},
            "printed": st["printed"], "statements_error": st["error"],
            "by_change": {c: sum(1 for f in found if f["change"] == c) for c in CHANGES}}


def check(root: Path = ROOT, slugs: list[str] | None = None, run=sm.rocq_refusals,
          retired: list[str] | None = None) -> dict:
    lib = sm.library_shapes(root)
    w = sm.twins(root, sorted(lib), sm.read_data(sm.DATA), lib=lib)
    retired = retired_compositions(root) if retired is None else retired
    pages = [check_page(root, s, lib, w, retired, run) for s in (slugs or atoms_of(root))]
    total = {c: sum(p["by_change"][c] for p in pages) for c in CHANGES}
    apart = {k: sum(len(p["apart"][k]) for p in pages) for k in ("shapes", "stage_f", "required")}
    return {"pages": pages, "by_change": total, "total": sum(total.values()), "apart": apart,
            "clean": [p["atom"] for p in pages if not p["findings"]], "retired": retired}


# --- the print ---------------------------------------------------------------------------------------------------------

def where(f: dict) -> str:
    return f"line {f['line']}" + (f", {f['label']}" if f["label"] else "") if f["line"] else (f["label"] or "the page")


def render_page(p: dict) -> list[str]:
    out = [f"{p['page']}: {len(p['findings'])} finding(s) the final shape owes; "
           + ", ".join(f"change {c} {n}" for c, n in p["by_change"].items())]
    for f in p["findings"]:
        out.append(f"   change {f['change']:<2} {where(f)}: {f['what']}")
    if not p["printed"]:
        out.append("   change 13 is not checked: the atom has no printed code (demos/todo/<atom>/proof/printed)")
    elif p["statements_error"]:
        out.append(f"   change 13 is not checked: rocq_statements.py stopped: {p['statements_error']}")
    heads = {"shapes": "Printed apart, the lane's (change 8): shapes three or more atoms state that name this page and "
                       "cite no home",
             "stage_f": "Printed apart, waiting for stage F (change 13): rules unstated only because the printed code "
                        "lacks a name",
             "required": "Printed apart, not counted (change 2): settings the page requires with no default"}
    for k, head in heads.items():
        if p["apart"][k]:
            out.append(f"   {head}: {len(p['apart'][k])}")
            for f in p["apart"][k]:
                out.append(f"      {where(f)}: {f['what']}")
    return out


def render_library(m: dict) -> list[str]:
    out = [f"The shape check over library/atoms: {len(m['pages'])} atoms, {m['total']} findings the final shape owes.",
           "   By change: " + ", ".join(f"change {c} {n}" for c, n in m["by_change"].items()),
           f"   Printed apart: change 8's shapes with no home {m['apart']['shapes']} (the lane's), change 13's rules "
           f"waiting for stage F {m['apart']['stage_f']}, required settings {m['apart']['required']} (not counted).",
           f"   Atoms with nothing found: {len(m['clean'])} ({', '.join(m['clean']) or 'none'})",
           f"   Retired names read from git at {RETIRED_AT}: {len(m['retired'])}", ""]
    for p in sorted(m["pages"], key=lambda p: (-len(p["findings"]), p["atom"])):
        out.append(f"   {p['atom']:<36} {len(p['findings']):3d}  ("
                   + ", ".join(f"{c}: {n}" for c, n in p["by_change"].items() if n)
                   + (")" if p["findings"] else "nothing)")
                   + f"; apart: shapes {len(p['apart']['shapes'])}, stage F {len(p['apart']['stage_f'])}, "
                     f"required {len(p['apart']['required'])}"
                   + ("" if p["printed"] else "; change 13 not checked (not printed)"))
    return out


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if not a.startswith("--")]
    slugs = [Path(a).stem for a in args] or None
    m = check(ROOT, slugs)
    if "--json" in argv:
        print(json.dumps(m["pages"][0] if slugs and len(slugs) == 1 else m, indent=1))
    elif slugs:
        for p in m["pages"]:
            print("\n".join(render_page(p)))
    else:
        print("\n".join(render_library(m)))
    return 1 if slugs and m["total"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
