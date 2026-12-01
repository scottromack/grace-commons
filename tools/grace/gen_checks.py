#!/usr/bin/env python3
"""A property test for each Check of an atom's page, with no AI (unit `build: Task lowers by form`, step 4;
assets/design/lowering-task.md: "after any sequence of calls, every done task has a completion instant. Sequences
are generated."). gen_tests.py calls `gen_checks` and writes the tests into <atom>.test.ts after the case rows.

Each Check is read by form (FORMS below) from its own text and the page's lexicon, into a predicate over a history:
the store as the applied writes leave it, each record's committed versions in order, the keys taken out, and each
admitted [Edit]-like call's record before and after. A Check in no form stops the generation at its label.

The history comes from seeded call sequences (a small PRNG in the test, so a failure names its seed and step):
SEEDS sequences of STEPS calls, each call an action of the page with inputs drawn from pools built from the same
witnesses as the guard tests (gen_tests' forms: valid, blank, malformed, over the cap; the keys in the store, an
unknown key; another stored record's text, padded, for a match). The clock moves forward a minute a call, and the
host allocates a fresh key for each [Add]-like call. The runtime applies an answered call's writes: a record
stands as given and is a new committed version, a take out removes the key, an append is the journal's.
"""
from __future__ import annotations

import json
import re

import gen_tests as GT
import lower_types as T
import resolve as R

SEEDS, STEPS = 200, 40
Stop = GT.Stop


def checks(text: str) -> list[tuple[str, str]]:
    return re.findall(r"^(Check \d+\.\d+): (.+)$", text, re.M)


def cf(lx: R.Lexicon, phrase: str) -> str:
    return T.lower_camel(lx.fields[phrase])


def alt(names) -> str:
    return "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))


