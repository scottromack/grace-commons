// ai-built: the to-do app's first slice, tested from the page (app.sdd; library/apps/todo/index.md): each row against a
// store seeded through the atoms' own actions, the refusal order, a caller's session from Session's Issue in the
// test's own setup (no person or password is made up inside the app).
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { act, ATOMS, TABLES } from "./app.js";
import { runApp, type Deps } from "../store/runner.js";
import { type Store } from "../store/store.js";
import { end, fresh } from "../store/fixtures.js";

after(end);
let ids = 0;
let clock = Date.parse("2026-11-30T12:00:00Z");
const deps = (): Deps => ({ clock: () => new Date(clock).toISOString(), id: () => `id${++ids}` });
const store = async (): Promise<Store> => { const s = fresh(); for (const t of TABLES) await s.declare(t); return s; };
/** A session for a person, from Session's Issue as the sign-in row's follow-up gives it (its credential opaque). */
const signIn = async (s: Store, who: string): Promise<string> => {
  const out: any = await runApp(s, deps(), async (call) =>
    call(ATOMS.Session, "issue", [who, `cred-${who}`, "shared todo", null]), []);
  assert.equal(out.tag, "right");
  return out.value.answer.value.sessionTokenDigest;
};
const ok = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };
const refused = (o: any) => { assert.equal(o.tag, "left", JSON.stringify(o)); return o.value.tag; };

test("make list, then read my lists answers it with its name and author (App check 6, 11)", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l2 = ok(await act(s, deps(), "make list", a, { name: "work" }));
  const l1 = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const mine = ok(await act(s, deps(), "read my lists", a, {}));
  assert.deepEqual(mine.map((l: any) => l.listId), [l1, l2].sort());
  assert.ok(mine.every((l: any) => l.author === "ana"));
});

test("add task places each new task at the bottom; read list answers them in order with places", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const t1 = ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  const t2 = ok(await act(s, deps(), "add task", a, { "list id": l, description: "eggs" }));
  const read = ok(await act(s, deps(), "read list", a, { "list id": l }));
  assert.deepEqual(read.map((t: any) => [t.taskId, t.place]), [[t1, 1], [t2, 2]]);
});

test("complete, then move task of a done task answers not-known (App check 5); reopen task undoes complete", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const t = ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  ok(await act(s, deps(), "complete", a, { "list id": l, "task id": t }));
  assert.equal(refused(await act(s, deps(), "move task", a, { "list id": l, "task id": t, place: 1 })), "notKnown");
  ok(await act(s, deps(), "reopen task", a, { "list id": l, "task id": t }));
  ok(await act(s, deps(), "move task", a, { "list id": l, "task id": t, place: 1 }));
});

test("the refusal order: invalid, then denied, then the malformed input's, then not-known", async () => {
  const s = await store(); const a = await signIn(s, "ana"); const b = await signIn(s, "bo");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  assert.equal(refused(await act(s, deps(), "rename list", "no such session", { "list id": l, name: "x" })), "invalid");
  assert.equal(refused(await act(s, deps(), "rename list", b, { "list id": l, name: "x" })), "denied");
  assert.equal(refused(await act(s, deps(), "rename list", a, { "list id": l, name: 7 })), "invalidRequest");
  assert.equal(refused(await act(s, deps(), "edit task", a, { "list id": l, "task id": "no such task", "new description": "x" })),
               "notKnown");
});

test("delete list ends its tasks and its sequence in one transaction; read my lists no longer answers it", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  ok(await act(s, deps(), "delete list", a, { "list id": l }));
  assert.deepEqual(ok(await act(s, deps(), "read my lists", a, {})), []);
  const snap = await s.snapshot();
  assert.deepEqual((await s.readSet(snap, ATOMS.Ordering.table, [])).length, 0);
});

test("sign out: the session's next action answers invalid (App answer 1)", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  ok(await act(s, deps(), "sign out", a, {}));
  assert.equal(refused(await act(s, deps(), "make list", a, { name: "home" })), "invalid");
});

// The Jobs' checks (library/apps/todo/index.md, ## Jobs), one acceptance test each. Job 2 is cut for 1.1; Job 6 (sign
// up, sign in, reset) waits for Credential and Notification, which are not built.
const DAY = 86_400_000;

test("Job 1, keep work in priority order: the author reads the list in the author's order", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const t1 = ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  const t2 = ok(await act(s, deps(), "add task", a, { "list id": l, description: "eggs" }));
  const t3 = ok(await act(s, deps(), "add task", a, { "list id": l, description: "bread" }));
  ok(await act(s, deps(), "move task", a, { "list id": l, "task id": t3, place: 1 }));
  ok(await act(s, deps(), "move task", a, { "list id": l, "task id": t1, place: 3 }));
  const read = ok(await act(s, deps(), "read list", a, { "list id": l }));
  assert.deepEqual(read.map((t: any) => [t.taskId, t.place]), [[t3, 1], [t2, 2], [t1, 3]]);
});

