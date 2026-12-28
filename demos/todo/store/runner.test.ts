// ai-built: the runner's tests (runner.test.sdd), run with Task's generated service, table and read plans against
// the store GRACE_STORE names: two calls racing for one record, a commit that fails midway, a check that keeps
// failing, a failed read, a lost answer, and the time one action takes.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import * as service from "../task/gen/task_service.js";
import { table, plans } from "../task/gen/task_store.js";
import { rt } from "../runtime/runtime.js";
import { run, type Atom, type Deps } from "./runner.js";
import { Conflict, NoAnswer, type Rec, type Store } from "./store.js";
import { end, fresh, journalCount, kind, unreachable } from "./fixtures.js";

after(end);
const atom: Atom = { service: service as any, table, plans, rt, journal: "tasks_journal" };
let ids = 0;
const deps = (more: Partial<Deps> = {}): Deps => ({ clock: () => new Date().toISOString(), id: () => `t${++ids}`, ...more });
const task = (id: string, list = "l1"): Rec => ({ description: `d ${id}`, addedAt: "2026-11-20T09:00:00Z",
  lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: id, listId: list,
  state: { tag: "pending" } });
const seeded = async (...recs: Rec[]) => {
  const s = fresh(); await s.declare(table);
  if (recs.length) await s.commit(recs.map((r) => ({ kind: "put" as const, table, record: r })), []);
  return s;
};
const now = async (s: Store, id: string) => (await s.readKey(await s.snapshot(), table, id))?.record;
/** A store that does what the inner one does, with one change to commit. */
const wrap = (s: Store, commit: Store["commit"]): Store => Object.assign(Object.create(Object.getPrototypeOf(s)), s, { commit });

test("two calls racing for one record: one commits, the other is decided again on the new state", async () => {
  const s = await seeded(task("t1"));
  let tries = 0;
  const a = await run(s, atom, deps({ beforeCommit: async (attempt) => {
    tries = attempt;
    if (attempt === 1) assert.equal((await run(s, atom, deps(), "complete", ["t1", "bea"])).tag, "right");
  } }), "complete", ["t1", "abe"]);
  // abe decided on t1 pending, bea committed in between, abe's check failed, abe read again: t1 is done
  assert.deepEqual(a, { tag: "left", value: { tag: "notPending" } });
  assert.equal(tries, 1, "the second decision refused, so it reached no commit");
  assert.deepEqual((await now(s, "t1"))!.completedBy, { tag: "given", value: "bea" });
  assert.equal(await journalCount(s, "tasks_journal"), 1);
});

test("two adds of one description racing on one list: one task stands, both answer its id", async () => {
  const s = await seeded();
  const [a, b] = await Promise.all([run(s, atom, deps(), "add", ["l1", "milk", ""]), run(s, atom, deps(), "add", ["l1", "milk", ""])]);
  assert.equal(a.tag, "right"); assert.equal(b.tag, "right");
  assert.equal((a as any).value.answer, (b as any).value.answer);
  const all = await s.readSet(await s.snapshot(), table, [{ field: "listId", value: "l1" }]);
  assert.equal(all.length, 1);
});

test("a commit that fails midway: the call answers storage-failure and nothing of it is visible", async () => {
  const s = await seeded(task("a"), task("b"), task("c"), task("d", "l2"));
  // the database refuses the third statement of the commit: a record with no key
  const bad = wrap(s, (writes, checks) => s.commit([...writes.slice(0, 2), { kind: "put", table, record: { ...task("x"), taskId: null } }, ...writes.slice(2)], checks));
  assert.deepEqual(await run(bad, atom, deps(), "deleteListTasks", ["l1"]), { tag: "left", value: { tag: "storageFailure" } });
  assert.equal((await s.readSet(await s.snapshot(), table, [])).length, 4);
  assert.equal(await journalCount(s, "tasks_journal"), 0);
});

