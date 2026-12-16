// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/due-date.idd by tools/grace/gen_tests.py: two tests for each guard,
// one where it fires and one where it does not, each named by the rule it tests, then one test for
// each world of each case-table row (tools/grace/gen_cases.py), named by the row's line, then a property test
// for each Check over seeded call sequences (tools/grace/gen_checks.py).
// not the service's: line 84: database refuses the write answers [Storage Failure], the runtime's arm (Execution Contract Read 4)
// not the service's: line 85: its read of the database fails answers `state-unavailable`, the runtime's arm (Execution Contract Read 1, Execution Contract Read 3)
// no test of its own, line 86: any call, more than one refusal applies answers the refusal listed first on the action's refuses line; its clauses are the guards' (Execution Contract Refusal 1)
import { test } from "node:test";
import assert from "node:assert/strict";
import { clear, read, set_ } from "./due_date_service.js";
import { rt } from "./due-date-test-runtime.js";

const outcome = (r: any) => r.tag === "left" ? `left:${r.value.tag}` : "right";
const changed = (a: any, b: any) => Object.keys(a).filter((f) => JSON.stringify(a[f]) !== JSON.stringify(b[f])).sort();

test("Operation 1 fires (1 of 2): [Set] answers invalidItemReference", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", dueDates: [
      { itemReference: "d1", dueDay: "2026-12-09" },
      { itemReference: "d2", dueDay: "2026-12-09" },
      { itemReference: "d3", dueDay: "2026-12-09" }] };
  assert.equal(outcome(await set_(rt, inj, "  ", "2026-12-09")), "left:invalidItemReference");
});

test("Operation 1 fires (2 of 2): [Set] answers invalidItemReference", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", dueDates: [
      { itemReference: "d1", dueDay: "2026-12-09" },
      { itemReference: "d2", dueDay: "2026-12-09" },
      { itemReference: "d3", dueDay: "2026-12-09" }] };
  assert.equal(outcome(await set_(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "2026-12-09")), "left:invalidItemReference");
});

test("Operation 1 does not fire: [Set] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", dueDates: [
      { itemReference: "d1", dueDay: "2026-12-09" },
      { itemReference: "d2", dueDay: "2026-12-09" },
      { itemReference: "d3", dueDay: "2026-12-09" }] };
  assert.equal(outcome(await set_(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "2026-12-09")), "right");
});

test("Operation 2 fires: [Set] answers invalidItemReference", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", dueDates: [
      { itemReference: "d1", dueDay: "2026-12-09" },
      { itemReference: "d2", dueDay: "2026-12-09" },
      { itemReference: "d3", dueDay: "2026-12-09" }] };
  assert.equal(outcome(await set_(rt, inj, "x\udc00", "2026-12-09")), "left:invalidItemReference");
});

test("Operation 2 does not fire: [Set] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", dueDates: [
      { itemReference: "d1", dueDay: "2026-12-09" },
      { itemReference: "d2", dueDay: "2026-12-09" },
      { itemReference: "d3", dueDay: "2026-12-09" }] };
  assert.equal(outcome(await set_(rt, inj, "d1", "2026-12-09")), "right");
});

test("Operation 3 fires (1 of 2): [Set] answers invalidDate", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", dueDates: [
      { itemReference: "d1", dueDay: "2026-12-09" },
      { itemReference: "d2", dueDay: "2026-12-09" },
      { itemReference: "d3", dueDay: "2026-12-09" }] };
  assert.equal(outcome(await set_(rt, inj, "d1", "  ")), "left:invalidDate");
});

test("Operation 3 fires (2 of 2): [Set] answers invalidDate", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", dueDates: [
      { itemReference: "d1", dueDay: "2026-12-09" },
      { itemReference: "d2", dueDay: "2026-12-09" },
      { itemReference: "d3", dueDay: "2026-12-09" }] };
  assert.equal(outcome(await set_(rt, inj, "d1", "2026-02-29")), "left:invalidDate");
});

test("Operation 3 fires (2 of 2) (below the first): [Set] answers invalidDate", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", dueDates: [
      { itemReference: "d1", dueDay: "2026-12-09" },
      { itemReference: "d2", dueDay: "2026-12-09" },
      { itemReference: "d3", dueDay: "2026-12-09" }] };
  assert.equal(outcome(await set_(rt, inj, "d1", "0000-12-31")), "left:invalidDate");
});

test("Operation 3 does not fire: [Set] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", dueDates: [
      { itemReference: "d1", dueDay: "2026-12-09" },
      { itemReference: "d2", dueDay: "2026-12-09" },
      { itemReference: "d3", dueDay: "2026-12-09" }] };
  assert.equal(outcome(await set_(rt, inj, "d1", "2026-12-09")), "right");
});

test("Operation 4 fires: [Set] answers invalidDate", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", dueDates: [
      { itemReference: "d1", dueDay: "2026-12-09" },
      { itemReference: "d2", dueDay: "2026-12-09" },
      { itemReference: "d3", dueDay: "2026-12-09" }] };
  assert.equal(outcome(await set_(rt, inj, "d1", "x\udc00")), "left:invalidDate");
});

test("Operation 4 does not fire: [Set] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", dueDates: [
      { itemReference: "d1", dueDay: "2026-12-09" },
      { itemReference: "d2", dueDay: "2026-12-09" },
      { itemReference: "d3", dueDay: "2026-12-09" }] };
  assert.equal(outcome(await set_(rt, inj, "d1", "2026-12-09")), "right");
});


