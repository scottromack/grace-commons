// ai-built: the app runner's tests (app-runner.test.sdd): app actions of the to-do app's first slice run through
// runApp against the store GRACE_STORE names, each its atom calls in the row's order in one transaction.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { rt } from "../runtime/runtime.js";
import { runApp, STORAGE_FAILURE, type Atom, type Deps } from "./runner.js";
import { type Store, type Write } from "./store.js";
import { T, end, fresh, thing } from "./fixtures.js";
import * as listService from "../list/gen/list_service.js";
import * as listStore from "../list/gen/list_store.js";
import * as permService from "../permissions/gen/permissions_service.js";
import * as permStore from "../permissions/gen/permissions_store.js";
import * as taskService from "../task/gen/task_service.js";
import * as taskStore from "../task/gen/task_store.js";
import * as ordService from "../ordering/gen/ordering_service.js";
import * as ordStore from "../ordering/gen/ordering_store.js";
import * as logService from "../event-log/gen/event_log_service.js";
import * as logStore from "../event-log/gen/event_log_store.js";

after(end);
const atom = (service: any, st: any, stream?: { log: Atom; name: string }): Atom =>
  ({ service, table: st.table, plans: st.plans, rt, ...(stream ? { stream } : {}), ...(st.tables ? { tables: st.tables } : {}) });
const EventLog = atom(logService, logStore);
const List = atom(listService, listStore);
const Permissions = atom(permService, permStore);
// Task's journal need is Event Log's stream `task events` (Shared Todo; the test keeps no second way to write a journal)
const Task = atom(taskService, taskStore, { log: EventLog, name: "task events" });
const Ordering = atom(ordService, ordStore);
let ids = 0;
const deps = (more: Partial<Deps> = {}): Deps => ({ clock: () => "2026-11-30T12:00:00Z", id: () => `id${++ids}`, ...more });
const store = async (): Promise<Store> => {
  const s = fresh();
  for (const a of [List, Permissions, Task, Ordering, EventLog])
    for (const t of [a.table, ...Object.values(a.tables ?? {})]) await s.declare(t);
  return s;
};
const all = async (s: Store, a: Atom) => (await s.readSet(await s.snapshot(), a.table, [])).map((f) => f.record);

// make list: List's Make List with the caller as author; Permissions' Grant of `author` and `member` on the new list
const makeList = async (call: any, [name, caller]: any[]) => {
  const listId = await call(List, "makeList", [name, caller]);
  await call(Permissions, "grant", [caller, `${listId}:author`]);
  await call(Permissions, "grant", [caller, `${listId}:member`]);
  return listId;
};
// add task: Task's Add; Ordering's Place Item of the task Add answers; the action answers that task id
const addTask = async (call: any, [listId, description]: any[]) => {
  const taskId = await call(Task, "add", [listId, description, ""]);
  await call(Ordering, "placeItem", [listId, taskId]);
  return taskId;
};

test("make list: the list and both grants commit in one transaction", async () => {
  const s = await store();
  const out = await runApp(s, deps(), makeList, ["groceries", "a1"]);
  assert.equal(out.tag, "right");
  const listId = (out as any).value.answer;
  assert.deepEqual((await all(s, List)).map((l) => l.listId), [listId]);
  assert.deepEqual((await all(s, Permissions)).map((g) => g.actionScope).sort(), [`${listId}:author`, `${listId}:member`]);
});

test("add task: Place Item sees the task Add wrote in the same action, at the bottom", async () => {
  const s = await store();
  const listId = (await runApp(s, deps(), makeList, ["groceries", "a1"]) as any).value.answer;
  const t1 = (await runApp(s, deps(), addTask, [listId, "milk"]) as any).value.answer;
  const t2 = (await runApp(s, deps(), addTask, [listId, "eggs"]) as any).value.answer;
  // the list id is the task order's sequence key (Ordering Identity 1, Final Critique 9; Shared Todo Bond instance 6)
  const entries = (await all(s, Ordering)).filter((e) => e.sequenceKey === listId).sort((a, b) => a.place - b.place);
  assert.deepEqual(entries.map((e) => e.itemId), [t1, t2]);
  assert.deepEqual((await all(s, Task)).map((t) => t.taskId).sort(), [t1, t2].sort());
});

test("a later call's refusal ends the action: the earlier call's write does not commit", async () => {
  const s = await store();
  const refusing = async (call: any, args: any[]) => {
    const listId = await call(List, "makeList", args);
    await call(Permissions, "grant", ["", `${listId}:author`]);   // a blank subject: Permissions refuses
    return listId;
  };
  const out = await runApp(s, deps(), refusing, ["groceries", "a1"]);
  assert.equal(out.tag, "left");
  assert.deepEqual(await all(s, List), []);
  assert.deepEqual(await all(s, Permissions), []);
});

// What a commit sends (runner.sdd): each row's last write and each check once. An atom of the test's own whose action writes what
// it is told to, so the writes of one commit can name a row twice.
const Rows: Atom = {
  service: { go: (_rt: unknown, _inj: unknown, ...w: any[]) => ({ tag: "right", value: { answer: "ok", writes: w[0] } }) },
  table: { ...T, read: { now: "now", records: "records" } }, plans: { go: { inputs: ["writes"], reads: [] } }, rt: {},
};
const rec = (id: string, note?: string) => ({ tag: "record", value: thing(id, "l1", "open", note) });
const out = (id: string) => ({ tag: "takeOut", value: id });
const erase = (id: string) => ({ tag: "erase", value: id });
const sending = (s: Store) => { const sent: { writes: Write[]; checks: unknown[] }[] = [];
  const commit = s.commit.bind(s); s.commit = async (w, c) => { sent.push({ writes: w, checks: c }); return commit(w, c); }; return sent; };
