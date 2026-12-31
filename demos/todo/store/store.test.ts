// ai-built: the store's own tests (store.test.sdd), one or more for each Must line of store.sdd, each named by the
// label it tests, run against the store GRACE_STORE names. A store that passes them all keeps the contract.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { Conflict, StorageFailure, Unavailable, keyOf, toRow, fromRow, type Found, type Table } from "./store.js";
import { T, again, end, fresh, kind, thing, unreachable } from "./fixtures.js";
import { MAX_WRITES } from "./xtdb.js";
import { execFileSync } from "node:child_process";
import * as printed from "../app/gen/shared_todo_runner.js";
import { act, ATOMS, TABLES } from "../app/app.js";
import { runApp as runApp_ } from "./runner.js";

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

test("Database 2: a set check of 1,000 members holds, and each change of the set, in the first member's place and in the last, is a Conflict", async () => {
  const s = fresh(); await s.declare(T);
  const ids = Array.from({ length: 1000 }, (_, i) => `m${String(i).padStart(4, "0")}`);
  for (let i = 0; i < ids.length; i += 100) await s.commit(ids.slice(i, i + 100).map((id) => put(thing(id, "big"))), []);
  const where = [{ field: "list", value: "big" }];
  const members = async () => (await s.readSet(await s.snapshot(), T, where)).map((f) => ({ key: keyOf(T, f.record), version: f.version }));
  const check = async () => ({ kind: "set" as const, table: T, where, members: await members() });
  const other = (id: string) => put(thing(id, "elsewhere"));
  assert.equal((await members()).length, 1000);
  await s.commit([other("o0")], [await check()]);                              // the set as read holds
  for (const [place, id] of [["first", ids[0]], ["last", ids[999]]] as const) {
    const c = await check();
    await s.commit([put(thing("j", "big"))], []);                                      // a record joins the set
    await assert.rejects(s.commit([other(`o-join-${place}`)], [c]), Conflict, `a record joins, ${place}`);
    await s.commit([{ kind: "remove", table: T, key: "j" }], []);
    const c2 = await check();
    await s.commit([put(thing(id, "big", "shut"))], []);                        // a member rewritten in place
    await assert.rejects(s.commit([other(`o-rewrite-${place}`)], [c2]), Conflict, `a member rewritten, ${place}`);
    const c3 = await check();
    await s.commit([{ kind: "remove", table: T, key: id }], []);                // a member leaves
    await assert.rejects(s.commit([other(`o-leave-${place}`)], [c3]), Conflict, `a member leaves, ${place}`);
    await s.commit([put(thing(id, "big"))], []);                                // and returns, as a new version
    const c4 = await check();
    await s.commit([{ kind: "remove", table: T, key: id }, put(thing("j2", "big"))], []);   // one leaves while another joins: as many rows
    await assert.rejects(s.commit([other(`o-swap-${place}`)], [c4]), Conflict, `a member leaves and another joins, ${place}`);
    await s.commit([{ kind: "remove", table: T, key: "j2" }, put(thing(id, "big"))], []);
  }
  await s.commit([other("o1")], [await check()]);                              // restored, the set holds again
});

