// ai-built: the store's own tests (store.test.sdd), one or more for each Must line of store.sdd, each named by the
// label it tests, run against the store GRACE_STORE names. A store that passes them all keeps the contract.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { Conflict, StorageFailure, Unavailable, keyOf, toRow, fromRow, type Found, type Table } from "./store.js";
import { T, again, end, fresh, kind, thing, unreachable } from "./fixtures.js";
import { execFileSync } from "node:child_process";

after(end);
const keys = (fs: Found[]) => fs.map((f) => keyOf(T, f.record));
const put = (r: any) => ({ kind: "put" as const, table: T, record: r });

test("Database 1: every write of one commit is visible together", async () => {
  const s = fresh(); await s.declare(T);
  await s.commit([put(thing("a")), put(thing("b")), put(thing("c"))], []);
  assert.deepEqual(keys(await s.readSet(await s.snapshot(), T, [])), ["a", "b", "c"]);
});

test("Database 1: a commit that fails midway leaves none of its writes visible", async () => {
  const s = fresh(); await s.declare(T);
  await assert.rejects(s.commit([put(thing("a")), put(thing("b")), put({ ...thing("x"), id: null })], []), StorageFailure);
  assert.deepEqual(keys(await s.readSet(await s.snapshot(), T, [])), []);
});

test("Database 2: a version check refuses the commit once another commit wrote the record", async () => {
  const s = fresh(); await s.declare(T);
  await s.commit([put(thing("a"))], []);
  const read = (await s.readKey(await s.snapshot(), T, "a"))!;
  await s.commit([put(thing("a", "l1", "shut"))], []);
  await assert.rejects(s.commit([put(thing("a", "l1", "open", "mine"))], [{ kind: "version", table: T, key: "a", version: read.version }]), Conflict);
  assert.equal((await s.readKey(await s.snapshot(), T, "a"))!.record.state.tag, "shut");
});

test("Database 2: an absent check refuses the commit once the record stands", async () => {
  const s = fresh(); await s.declare(T);
  await s.commit([put(thing("a"))], [{ kind: "absent", table: T, key: "a" }]);
  await assert.rejects(s.commit([put(thing("b"))], [{ kind: "absent", table: T, key: "a" }]), Conflict);
  assert.equal(await s.readKey(await s.snapshot(), T, "b"), null);
});

test("Database 2: a set check refuses the commit once a record joins or a member changes, and holds once restored", async () => {
  const s = fresh(); await s.declare(T);
  await s.commit([put(thing("a")), put(thing("b", "l2"))], []);
  const where = [{ field: "list", value: "l1" }, { field: "state", value: { tag: "open" } }];
  const fs = await s.readSet(await s.snapshot(), T, where);
  const members = fs.map((f) => ({ key: keyOf(T, f.record), version: f.version }));
  const check = { kind: "set" as const, table: T, where, members };
  await s.commit([put(thing("c", "l3"))], [check]); // a record outside the set changes nothing
  await s.commit([put(thing("j"))], []);
  await assert.rejects(s.commit([put(thing("z", "l3"))], [check]), Conflict);
  await s.commit([{ kind: "remove", table: T, key: "j" }], []);
  await s.commit([put(thing("y", "l3"))], [check]);
  await s.commit([put(thing("a", "l1", "open", "rewritten"))], []);
  await assert.rejects(s.commit([put(thing("x", "l3"))], [check]), Conflict);
});

test("Database 3: an acknowledged commit is read by every later snapshot and by another handle on the instance", async () => {
  const s = fresh(); await s.declare(T);
  await s.commit([put(thing("a"))], []);
  assert.ok(await s.readKey(await s.snapshot(), T, "a"));
  const o = again(s);
  assert.ok(await o.readKey(await o.snapshot(), T, "a"));
  await o.close();
});

