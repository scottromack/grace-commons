// ai-built: the tests of Credential's migration to the id it presents (migrate-credentials.sdd), run on the store
// GRACE_STORE names (memory by default): a fixture of credentials as the build before this one wrote them (no presented
// id, a verifier on every one), carried by app/migrate-credentials.ts and read back through the rebuilt Credential.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { ATOMS, TABLES } from "./app.js";
import { derivePassword, registerPasswordSeam } from "./host.js";
import { lackingPresentedId, migrateCredentials, oldTable } from "./migrate-credentials.js";
import { run, runApp } from "../store/runner.js";
import { type Rec, type Store } from "../store/store.js";
import { end, fresh } from "../store/fixtures.js";
import { rt } from "../runtime/runtime.js";

const dir = mkdtempSync(join(tmpdir(), "migrate-credentials-"));
after(async () => { rmSync(dir, { recursive: true, force: true }); await end(); });
const table = ATOMS.Credential.table;
let n = 0;
const copyPath = () => join(dir, `copy-${++n}.json`);
const deps = { clock: () => "2026-12-30T12:00:00Z", id: () => `id${++n}` };
const NONE = { tag: "none" };
const given = (value: unknown) => ({ tag: "given", value });

// the old form, as the build before this one wrote it: a verifier on every credential, none of them a presented id
const old = (id: string, principal: string, type: string, status: string, verifier: string): Rec => ({
  credentialId: id, principalRef: principal, credentialType: type, verifier, status: { tag: status },
  registeredAt: "2026-11-01T09:00:00Z", expiresAt: NONE, rotatedAt: NONE, successorCredentialId: NONE,
  revokedAt: status === "revoked" ? given("2026-12-01T09:00:00Z") : NONE, revokedByRef: status === "revoked" ? given("ana") : NONE,
  revocationReason: status === "revoked" ? given("disconnected") : NONE, effectiveStatus: NONE,
});
const FIXTURE = [
  old("c1", "ana", "password", "active", derivePassword("a password of fifteen+")),
  old("c2", "agent_a", "agent key", "active", "9f".repeat(32)),
  old("c3", "ana", "google", "active", "a1".repeat(32)),            // effective-active: revoked
  old("c4", "bo", "github", "revoked", "b2".repeat(32)),            // not effective-active: kept, carries the principal
  old("c5", "bo", "reset link", "rotated", "c3".repeat(32)),        // a type no build serves now
];

async function oldStore(): Promise<Store> {
  const s = fresh();
  for (const t of TABLES) await s.declare(t);
  await s.commit(FIXTURE.map((record) => ({ kind: "put" as const, table: oldTable(table), record })), []);
  // a session opened on the effective-active provider credential
  const issued: any = await run(s, ATOMS.Session, deps, "issue", ["ana", "c3", "shared todo", null]);
  assert.equal(issued.tag, "right", JSON.stringify(issued));
  return s;
}
const all = async (s: Store) => (await s.reading((snap) => s.readSet(snap, table, []))).map((f) => f.record as any);
const sessions = async (s: Store) => (await s.reading((snap) => s.readSet(snap, ATOMS.Session.table, []))).map((f) => f.record as any);

test("a dry run reads, writes the copy, reports, and writes nothing to the store", async () => {
  const s = await oldStore();
  const before = await s.positions();
  const copy = copyPath();
  const r = await migrateCredentials(s, table, { copy, dryRun: true, deps });
  assert.deepEqual([r.read, r.carried, r.revoked, r.already], [5, 4, 1, 0]);
  assert.deepEqual(await s.positions(), before);
  const c = JSON.parse(readFileSync(copy, "utf8"));
  assert.deepEqual(c.credentials.map((e: any) => e.entry.credentialId).sort(), ["c1", "c2", "c3", "c4", "c5"]);
  assert.equal((await lackingPresentedId(s, table)).length, 5);
});

test("no --copy is refused, ahead of every read", async () => {
  const s = await oldStore();
  await assert.rejects(migrateCredentials(s, table, { deps }), /no --copy file/);
});

test("the migration copies first, then carries every credential in one commit; a provider's effective-active one is revoked and its session ends", async () => {
  const s = await oldStore();
  const copy2 = copyPath();
  const positions = (await s.positions()).length;
  const done = await migrateCredentials(s, table, { copy: copy2, deps });
  assert.deepEqual([done.carried, done.revoked, done.already], [4, 1, 0]);
  assert.equal(JSON.parse(readFileSync(copy2, "utf8")).credentials.length, 5);
  assert.equal((await s.positions()).length, positions + 1, "one commit");
  const by = Object.fromEntries((await all(s)).map((c) => [c.credentialId, c]));
  for (const id of ["c1", "c2", "c4", "c5"]) assert.equal(by[id].presentedId, by[id].principalRef, id);
  // the password and the agent key keep their verifiers, the others' statuses stand as they were
  assert.equal(by.c1.verifier.value, FIXTURE[0].verifier.valueOf());
  assert.deepEqual(by.c4.status, { tag: "revoked" });
  assert.deepEqual(by.c5.status, { tag: "rotated" });
  // the effective-active provider credential: revoked by `shared todo`, the reason `replaced`
  assert.deepEqual(by.c3.status, { tag: "revoked" });
  assert.deepEqual(by.c3.revokedByRef, given("shared todo"));
  assert.deepEqual(by.c3.revocationReason, given("replaced"));
  // and the session opened on it ended with it (Session's Revoke Sessions For Credential, the on end call)
  assert.deepEqual((await sessions(s)).map((x) => x.status), [{ tag: "revoked" }]);
  assert.equal((await lackingPresentedId(s, table)).length, 0);
});

