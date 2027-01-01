// ai-built: the tests of Ordering's migration to the sequence key (migrate-ordering.sdd), run on the store GRACE_STORE
// names (memory by default): a fixture of entries as the build before this one wrote them (the column `list_id`), in
// both instances the app holds, carried by app/migrate-ordering.ts and read back through the rebuilt Ordering.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { existsSync, mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { act, ATOMS, TABLES } from "./app.js";
import { INSTANCES, migrateOrdering, oldTable } from "./migrate-ordering.js";
import { MAX_WRITES } from "../store/xtdb.js";
import { run, runApp, type Deps } from "../store/runner.js";
import { type Store, type Table } from "../store/store.js";
import { end, fresh } from "../store/fixtures.js";

const dir = mkdtempSync(join(tmpdir(), "migrate-ordering-"));
after(async () => { rmSync(dir, { recursive: true, force: true }); await end(); });
const tables: Record<string, Table> = Object.fromEntries(INSTANCES.map((i) => [i, ATOMS[i].table]));
let n = 0;
const copyPath = () => join(dir, `copy-${++n}.json`);
const deps: Deps = { clock: () => "2026-12-21T12:00:00Z", id: () => `id${++n}` };

// the old form, as Todo's and the sharing build's Ordering wrote it: task Ordering's two lists (l1: a, b, c; l2: d),
// list Ordering's order of one person's lists (p1: l2, l1)
const OLD = {
  "task Ordering": [["l1", "a", 1], ["l1", "b", 2], ["l1", "c", 3], ["l2", "d", 1]],
  "list Ordering": [["p1", "l2", 1], ["p1", "l1", 2]],
} as Record<string, [string, string, number][]>;

async function oldStore(): Promise<Store> {
  const s = fresh();
  for (const t of TABLES) await s.declare(t);
  for (const i of INSTANCES)
    await s.commit(OLD[i].map(([listId, itemId, place]) => ({ kind: "put" as const, table: oldTable(tables[i]),
      record: { listId, itemId, place } })), []);
  return s;
}
async function emptyStore(): Promise<Store> {
  const s = fresh();
  for (const t of TABLES) await s.declare(t);
  return s;
}
const ok = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };
/** A session for a person, from Session's Issue as app.test.ts gives it (the actor minted with the id `who` first). */
const signIn = async (s: Store, who: string): Promise<string> => {
  await runApp(s, { ...deps, id: () => who }, async (call) => call(ATOMS["Actor Identity"], "mintActorId", []), []);
  return ok(await runApp(s, deps, async (call) => call(ATOMS.Session, "issue", [who, `cred-${who}`, "shared todo", null]), [])).value.sessionTokenDigest;
};
const order = async (s: Store, i: string, key: string) => {
  const r: any = await run(s, ATOMS[i], deps, "readOrder", [key]);
  assert.equal(r.tag, "right");
  return r.value.answer;
};
const raw = async (s: Store, i: string) =>
  (await s.reading((snap) => s.readSet(snap, oldTable(tables[i]), []))).map((f) => f.record);

test("before the migration the rebuilt Ordering reads no order from the old entries (why they are carried)", async () => {
  const s = await oldStore();
  assert.deepEqual(await order(s, "task Ordering", "l1"), []);
  assert.deepEqual(await order(s, "list Ordering", "p1"), []);
});

test("a dry run reads, writes the copy, reports, and writes nothing to the store", async () => {
  const s = await oldStore();
  const before = await s.positions();
  const copy = copyPath();
  const r = await migrateOrdering(s, ATOMS, { copy, dryRun: true });
  assert.deepEqual(r.tables.map((t) => [t.table, t.read, t.carried, t.already]), [["entries", 4, 4, 0], ["list_entries", 2, 2, 0]]);
  assert.deepEqual(await s.positions(), before);
  const c = JSON.parse(readFileSync(copy, "utf8"));
  // every old entry, in the store's read order (Read 5: by first commit, then by key)
  const rows = (t: string) => c.tables[t].map((e: any) => [e.entry.listId, e.entry.itemId, e.entry.place]).sort();
  assert.deepEqual(rows("entries"), [...OLD["task Ordering"]].sort());
  assert.deepEqual(rows("list_entries"), [...OLD["list Ordering"]].sort());
});

test("a carry of more writes than one commit takes is refused in the dry run, naming both numbers, before a copy or a write", async () => {
  const s = fresh();
  for (const t of TABLES) await s.declare(t);
  const t = oldTable(tables["task Ordering"]);
  const put = (i: number) => ({ kind: "put" as const, table: t, record: { listId: "l" + (i % 7), itemId: "i" + i, place: i } });
  const seeded = Array.from({ length: MAX_WRITES + 1 }, (_, i) => put(i));
  for (let k = 0; k < seeded.length; k += MAX_WRITES) await s.commit(seeded.slice(k, k + MAX_WRITES), []);   // XTDB refuses a commit of more than MAX_WRITES, so the fixture stands in two commits
  const before = await s.positions();
  for (const dryRun of [true, false]) {
    const copy = copyPath();
    await assert.rejects(migrateOrdering(s, ATOMS, { copy, dryRun }),
      (e: Error) => e.message.includes(`${MAX_WRITES + 1} writes`) && e.message.includes(`takes ${MAX_WRITES}`));
    assert.equal(existsSync(copy), false, "no copy written");
    assert.deepEqual(await s.positions(), before, "nothing written to the store");
  }
});

