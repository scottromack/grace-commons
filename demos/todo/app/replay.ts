// ai-built: the replay check (app.sdd; unit `build: the live app takes sharing`, step 2: Kimi, forwarded by Scott
// 2026-12-08 8:52 PM Central, "save and continue play"). An order explorer generates seeded plays of the app, each a
// sequence of calls and failures, as many as it gives within a minute, each run on the previous build as it is made;
// then each play is replayed from genesis against this build. The clock and the ids are injected at the seam (Deps), and
// the seam's random source (link tokens, password salts, journal ids) is seeded per play, so a replay is deterministic
// and any divergence of the two final states is a real change. The clock jumps to each next due instant the store
// holds (an expiry, the end of a done task's week), and what is due is dispatched: the app keeps no scheduled job, so a
// due instant is read at the next call, which is what the jump exercises.
//
//   tsx app/replay.ts <previous build's demos/todo> [--seconds 60] [--seed 1] [--out REPLAY.md]
//
// The final states are compared table by table (each record as it stands, and each journal), ids mapped by the answers
// that named them in both runs (a list id make list answered, a session sign in issued, an actor id a mail carried), and
// ids no answer named (a grant id, a journal id) compared as ids alone. Every difference is named: a change this build
// intends, with its rule, or a divergence, which fails the check.
import { createRequire, syncBuiltinESMExports } from "node:module";
import { pathToFileURL } from "node:url";
import { writeFileSync } from "node:fs";
import { join, resolve } from "node:path";

const require = createRequire(import.meta.url);
const crypto = require("node:crypto");
const realBytes = crypto.randomBytes, realUUID = crypto.randomUUID;

/** A seeded source (mulberry32), for the seam's random draws and the explorer's choices. */
function prng(seed: number) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
/** The seam's random source, seeded: crypto's randomBytes and randomUUID as every import of them sees them. */
function seedSeam(seed: number) {
  const r = prng(seed ^ 0x5eed);
  crypto.randomBytes = (n: number) => Buffer.from(Array.from({ length: n }, () => Math.floor(r() * 256)));
  crypto.randomUUID = () => [8, 4, 4, 4, 12].map((k) => Array.from({ length: k }, () => Math.floor(r() * 16).toString(16)).join("")).join("-");
  syncBuiltinESMExports();
}
function unseedSeam() { crypto.randomBytes = realBytes; crypto.randomUUID = realUUID; syncBuiltinESMExports(); }

type Build = { act: any; TABLES: any[]; MemoryStore: any };
async function load(dir: string): Promise<Build> {
  const app = await import(pathToFileURL(join(dir, "app/app.ts")).href);
  const mem = await import(pathToFileURL(join(dir, "store/memory.ts")).href);
  return { act: app.act, TABLES: app.TABLES, MemoryStore: mem.MemoryStore };
}

// ---- a play: symbolic steps, each naming people, lists, tasks and links by their place in the play

type Ref = { list?: number; task?: number; person?: number };
type Step =
  | { kind: "call"; action: string; who: number | null | "stale"; input: Record<string, unknown>; refs: Record<string, Ref | string> }
  | { kind: "jump"; to: number };

const DAY = 86_400_000;
const START = Date.parse("2026-12-01T12:00:00Z");

