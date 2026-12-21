// ai-built: the replay check (app.sdd; unit `build: the live app takes sharing`, step 2: Kimi, forwarded by Scott
// 2026-12-08 8:52 PM Central, "save and continue play"). An order explorer generates seeded plays of the app, each a
// sequence of calls and failures, as many as it gives within a minute, each run on the previous build as it is made;
// then each play is replayed from genesis against this build. The clock and the ids are injected at the seam (Deps), and
// the seam's random source (link tokens, password salts, journal ids) is seeded per play, so a replay is deterministic
// and any divergence of the two final states is a real change. The clock jumps to each next due instant the store
// holds (an expiry, the end of a done task's week), and what is due is dispatched: the app keeps no scheduled job, so a
// due instant is read at the next call, which is what the jump exercises.
//
//   tsx app/replay.ts <previous build's demos/todo> [--seconds 60] [--seed 1] [--out REPLAY.md] [--label <its name>]
//
// The explorer plays the previous build's actions, its sharing module's among them (invite, accept, decline, accept and
// sign up, claim, recall, reassign) and its due-dates module's (set due date, clear due date, mark important, unmark
// important, move to list, read today, read completed), mostly where the caller may act (the lists they made or
// joined), with failures among them; a step of an action this build renamed (recall, then unclaim, now drop; claim,
// now take) is replayed under its new name, and a step of an action this build dropped (mark important and unmark
// important, which left with Favorite; read today and read completed, which left with the Today and Completed pages) is
// not replayed, its answer recorded as dropped.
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

type Build = { act: any; TABLES: any[]; MemoryStore: any; actions: Set<string>; openAppPlace?: (s: any, d: any) => Promise<string> };
async function load(dir: string): Promise<Build> {
  const app = await import(pathToFileURL(join(dir, "app/app.ts")).href);
  const mem = await import(pathToFileURL(join(dir, "store/memory.ts")).href);
  const flow = await import(pathToFileURL(join(dir, "app/gen/shared_todo_flow.ts")).href).catch(() => ({ flows: {} }));
  return { act: app.act, TABLES: app.TABLES, MemoryStore: mem.MemoryStore, actions: new Set(Object.keys(flow.flows ?? {})),
           openAppPlace: app.openAppPlace };
}
/** An action the previous build had under a name this build changed (Shared Todo's recall became unclaim, by Scott's
 *  "claim/unclaim", 2026-12-09 9:53 PM Central; claim and unclaim became take and drop, by his "(Take - Drop)",
 *  2026-12-16 12:13 PM Central): a play's step of it is replayed under this build's name. */
const RENAMED: Record<string, string[]> = { recall: ["unclaim", "drop"], claim: ["take"], unclaim: ["drop"] };
/** An action the previous build had that this build no longer has (mark important and unmark important left with
 *  Favorite, the task row's emoji in their place: Scott, 2026-12-16 12:45 PM Central; read today and read completed
 *  left with the Today and Completed pages: Scott, 2026-12-17 1:47 PM Central): a play's step of it is not replayed on
 *  this build. */