const rowsApp = (...calls: any[][]) => async (call: any) => { for (const w of calls) await call(Rows, "go", [w]); };
const noteOf = async (s: Store, id: string) => (await s.readKey(await s.snapshot(), T, id))?.record.note;

test("a commit whose calls put one row twice sends the second, and leaves one version of it", async () => {
  const s = await store(); await s.declare(T); const sent = sending(s);
  assert.equal((await runApp(s, deps(), rowsApp([rec("a", "first"), rec("b", "b")], [rec("a", "second")]), [])).tag, "right");
  assert.deepEqual(sent[0].writes.map((w: any) => [w.record.id, w.record.note.value]), [["b", "b"], ["a", "second"]]);   // the order of what stays
  assert.deepEqual(await noteOf(s, "a"), { tag: "given", value: "second" });
  assert.equal((await s.history(T, "a")).length, 1);
});

test("a put then a remove of one row leaves no row, and a remove then a put leaves the row", async () => {
  const s = await store(); await s.declare(T);
  await runApp(s, deps(), rowsApp([rec("a", "x"), out("a")]), []);
  assert.equal(await s.readKey(await s.snapshot(), T, "a"), null);
  await s.commit([{ kind: "put", table: T, record: thing("b", "l1", "open", "before") }], []);
  const sent = sending(s);
  await runApp(s, deps(), rowsApp([out("b")], [rec("b", "after")]), []);
  assert.deepEqual(sent[0].writes.map((w: any) => w.kind), ["put"]);
  assert.deepEqual(await noteOf(s, "b"), { tag: "given", value: "after" });
  assert.equal((await s.history(T, "b")).length, 2);                    // the version before, and the commit's one
});

test("a put after an erase leaves one version and none before it; an erase stays", async () => {
  const s = await store(); await s.declare(T); const sent = sending(s);
  await s.commit([{ kind: "put", table: T, record: thing("e", "l1", "open", "v1") }], []);
  await s.commit([{ kind: "put", table: T, record: thing("e", "l1", "open", "v2") }], []);
  await runApp(s, deps(), rowsApp([rec("e", "mid"), erase("e")], [rec("e", "last")]), []);
  assert.deepEqual(sent.at(-1)!.writes.map((w: any) => w.kind), ["erase", "put"]);
  assert.deepEqual(await noteOf(s, "e"), { tag: "given", value: "last" });
  assert.equal((await s.history(T, "e")).length, 1);
});

test("a check the action made twice is sent once", async () => {
  const s = await store(); const sent = sending(s);
  const listId = (await runApp(s, deps(), makeList, ["groceries", "a1"]) as any).value.answer;
  await runApp(s, deps(), async (call: any) => { await addTask(call, [listId, "a"]); await addTask(call, [listId, "b"]); await addTask(call, [listId, "c"]); }, []);
  const checks = sent.at(-1)!.checks.map((c) => JSON.stringify(c, (_k, v) => (typeof v === "object" && v && "columns" in v ? v.name : v)));
  assert.equal(new Set(checks).size, checks.length);
  assert.ok(checks.length > 0);
});

// An app action's clock is read once a try, after its first read is answered (Logic confinement 19); a call's try is made
// again, a new reading with it, up to five times (Logic confinement 28).
test("a grant that commits between a revoke's start and its first read is stamped no later than the revocation", async () => {
  const s = await store();
  let tick = Date.parse("2026-12-31T10:00:00.000Z");
  const shared = (idOf: () => string): Deps => ({ clock: () => new Date((tick += 10)).toISOString(), id: idOf });
  let late = true;
  // the store the revoke reads from lets a grant commit just before the revoke's snapshot is taken: after the revoke
  // has begun, before its first read is answered
  const racing = new Proxy(s, { get: (t, k) => k === "reading"
    ? async (f: any, a: any) => {
      if (late) {
        late = false;
        const g: any = await runApp(s, shared(() => "grant-1"), async (call: any) => call(Permissions, "grant", ["ana", "member"]), []);
        assert.equal(g.tag, "right", JSON.stringify(g));
      }
      return t.reading(f, a);
    }
    : (t as any)[k] instanceof Function ? (t as any)[k].bind(t) : (t as any)[k] });
  const r: any = await runApp(racing as Store, shared(() => "revoke-1"), async (call: any) => call(Permissions, "revoke", ["grant-1"]), []);
  assert.equal(r.tag, "right", JSON.stringify(r));
  const [grant] = await all(s, Permissions);
  assert.equal(grant.status.tag, "revoked");
  assert.ok(grant.revokedAt.value >= grant.grantedAt, `revoked at ${grant.revokedAt.value}, before it was granted at ${grant.grantedAt}`);
});

test("a record another call changes before every try answers storage-failure after five", async () => {
  const s = await store();
  await runApp(s, deps({ clock: () => "2026-12-31T10:00:00.000Z", id: () => "grant-2" }), async (call: any) => call(Permissions, "grant", ["bea", "member"]), []);
  let tries = 0;
  const changed = async (k: number) => {
    tries = k;
    const found = await s.readKey(await s.snapshot(), Permissions.table, "grant-2");
    await s.commit([{ kind: "put", table: Permissions.table, record: { ...found!.record } }], []);
  };
  const r: any = await runApp(s, deps({ clock: () => "2026-12-31T10:00:00.050Z", beforeCommit: changed }),
    async (call: any) => call(Permissions, "revoke", ["grant-2"]), []);
  assert.equal(tries, 5, "five tries");
  assert.deepEqual(r, { tag: "left", value: { tag: STORAGE_FAILURE } });
});