// -- the property harness: seeded call sequences over an applied store (gen_checks.py) --
const present = (v: any) => v !== undefined && v !== null && !(typeof v === "object" && v.tag === "none");
const val = (v: any) => (v && typeof v === "object" && "tag" in v ? v.value : v);
const firstBad = (xs: any[], bad: (x: any) => boolean) => { const x = xs.find(bad); return x === undefined ? null : JSON.stringify(x).slice(0, 300); };
const mulberry32 = (a: number) => () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const ACTIONS: any = {"Set": {"fn": "set_", "inputs": ["item reference", "due day"], "pools": {"item reference": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "t99", "  ", "x\udc00"], "kinds": ["key"]}, "due day": {"vals": ["2026-12-09", "2026-12-09", "2026-12-10", "2028-02-29", "2026-02-29", "0000-12-31", "not a date", "  ", "x\udc00"], "kinds": []}}}, "Clear": {"fn": "clear", "inputs": ["item reference"], "pools": {"item reference": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}, "Read": {"fn": "read", "inputs": ["item reference"], "pools": {"item reference": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}};
const FNS: any = { "set_": set_, "clear": clear, "read": read };
class History {
  store = new Map<string, any>(); versions = new Map<string, any[]>(); deleted = new Set<string>();
  edits: any[] = []; journal: any[] = [];
  records() { return [...this.store.values()]; }
  versionsByKey() { return [...this.versions.values()]; }
}
async function run(seed: number, steps: number, checks: ((h: History) => string | null)[]) {
  const bads: (string | null)[] = checks.map(() => null);
  const rnd = mulberry32(seed); const h = new History(); let next = 1;
  const pick = (xs: any[]) => xs[Math.floor(rnd() * xs.length)];
  const t0 = Date.parse("2026-11-20T09:00:00Z");
  for (let s = 0; s < steps; s++) {
    const name = pick(Object.keys(ACTIONS)); const a = ACTIONS[name];
    const args = a.inputs.map((i: string) => {
      const p = a.pools[i]; const keys = [...h.store.keys()];
      const fromStore = p.kinds.includes("text-of-store") ? h.records().map((t: any) => t.itemReference) : [];
      const pool = [...p.vals, ...(p.kinds.includes("key") ? [...keys, ...keys, ...h.deleted] : []), ...fromStore, ...fromStore];
      return pick(pool);
    });
    const inj = { now: new Date(t0 + s * 60000).toISOString().replace(".000Z", "Z"), allocatedDueDateId: `n${next}`,
      dueDates: h.records() };
    const r: any = await FNS[a.fn](rt, inj, ...args);
    if (r.tag !== "right") continue;
    if (r.value.writes.some((w: any) => w.tag === "record" && w.value.itemReference === inj.allocatedDueDateId)) next++;
    if (name === null) {
      const before = h.store.get(args[0]);
      const w = r.value.writes.find((w: any) => w.tag === "record");
      h.edits.push({ before, after: w ? w.value : undefined, answer: r.value.answer, input: args[1] });
    }
    for (const w of r.value.writes) {
      if (w.tag === "record") { h.store.set(w.value.itemReference, w.value);
        h.versions.set(w.value.itemReference, [...(h.versions.get(w.value.itemReference) ?? []), w.value]); }
      else if (w.tag === "takeOut") { h.store.delete(w.value.itemReference); h.deleted.add(w.value.itemReference); }
      else h.journal.push(w.value);
    }
    for (const [i, check] of checks.entries()) {
      if (bads[i] !== null) continue;
      const bad = check(h);
      if (bad) bads[i] = `seed ${seed} step ${s} ([${name}] ${JSON.stringify(args).slice(0, 120)}): ${bad}`;
    }
    if (bads.every((b) => b !== null)) break;
  }
  return bads;
}
// No check moves a call, so each sequence runs once and every check is read at every step of it; a check's answer
// is its first failure in seed order, as a run of its own would find. Sequences run eight at a time.
const CHECKS: ((h: History) => string | null)[] = [];
let answers: Promise<(string | null)[]> | null = null;
const property = async (i: number) => {
  answers ??= (async () => {
    const out: (string | null)[] = CHECKS.map(() => null);
    for (let seed = 1; seed <= 200; seed += 8) {
      const runs = await Promise.all(Array.from({ length: Math.min(8, 200 - seed + 1) }, (_, k) => run(seed + k, 40, CHECKS)));
      for (const bads of runs) bads.forEach((b, j) => { out[j] ??= b; });
    }
    return out;
  })();
  return (await answers)[i];
};

CHECKS.push((h) => firstBad(h.records(), (t) => !(present(t.itemReference) && present(t.dueDay))));
test("Check 1.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.1: An auditor MUST find EVERY due date carrying item reference AND due day (State 1).
  assert.equal(await property(0), null);
});

// no test of its own: Check 2.1, held by the key: the store keeps one due date for each item reference (Identity 1), so a call sequence cannot break it (An auditor MUST find no two due dates sharing an item reference (Invariant 1.1).)

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => vs.some((v) => JSON.stringify(v.itemReference) !== JSON.stringify(vs[0].itemReference))));
test("Check 3.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.1: An auditor MUST find EVERY version of a due date carrying the item reference of the due date's first version (Invariant 2.1).
  assert.equal(await property(1), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => !((s: any) => { const m = typeof s === "string" ? /^(\d{4})-(\d{2})-(\d{2})$/.exec(s) : null; if (!m) return false; const y = +m[1], mo = +m[2], d = +m[3]; const leap = y % 4 === 0 && (y % 100 !== 0 || y % 400 === 0); const n = mo === 2 ? (leap ? 29 : 28) : [4, 6, 9, 11].includes(mo) ? 30 : 31; return mo >= 1 && mo <= 12 && d >= 1 && d <= n && s >= "0001-01-01" && s <= "9999-12-31"; })(t.dueDay)));
test("Check 4.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 4.1: An auditor MUST find no due date whose due day IS NOT IN the date range (Invariant 3.1).
  assert.equal(await property(2), null);
});
