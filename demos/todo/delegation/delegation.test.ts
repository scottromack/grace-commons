// ai-built (delegation.sdd): Delegation's Grant, Add Token, Validate Token and Revoke Delegations For Client against
// the page's own rules, case tables and example (library/atoms/delegation.idd: Operation 1 to 38, 48, Invariant 1.2,
// 2.1, 4.1 to 4.5), each function alone, then through the runner on the store GRACE_STORE names (memory by default,
// XTDB under test:xtdb), with Capability beside it as Shared Todo's host calls the two (App permission 87, 89, 10).
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { addToken, grant, revokeDelegationsForClient, validateToken } from "./delegation.service.js";
import * as service from "./delegation.service.js";
import { table, tables, plans } from "./delegation.store.js";
import * as capService from "../capability/capability.service.js";
import * as capStore from "../capability/capability.store.js";
import { rt as runtime } from "../runtime/runtime.js";
import { runApp, type Atom, type Deps } from "../store/runner.js";
import { end, fresh } from "../store/fixtures.js";

const rt = { ...runtime, scopeSet: ["read", "read-write"] };   // the page's example deployment
const d = (id: string, person = "a1", cred = "cred_c31", status = "granted", over: Record<string, unknown> = {}) =>
  ({ delegationId: id, personReference: person, credentialId: cred, scope: "read-write", grantInstant: "2026-12-21T10:00:00Z",
     status: { tag: status }, revocationInstant: status === "revoked" ? { tag: "given", value: "2026-12-21T18:00:00Z" } : { tag: "none" }, ...over });
const tok = (cap: string, dlg: string) => ({ capabilityId: cap, delegationId: dlg });
const reads = (ds: any[] = [], ts: any[] = [], now = "2026-12-21T10:00:00Z") =>
  ({ now, allocatedDelegationId: "dlg_01", delegations: ds, tokens: ts });
const tag = (x: any) => (x.tag === "left" ? `left:${x.value.tag}` : "right");

test("Grant records one delegation in granted, the host's delegation id, stamped now (Operation 5 to 12; the example)", () => {
  const x: any = grant(rt, reads(), "a1", "cred_c31", "read-write");
  assert.deepEqual(x.value.answer, { tag: "granted", value: { delegationId: "dlg_01" } });
  assert.deepEqual(x.value.writes, [{ tag: "record", value: d("dlg_01") }]);
});

test("Grant refuses a blank reference, a scope outside the scope set, and a malformed or over-cap input (Operation 1 to 4; the examples)", () => {
  for (const args of [["", "cred_c31", "read-write"], ["a1", " ", "read"], ["a1", "cred_c31", "delete-everything"],
                      ["a1", "cred_c31", ""], ["a1", "cred_c31", "Read"], [7, "cred_c31", "read"], ["a1", null, "read"],
                      ["a".repeat(1025), "cred_c31", "read"], ["a1", "c".repeat(1025), "read"], ["a1", "cred", "x\udc00"]])
    assert.equal(tag((grant as any)(rt, reads(), ...args)), "left:invalidRequest", JSON.stringify(args));
});

test("Grant takes the scope set from the deployment, the single scope `all` where it declares none (Term scope set; App permission 92)", () => {
  assert.equal(tag(grant(runtime, reads(), "a1", "cred_c31", "all")), "right");
  assert.equal(tag(grant(runtime, reads(), "a1", "cred_c31", "read")), "left:invalidRequest");
});

test("Add Token records one token, and writes nothing where the same delegation's token carries it (Operation 29 to 31)", () => {
  const x: any = addToken(rt, reads([d("dlg_01")]), "dlg_01", "cap_07");
  assert.equal(x.value.answer, "added");
  assert.deepEqual(x.value.writes, [{ tag: "token", value: tok("cap_07", "dlg_01") }]);
  const again: any = addToken(rt, reads([d("dlg_01")], [tok("cap_07", "dlg_01")]), "dlg_01", "cap_07");
  assert.equal(again.value.answer, "added");
  assert.deepEqual(again.value.writes, []);
});

