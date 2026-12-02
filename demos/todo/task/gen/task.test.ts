// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/task.idd by tools/grace/gen_tests.py: two tests for each guard,
// one where it fires and one where it does not, each named by the rule it tests, then one test for
// each world of each case-table row (tools/grace/gen_cases.py), named by the row's line, then a property test
// for each Check over seeded call sequences (tools/grace/gen_checks.py).
// not the service's: line 158: database refuses answers [Storage Failure], the runtime's arm (Execution Contract Read 4)
// not the service's: line 159: the database read fails answers state-unavailable, the runtime's arm (Execution Contract Read 1, Execution Contract Read 3)
import { test } from "node:test";
import assert from "node:assert/strict";
import { add, complete, deleteListTasks, delete_, edit, read, readTask, reopen } from "./task_service.js";
import { rt } from "./task-test-runtime.js";

const outcome = (r: any) => r.tag === "left" ? `left:${r.value.tag}` : "right";
const changed = (a: any, b: any) => Object.keys(a).filter((f) => JSON.stringify(a[f]) !== JSON.stringify(b[f])).sort();

test("Operation 39 fires: [Add] answers invalidListId", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await add(rt, inj, "  ", "a description")), "left:invalidListId");
});

test("Operation 39 does not fire: [Add] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await add(rt, inj, "l1", "a description")), "right");
});

test("Operation 40 fires: [Add] answers invalidListId", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await add(rt, inj, "x\udc00", "a description")), "left:invalidListId");
});

test("Operation 40 does not fire: [Add] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await add(rt, inj, "l1", "a description")), "right");
});

test("Description 4 fires: [Add] answers invalidDescription", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await add(rt, inj, "l1", "  ")), "left:invalidDescription");
});

test("Description 4 does not fire: [Add] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await add(rt, inj, "l1", "a description")), "right");
});

test("Description 5 fires: [Add] answers invalidDescription", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await add(rt, inj, "l1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "left:invalidDescription");
});

test("Description 5 does not fire: [Add] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await add(rt, inj, "l1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "right");
});

test("Description 9 fires: [Add] answers invalidDescription", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await add(rt, inj, "l1", "x\udc00")), "left:invalidDescription");
});

test("Description 9 does not fire: [Add] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await add(rt, inj, "l1", "a description")), "right");
});

test("Operation 35 fires: [Edit] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await edit(rt, inj, "x\udc00", "a new description")), "left:notKnown");
});

test("Operation 35 does not fire: [Edit] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await edit(rt, inj, "t1", "a new description")), "right");
});

test("Operation 7 fires: [Edit] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await edit(rt, inj, "t9", "a new description")), "left:notKnown");
});

test("Operation 7 does not fire: [Edit] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await edit(rt, inj, "t1", "a new description")), "right");
});

test("Operation 8 fires: [Edit] answers notEditable", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await edit(rt, inj, "t1", "a new description")), "left:notEditable");
});

test("Operation 8 does not fire: [Edit] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await edit(rt, inj, "t1", "a new description")), "right");
});

test("Operation 32 fires: [Edit] answers invalidDescription", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await edit(rt, inj, "t1", "  ")), "left:invalidDescription");
});

test("Operation 32 does not fire: [Edit] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await edit(rt, inj, "t1", "a new description")), "right");
});

test("Operation 33 fires: [Edit] answers invalidDescription", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await edit(rt, inj, "t1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "left:invalidDescription");
});

test("Operation 33 does not fire: [Edit] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await edit(rt, inj, "t1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "right");
});

test("Operation 34 fires: [Edit] answers invalidDescription", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await edit(rt, inj, "t1", "x\udc00")), "left:invalidDescription");
});

test("Operation 34 does not fire: [Edit] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await edit(rt, inj, "t1", "a new description")), "right");
});

test("Operation 9 fires: [Edit] answers duplicateActive", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await edit(rt, inj, "t1", "d two")), "left:duplicateActive");
});

