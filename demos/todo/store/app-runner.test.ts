// ai-built: the app runner's tests (app-runner.test.sdd): app actions of the to-do app's first slice run through
// runApp against the store GRACE_STORE names, each its atom calls in the row's order in one transaction.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { rt } from "../runtime/runtime.js";
import { runApp, type Atom, type Deps } from "./runner.js";
import { type Store } from "./store.js";
import { end, fresh } from "./fixtures.js";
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
