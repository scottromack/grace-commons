#!/usr/bin/env python3
"""Generate an atom's tests from its page, with no AI (unit `build: Task lowers by form`, step 4;
assets/design/lowering-task.md, *Tests, generated with no AI*).

    python3 tools/grace/gen_tests.py library/atoms/task.idd <out dir>

Writes <out dir>/<atom>.test.ts (node:test, run with `npx tsx --test`) beside the generated service, and copies
the test runtime (tools/grace/testdata/test-runtime.ts.txt, AI-built, the shared runtime pieces) beside it.

Two tests for each guard (group.py's guards), one where it fires and one where it does not. A guard's condition
is resolve.py's `cond`; each atom of it is one form the generator reads, with a way to make it true, a way to make
it false, and its truth over the test's world (the oracle). The expected answer is the first guard, in the refuses
line's order, whose condition holds in the world: the page's answer, not the code's. An atom in no form here stops
the generation at its rule and names it; it never guesses.

The world is the addressed record and two others: one more of its list (the one a match finds) and one of
another list. A record in a value-set member carries what the page's State rules say that member carries
(`A <member> <record> MUST carry ...`).
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import unicodedata
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import group as G  # noqa: E402
import lower_types as T  # noqa: E402
import resolve as R  # noqa: E402

MALFORMED = "x\udc00"   # the test runtime's isMalformed answers yes for a lone surrogate (Execution Contract Input 1)
BLANK = "  "            # GRACE-lang Term blank: White_Space only
T0, T1, NOW = "2026-11-20T09:00:00Z", "2026-11-25T09:00:00Z", "2026-11-30T12:00:00Z"
RESERVED = {"delete", "new", "class", "function", "default", "in", "var"}


class Stop(Exception):
    pass


def normalize(s: str) -> str:
    try:
        return unicodedata.normalize("NFC", s.strip())
    except Exception:  # a malformed value normalizes to itself; the malformed guard answers first
        return s.strip()


def member_required(text: str, record: str, member: str) -> set[str]:
    out: set[str] = set()
    for m in re.finditer(rf"^State \d+: (?:A|EVERY) {re.escape(member)} {re.escape(record)} MUST carry (.+)\.$",
                         text, re.M):
        out |= {f.strip() for f in re.split(r",\s*|\s+and\s+", m.group(1)) if f.strip()}
    return out


class World:
    def __init__(self, lx: R.Lexicon, text: str, act: R.Action):
        self.lx, self.text, self.act = lx, text, act
        self.key = next(p for p, f in lx.fields.items() if f == f"{lx.record}_id".replace(" ", "_"))
        self.group_field = next((p for p in lx.fields if p.endswith(" id") and p != self.key), None)
        self.desc = next((p for p in lx.fields if p == "description"), None)
        self.state = next((p for p, f in lx.fields.items() if f == "state"), None)  # List keeps no state
        self.p = lx.record[0]   # the key values' prefix: t1 for a task, l1 for a list
        self.tasks = [self.record(f"{self.p}1", "l1", "d one"), self.record(f"{self.p}2", "l1", "d two"),
                      self.record(f"{self.p}3", "l2", "d three")]
        self.inputs: dict[str, str] = {}
        for i in act.inputs:
            if i in lx.fields and i.endswith(" id"):
                self.inputs[i] = self.tasks[0][i]
            else:
                self.inputs[i] = f"a {i}"

    def record(self, key: str, group: str, desc: str) -> dict:
        r = {p: None for p in self.lx.fields}
        r[self.key] = key
        if self.state:
            r[self.state] = self.first_member()
        if self.group_field:
            r[self.group_field] = group
        if self.desc:
            r[self.desc] = desc
        for p in T.required_fields(self.text, self.lx.record):
            if r.get(p) is None:
                r[p] = T0 if "instant" in p else f"a {p}"
        return r

    def first_member(self) -> str:
        return next(m for m, of in self.lx.members.items() if of == f"{self.lx.record} state")

    def addressed(self) -> dict | None:
        k = self.inputs.get(self.key)
        return next((t for t in self.tasks if t[self.key] == k), None)

    def set_state(self, member: str):
        a = self.addressed()
        if a is None:
            raise Stop("a field of the addressed record, where no record is addressed")
        a[self.state] = member
        for p in member_required(self.text, self.lx.record, member):
            a[p] = T1 if "instant" in p else f"a {p}"

    # -- the ts form of the world --
    def ts_inj(self, recs: str) -> str:
        # the read the service takes: the instant, the key the host allocates (Identity 2's form), the records
        key = T.lower_camel(self.lx.fields[self.key])
        return (f'{{ now: {json.dumps(NOW)}, allocated{key[0].upper() + key[1:]}: "{self.p}4", '
                f'{T.lower_camel(self.lx.record)}s: [\n      {recs}] }}')

    def ts_record(self, r: dict) -> str:
        parts = []
        req = T.required_fields(self.text, self.lx.record)
        for p, f in self.lx.fields.items():
            name = T.lower_camel(f)
            v = r.get(p)
            if f == "state":
                parts.append(f"{name}: {{ tag: {json.dumps(v)} }}")
            elif p in req:
                parts.append(f"{name}: {json.dumps(v)}")
            else:
                parts.append(f"{name}: " + ('{ tag: "none" }' if v is None else f'{{ tag: "given", value: {json.dumps(v)} }}'))
        return "{ " + ", ".join(parts) + " }"


# -- the atom forms: (make true, make false, truth) --

def side_input(side: dict) -> str | None:
    if side["shape"] == "input":
        return side["detail"]["input"]
    if side["shape"] == "derived" and side["detail"].get("by") == "normalize":
        return side_input(side["detail"]["of"])
    return None


def bound_value(side: dict) -> int:
    m = re.search(r"(\d[\d,]*) ?code ?points", side["detail"].get("term", ""))
    if not m:
        raise Stop(f"bound {side['text']!r} names no count of codepoints")
    return int(m.group(1).replace(",", ""))


def value_of(w: World, side: dict):
    s = side["shape"]
    if s == "input":
        return w.inputs[side["detail"]["input"]]
    if s == "derived" and side["detail"].get("by") == "normalize":
        v = value_of(w, side["detail"]["of"])
        return None if v is None else normalize(v)
    if s == "field" and side["detail"].get("which") == "addressed":
        a = w.addressed()
        return None if a is None else a[side["detail"]["field"]]
    if s == "member":
        return side["detail"]["member"]
    raise Stop(f"a value of shape {s} ({side['text']!r})")


def atoms(cond: dict) -> list[dict]:
    if "and" in cond:
        return [a for c in cond["and"] for a in atoms(c)]
    if "or" in cond:
        raise Stop("an OR in a guard's condition")
    return [cond]


def disjuncts(cond: dict) -> list[list[dict]]:
    """A guard's condition as its disjuncts, each a conjunction of atoms; a guard with no OR is one."""
    if "or" in cond:
        return [atoms(c) for c in cond["or"]]
    return [atoms(cond)]