test("Operation 9 does not fire: [Edit] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await edit(rt, inj, "t1", "a new description")), "right");
});

test("Operation 42 fires: [Complete] answers invalidCompleter", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await complete(rt, inj, "t1", "  ")), "left:invalidCompleter");
});

test("Operation 42 does not fire: [Complete] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await complete(rt, inj, "t1", "a completer")), "right");
});

test("Operation 43 fires: [Complete] answers invalidCompleter", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await complete(rt, inj, "t1", "x\udc00")), "left:invalidCompleter");
});

test("Operation 43 does not fire: [Complete] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await complete(rt, inj, "t1", "a completer")), "right");
});

test("Operation 36 fires: [Complete] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await complete(rt, inj, "x\udc00", "a completer")), "left:notKnown");
});

test("Operation 36 does not fire: [Complete] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await complete(rt, inj, "t1", "a completer")), "right");
});

test("Operation 15 fires: [Complete] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await complete(rt, inj, "t9", "a completer")), "left:notKnown");
});

test("Operation 15 does not fire: [Complete] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await complete(rt, inj, "t1", "a completer")), "right");
});

test("Operation 16 fires: [Complete] answers notPending", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await complete(rt, inj, "t1", "a completer")), "left:notPending");
});

test("Operation 16 does not fire: [Complete] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await complete(rt, inj, "t1", "a completer")), "right");
});

test("Operation 62 fires: [Reopen] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await reopen(rt, inj, "x\udc00")), "left:notKnown");
});

test("Operation 62 does not fire: [Reopen] answers notDone", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await reopen(rt, inj, "t1")), "left:notDone");
});

test("Operation 61 fires: [Reopen] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await reopen(rt, inj, "t9")), "left:notKnown");
});

test("Operation 61 does not fire: [Reopen] answers notDone", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await reopen(rt, inj, "t1")), "left:notDone");
});

test("Operation 63 fires: [Reopen] answers notDone", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await reopen(rt, inj, "t1")), "left:notDone");
});

test("Operation 63 does not fire: [Reopen] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await reopen(rt, inj, "t1")), "right");
});

test("Operation 64 fires: [Reopen] answers duplicateActive", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } },
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await reopen(rt, inj, "t1")), "left:duplicateActive");
});

test("Operation 64 does not fire: [Reopen] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await reopen(rt, inj, "t1")), "right");
});

test("Operation 37 fires: [Delete] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await delete_(rt, inj, "x\udc00")), "left:notKnown");
});

test("Operation 37 does not fire: [Delete] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await delete_(rt, inj, "t1")), "right");
});

test("Operation 18 fires: [Delete] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await delete_(rt, inj, "t9")), "left:notKnown");
});

test("Operation 18 does not fire: [Delete] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await delete_(rt, inj, "t1")), "right");
});

test("Operation 54 fires: [Read Task] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await readTask(rt, inj, "t9")), "left:notKnown");
});

test("Operation 54 does not fire: [Read Task] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await readTask(rt, inj, "t1")), "right");
});

test("Operation 58 fires: [Read Task] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await readTask(rt, inj, "x\udc00")), "left:notKnown");
});

test("Operation 58 does not fire: [Read Task] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  assert.equal(outcome(await readTask(rt, inj, "t1")), "right");
});

test("case row 157.1: [Edit] task id names nothing, or is malformed answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await edit(rt, inj, "t9", "a new description");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 157.2: [Edit] task id names nothing, or is malformed answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await edit(rt, inj, "x\udc00", "a new description");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 157.1: [Complete] task id names nothing, or is malformed answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await complete(rt, inj, "t9", "a completer");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 157.2: [Complete] task id names nothing, or is malformed answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await complete(rt, inj, "x\udc00", "a completer");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 157.1: [Reopen] task id names nothing, or is malformed answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await reopen(rt, inj, "t9");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 157.2: [Reopen] task id names nothing, or is malformed answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await reopen(rt, inj, "x\udc00");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 157.1: [Delete] task id names nothing, or is malformed answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await delete_(rt, inj, "t9");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 157.2: [Delete] task id names nothing, or is malformed answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await delete_(rt, inj, "x\udc00");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 160: [Add] the database accepts answers the call's answer", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await add(rt, inj, "l1", "a description");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(appends.length, 1);
});

