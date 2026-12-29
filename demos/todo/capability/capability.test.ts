// ai-built (capability.sdd): Capability's Allocate, Redeem and Read against the page's own rules, case tables and
// examples (library/atoms/capability.idd at 4fd622c1: Operation 1 to 33, 51 to 54, 68 to 81, Expiry 2 to 7, Invariant
// 1.1, 10.1, 12.2, 13.1 to 13.4, String 1 to 4 and 7, Check 4.4; Execution Contract Read 5, Read 6, Refusal 1), each
// function alone, then through the runner on the store GRACE_STORE names
// (memory by default, XTDB under test:xtdb), the host supplying the token material and the digests at the seam.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { allocate, read, redeem, NO_EXPIRY } from "./capability.service.js";
import * as service from "./capability.service.js";
import { table, plans } from "./capability.store.js";
import { rt } from "../runtime/runtime.js";
import { runApp, type Atom, type Deps } from "../store/runner.js";
import { end, fresh } from "../store/fixtures.js";

const T0 = "2026-09-01T09:00:00Z";
const none = { tag: "none" };
const cap = (over: Record<string, unknown> = {}) => ({
  tokenDigest: "dg_7f3a", capabilityId: "cap_01", allocatorRef: "recovery_svc_r01", scope: "reset-password::acct_a9931",
  maxRedemptions: 1, remainingRedemptions: 1, allocatedAt: T0, expiresAt: { tag: "given", value: "2026-09-01T10:00:00Z" },
  status: { tag: "allocated" }, redeemedAt: none, revokedAt: none, revokedByRef: none, revocationReason: none, ...over });
const seam = { allocatedTokenDigest: "dg_7f3a", allocatedCapabilityId: "cap_01", allocatedCapabilityToken: "cap_tok_7f3a" };
const reads = (now: string, ...capabilities: any[]) => ({ now, ...seam, capabilities });
const tag = (x: any) => (x.tag === "left" ? `left:${x.value.tag}` : "right");
const answer = (x: any) => x.value.answer;

test("Allocate records one capability in allocated and answers the seam's token and capability id (Operation 1, 2, 14, 15, 17, 72, 73, 79; the reset-link example)", () => {
  const x: any = allocate(rt, reads(T0), "recovery_svc_r01", "reset-password::acct_a9931", 1, 3600);
  assert.deepEqual(answer(x), { tag: "allocated", value: { capabilityToken: "cap_tok_7f3a", capabilityId: "cap_01" } });
  assert.deepEqual(x.value.writes, [{ tag: "record", value: cap({ expiresAt: { tag: "given", value: "2026-09-01T10:00:00.000Z" } }) }]);
});

test("Allocate applies the single-use default and the default lifespan of 24 hours (Operation 6, 10; Term single-use default)", () => {
  const x: any = allocate(rt, reads(T0), "a1", "challenge-1");
  const c = x.value.writes[0].value;
  assert.equal(c.maxRedemptions, 1);
  assert.equal(c.remainingRedemptions, 1);
  assert.deepEqual(c.expiresAt, { tag: "given", value: "2026-09-02T09:00:00.000Z" });
  assert.deepEqual(allocate({ ...rt, defaultCapabilityLifespan: 600 }, reads(T0), "a1", "c").value.writes[0].value.expiresAt,
                   { tag: "given", value: "2026-09-01T09:10:00.000Z" });
});

test("Allocate with no expiry records no expiry instant (Operation 81; Term no expiry)", () => {
  const x: any = allocate(rt, reads(T0), "a1", "all", undefined, NO_EXPIRY);
  assert.equal(NO_EXPIRY, "no-expiry");
  assert.deepEqual(x.value.writes[0].value.expiresAt, none);
  assert.equal(tag(x), "right");
});