def holds(w: "World", cond: dict) -> bool:
    return any(all(truth(w, a) for a in conj) for conj in disjuncts(cond))


def form(a: dict) -> str:
    if "cmp" in a:
        l, r = a["left"], a["right"]
        if a["cmp"] == "Equals" and r["shape"] == "constant" and r["detail"].get("constant") == "blank" and side_input(l):
            return "blank"
        if a["cmp"] == "Exceeds" and r["shape"] == "constant" and "bound" in r["detail"] and side_input(l):
            return "exceeds"
        if a["cmp"] == "Equals" and l["shape"] == "field" and r["shape"] == "member":
            return "state"
        if a["cmp"] == "NotEquals" and side_input(l) and r["shape"] == "field":
            return "differs"
    if "pred" in a:
        p = a["pred"]["detail"]
        if p.get("predicate") == "malformed" and p["of"]["shape"] == "input":
            return "malformed"
        if p.get("predicate") == "matches" and not p.get("negated") and side_input(p["left"]) \
                and p["right"]["shape"] == "lookup" and "another" in p["right"]["text"] \
                and "active set" in p["right"]["text"]:
            return "matches-another"
    if "exists" in a:
        m, k = a["exists"]
        if m["shape"] in ("member", "derived") and m["text"].startswith("no ") and k["shape"] == "input":
            return "absent"
    raise Stop(f"a condition in no form the generator reads: {json.dumps(a)[:200]}")


