#!/usr/bin/env python3
"""Every atom printed and its rules stated, counted, with no app (unit `tooling: every atom printed and its rules
stated, counted, with no app`, 2026-12-24): the route the to-do app's fifteen proof folders took, run on any atom.
For each page it lowers the page to Hydra's terms (lower_types.py, lower_actions.py), prints them with Hydra's Rocq
coder as rocq-check.sh does, and states its rules with the statement generator (rocq_statements.py) alone. It compiles
nothing and runs no Rocq, and it writes nothing in the repository: every file goes to the work folder.

    python3 tools/grace/rocq_atoms.py <hydra> <run dir> [--work <dir>] [--json] [<atom>...]

<hydra>    the stock Hydra clone at the tag 0.18.2 (tools/grace/hydra-run.sh's pin); only its tag is read.
<run dir>  the run folder tools/grace/hydra-run.sh stood up, the one rocq-check.sh prints with; the driver
           (hydra-gen-head.ts.txt) is copied in under a name of this run's own and taken out after.
--work     where each atom's JSON, printed modules and statements go (default: a fresh temporary folder).
<atom>     a page's name under library/atoms (task, event-log, ...); default: every page there.

One print at a time. For each atom one row: lowered (yes, or the first refusal in the tool's own words: a crash's last
line, or lower_actions.py's first `stopped <Action> at <label>: <why>`), printed (yes, or the coder's first refusal),
the page's actions and how many have a function in the printed service module, and the rules the generator tried
(the rules of its five forms: refusals, effects, answers, frames, invariants kept) and how many it stated. Then the
totals, the refusals counted with the atoms each stops, and, for an atom with a proof folder
(demos/todo/<atom>/proof/printed), whether the printed modules are that folder's byte for byte, or why not.
`--json` prints the same as JSON.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import time
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import built_page  # noqa: E402
import resolve as R  # noqa: E402
import rocq_statements as RS  # noqa: E402
from lower_types import lower_camel  # noqa: E402

PY = [sys.executable, "-W", "ignore"]


def last_line(text: str) -> str:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return lines[-1] if lines else "no output"


def run(cmd: list[str], cwd: Path = ROOT) -> tuple[int, str, str]:
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def coder_refusal(out: str) -> str:
    """The coder's first error line in its own words."""
    for ln in out.splitlines():
        if re.search(r"error|Error|fail|Fail|cannot|Cannot|unbound|Unbound", ln):
            return ln.strip()
    return last_line(out)


def lowering(page: Path, json_dir: Path) -> dict:
    """lower_types.py then lower_actions.py: lowered (yes or the first refusal), the actions lowered and stopped."""
    r = {"lowered": "yes", "actions": [], "lowered_actions": [], "stops": []}
    for tool in ("lower_types.py", "lower_actions.py"):
        rc, out, err = run(PY + [str(HERE / tool), str(page), str(json_dir)])
        if rc:
            r["lowered"] = f"{tool}: {last_line(err)}"
            try:
                r["actions"] = list(R.build_lexicon(page).actions)
            except Exception:  # noqa: BLE001 - the page's actions are then unknown, said by an empty list
                pass
            return r
    for ln in out.splitlines():
        if m := re.match(r"lowered (.+): \d+ parts$", ln):
            r["lowered_actions"].append(m.group(1))
        elif m := re.match(r"stopped (.+?) at ([^:]+): (.*)$", ln):
            r["stops"].append({"action": m.group(1), "label": m.group(2), "why": m.group(3)})
    r["actions"] = r["lowered_actions"] + [s["action"] for s in r["stops"]]
    if r["stops"]:
        s = r["stops"][0]
        r["lowered"] = f"stopped {s['action']} at {s['label']}: {s['why']}"
    return r


def printing(run_dir: Path, driver: Path, json_dir: Path, out: Path) -> tuple[str, Path]:
    rc, so, se = run(["npx", "tsx", driver.name, "--target", "rocq", "--json-dir", str(json_dir), "--output", str(out)],
                     cwd=run_dir)
    printed = out / "src" / "main" / "rocq"
    if rc or not any(printed.glob("grace/*.v")):
        return coder_refusal(se + "\n" + so), printed
    return "yes", printed