test("Allocate refuses a blank, over-long or malformed reference or scope, a bad count or a bad lifespan (Operation 4, 5, 8, 9, 13, 70; String 7; the zero-count example)", () => {
  const bad: unknown[][] = [
    ["", "s"], ["  ", "s"], ["a", ""], ["a".repeat(1025), "s"], ["a", "s".repeat(1025)], [7, "s"], ["a", null], ["x\udc00", "s"],
    ["share_svc_s02", "read::document::doc_d448", 0, 3600], ["a", "s", -1], ["a", "s", 1.5], ["a", "s", "2"],
    ["a", "s", 1, 0], ["a", "s", 1, -60], ["a", "s", 1, 1.5], ["a", "s", 1, "3600"], ["a", "s", 1, "never"]];
  for (const args of bad)
    assert.equal(tag((allocate as any)(rt, reads(T0), ...args)), "left:invalidRequest", JSON.stringify(args));
  assert.equal(tag(allocate(rt, reads(T0), "a".repeat(1024), "s", 5, 604800)), "right");
});

test("Redeem of a single-use capability: redeemed once, exhausted the second time (Operation 24, 29, 32, 33, 69, 71; the reset-link example)", () => {
  const now = "2026-09-01T09:12:00Z";
  const first: any = redeem(rt, { ...reads(now, cap()), tokenDigest: "dg_7f3a" }, "cap_tok_7f3a");
  assert.deepEqual(answer(first), { tag: "redeemed", value: { scope: "reset-password::acct_a9931", allocatorRef: "recovery_svc_r01" } });
  const spent = cap({ remainingRedemptions: 0, status: { tag: "redeemed" }, redeemedAt: { tag: "given", value: now } });
  assert.deepEqual(first.value.writes, [{ tag: "record", value: spent }]);
  const second: any = redeem(rt, { ...reads(now, spent), tokenDigest: "dg_7f3a" }, "cap_tok_7f3a");
  assert.deepEqual(answer(second), { tag: "invalid", value: { tag: "exhausted" } });
  assert.deepEqual(second.value.writes, []);
});

test("Redeem of a multi-use capability lowers the counter by one and leaves it allocated (Operation 71; the pre-signed token example)", () => {
  const x: any = redeem(rt, { ...reads("2026-09-01T09:30:00Z", cap({ maxRedemptions: 5, remainingRedemptions: 3 })), tokenDigest: "dg_7f3a" }, "t");
  assert.deepEqual(x.value.writes, [{ tag: "record", value: cap({ maxRedemptions: 5, remainingRedemptions: 2 }) }]);
});

test("Redeem answers expired once now reaches the expiry instant, writing nothing (Operation 26, 27, 31; Expiry 2 to 4)", () => {
  for (const now of ["2026-09-01T10:00:00Z", "2026-09-03T00:00:00Z"]) {
    const x: any = redeem(rt, { ...reads(now, cap()), tokenDigest: "dg_7f3a" }, "cap_tok_7f3a");
    assert.deepEqual(answer(x), { tag: "invalid", value: { tag: "expired" } });
    assert.deepEqual(x.value.writes, []);
  }
  assert.equal(answer(redeem(rt, { ...reads("2026-09-01T09:59:59Z", cap()), tokenDigest: "dg_7f3a" }, "t")).tag, "redeemed");
});

test("Redeem of a capability with no expiry never lapses (Invariant 10.1; Term lapsed)", () => {
  const forever = cap({ expiresAt: none, maxRedemptions: 3, remainingRedemptions: 3 });
  const x: any = redeem(rt, { ...reads("2126-01-01T00:00:00Z", forever), tokenDigest: "dg_7f3a" }, "t");
  assert.equal(answer(x).tag, "redeemed");
});