const DROPPED = new Set(["mark important", "unmark important", "read today", "read completed"]);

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
  async init() {
    this.store = new this.b.MemoryStore(); for (const t of this.b.TABLES) await this.store.declare(t);
    // a build with Calendar Time opens the app place before its first action, as its deployment does (App permission 39)
    await this.b.openAppPlace?.(this.store, this.deps());
  }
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
        const last = (kind?: string) => [...this.mails].reverse().find((x) => x.person === r.person && (!kind || x.mail.kind === kind));
        if (k === "link") { const m = last(); input["actor id"] = m?.mail.actorId ?? ""; input["link token"] = m?.mail.token ?? ""; }
        // an invitation's link of that person: its token (accept, decline), and its actor id too (accept and sign up)
        if (k === "invite") input["invitation token"] = last("list invitation")?.mail.token ?? "no-such-token-at-all-xx";
        if (k === "join") { const m = last("list invitation"); input["actor id"] = m?.mail.actorId ?? ""; input["invitation token"] = m?.mail.token ?? ""; }
        // the person's actor id, from any link mailed to them (reassign's new assignee)
        if (k === "new assignee") input[k] = last()?.mail.actorId ?? "no-such-actor";
        continue;
      }
      input[k] = this.value(r);
    }
    const session = s.who === null ? null : s.who === "stale" ? (this.stale[0] ?? "no-such-session") : (this.sessions[s.who] ?? "no-such-session");
    const person = (s.input as any).__person;
    delete input.__person;
    // the first of the action's later names this build has, where it lacks the name the play gives
    const action = this.b.actions.size && !this.b.actions.has(s.action)
      ? (RENAMED[s.action] ?? []).find((x) => this.b.actions.has(x)) ?? s.action : s.action;
    // a dropped action is not replayed; its session is still asked, by a read that writes nothing (read my lists), so a
    // session the step found ended counts the person signed out in both runs, as the previous build's call did
    const dropped = this.b.actions.size && !this.b.actions.has(action) && DROPPED.has(action);
    const out = dropped ? await this.b.act(this.store, this.deps(), "read my lists", session, {})
      : await this.b.act(this.store, this.deps(), action, session, input, (mail: any) => this.mails.push({ person, mail }));
    this.answers.push(dropped ? (out.tag === "left" ? out : { tag: "dropped" }) : out);
    // a session Validate answers invalid for (expired past its duration after a clock jump, or ended): both runs count
    // the person signed out, and the explorer signs them in again before acting as them
    if (out.tag === "left" && out.value?.tag === "invalid" && typeof s.who === "number" && this.sessions[s.who]) {
      this.stale.push(this.sessions[s.who]!); this.sessions[s.who] = null;
    }
    const ans = out.tag === "right" ? out.value.answer : undefined;
    if (out.tag === "right") {
      if (s.action === "make list") this.lists.push(ans);
      if (s.action === "add task") this.tasks.push(ans);
      if (["sign in", "finish sign up", "accept and sign up"].includes(s.action) && ans?.tag === "issued") this.sessions[person] = ans.value.sessionTokenDigest;
      if (s.action === "sign out" && typeof s.who === "number") { this.stale.push(this.sessions[s.who]!); this.sessions[s.who] = null; }
      // a reset ends every session of the person (Term ending a person's sessions): both runs count them signed out
      if (s.action === "finish reset" && typeof person === "number" && this.sessions[person]) {
        this.stale.push(this.sessions[person]!); this.sessions[person] = null;
      }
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
  // what each person may reach, as the previous build answered: the lists they made or joined, and each list's tasks,
  // so most steps act where the caller may (a play's failures are its own steps, not most of them)
  const reach = new Map<number, Set<number>>(), taskList: number[] = [], invitedTo = new Map<number, number>();
  const claimedBy = new Map<number, number>();   // task index -> the person whose claim the previous build recorded
  const go = async (s: Step) => {
    steps.push(s); seedSeam(seed * 7919 + steps.length);
    const lists = run.lists.length, tasks = run.tasks.length;
    await run.step(s);
    if (s.kind !== "call") return;
    const ok = run.answers[run.answers.length - 1]?.tag === "right", who = typeof s.who === "number" ? s.who : (s.input as any).__person;
    const at = (x: Ref | string | undefined) => (typeof x === "object" ? x.list : undefined);
    if (run.lists.length > lists && typeof who === "number") reach.set(who, (reach.get(who) ?? new Set()).add(lists));
    if (run.tasks.length > tasks) taskList[tasks] = at(s.refs["list id"])!;
    if (ok && s.action === "invite") invitedTo.set((s.input as any).__person, at(s.refs["list id"])!);
    const t = typeof s.refs["task id"] === "object" ? (s.refs["task id"] as Ref).task : undefined;
    if (ok && s.action === "claim" && t !== undefined && typeof who === "number") claimedBy.set(t, who);
    if (ok && (s.action === "recall" || s.action === "reassign") && t !== undefined) claimedBy.delete(t);
    if (ok && (s.action === "accept" || s.action === "accept and sign up") && typeof who === "number" && invitedTo.has(who))
      reach.set(who, (reach.get(who) ?? new Set()).add(invitedTo.get(who)!));
  };
  const listFor = (me: number | null) => {
    const mine = me === null ? [] : [...(reach.get(me) ?? [])];
    return mine.length && r() < 0.8 ? { list: pick(mine) } : run.lists.length ? { list: Math.floor(r() * run.lists.length) } : "no-such-list";
  };
  const taskFor = (me: number | null) => {
    const mine = me === null ? [] : [...(reach.get(me) ?? [])];
    const ts = taskList.map((l, i) => [l, i]).filter(([l]) => mine.includes(l)).map(([, i]) => i);
    return ts.length && r() < 0.8 ? { task: pick(ts) } : run.tasks.length ? { task: Math.floor(r() * run.tasks.length) } : "no-such-task";
  };
  // a person signed in, most of the time: a play's failures are its own steps, not every call of a signed-out person
  const someone = () => {
    const live = people.map((_, i) => i).filter((i) => run.sessions[i]);
    if (live.length && r() < 0.85) return live[Math.floor(r() * live.length)];
    return people.length ? Math.floor(r() * people.length) : null;
  };
  // the invited addresses no person holds yet, each a person of the play once they accept and sign up
  const minted: number[] = [];
  for (let i = 0; i < length; i++) {
    const k = r();
    const me = someone();
    const list = listFor(me);
    const task = taskFor(me);
    // a task's own list, where the task is the caller's to reach (most calls on a task carry its list)
    const taskList_ = typeof task === "object" && taskList[task.task] !== undefined && r() < 0.9 ? { list: taskList[task.task] } : list;
    // Shared Todo's sharing (the previous build's sharing module): a share of the steps once two people are in the play
    if (people.length >= 2 && r() < 0.3) {
      const j = r(), others = people.map((_, i) => i).filter((i) => i !== me && !minted.includes(i));
      const other = others.length ? pick(others) : Math.floor(r() * people.length);
      if (j < 0.22 && me !== null) {                 // invite a person of the play, a new address, or a bad one
        const fresh = r() < 0.35, bad = !fresh && r() < 0.1;
        const p = fresh ? people.length : other;
        if (fresh) { people.push({ email: `n${p}-${seed}@example.com`, password: `pass phrase of ${p} long` }); minted.push(p); }
        await go({ kind: "call", action: "invite", who: me, input: { email: bad ? "not an email" : people[p].email, __person: p },
                   refs: { "list id": list } });
      } else if (j < 0.44) {                         // accept, by the person the link was mailed to (or another)
        const asked = [...invitedTo.keys()].filter((x) => !minted.includes(x));
        const to = asked.length && r() < 0.9 ? pick(asked) : other;
        await go({ kind: "call", action: "accept", who: r() < 0.85 ? to : me, input: {}, refs: { invite: { person: to } } });
      } else if (j < 0.48) {
        await go({ kind: "call", action: "decline", who: other, input: {}, refs: { invite: { person: other } } });
      } else if (j < 0.58 && minted.length) {        // a new address joins from its link
        const p = pick(minted);
        await go({ kind: "call", action: "accept and sign up", who: null,
                   input: { email: people[p].email, password: r() < 0.2 ? "short" : people[p].password, "user name": `N${p}`, __person: p },
                   refs: { join: { person: p } } });
      } else if (j < 0.74) {
        await go({ kind: "call", action: "claim", who: me, input: {}, refs: { "list id": taskList_, "task id": task } });
      } else if (j < 0.88) {                         // recall (this build's unclaim), by the author or by the claimant
        const held = [...claimedBy.entries()];
        if (held.length && r() < 0.5) {
          const [t, by] = pick(held);
          await go({ kind: "call", action: "recall", who: r() < 0.6 ? by : me, input: {}, refs: { "list id": { list: taskList[t] }, "task id": { task: t } } });
        } else await go({ kind: "call", action: "recall", who: me, input: {}, refs: { "list id": taskList_, "task id": task } });
      } else {
        await go({ kind: "call", action: "reassign", who: me, input: {}, refs: { "list id": taskList_, "task id": task, "new assignee": { person: other } } });
      }
      continue;
    }
    // a password's derivation is the host's scrypt (about a quarter second each), so a play keeps few of them
    const live = people.some((_, i) => run.sessions[i]);
    if (people.length >= 2 && !live && r() < 0.9) {    // no one signed in: someone signs in, as a person comes back
      const p = Math.floor(r() * people.length);
      await go({ kind: "call", action: "sign in", who: null, input: { email: people[p].email, password: people[p].password, __person: p }, refs: {} });
      continue;
    }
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
      await go({ kind: "call", action: "edit task", who: me, input: { "new description": pick(["milk", "oats", ""]) }, refs: { "list id": taskList_, "task id": task } });
    } else if (k < 0.55) {
      await go({ kind: "call", action: "move task", who: me, input: { place: pick([1, 2, 3, 0, 99]) }, refs: { "list id": taskList_, "task id": task } });
    } else if (k < 0.62) {
      await go({ kind: "call", action: "complete", who: me, input: {}, refs: { "list id": taskList_, "task id": task } });
    } else if (k < 0.66) {
      await go({ kind: "call", action: "reopen task", who: me, input: {}, refs: { "list id": taskList_, "task id": task } });
    } else if (k < 0.70) {
      await go({ kind: "call", action: "delete task", who: me, input: {}, refs: { "list id": taskList_, "task id": task } });
    } else if (k < 0.73) {
      await go({ kind: "call", action: "restore task", who: me, input: {}, refs: { "list id": taskList_, "task id": task } });
    } else if (k < 0.78) {
      await go({ kind: "call", action: "read list", who: me, input: {}, refs: { "list id": list } });
    } else if (k < 0.86) {                          // the due-dates module: a due day, a heart, a move, its two reads
      const j = r();
      const days = ["2026-12-01", "2026-12-02", "2026-12-05", "2026-12-12", "2027-01-31", "2026-02-30", ""];
      if (j < 0.3) await go({ kind: "call", action: "set due date", who: me, input: { "due day": pick(days) }, refs: { "list id": taskList_, "task id": task } });
      else if (j < 0.4) await go({ kind: "call", action: "clear due date", who: me, input: {}, refs: { "list id": taskList_, "task id": task } });
      else if (j < 0.55) await go({ kind: "call", action: "mark important", who: me, input: {}, refs: { "list id": taskList_, "task id": task } });
      else if (j < 0.6) await go({ kind: "call", action: "unmark important", who: me, input: {}, refs: { "list id": taskList_, "task id": task } });
      else if (j < 0.75) await go({ kind: "call", action: "move to list", who: me, input: {}, refs: { "list id": taskList_, "task id": task, "new list id": list } });
      else if (j < 0.9) await go({ kind: "call", action: "read today", who: me, input: {}, refs: {} });
      else await go({ kind: "call", action: "read completed", who: me, input: {}, refs: { "list id": list } });
    } else if (k < 0.89) {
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
  { name: "the app place", table: /^places$|^journal places_journal$/,
    why: "the deployment opens the app place before the app's first action, Calendar Time's Open of America/Chicago under the declared place id, new with the due-dates build (App permission 38, App permission 39; Term app place)" },
  { name: "Favorite's hearts", table: /^favorites$|^journal favorites_journal$/,
    why: "Favorite leaves the app with the task row, and mark important and unmark important with it: the hearts the previous build kept are not carried over and its table is no longer declared, no migration, since the page holds no heart; set reaction's one emoji a task takes its place (Scott, 2026-12-16 12:45 PM Central: \"replace it with a default optional reaction field\"; the Atoms section, Reaction)" },
  { name: "Ordering's sequence key", table: /^entries$|^list_entries$/,
    why: "Ordering names a sequence by the sequence key the app supplies, kept in `sequence_key` where the build before kept the list id in `list_id` (Ordering Identity 1, Identity 2, State 1, Final Critique 9): each entry the same, its key under the new column, as app/migrate-ordering.ts carries the live ones",
    diff: (p, n) => p.replace(/"list_id":/, '"sequence_key":') === n },
  { name: "a deletion record's key values", table: /^deletion_records$/,
    why: "a deletion record carries the key values the call supplies, empty where it supplies none, and delete account supplies none (Deletion Record State 1, Operation 1, Term key values, Final Critique 9 to 11)",
    diff: (p, n) => { const x = JSON.parse(n); return x.key_values === "[]" && (delete x.key_values, JSON.stringify(x) === p); } },
  { name: "list Ordering's records", table: /^list_entries|^journal list_entries/,
    why: "Shared Todo keeps each person's lists in their own order: list Ordering, a second instance of Ordering, new with this build (Term list Ordering; App check 52, Term list touch)" },
  { name: "a used link's revoked by reference", table: /^credentials$/,
    why: "finish sign up and finish reset revoke a used link with the principal Verify answers as revoked_by_ref, where Todo's build passed `shared todo` (Shared Todo's rows; Credential Composition note 15)",
    diff: (p, n) => p.replace(/"revoked_by_ref":"[^"]*"/, "") === n.replace(/"revoked_by_ref":"[^"]*"/, "") },
  { name: "an invitation's record, Invitation rebuilt", table: /^invitations$/,
    why: "invite passes the invited email as the invitation's invitee reference, never an actor id (Term invited email; Scott, 2026-12-09 9:17 PM Central), and Invitation, rebuilt at 59a16f7c, mints an invitation id for each invitation (Invitation Identity 15) and keys its table by the token digest as `_id`",
    diff: (p, n) => invNorm(p) === invNorm(n) },
  { name: "an invitation's journal record, Invitation rebuilt", table: /^journal invitations_journal$/,
    why: "the journal record of Initiate, Accept, Decline and Revoke carries the record as above: the invited email as invitee, and the invitation id",
    diff: (p, n) => invNorm(p) === invNorm(n) },
  { name: "a used link's journal record", table: /^journal credentials_journal$/,
    why: "the journal record of the same Revoke carries the same revoked by reference (Credential Operation 48's record of the call)",
    diff: (p, n) => p.replace(/"revokedByRef":\{[^}]*\}|"revokedByRef":"[^"]*"/, "") === n.replace(/"revokedByRef":\{[^}]*\}|"revokedByRef":"[^"]*"/, "") },
];