test("Database 3: callers on many handles, each reading on another handle than it wrote on with the commit's token, read every write: 1000 times", async () => {
  const s = fresh(); await s.declare(T);
  const hs = [s, ...Array.from({ length: 7 }, () => again(s))];
  await Promise.all(Array.from({ length: 8 }, async (_, c) => {
    for (let i = 0; i < 125; i++) {
      const w = hs[(c + i) % 8], r = hs[(c + i + 1 + (i % 7)) % 8];
      const { token } = await w.commit([put(thing(`k${c}`, "l1", "open", `n${i}`))], []);
      const f = await r.reading((snap) => r.readKey(snap, T, `k${c}`), token);
      assert.equal(f?.record.note.value, `n${i}`, `caller ${c}, write ${i}: read back on another handle`);
    }
  }));
  for (const h of hs.slice(1)) await h.close();
});

test("Database 3: a committed write survives a restart of the database", { skip: kind === "xtdb" && !process.env.XTDB_CONTAINER }, async () => {
  const s = fresh(); await s.declare(T);
  await s.commit([put(thing("kept"))], []);
  if (kind === "xtdb") execFileSync("docker", ["restart", process.env.XTDB_CONTAINER!]);
  const o = again(s);
  let found = null;
  for (let i = 0; i < 60 && !found; i++) {
    try { found = await o.readKey(await o.snapshot(), T, "kept"); }
    catch (e) { if (!(e instanceof Unavailable)) throw e; await new Promise((r) => setTimeout(r, 1000)); }
  }
  assert.ok(found, "the record kept across the restart");
  await o.close();
});

test("Database 4: no record is written, changed or removed but by a commit that names it; an absent field takes no default", async () => {
  const s = fresh(); await s.declare(T);
  assert.deepEqual(await s.history(T, "_declare"), []); // declaring a table leaves no record in any version
  await s.commit([put(thing("a"))], []);
  const v = (await s.readKey(await s.snapshot(), T, "a"))!;
  await s.commit([put(thing("b"))], []);
  await new Promise((r) => setTimeout(r, 50));
  const w = (await s.readKey(await s.snapshot(), T, "a"))!;
  assert.equal(w.version, v.version);
  assert.deepEqual(w.record, thing("a"));
  assert.deepEqual(w.record.note, { tag: "none" });
});

test("Database 5: every committed version stays readable, a removed record's included; an erase removes every version", async () => {
  const s = fresh(); await s.declare(T);
  await s.commit([put(thing("a"))], []);
  await s.commit([put(thing("a", "l1", "shut"))], []);
  await s.commit([{ kind: "remove", table: T, key: "a" }], []);
  const h = await s.history(T, "a");
  assert.deepEqual(h.map((v) => v.record?.state.tag ?? null), ["open", "shut", null]);
  assert.equal(await s.readKey(await s.snapshot(), T, "a"), null);
  await s.commit([put(thing("e"))], []);
  await s.commit([put(thing("e", "l1", "shut"))], []);
  await s.commit([{ kind: "erase", table: T, key: "e" }], []);
  assert.deepEqual(await s.history(T, "e"), []);
});

test("Database 6: a commit takes out only the records its writes name", async () => {
  const s = fresh(); await s.declare(T);
  await s.commit([put(thing("a")), put(thing("b"))], []);
  await s.commit([{ kind: "remove", table: T, key: "a" }, put(thing("c"))], []);
  assert.deepEqual(keys(await s.readSet(await s.snapshot(), T, [])), ["b", "c"]);
});

test("Database 7: every handle on one instance reads every record its calls wrote; another instance reads none of them", async () => {
  const s = fresh(); await s.declare(T);
  const o = again(s);
  await o.commit([put(thing("a"))], []);
  await s.commit([put(thing("b"))], []);
  assert.deepEqual(keys(await s.readSet(await s.snapshot(), T, [])), ["a", "b"]);
  assert.deepEqual(keys(await o.readSet(await o.snapshot(), T, [])), ["a", "b"]);
  const other = fresh(); await other.declare(T);
  assert.deepEqual(keys(await other.readSet(await other.snapshot(), T, [])), []);
  await o.close();
});