test("Redeem answers revoked, and not-known for a digest naming nothing or a malformed or over-cap token (Operation 23, 25, 75)", () => {
  const rev = cap({ status: { tag: "revoked" }, revokedAt: { tag: "given", value: T0 } });
  assert.deepEqual(answer(redeem(rt, { ...reads(T0, rev), tokenDigest: "dg_7f3a" }, "t")), { tag: "invalid", value: { tag: "revoked" } });
  assert.deepEqual(answer(redeem(rt, { ...reads(T0, cap()), tokenDigest: "dg_other" }, "cap_tok_forged")), { tag: "invalid", value: { tag: "notKnown" } });
  assert.deepEqual(answer(redeem(rt, { ...reads(T0, cap()), tokenDigest: "dg_7f3a" }, 5 as any)), { tag: "invalid", value: { tag: "notKnown" } });
  assert.deepEqual(answer(redeem(rt, { ...reads(T0, cap()), tokenDigest: "dg_7f3a" }, "t".repeat(1025))), { tag: "invalid", value: { tag: "notKnown" } });
});

test("Read answers the matching capabilities with their effective status and id, and writes nothing (Execution Contract Read 5, Read 6; Operation 51, 52, 74; Term filter)", () => {
  const now = "2026-09-01T11:00:00Z";
  const a = cap();                                                                            // lapsed: reads expired
  const b = cap({ tokenDigest: "dg_b", capabilityId: "cap_02", allocatedAt: "2026-09-01T08:00:00Z", expiresAt: none }); // no expiry
  const c = cap({ tokenDigest: "dg_c", capabilityId: "cap_03", allocatorRef: "other", status: { tag: "redeemed" } });
  const r = (filter: unknown, digest?: string) => read(rt, { ...reads(now, a, b, c), tokenDigest: digest }, filter) as any;
  assert.deepEqual(r({}).value.answer.map((x: any) => [x.capabilityId, x.effectiveStatus]),
                   [["cap_02", "allocated"], ["cap_01", "expired"], ["cap_03", "redeemed"]]);
  assert.deepEqual(r({ allocatorRef: "recovery_svc_r01" }).value.answer.map((x: any) => x.capabilityId), ["cap_02", "cap_01"]);
  assert.deepEqual(r({ capabilityId: "cap_03" }).value.answer.map((x: any) => x.capabilityId), ["cap_03"]);
  assert.deepEqual(r({ capabilityToken: "tok_b" }, "dg_b").value.answer.map((x: any) => x.capabilityId), ["cap_02"]);
  assert.deepEqual(r({ capabilityToken: "tok_b", capabilityId: "cap_01" }, "dg_b").value.answer, []);
  assert.deepEqual(r({}).value.writes, []);
});

test("Read answers no capability for a blank or over-cap value, another field, or two values for one field (Operation 68, 77, 78)", () => {
  const r = (filter: unknown) => (read(rt, { ...reads(T0, cap()), tokenDigest: "dg_7f3a" }, filter) as any).value.answer;
  for (const f of [{ capabilityId: "" }, { allocatorRef: "x".repeat(1025) }, { scope: "reset-password::acct_a9931" },
                   { capabilityId: ["cap_01", "cap_02"] }, null, "cap_01"])
    assert.deepEqual(r(f), [], JSON.stringify(f));
});

test("Read answers the whole match, uncapped, in Read 5's order (Execution Contract Read 5, Read 6)", () => {
  const many = Array.from({ length: 1500 }, (_, i) =>
    cap({ tokenDigest: `dg_${i}`, capabilityId: `cap_${String(1500 - i).padStart(4, "0")}`, expiresAt: none,
          allocatedAt: i % 2 ? T0 : "2026-09-01T08:00:00Z" }));
  const out = (read(rt, reads(T0, ...many), { allocatorRef: "recovery_svc_r01" }) as any).value.answer;
  assert.equal(out.length, 1500);
  const key = (x: any) => `${Date.parse(x.allocatedAt)} ${x.capabilityId}`;
  assert.deepEqual(out.map(key), [...out.map(key)].sort());
  assert.equal(out[0].allocatedAt, "2026-09-01T08:00:00Z");
});