def printed_actions(printed: Path, atom: str, actions: list[str]) -> list[str]:
    f = printed / "grace" / f"{atom.replace('-', '_')}_service.v"
    defs = set(re.findall(r"^Definition (\w+) ", f.read_text(encoding="utf-8"), re.M)) if f.is_file() else set()
    # the coder escapes a name Rocq reserves with a trailing underscore (Favorite's List: `Definition list_`)
    return [a for a in actions if lower_camel(a) in defs or lower_camel(a) + "_" in defs]


def stating(page: Path, pre: dict, printed: Path, out: Path) -> dict:
    """The generator alone, as rocq_statements.py's main runs it, its five modules written to <out>; per form, the
    rules tried and the rules stated (a rule may give several statements), and the reasons the rest were not."""
    pr = RS.Printer(page, pre, printed)
    stmts, un = pr.run()
    eff, eff_un = pr.run_effects()
    ans, ans_un = pr.run_form(pr.answers, pr.answer_statement)
    nots, nots_un = pr.run_form(pr.nots, pr.frame_statement)
    inv = RS.Invariants(pr)
    kept, kept_un = inv.run({n for s in ans for n in s.owed})
    out.mkdir(parents=True, exist_ok=True)
    for name, text in ((f"{pr.atom}_statements", pr.module(stmts)), (f"{pr.atom}_effect_statements", pr.module(eff, RS.EFFECT)),
                       (f"{pr.atom}_answer_statements", pr.module(ans, RS.ANSWER)),
                       (f"{pr.atom}_frame_statements", pr.module(nots, RS.FRAME)),
                       (f"{pr.atom}_invariant_statements", inv.module(kept))):
        (out / f"{name}.v").write_text(text, encoding="utf-8")
    def base(label: str) -> str:  # a statement's label carries its action or its arm: `Operation 48 [Add]`
        return re.sub(r"(?: \([^)]*\)| \[[^\]]*\])+$", "", label)

    def form(rules: list, st: list, us: list) -> tuple[int, set[str], list]:
        """A rule is stated when it gave a statement and no part of it went unstated."""
        labels = {r.label if isinstance(r, RS.Rule) else r["label"] for r in rules} if rules is not None else \
            {base(s.label) for s in st} | {base(u["label"]) for u in us}
        return len(labels), ({base(s.label) for s in st} & labels) - {base(u["label"]) for u in us}, us

    forms = {"refusal": form(pr.rules, stmts, un), "effect": form(pr.effects, eff, eff_un),
             "answer": form(pr.answers, ans, ans_un), "frame": form(pr.nots, nots, nots_un),
             "invariant": form(None, kept, kept_un)}
    return {"by_form": {f: {"tried": t, "stated": len(s)} for f, (t, s, _) in forms.items()},
            "tried": sum(t for t, _, _ in forms.values()), "stated": sum(len(s) for _, s, _ in forms.values()),
            "statements": len(stmts) + len(eff) + len(ans) + len(nots) + len(kept),
            "other_forms": len(pr.others),
            "unstated": [{"label": u["label"], "why": u["why"]} for _, _, us in forms.values() for u in us]}


def against_proof(atom: str, printed: Path) -> dict | None:
    """For an atom with a proof folder: its printed modules against that folder's, where the page has not changed
    since the folder's pin (built_page.pin with proof: its pin.txt, else its demo's spec)."""
    folder = ROOT / "demos" / "todo" / atom / "proof" / "printed" / "grace"
    if not folder.is_dir():
        return None
    try:
        rel, sha = built_page.pin(atom, ROOT, proof=True)
        changed = built_page.ahead(atom, ROOT, proof=True) is not None
        pin = sha
    except (SystemExit, OSError):  # no pin.txt and no demo spec (Favorite): the commit that last wrote the folder
        sha = run(["git", "log", "-1", "--format=%h", "--", str(folder.parent)])[1].strip()
        changed = run(["git", "diff", "--quiet", sha, "--", f"library/atoms/{atom}.idd"])[0] != 0
        pin = f"none; the folder's last commit {sha}"
    rc, out, _ = run(["diff", "-r", str(printed / "grace"), str(folder)])
    files = sorted({m.group(1) for m in re.finditer(r"^(?:diff -r \S+/|Only in \S+: )(\S+\.v)", out, re.M)})
    return {"pin": pin, "page_changed": changed, "same": rc == 0, "files_differing": files}


