// ai-built: the tests of the placing of the lists no person's order holds (place-lists.sdd), run on the store GRACE_STORE
// names (memory by default): a fixture of lists, grants and list Ordering entries as the builds before list Ordering
// kept each person's order left them (a list granted, none placed), written through the atoms' own actions, placed by
// app/place-lists.ts and read back through list Ordering's Read Order.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { ATOMS, TABLES } from "./app.js";
import { placeLists } from "./place-lists.js";
import { INSTANCES, migrateOrdering, oldTable } from "./migrate-ordering.js";
import { run, runApp, type Deps } from "../store/runner.js";
import { type Store } from "../store/store.js";
import { end, fresh } from "../store/fixtures.js";

const dir = mkdtempSync(join(tmpdir(), "place-lists-"));
after(async () => { rmSync(dir, { recursive: true, force: true }); await end(); });
let n = 0;
const copyPath = () => join(dir, `copy-${++n}.json`);
// ids that sort as they were made, so that "the order of the list ids" is the order the lists were made in
const deps = (): Deps => ({ clock: () => "2026-12-29T12:00:00Z", id: () => `i${String(++n).padStart(4, "0")}` });
const atoms = { Permissions: ATOMS["Permissions"], List: ATOMS["List"], "list Ordering": ATOMS["list Ordering"] };
const ok = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };

async function emptyStore(): Promise<Store> {
  const s = fresh();
  for (const t of TABLES) await s.declare(t);
  return s;
}
/** A list made as Todo's build made it: the list, the grants of its author and member, no entry in list Ordering. */
const oldList = (s: Store, name: string, author: string) => runApp(s, deps(), async (call) => {
  const l = await call(ATOMS.List, "makeList", [name, author]);
  await call(ATOMS.Permissions, "grant", [author, `${l}:author`]);
  await call(ATOMS.Permissions, "grant", [author, `${l}:member`]);
  return l;
}, []).then(ok);
const grantMember = (s: Store, who: string, l: string) =>
  runApp(s, deps(), async (call) => call(ATOMS.Permissions, "grant", [who, `${l}:member`]), []).then(ok);
const placeOne = (s: Store, who: string, l: string) => run(s, ATOMS["list Ordering"], deps(), "placeItem", [who, l]).then(ok);
const order = async (s: Store, who: string): Promise<string[]> => ok(await run(s, ATOMS["list Ordering"], deps(), "readOrder", [who]));
const entries = async (s: Store) => (await s.reading((snap) => s.readSet(snap, ATOMS["list Ordering"].table, []))).map((f) => f.record);

/** Ann holds three lists of which one is placed, Bob one that is not, Cy none placed, and Dee an ended grant and a list
 *  that was deleted; the lists are ids i-ordered a < b < c < d < e. */
async function filled() {
  const s = await emptyStore();
  const a = await oldList(s, "a", "ann");
  const b = await oldList(s, "b", "ann");
  const c = await oldList(s, "c", "ann");
  await placeOne(s, "ann", b);                         // the one of Ann's three that is placed, at 1
  await grantMember(s, "bob", a);                      // Bob's only list, none placed
  const ended = await grantMember(s, "dee", c);        // Dee's grant, ended below
  await runApp(s, deps(), async (call) => call(ATOMS.Permissions, "revoke", [ended]), []).then(ok);
  const gone = await oldList(s, "d", "dee");           // Dee's own list, which is then deleted (its grants stay)
  await runApp(s, deps(), async (call) => call(ATOMS.List, "deleteList", [gone]), []).then(ok);
  const e = await oldList(s, "e", "cy");
  return { s, a, b, c, e, gone };
}
const summary = (r: { placed: { actor: string; list: string; place: number }[] }) => r.placed.map((p) => [p.actor, p.list, p.place]);

test("before the placing a list no one's order holds is not in that order (why it is placed)", async () => {
  const { s, b } = await filled();
  assert.deepEqual(await order(s, "ann"), [b]);
  assert.deepEqual(await order(s, "bob"), []);
  assert.deepEqual(await order(s, "cy"), []);
});

test("an actor with three lists of which one is placed has the two others placed at the bottom, in list id order; an actor with none placed has them all placed", async () => {
  const { s, a, b, c, e } = await filled();
  const r = await placeLists(s, atoms, { copy: copyPath(), clock: () => "2026-12-29T12:00:00Z" });
  assert.deepEqual(await order(s, "ann"), [b, a, c]);   // b stood at 1; a and c follow, a before c
  assert.deepEqual(await order(s, "bob"), [a]);
  assert.deepEqual(await order(s, "cy"), [e]);
  assert.deepEqual(summary(r), [["ann", a, 2], ["ann", c, 3], ["bob", a, 1], ["cy", e, 1]]);
  assert.equal(typeof r.position, "number");
  assert.equal(r.already, 1);                            // Ann's b
});

test("an ended grant and a deleted list are not placed", async () => {
  const { s, c, gone } = await filled();
  await placeLists(s, atoms, { copy: copyPath() });
  assert.deepEqual(await order(s, "dee"), []);           // her grant on c ended; her list d is gone
  assert.ok(!(await entries(s)).some((e) => e.itemId === gone || (e.sequenceKey === "dee" && e.itemId === c)));
});