test("Strings are compared as given: nothing trimmed, normalized or case-folded (String 1 to 4)", () => {
  const x: any = allocate(rt, reads(T0), " recovery_svc_r01", "Caf\u00e9");
  assert.equal(x.value.writes[0].value.allocatorRef, " recovery_svc_r01");
  assert.equal(x.value.writes[0].value.scope, "Caf\u00e9");
  const r = (filter: unknown) => (read(rt, reads(T0, cap({ capabilityId: "Cap_\u00e9" })), filter) as any).value.answer.length;
  assert.equal(r({ capabilityId: "Cap_\u00e9" }), 1);
  for (const v of ["cap_\u00e9", "Cap_e\u0301", " Cap_\u00e9", "Cap_\u00e9 "]) assert.equal(r({ capabilityId: v }), 0, v);
});

test("Allocate answers invalid-request ahead of storage-failure, the refusal listed first (Execution Contract Refusal 1)", () => {
  assert.equal(tag(allocate(rt, reads(T0, cap()), "a1", "")), "left:invalidRequest");
  assert.equal(tag(allocate(rt, reads(T0, cap()), "a1", "s", 0)), "left:invalidRequest");
});

test("An instance whose default capability lifespan is no window length above the zero duration does not start (Operation 11, 80; Capability requirement 6)", () => {
  for (const d of [0, -60, 1.5, "3600", "PT1H", NO_EXPIRY]) {
    const bad = { ...rt, defaultCapabilityLifespan: d };
    assert.throws(() => allocate(bad, reads(T0), "a1", "s", 1, 600), /Operation 11, Operation 80/, JSON.stringify(d));
    assert.throws(() => redeem(bad, { ...reads(T0, cap()), tokenDigest: "dg_7f3a" }, "t"), /Operation 11/);
    assert.throws(() => read(bad, reads(T0, cap()), {}), /Operation 11/);
  }
  assert.equal(tag(allocate({ ...rt, defaultCapabilityLifespan: 1 }, reads(T0), "a1", "s")), "right");
});

test("Read never shows expired for a capability carrying no expiry instant (Check 4.4; Invariant 10.1)", () => {
  const x: any = read(rt, reads("2126-01-01T00:00:00Z", cap({ expiresAt: none })), {});
  assert.equal(x.value.answer[0].effectiveStatus, "allocated");
});

// ---- through the runner, on the store GRACE_STORE names ----------------------------------------------------------

after(end);
const Capability: Atom = { service: service as any, table, plans, rt, journal: "capabilities_journal" };
const digest = (t: string) => createHash("sha256").update(t).digest("base64url");
let clock = T0;
let ids = 0;
const deps = (): Deps => ({ clock: () => clock, id: () => `cap_${++ids}` });
const store = async () => { const s = fresh(); await s.declare(table); return s; };
/** The host's call: the token material drawn and its digest at the seam for Allocate, the digest of the presented
 *  token for Redeem and a Read's filter (Identity 4; Term token digest). */
const host = (s: any, action: string, args: unknown[], seamOf: Record<string, unknown>) =>
  runApp(s, deps(), async (call) => call(Capability, action, args, { seam: seamOf }), []);
const alloc = (s: any, token: string, ...args: unknown[]) =>
  host(s, "allocate", args, { allocatedCapabilityToken: token, allocatedTokenDigest: digest(token) });
const spend = (s: any, token: string) => host(s, "redeem", [token], { tokenDigest: digest(token) });
const look = (s: any, token: string) => host(s, "read", [{ capabilityToken: token }], { tokenDigest: digest(token) });
const raw = async (s: any, token: string) => (await s.readKey(await s.snapshot(), table, digest(token)))?.record;