test("the migration copies first, then carries every entry to its sequence key in one commit; the order reads as it stood", async () => {
  const s = await oldStore();
  const copy = copyPath();
  const before = (await s.positions()).length;
  const written: { path: string; text: string; commits: number }[] = [];
  // the copy is written once, while the store still holds only the old entries' commits
  let commits = before;
  const r = await migrateOrdering(s, ATOMS, { copy, write: (path, text) => { written.push({ path, text, commits }); },
                                               beforeCommit: async () => { commits = (await s.positions()).length; } });
  assert.equal(written.length, 1);
  assert.equal(written[0].path, copy);
  assert.equal(written[0].commits, before);
  assert.equal(JSON.parse(written[0].text).tables.entries.length, 4);
  assert.equal((await s.positions()).length, before + 1);          // one commit carries both instances
  assert.deepEqual(r.tables.map((t) => [t.table, t.carried]), [["entries", 4], ["list_entries", 2]]);
  assert.equal(typeof r.position, "number");
  assert.deepEqual(await order(s, "task Ordering", "l1"), ["a", "b", "c"]);
  assert.deepEqual(await order(s, "task Ordering", "l2"), ["d"]);
  assert.deepEqual(await order(s, "list Ordering", "p1"), ["l2", "l1"]);
  for (const i of INSTANCES) assert.ok((await raw(s, i)).every((e) => e.listId == null));   // no entry keeps list_id
  // the rebuilt Ordering writes on the carried entries: a move and a new entry at the bottom
  assert.equal((await run(s, ATOMS["task Ordering"], deps, "moveItem", ["l1", "c", 1]) as any).value.answer, 1);
  assert.equal((await run(s, ATOMS["task Ordering"], deps, "placeItem", ["l1", "e"]) as any).value.answer, 4);
  assert.deepEqual(await order(s, "task Ordering", "l1"), ["c", "a", "b", "e"]);
});

test("a second run finds every entry carried and writes nothing", async () => {
  const s = await oldStore();
  await migrateOrdering(s, ATOMS, { copy: copyPath() });
  const before = await s.positions();
  const r = await migrateOrdering(s, ATOMS, { copy: copyPath() });
  assert.deepEqual(r.tables.map((t) => [t.carried, t.already]), [[0, 4], [0, 2]]);
  assert.equal(r.position, undefined);
  assert.deepEqual(await s.positions(), before);
});

test("no copy, no migration: a run that writes refuses without a copy file", async () => {
  const s = await oldStore();
  const before = await s.positions();
  await assert.rejects(migrateOrdering(s, ATOMS, {}), /no --copy file/);
  assert.deepEqual(await s.positions(), before);
});

test("a write between the reads and the commit: the commit's checks fail and nothing is carried (Execution Contract Database 2)", async () => {
  const s = await oldStore();
  await assert.rejects(migrateOrdering(s, ATOMS, { copy: copyPath(), beforeCommit: async () => {
    await s.commit([{ kind: "put", table: oldTable(tables["task Ordering"]), record: { listId: "l1", itemId: "b", place: 3 } },
                    { kind: "put", table: oldTable(tables["task Ordering"]), record: { listId: "l1", itemId: "c", place: 2 } }], []);
  } }), /check/);
  assert.deepEqual(await order(s, "task Ordering", "l1"), []);
  assert.ok((await raw(s, "list Ordering")).every((e) => e.listId != null));   // all or none: list Ordering's too
});

/** Task Ordering's l1 as a build that read the new column left it: a, b, c in the old form, and z, which the rebuilt Ordering
 *  placed first (it saw none of the old entries, so z stands at 1 beside a at 1). */
async function mixedStore(): Promise<Store> {
  const s = await oldStore();
  const r: any = await run(s, ATOMS["task Ordering"], deps, "placeItem", ["l1", "z"]);
  assert.equal(r.tag, "right");
  assert.equal(r.value.answer, 1);
  return s;
}