test("a check that fails on every try answers storage-failure after five tries", async () => {
  const s = await seeded(task("t1"));
  let n = 0;
  const busy = wrap(s, async () => { n++; throw new Conflict("check:0"); });
  assert.deepEqual(await run(busy, atom, deps(), "complete", ["t1", "abe"]), { tag: "left", value: { tag: "storageFailure" } });
  assert.equal(n, 5);
  assert.equal((await now(s, "t1"))!.state.tag, "pending");
});

test("a read the database does not answer: state-unavailable, ahead of every refusal, and nothing written", async () => {
  const u = unreachable();
  assert.deepEqual(await run(u, atom, deps(), "complete", ["  ", "abe"]), { tag: "left", value: { tag: "stateUnavailable" } });
  assert.deepEqual(await run(u, atom, deps(), "read", ["l1", ""]), { tag: "left", value: { tag: "stateUnavailable" } });
  await u.close();
});

test("a commit whose answer never comes: the call gives no answer (Error model 1)", async () => {
  const s = await seeded(task("t1"));
  const lost = wrap(s, async () => { throw new NoAnswer("the connection closed after COMMIT"); });
  assert.deepEqual(await run(lost, atom, deps(), "complete", ["t1", "abe"]), { tag: "noAnswer" });
});

test("a refusal reaches no commit", async () => {
  const s = await seeded(task("t1"));
  let commits = 0;
  const counted = wrap(s, (w, c) => { commits++; return s.commit(w, c); });
  assert.deepEqual(await run(counted, atom, deps(), "edit", ["nope", "x"]), { tag: "left", value: { tag: "notKnown" } });
  assert.equal(commits, 0);
});

test("the time one action takes", async () => {
  const s = await seeded();
  const times: Record<string, number[]> = { add: [], complete: [], read: [] };
  for (let i = 0; i < 40; i++) {
    let t = performance.now();
    const a: any = await run(s, atom, deps(), "add", ["l1", `item ${i}`, ""]);
    times.add.push(performance.now() - t);
    t = performance.now();
    assert.equal((await run(s, atom, deps(), "complete", [a.value.answer, "abe"])).tag, "right");
    times.complete.push(performance.now() - t);
    t = performance.now();
    await run(s, atom, deps(), "read", ["l1", ""]);
    times.read.push(performance.now() - t);
  }
  const med = (xs: number[]) => [...xs].sort((a, b) => a - b)[Math.floor(xs.length / 2)].toFixed(1);
  const p90 = (xs: number[]) => [...xs].sort((a, b) => a - b)[Math.floor(xs.length * 0.9)].toFixed(1);
  console.log(`[${kind}] one action, median / 90th percentile ms over 40: ` +
    Object.entries(times).map(([k, v]) => `${k} ${med(v)} / ${p90(v)}`).join("; "));
});

test("two tables: a read keyed from the seam, a record and another table's row committed together (Database 1)", async () => {
  // Event Log's shape, by hand: an event table, and one row per stream holding the next number; the stream is the
  // app's, supplied at the seam, and a stream with no row begins at one (Event Log State 5)
  const events = { name: "events", record: "event", key: "id", read: { now: "now", allocated: "allocatedId", records: "events" },
    columns: [{ field: "id", column: "_id", kind: "text" as const }, { field: "n", column: "n", kind: "int" as const },
      { field: "stream", column: "stream", kind: "bytes" as const }] };
  const streams = { name: "streams", record: "stream", key: "stream", read: { records: "streams" },
    columns: [{ field: "stream", column: "_id", kind: "bytes" as const }, { field: "next", column: "next", kind: "int" as const }] };
  const two: Atom = { table: events as any, tables: { stream: streams as any }, rt, journal: "events_journal",
    plans: { append: { inputs: [], reads: [{ name: "r1", kind: "key", table: "stream", where: [{ field: "stream", from: { seam: "suppliedStream" } }] }] } },
    service: { append: (_rt: unknown, read: any) => {
      const n = read.streams.length ? read.streams[0].next : 1;
      return { tag: "right", value: { answer: n, writes: [
        { tag: "record", value: { id: read.allocatedId, n, stream: read.suppliedStream } },
        { tag: "stream", value: { stream: read.suppliedStream, next: n + 1 } }] } };
    } } };
  const s = fresh(); await s.declare(events as any); await s.declare(streams as any);
  const a = [0, 108], b = [0, 109];
  const call = (stream: number[]) => run(s, two, deps({ seam: { suppliedStream: stream } }), "append", []);
  const answers = [await call(a), await call(a), await call(b), await call(a)].map((o: any) => o.value.answer);
  assert.deepEqual(answers, [1, 2, 1, 3]);
  const row = await s.readKey(await s.snapshot(), streams as any, "006c");
  assert.equal(row?.record.next, 4);
  assert.equal((await s.readSet(await s.snapshot(), events as any, [])).length, 4);
});

