#!/usr/bin/env python3
"""The measure of a build by form (unit `build: Task lowers by form`, step 6), with no AI.

    python3 tools/grace/measure.py library/atoms/task.idd <hydra-ts dir> [--jobs N] [--json <file>]

For each code-bearing rule (resolve.py's kind `code`), it asks two things:

1. Does it lower by form? It does where the resolver resolves it and group.py gives it a role in every action its
   subject names; a rule the resolver stops on, or that stands in an action's `stopped`, does not.
2. Do its tests bite? A knockout: the rule is taken out of every action's group, the atom is lowered again through
   Hydra, and the tests generated from the unchanged page run against it. The outcomes:
   - `bites`: one or more tests fail, named;
   - `same code`: the lowering without it is byte-identical, so another rule's lowering carries what it says
     (the docstring's "decide its other conjuncts", a frame another rule's form already gives);
   - `untested`: the code changes and every test still passes, which is a gap in the generated tests;
   - `load-bearing`: the lowering refuses the action without it (lower_actions.py's `stopped` line, named): the
     rule's form is required to build the action at all, so no build without it exists to run the tests on;
   - `stops`: the lowering or Hydra fails outright (named with the error's last line).
   The runtime pieces (the AI-built rt.*) the removed lines call are listed per rule, so a rule that lowers by form
   around an AI-built predicate is counted apart.

A rule lowers by form with its tests passing when (1) holds, the whole suite passes on the built atom, and its
knockout bites, is `load-bearing` or is `same code`; the strict share counts only `bites`. `untested` and `stops`
are listed for review, never folded into either share.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
ROLES = ("bind", "guard", "effect", "answer", "frame")


def knock_lower(page: str, json_dir: str, label: str) -> int:
    """In a child process: lower_types + lower_actions with `label` taken out of every action's group."""
    import group as G
    import lower_actions as L
    orig = G.group

    def without(p, pt):
        out = orig(p, pt)
        for g in out.values():
            for k in ROLES:
                g[k] = [x for x in g[k] if x["label"] != label]
        return out

    G.group = without
    subprocess.run([sys.executable, str(HERE / "lower_types.py"), page, json_dir], check=True, capture_output=True)
    return L.main(["lower_actions.py", page, json_dir])


def shim(src: Path) -> None:
    shims = set()
    for f in src.glob("*.ts"):
        for m in re.finditer(r'from "\./(core/[^"]+)\.js"', f.read_text(encoding="utf-8")):
            shims.add(m.group(1))
    for s in sorted(shims):
        p = src / f"{s}.ts"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f'export * from "hydra-kernel/dist/hydra/{s}.js";\n', encoding="utf-8")


def tap(src: Path, test: str, hydra: Path) -> dict[str, bool]:
    r = subprocess.run(["npx", "tsx", "--test", "--test-reporter=tap", str(src / test)], cwd=hydra,
                       capture_output=True, text=True)
    out = {}
    for m in re.finditer(r"^(not ok|ok) \d+ - (.+)$", r.stdout, re.M):
        out[m[2].strip()] = m[1] == "ok"
    return out


def build(page: Path, hydra: Path, out: Path, label: str | None, base_src: Path | None, atom: str) -> dict:
    shutil.rmtree(out, ignore_errors=True)
    jd = out / "json"
    jd.mkdir(parents=True)
    if label is None:
        subprocess.run([sys.executable, str(HERE / "lower_types.py"), str(page), str(jd)], check=True,
                       capture_output=True)
        r = subprocess.run([sys.executable, str(HERE / "lower_actions.py"), str(page), str(jd)],
                           capture_output=True, text=True)
    else:
        r = subprocess.run([sys.executable, __file__, "--knock", str(page), str(jd), label],
                           capture_output=True, text=True)
    if r.returncode != 0:
        return {"outcome": "stops", "why": (r.stderr.strip().splitlines() or ["?"])[-1]}
    stopped = [ln for ln in r.stdout.splitlines() if ln.startswith("stopped ")]
    if base_src is not None and stopped:
        return {"outcome": "load-bearing", "why": "; ".join(stopped)}
    gen = out / "gen"
    g = subprocess.run(["npx", "tsx", "gen.ts", "--target", "typescript", "--json-dir", str(jd), "--output",
                        str(gen)], cwd=hydra, capture_output=True, text=True)
    if g.returncode != 0:
        return {"outcome": "stops", "why": "hydra: " + (g.stderr.strip().splitlines() or ["?"])[-1]}
    src = gen / "src/main/typescript/grace"
    shim(src)
    res = {"src": src, "stopped": stopped}
    if base_src is None:
        subprocess.run([sys.executable, str(HERE / "gen_tests.py"), str(page), str(src)], check=True,
                       capture_output=True)
        res["tests"] = tap(src, f"{atom}.test.ts", hydra)
        return res
    before = (base_src / f"{atom}_service.ts").read_text(encoding="utf-8")
    after = (src / f"{atom}_service.ts").read_text(encoding="utf-8")
    body = lambda s: re.sub(r"/\*\*.*?\*/", "", s, flags=re.S)  # the docstrings list the labels; compare code
    if body(before) == body(after):
        res["outcome"] = "same code"
        return res
    calls = lambda s: Counter(re.findall(r"\brt\.(\w+)", body(s)))
    cb, ca = calls(before), calls(after)
    res["rt"] = sorted(k for k in cb if ca[k] < cb[k])
    for f in (f"{atom}.test.ts", f"{atom}-test-runtime.ts"):
        shutil.copy(base_src / f, src / f)
    t = tap(src, f"{atom}.test.ts", hydra)
    failed = sorted(k for k, ok in t.items() if not ok)
    if not t or any(k.endswith(".test.ts") for k in failed):
        res["outcome"], res["why"] = "stops", "the built module does not load"
        return res
    res["outcome"] = "bites" if failed else "untested"
    res["failed"] = failed
    return res