test("case row 160: [Edit] the database accepts answers the call's answer", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await edit(rt, inj, "t1", "a new description");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(appends.length, 1);
});

test("case row 160: [Complete] the database accepts answers the call's answer", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await complete(rt, inj, "t1", "a completer");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(appends.length, 1);
});

test("case row 160: [Reopen] the database accepts answers the call's answer", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } };
  const r: any = await reopen(rt, inj, "t1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(appends.length, 1);
});

test("case row 160: [Delete] the database accepts answers the call's answer", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await delete_(rt, inj, "t1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(appends.length, 1);
});

test("case row 222: [Add] list id and description valid, no task of the list's active set matches, database accepts answers a new task id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await add(rt, inj, "l1", "a description");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, inj.allocatedTaskId);
  assert.ok(!inj.tasks.some((t: any) => t.taskId === r.value.answer));
  assert.equal(recs.length, 1);
  assert.deepEqual(recs[0].state, { tag: "pending" });
  assert.equal(recs[0].taskId, inj.allocatedTaskId);
  assert.equal(recs[0].listId, "l1");
});

test("case row 223.1: [Add] list id blank or malformed answers [Invalid List Id]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await add(rt, inj, "  ", "a description");
  assert.equal(outcome(r), "left:invalidListId");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 223.2: [Add] list id blank or malformed answers [Invalid List Id]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await add(rt, inj, "x\udc00", "a description");
  assert.equal(outcome(r), "left:invalidListId");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 224.1: [Add] description blank, over the cap or malformed answers [Invalid Description]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await add(rt, inj, "l1", "  ");
  assert.equal(outcome(r), "left:invalidDescription");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 224.2: [Add] description blank, over the cap or malformed answers [Invalid Description]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await add(rt, inj, "l1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx");
  assert.equal(outcome(r), "left:invalidDescription");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 224.3: [Add] description blank, over the cap or malformed answers [Invalid Description]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await add(rt, inj, "l1", "x\udc00");
  assert.equal(outcome(r), "left:invalidDescription");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225: [Add] list id and description valid, description matches a [Pending] task of the list answers that task's task id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await add(rt, inj, "l1", "d one");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "t1");
  assert.deepEqual(ws, []);
  assert.equal(recs.length + outs.length, 0);
  assert.equal(appends.length, 0);
});

test("case row 288: [Edit] task is pending, new description valid, different, no active match in the list, database accepts answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await edit(rt, inj, "t1", "a new description");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.ok(recs.find((x: any) => x.taskId === "t1"));
  assert.ok(changed(me, recs.find((x: any) => x.taskId === "t1")).includes("description"));
  assert.ok(changed(me, recs.find((x: any) => x.taskId === "t1")).includes("lastEditedAt"));
  assert.deepEqual(changed(me, recs.find((x: any) => x.taskId === "t1")), ["description", "lastEditedAt"]);
  assert.deepEqual(recs.find((x: any) => x.taskId === "t1").taskId, me.taskId);
});

test("case row 289: [Edit] task is pending, same normalized text, within the cap and not malformed answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await edit(rt, inj, "t1", "  d one ");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.ok(!recs.find((x: any) => x.taskId === "t1") || changed(me, recs.find((x: any) => x.taskId === "t1")).length === 0);
});