test("Database 8: the state at each past commit reads as that commit left it", async () => {
  const s = fresh(); await s.declare(T);
  const p1 = (await s.commit([put(thing("a"))], [])).position;
  const p2 = (await s.commit([put(thing("b")), put(thing("a", "l1", "shut"))], [])).position;
  const p3 = (await s.commit([{ kind: "remove", table: T, key: "b" }], [])).position;
  const at = async (p: number) => (await s.readSet(await s.snapshotAt(p), T, [])).map((f) => `${f.record.id}:${f.record.state.tag}`);
  assert.deepEqual(await at(p1), ["a:open"]);
  assert.deepEqual(await at(p2), ["a:shut", "b:open"]);
  assert.deepEqual(await at(p3), ["a:shut"]);
  assert.equal(await s.readKey(await s.snapshotAt(p1), T, "b"), null);
});

test("Order 1: commits take positions that only increase, listed in one order every reader reads", async () => {
  const s = fresh(); await s.declare(T);
  const ps: number[] = [];
  for (const id of ["a", "b", "c"]) ps.push((await s.commit([put(thing(id))], [])).position);
  assert.ok(ps[0] < ps[1] && ps[1] < ps[2]);
  const all = await s.positions();
  assert.deepEqual(all.filter((p) => ps.includes(p)), ps);
  const o = again(s);
  assert.deepEqual((await o.positions()).filter((p) => ps.includes(p)), ps);
  await o.close();
});

test("Order 2: of two commits that read one record, the one in the lower position wins; the later is refused", async () => {
  const s = fresh(); await s.declare(T);
  await s.commit([put(thing("a"))], []);
  const snap = await s.snapshot();
  const v = (await s.readKey(snap, T, "a"))!.version;
  const check = [{ kind: "version" as const, table: T, key: "a", version: v }];
  const results = await Promise.allSettled([
    s.commit([put(thing("a", "l1", "open", "first"))], check),
    s.commit([put(thing("a", "l1", "open", "second"))], check)]);
  const won = results.filter((r) => r.status === "fulfilled");
  assert.equal(won.length, 1);
  assert.ok(results.some((r) => r.status === "rejected" && r.reason instanceof Conflict));
  const note = (await s.readKey(await s.snapshot(), T, "a"))!.record.note.value;
  assert.equal(note, results[0].status === "fulfilled" ? "first" : "second");
});

test("Read 1: a read the database does not answer throws Unavailable", async () => {
  const s = unreachable();
  await assert.rejects(s.snapshot(), Unavailable);
  await s.close();
});

test("Read 2: a failed read answers nothing, never an empty answer a guard could decide on", async () => {
  const s = fresh(); await s.declare(T);
  await s.commit([put(thing("a"))], []);
  const snap = await s.snapshot();
  const u = unreachable();
  await assert.rejects(u.readKey(snap, T, "a"), Unavailable);
  await assert.rejects(u.readSet(snap, T, []), Unavailable);
  await u.close();
});

test("Read 3: a read writes nothing", async () => {
  const s = fresh(); await s.declare(T);
  await s.commit([put(thing("a"))], []);
  const before = await s.positions();
  await s.readKey(await s.snapshot(), T, "a");
  await s.readSet(await s.snapshot(), T, []);
  assert.deepEqual(await s.positions(), before); // no commit came of the reads (tests run one file at a time)
  assert.deepEqual((await s.history(T, "a")).length, 1);
});

test("Read 4: a commit the database refuses answers StorageFailure and none of its writes is visible", async () => {
  const s = fresh(); await s.declare(T);
  await assert.rejects(s.commit([put(thing("a")), put({ ...thing("b"), id: null })], []), StorageFailure);
  assert.equal(await s.readKey(await s.snapshot(), T, "a"), null);
});

test("Read 5: a set read answers in one order: by the commit that first wrote each record, then by key", async () => {
  const s = fresh(); await s.declare(T);
  await s.commit([put(thing("m"))], []);
  await s.commit([put(thing("c")), put(thing("b"))], []);
  await s.commit([put(thing("a"))], []);
  await s.commit([put(thing("m", "l1", "open", "a later version"))], []);
  assert.deepEqual(keys(await s.readSet(await s.snapshot(), T, [{ field: "list", value: "l1" }])), ["m", "b", "c", "a"]);
});

