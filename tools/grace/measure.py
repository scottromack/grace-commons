#!/usr/bin/env python3
"""The measure of a build by form (unit `build: Task lowers by form`, step 6), with no AI.

    python3 tools/grace/measure.py library/atoms/task.idd <hydra-ts dir> [--jobs N] [--json <file>]
    python3 tools/grace/measure.py [--json]    # no page: Shared Todo's measure, tools/grace/shape_measure.py, and
                                               # its chains of owed calls (kitchen_sink.py --chains): each action's
                                               # length and the longest, with no cap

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
3. A rule whose knockout is `load-bearing` is flipped instead (unit `tooling: the measure flips a rule the build cannot
   lose`, 2026-11-30): its line is rewritten in a copy of the page, the copy is lowered, and the tests generated from
   the unchanged page run against it. The flips, tried in this order, each on the rule's own words:
   - `answer`: an answered member swapped for the next of its action's answers and refusals (storage-failure last);
   - `state`: a state of the record swapped for another of its states;
   - `field`: a field swapped for another the record types alike (lower_types.py: instant, state or string);
   - `bound`: the number of a bound the rule names (its Term line) moved by one.
   The first flip that lowers to different code is the rule's flip: `bites` where a named test fails, `untested`
   where none does (a test the generator owes). Where none does: `refused` when the lowering refuses every
   candidate that changes the code (its own checks, a required field, every state taken out, a frame placed, hold
   the rule: no build that loses it exists), and `no flip` otherwise (no candidate, or one the lowering or Hydra
   fails on outright).

A rule lowers by form with its tests passing when (1) holds, the whole suite passes on the built atom, and its
knockout bites, is `load-bearing` or is `same code`; the strict share counts only `bites`, and the share by
knockout or flip counts a knockout that bites and a load-bearing rule whose flip bites. `untested` and `stops` are
listed for review, never folded into any share.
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
FLIPS = ROOT / ".measure-flip"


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
        # gen_tests reports its stops and exits 1 where it has any (Permissions' Checks, Session's case rows): the
        # tests it wrote are the base's, and a stop is counted by the generator's report, never fatal here
        g = subprocess.run([sys.executable, str(HERE / "gen_tests.py"), str(page), str(src)], capture_output=True)
        if not (src / f"{page.stem}.test.ts").exists():
            raise SystemExit(f"gen_tests wrote no tests: {g.stderr.decode()[-300:]}")
        res["tests"] = tap(src, f"{page.stem}.test.ts", hydra)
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
    for f in (f"{page.stem}.test.ts", f"{page.stem}-test-runtime.ts"):   # tests by the page's name
        shutil.copy(base_src / f, src / f)
    t = tap(src, f"{page.stem}.test.ts", hydra)
    failed = sorted(k for k, ok in t.items() if not ok)
    if not t or any(k.endswith(".test.ts") for k in failed):
        res["outcome"], res["why"] = "stops", "the built module does not load"
        return res
    res["outcome"] = "bites" if failed else "untested"
    res["failed"] = failed
    return res


def lowered_type(phrase: str, proj: str) -> str:
    """lower_types.py's representation of a field: the state union, an annotated instant, or a string."""
    return "state" if proj == "state" else "instant" if "instant" in phrase else "string"


def spans(line: str, phrases) -> list[tuple[int, int, str]]:
    """Word-bounded occurrences of `phrases` in `line`, a longer phrase covering a shorter one it contains."""
    hits = []
    for ph in sorted(phrases, key=len, reverse=True):
        for m in re.finditer(rf"(?<![\w-]){re.escape(ph)}(?![\w-])", line):
            if not any(a < m.end() and m.start() < b for a, b, _ in hits):
                hits.append((m.start(), m.end(), ph))
    return sorted(hits)


def cycle(xs: list[str], x: str) -> list[str]:
    """The others of `xs` after `x`, in order and wrapping, storage-failure last."""
    i = xs.index(x)
    rest = xs[i + 1:] + xs[:i]
    return [y for y in rest if y != "storage-failure"] + [y for y in rest if y == "storage-failure"]