test("case row 290.1: [Edit] task is pending, new description malformed, blank and different, or over the cap answers [Invalid Description]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await edit(rt, inj, "t1", "x\udc00");
  assert.equal(outcome(r), "left:invalidDescription");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 290.2: [Edit] task is pending, new description malformed, blank and different, or over the cap answers [Invalid Description]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await edit(rt, inj, "t1", "  ");
  assert.equal(outcome(r), "left:invalidDescription");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 290.3: [Edit] task is pending, new description malformed, blank and different, or over the cap answers [Invalid Description]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await edit(rt, inj, "t1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx");
  assert.equal(outcome(r), "left:invalidDescription");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 291: [Edit] task is pending, new description matches another task in its list's active set answers [Duplicate Active]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await edit(rt, inj, "t1", "d two");
  assert.equal(outcome(r), "left:duplicateActive");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 292.1: [Edit] task is done, whatever the new description answers [Not Editable]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } };
  const r: any = await edit(rt, inj, "t1", "a new description");
  assert.equal(outcome(r), "left:notEditable");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 292.2: [Edit] task is done, whatever the new description answers [Not Editable]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } };
  const r: any = await edit(rt, inj, "t1", "  ");
  assert.equal(outcome(r), "left:notEditable");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 292.3: [Edit] task is done, whatever the new description answers [Not Editable]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } };
  const r: any = await edit(rt, inj, "t1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx");
  assert.equal(outcome(r), "left:notEditable");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 292.4: [Edit] task is done, whatever the new description answers [Not Editable]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } };
  const r: any = await edit(rt, inj, "t1", "x\udc00");
  assert.equal(outcome(r), "left:notEditable");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 326: [Complete] task is pending, completer valid answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await complete(rt, inj, "t1", "a completer");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(me.state, { tag: "pending" });
  assert.deepEqual(recs.find((x: any) => x.taskId === "t1").state, { tag: "done" });
  assert.deepEqual(recs.find((x: any) => x.taskId === "t1").completedAt, { tag: "given", value: inj.now });
  assert.deepEqual(recs.find((x: any) => x.taskId === "t1").completedBy, { tag: "given", value: "a completer" });
  assert.deepEqual(recs.find((x: any) => x.taskId === "t1").taskId, me.taskId);
});

test("case row 327: [Complete] task is done answers [Not Pending]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } };
  const r: any = await complete(rt, inj, "t1", "a completer");
  assert.equal(outcome(r), "left:notPending");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 328.1: [Complete] completer blank or malformed answers [Invalid Completer]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await complete(rt, inj, "t1", "  ");
  assert.equal(outcome(r), "left:invalidCompleter");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 328.2: [Complete] completer blank or malformed answers [Invalid Completer]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await complete(rt, inj, "t1", "x\udc00");
  assert.equal(outcome(r), "left:invalidCompleter");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 374: [Reopen] task is done, no task of its list's active set matches its description answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } };
  const r: any = await reopen(rt, inj, "t1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(me.state, { tag: "done" });
  assert.deepEqual(recs.find((x: any) => x.taskId === "t1").state, { tag: "pending" });
  assert.deepEqual(recs.find((x: any) => x.taskId === "t1").completedAt, { tag: "none" });
  assert.deepEqual(recs.find((x: any) => x.taskId === "t1").completedBy, { tag: "none" });
  assert.deepEqual(recs.find((x: any) => x.taskId === "t1").taskId, me.taskId);
  assert.deepEqual(recs.find((x: any) => x.taskId === "t1").listId, me.listId);
  assert.deepEqual(recs.find((x: any) => x.taskId === "t1").description, me.description);
  assert.deepEqual(recs.find((x: any) => x.taskId === "t1").addedAt, me.addedAt);
  assert.deepEqual(recs.find((x: any) => x.taskId === "t1").lastEditedAt, me.lastEditedAt);
});

test("case row 375: [Reopen] task is pending answers [Not Done]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await reopen(rt, inj, "t1");
  assert.equal(outcome(r), "left:notDone");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 376: [Reopen] task is done, its description matches a task in its list's active set answers [Duplicate Active]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } },
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } };
  const r: any = await reopen(rt, inj, "t1");
  assert.equal(outcome(r), "left:duplicateActive");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 411.1: [Delete] task is pending or done answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await delete_(rt, inj, "t1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(outs, ["t1"]);
  // task id not reused: the host's, which allocates it (Identity 5); no service assertion
});

