// ai-built: replays the statements of this folder against a running XTDB and checks what each answers (xtdb.sdd,
// step 1 of the unit). Runs only where GRACE_STORE is xtdb; the statements are read from the .sql files, each with
// its table and tokens filled in, so the files stay the record of what was proved.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { VALID, connect } from "../xtdb.js";

const on = process.env.GRACE_STORE === "xtdb";
const sql = on ? connect({ port: Number(process.env.XTDB_PORT ?? 5439) }) : null;
after(async () => { if (sql) await sql.end(); });
const table = `proof_${process.pid}`;
const stmts = (file: string, fill: Record<string, string> = {}) =>
  readFileSync(new URL(file, import.meta.url), "utf8").split("\n").filter((l) => !l.startsWith("--")).join("\n")
    .split(/;\s*\n/).map((s) => s.trim().replace(/;$/, "")).filter(Boolean)
    .map((s) => Object.entries({ "<table>": table, ...fill }).reduce((x, [k, v]) => x.replaceAll(k, v), s));
const T = (c: any, v: string | null) => (v === null ? null : c.typed(v, 25));
async function tx(file: string, params: (string | null)[][], fill: Record<string, string> = {}) {
  const c = await sql!.reserve();
  try {
    const out: any[] = [];
    for (const [i, s] of stmts(file, fill).entries()) out.push(await c.unsafe(s, (params[i] ?? []).map((p) => T(c, p)) as any[]));
    return out;
  } catch (e) {
    await c.unsafe("ROLLBACK").catch(() => {});
    throw e;
  } finally {
    c.release();
  }
}
const version = async (id: string) =>
  (await sql!.unsafe(`SELECT CAST(_system_from AS VARCHAR) AS v FROM ${table} ${VALID} WHERE _id = '${id}'`))[0]?.v as string;

test("08: a table declared by a placeholder written and erased in one commit shows it in no version", { skip: !on }, async () => {
  await tx("08-declare-a-table.sql", []);
  assert.deepEqual([...await sql!.unsafe(`SELECT _id FROM ${table} FOR ALL SYSTEM_TIME FOR ALL VALID_TIME`)], []);
});

test("06: a commit of a check and writes answers its position and await token", { skip: !on }, async () => {
  const out = await tx("06-commit-writes-with-checks.sql", [[], ["a"], ["a", "l1", "open"], ["none"], [], []]);
  const [sub] = out[5];
  assert.equal(sub.committed, true);
  assert.ok(Number(sub.tx_id) > 0 && sub.await_token);
  await tx("06-commit-writes-with-checks.sql", [[], ["b"], ["b", "l1", "open"], ["none"], [], []]);
});

test("01, 02: a call's reads in one READ ONLY transaction answer the record as it stood at the first read", { skip: !on }, async () => {
  // the await token of the latest commit, read on another connection than the one the reads run on
  const [{ await_token }] = await sql!.unsafe("SHOW LATEST_SUBMITTED_TX");
  const c = await sql!.reserve();
  try {
    for (const [i, s] of stmts("01-name-a-snapshot.sql", { "<await token>": await_token }).entries())
      await c.unsafe(s, (i === 2 ? [T(c, "a")] : []) as any[]);
    // another connection commits a change between the call's first read and its next
    await sql!.begin((t) => t.unsafe(`INSERT INTO ${table} RECORDS {_id: 'a', list: 'l1', state: 'shut', note: NULL}`));
    const [rows] = await Promise.all(stmts("02-read-at-the-snapshot.sql").map((s, i) => c.unsafe(s, (i === 0 ? [T(c, "a")] : []) as any[])));
    assert.equal(rows[0].state, "open");
    assert.match(rows[0]._version, /\.\d{6}Z/); // microseconds, kept as text
  } finally {
    await c.unsafe("ROLLBACK").catch(() => {});
    c.release();
  }
});