/** One build's run of a play: its store, its answers, and the play's symbols bound to this build's values. */
class Run {
  store: any; answers: any[] = []; mails: any[] = [];
  sessions: (string | null)[] = []; stale: string[] = [];
  lists: string[] = []; tasks: string[] = []; clock = START; n = 0;
  constructor(readonly b: Build, readonly tag: string) {}
  async init() { this.store = new this.b.MemoryStore(); for (const t of this.b.TABLES) await this.store.declare(t); }
  deps() { return { clock: () => new Date(this.clock).toISOString(), id: () => `${this.tag}-${++this.n}` }; }
  value(ref: Ref | string): unknown {
    if (typeof ref === "string") return ref;
    if (ref.list !== undefined) return this.lists[ref.list] ?? `no-list-${ref.list}`;
    if (ref.task !== undefined) return this.tasks[ref.task] ?? `no-task-${ref.task}`;
    return undefined;
  }
  async step(s: Step) {
    if (s.kind === "jump") { this.clock = s.to; this.answers.push({ jump: s.to }); return; }
    this.clock += 1000;
    const input: Record<string, unknown> = { ...s.input };
    for (const [k, r] of Object.entries(s.refs)) {
      if (typeof r === "object" && r.person !== undefined) {   // a mail's link of that person: its parts
        const m = [...this.mails].reverse().find((x) => x.person === r.person && (!k.startsWith("link") || true));
        if (k === "link") { input["actor id"] = m?.mail.actorId ?? ""; input["link token"] = m?.mail.token ?? ""; }
        continue;
      }
      input[k] = this.value(r);
    }
    const session = s.who === null ? null : s.who === "stale" ? (this.stale[0] ?? "no-such-session") : (this.sessions[s.who] ?? "no-such-session");
    const person = (s.input as any).__person;
    delete input.__person;
    const out = await this.b.act(this.store, this.deps(), s.action, session, input, (mail: any) => this.mails.push({ person, mail }));
    this.answers.push(out);
    const ans = out.tag === "right" ? out.value.answer : undefined;
    if (out.tag === "right") {
      if (s.action === "make list") this.lists.push(ans);
      if (s.action === "add task") this.tasks.push(ans);
      if (["sign in", "finish sign up"].includes(s.action) && ans?.tag === "issued") this.sessions[person] = ans.value.sessionTokenDigest;
      if (s.action === "sign out" && typeof s.who === "number") { this.stale.push(this.sessions[s.who]!); this.sessions[s.who] = null; }
    }
  }
  /** The due instants the store holds after now: an expiry (a session's, a credential's), a done task's week end. */
  dueAfter(): number | undefined {
    const ds: number[] = [];
    for (const [name, rows] of this.store.image.tables as Map<string, Map<string, any[]>>) {
      for (const versions of rows.values()) {
        const row = versions[versions.length - 1]?.row;
        if (!row) continue;
        for (const [col, v] of Object.entries(row)) {
          if (typeof v !== "string" || !/^\d{4}-\d\d-\d\dT/.test(v)) continue;
          if (/expires|expiry/.test(col)) ds.push(Date.parse(v));
          if (name === "tasks" && /completed/.test(col)) ds.push(Date.parse(v) + 7 * DAY);
        }
      }
    }
    return ds.filter((d) => d > this.clock).sort((x, y) => x - y)[0];
  }
}

/** The order explorer: a seeded walk over the previous build's actions, each step chosen from the play's state as the
 *  previous build answered it, failures among them (a stale session, another person's list, an unknown id, a malformed
 *  input, a wrong password, a short one), and clock jumps to the next due instant. */