test("case row 411.2: [Delete] task is pending or done answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t1", listId: "l1", state: { tag: "done" } };
  const r: any = await delete_(rt, inj, "t1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(outs, ["t1"]);
  // task id not reused: the host's, which allocates it (Identity 5); no service assertion
});

test("case row 435: [Delete List Tasks] the list carries tasks answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await deleteListTasks(rt, inj, "l1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual([...outs].sort(), ["t1", "t2"]);
  // task id not reused: the host's, which allocates it (Identity 5); no service assertion
  assert.equal(appends.length, outs.length);
});

test("case row 436: [Delete List Tasks] no task carries the list id answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await deleteListTasks(rt, inj, "l9");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(ws, []);
  assert.equal(recs.length + outs.length, 0);
});

test("case row 437: [Delete List Tasks] the list id is malformed answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await deleteListTasks(rt, inj, "x\udc00");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(ws, []);
  assert.equal(recs.length + outs.length, 0);
});

test("case row 477: [Read] the database answers the read and the window is not malformed answers the list's pending tasks and its done tasks inside the window, with their stored fields", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t2", listId: "l1", state: { tag: "done" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await read(rt, inj, "l1", "P6D");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, [{ description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } }, { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t2", listId: "l1", state: { tag: "done" } }]);
  assert.deepEqual(ws, []);
});

test("case row 478: [Read] the call omits the window answers as above, the window the default window", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t2", listId: "l1", state: { tag: "done" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await read(rt, inj, "l1", undefined);
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, [{ description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } }, { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t2", listId: "l1", state: { tag: "done" } }]);
  assert.deepEqual(ws, []);
});

test("case row 479: [Read] a done task's completion instant lies before the window start answers the task is left out", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "given", value: "2026-11-23T12:00:00Z" }, completedBy: { tag: "given", value: "a completer" }, taskId: "t2", listId: "l1", state: { tag: "done" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await read(rt, inj, "l1", "P6D");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.ok(!r.value.answer.some((t: any) => t.taskId === "t2"));
  assert.deepEqual(ws, []);
});

test("case row 480.1: [Read] no task carries the list id, or the window is malformed answers no tasks", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await read(rt, inj, "l9", "P6D");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});

test("case row 480.2: [Read] no task carries the list id, or the window is malformed answers no tasks", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await read(rt, inj, "l1", "a week or so");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});

test("case row 507: [Read Task] a task carries the task id answers the task, with its stored fields", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } };
  const r: any = await readTask(rt, inj, "t1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } });
  assert.deepEqual(ws, []);
});

test("case row 508.1: [Read Task] no task exists for the task id, or the task id is malformed answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await readTask(rt, inj, "t9");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 508.2: [Read Task] no task exists for the task id, or the task id is malformed answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedTaskId: "t4", tasks: [
      { description: "d one", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t1", listId: "l1", state: { tag: "pending" } },
      { description: "d two", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t2", listId: "l1", state: { tag: "pending" } },
      { description: "d three", addedAt: "2026-11-20T09:00:00Z", lastEditedAt: { tag: "none" }, completedAt: { tag: "none" }, completedBy: { tag: "none" }, taskId: "t3", listId: "l2", state: { tag: "pending" } }] };
  const me: any = undefined;
  const r: any = await readTask(rt, inj, "x\udc00");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});