test("Read 6: a set read answers the whole match, with no cap", async () => {
  const s = fresh(); await s.declare(T);
  const many = Array.from({ length: 1500 }, (_, i) => put(thing(`k${String(i).padStart(4, "0")}`, i % 3 ? "l1" : "l2")));
  await s.commit(many, []);
  assert.equal((await s.readSet(await s.snapshot(), T, [{ field: "list", value: "l1" }])).length, 1000);
  assert.equal((await s.readSet(await s.snapshot(), T, [])).length, 1500);
});

test("Read 7: a commit keeps what an admitted call writes, its journal record included", async () => {
  const s = fresh(); await s.declare(T);
  await s.commit([put(thing("a")), { kind: "append", journal: "things_journal", id: "j1", event: { action: "Add", thing: thing("a") } }], []);
  assert.ok(await s.readKey(await s.snapshot(), T, "a"));
});

test("an int column and a bytes column carry their values as text and back; a bytes key is its hex", () => {
  // Event Log's per-stream row: the stream (a byte sequence) is the key, the next sequence number an integer
  const t: Table = { name: "event_log_streams", record: "event log stream", key: "stream", columns: [
    { field: "stream", column: "_id", kind: "bytes" }, { field: "nextSequenceNumber", column: "next_sequence_number", kind: "int" }] };
  const rec = { stream: [0, 108, 255], nextSequenceNumber: 42 };
  assert.deepEqual(toRow(t, rec), { _id: "006cff", next_sequence_number: "42" });
  assert.deepEqual(fromRow(t, toRow(t, rec)), rec);
  assert.equal(keyOf(t, rec), "006cff");
  assert.notEqual(keyOf(t, { stream: [0, 108] }), keyOf(t, rec));   // byte for byte (Event Log Identity 11)
});

test("a key of several fields is the JSON text of its fields: two records share it only when they share every field", () => {
  const K: Table = { name: "pairs", record: "pair", key: ["listId", "itemId"], columns: [
    { field: "listId", column: "list_id", kind: "text" }, { field: "itemId", column: "item_id", kind: "text" }] };
  assert.equal(keyOf(K, { listId: "l1", itemId: "a" }), keyOf(K, { itemId: "a", listId: "l1" }));
  assert.notEqual(keyOf(K, { listId: "a,b", itemId: "c" }), keyOf(K, { listId: "a", itemId: "b,c" }));
  assert.notEqual(keyOf(K, { listId: "l1", itemId: "a" }), keyOf(K, { listId: "l2", itemId: "a" }));
  assert.equal(toRow(K, { listId: "l1", itemId: "a" })._id, JSON.stringify(["l1", "a"]));
});

test("a column of pairs keeps the list as its JSON text, in its order; a row carrying none reads the empty list", async () => {
  // Deletion Record's key values (Term key values: word and value pairs, empty where the call supplies none), written
  // and read back through the store GRACE_STORE names
  const P: Table = { name: "with_pairs", record: "with pairs", key: "id", columns: [
    { field: "id", column: "_id", kind: "text" }, { field: "keyValues", column: "key_values", kind: "pairs" }] };
  const kv = [{ keyWord: "attestation id", value: "att_5501" }, { keyWord: "a, b", value: "[x]" }];
  assert.deepEqual(toRow(P, { id: "r1", keyValues: kv }), { _id: "r1", key_values: JSON.stringify(kv) });
  assert.deepEqual(fromRow(P, { _id: "r0" }), { id: "r0", keyValues: [] });
  const s = fresh();
  await s.declare(P);
  await s.commit([{ kind: "put", table: P, record: { id: "r1", keyValues: kv } }, { kind: "put", table: P, record: { id: "r2", keyValues: [] } }], []);
  const snap = await s.snapshot();
  assert.deepEqual((await s.readKey(snap, P, "r1"))?.record, { id: "r1", keyValues: kv });
  assert.deepEqual((await s.readKey(snap, P, "r2"))?.record, { id: "r2", keyValues: [] });
  await s.close();
});