def main(argv: list[str]) -> int:
    if argv[1] == "--knock":
        return knock_lower(argv[2], argv[3], argv[4])
    page, hydra = Path(argv[1]), Path(argv[2]).resolve()
    jobs = int(argv[argv.index("--jobs") + 1]) if "--jobs" in argv else 4
    jout = Path(argv[argv.index("--json") + 1]) if "--json" in argv else None
    atom = page.stem.replace("-", "_")
    import resolve as R
    import group as G
    pt = json.loads(subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)],
                                   capture_output=True, text=True, check=True).stdout)
    rows = [r for r in R.run(page, pt) if r["kind"] == "code"]
    groups = G.group(page, pt)
    roles: dict[str, list[str]] = {}
    stopped_in = set()
    for a, g in groups.items():
        for k in ROLES:
            for x in g[k]:
                roles.setdefault(x["label"], []).append(f"{a}: {k}")
        for s in g["stopped"]:
            stopped_in.add(s["label"])
    work = hydra / "measure-out"
    base = build(page, hydra, work / "base", None, None, atom)
    if "src" not in base:
        raise SystemExit(f"stop: the base build does not build: {base.get('why')}")
    suite = base["tests"]
    docs = "\n".join(re.findall(r"/\*\*.*?\*/", (base["src"] / f"{atom}_service.ts").read_text(encoding="utf-8"), re.S))
    suite_ok = bool(suite) and all(suite.values())
    labels = [r["label"] for r in rows]

    def one(i_lab):
        i, lab = i_lab
        return lab, build(page, hydra, work / f"k{i}", lab, base["src"], atom)

    with ThreadPoolExecutor(jobs) as ex:
        knocks = dict(ex.map(one, enumerate(labels)))
    report = []
    for r in rows:
        lab = r["label"]
        k = knocks[lab]
        lowers = r["verdict"] == "resolved" and lab not in stopped_in and re.search(
            rf"[:;] {re.escape(lab)} \(", docs) is not None
        counted = lowers and suite_ok and k["outcome"] in ("bites", "load-bearing", "same code")
        report.append({"label": lab, "lowers": lowers, "roles": roles.get(lab, []), "knockout": k["outcome"],
                       "failed": k.get("failed", []), "rt": k.get("rt", []), "why": k.get("why", ""),
                       "counted": counted})
    shutil.rmtree(work, ignore_errors=True)
    n = len(report)
    c = sum(x["counted"] for x in report)
    by = {o: sum(x["knockout"] == o for x in report) for o in ("bites", "load-bearing", "same code", "untested",
                                                                 "stops")}
    strict = sum(x["counted"] and x["knockout"] == "bites" for x in report)
    ai = [x["label"] for x in report if x["rt"]]
    print(f"{page}: {n} code-bearing rules; {sum(x['lowers'] for x in report)} lower by form; "
          f"suite {sum(suite.values())} of {len(suite)} pass")
    print(f"knockouts: {by['bites']} bite, {by['load-bearing']} load-bearing, {by['same code']} same code, "
          f"{by['untested']} untested, {by['stops']} stop")
    print(f"counted (lower by form, suite passing, knockout bites, load-bearing or same code): {c} of {n} = "
          f"{100 * c / n:.1f}%; strict (knockout bites): {strict} of {n} = {100 * strict / n:.1f}%")
    print(f"knockouts that take out a call of an AI-built runtime piece: {len(ai)} ({', '.join(ai)})")
    for x in report:
        extra = (f" fails {len(x['failed'])}: {x['failed'][0]}" + (" ..." if len(x["failed"]) > 1 else "")
                 if x["knockout"] == "bites" else f" {x['why']}" if x["why"] else "")
        print(f"  {x['label']}: {x['knockout']}{extra}" + (f" [rt: {', '.join(x['rt'])}]" if x["rt"] else ""))
    if jout:
        jout.write_text(json.dumps({"suite": suite, "rules": report}, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