def flips(line: str, lx, page_text: str = "") -> list[tuple[str, str, str]]:
    """The candidate flips of one rule's line, in the order they are tried: (kind, what, flipped line). `line` is
    the whole rule line, label included; `page_text` is the page, for a bound's Term line (a bound flip rewrites
    the Term line, so its third item is the flipped Term line and its second names it)."""
    out: list[tuple[str, str, str, int]] = []
    head, _, body = line.partition(": ")
    pre = head + ": "
    modal = re.search(r"\b(MUST|MAY|SHOULD)\b", body)
    after = modal.start() if modal else 0   # a flip of what the rule obliges is tried before one of its condition
    acts = [a for a in lx.actions.values() if f"[{a.name}]" in body]
    for a in acts:
        vs = [m for m in a.answers if m in lx.members] + list(a.refuses)
        for m in re.finditer(r"\banswer ([a-z]+(?:-[a-z]+)*)\b", body):
            if m[1] in vs:
                for y in cycle(vs, m[1]):
                    out.append(("answer", f"{m[1]} -> {y}", pre + body[:m.start(1)] + y + body[m.end(1):],
                                m.start(1)))
    states = [m for m, of in lx.members.items() if of == f"{lx.record} state"]
    for a, b, ph in spans(body, states):
        for y in cycle(states, ph):
            out.append(("state", f"{ph} -> {y}", pre + body[:a] + y + body[b:], a))
    kind = {ph: lowered_type(ph, pr) for ph, pr in lx.fields.items()}
    for a, b, ph in spans(body, kind):
        if kind[ph] == "state":
            continue
        same = [f for f in kind if kind[f] == kind[ph]]
        for y in cycle(same, ph):
            out.append(("field", f"{ph} -> {y}", pre + body[:a] + y + body[b:], a))
    for bd in sorted(lx.bounds):
        name = bd.split(" (")[0]
        if re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", body):
            t = re.search(rf"^Term {re.escape(name)}:.*$", page_text, re.M)
            n = re.search(r"\b\d+\b", t[0]) if t else None
            if n:
                for d in (1, -1):
                    out.append(("bound", f"Term {name}: {n[0]} -> {int(n[0]) + d}",
                                t[0][:n.start()] + str(int(n[0]) + d) + t[0][n.end():], len(body)))
    order = {k: i for i, k in enumerate(("answer", "state", "field", "bound"))}
    out.sort(key=lambda c: (c[3] < after, order[c[0]]))   # stable: within a key, the words' own order
    return [c[:3] for c in out]


def flipped_page(text: str, label: str, kind: str, new: str) -> str:
    """The page with one flip made: the rule's line replaced, or for a bound its Term line."""
    if kind == "bound":
        name = re.match(r"Term ([^:]+):", new)[1]
        return re.sub(rf"^Term {re.escape(name)}:.*$", lambda _: new, text, count=1, flags=re.M)
    return re.sub(rf"^{re.escape(label)}: .*$", lambda _: new, text, count=1, flags=re.M)


