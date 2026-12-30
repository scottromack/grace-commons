// ai-built (delegation.sdd): what no table of runs shows, by hand. Delegation's Grant and Add Token run beside Capability,
// as Shared Todo's host calls the two (App permission 87, 89, 10): a code granted and exchanged for a token, the token
// ended with its client's credential, a code that lapses, a refused Grant or Add Token that writes nothing. The runs
// of the page's own table are printed in delegation.test.ts (tools/grace/gen_tests.py), each on this atom's records
// alone; a run that needs Capability's records beside Delegation's cannot be one of them until the app's own table holds it.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import * as service from "./delegation.service.js";
import { table, tables, plans } from "./delegation.store.js";
import * as capService from "../capability/capability.service.js";
import * as capStore from "../capability/capability.store.js";
import { rt as runtime } from "../runtime/runtime.js";
import { runApp, type Atom, type Deps } from "../store/runner.js";
import { end, fresh } from "../store/fixtures.js";

after(end);
const Delegation: Atom = { service: service as any, table, tables, plans, rt: runtime, journal: "delegations_journal" };
const Capability: Atom = { service: capService as any, table: capStore.table, plans: capStore.plans, rt: runtime, journal: "capabilities_journal" };
const digest = (t: string) => createHash("sha256").update(t).digest("base64url");
let clock = "2026-12-21T10:00:00Z";
let ids = 0;
const deps = (): Deps => ({ clock: () => clock, id: () => `id_${++ids}` });
const store = async () => {
  const s = fresh();
  for (const t of [table, ...Object.values(tables), capStore.table]) await s.declare(t);
  return s;
};
const all = async (s: any, t: any) => (await s.readSet(await s.snapshot(), t, [])).map((f: any) => f.record);

/** App permission 87: Grant, Allocate of the code (600 seconds, the code challenge as scope) and Add Token, in one
 *  transaction. */
const grantCode = (s: any, person: string, credentialId: string, code: string, challenge: string) =>
  runApp(s, deps(), async (call) => {
    const g = await call(Delegation, "grant", [person, credentialId, "all"]);
    const a = await call(Capability, "allocate", [person, challenge, undefined, 600],
                         { seam: { allocatedCapabilityToken: code, allocatedTokenDigest: digest(code) } });
    await call(Delegation, "addToken", [g.value.delegationId, a.value.capabilityId]);
    return { delegationId: g.value.delegationId, capabilityId: a.value.capabilityId };
  }, []);
/** App permission 89: Redeem of the code first; where it answers redeemed, the code's delegation (Capability's Read of
 *  the code, then Delegation's Validate Token of its capability id), Allocate of the access token with no expiry and
 *  Add Token, in one transaction; a code not redeemed answers its redemption failure and writes nothing. */
const exchange = (s: any, code: string, token: string) =>
  runApp(s, deps(), async (call, _args, refuse) => {
    const r = await call(Capability, "redeem", [code], { seam: { tokenDigest: digest(code) } });
    if (r.tag !== "redeemed") refuse(r.value.tag);
    const [c] = await call(Capability, "read", [{ capabilityToken: code }], { seam: { tokenDigest: digest(code) } });
    const v = await call(Delegation, "validateToken", [c.capabilityId]);
    if (v.tag !== "valid") refuse(v.value.tag);
    const a = await call(Capability, "allocate", [v.value.personReference, "all", undefined, "no-expiry"],
                         { seam: { allocatedCapabilityToken: token, allocatedTokenDigest: digest(token) } });
    await call(Delegation, "addToken", [v.value.delegationId, a.value.capabilityId]);
    return a.value.capabilityId;
  }, []);
/** Term access token: Capability's Read answers its effective status allocated and Delegation's Validate Token valid. */
const check = (s: any, token: string) =>
  runApp(s, deps(), async (call) => {
    const [c] = await call(Capability, "read", [{ capabilityToken: token }], { seam: { tokenDigest: digest(token) } });
    if (!c) return "not-known";
    const v = await call(Delegation, "validateToken", [c.capabilityId]);
    return c.effectiveStatus === "allocated" && v.tag === "valid" ? v.value.personReference : v.value?.tag ?? c.effectiveStatus;
  }, []);