test("Read 4: a commit of more writes than the bound is refused before it is sent, and the next commit lands (XTDB)", { skip: kind !== "xtdb" }, async () => {
  const s = fresh(); await s.declare(T);
  const errors: string[] = []; const err = console.error; console.error = (...a: unknown[]) => { errors.push(a.join(" ")); };
  try {
    await assert.rejects(s.commit(Array.from({ length: MAX_WRITES + 1 }, (_, i) => put(thing("w" + i))), []), StorageFailure);
  } finally { console.error = err; }
  assert.equal(errors.length, 1);
  assert.match(errors[0], new RegExp(`${MAX_WRITES + 1} writes`));
  assert.deepEqual(await s.readSet(await s.snapshot(), T, []), []);                           // nothing was written
  await s.commit([put(thing("next"))], []);                                                   // the database stands
  assert.equal((await s.readSet(await s.snapshot(), T, [])).length, 1);
  await s.commit(Array.from({ length: MAX_WRITES }, (_, i) => put(thing("v" + i))), []);      // the bound itself is taken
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

// What the runner's proof trusts of the store (app/proof/runner_form.v, `honest` and `same_none`; assets/design/bond-proof/runner.md,
// the store's part): each stated here as a test of the store, so a store that keeps it passes and one that does not fails.
test("Database 8: a read that reports no record at a snapshot means the snapshot holds none, as a key read and as a set read (honest)", async () => {
  const s = fresh(); await s.declare(T);
  const p1 = (await s.commit([put(thing("a"))], [])).position;
  const p2 = (await s.commit([put(thing("b")), put(thing("a", "l1", "shut"))], [])).position;
  await s.commit([{ kind: "remove", table: T, key: "a" }, put(thing("c"))], []);
  for (const [p, held] of [[p1, ["a"]], [p2, ["a", "b"]]] as const) {
    const snap = await s.snapshotAt(p);
    const set = keys(await s.readSet(snap, T, []));
    assert.deepEqual(set, held);
    for (const k of ["a", "b", "c", "never"])   // the key read and the set read agree: none reported is none held, one found is held
      assert.equal((await s.readKey(snap, T, k)) !== null, held.includes(k), `${k} at commit ${p}`);
  }
  const now = await s.snapshot();
  assert.equal(await s.readKey(now, T, "a"), null);       // a removed record reads as none at the snapshot after its removal
  assert.deepEqual(keys(await s.readSet(now, T, [])), ["b", "c"]);
});

test("Database 2: an absent check refuses the commit once any record stands under the key, however blank its fields, and holds after the record is taken out (same_none)", async () => {
  const s = fresh(); await s.declare(T);
  const blank = { id: "z", list: "", note: { tag: "none" }, state: { tag: "open" } };
  await s.commit([put(blank)], []);
  await assert.rejects(s.commit([put(thing("y"))], [{ kind: "absent", table: T, key: "z" }]), Conflict);
  assert.equal(await s.readKey(await s.snapshot(), T, "y"), null);                         // a refused commit writes none of its writes
  const read = (await s.readKey(await s.snapshot(), T, "z"))!;                                // the record read, then another record standing under the key
  await s.commit([put(thing("z", "l9"))], []);
  await assert.rejects(s.commit([put(thing("y"))], [{ kind: "version", table: T, key: "z", version: read.version }]), Conflict);
  await s.commit([{ kind: "remove", table: T, key: "z" }], []);
  await s.commit([put(thing("y"))], [{ kind: "absent", table: T, key: "z" }]);              // none now: the check holds
  assert.ok(await s.readKey(await s.snapshot(), T, "y"));
});

test("Database 1: a commit applies the writes it is given and nothing else, and a commit refused changes nothing, a version included", async () => {
  const s = fresh(); await s.declare(T);
  await s.commit([put(thing("a")), put(thing("b"))], []);
  const before = await s.readSet(await s.snapshot(), T, []);
  const histories = async () => Promise.all(["a", "b", "c", "d"].map((k) => s.history(T, k)));
  const h0 = await histories();
  await s.commit([put(thing("c"))], []);
  const after = await s.readSet(await s.snapshot(), T, []);
  assert.deepEqual(after.filter((f) => f.record.id !== "c"), before);                      // every other record kept its record and its version
  assert.deepEqual((await histories()).slice(0, 2), h0.slice(0, 2));                          // and its whole history
  assert.deepEqual((await histories())[3], []);                                              // no record the commit did not name
  const h1 = await histories(), p1 = await s.positions();
  await assert.rejects(s.commit([put(thing("d")), put(thing("a", "l1", "shut"))], [{ kind: "absent", table: T, key: "a" }]), Conflict);
  assert.deepEqual(await histories(), h1);                                                   // a refused commit wrote nothing, to a record it named or to any
  assert.deepEqual(await s.positions(), p1);                                                 // and took no position
  assert.deepEqual(keys(await s.readSet(await s.snapshot(), T, [])), ["a", "b", "c"]);
});

test("Database 6: taking a record out takes out no record that names it in a field, and no second record answers to its key (no cascade, no second name)", async () => {
  const s = fresh(); await s.declare(T);
  // `list` names a record by its key: here the records a, A and "a " stand as three, and two others name `a`
  await s.commit([put(thing("a", "l1")), put(thing("A", "l1")), put(thing("a ", "l1")), put(thing("k1", "a")), put(thing("k2", "a"))], []);
  const snap = await s.snapshot();
  for (const k of ["a", "A", "a "]) assert.equal((await s.readKey(snap, T, k))!.record.id, k);   // each key reads its own record
  await s.commit([{ kind: "remove", table: T, key: "a" }], []);
  const now = await s.snapshot();
  assert.equal(await s.readKey(now, T, "a"), null);
  assert.deepEqual(keys(await s.readSet(now, T, [])), ["A", "a ", "k1", "k2"]);                 // the others that named it, and the keys beside it, stand
  assert.deepEqual(keys(await s.readSet(now, T, [{ field: "list", value: "a" }])), ["k1", "k2"]);
  assert.equal((await s.history(T, "k1")).length, 1);                                           // none was written by the removal
  await s.commit([put(thing("y"))], [{ kind: "absent", table: T, key: "a" }]);                  // "a" is absent while "A" and "a " stand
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

// The printed runner (app/gen/shared_todo_runner.ts), asked what app/proof/runner_form.v proves of it over its Rocq print: the
// printed TypeScript answers as the printed Rocq does, which the proof trusts (assets/design/bond-proof/runner.md). A synthetic
// step stands where the app's printed steps stand, and the world answers each call as the test says; the loop is app.ts's.
const ask = (action: string, more: Record<string, unknown> = {}) => ({ atom: "A", action, args: [action], answersRefusal: false, seam: undefined, ...more });
const none = (v: any) => (Array.isArray(v) ? v.length === 0 : v?.tag === "none");
type World = (q: any, n: number) => { tag: "ok"; value: unknown } | { tag: "refused"; value: string };
/** The driver of app.ts's driveByRunner, with the world a function: the calls made, the entries the step was shown, and the end. */
function loop(rounds: ((d: any[]) => any)[], world: World, owed: (q: any, v: unknown) => any[] = () => []) {
  const shown: any[][] = [], made: any[] = [], told: string[] = [];
  const step = (d: any[]) => { shown.push(d); return rounds[d.length](d); };
  let st: any = printed.start(step);
  for (let n = 0; st.over.tag === "none"; n++) {
    // a state with nothing to ask (a call for each of nothing) is moved on by advance, whatever reply it is handed
    const q = st.todo[0]?.ask; if (q) made.push(q);
    const r = q ? world(q, n) : { tag: "ok" as const, value: null };
    if (r.tag === "refused") told.push(r.value);
    st = printed.advance(step, owed, none, "notKnown", (c: string) => ({ refused: c }), st, r.tag === "refused" ? { tag: "refused", value: r.value } : r);
  }
  return { st, made, shown, end: st.over.value };
}
const make = (...qs: any[]) => ({ tag: "make", value: qs }), answer = (value: unknown) => ({ tag: "answer", value });
const onEnd = (q: any) => ({ tag: { tag: "onEnd" }, ask: q }), followUp = (q: any) => ({ tag: { tag: "followUp" }, ask: q }), check = (q: any) => ({ tag: { tag: "check" }, ask: q });

test("the printed runner (advance_inv): every call it makes is one the step asked for, on exactly the entries before it, and an entry holds the world's answers in order", () => {
  const a = ask("a"), b = ask("b"), c = ask("c");
  const r = loop([() => make(a, b), (d) => make(c), (d) => answer(d.map((e: any) => e.own))], (q) => ({ tag: "ok", value: `ans-${q.action}` }));
  assert.deepEqual(r.made.map((q) => q.action), ["a", "b", "c"]);
  assert.deepEqual(r.shown.map((d) => d.length), [0, 1, 2]);                                         // each ask on the entries before it, and no more
  assert.deepEqual(r.shown[1], [{ own: ["ans-a", "ans-b"], kept: [] }]);
  assert.deepEqual(r.end, { tag: "answered", value: [["ans-a", "ans-b"], ["ans-c"]] });
});

test("the printed runner (over_is_over): once the action is over, advance moves no more", () => {
  const r = loop([() => answer("done")], () => ({ tag: "ok", value: 1 }));
  assert.equal(r.end.tag, "answered");
  const again = printed.advance(() => answer("other"), () => [], none, "notKnown", (c: string) => c, r.st, { tag: "ok", value: 9 });
  assert.equal(again, r.st);
});

test("the printed runner (refusal_ends): a refusal of a call nobody reads as an answer ends the action with that refusal, and nothing is asked after", () => {
  const a = ask("a"), b = ask("b");
  const r = loop([() => make(a, b), () => answer("never")], (q) => q.action === "a" ? { tag: "refused", value: "7" } : { tag: "ok", value: 1 });
  assert.deepEqual(r.made.map((q) => q.action), ["a"]);                                                // b is never asked
  assert.equal(r.end.tag, "stopped"); assert.equal(r.end.value.code, "7");                           // the code the loop told, not another
  assert.deepEqual(r.shown.map((d) => d.length), [0]);                                                 // and the step is not asked again
});

test("the printed runner: a refusal of a call the step reads as an answer ends nothing, and the step sees it", () => {
  const a = ask("a", { answersRefusal: true }), b = ask("b");
  const r = loop([() => make(a, b), (d) => answer(d[0].own)], (q) => q.action === "a" ? { tag: "refused", value: "7" } : { tag: "ok", value: "fine" });
  assert.deepEqual(r.made.map((q) => q.action), ["a", "b"]);
  assert.deepEqual(r.end, { tag: "answered", value: [{ refused: "7" }, "fine"] });
});

test("the printed runner: a check that finds none ends the action with not-known and goes no further; one that finds a record goes on", () => {
  const a = ask("a"), chk = ask("exists");
  const owed = (q: any) => q.action === "a" ? [check(chk)] : [];
  const found = loop([() => make(a), (d) => answer(d)], (q) => ({ tag: "ok", value: q.action === "exists" ? { tag: "given", value: 1 } : "x" }), owed);
  assert.equal(found.end.tag, "answered");
  assert.deepEqual(found.made.map((q) => q.action), ["a", "exists"]);
  const missing = loop([() => make(a), () => answer("never")], (q) => ({ tag: "ok", value: q.action === "exists" ? { tag: "none" } : "x" }), owed);
  assert.equal(missing.end.tag, "stopped"); assert.equal(missing.end.value.code, "notKnown");
  assert.equal(missing.shown.length, 1);
});

test("the printed runner (all_owed_once): an action that answers has made every call its calls' answers owed, a follow-up's answer is kept apart from the step's own, and an on end call's is neither", () => {
  const a = ask("a"), onend = ask("child-end"), follow = ask("follow"), nested = ask("nested");
  const owed = (q: any) => q.action === "a" ? [onEnd(onend), followUp(follow)] : q.action === "child-end" ? [onEnd(nested)] : [];
  const r = loop([() => make(a), (d) => answer(d[0])], (q) => ({ tag: "ok", value: `ans-${q.action}` }), owed);
  assert.deepEqual(r.made.map((q) => q.action), ["a", "child-end", "nested", "follow"]);              // each owed call, an owed call's own after it
  assert.deepEqual(r.end, { tag: "answered", value: { own: ["ans-a"], kept: ["ans-follow"] } });       // the answer of an on end call is in neither
});

test("the printed runner: a call for each of nothing asks nothing and goes on to the next asking", () => {
  const a = ask("a");
  const r = loop([() => make(), () => make(a), (d) => answer(d.length)], () => ({ tag: "ok", value: 1 }));
  assert.deepEqual(r.made.map((q) => q.action), ["a"]);
  assert.equal(r.end.value, 2);
});

// The check of a key (Bonds Key 22), made through the app (the adapter of owed calls hands the runner `check` calls): a call whose key names no record is refused.
// Report: this test does not fail where app.ts's adapter drops the `check` calls (rounds/side/store-trust/mutate-app.txt): another refusal of the accept answers first.
test("Bonds Key 22: accept by a session whose actor no one minted is refused not-known and the invitation stays open; the same accept by a person who stands commits", async () => {
  const s = fresh(); for (const t of TABLES as Table[]) await s.declare(t);
  let n = 0;
  const deps = { clock: () => "2026-12-01T12:00:00Z", id: () => `k${++n}` };
  const sent: any[] = [];
  const ok = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };
  ok(await act(s, deps, "request sign up", null, { email: "ann@example.com" }, (m) => sent.push(m)));
  const link = sent.pop();
  const ann = ok(await act(s, deps, "finish sign up", null, { "actor id": link.actorId, "link token": link.token, email: "ann@example.com", password: "Ann pass phrase long", "user name": "Ann" })).value.sessionTokenDigest;
  const list = ok(await act(s, deps, "make list", ann, { name: "home" }));
  ok(await act(s, deps, "invite", ann, { "list id": list, email: "bea@example.com" }, (m) => sent.push(m)));
  const token = sent.pop().token;
  // a session for an actor no one minted (as app.test.ts makes one), whose accept the follow-up's check of the actor (Read Actor) must refuse
  const ghost: any = await runApp_(s, deps, async (call) => call(ATOMS.Session, "issue", ["ghost", "cred-ghost", "shared todo", null]), []);
  const refused: any = await act(s, deps, "accept", ghost.value.answer.value.sessionTokenDigest, { "invitation token": token });
  assert.equal(refused.tag, "left"); assert.equal(refused.value.tag, "notKnown");
  // the refused accept wrote nothing: the same invitation is still open to a person who stands
  await runApp_(s, { ...deps, id: () => "bea" }, async (call) => call(ATOMS["Actor Identity"], "mintActorId", []), []);
  const bea: any = await runApp_(s, deps, async (call) => call(ATOMS.Session, "issue", ["bea", "cred-bea", "shared todo", null]), []);
  ok(await act(s, deps, "accept", bea.value.answer.value.sessionTokenDigest, { "invitation token": token }));
});