// The printed runner (app/gen/shared_todo_runner.ts), asked what app/proof/runner_form.v proves of it over its Rocq print: the
// printed TypeScript answers as the printed Rocq does, which the proof trusts (assets/design/bond-proof/runner.md). A synthetic
// step stands where the app's printed steps stand, and the world answers each call as the test says; the loop is app.ts's.
import * as printed from "../app/gen/shared_todo_runner.js";
const ask = (action: string, more: Record<string, unknown> = {}) => ({ atom: "A", action, args: [action], answersRefusal: false, seam: undefined, ...more });
const none = (v: any) => (Array.isArray(v) ? v.length === 0 : v?.tag === "none");
type World = (q: any, n: number) => { tag: "ok"; value: unknown } | { tag: "refused"; value: string };
/** The driver of app.ts's driveByRunner, with the world a function: the calls made, the entries the step was shown, and the end. */
function loop(rounds: ((d: any[]) => any)[], world: World, owed: (q: any, v: unknown) => any[] = () => []) {
  const shown: any[][] = [], made: any[] = [], told: string[] = [];
  const step = (d: any[]) => { shown.push(d); return rounds[d.length](d); };
  let st: any = printed.start(step);
  for (let n = 0; st.over.tag === "none"; n++) {
    // a state with nothing to ask (a call for each of nothing) is moved on by advance, whatever reply it is handed
    const q = st.todo[0]?.ask; if (q) made.push(q);
    const r = q ? world(q, n) : { tag: "ok" as const, value: null };
    if (r.tag === "refused") told.push(r.value);
    st = printed.advance(step, owed, none, "notKnown", (c: string) => ({ refused: c }), st, r.tag === "refused" ? { tag: "refused", value: r.value } : r);
  }
  return { st, made, shown, end: st.over.value };
}
const make = (...qs: any[]) => ({ tag: "make", value: qs }), answer = (value: unknown) => ({ tag: "answer", value });
const onEnd = (q: any) => ({ tag: { tag: "onEnd" }, ask: q }), followUp = (q: any) => ({ tag: { tag: "followUp" }, ask: q }), check = (q: any) => ({ tag: { tag: "check" }, ask: q });

test("the printed runner (advance_inv): every call it makes is one the step asked for, on exactly the entries before it, and an entry holds the world's answers in order", () => {
  const a = ask("a"), b = ask("b"), c = ask("c");
  const r = loop([() => make(a, b), (d) => make(c), (d) => answer(d.map((e: any) => e.own))], (q) => ({ tag: "ok", value: `ans-${q.action}` }));
  assert.deepEqual(r.made.map((q) => q.action), ["a", "b", "c"]);
  assert.deepEqual(r.shown.map((d) => d.length), [0, 1, 2]);                                         // each ask on the entries before it, and no more
  assert.deepEqual(r.shown[1], [{ own: ["ans-a", "ans-b"], kept: [] }]);
  assert.deepEqual(r.end, { tag: "answered", value: [["ans-a", "ans-b"], ["ans-c"]] });
});