def predicate(lx: R.Lexicon, body: str, edit_action: str | None) -> str:
    """A JS expression over h (the history) that is a violation message or null."""
    rec, F = re.escape(lx.record), alt(lx.fields)
    M = alt(m for m, of in lx.members.items() if of == f"{lx.record} state")
    key = cf(lx, lx.key)
    body = re.sub(r"\s*\((?:[A-Z][\w ]+ \d[\d.]*(?:; |, )?)+\)\.?$", "", body).rstrip(".")
    body = re.sub(r"^An auditor MUST find,? ", "", body)
    cond = None
    if m := re.match(rf"^IF a committed version's {rec} state EQUALS (?P<a>{M}) THEN an auditor MUST find no later "
                     rf"committed version of the {rec} whose {rec} state EQUALS (?P<b>{M})$", body):
        return (f'firstBad(h.versionsByKey(), (vs) => {{ const i = vs.findIndex((v) => v.state.tag === {json.dumps(m["a"])}); '
                f'return i >= 0 && vs.slice(i + 1).some((v) => v.state.tag === {json.dumps(m["b"])}); }})')
    if m := re.match(rf"^EVERY known {rec} standing in EXACTLY ONE OF (?P<ms>.+)$", body):
        ms = [x.strip() for x in m["ms"].split(",")]
        if not all(x in lx.members for x in ms):
            raise Stop(f"members {ms} not all of the page")
        return f"firstBad(h.records(), (t) => !{json.dumps(ms)}.includes(t.state.tag))"
    if m := re.match(rf"^EVERY (?:(?P<m>{M}) )?{rec} carrying (?P<fs>.+)$", body):
        fs = [x.strip() for x in re.split(r",\s*|\s+AND\s+", m["fs"]) if x.strip()]
        for f in fs:
            if f not in lx.fields:
                raise Stop(f"{f!r} is no field of the page")
        state = f't.state.tag === {json.dumps(m["m"])} && ' if m["m"] else ""
        return (f"firstBad(h.records(), (t) => {state}!(" +
                " && ".join(f"present(t.{cf(lx, f)})" for f in fs) + "))")
    if m := re.match(rf"^no deleted {rec} whose (?P<k>{F}) IS IN the {rec}s$", body):
        return f"firstBad(h.records(), (t) => h.deleted.has(t.{cf(lx, m['k'])}))"
    if m := re.match(rf"^no two {rec}s sharing a (?P<k>{F}) across the {rec}s' committed versions$", body):
        # two tasks: two records under one key that are not versions of one record (another addition instant)
        add = next((p for p in lx.fields if "addition" in p), None)
        if add is None:
            raise Stop("no addition field to tell one record's versions from another record")
        return f"firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v) => JSON.stringify(v.{cf(lx, add)}))).size > 1)"
    if m := re.match(rf"^no two {rec} records sharing an? (?P<k>{F}) across the committed versions$", body):
        # one key minted twice: the creating action (Identity's `allocate the <key> for [X]`) writing a key that
        # an earlier call already wrote or took out
        if m["k"] != lx.key:
            raise Stop(f"{m['k']!r} is not the record's key")
        return "firstBad([...h.creates.entries()], ([, n]) => n > 1)"
    if m := re.match(rf"^every {rec}'s (?P<f>{F}) the same in every version of the {rec}$", body):
        return f"firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v) => JSON.stringify(v.{cf(lx, m['f'])}))).size > 1)"
    if m := re.match(rf"^across two successive versions of an? {rec} whose (?P<d>{F})s differ, "
                     rf"the (?P<a>{F}) and the (?P<b>{F}) unchanged$", body):
        d, fs = cf(lx, m["d"]), [cf(lx, m["a"]), cf(lx, m["b"])]
        return (f"firstBad(h.versionsByKey(), (vs) => vs.some((v, i) => i > 0 && JSON.stringify(vs[i - 1].{d}) !== "
                f"JSON.stringify(v.{d}) && {json.dumps(fs)}.some((f) => JSON.stringify(vs[i - 1][f]) !== JSON.stringify(v[f]))))")
    if m := re.match(rf"^no {rec} record in a version that follows a version that deleted the {rec}$", body):
        # read at every step: a record written under a key taken out stands in the store at that step
        return f"firstBad(h.records(), (t) => h.deleted.has(t.{key}))"
    if m := re.match(rf"^no two successive versions of an? {rec} that carry one (?P<f>{F}), neither of which "
                     rf"deleted the {rec}$", body):
        f = cf(lx, m["f"])
        return (f"firstBad(h.versionsByKey(), (vs) => vs.some((v, i) => i > 0 && "
                f"JSON.stringify(vs[i - 1].{f}) === JSON.stringify(v.{f})))")
    if m := re.match(rf"^an? {rec}'s (?P<f>{F}) unchanged across an? (?P<a>edit)$", body):
        return (f"firstBad(h.edits, (e) => e.after && e.after.{cf(lx, m['f'])} !== e.before.{cf(lx, m['f'])})")
    if m := re.match(rf"^an? {rec}'s (?P<f>{F}) unchanged across the {rec}'s committed versions$", body):
        return f"firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v) => JSON.stringify(v.{cf(lx, m['f'])}))).size > 1)"
    if m := re.match(rf"^no two {rec}s in one list's active set sharing a normalized (?P<f>{F})$", body):
        g = next((p for p in lx.fields if p.endswith(" id") and p != lx.key), None)
        first = next(mm for mm, of in lx.members.items() if of == f"{lx.record} state")
        return (f"firstBad([h.records().filter((t) => t.state.tag === {json.dumps(first)})], (act) => "
                f"new Set(act.map((t) => t.{cf(lx, g)} + '\\u0000' + rt.normalize(t.{cf(lx, m['f'])}))).size !== act.length)")
    if m := re.match(rf"^an edit changing no field beside (?P<a>{F}) AND (?P<b>{F})$", body):
        ok = json.dumps(sorted([cf(lx, m["a"]), cf(lx, m["b"])]))
        return f"firstBad(h.edits, (e) => e.after && changed(e.before, e.after).some((f) => !{ok}.includes(f)))"
    if m := re.match(rf"^no (?P<f>{F}) stamped for an edit answering ok on an unchanged (?P<d>{F})$", body):
        f, d = cf(lx, m["f"]), cf(lx, m["d"])
        return (f"firstBad(h.edits, (e) => e.answer === 'ok' && rt.normalize(e.input) === e.before.{d} && "
                f"e.after && JSON.stringify(e.after.{f}) !== JSON.stringify(e.before.{f}))")
    if m := re.match(rf"^no {rec} whose (?P<a>{F}) PRECEDES the {rec}'s (?P<b>{F})$", body):
        a, b = cf(lx, m["a"]), cf(lx, m["b"])
        return (f"firstBad(h.records(), (t) => present(t.{a}) && present(t.{b}) && "
                f"rt.instantKey(val(t.{a})) < rt.instantKey(val(t.{b})))")
    del cond, edit_action
    raise Stop(f"a Check in no form: {body!r}")


