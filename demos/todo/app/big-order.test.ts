// ai-built: a list that has ever held hundreds of tasks still takes one more (store/xtdb.sdd, a set check asked in parts): the app's
// actions on a list whose order holds 400 tasks, 300 of them done or removed (task Ordering keeps both), and a person on 400 lists
// renaming one, run on the store GRACE_STORE names. Every set an action reads is checked again at its commit; XTDB 2.2.1 did not
// compile an ASSERT that names ~200 members, so each of these answered storage-failure on XTDB until the check was asked in parts.
// The records are written through the store contract in place of 400 calls (a call of add task would itself have stopped at ~200).
// delete list and delete account at 400 tasks (unit `build: a commit writes each record once, so a list of hundreds of tasks can be
// deleted`): they sent ~43,000 writes before, each row's earlier writes beside its last, and XTDB ran out of heap; a commit sends
// each row once now, and the number sent is counted here, so a cost that grows with the square of a list is red before a person meets it.
import { randomUUID } from "node:crypto";
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { act, ATOMS, TABLES } from "./app.js";
import { runApp, type Atom, type Deps } from "../store/runner.js";
import { type Rec, type Store, type Write, keyOf } from "../store/store.js";
import { end, shared } from "../store/fixtures.js";

after(end);
const NOW = "2026-12-31T12:00:00Z";
const deps = (): Deps => ({ clock: () => NOW, id: () => randomUUID() });
const ok = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };
/** A session for a person, from Session's Issue as app.test.ts gives it (the actor minted with the id `who` first). */
const signIn = async (s: Store, who: string): Promise<string> => {
  await runApp(s, { ...deps(), id: () => who }, async (call) => call(ATOMS["Actor Identity"], "mintActorId", []), []);
  return ok(await runApp(s, deps(), async (call) => call(ATOMS.Session, "issue", [who, `cred-${who}`, "shared todo", null]), [])).value.sessionTokenDigest;
};
/** The records an atom's own function writes for one call, over no store (the ids are UUIDs, as the app's are). */
function recs(atom: Atom, action: string, args: unknown[], id: string): Rec[] {
  const read: any = atom.table.read;
  const inj: any = { [read.now]: NOW, [read.records]: [] };
  if (read.allocated) inj[read.allocated] = id;
  const out = atom.service[action](atom.rt, inj, ...args);
  assert.equal(out.tag, "right", JSON.stringify(out));
  return out.value.writes.filter((w: any) => w.tag === "record").map((w: any) => w.value);
}
const puts = (atom: Atom, rs: Rec[]): Write[] => rs.map((record) => ({ kind: "put" as const, table: atom.table, record }));
const batch = async (s: Store, ws: Write[]) => { for (let i = 0; i < ws.length; i += 100) await s.commit(ws.slice(i, i + 100), []); };
const lister = (name: string, who: string, lid: string): Write[] => [...puts(ATOMS.List, recs(ATOMS.List, "makeList", [name, who], lid)),
  ...puts(ATOMS.Permissions, [...recs(ATOMS.Permissions, "grant", [who, `${lid}:author`], randomUUID()), ...recs(ATOMS.Permissions, "grant", [who, `${lid}:member`], randomUUID())])];

test("a list whose order holds 400 tasks, 300 of them done or removed, takes one more, and every action of its person answers", async () => {
  const s = await shared(TABLES);
  const session = await signIn(s, "p1");
  const lid = randomUUID();
  const tasks: Rec[] = [], entries: Rec[] = [];
  for (let i = 1; i <= 400; i++) {
    const t = recs(ATOMS.Task, "add", [lid, `task ${i}`, ""], randomUUID())[0];
    if (i > 100 && i % 2) Object.assign(t, { state: { tag: "done" }, completedAt: { tag: "given", value: NOW }, completedBy: { tag: "given", value: "p1" } });
    if (i > 100 && !(i % 2)) Object.assign(t, { removedAt: { tag: "given", value: NOW } });
    tasks.push(t);
    entries.push({ sequenceKey: lid, itemId: t.taskId, place: i });
  }
  await batch(s, [...lister("big", "p1", lid), ...puts(ATOMS.Task, tasks), ...puts(ATOMS["task Ordering"], entries)]);
  const other = ok(await act(s, deps(), "make list", session, { name: "other" }));
  const call = (action: string, input: Record<string, unknown>) => act(s, deps(), action, session, input);
  assert.equal(typeof ok(await call("add task", { "list id": lid, description: "one more", note: "" })), "string");
  assert.equal(ok(await call("complete", { "list id": lid, "task id": tasks[0].taskId })), "ok");
  assert.equal(typeof ok(await call("take", { "list id": lid, "task id": tasks[1].taskId })), "string");
  assert.equal(ok(await call("move task", { "list id": lid, "task id": tasks[2].taskId, place: 3 })), 3);
  assert.equal(ok(await call("restore task", { "list id": lid, "task id": tasks[399].taskId })), "ok");
  assert.equal(ok(await call("move to list", { "list id": lid, "task id": tasks[3].taskId, "new list id": other })), "ok");
});