test("Job 3, know what is done and by whom: completer shown, crossed out a week, reopen, a second check-off refused", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  ok(await runApp(s, deps(), async (call) => call(ATOMS.Profile, "create", ["ana", "ana@example.org", "Ana"]), []));
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const t = ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  ok(await act(s, deps(), "add task", a, { "list id": l, description: "eggs" }));
  ok(await act(s, deps(), "complete", a, { "list id": l, "task id": t }));
  const done = ok(await act(s, deps(), "read list", a, { "list id": l })).find((x: any) => x.taskId === t);
  assert.equal(done.state.tag, "done");
  assert.deepEqual([done.completedBy.value, done.completedByShownName], ["ana", "Ana"]);
  // a second check-off inside the week: Task refuses it for complete; move answers not-known (App check 5)
  assert.equal(refused(await act(s, deps(), "complete", a, { "list id": l, "task id": t })), "notPending");
  assert.equal(refused(await act(s, deps(), "move task", a, { "list id": l, "task id": t, place: 2 })), "notKnown");
  // reopen task unchecks it
  ok(await act(s, deps(), "reopen task", a, { "list id": l, "task id": t }));
  assert.notEqual(ok(await act(s, deps(), "read list", a, { "list id": l })).find((x: any) => x.taskId === t).state.tag, "done");
  // crossed out a week, then gone: past the week a check-off and a move answer not-known (App check 7)
  ok(await act(s, deps(), "complete", a, { "list id": l, "task id": t }));
  clock += 7 * DAY;
  const a2 = await signIn(s, "ana");
  assert.ok(ok(await act(s, deps(), "read list", a2, { "list id": l })).some((x: any) => x.taskId === t));
  clock += 1000;
  assert.ok(!ok(await act(s, deps(), "read list", a2, { "list id": l })).some((x: any) => x.taskId === t));
  assert.equal(refused(await act(s, deps(), "complete", a2, { "list id": l, "task id": t })), "notKnown");
  assert.equal(refused(await act(s, deps(), "move task", a2, { "list id": l, "task id": t, place: 1 })), "notKnown");
});

test("Job 4, keep it the author's list: a non-author's rename, delete list, add, edit, reorder or delete is refused", async () => {
  const s = await store(); const a = await signIn(s, "ana"); const b = await signIn(s, "bo");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const t = ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  const tries: [string, Record<string, unknown>][] = [
    ["rename list", { "list id": l, name: "mine" }], ["delete list", { "list id": l }],
    ["add task", { "list id": l, description: "x" }], ["edit task", { "list id": l, "task id": t, "new description": "x" }],
    ["move task", { "list id": l, "task id": t, place: 1 }], ["delete task", { "list id": l, "task id": t }],
  ];
  for (const [action, input] of tries) assert.equal(refused(await act(s, deps(), action, b, input)), "denied", action);
  const read = ok(await act(s, deps(), "read list", a, { "list id": l }));
  assert.deepEqual(read.map((x: any) => [x.taskId, x.description]), [[t, "milk"]]);
});

test("Job 5, see my lists: a person sees every list they may read, by its name and its author, and no other list", async () => {
  const s = await store(); const a = await signIn(s, "ana"); const b = await signIn(s, "bo");
  ok(await runApp(s, deps(), async (call) => call(ATOMS.Profile, "create", ["ana", "ana@example.org", "Ana"]), []));
  const la = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const lb = ok(await act(s, deps(), "make list", b, { name: "work" }));
  const mine = ok(await act(s, deps(), "read my lists", a, {}));
  assert.deepEqual(mine.map((x: any) => [x.listId, x.name, x.author, x.authorShownName]), [[la, "home", "ana", "Ana"]]);
  const theirs = ok(await act(s, deps(), "read my lists", b, {}));
  // bo holds no profile: Read Profile answers none, so the author's shown name is `a former member` (Term shown name)
  assert.deepEqual(theirs.map((x: any) => [x.listId, x.name, x.author, x.authorShownName]), [[lb, "work", "bo", "a former member"]]);
});

test("make list grants the author both scopes, as two calls (its row); read list carries no shown name for a pending task", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const snap = await s.snapshot();
  const scopes = (await s.readSet(snap, ATOMS.Permissions.table, [])).map((g: any) => g.record.actionScope).sort();
  assert.deepEqual(scopes, [`${l}:author`, `${l}:member`]);
  ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  const [t] = ok(await act(s, deps(), "read list", a, { "list id": l }));
  assert.equal("completedByShownName" in t, false);
});

test("delete list answers List's Delete List's answer, with tasks or with none (App answer 3)", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const empty = ok(await act(s, deps(), "make list", a, { name: "empty" }));
  const full = ok(await act(s, deps(), "make list", a, { name: "full" }));
  ok(await act(s, deps(), "add task", a, { "list id": full, description: "milk" }));
  const e = await act(s, deps(), "delete list", a, { "list id": empty });
  const f = await act(s, deps(), "delete list", a, { "list id": full });
  assert.deepEqual(ok(e), ok(f));
  assert.deepEqual(ok(await act(s, deps(), "read my lists", a, {})), []);
});