test("a second run finds every credential carried and writes nothing", async () => {
  const s = await oldStore();
  await migrateCredentials(s, table, { copy: copyPath(), deps });
  const positions = await s.positions();
  const again = await migrateCredentials(s, table, { copy: copyPath(), deps });
  assert.deepEqual([again.carried, again.revoked, again.already], [0, 0, 5]);
  assert.deepEqual(await s.positions(), positions);
});

test("a write that comes between the reads and the commit answers Conflict and nothing is written", async () => {
  const s = await oldStore();
  const before = await s.positions();
  await assert.rejects(migrateCredentials(s, table, { copy: copyPath(), deps, beforeCommit: async () => {
    await s.commit([{ kind: "put", table: oldTable(table), record: { ...FIXTURE[1], verifier: "changed" } }], []);
  } }));
  assert.equal((await s.positions()).length, before.length + 1, "only the interfering write");
  assert.equal((await lackingPresentedId(s, table)).length, 5);
});

test("a password the build before wrote signs in on this build after the migration, and not before", async () => {
  const s = fresh();
  for (const t of TABLES) await s.declare(t);
  const { act } = await import("./app.js");
  // a person with a password: the atoms' own actions, then the credential rewritten in the old form
  const person: any = await runApp(s, deps as any, async (call: any) => {
    const actor = await call(ATOMS["Actor Identity"], "mintActorId", []);
    await call(ATOMS.Profile, "create", [actor, "ana@example.com", ""]);
    await call(ATOMS.Credential, "register", [actor, "password", actor, "correct horse battery", "", rt.noExpiry],
               { seam: registerPasswordSeam("correct horse battery") });
    return actor;
  }, []);
  assert.equal(person.tag, "right", JSON.stringify(person));
  const [c] = await all(s);
  await s.commit([{ kind: "put", table: oldTable(table), record: { ...c, verifier: c.verifier.value } }], []);
  assert.equal((await lackingPresentedId(s, table)).length, 1);
  const signIn = async (): Promise<any> => act(s, deps as any, "sign in", null, { email: "ana@example.com", password: "correct horse battery" });
  const before = await signIn();
  assert.equal(before.tag, "left", "not found by the id it presents, before");
  await migrateCredentials(s, table, { copy: copyPath(), deps });
  const afterwards = await signIn();
  assert.equal(afterwards.tag, "right", JSON.stringify(afterwards));
  assert.equal(afterwards.value.answer.tag, "issued");
});

test("a person who has only ever signed in with a provider comes back to the same account after the migration", async () => {
  const s = fresh();
  for (const t of TABLES) await s.declare(t);
  const { act } = await import("./app.js");
  for (const [provider, email] of [["google", "dee@example.com"], ["github", "gil@example.com"]] as const) {
    const call = (over: Record<string, unknown> = {}): Promise<any> => act(s, deps as any, "sign in with a provider", null,
      { provider, email, "provider id": `${provider}-1`, "provider name": "", ...over });
    // signed up by the provider, then the credential rewritten in the old form: a digest for a verifier, no presented id
    const first = await call();
    assert.equal(first.tag, "right", JSON.stringify(first));
    const c = (await all(s)).find((x) => x.credentialType === provider);
    await s.commit([{ kind: "put", table: oldTable(table), record: { ...c, presentedId: undefined, credentialName: undefined, verifier: "a1".repeat(32) } }], []);
    assert.equal((await lackingPresentedId(s, table)).length, 1);
    const done = await migrateCredentials(s, table, { copy: copyPath(), deps });
    assert.deepEqual([done.carried, done.revoked], [0, 1]);
    // the provider's checked email finds the person: the same principal, one connected account under the provider's id
    const back = await call();
    assert.equal(back.tag, "right", JSON.stringify(back));
    const mine = (await all(s)).filter((x) => x.credentialType === provider);
    assert.deepEqual(mine.map((x) => [x.principalRef, x.status.tag]).sort((a, b) => a[1].localeCompare(b[1])),
                     [[c.principalRef, "active"], [c.principalRef, "revoked"]]);
    assert.equal(mine.find((x) => x.status.tag === "active").presentedId, `${provider}-1`);
    assert.equal((await sessions(s)).filter((x) => x.principalRef === c.principalRef && x.status.tag === "active").length, 1);
  }
});
