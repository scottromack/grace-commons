// ai-built: the tests of the migration of actors to the actor type they carry (migrate-actor-types.sdd), run on the store
// GRACE_STORE names (memory by default): a fixture of actors as the build before wrote them (the actor id alone) and of the
// grants on the scope is-agent that marked an agent, carried by app/migrate-actor-types.ts and read back through the rebuilt
// Actor Identity and Permissions.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { ATOMS, TABLES } from "./app.js";
import { lackingActorType, migrateActorTypes, oldTable } from "./migrate-actor-types.js";
import { run } from "../store/runner.js";
import { type Rec, type Store } from "../store/store.js";
import { end, fresh } from "../store/fixtures.js";

const dir = mkdtempSync(join(tmpdir(), "migrate-actor-types-"));
after(async () => { rmSync(dir, { recursive: true, force: true }); await end(); });
const table = ATOMS["Actor Identity"].tables!.actor;
const grants = ATOMS.Permissions.table;
let n = 0;
const copyPath = () => join(dir, `copy-${++n}.json`);
const deps = { clock: () => "2026-12-31T12:00:00Z", id: () => `id${++n}` };

// the old form: the actor id alone. ana, bo and cy are people; bot and bot2 are agents, bot's mark standing and bot2's ended
const FIXTURE: Rec[] = ["ana", "bo", "bot", "bot2", "cy"].map((actorId) => ({ actorId }));

async function oldStore(): Promise<Store> {
  const s = fresh();
  for (const t of TABLES) await s.declare(t);
  await s.commit(FIXTURE.map((record) => ({ kind: "put" as const, table: oldTable(table), record })), []);
  // as the page before wrote them: make agent's grant of the scope is-agent to the agent itself, and a list's member grant
  for (const [who, scope] of [["bot", "bot:is-agent"], ["ana", "bot:keeper"], ["bot2", "bot2:is-agent"], ["ana", "bot2:keeper"], ["bo", "list1:member"]]) {
    const g: any = await run(s, ATOMS.Permissions, deps, "grant", [who, scope]);
    assert.equal(g.tag, "right", JSON.stringify(g));
  }
  const all = await grantsOf(s);
  const ended = all.find((g) => g.actionScope === "bot2:is-agent")!;
  const r: any = await run(s, ATOMS.Permissions, deps, "revoke", [ended.grantId]);
  assert.equal(r.tag, "right", JSON.stringify(r));
  return s;
}
const actorsOf = async (s: Store) => (await s.reading((snap) => s.readSet(snap, table, []))).map((f) => f.record as any);
const grantsOf = async (s: Store) => (await s.reading((snap) => s.readSet(snap, grants, []))).map((f) => f.record as any);
const typeOf = (actors: any[], id: string) => actors.find((a) => a.actorId === id).actorType;

test("a dry run reads, writes the copy, reports, and writes nothing to the store", async () => {
  const s = await oldStore();
  const before = await s.positions();
  const copy = copyPath();
  const r = await migrateActorTypes(s, table, grants, { copy, dryRun: true, deps });
  assert.deepEqual([r.read, r.carried, r.ai, r.human, r.ended, r.already], [5, 5, 2, 3, 1, 0]);
  assert.deepEqual(await s.positions(), before);
  const c = JSON.parse(readFileSync(copy, "utf8"));
  assert.deepEqual(c.actors.map((e: any) => [e.entry.actorId, e.becomes]).sort(), [["ana", "human"], ["bo", "human"], ["bot", "ai"], ["bot2", "ai"], ["cy", "human"]]);
  assert.deepEqual(c.grants.map((e: any) => e.entry.actionScope), ["bot:is-agent"]);
  assert.equal((await lackingActorType(s, table)).length, 5);
});

test("no --copy is refused, ahead of every read", async () => {
  const s = await oldStore();
  await assert.rejects(migrateActorTypes(s, table, grants, { deps }), /no --copy file/);
});

test("the migration copies first, then carries every actor in one commit: ai where an is-agent grant stands, active or ended, human for every other; the active grants are ended by Revoke", async () => {
  const s = await oldStore();
  const copy2 = copyPath();
  const positions = (await s.positions()).length;
  const done = await migrateActorTypes(s, table, grants, { copy: copy2, deps });
  assert.deepEqual([done.carried, done.ai, done.human, done.ended, done.already], [5, 2, 3, 1, 0]);
  assert.equal((await s.positions()).length, positions + 1, "one commit");
  const actors = await actorsOf(s);
  assert.deepEqual(["ana", "bo", "bot", "bot2", "cy"].map((id) => typeOf(actors, id)), ["human", "human", "ai", "ai", "human"]);
  // the active is-agent grant is revoked (not deleted: Permissions deletes none), the others stand as they were
  const gs = await grantsOf(s);
  const status = (scope: string) => gs.filter((g) => g.actionScope === scope).map((g) => g.status.tag);
  assert.deepEqual(status("bot:is-agent"), ["revoked"]);
  assert.deepEqual(status("bot2:is-agent"), ["revoked"]);
  assert.deepEqual(status("bot:keeper"), ["active"]);
  assert.deepEqual(status("list1:member"), ["active"]);
  assert.equal((await lackingActorType(s, table)).length, 0);
  // read back through the rebuilt Actor Identity: Read Actor answers the type
  const read: any = await run(s, ATOMS["Actor Identity"], deps, "readActor", ["bot"]);
  assert.equal(read.value.answer.actorType, "ai");
});

test("a second run finds every actor carried and writes nothing", async () => {
  const s = await oldStore();
  await migrateActorTypes(s, table, grants, { copy: copyPath(), deps });
  const positions = await s.positions();
  const again = await migrateActorTypes(s, table, grants, { copy: copyPath(), deps });
  assert.deepEqual([again.carried, again.ended, again.already], [0, 0, 5]);
  assert.deepEqual(await s.positions(), positions);
});

test("a write that comes between the reads and the commit answers Conflict and nothing is written", async () => {
  const s = await oldStore();
  const before = await s.positions();
  await assert.rejects(migrateActorTypes(s, table, grants, { copy: copyPath(), deps, beforeCommit: async () => {
    await s.commit([{ kind: "put", table: oldTable(table), record: { actorId: "ana", seen: true } }], []);
  } }));
  assert.equal((await s.positions()).length, before.length + 1, "only the interfering write");
  assert.equal((await lackingActorType(s, table)).length, 5);
  assert.deepEqual((await grantsOf(s)).filter((g) => g.actionScope === "bot:is-agent").map((g) => g.status.tag), ["active"]);
});

test("an actor Mint Actor Id minted with a type is left as it is, and a store of such actors is not read as lacking", async () => {
  const s = fresh();
  for (const t of TABLES) await s.declare(t);
  const minted: any = await run(s, ATOMS["Actor Identity"], deps, "mintActorId", ["ai"]);
  assert.equal(minted.tag, "right", JSON.stringify(minted));
  assert.equal((await lackingActorType(s, table)).length, 0);
  const r = await migrateActorTypes(s, table, grants, { copy: copyPath(), deps });
  assert.deepEqual([r.read, r.carried, r.ended, r.already], [1, 0, 0, 1]);
});