def active(w: World, t: dict) -> bool:
    # Term active set: the records of one list whose state EQUALS the first member (pending)
    return t[w.state] == w.first_member()


def truth(w: World, a: dict) -> bool:
    f = form(a)
    if f == "blank":
        v = value_of(w, a["left"])
        return v is not None and normalize(v) == ""
    if f == "exceeds":
        v = value_of(w, a["left"])
        return v is not None and len(v) > bound_value(a["right"])
    if f == "state":
        return w.addressed() is not None and value_of(w, a["left"]) == value_of(w, a["right"])
    if f == "differs":
        if w.addressed() is None:
            return False
        return normalize(w.inputs[side_input(a["left"])]) != value_of(w, a["right"])
    if f == "malformed":
        return w.inputs[a["pred"]["detail"]["of"]["detail"]["input"]] == MALFORMED
    if f == "matches-another":
        me = w.addressed()
        if me is None:
            return False
        v = normalize(w.inputs[side_input(a["pred"]["detail"]["left"])])
        return any(t is not me and t[w.group_field] == me[w.group_field] and active(w, t)
                   and normalize(t[w.desc]) == v for t in w.tasks)
    if f == "absent":
        return w.addressed() is None
    raise AssertionError(f)


def make(w: World, a: dict, want: bool):
    f = form(a)
    if f in ("blank", "exceeds", "malformed"):
        i = side_input(a["left"]) if f != "malformed" else a["pred"]["detail"]["of"]["detail"]["input"]
        if want:
            w.inputs[i] = {"blank": BLANK, "malformed": MALFORMED}.get(f) or "x" * (bound_value(a["right"]) + 1)
        elif f == "exceeds":
            w.inputs[i] = "x" * bound_value(a["right"])  # the boundary: at the bound, not over it
        elif truth(w, a):
            w.inputs[i] = f"a {i}"
    elif f == "state":
        if want:
            w.set_state(a["right"]["detail"]["member"])
        elif truth(w, a):
            other = next(m for m, of in w.lx.members.items()
                         if of == a["right"]["detail"]["of"] and m != a["right"]["detail"]["member"])
            w.set_state(other)
    elif f == "differs":
        i = side_input(a["left"])
        if want and not truth(w, a):
            w.inputs[i] = f"a {i}"
        elif not want:
            w.inputs[i] = w.addressed()[a["right"]["detail"]["field"]]
    elif f == "matches-another":
        i = side_input(a["pred"]["detail"]["left"])
        me = w.addressed()
        if want:
            other = next((t for t in w.tasks if t is not me and t[w.group_field] == me[w.group_field] and active(w, t)), None)
            if other is None:
                raise Stop("no other active record of the addressed record's list in the world")
            w.inputs[i] = other[w.desc]
        elif truth(w, a):
            w.inputs[i] = f"a {i}"
    elif f == "absent":
        if want:
            w.inputs[a["exists"][1]["detail"]["input"]] = f"{w.p}9"
        elif truth(w, a):
            w.inputs[a["exists"][1]["detail"]["input"]] = w.tasks[0][w.key]
    if truth(w, a) != want:
        raise Stop(f"the {f} atom could not be made {want}")


def expected(w: World, guards: list[tuple[dict, dict]]) -> str:
    for g, res in guards:
        if holds(w, res["cond"]):
            return "left:" + T.lower_camel(w.act.refuses[g["order"]])
    return "right"


def fn_name(sig: str) -> str:
    n = T.lower_camel(sig)
    return n + "_" if n in RESERVED else n