def flip_one(page: Path, hydra: Path, out: Path, label: str, base_src: Path, atom: str) -> dict:
    """Try each flip of `label` in order; the first that lowers to different code is the rule's flip."""
    import resolve as R
    text = page.read_text(encoding="utf-8")
    line = re.search(rf"^{re.escape(label)}: .*$", text, re.M)
    tried = []
    if not line:
        return {"outcome": "no flip", "why": "no line", "tried": tried}
    slug = re.sub(r"\W+", "-", label).strip("-").lower()
    for i, (kind, what, new) in enumerate(flips(line[0], R.build_lexicon(page), text)):
        d = FLIPS / slug / f"f{i}"          # grammar.py's pretest reads only a page under the repository
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)
        fp = d / page.name
        fp.write_text(flipped_page(text, label, kind, new), encoding="utf-8")
        r = build(fp, hydra, out / f"f{i}", None, base_src, atom)
        tried.append(f"{kind} {what}: {r['outcome']}")
        if r["outcome"] in ("bites", "untested"):
            return {"outcome": r["outcome"], "flip": f"{kind} {what}", "failed": r.get("failed", []), "tried": tried}
    outs = {t.rsplit(": ", 1)[1] for t in tried}
    held = "load-bearing" in outs and outs <= {"load-bearing", "same code"}
    return {"outcome": "refused" if held else "no flip", "why": "; ".join(tried) or "no candidate", "tried": tried}


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[1] == "--json":  # no page: Shared Todo's measure (unit `tooling: Shared Todo's measure`)
        import shape_measure
        import kitchen_sink
        # the chains of owed calls (unit `tooling: the chain of owed calls is printed`): measured, never capped
        ch = kitchen_sink.chains()
        lengths = {n: len(a["calls"]) for n, a in ch["actions"].items()}
        top = max(lengths.values(), default=0)
        chain = {"longest": top, "longest actions": [n for n, v in lengths.items() if v == top], "lengths": lengths,
                 "faults": [f for a in ch["actions"].values() for f in a["faults"]]}
        if "--json" in argv:
            m = shape_measure.measure()
            for row in m["statements"]["rows"]:
                row.pop("json", None)
            m["chains"] = chain
            print(json.dumps(m, indent=1, default=lambda o: sorted(o) if isinstance(o, (set, frozenset)) else str(o)))
            return 0
        code = shape_measure.main(argv)
        print(f"\n8. Chains of owed calls (kitchen_sink.py --chains): the longest {top} calls "
              f"({', '.join(chain['longest actions'])}); no cap. Each action's length: "
              + ", ".join(f"{n} {v}" for n, v in sorted(lengths.items(), key=lambda x: (-x[1], x[0])))
              + (f". Faults: {len(chain['faults'])}" if chain["faults"] else "") + ".")
        return code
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
    bearing = [lab for lab in labels if knocks[lab]["outcome"] == "load-bearing"]

    def flip(i_lab):
        i, lab = i_lab
        return lab, flip_one(page, hydra, work / f"x{i}", lab, base["src"], atom)

    try:
        with ThreadPoolExecutor(jobs) as ex:
            flipped = dict(ex.map(flip, enumerate(bearing)))
    finally:
        shutil.rmtree(FLIPS, ignore_errors=True)
    report = []
    for r in rows:
        lab = r["label"]
        k = knocks[lab]
        lowers = r["verdict"] == "resolved" and lab not in stopped_in and re.search(
            rf"[:;] {re.escape(lab)} \(", docs) is not None
        counted = lowers and suite_ok and k["outcome"] in ("bites", "load-bearing", "same code")
        f = flipped.get(lab, {})
        report.append({"label": lab, "lowers": lowers, "roles": roles.get(lab, []), "knockout": k["outcome"],
                       "failed": k.get("failed", []), "rt": k.get("rt", []), "why": k.get("why", ""),
                       "counted": counted, "flip": f.get("outcome", ""), "flipped": f.get("flip", ""),
                       "flip_failed": f.get("failed", []), "flip_why": f.get("why", "")})
    shutil.rmtree(work, ignore_errors=True)
    n = len(report)
    c = sum(x["counted"] for x in report)
    by = {o: sum(x["knockout"] == o for x in report) for o in ("bites", "load-bearing", "same code", "untested",
                                                                 "stops")}
    strict = sum(x["counted"] and x["knockout"] == "bites" for x in report)
    ai = [x["label"] for x in report if x["rt"]]
    fby = {o: sum(x["flip"] == o for x in report) for o in ("bites", "untested", "refused", "no flip")}
    either = sum(x["counted"] and (x["knockout"] == "bites" or x["flip"] == "bites") for x in report)
    print(f"{page}: {n} code-bearing rules; {sum(x['lowers'] for x in report)} lower by form; "
          f"suite {sum(suite.values())} of {len(suite)} pass")
    print(f"knockouts: {by['bites']} bite, {by['load-bearing']} load-bearing, {by['same code']} same code, "
          f"{by['untested']} untested, {by['stops']} stop")
    print(f"counted (lower by form, suite passing, knockout bites, load-bearing or same code): {c} of {n} = "
          f"{100 * c / n:.1f}%; strict (knockout bites): {strict} of {n} = {100 * strict / n:.1f}%")
    print(f"flips of the {by['load-bearing']} load-bearing: {fby['bites']} bite, {fby['untested']} untested, "
          f"{fby['refused']} refused by the lowering, {fby['no flip']} no flip")
    print(f"by knockout or flip (counted, and the knockout or the flip bites): {either} of {n} = "
          f"{100 * either / n:.1f}%")
    print(f"knockouts that take out a call of an AI-built runtime piece: {len(ai)} ({', '.join(ai)})")
    for x in report:
        extra = (f" fails {len(x['failed'])}: {x['failed'][0]}" + (" ..." if len(x["failed"]) > 1 else "")
                 if x["knockout"] == "bites" else f" {x['why']}" if x["why"] else "")
        fl = ""
        if x["flip"] == "bites":
            fl = f"; flip {x['flipped']} bites, fails {len(x['flip_failed'])}: {x['flip_failed'][0]}" + (
                " ..." if len(x["flip_failed"]) > 1 else "")
        elif x["flip"] == "untested":
            fl = f"; flip {x['flipped']} untested"
        elif x["flip"] == "refused":
            fl = f"; every flip refused by the lowering ({x['flip_why']})"
        elif x["flip"]:
            fl = f"; no flip ({x['flip_why']})"
        print(f"  {x['label']}: {x['knockout']}{extra}" + (f" [rt: {', '.join(x['rt'])}]" if x["rt"] else "") + fl)
    if jout:
        jout.write_text(json.dumps({"suite": suite, "rules": report}, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