async function explore(prev: Build, seed: number, length: number): Promise<{ steps: Step[]; run: Run }> {
  const r = prng(seed), pick = <T>(xs: T[]) => xs[Math.floor(r() * xs.length)];
  const run = new Run(prev, "p"); await run.init();
  const steps: Step[] = [];
  const people: { email: string; password: string }[] = [];
  const go = async (s: Step) => { steps.push(s); seedSeam(seed * 7919 + steps.length); await run.step(s); };
  // a person signed in, most of the time: a play's failures are its own steps, not every call of a signed-out person
  const someone = () => {
    const live = people.map((_, i) => i).filter((i) => run.sessions[i]);
    if (live.length && r() < 0.85) return live[Math.floor(r() * live.length)];
    return people.length ? Math.floor(r() * people.length) : null;
  };
  for (let i = 0; i < length; i++) {
    const k = r();
    const me = someone();
    const list = run.lists.length ? { list: Math.floor(r() * run.lists.length) } : "no-such-list";
    const task = run.tasks.length ? { task: Math.floor(r() * run.tasks.length) } : "no-such-task";
    // a password's derivation is the host's scrypt (about a quarter second each), so a play keeps few of them
    if (people.length < 2 || (k < 0.02 && people.length < 4)) {   // a person signs up through the mailed link
      const p = people.length, email = `p${p}-${seed}@example.com`, password = `pass phrase of ${p} long`;
      people.push({ email, password });
      await go({ kind: "call", action: "request sign up", who: null, input: { email, __person: p }, refs: {} });
      await go({ kind: "call", action: "finish sign up", who: null, input: { email, password, "user name": `P${p}`, __person: p },
                 refs: { link: { person: p } } });
    } else if (k < 0.05 && me !== null) {           // sign in, sometimes with the wrong password
      const bad = r() < 0.3;
      await go({ kind: "call", action: "sign in", who: null,
                 input: { email: people[me].email, password: bad ? "wrong password here" : people[me].password, __person: me }, refs: {} });
    } else if (k < 0.08 && me !== null) {
      await go({ kind: "call", action: "sign out", who: me, input: {}, refs: {} });
    } else if (k < 0.10 && me !== null) {           // a reset, sometimes with a short password
      await go({ kind: "call", action: "request reset", who: null, input: { email: people[me].email, __person: me }, refs: {} });
      const pw = r() < 0.3 ? "short" : people[me].password;
      await go({ kind: "call", action: "finish reset", who: null, input: { email: people[me].email, "new password": pw, __person: me },
                 refs: { link: { person: me } } });
    } else if (k < 0.24) {
      await go({ kind: "call", action: "make list", who: me, input: { name: pick(["Home", "Work", "Shop", ""]) }, refs: {} });
    } else if (k < 0.27) {
      await go({ kind: "call", action: "rename list", who: me, input: { name: pick(["A", "B", 7]) }, refs: { "list id": list } });
    } else if (k < 0.29) {
      await go({ kind: "call", action: "delete list", who: me, input: {}, refs: { "list id": list } });
    } else if (k < 0.45) {
      await go({ kind: "call", action: "add task", who: me, input: { description: pick(["milk", "eggs", "bread", "tea", " ", "x".repeat(1100)]),
                 ...(r() < 0.3 ? { note: "a note" } : {}) }, refs: { "list id": list } });
    } else if (k < 0.50) {
      await go({ kind: "call", action: "edit task", who: me, input: { "new description": pick(["milk", "oats", ""]) }, refs: { "list id": list, "task id": task } });
    } else if (k < 0.55) {
      await go({ kind: "call", action: "move task", who: me, input: { place: pick([1, 2, 3, 0, 99]) }, refs: { "list id": list, "task id": task } });
    } else if (k < 0.62) {
      await go({ kind: "call", action: "complete", who: me, input: {}, refs: { "list id": list, "task id": task } });
    } else if (k < 0.66) {
      await go({ kind: "call", action: "reopen task", who: me, input: {}, refs: { "list id": list, "task id": task } });
    } else if (k < 0.70) {
      await go({ kind: "call", action: "delete task", who: me, input: {}, refs: { "list id": list, "task id": task } });
    } else if (k < 0.73) {
      await go({ kind: "call", action: "restore task", who: me, input: {}, refs: { "list id": list, "task id": task } });
    } else if (k < 0.82) {
      await go({ kind: "call", action: "read list", who: me, input: {}, refs: { "list id": list } });
    } else if (k < 0.88) {
      await go({ kind: "call", action: "read my lists", who: r() < 0.1 ? "stale" : me, input: {}, refs: {} });
    } else if (k < 0.90) {
      await go({ kind: "call", action: "read my email", who: me, input: {}, refs: {} });
    } else if (k < 0.95) {
      const to = run.dueAfter();
      if (to !== undefined) await go({ kind: "jump", to: to + 1 });
    } else {
      await go({ kind: "jump", to: run.clock + Math.floor(r() * 3) * DAY + 3_600_000 });
    }
  }
  return { steps, run };
}

async function replay(b: Build, seed: number, steps: Step[]): Promise<Run> {
  const run = new Run(b, "n"); await run.init();
  for (let i = 0; i < steps.length; i++) { seedSeam(seed * 7919 + i + 1); await run.step(steps[i]); }
  return run;
}

// ---- the comparison