test("09: a read at the end of valid time answers a write whose valid time runs ahead, and no record a later commit took out", { skip: !on }, async () => {
  // each statement its own commit, as the store's commits are; the first three on one id, the last three on another
  const out: any[] = [];
  for (const [i, s] of stmts("09-read-at-the-end-of-valid-time.sql").entries())
    out.push([...await sql!.unsafe(s, [T(sql!, i < 3 ? "p09a" : "p09b")] as any[])]);
  assert.deepEqual(out[1], []);                              // at the valid time now: not yet valid, read as absent
  assert.deepEqual(out[2].map((r: any) => r._id), ["p09a"]); // at the end of valid time: what the commit wrote
  assert.deepEqual(out[5], []);                              // taken out by a later commit: absent at the end too
});

test("11: the commits are listed whole at the end of valid time, by a clock that stands behind every one of them", { skip: !on }, async () => {
  const [now, end] = await tx("11-list-the-commits-at-the-end-of-valid-time.sql", [[], []]);
  assert.deepEqual([...now], []);       // at the valid time now: no commit has happened yet
  assert.ok(end.length > 0);            // at the end of valid time: every commit
});

test("03: a version check holds on the version read and fails once another commit wrote the record", { skip: !on }, async () => {
  const v = await version("a");
  await tx("03-check-still-the-version.sql", [["a", v]], {});
  await sql!.begin((t) => t.unsafe(`INSERT INTO ${table} RECORDS {_id: 'a', list: 'l1', state: 'open', note: NULL}`));
  await assert.rejects(tx("03-check-still-the-version.sql", [["a", v]]), (e: any) => e.code === "P0004" && e.message === "check:0");
});

test("04: an absent check fails once the record stands", { skip: !on }, async () => {
  await tx("04-check-still-absent.sql", [["zz"]]);
  await assert.rejects(tx("04-check-still-absent.sql", [["a"]]), (e: any) => e.code === "P0004");
});

test("05: a set check holds on the set read and fails once a record joins", { skip: !on }, async () => {
  const p = async () => ["l1", "a", await version("a"), "b", await version("b")];
  await tx("05-check-still-the-set.sql", [await p()]);
  await sql!.begin((t) => t.unsafe(`INSERT INTO ${table} RECORDS {_id: 'c', list: 'l1', state: 'open', note: NULL}`));
  await assert.rejects(tx("05-check-still-the-set.sql", [await p()]), (e: any) => e.code === "P0004");
});

test("07: a failed check and a statement failing midway leave nothing visible, each kept as not committed", { skip: !on }, async () => {
  const c = await sql!.reserve();
  try {
    await c.unsafe("BEGIN READ WRITE");
    await c.unsafe(`INSERT INTO ${table} RECORDS {_id: 'm1', list: 'l9'}`);
    await c.unsafe(`INSERT INTO ${table} RECORDS {_id: 'm2', list: 'l9'}`);
    await c.unsafe(`UPDATE ${table} SET list = CAST(1/0 AS VARCHAR) WHERE _id = 'm1'`);
    await assert.rejects(c.unsafe("COMMIT"), (e: any) => e.code === "08P01");
  } catch (e: any) {
    assert.equal(e.code, "08P01");
  } finally {
    await c.unsafe("ROLLBACK").catch(() => {});
    c.release();
  }
  assert.deepEqual([...await sql!.unsafe(`SELECT _id FROM ${table} ${VALID} WHERE list = 'l9'`)], []);
  const [last] = await tx("07-what-a-failed-check-answers.sql", [[]]);
  assert.equal(last[0].committed, false);
});

test("10: a key of several fields, kept as its key text in _id, is read, taken out and set-read as one field's is", { skip: !on }, async () => {
  const k1 = JSON.stringify(["p10", "a"]), k2 = JSON.stringify(["p10", "b"]);
  const out = await tx("10-key-of-several-fields.sql", [[k1], [k2], [k1], [k1], []]);
  assert.deepEqual(out[2].map((r: any) => r._id), [k1]);
  assert.deepEqual(out[4].map((r: any) => r._id), [k2]);
});
