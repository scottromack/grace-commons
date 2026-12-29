// ai-built: the app's three journals are Event Log's streams (unit `build: the app's three journals are Event Log's
// streams`, step 5). What an app action appends to `task events`, `assignment events` and `invitation events` is read
// back by Event Log's own [Read], each stream after the calls holding one record for each admitted call that names one,
// in the commit order, numbered 1, 2, 3 (Event Log Operation 6, Invariant 3); a call that appends several (delete list
// on a list of three tasks) appends them in one commit, numbered one after another (Database 1); a refused call appends
// none (Read 4).
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { act, ATOMS, TABLES } from "./app.js";
import { streams } from "./gen/shared_todo_journals.js";
import { runApp, type Deps } from "../store/runner.js";
import { type Store, type Write } from "../store/store.js";
import { end, fresh } from "../store/fixtures.js";

after(end);
let ids = 0;
const deps = (): Deps => ({ clock: () => "2026-11-30T12:00:00.000Z", id: () => `j${++ids}` });
const store = async (): Promise<Store> => { const s = fresh(); for (const t of TABLES) await s.declare(t); return s; };
const ok = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };
const bytes = (s: string) => Array.from(new TextEncoder().encode(s));
const signUp = async (s: Store, email: string, name: string): Promise<{ session: string; actor: string }> => {
  const sent: any[] = [];
  ok(await act(s, deps(), "request sign up", null, { email }, (m) => sent.push(m)));
  const link = sent.pop();
  const issued = ok(await act(s, deps(), "finish sign up", null,
    { "actor id": link.actorId, "link token": link.token, email, password: `${name} pass phrase long`, "user name": name }));
  return { session: issued.value.sessionTokenDigest, actor: link.actorId };
};
/** A stream read back by Event Log's own Read: each record's number and the action its data names. */
const readStream = async (s: Store, actor: string): Promise<{ n: number; action: string }[]> => {
  const out = ok(await runApp(s, deps(), async (call) =>
    call(ATOMS["Event Log"], "read", [{ sequenceRange: [1] }], { seam: { suppliedStream: bytes(streams[actor]) } }), []));
  return out.map((e: any) => ({ n: e.sequenceNumber, action: JSON.parse(new TextDecoder().decode(Uint8Array.from(e.data))).action }));
};
/** The store as one call sees it, its commits recorded. */
const watched = (store: Store, commits: Write[][]): Store =>
  Object.assign(Object.create(Object.getPrototypeOf(store)), store, {
    commit: async (w: Write[], c: any) => { const r = await store.commit(w, c); commits.push(w); return r; } });
const taskOf = (list: any, i: number) => list.tasks[i].taskId;

test("the page names three streams, one for each journal need, and the app serves each atom's need in its stream (Bonds journal 8)", () => {
  assert.deepEqual(streams, { Task: "task events", Assignment: "assignment events", Invitation: "invitation events" });
  for (const [atom, name] of Object.entries(streams)) assert.equal(ATOMS[atom].stream?.name, name);
  assert.equal(ATOMS["Event Log"].stream, undefined);
});

test("each stream holds one record for each admitted call that names one, in commit order, numbered from 1 (Event Log Invariant 3)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  for (const d of ["milk", "eggs", "bread"]) ok(await act(s, deps(), "add task", A.session, { "list id": l, description: d }));
  assert.equal((await act(s, deps(), "add task", B.session, { "list id": l, description: "no" }) as any).value.tag, "denied");
  const sent: any[] = [];
  ok(await act(s, deps(), "invite", A.session, { "list id": l, email: "bea@example.com" }, (m) => sent.push(m)));
  ok(await act(s, deps(), "accept", B.session, { "invitation token": sent[0].token }));
  const read = ok(await act(s, deps(), "read list", B.session, { "list id": l }));
  ok(await act(s, deps(), "take", B.session, { "list id": l, "task id": taskOf(read, 0) }));
  ok(await act(s, deps(), "drop", B.session, { "list id": l, "task id": taskOf(read, 0) }));
  ok(await act(s, deps(), "complete", A.session, { "list id": l, "task id": taskOf(read, 1) }));
  assert.deepEqual(await readStream(s, "Task"), [["Add", 1], ["Add", 2], ["Add", 3], ["Complete", 4]].map(([action, n]) => ({ n, action })));
  assert.deepEqual(await readStream(s, "Assignment"), [["Assign", 1], ["Release", 2]].map(([action, n]) => ({ n, action })));
  assert.deepEqual(await readStream(s, "Invitation"), [["Initiate", 1], ["Accept", 2]].map(([action, n]) => ({ n, action })));
});

test("delete list on a list of three tasks appends three records in one commit, numbered one after another (Database 1; Event Log Invariant 3)", async () => {
  const base = await store(); const commits: Write[][] = []; const s = watched(base, commits);
  const A = await signUp(s, "ann@example.com", "Ann");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  for (const d of ["milk", "eggs", "bread"]) ok(await act(s, deps(), "add task", A.session, { "list id": l, description: d }));
  commits.length = 0;
  ok(await act(s, deps(), "delete list", A.session, { "list id": l }));
  assert.equal(commits.length, 1, "one commit");
  const events = commits[0].filter((w: any) => w.kind === "put" && w.table.name === ATOMS["Event Log"].table.name) as any[];
  assert.deepEqual(events.map((w) => w.record.sequenceNumber), [4, 5, 6]);
  assert.deepEqual(events.map((w) => new TextDecoder().decode(Uint8Array.from(w.record.stream))), ["task events", "task events", "task events"]);
  const rows = commits[0].filter((w: any) => w.kind === "put" && w.table.name === ATOMS["Event Log"].tables!.eventLogStream.name) as any[];
  assert.equal(rows.at(-1).record.nextSequenceNumber, 7);
  assert.deepEqual((await readStream(s, "Task")).map((e) => e.n), [1, 2, 3, 4, 5, 6]);
  assert.deepEqual((await readStream(s, "Task")).slice(3).map((e) => e.action), ["Delete List Tasks", "Delete List Tasks", "Delete List Tasks"]);
});

test("a call an app action refuses appends nothing, and a stream no call has appended to reads empty (Read 4)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  assert.equal((await act(s, deps(), "add task", B.session, { "list id": l, description: "no" }) as any).value.tag, "denied");
  assert.deepEqual(await readStream(s, "Task"), []);
  assert.deepEqual(await readStream(s, "Assignment"), []);
  assert.deepEqual(await readStream(s, "Invitation"), []);
});