test("a sequence holding both forms: the entries with a sequence key keep their places, the old ones follow in their old order, in one commit", async () => {
  const s = await mixedStore();
  const copy = copyPath();
  const before = (await s.positions()).length;
  const r = await migrateOrdering(s, ATOMS, { copy });
  assert.equal((await s.positions()).length, before + 1);          // one commit carries both instances, the mixed sequence too
  assert.deepEqual(await order(s, "task Ordering", "l1"), ["z", "a", "b", "c"]);
  assert.deepEqual(await order(s, "task Ordering", "l2"), ["d"]);
  assert.deepEqual(await order(s, "list Ordering", "p1"), ["l2", "l1"]);
  for (const i of INSTANCES) assert.ok((await raw(s, i)).every((e) => e.listId == null));
  // the places run from 1 with none missing (Ordering 1), the new entry's place as it stood
  const places = (await s.reading((snap) => s.readSet(snap, tables["task Ordering"], []))).map((f) => f.record)
    .filter((e) => e.sequenceKey === "l1").map((e) => [e.itemId, e.place]).sort((x, y) => (x[1] as number) - (y[1] as number));
  assert.deepEqual(places, [["z", 1], ["a", 2], ["b", 3], ["c", 4]]);
  // the report and the copy name the mixed sequence and how many of its entries went to the bottom
  assert.deepEqual(r.tables.map((t) => [t.table, t.carried, t.mixed]),
    [["entries", 4, [{ sequence: "l1", kept: 1, toBottom: 3 }]], ["list_entries", 2, []]]);
  const c = JSON.parse(readFileSync(copy, "utf8"));
  assert.deepEqual(c.mixed, { entries: [{ sequence: "l1", kept: 1, toBottom: 3 }] });
  assert.deepEqual(c.kept.entries.map((e: any) => [e.entry.itemId, e.entry.place]), [["z", 1]]);
  assert.deepEqual(c.tables.entries.filter((e: any) => e.entry.listId === "l1").map((e: any) => [e.entry.itemId, e.entry.place, e.becomes.place]).sort(),
    [["a", 1, 2], ["b", 2, 3], ["c", 3, 4]]);
  // a second run finds every entry carried and writes nothing
  const done = await s.positions();
  const again = await migrateOrdering(s, ATOMS, { copy: copyPath() });
  assert.deepEqual(again.tables.map((t) => [t.carried, t.mixed]), [[0, []], [0, []]]);
  assert.equal(again.position, undefined);
  assert.deepEqual(await s.positions(), done);
});

test("a mixed sequence's old entries keep their order among themselves: by old place, then by item id", async () => {
  const s = await emptyStore();
  await s.commit([["l1", "m", 2], ["l1", "b", 2], ["l1", "x", 1]].map(([listId, itemId, place]) => ({ kind: "put" as const,
    table: oldTable(tables["task Ordering"]), record: { listId, itemId, place } })), []);
  await run(s, ATOMS["task Ordering"], deps, "placeItem", ["l1", "z"]);
  await migrateOrdering(s, ATOMS, { copy: copyPath() });
  assert.deepEqual(await order(s, "task Ordering", "l1"), ["z", "x", "b", "m"]);    // x (old 1), then b and m (old 2), b before m by id
});

test("a write between the reads and the commit to an entry with a sequence key of a mixed sequence: Conflict, and nothing is carried", async () => {
  const s = await mixedStore();
  const before = await s.positions();
  await assert.rejects(migrateOrdering(s, ATOMS, { copy: copyPath(), beforeCommit: async () => {
    await s.commit([{ kind: "put", table: tables["task Ordering"], record: { sequenceKey: "l1", itemId: "z", place: 1 } }], []);
  } }), /check/);
  assert.equal((await s.positions()).length, before.length + 1);      // only the write that came between
  assert.deepEqual(await order(s, "task Ordering", "l1"), ["z"]);
  assert.ok((await raw(s, "list Ordering")).every((e) => e.listId != null));
});

test("list Ordering: a person with three old entries renames one of the lists on the new build, and the order reads that list, then the other two as they stood", async () => {
  const s = await emptyStore();
  const session = await signIn(s, "p1");
  // three lists as the build before made them (list, grants, no entry in list Ordering), the person's order kept in the old form
  const made: string[] = ok(await runApp(s, deps, async (call) => {
    const ids: string[] = [];
    for (const name of ["one", "two", "three"]) {
      const l = await call(ATOMS.List, "makeList", [name, "p1"]);
      await call(ATOMS.Permissions, "grant", ["p1", `${l}:author`]);
      await call(ATOMS.Permissions, "grant", ["p1", `${l}:member`]);
      ids.push(l);
    }
    return ids;
  }, []));
  await s.commit(made.map((l, i) => ({ kind: "put" as const, table: oldTable(tables["list Ordering"]), record: { listId: "p1", itemId: l, place: i + 1 } })), []);
  assert.deepEqual(await order(s, "list Ordering", "p1"), []);        // the new build reads none of the old entries
  const [one, two, three] = made;
  ok(await act(s, deps, "rename list", session, { "list id": two, name: "Mine" }));   // a list touch places it, at 1 (App check 52)
  assert.deepEqual(await order(s, "list Ordering", "p1"), [two]);
  const before = (await s.positions()).length;
  const r = await migrateOrdering(s, ATOMS, { copy: copyPath() });
  assert.equal((await s.positions()).length, before + 1);
  assert.deepEqual(r.tables.map((t) => [t.table, t.mixed]), [["entries", []], ["list_entries", [{ sequence: "p1", kept: 1, toBottom: 2 }]]]);
  assert.deepEqual(await order(s, "list Ordering", "p1"), [two, one, three]);   // the renamed list, then the other two as they stood
  assert.ok((await raw(s, "list Ordering")).every((e) => e.listId == null));
});
