#!/usr/bin/env python3
"""
Grace Commons - Recipe Generator (v0)

Reads each demo's source for its DECLARED atoms (`// Atom:` headers + the
`grace-commons/atoms/...md` spec path each module quotes), validates every spec
path against the canonical library, and flags label/path mismatches. A demo
that declares no atom and no app entity gets no recipe.

The library has no compositions since da67c463 (the compositions retire), so
the recipe infers none: it lists the atoms a demo declares and nothing above
them.

The point: an app-level claim ("Permissions powers this demo") becomes
falsifiable against the generated list. If the atoms aren't there, you can't
write the claim.

Usage:  python3 generate_recipe.py <repo_root> <out_dir>
"""

import sys, os, re, json, glob, datetime
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "grace"))
import layout  # noqa: E402  a demo quotes a spec by the path it had when the demo was built

SPEC_PATH_RE = re.compile(r'(?:\.\./)*(atoms/[A-Za-z0-9_\-/]+\.(?:md|idd))')
ATOM_HDR_RE  = re.compile(r'//\s*Atom:\s*(.+)')
NOT_ATOM_RE  = re.compile(r'Not a Grace Commons atom')
TITLE_RE     = re.compile(r'^title:\s*(.+)$', re.MULTILINE)
H1_RE        = re.compile(r'^#\s+(.+)$', re.MULTILINE)


def lib_title(repo, rel_path):
    full = os.path.join(repo, rel_path)
    if not os.path.isfile(full):
        return None
    txt = open(full, encoding="utf-8").read()
    if txt.startswith("---"):
        m = TITLE_RE.search(txt.split("---", 2)[1])
        if m:
            return m.group(1).strip()
    m = H1_RE.search(txt)
    if m:
        return re.sub(r'\{[^}]*\}', '', m.group(1)).strip()
    return os.path.splitext(os.path.basename(rel_path))[0]


def is_grounded(repo, rel_path):
    full = os.path.join(repo, rel_path)
    if not os.path.isfile(full):
        return False
    # the Status token is `done — YYYY-MM-DD` (pressure-testing.md, *What DONE means*)
    return bool(re.search(r'^## Status\s*\n\s*`done\b', open(full, encoding="utf-8").read(), re.M))


def domain_files(repo, app):
    for sub in ("domain", "src/domain"):
        d = os.path.join(repo, "demos", app, sub)
        if os.path.isdir(d):
            return sorted(glob.glob(os.path.join(d, "*.ts")))
    return []


def parse_app(repo, app, title_index):
    atom_paths, atom_labels, app_entities, warnings, missing_path = {}, {}, [], [], []
    for f in domain_files(repo, app):
        head = "\n".join(open(f, encoding="utf-8").read().splitlines()[:40])
        base = os.path.splitext(os.path.basename(f))[0]
        if NOT_ATOM_RE.search(head):
            app_entities.append(base); continue
        label_m = ATOM_HDR_RE.search(head)
        label = label_m.group(1).strip() if label_m else None
        found = [layout.new_path(m.group(1)) for m in SPEC_PATH_RE.finditer(head)]
        for p in found:
            atom_paths.setdefault(p, set()).add(base)
            atom_labels[p] = lib_title(repo, p) or label
        if label and found:
            # mismatch: none of the cited paths' titles match the declared label
            titles = [(lib_title(repo, p) or "").lower() for p in found]
            if not any(t and (t in label.lower() or label.lower() in t) for t in titles):
                exp = title_index.get(re.sub(r'\s*\(.*?\)', '', label).strip().lower())
                hint = f"; expected `{exp}`" if exp else ""
                warnings.append(f"{base}.ts: declares `// Atom: {label}` but cites "
                                f"{', '.join(found)} (title {', '.join(titles)}) - mismatch{hint}")
        if label and not found:
            warnings.append(f"{base}.ts: declares `// Atom: {label}` but cites no resolvable spec path")
    missing_path = [p for p in atom_paths if not os.path.isfile(os.path.join(repo, p))]
    return atom_paths, atom_labels, sorted(app_entities), warnings, missing_path


def main():
    repo = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    out  = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else "./recipe_out")
    os.makedirs(out, exist_ok=True)
    today = datetime.date.today().isoformat()

    atom_files = [os.path.relpath(p, repo) for p in glob.glob(os.path.join(repo, "library", "atoms", "**", "*.md"), recursive=True) + glob.glob(os.path.join(repo, "library", "atoms", "**", "*.idd"), recursive=True)
                  if os.path.basename(p).lower() not in ("readme.md", "index.md", "taxonomy.md")]
    title_index = {}
    for p in atom_files:
        t = lib_title(repo, p)
        if t:
            title_index[t.lower()] = p

    apps = sorted({os.path.basename(os.path.dirname(p))
                   for p in glob.glob(os.path.join(repo, "demos", "*", ""))})
    summary = [f"# Grace Commons - Demo Recipes (generated {today})", "",
               "_Atoms are authoritative: each is declared in the demo's code._", ""]

    for app in apps:
        atom_paths, atom_labels, app_entities, warnings, missing_path = parse_app(repo, app, title_index)
        lineage = "code-declared"
        app_atoms = set(atom_paths)

        if not app_atoms and not app_entities:
            continue

        recipe = {
            "app": f"demos/{app}", "generated": today, "lineage_source": lineage,
            "atoms": [{"name": atom_labels.get(p, lib_title(repo, p) or p), "spec": p,
                       "modules": sorted(atom_paths.get(p, [])), "grounded": is_grounded(repo, p)}
                      for p in sorted(app_atoms)],
            "app_specific_entities": app_entities,
            "spec_path_errors": missing_path, "warnings": warnings,
        }
        json.dump(recipe, open(os.path.join(out, f"{app}.recipe.json"), "w"), indent=2)

        L = [f"# {app} - Recipe", "",
             f"_Generated {today} by `tools/recipe/generate_recipe.py`. Do not hand-edit - regenerate._", "",
             f"**App:** `demos/{app}`   |   **Lineage source:** {lineage}", "",
             "## Atoms", ""]
        for a in recipe["atoms"]:
            g = "done" if a["grounded"] else "NOT DONE?"
            mods = (" - module(s): " + ", ".join(a["modules"])) if a["modules"] else ""
            L.append(f"- **{a['name']}** - `{a['spec']}` ({g}){mods}")
        if app_entities:
            L += ["", "## App-specific entities (NOT library atoms)", "", "- " + ", ".join(app_entities)]
        L += ["", "## Validation", "",
              f"- Spec-path references resolve to a library file: "
              f"{'ALL OK' if not missing_path else 'ERRORS: ' + ', '.join(missing_path)}"]
        if warnings:
            L.append("- **Warnings:**")
            for w in warnings:
                L.append(f"    - {w}")
        L.append("")
        open(os.path.join(out, f"{app}.MANIFEST.md"), "w").write("\n".join(L))

        summary += [f"## {app}  ({lineage})",
                    f"- atoms ({len(recipe['atoms'])}): " + ", ".join(a["name"] for a in recipe["atoms"]),
                    (f"- WARNINGS: {len(warnings)}" if warnings else "- warnings: none"), ""]

    open(os.path.join(out, "RECIPES_SUMMARY.md"), "w").write("\n".join(summary))
    print("\n".join(summary))
    print(f"Wrote per-app recipe.json + MANIFEST.md to {out}")


if __name__ == "__main__":
    main()