def pools(lx: R.Lexicon, text: str, grp: dict, res: dict) -> dict:
    """Per action, per input: the witness values (JSON) and the runtime kinds ('key', 'text-of-store')."""
    out = {}
    for name, act in lx.actions.items():
        guards = [(g, g if g.get("seam") else res[g["label"]]) for g in grp[name]["guard"]]
        per = {}
        for i in act.inputs:
            vals, kinds = [], []
            fs = set()
            for _, r in guards:
                try:
                    for a in (a for conj in GT.disjuncts(r["cond"]) for a in conj):
                        f = GT.form(a)
                        src = a["pred"]["detail"]["of"]["detail"]["input"] if f == "malformed" else \
                            GT.side_input(a["pred"]["detail"]["left"]) if f == "matches-another" else \
                            a["exists"][1]["detail"]["input"] if f == "absent" else \
                            GT.side_input(a.get("left", {})) if "cmp" in a else None
                        if src == i:
                            fs.add(f)
                            if f == "exceeds":
                                vals.append("x" * (GT.bound_value(a["right"]) + 1))
                                vals.append("y" * GT.bound_value(a["right"]))
                except GT.Stop:
                    pass
            if i == lx.key:
                kinds.append("key")
                vals.append("t99")
            elif i.endswith(" id"):
                vals += ["l1", "l2"]
            elif "a duration" in lx.terms.get(i, ""):
                vals += [None, "P6D", "PT1M", "a week or so"]
            else:
                vals += [f"{i} one", f"{i} two", f"  {i} one "]
                kinds.append("text-of-store")
            if "blank" in fs or i not in (lx.key,) and not i.endswith(" id"):
                vals.append(GT.BLANK)
            vals.append(GT.MALFORMED)
            per[i] = {"vals": vals, "kinds": kinds}
        out[name] = {"fn": GT.fn_name(act.sig), "inputs": act.inputs, "pools": per}
    return out