test("the entry placed is the one list Ordering's own Place Item writes: the same record, the same place", async () => {
  const { s, a } = await filled();
  const t = await emptyStore();
  const x = await oldList(t, "a", "bob");                // the same shape on a store of its own: Bob's list, placed by the action
  await placeOne(t, "bob", x);
  await placeLists(s, atoms, { copy: copyPath() });
  const mine = (await entries(s)).find((e) => e.sequenceKey === "bob" && e.itemId === a)!;
  const theirs = (await entries(t)).find((e) => e.sequenceKey === "bob")!;
  assert.deepEqual(Object.keys(mine).sort(), Object.keys(theirs).sort());
  assert.equal(mine.place, theirs.place);
});

test("the rebuilt Place Item goes on from the placed lists: the next list made takes the place after them", async () => {
  const { s, a, b, c } = await filled();
  await placeLists(s, atoms, { copy: copyPath() });
  const f = await oldList(s, "f", "ann");
  assert.equal(await placeOne(s, "ann", f), 4);
  assert.deepEqual(await order(s, "ann"), [b, a, c, f]);
});

test("a dry run reads, writes the copy, reports, and writes nothing to the store", async () => {
  const { s, a, b } = await filled();
  const before = await s.positions();
  const copy = copyPath();
  const r = await placeLists(s, atoms, { copy, dryRun: true });
  assert.equal(r.placed.length, 4);
  assert.equal(r.position, undefined);
  assert.deepEqual(await s.positions(), before);
  const c = JSON.parse(readFileSync(copy, "utf8"));
  assert.deepEqual(c.read.map((e: any) => [e.entry.sequenceKey, e.entry.itemId, e.entry.place]), [["ann", b, 1]]);
  assert.deepEqual(c.placed.map((e: any) => [e.entry.sequenceKey, e.entry.itemId, e.entry.place]),
    [["ann", a, 2], ["ann", c.placed[1].entry.itemId, 3], ["bob", a, 1], ["cy", c.placed[3].entry.itemId, 1]]);
});

test("the copy is written once, before the store is written, and the placing is one commit", async () => {
  const { s } = await filled();
  const before = (await s.positions()).length;
  const written: { path: string; commits: number }[] = [];
  const copy = copyPath();
  const r = await placeLists(s, atoms, { copy, write: (path) => { written.push({ path, commits: 0 }); } ,
    beforeCommit: async () => { assert.equal(written.length, 1); assert.equal((await s.positions()).length, before); } });
  assert.equal(written.length, 1);
  assert.equal(written[0].path, copy);
  assert.equal((await s.positions()).length, before + 1);   // four entries, one commit
  assert.equal(r.placed.length, 4);
});

test("a second run finds every list placed and writes nothing", async () => {
  const { s } = await filled();
  await placeLists(s, atoms, { copy: copyPath() });
  const before = await s.positions();
  const r = await placeLists(s, atoms, { copy: copyPath() });
  assert.deepEqual(r.placed, []);
  assert.equal(r.already, 5);                            // Ann's three, Bob's one, Cy's one
  assert.equal(r.position, undefined);
  assert.deepEqual(await s.positions(), before);
});

test("no copy, no placing: a run that writes refuses without a copy file", async () => {
  const { s } = await filled();
  const before = await s.positions();
  await assert.rejects(placeLists(s, atoms, {}), /no --copy file/);
  assert.deepEqual(await s.positions(), before);
});

test("a write between the reads and the commit: the commit's checks fail and nothing is placed (Execution Contract Database 2)", async () => {
  const { s, b } = await filled();
  await assert.rejects(placeLists(s, atoms, { copy: copyPath(), beforeCommit: async () => {
    await grantMember(s, "bob", b);                      // another call comes between: Bob is granted a list
  } }), /check/);
  assert.deepEqual(await order(s, "ann"), [b]);          // all or none: Ann's, Bob's, Cy's
  assert.deepEqual(await order(s, "bob"), []);
  assert.deepEqual(await order(s, "cy"), []);
});

/** A person's order as the build before the sequence key wrote it (the column `list_id` holds the sequence): what a store the last
 *  deployed build filled holds. Ann holds a, b: the old build placed a. */
async function oldFormStore() {
  const s = await emptyStore();
  const a = await oldList(s, "a", "ann");
  const b = await oldList(s, "b", "ann");
  await s.commit([{ kind: "put", table: oldTable(ATOMS["list Ordering"].table), record: { listId: "ann", itemId: a, place: 1 } }], []);
  return { s, a, b };
}

test("an entry that keeps its sequence in the old column refuses the placing, naming the script that carries it, in a dry run too, and writes no copy and no entry (the staging stop, check:2)", async () => {
  const { s } = await oldFormStore();
  const before = await s.positions();
  for (const dryRun of [true, false]) {
    const copy = copyPath();
    await assert.rejects(placeLists(s, atoms, { copy, dryRun }), /list_entries holds 1 entry with no sequence key.*migrate-ordering/s);
    assert.throws(() => readFileSync(copy), /ENOENT/);
  }
  assert.deepEqual(await s.positions(), before);
});

test("after the entries are carried to the sequence key the placing counts them as placed and places the rest", async () => {
  const { s, a, b } = await oldFormStore();
  const tables = Object.fromEntries(INSTANCES.map((i) => [i, ATOMS[i].table]));
  await migrateOrdering(s, tables, { copy: copyPath() });
  const r = await placeLists(s, atoms, { copy: copyPath(), clock: () => "2026-12-29T12:00:00Z" });
  assert.equal(r.already, 1);                            // Ann's a, carried
  assert.deepEqual(summary(r), [["ann", b, 2]]);
  assert.deepEqual(await order(s, "ann"), [a, b]);
});