/** An invitation's record (or its journal record) with what the rebuild and Term invited email change taken out: the
 *  invitee reference, the invitation id, and the key column's name. */
function invNorm(rec: string) {
  const o = JSON.parse(rec);
  const walk = (x: any): any => {
    if (Array.isArray(x)) return x.map(walk);
    if (!x || typeof x !== "object") return x;
    const out: any = {};
    // the previous build's row kept its key twice, as `token_digest` and as the key's JSON in `_id`; this build's keeps
    // the digest once, as `_id`
    const keyed = "token_digest" in x;
    for (const [k, v] of Object.entries(x)) {
      if (["invitee_ref", "inviteeRef", "invitation_id", "invitationId"].includes(k)) continue;
      if (k === "_id" && keyed) continue;
      out[k === "_id" ? "token_digest" : k] = walk(v);
    }
    return out;
  };
  return JSON.stringify(walk(o), Object.keys(walk(o)).sort());
}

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

/** Whether this build's run recalled, at an unclaim, a claim whose assignee was the caller: the caller's actor id from
 *  the links mailed to them, and an assignment of the step's task, of that assignee, standing recalled. */
function heldOwn(n: Run, s: { who: number | null | "stale"; refs: Record<string, any> }) {
  if (typeof s.who !== "number") return false;
  const actor = [...n.mails].reverse().find((x) => x.person === s.who)?.mail.actorId;
  const task = typeof s.refs["task id"] === "object" ? n.tasks[s.refs["task id"].task] : undefined;
  const rows = [...(n.store.image.tables.get("assignments")?.values() ?? [])].map((vs: any[]) => vs[vs.length - 1]?.row);
  return !!actor && !!task && rows.some((r: any) => r && r.task_ref === task && r.assignee_ref === actor && JSON.stringify(r.status).includes("recalled"));
}