def one(atom: str, hydra_run: tuple[Path, Path], work: Path) -> dict:
    start = time.time()
    page = ROOT / "library" / "atoms" / f"{atom}.idd"
    w = work / atom
    json_dir, row = w / "json", {"atom": atom}
    json_dir.mkdir(parents=True, exist_ok=True)
    rc, out, err = run(PY + [str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)])
    pre = json.loads(out) if rc == 0 else None
    if pre is None:
        row.update(lowered=f"grammar.py pretest: {last_line(err)}", actions=[], lowered_actions=[], stops=[])
    else:
        row.update(lowering(page, json_dir))
    row["printed"], printed = "not run: not lowered", w / "printed" / "src" / "main" / "rocq"
    can_print = row["lowered"] == "yes" or row["lowered"].startswith("stopped ")
    if can_print:
        row["printed"], printed = printing(*hydra_run, json_dir, w / "printed")
    row["printed_actions"] = printed_actions(printed, atom, row["actions"]) if row["printed"] == "yes" else []
    row["tried"] = row["stated"] = None
    if pre is None or row["printed"] != "yes":
        row["stating"] = "not run: not printed"
    elif not row["printed_actions"]:  # the generator reads the service module, which holds no function
        row["stating"] = "not run: no action printed"
    else:
        try:
            row.update(stating(page, pre, printed, w / "statements"))
        except (Exception, SystemExit) as e:  # noqa: BLE001 - the generator's refusal, in its own words
            said = str(e) if isinstance(e, SystemExit) else f"{type(e).__name__}: {e}"
            row["stating"] = "rocq_statements.py: " + said.replace(str(printed), "<printed>")
    if row["printed"] == "yes":
        row["proof_folder"] = against_proof(atom, printed)
    row["whole"] = (row["lowered"] == "yes" and row["printed"] == "yes"
                    and len(row["printed_actions"]) == len(row["actions"]) and row["tried"] == row["stated"])
    row["seconds"] = round(time.time() - start, 1)
    return row


def refusals(rows: list[dict]) -> list[tuple[str, list[str]]]:
    """Every refusal, a crash's or a stop's or an unstated rule's, read as its words with the page's own names left
    out (a quoted phrase, an action or a printed name), with the atoms it stops, most atoms first."""
    by: dict[str, set[str]] = defaultdict(set)

    def key(t: str) -> str:
        t = re.sub(r"'[^']*'|\"[^\"]*\"|`[^`]*`", "'…'", t)
        return re.sub(r"\bgrace\.[\w.]+", "grace.…", t)

    for r in rows:
        for t in [r["lowered"]] * (not r["lowered"].startswith(("yes", "stopped "))) \
                + [s["why"] for s in r["stops"]] + [r["printed"]] * (r["printed"] not in ("yes", "not run: not lowered")) \
                + [r.get("stating", "")] * (r.get("stating", "not run").startswith("rocq_statements.py")) + [u["why"] for u in r.get("unstated", [])]:
            by[key(t)].add(r["atom"])
    return sorted(((k, sorted(v)) for k, v in by.items()), key=lambda kv: (-len(kv[1]), kv[0]))