def gen(page: Path, pretest: dict) -> tuple[str, list[str]]:
    lx = R.build_lexicon(page)
    text = R.above_status(page.read_text(encoding="utf-8"))
    res = {r["label"]: r for r in R.run(page, pretest)}
    grp = G.group(page, pretest)
    tests, stops, used = [], [], set()
    for name, act in lx.actions.items():
        gs = grp[name]["guard"]
        if not gs:
            continue
        guards = sorted(((g, g if g.get("seam") else res[g["label"]]) for g in gs), key=lambda x: x[0]["order"])
        fn = fn_name(act.sig)
        used.add(fn)
        for g, r in guards:
            want = T.lower_camel(act.refuses[g["order"]])
            try:
                ds = disjuncts(r["cond"])
                worlds = []
                for j, conj in enumerate(ds):   # one firing world for each disjunct
                    fire = World(lx, text, act)
                    for a in conj:
                        make(fire, a, True)
                    worlds.append((fire, "fires" if len(ds) == 1 else f"fires ({j + 1} of {len(ds)})"))
                held = World(lx, text, act)
                if len(ds) == 1:
                    for a in ds[0][:-1]:
                        make(held, a, True)
                for conj in ds:                 # every disjunct made false by its last atom
                    make(held, conj[-1], False)
                if holds(held, r["cond"]):
                    raise Stop("the guard still holds with each disjunct's last condition made false")
                for w, how in worlds + [(held, "does not fire")]:
                    exp = expected(w, guards)
                    if how.startswith("fires") and exp != f"left:{want}":
                        raise Stop(f"an earlier guard answers first in the firing world ({exp})")
                    if how == "does not fire" and exp == f"left:{want}" and \
                            not any(o is not g and holds(w, o2["cond"]) for o, o2 in guards):
                        raise Stop("the guard still holds with its last condition made false")
                    args = ", ".join(json.dumps(w.inputs[i]) for i in act.inputs)
                    tasks = ",\n      ".join(w.ts_record(t) for t in w.tasks)
                    title = json.dumps("%s %s: [%s] answers %s" % (g["label"], how, name, exp.replace("left:", "")))
                    tests.append(
                        f'test({title}, async () => {{\n'
                        f'  const inj = {w.ts_inj(tasks)};\n'
                        f'  assert.equal(outcome(await {fn}(rt, inj, {args})), {json.dumps(exp)});\n'
                        f'}});\n')
            except Stop as e:
                stops.append(f"{g['label']} ([{name}]): {e}")
    import gen_cases as GC  # the case-table rows (after the guard tests; gen_cases imports this module)
    ctests, cstops, runtime, cused = GC.gen_cases(page, lx, text, res, grp)
    tests += ctests
    stops += cstops
    used |= cused
    import gen_checks as GK  # a property test for each Check (after the case rows)
    ksrc, kstops, _ = GK.gen_checks(lx, text, res, grp)
    tests.append(ksrc)
    stops += kstops
    used |= {fn_name(a.sig) for a in lx.actions.values()}
    head = (f'// Note: this is an automatically generated file. Do not edit.\n'
            f'// Generated from library/atoms/{page.name} by tools/grace/gen_tests.py: two tests for each guard,\n'
            f'// one where it fires and one where it does not, each named by the rule it tests, then one test for\n'
            f'// each world of each case-table row (tools/grace/gen_cases.py), named by the row\'s line, then a property test\n'
            f'// for each Check over seeded call sequences (tools/grace/gen_checks.py).\n'
            + "".join(f"{x}\n" if x.startswith("// ") else f"// not the service's: {x}\n" for x in runtime) +
            f'import {{ test }} from "node:test";\n'
            f'import assert from "node:assert/strict";\n'
            f'import {{ {", ".join(sorted(used))} }} from "./{page.stem.replace("-", "_")}_service.js";\n'
            f'import {{ rt }} from "./{page.stem}-test-runtime.js";\n\n'
            f'const outcome = (r: any) => r.tag === "left" ? `left:${{r.value.tag}}` : "right";\n'
            + GC.HELPERS + "\n")
    return head + "\n".join(tests), stops


def main(argv: list[str]) -> int:
    page, out = Path(argv[1]), Path(argv[2])
    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)],
                       check=True, capture_output=True, text=True)
    src, stops = gen(page, json.loads(p.stdout))
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{page.stem}.test.ts").write_text(src, encoding="utf-8")
    shutil.copy(HERE / "testdata" / "test-runtime.ts.txt", out / f"{page.stem}-test-runtime.ts")
    print(f"{out / (page.stem + '.test.ts')}: {src.count(chr(10) + 'test(') + src.startswith('test(')} tests")
    for s in stops:
        print(f"stop: {s}")
    return 1 if stops else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