// -- the property harness: seeded call sequences over an applied store (gen_checks.py) --
const present = (v: any) => v !== undefined && v !== null && !(typeof v === "object" && v.tag === "none");
const val = (v: any) => (v && typeof v === "object" && "tag" in v ? v.value : v);
const firstBad = (xs: any[], bad: (x: any) => boolean) => { const x = xs.find(bad); return x === undefined ? null : JSON.stringify(x).slice(0, 300); };
const mulberry32 = (a: number) => () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const ACTIONS: any = {"Add": {"fn": "add", "inputs": ["list id", "description"], "pools": {"list id": {"vals": ["l1", "l2", "  ", "x\udc00"], "kinds": []}, "description": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "description one", "description two", "  description one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Edit": {"fn": "edit", "inputs": ["task id", "new description"], "pools": {"task id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}, "new description": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "new description one", "new description two", "  new description one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Complete": {"fn": "complete", "inputs": ["task id", "completer"], "pools": {"task id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}, "completer": {"vals": ["completer one", "completer two", "  completer one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Reopen": {"fn": "reopen", "inputs": ["task id"], "pools": {"task id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}, "Delete": {"fn": "delete_", "inputs": ["task id"], "pools": {"task id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}, "Delete List Tasks": {"fn": "deleteListTasks", "inputs": ["list id"], "pools": {"list id": {"vals": ["l1", "l2", "x\udc00"], "kinds": []}}}, "Read": {"fn": "read", "inputs": ["list id", "window"], "pools": {"list id": {"vals": ["l1", "l2", "x\udc00"], "kinds": []}, "window": {"vals": [null, "P6D", "PT1M", "a week or so", "  ", "x\udc00"], "kinds": []}}}, "Read Task": {"fn": "readTask", "inputs": ["task id"], "pools": {"task id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}};
const FNS: any = { "add": add, "edit": edit, "complete": complete, "reopen": reopen, "delete_": delete_, "deleteListTasks": deleteListTasks, "read": read, "readTask": readTask };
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
      const fromStore = p.kinds.includes("text-of-store") ? h.records().map((t: any) => t.description) : [];
      const pool = [...p.vals, ...(p.kinds.includes("key") ? [...keys, ...keys, ...h.deleted] : []), ...fromStore, ...fromStore];
      return pick(pool);
    });
    const inj = { now: new Date(t0 + s * 60000).toISOString().replace(".000Z", "Z"), allocatedTaskId: `n${next}`,
      tasks: h.records() };
    const r: any = await FNS[a.fn](rt, inj, ...args);
    if (r.tag !== "right") continue;
    if (r.value.writes.some((w: any) => w.tag === "record" && w.value.taskId === inj.allocatedTaskId)) next++;
    if (name === "Edit") {
      const before = h.store.get(args[0]);
      const w = r.value.writes.find((w: any) => w.tag === "record");
      h.edits.push({ before, after: w ? w.value : undefined, answer: r.value.answer, input: args[1] });
    }
    for (const w of r.value.writes) {
      if (w.tag === "record") { h.store.set(w.value.taskId, w.value);
        h.versions.set(w.value.taskId, [...(h.versions.get(w.value.taskId) ?? []), w.value]); }
      else if (w.tag === "takeOut") { h.store.delete(w.value); h.deleted.add(w.value); }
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

CHECKS.push((h) => firstBad(h.records(), (t) => !["pending", "done"].includes(t.state.tag)));
test("Check 1.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.1: An auditor MUST find EVERY known task standing in EXACTLY ONE OF pending, done (State 1).
  assert.equal(await property(0), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => !(present(t.taskId) && present(t.description) && present(t.addedAt))));
test("Check 1.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.2: An auditor MUST find EVERY task carrying task id, description AND addition instant (State 2).
  assert.equal(await property(1), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => t.state.tag === "done" && !(present(t.completedAt))));
test("Check 1.3 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.3: An auditor MUST find EVERY done task carrying completion instant (State 4).
  assert.equal(await property(2), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => !(present(t.listId))));
test("Check 1.4 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.4: An auditor MUST find EVERY task carrying list id (State 11).
  assert.equal(await property(3), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => t.state.tag === "done" && !(present(t.completedBy))));
test("Check 1.5 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.5: An auditor MUST find EVERY done task carrying completer (State 12).
  assert.equal(await property(4), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => h.deleted.has(t.taskId)));
test("Check 2.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.1: An auditor MUST find no deleted task whose task id IS IN the tasks (Invariant 4.1, Invariant 2.1, Invariant 3.1; Execution Contract Generation acceptance 1).
  assert.equal(await property(5), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v) => JSON.stringify(v.addedAt))).size > 1));
test("Check 2.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.2: An auditor MUST find no two tasks sharing a task id across the tasks' committed versions (Identity 5; Execution Contract Generation acceptance 1).
  assert.equal(await property(6), null);
});

CHECKS.push((h) => firstBad(h.edits, (e) => e.after && e.after.taskId !== e.before.taskId));
test("Check 2.3 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.3: An auditor MUST find a task's task id unchanged across an edit (Invariant 8.3; Execution Contract Generation acceptance 1).
  assert.equal(await property(7), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v) => JSON.stringify(v.listId))).size > 1));
test("Check 2.5 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.5: An auditor MUST find a task's list id unchanged across the task's committed versions (Invariant 9.1; Execution Contract Generation acceptance 1).
  assert.equal(await property(8), null);
});