def harness(lx: R.Lexicon, ps: dict, edit_action: str | None, desc_field: str | None,
            creator: str | None = None) -> str:
    key = cf(lx, lx.key)
    # the creating action's writes, counted by key, where a Check reads them (h.creates)
    creates_field = " creates = new Map<string, number>();" if creator else ""
    creates_step = (f"""
    if (name === {json.dumps(creator)}) for (const w of r.value.writes) if (w.tag === "record") {{
      const k = w.value.{key}; h.creates.set(k, (h.creates.get(k) ?? 0) + 1 + (h.versions.has(k) || h.deleted.has(k) ? 1 : 0)); }}""" if creator else "")
    return f"""
// -- the property harness: seeded call sequences over an applied store (gen_checks.py) --
const present = (v: any) => v !== undefined && v !== null && !(typeof v === "object" && v.tag === "none");
const val = (v: any) => (v && typeof v === "object" && "tag" in v ? v.value : v);
const firstBad = (xs: any[], bad: (x: any) => boolean) => {{ const x = xs.find(bad); return x === undefined ? null : JSON.stringify(x).slice(0, 300); }};
const mulberry32 = (a: number) => () => {{ a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }};
const ACTIONS: any = {json.dumps(ps)};
const FNS: any = {{ {", ".join(f"{json.dumps(v['fn'])}: {v['fn']}" for v in ps.values())} }};
class History {{
  store = new Map<string, any>(); versions = new Map<string, any[]>(); deleted = new Set<string>();
  edits: any[] = []; journal: any[] = [];{creates_field}
  records() {{ return [...this.store.values()]; }}
  versionsByKey() {{ return [...this.versions.values()]; }}
}}
async function run(seed: number, steps: number, checks: ((h: History) => string | null)[]) {{
  const bads: (string | null)[] = checks.map(() => null);
  const rnd = mulberry32(seed); const h = new History(); let next = 1;
  const pick = (xs: any[]) => xs[Math.floor(rnd() * xs.length)];
  const t0 = Date.parse("2026-11-20T09:00:00Z");
  for (let s = 0; s < steps; s++) {{
    const name = pick(Object.keys(ACTIONS)); const a = ACTIONS[name];
    const args = a.inputs.map((i: string) => {{
      const p = a.pools[i]; const keys = [...h.store.keys()];
      const fromStore = p.kinds.includes("text-of-store") ? h.records().map((t: any) => t.{cf(lx, desc_field) if desc_field else key}) : [];
      const pool = [...p.vals, ...(p.kinds.includes("key") ? [...keys, ...keys, ...h.deleted] : []), ...fromStore, ...fromStore];
      return pick(pool);
    }});
    const inj = {{ now: new Date(t0 + s * 60000).toISOString().replace(".000Z", "Z"), allocated{T.camel(lx.record)}Id: `n${{next}}`,
      {lx.records}: h.records() }};
    const r: any = await FNS[a.fn](rt, inj, ...args);
    if (r.tag !== "right") continue;{creates_step}
    if (r.value.writes.some((w: any) => w.tag === "record" && w.value.{key} === inj.allocated{T.camel(lx.record)}Id)) next++;
    if (name === {json.dumps(edit_action)}) {{
      const before = h.store.get(args[0]);
      const w = r.value.writes.find((w: any) => w.tag === "record");
      h.edits.push({{ before, after: w ? w.value : undefined, answer: r.value.answer, input: args[1] }});
    }}
    for (const w of r.value.writes) {{
      if (w.tag === "record") {{ h.store.set(w.value.{key}, w.value);
        h.versions.set(w.value.{key}, [...(h.versions.get(w.value.{key}) ?? []), w.value]); }}
      else if (w.tag === "takeOut") {{ h.store.delete(w.value); h.deleted.add(w.value); }}
      else h.journal.push(w.value);
    }}
    for (const [i, check] of checks.entries()) {{
      if (bads[i] !== null) continue;
      const bad = check(h);
      if (bad) bads[i] = `seed ${{seed}} step ${{s}} ([${{name}}] ${{JSON.stringify(args).slice(0, 120)}}): ${{bad}}`;
    }}
    if (bads.every((b) => b !== null)) break;
  }}
  return bads;
}}
// No check moves a call, so each sequence runs once and every check is read at every step of it; a check's answer
// is its first failure in seed order, as a run of its own would find. Sequences run eight at a time.
const CHECKS: ((h: History) => string | null)[] = [];
let answers: Promise<(string | null)[]> | null = null;
const property = async (i: number) => {{
  answers ??= (async () => {{
    const out: (string | null)[] = CHECKS.map(() => null);
    for (let seed = 1; seed <= {SEEDS}; seed += 8) {{
      const runs = await Promise.all(Array.from({{ length: Math.min(8, {SEEDS} - seed + 1) }}, (_, k) => run(seed + k, {STEPS}, CHECKS)));
      for (const bads of runs) bads.forEach((b, j) => {{ out[j] ??= b; }});
    }}
    return out;
  }})();
  return (await answers)[i];
}};
"""


def gen_checks(lx: R.Lexicon, text: str, res: dict, grp: dict) -> tuple[str, list[str], int]:
    """(the harness and tests, stops, the number of tests)."""
    # the edit-like action: the one whose guard compares an input with the addressed record's field (differs)
    edit_action, desc_field = None, None
    for name in lx.actions:
        for g in grp[name]["guard"]:
            try:
                for a in GT.atoms((g if g.get("seam") else res[g["label"]])["cond"]):
                    if GT.form(a) == "differs":
                        edit_action, desc_field = name, a["right"]["detail"]["field"]
            except GT.Stop:
                pass
    ps = pools(lx, text, grp, res)
    m = re.search(rf"allocate the {re.escape(lx.key)} for \[(?P<a>[^\]]+)\]", text)
    creator = m["a"] if m else None
    tests, stops = [], []
    for label, body in checks(text):
        try:
            pred = predicate(lx, body, edit_action)
            i = len(tests)
            tests.append(f"CHECKS.push((h) => {pred});\n"
                         f"test({json.dumps(label + ' holds over ' + str(SEEDS) + ' seeded sequences of ' + str(STEPS) + ' calls')}, async () => {{\n"
                         f"  // {label}: {body}\n"
                         f"  assert.equal(await property({i}), null);\n}});\n")
        except Stop as e:
            stops.append(f"{label}: {e}")
    uses_creates = any("h.creates" in t for t in tests)
    return (harness(lx, ps, edit_action, desc_field, creator if uses_creates else None) + "\n" + "\n".join(tests),
            stops, len(tests))