def totals(rows: list[dict]) -> dict:
    return {"atoms": len(rows), "whole": sum(r["whole"] for r in rows),
            "lowered": sum(r["lowered"] == "yes" for r in rows), "printed": sum(r["printed"] == "yes" for r in rows),
            "actions": sum(len(r["actions"]) for r in rows), "actions_printed": sum(len(r["printed_actions"]) for r in rows),
            "rules_tried": sum(r["tried"] or 0 for r in rows), "rules_stated": sum(r["stated"] or 0 for r in rows),
            "statements": sum(r.get("statements", 0) for r in rows), "atoms_stated": sum(r["tried"] is not None for r in rows)}


def table(rows: list[dict], t: dict) -> str:
    cell = lambda s: s.replace("|", "\\|")  # noqa: E731
    out = ["| atom | lowered | printed | actions printed | rules stated |", "|---|---|---|---|---|"]
    for r in rows:
        rules = f"{r['stated']} of {r['tried']}" if r["tried"] is not None else cell(r.get("stating", "not run"))
        out.append(f"| {r['atom']} | {cell(r['lowered'])} | {cell(r['printed'])} | "
                   f"{len(r['printed_actions'])} of {len(r['actions'])} | {rules} |")
    out += ["", f"Atoms whole from page to stated claims: {t['whole']} of {t['atoms']} (lowered whole {t['lowered']}, "
                f"printed {t['printed']}).",
            f"Actions printed: {t['actions_printed']} of {t['actions']}.",
            f"Rules stated: {t['rules_stated']} of {t['rules_tried']} tried ({t['statements']} statements), on the "
            f"{t['atoms_stated']} atoms the generator ran on (an atom with no action printed gives it nothing to read)."]
    return "\n".join(out)


def main(argv: list[str]) -> int:
    args = argv[1:]
    as_json = "--json" in args
    work = Path(args[args.index("--work") + 1]) if "--work" in args else Path(tempfile.mkdtemp(prefix="rocq-atoms-"))
    pos = [a for i, a in enumerate(args) if a != "--json" and a != "--work" and (i == 0 or args[i - 1] != "--work")]
    if len(pos) < 2:
        print(__doc__)
        return 2
    hydra, run_dir = Path(pos[0]).resolve(), Path(pos[1]).resolve()
    tag = subprocess.run(["git", "-C", str(hydra), "describe", "--tags", "--exact-match", "HEAD"],
                         capture_output=True, text=True).stdout.strip()
    if tag != "0.18.2":
        print(f"rocq_atoms: {hydra} is not at the tag 0.18.2", file=sys.stderr)
        return 2
    atoms = pos[2:] or sorted(p.stem for p in (ROOT / "library" / "atoms").glob("*.idd"))
    work.mkdir(parents=True, exist_ok=True)
    driver = run_dir / f".rocq-atoms-gen-{os.getpid()}.ts"
    driver.write_text((HERE / "hydra-gen-head.ts.txt").read_text(encoding="utf-8"), encoding="utf-8")
    try:
        rows = []
        for a in atoms:
            rows.append(one(a, (run_dir, driver), work))
            if not as_json:
                print(f"rocq_atoms: {a}: {rows[-1]['seconds']} s", file=sys.stderr)
    finally:
        driver.unlink(missing_ok=True)
    t = totals(rows)
    refs = refusals(rows)
    if as_json:
        print(json.dumps({"work": str(work), "totals": t, "atoms": rows,
                          "refusals": [{"refusal": k, "atoms": v} for k, v in refs]}, indent=1))
        return 0
    print(table(rows, t))
    print("\nThe refusals, most atoms first:")
    for k, v in refs[:10]:
        print(f"- {len(v)} atoms: {k} ({', '.join(v)})")
    proofs = [r for r in rows if r.get("proof_folder")]
    if proofs:
        print("\nAgainst the proof folders:")
        for r in proofs:
            p = r["proof_folder"]
            print(f"- {r['atom']}: " + ("the same, byte for byte" if p["same"] else
                  f"differs in {', '.join(p['files_differing']) or 'its files'}") +
                  f"; the page {'has changed' if p['page_changed'] else 'has not changed'} since the pin {p['pin']}")
    print(f"\nrocq_atoms: work folder {work}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