/** The first step whose answers differ in the two runs, ids mapped, or none. */
function firstDiffering(a: Run, b: Run, steps: Step[], map: Map<string, string>): number | undefined {
  const fix = (v: any): any => typeof v === "string" ? v.replace(ID, (x) => map.get(x) ?? "<id>") : Array.isArray(v) ? v.map(fix)
    : v && typeof v === "object" ? Object.fromEntries(Object.entries(v).map(([k, x]) => [k, fix(x)])) : v;
  for (let i = 0; i < steps.length; i++) {
    const s = steps[i];
    // read list's answers change shape by intent (the emoji in place of the caller's heart); a dropped action has no
    // answer on this build
    if (s.kind !== "call" || s.action === "read list" || DROPPED.has(s.action)) continue;
    if (JSON.stringify(fix(a.answers[i])) !== JSON.stringify(fix(b.answers[i]))) return i;
  }
  return undefined;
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
    else if (s.action === "read list") why = "read list answers each task's emoji, its reaction name, its setter and the setter's shown name, in place of the caller's heart (App check 30; Term task's reaction), new with the task row";
    else if (s.action === "read today" || s.action === "read completed") why = "read today and read completed left the app with the Today and Completed pages (Scott, 2026-12-17 1:47 PM Central); the step is not replayed, and a read writes nothing";
    else if (DROPPED.has(s.action)) why = "mark important and unmark important left the app with Favorite; the step is not replayed (the task row, Reaction in Favorite's place)";
    else if (s.action === "recall") why = "recall is drop, gated on `member`: the person on a task drops their own claim, and anyone but the author is refused another's by App check 54 (App check 53, App check 54)";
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
  const named: Record<string, number> = {}, real: string[] = [], answers: Record<string, number> = {}, ownUnclaims: string[] = [];
  let steps = 0, jumps = 0, refusals = 0;
  const landed: Record<string, number> = {};   // the calls the previous build answered right, by action
  for (const p of plays) {
    const n = await replay(next, p.seed, p.steps);
    steps += p.steps.length; jumps += p.steps.filter((s) => s.kind === "jump").length;
    refusals += p.run.answers.filter((x) => x?.tag === "left").length;
    p.steps.forEach((s, i) => { if (s.kind === "call" && p.run.answers[i]?.tag === "right") landed[s.action] = (landed[s.action] ?? 0) + 1; });
    const map = idMap(p.run, n);
    const c = compare(state(p.run, map, new Set(map.values())), state(n, undefined, new Set(map.values())));
    for (const [k, v] of Object.entries(c.named)) named[k] = (named[k] ?? 0) + v;
    // a play whose first differing answer is a member's recall of their own claim, which the previous build refused
    // (`denied`, App permission 1) and this build's unclaim admits (App check 53): from that step on the two plays
    // hold different claims by intent, so its final states differ as a whole and the play is named, not failed
    const first = firstDiffering(p.run, n, p.steps, map);
    const own = first !== undefined && (p.steps[first] as any).action === "recall" && p.run.answers[first]?.value?.tag === "denied"
      && n.answers[first]?.tag === "right" && heldOwn(n, p.steps[first] as any);
    if (c.real.length && own) { ownUnclaims.push(`play ${p.seed}, step ${first + 1}`); continue; }
    real.push(...c.real.map((r) => `play ${p.seed}: ${r}`));
    for (const [k, v] of Object.entries(answersDiffer(p.run, n, p.steps, map))) answers[k] = (answers[k] ?? 0) + v;
  }
  unseedSeam();
  const lines = [
    "# Replay report", "",
    `Generated by demos/todo/app/replay.ts; never edited. The previous build: ${label}. This build: demos/todo.`, "",
    `Plays: ${plays.length} (the order explorer within ${seconds} s, seeds ${seed0} to ${seed0 + plays.length - 1}); steps: ${steps}, of which clock jumps ${jumps} and refused calls ${refusals} on the previous build.`, "",
    `Calls the previous build answered right, by action: ${Object.entries(landed).sort(([x], [y]) => (x < y ? -1 : 1)).map(([k, v]) => `${k} ${v}`).join(", ")}.`, "",
    `Divergences of the final states: ${real.length}.`, "",
    "## Intended differences, each named", "",
    ...Object.entries(named).map(([k, v]) => `- ${k}: ${v} records over all plays. ${INTENDED.find((i) => i.name === k)!.why}.`),
    ...(ownUnclaims.length ? [`- a member's unclaim of their own claim: ${ownUnclaims.length} plays (${ownUnclaims.join("; ")}), each matching the previous build's answers up to that step. The previous build's recall was the author's alone and refused it \`denied\`; this build's unclaim admits the person on a task (App check 53; Scott, 2026-12-09 9:54 and 9:58 PM Central), so from that step on the two plays hold different claims, and the play's final states are not compared further.`] : []),
    ...(Object.keys(named).length || ownUnclaims.length ? [] : ["- none met"]), "",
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