test("stored: a code allocated for 600 seconds is redeemed once, refused the second time, and lapses after its life", async () => {
  const s = await store();
  clock = T0;
  const a: any = await alloc(s, "code_one_aaaaaaaaaaaaa", "a1", "challenge-x", undefined, 600);
  assert.equal(a.value.answer.tag, "allocated");
  assert.equal(a.value.answer.value.capabilityToken, "code_one_aaaaaaaaaaaaa");
  const kept = await raw(s, "code_one_aaaaaaaaaaaaa");
  assert.equal(kept.capabilityId, a.value.answer.value.capabilityId);
  assert.deepEqual(kept.expiresAt, { tag: "given", value: "2026-09-01T09:10:00.000Z" });
  assert.equal(kept.maxRedemptions, 1);
  clock = "2026-09-01T09:05:00Z";
  assert.deepEqual(((await spend(s, "code_one_aaaaaaaaaaaaa")) as any).value.answer,
                   { tag: "redeemed", value: { scope: "challenge-x", allocatorRef: "a1" } });
  assert.deepEqual(((await spend(s, "code_one_aaaaaaaaaaaaa")) as any).value.answer, { tag: "invalid", value: { tag: "exhausted" } });
  const spent = await raw(s, "code_one_aaaaaaaaaaaaa");
  assert.deepEqual([spent.status, spent.remainingRedemptions, spent.redeemedAt],
                   [{ tag: "redeemed" }, 0, { tag: "given", value: "2026-09-01T09:05:00Z" }]);
  // a second code, never exchanged, lapses 600 seconds after its allocation instant, and nothing is written
  clock = T0;
  await alloc(s, "code_two_bbbbbbbbbbbbb", "a1", "challenge-y", undefined, 600);
  clock = "2026-09-01T09:10:00Z";
  assert.deepEqual(((await spend(s, "code_two_bbbbbbbbbbbbb")) as any).value.answer, { tag: "invalid", value: { tag: "expired" } });
  assert.equal(((await look(s, "code_two_bbbbbbbbbbbbb")) as any).value.answer[0].effectiveStatus, "expired");
  assert.equal((await raw(s, "code_two_bbbbbbbbbbbbb")).remainingRedemptions, 1);
  assert.deepEqual(((await spend(s, "never_allocated_zzzzzz")) as any).value.answer, { tag: "invalid", value: { tag: "notKnown" } });
});

test("stored: an access token with no expiry keeps no expires_at and never lapses", async () => {
  const s = await store();
  clock = T0;
  const a: any = await alloc(s, "access_cccccccccccccccc", "a1", "all", undefined, NO_EXPIRY);
  const kept = await raw(s, "access_cccccccccccccccc");
  assert.deepEqual(kept.expiresAt, { tag: "none" });
  const row = await s.history(table, digest("access_cccccccccccccccc"));
  assert.equal(row.length, 1);
  clock = "2126-09-01T09:00:00Z";
  const r: any = await look(s, "access_cccccccccccccccc");
  assert.deepEqual(r.value.answer.map((x: any) => [x.capabilityId, x.effectiveStatus]), [[a.value.answer.value.capabilityId, "allocated"]]);
});

test("Allocate answers storage-failure for token material whose digest a retained capability carries (Invariant 12.2; Term token material)", () => {
  assert.equal(tag(allocate(rt, reads(T0, cap()), "a1", "s")), "left:storageFailure");
});

test("stored: an Allocate whose token digest a retained capability carries writes nothing (Invariant 12.2)", async () => {
  const s = await store();
  clock = T0;
  await alloc(s, "dup_eeeeeeeeeeeeeeeeeee", "a1", "first", undefined, 600);
  assert.deepEqual(await alloc(s, "dup_eeeeeeeeeeeeeeeeeee", "b2", "second", undefined, 600), { tag: "left", value: { tag: "storageFailure" } });
  assert.equal((await raw(s, "dup_eeeeeeeeeeeeeeeeeee")).scope, "first");
});

test("stored: a refused Allocate writes nothing", async () => {
  const s = await store();
  const x: any = await alloc(s, "refused_ddddddddddddddd", "a1", "s", 0, 600);
  assert.deepEqual(x, { tag: "left", value: { tag: "invalidRequest" } });
  assert.equal(await raw(s, "refused_ddddddddddddddd"), undefined);
});