test("a person on 400 lists renames one", async () => {
  const s = await shared(TABLES);
  const session = await signIn(s, "q1");
  const ws: Write[] = [], entries: Rec[] = [];
  const ids = Array.from({ length: 400 }, () => randomUUID());
  ids.forEach((lid, i) => { ws.push(...lister(`list ${i + 1}`, "q1", lid)); entries.push({ sequenceKey: "q1", itemId: lid, place: i + 1 }); });
  await batch(s, [...ws, ...puts(ATOMS["list Ordering"], entries)]);
  assert.equal(ok(await act(s, deps(), "rename list", session, { "list id": ids[0], name: "mine" })), "ok");
  const lists = ok(await act(s, deps(), "read my lists", session, {}));
  assert.equal(lists.length, 400);
  assert.equal(lists.find((l: any) => l.listId === ids[0]).name, "mine");
});

/** A list of `n` tasks, 100 of them or a quarter pending, the rest done or removed (task Ordering keeps all), with its author's grants. */
const mkList = (who: string, n: number): { lid: string; ws: Write[] } => {
  const lid = randomUUID(); const tasks: Rec[] = [], entries: Rec[] = [];
  for (let i = 1; i <= n; i++) {
    const t = recs(ATOMS.Task, "add", [lid, `task ${i}`, ""], randomUUID())[0];
    if (i > n / 4 && i % 2) Object.assign(t, { state: { tag: "done" }, completedAt: { tag: "given", value: NOW }, completedBy: { tag: "given", value: who } });
    if (i > n / 4 && !(i % 2)) Object.assign(t, { removedAt: { tag: "given", value: NOW } });
    tasks.push(t); entries.push({ sequenceKey: lid, itemId: t.taskId, place: i });
  }
  return { lid, ws: [...lister("big", who, lid), ...puts(ATOMS.Task, tasks), ...puts(ATOMS["task Ordering"], entries)] };
};

/** The store with what each commit sends kept: the writes and the checks. */
const sending = (s: Store) => { const sent: { writes: Write[]; checks: unknown[] }[] = [];
  const commit = s.commit.bind(s); s.commit = async (w, c) => { sent.push({ writes: w, checks: c }); return commit(w, c); }; return sent; };
const rowsOf = (ws: Write[]) => ws.filter((w) => w.kind === "put" || w.kind === "remove").map((w: any) => `${w.table.name}/${w.kind === "put" ? keyOf(w.table, w.record) : w.key}`);

test("delete list on a list of 100 tasks sends one write for each row it leaves, and none twice", async () => {
  const s = await shared(TABLES); const sent = sending(s);
  const session = await signIn(s, "d1");
  const l = mkList("d1", 100);
  await batch(s, [...l.ws, ...puts(ATOMS["list Ordering"], [{ sequenceKey: "d1", itemId: l.lid, place: 1 }])]);
  sent.length = 0;
  assert.equal(ok(await act(s, deps(), "delete list", session, { "list id": l.lid })), "ok");
  assert.equal(sent.length, 1);
  const rows = rowsOf(sent[0].writes);
  assert.equal(new Set(rows).size, rows.length, "a row written twice in one commit");
  assert.ok(sent[0].writes.length <= 4 * 100, `${sent[0].writes.length} writes for 100 tasks`);      // it was 2,971
  const checks = sent[0].checks.map((c: any) => JSON.stringify([c.kind, c.table.name, c.key, c.version, c.where, c.members]));
  assert.equal(new Set(checks).size, checks.length, "a check sent twice");
});

test("a list of 400 tasks takes one more and is deleted, and a person with one deletes their account", async () => {
  const s = await shared(TABLES); const sent = sending(s);
  const session = await signIn(s, "d2");
  const l = mkList("d2", 400), m = mkList("d2", 400);
  await batch(s, [...l.ws, ...m.ws, ...puts(ATOMS["list Ordering"], [{ sequenceKey: "d2", itemId: l.lid, place: 1 }, { sequenceKey: "d2", itemId: m.lid, place: 2 }])]);
  assert.equal(typeof ok(await act(s, deps(), "add task", session, { "list id": l.lid, description: "one more", note: "" })), "string");
  sent.length = 0;
  assert.equal(ok(await act(s, deps(), "delete list", session, { "list id": l.lid })), "ok");
  assert.equal(sent.length, 1);
  assert.ok(sent[0].writes.length <= 4 * 401, `${sent[0].writes.length} writes for 401 tasks`);       // it was ~43,000
  sent.length = 0;
  assert.deepEqual(ok(await act(s, deps(), "delete account", session, {})), { tag: "ok" });
  assert.ok(sent.reduce((n, c) => n + c.writes.length, 0) <= 4 * 400 + 200, `${sent.map((c) => c.writes.length)} writes for a list of 400 tasks`);
});