test("the printed runner (over_is_over): once the action is over, advance moves no more", () => {
  const r = loop([() => answer("done")], () => ({ tag: "ok", value: 1 }));
  assert.equal(r.end.tag, "answered");
  const again = printed.advance(() => answer("other"), () => [], none, "notKnown", (c: string) => c, r.st, { tag: "ok", value: 9 });
  assert.equal(again, r.st);
});

test("the printed runner (refusal_ends): a refusal of a call nobody reads as an answer ends the action with that refusal, and nothing is asked after", () => {
  const a = ask("a"), b = ask("b");
  const r = loop([() => make(a, b), () => answer("never")], (q) => q.action === "a" ? { tag: "refused", value: "7" } : { tag: "ok", value: 1 });
  assert.deepEqual(r.made.map((q) => q.action), ["a"]);                                                // b is never asked
  assert.equal(r.end.tag, "stopped"); assert.equal(r.end.value.code, "7");                           // the code the loop told, not another
  assert.deepEqual(r.shown.map((d) => d.length), [0]);                                                 // and the step is not asked again
});

test("the printed runner: a refusal of a call the step reads as an answer ends nothing, and the step sees it", () => {
  const a = ask("a", { answersRefusal: true }), b = ask("b");
  const r = loop([() => make(a, b), (d) => answer(d[0].own)], (q) => q.action === "a" ? { tag: "refused", value: "7" } : { tag: "ok", value: "fine" });
  assert.deepEqual(r.made.map((q) => q.action), ["a", "b"]);
  assert.deepEqual(r.end, { tag: "answered", value: [{ refused: "7" }, "fine"] });
});

test("the printed runner: a check that finds none ends the action with not-known and goes no further; one that finds a record goes on", () => {
  const a = ask("a"), chk = ask("exists");
  const owed = (q: any) => q.action === "a" ? [check(chk)] : [];
  const found = loop([() => make(a), (d) => answer(d)], (q) => ({ tag: "ok", value: q.action === "exists" ? { tag: "given", value: 1 } : "x" }), owed);
  assert.equal(found.end.tag, "answered");
  assert.deepEqual(found.made.map((q) => q.action), ["a", "exists"]);
  const missing = loop([() => make(a), () => answer("never")], (q) => ({ tag: "ok", value: q.action === "exists" ? { tag: "none" } : "x" }), owed);
  assert.equal(missing.end.tag, "stopped"); assert.equal(missing.end.value.code, "notKnown");
  assert.equal(missing.shown.length, 1);
});

test("the printed runner (owed_made): an action that answers has made every call its calls' answers owed, a follow-up's answer is kept apart from the step's own, and an on end call's is neither", () => {
  const a = ask("a"), onend = ask("child-end"), follow = ask("follow"), nested = ask("nested");
  const owed = (q: any) => q.action === "a" ? [onEnd(onend), followUp(follow)] : q.action === "child-end" ? [onEnd(nested)] : [];
  const r = loop([() => make(a), (d) => answer(d[0])], (q) => ({ tag: "ok", value: `ans-${q.action}` }), owed);
  assert.deepEqual(r.made.map((q) => q.action), ["a", "child-end", "nested", "follow"]);              // each owed call, an owed call's own after it
  assert.deepEqual(r.end, { tag: "answered", value: { own: ["ans-a"], kept: ["ans-follow"] } });       // the answer of an on end call is in neither
});

test("the printed runner: a call for each of nothing asks nothing and goes on to the next asking", () => {
  const a = ask("a");
  const r = loop([() => make(), () => make(a), (d) => answer(d.length)], () => ({ tag: "ok", value: 1 }));
  assert.deepEqual(r.made.map((q) => q.action), ["a"]);
  assert.equal(r.end.value, 2);
});
