// ai-built: the generated runs' one set of tables (unit `tests: the app's runs on XTDB share one set of tables, emptied
// between tests`). `shared` (store/fixtures.ts) declares the app's tables once for the process on XTDB and erases every row of
// every table before each later call, so no run sees another's rows. Here: a run that leaves a list and one that reads none,
// in both orders; every table empty after the erase; and a planted bug, one table left out of the erase, which the second
// check sees. On memory a call answers a new store, so the first two hold as they stand and the planted bug is XTDB's alone.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { act, TABLES } from "./app.js";
import { type Deps } from "../store/runner.js";
import { type Store } from "../store/store.js";
import { end, kind, shared, wipe } from "../store/fixtures.js";

after(end);
let ids = 0;
const deps = (): Deps => ({ clock: () => "2026-11-30T12:00:00.000Z", id: () => `world${++ids}` });
const ok = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };
/** ana signs up from the mailed link: where her row stood from an earlier run no link is mailed, and this throws */
const signUp = async (s: Store): Promise<string> => {
  const sent: any[] = [], email = "ana@example.org";
  ok(await act(s, deps(), "request sign up", null, { email }, (m) => sent.push(m)));
  assert.equal(sent.length, 1, "no link was mailed: an account of an earlier run still holds the email");
  const issued = ok(await act(s, deps(), "finish sign up", null,
    { "actor id": sent[0].actorId, "link token": sent[0].token, email, password: "ana pass phrase long", "user name": "ana" }));
  return issued.value.sessionTokenDigest;
};
/** a run that leaves a list */
const leaves = async () => { const s = await shared(TABLES); const a = await signUp(s); ok(await act(s, deps(), "make list", a, { name: "Groceries" })); return s; };
/** a run that reads none */
const reads = async () => { const s = await shared(TABLES); const a = await signUp(s); assert.deepEqual(ok(await act(s, deps(), "read my lists", a, {})), []); return s; };
const withRows = async (s: Store) => {
  const out: string[] = [];
  for (const t of TABLES) if ((await s.readSet(await s.snapshot(), t, [])).length) out.push(t.name);
  return out;
};

test("a run that leaves a list, then a run that reads none", async () => { await leaves(); await reads(); });
test("a run that reads none, then a run that leaves a list, then a run that reads none", async () => { await reads(); await leaves(); await reads(); });
test("every table holds no row after the erase", async () => {
  await leaves();
  const s = await shared(TABLES);
  assert.deepEqual(await withRows(s), []);
});
test("a bug planted: one table left out of the erase, and the table that still holds a row is seen", { skip: kind !== "xtdb" }, async () => {
  const s = await leaves();
  const held = await withRows(s);
  assert.ok(held.length > 0, "the run left no row");
  await wipe(s as any, [held[0]]);
  assert.deepEqual(await withRows(s), [held[0]], "the table left out of the erase was not seen holding its rows");
});
