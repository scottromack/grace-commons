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