CHECKS.push((h) => firstBad(h.records().filter((t) => t.state.tag === "pending"), (t) => { const acts = h.journal.filter((e: any) => e.task && e.task.taskId === t.taskId).map((e: any) => e.action); return acts.lastIndexOf("Complete") > acts.lastIndexOf("Reopen"); }));
test("Check 2.6 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.6: An auditor MUST find no task standing in pending whose committed versions hold a [Complete] for the task that no later [Reopen] for the task follows (Invariant 2.1; Execution Contract Generation acceptance 1).
  assert.equal(await property(9), null);
});

CHECKS.push((h) => firstBad([h.records().filter((t) => t.state.tag === "pending")], (act) => new Set(act.map((t) => t.listId + '\u0000' + rt.normalize(t.description))).size !== act.length));
test("Check 3.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.1: An auditor MUST find no two tasks in one list's active set sharing a normalized description (Invariant 6.1).
  assert.equal(await property(10), null);
});

CHECKS.push((h) => firstBad(h.edits, (e) => e.after && changed(e.before, e.after).some((f) => !["description", "lastEditedAt"].includes(f))));
test("Check 3.3 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.3: An auditor MUST find an edit changing no field beside description AND last edit instant (Invariant 5.2; Execution Contract Generation acceptance 1).
  assert.equal(await property(11), null);
});

CHECKS.push((h) => firstBad(h.edits, (e) => e.answer === 'ok' && rt.normalize(e.input) === e.before.description && e.after && JSON.stringify(e.after.lastEditedAt) !== JSON.stringify(e.before.lastEditedAt)));
test("Check 3.4 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.4: An auditor MUST find no last edit instant stamped for an edit answering ok on an unchanged description (Operation 12; Execution Contract Generation acceptance 1).
  assert.equal(await property(12), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => present(t.lastEditedAt) && present(t.addedAt) && rt.instantKey(val(t.lastEditedAt)) < rt.instantKey(val(t.addedAt))));
test("Check 4.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 4.1: An auditor MUST find no task whose last edit instant PRECEDES the task's addition instant (Invariant 7.1).
  assert.equal(await property(13), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => present(t.completedAt) && present(t.addedAt) && rt.instantKey(val(t.completedAt)) < rt.instantKey(val(t.addedAt))));
test("Check 4.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 4.2: An auditor MUST find no task whose completion instant PRECEDES the task's addition instant (Invariant 7.2).
  assert.equal(await property(14), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => present(t.completedAt) && present(t.lastEditedAt) && rt.instantKey(val(t.completedAt)) < rt.instantKey(val(t.lastEditedAt))));
test("Check 4.3 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 4.3: An auditor MUST find no task whose completion instant PRECEDES the task's last edit instant (Invariant 7.3).
  assert.equal(await property(15), null);
});