const isId = (v: unknown) => typeof v === "string" && /^[pn]-\d+$/.test(v);
const ID = /\b[pn]-\d+\b/g;
/** prev id -> this build's id, from the answers and mails the two runs gave at the same steps. */
function idMap(a: Run, b: Run): Map<string, string> {
  const m = new Map<string, string>();
  const walk = (x: any, y: any) => {
    if (isId(x) && typeof y === "string") { if (!m.has(x)) m.set(x, y); return; }
    if (x && y && typeof x === "object" && typeof y === "object")
      for (const k of Object.keys(x)) if (k in y) walk(x[k], y[k]);
  };
  a.answers.forEach((x, i) => walk(x, b.answers[i]));
  a.mails.forEach((x, i) => walk(x.mail, b.mails[i]?.mail));
  return m;
}
/** The final state: each table's records as they stand and each journal, ids mapped where the answers named them. */
function state(run: Run, map?: Map<string, string>, mapped?: Set<string>): Map<string, string[]> {
  const fix = (v: any): any => {
    if (typeof v === "string") {
      // every id in the value, a key's JSON and a scope (`<list id>:author`) among them: an id the answers named in
      // both runs as the id this build gave it; any other id, and a seeded journal id, as an id alone
      const s = v.replace(ID, (x) => (map && map.has(x) ? map.get(x)! : mapped && mapped.has(x) ? x : "<id>"));
      return /^[0-9a-f]{8}-[0-9a-f]{4}-/.test(s) ? "<id>" : s;
    }
    if (Array.isArray(v)) return v.map(fix);
    if (v && typeof v === "object") return Object.fromEntries(Object.entries(v).map(([k, x]) => [k, fix(x)]));
    return v;
  };
  const out = new Map<string, string[]>();
  for (const [name, rows] of run.store.image.tables as Map<string, Map<string, any[]>>) {
    const recs = [...rows.values()].map((vs) => vs[vs.length - 1]?.row).filter(Boolean).map((r) => JSON.stringify(fix(r)));
    out.set(name, recs.sort());
  }
  for (const [name, j] of run.store.image.journals as Map<string, Map<string, any>>) {
    const recs = [...j.values()].map((r) => JSON.stringify(fix(r)));
    out.set(`journal ${name}`, recs.sort());
  }
  return out;
}

/** The differences this build intends, each by its rule: a difference matched here is named in the report. */
const INTENDED: { name: string; table: RegExp; why: string; diff?: (prev: string, next: string) => boolean }[] = [
  { name: "list Ordering's records", table: /^list_entries|^journal list_entries/,
    why: "Shared Todo keeps each person's lists in their own order: list Ordering, a second instance of Ordering, new with this build (Term list Ordering; App check 52, Term list touch)" },
  { name: "a used link's revoked by reference", table: /^credentials$/,
    why: "finish sign up and finish reset revoke a used link with the principal Verify answers as revoked_by_ref, where Todo's build passed `shared todo` (Shared Todo's rows; Credential Composition note 15)",
    diff: (p, n) => p.replace(/"revoked_by_ref":"[^"]*"/, "") === n.replace(/"revoked_by_ref":"[^"]*"/, "") },
  { name: "a used link's journal record", table: /^journal credentials_journal$/,
    why: "the journal record of the same Revoke carries the same revoked by reference (Credential Operation 48's record of the call)",
    diff: (p, n) => p.replace(/"revokedByRef":\{[^}]*\}|"revokedByRef":"[^"]*"/, "") === n.replace(/"revokedByRef":\{[^}]*\}|"revokedByRef":"[^"]*"/, "") },
];

function compare(a: Map<string, string[]>, b: Map<string, string[]>) {
  const named: Record<string, number> = {}, real: string[] = [];
  for (const t of new Set([...a.keys(), ...b.keys()])) {
    const x = a.get(t) ?? [], y = b.get(t) ?? [];
    const onlyX = x.filter((r) => !y.includes(r)), onlyY = y.filter((r) => !x.includes(r));
    if (!onlyX.length && !onlyY.length) continue;
    const intent = INTENDED.find((i) => i.table.test(t) && (!i.diff || (onlyX.length === onlyY.length
      && onlyX.every((p) => onlyY.some((n) => i.diff!(p, n))))));
    if (intent) named[intent.name] = (named[intent.name] ?? 0) + Math.max(onlyX.length, onlyY.length);
    else real.push(`${t}: previous only ${JSON.stringify(onlyX.slice(0, 2))}; this build only ${JSON.stringify(onlyY.slice(0, 2))}`);
  }
  return { named, real };
}