test("Add Token refuses in its refuses line's order (Operation 24 to 28; Invariant 1.2; the revoked-delegation example)", () => {
  const ds = [d("dlg_01"), d("dlg_02", "b2"), d("dlg_03", "a1", "cred_c31", "revoked")];
  const ts = [tok("cap_07", "dlg_02")];
  assert.equal(tag(addToken(rt, reads(ds, ts), "dlg_01", "")), "left:invalidRequest");
  assert.equal(tag(addToken(rt, reads(ds, ts), "dlg_01", 9 as any)), "left:invalidRequest");
  assert.equal(tag(addToken(rt, reads(ds, ts), "dlg_01", "c".repeat(1025))), "left:invalidRequest");
  assert.equal(tag(addToken(rt, reads(ds, ts), "dlg_01", "cap_07")), "left:invalidRequest");      // another delegation's
  assert.equal(tag(addToken(rt, reads(ds, ts), "nope", "cap_07")), "left:invalidRequest");        // invalid-request first
  assert.equal(tag(addToken(rt, reads(ds, ts), "dlg_99", "cap_08")), "left:notKnown");
  assert.equal(tag(addToken(rt, reads(ds, ts), "", "cap_08")), "left:notKnown");
  assert.equal(tag(addToken(rt, reads(ds, ts), 5 as any, "cap_08")), "left:notKnown");
  assert.equal(tag(addToken(rt, reads(ds, ts), "dlg_03", "cap_09")), "left:alreadyTerminal");
});

test("Validate Token answers valid with the delegation, revoked once it is revoked, not-known otherwise; writes nothing (Operation 32 to 38; the example)", () => {
  const ts = [tok("cap_07", "dlg_01"), tok("cap_08", "dlg_03")];
  const ds = [d("dlg_01"), d("dlg_03", "a1", "cred_c31", "revoked")];
  const ok: any = validateToken(rt, reads(ds, ts), "cap_07");
  assert.deepEqual(ok.value.answer, { tag: "valid", value: { delegationId: "dlg_01", personReference: "a1", credentialId: "cred_c31", scope: "read-write" } });
  assert.deepEqual(ok.value.writes, []);
  assert.deepEqual((validateToken(rt, reads(ds, ts), "cap_08") as any).value.answer, { tag: "invalid", value: { tag: "revoked" } });
  for (const c of ["cap_99", "", 3, "c".repeat(1025)])
    assert.deepEqual((validateToken(rt, reads(ds, ts), c as any) as any).value.answer, { tag: "invalid", value: { tag: "notKnown" } }, String(c));
});

test("Revoke Delegations For Client stands every granted delegation of the credential revoked, stamped now, and nothing else (Operation 19 to 23, 48)", () => {
  const now = "2026-12-21T18:00:00Z";
  const ds = [d("dlg_01"), d("dlg_02", "b2"), d("dlg_03", "a1", "cred_c31", "revoked", { revocationInstant: { tag: "given", value: "2026-12-21T11:00:00Z" } }),
              d("dlg_04", "a1", "cred_other")];
  const x: any = revokeDelegationsForClient(rt, reads(ds, [], now), "cred_c31");
  assert.equal(x.value.answer, "ok");
  assert.deepEqual(x.value.writes, [{ tag: "record", value: d("dlg_01", "a1", "cred_c31", "revoked") },
                                    { tag: "record", value: d("dlg_02", "b2", "cred_c31", "revoked") }]);
  assert.deepEqual((revokeDelegationsForClient(rt, reads(ds, [], now), "cred_none") as any).value.writes, []);
  assert.deepEqual((revokeDelegationsForClient(rt, reads(ds, [], now), "") as any).value, { answer: "ok", writes: [] });
  assert.equal(tag(revokeDelegationsForClient(rt, reads(ds), 4 as any)), "left:invalidRequest");
  assert.equal(tag(revokeDelegationsForClient(rt, reads(ds), "c".repeat(1025))), "left:invalidRequest");
});

// ---- through the runner, on the store GRACE_STORE names, with Capability as the host calls the two ----------------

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