const answer = (x: any) => (x.tag === "right" ? x.value.answer : `left:${x.value.tag}`);

test("stored: a code granted, exchanged once for a token with no expiry, refused the second time; the token ends with its client's credential", async () => {
  const s = await store();
  clock = "2026-12-21T10:00:00Z";
  const g = answer(await grantCode(s, "a1", "cred_c31", "code_aaaaaaaaaaaaaaaaaa", "challenge-1"));
  const [dl] = await all(s, table);
  assert.deepEqual([dl.delegationId, dl.personReference, dl.credentialId, dl.scope, dl.status, dl.revocationInstant],
                   [g.delegationId, "a1", "cred_c31", "all", { tag: "granted" }, { tag: "none" }]);
  assert.deepEqual(await all(s, tables.token), [{ capabilityId: g.capabilityId, delegationId: g.delegationId }]);

  clock = "2026-12-21T10:05:00Z";
  const accessId = answer(await exchange(s, "code_aaaaaaaaaaaaaaaaaa", "token_bbbbbbbbbbbbbbbbb"));
  assert.equal(typeof accessId, "string");
  assert.equal(answer(await exchange(s, "code_aaaaaaaaaaaaaaaaaa", "token_ccccccccccccccccc")), "left:exhausted");
  assert.equal((await all(s, capStore.table)).length, 2, "the refused exchange allocated nothing");
  const access = (await all(s, capStore.table)).find((c: any) => c.capabilityId === accessId);
  assert.deepEqual([access.scope, access.allocatorRef, access.expiresAt], ["all", "a1", { tag: "none" }]);

  clock = "2027-12-21T10:05:00Z";   // a year on: the access token never lapses
  assert.equal(answer(await check(s, "token_bbbbbbbbbbbbbbbbb")), "a1");

  // App permission 10: the client's credential ends; Revoke Delegations For Client ends the delegation, and every
  // token recorded under it, the code and the access token, answers revoked
  assert.equal(answer(await runApp(s, deps(), async (call) => call(Delegation, "revokeDelegationsForClient", ["cred_c31"]), [])), "ok");
  assert.equal(answer(await check(s, "token_bbbbbbbbbbbbbbbbb")), "revoked");
  const [ended] = await all(s, table);
  assert.deepEqual([ended.status, ended.revocationInstant], [{ tag: "revoked" }, { tag: "given", value: "2027-12-21T10:05:00Z" }]);
  assert.equal(answer(await runApp(s, deps(), async (call) => call(Delegation, "addToken", [g.delegationId, "cap_new"]), [])),
               "left:alreadyTerminal");
});

test("stored: a code not exchanged within its 600 seconds lapses, and the exchange writes nothing", async () => {
  const s = await store();
  clock = "2026-12-21T10:00:00Z";
  await grantCode(s, "a1", "cred_c31", "code_dddddddddddddddddd", "challenge-2");
  clock = "2026-12-21T10:10:00Z";
  assert.equal(answer(await exchange(s, "code_dddddddddddddddddd", "token_eeeeeeeeeeeeeeeee")), "left:expired");
  assert.equal((await all(s, capStore.table)).length, 1);
  assert.equal((await all(s, tables.token)).length, 1);
});

test("stored: a refused Grant or Add Token writes nothing", async () => {
  const s = await store();
  assert.equal(answer(await runApp(s, deps(), async (call) => call(Delegation, "grant", ["a1", "cred_c31", "read"]), [])), "left:invalidRequest");
  assert.equal(answer(await runApp(s, deps(), async (call) => call(Delegation, "addToken", ["dlg_none", "cap_1"]), [])), "left:notKnown");
  assert.deepEqual([await all(s, table), await all(s, tables.token)], [[], []]);
});