/** Answers that differ, by action and reason: informative, since the check is on the final states. */
function answersDiffer(a: Run, b: Run, steps: Step[], map: Map<string, string>) {
  const out: Record<string, number> = {};
  const fix = (v: any): any => typeof v === "string" ? v.replace(ID, (x) => map.get(x) ?? (x.startsWith("n-") && [...map.values()].includes(x) ? x : "<id>")) : Array.isArray(v) ? v.map(fix)
    : v && typeof v === "object" ? Object.fromEntries(Object.entries(v).map(([k, x]) => [k, fix(x)])) : v;
  steps.forEach((s, i) => {
    if (s.kind !== "call") return;
    const x = JSON.stringify(fix(a.answers[i])), y = JSON.stringify(fix(b.answers[i]));
    if (x === y) return;
    let why = "other";
    if (s.action === "read my lists") why = "read my lists answers the caller's order of lists and each author's shown name (App check 11, App check 12)";
    else if (s.action === "read list") why = "read list carries each task's assignment and history and a done task's completer's shown name (App check 24 to App check 26)";
    out[`${s.action}: ${why}`] = (out[`${s.action}: ${why}`] ?? 0) + 1;
  });
  return out;
}

async function main() {
  const argv = process.argv.slice(2);
  const prevDir = resolve(argv[0]);
  const opt = (k: string, d: string) => (argv.includes(k) ? argv[argv.indexOf(k) + 1] : d);
  const seconds = Number(opt("--seconds", "60")), seed0 = Number(opt("--seed", "1")), out = opt("--out", "");
  const label = opt("--label", prevDir);
  const prev = await load(prevDir), next = await load(resolve(import.meta.dirname, ".."));
  const t0 = Date.now(), plays: { seed: number; steps: Step[]; run: Run }[] = [];
  for (let seed = seed0; Date.now() - t0 < seconds * 1000; seed++) plays.push({ seed, ...(await explore(prev, seed, 30 + (seed % 3) * 15)) });
  const named: Record<string, number> = {}, real: string[] = [], answers: Record<string, number> = {};
  let steps = 0, jumps = 0, refusals = 0;
  for (const p of plays) {
    const n = await replay(next, p.seed, p.steps);
    steps += p.steps.length; jumps += p.steps.filter((s) => s.kind === "jump").length;
    refusals += p.run.answers.filter((x) => x?.tag === "left").length;
    const map = idMap(p.run, n);
    const c = compare(state(p.run, map, new Set(map.values())), state(n, undefined, new Set(map.values())));
    for (const [k, v] of Object.entries(c.named)) named[k] = (named[k] ?? 0) + v;
    real.push(...c.real.map((r) => `play ${p.seed}: ${r}`));
    for (const [k, v] of Object.entries(answersDiffer(p.run, n, p.steps, map))) answers[k] = (answers[k] ?? 0) + v;
  }
  unseedSeam();
  const lines = [
    "# Replay report", "",
    `Generated by demos/todo/app/replay.ts; never edited. The previous build: ${label}. This build: demos/todo.`, "",
    `Plays: ${plays.length} (the order explorer within ${seconds} s, seeds ${seed0} to ${seed0 + plays.length - 1}); steps: ${steps}, of which clock jumps ${jumps} and refused calls ${refusals} on the previous build.`, "",
    `Divergences of the final states: ${real.length}.`, "",
    "## Intended differences, each named", "",
    ...Object.entries(named).map(([k, v]) => `- ${k}: ${v} records over all plays. ${INTENDED.find((i) => i.name === k)!.why}.`),
    ...(Object.keys(named).length ? [] : ["- none met"]), "",
    "## Answers that differ (the check is on the final states; these are named for review)", "",
    ...Object.entries(answers).map(([k, v]) => `- ${k}: ${v} calls`), ...(Object.keys(answers).length ? [] : ["- none"]), "",
    "## Divergences", "", ...(real.length ? real.slice(0, 50).map((r) => `- ${r}`) : ["- none"]), "",
  ];
  if (out) writeFileSync(out, lines.join("\n"));
  console.log(lines.slice(0, 8).join("\n"));
  console.log(`intended: ${JSON.stringify(named)}\nanswers: ${JSON.stringify(answers)}`);
  for (const r of real.slice(0, 10)) console.log("DIVERGENCE " + r.slice(0, 600));
  process.exit(real.length ? 1 : 0);
}

await main();
