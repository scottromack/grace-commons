// By hand: what no call through the runner can show, because the runner hands the service only the records its read
// plan names (library/atoms/capability.idd, its table of runs prints the rest into capability.test.ts). Each test calls
// the service on a read the plans never hand it, or sets two spellings side by side that a table cannot tell apart.
import { test } from "node:test";
import assert from "node:assert/strict";
import { allocate, read, redeem, revokeCapabilitiesForScope } from "./capability.service.js";
import { rt } from "../runtime/runtime.js";

const T0 = "2026-09-01T09:00:00Z";
const none = { tag: "none" };
const cap = (over: Record<string, unknown> = {}) => ({
  tokenDigest: "dg_7f3a", capabilityId: "cap_01", allocatorRef: "recovery_svc_r01", scope: "reset-password::acct_a9931",
  maxRedemptions: 1, remainingRedemptions: 1, allocatedAt: T0, expiresAt: { tag: "given", value: "2026-09-01T10:00:00Z" },
  status: { tag: "allocated" }, redeemedAt: none, revokedAt: none, revokedByRef: none, revocationReason: none, ...over });
const seam = { allocatedTokenDigest: "dg_7f3a", allocatedCapabilityId: "cap_01", allocatedCapabilityToken: "cap_tok_7f3a" };
const reads = (now: string, ...capabilities: any[]) => ({ now, ...seam, capabilities });

test("Redeem answers not-known where the digest names none of the capabilities it was handed (Operation 23)", () => {
  const x: any = redeem(rt, { ...reads(T0, cap()), tokenDigest: "dg_other" }, "cap_tok_forged");
  assert.deepEqual(x.value.answer, { tag: "invalid", value: { tag: "notKnown" } });
  assert.deepEqual(x.value.writes, []);
});

test("Read answers the whole match, uncapped, in Execution Contract Read 5's order (Execution Contract Read 5, Read 6)", () => {
  const many = Array.from({ length: 1500 }, (_, i) =>
    cap({ tokenDigest: `dg_${i}`, capabilityId: `cap_${String(1500 - i).padStart(4, "0")}`, expiresAt: none,
          allocatedAt: i % 2 ? T0 : "2026-09-01T08:00:00Z" }));
  const out = (read(rt, reads(T0, ...many), { allocatorRef: "recovery_svc_r01" }) as any).value.answer;
  assert.equal(out.length, 1500);
  const key = (x: any) => `${Date.parse(x.allocatedAt)} ${x.capabilityId}`;
  assert.deepEqual(out.map(key), [...out.map(key)].sort());
  assert.equal(out[0].allocatedAt, "2026-09-01T08:00:00Z");
});

test("Strings are compared as given: two spellings of one letter stay two (String 3)", () => {
  const x: any = allocate(rt, reads(T0), "recovery_svc_r01", "Cafe\u0301");
  assert.equal(x.value.writes[0].value.scope, "Cafe\u0301");
  const r = (filter: unknown) => (read(rt, reads(T0, cap({ capabilityId: "Cap_\u00e9" })), filter) as any).value.answer.length;
  assert.equal(r({ capabilityId: "Cap_\u00e9" }), 1);
  assert.equal(r({ capabilityId: "Cap_e\u0301" }), 0);
});

test("Revoke Capabilities For Scope writes only the capabilities of the allocator reference and the scope still allocated, among every one it was handed (Operation 82, Operation 86)", () => {
  const mine = cap({ tokenDigest: "dg_1", capabilityId: "cap_01" });
  const other = [cap({ tokenDigest: "dg_2", capabilityId: "cap_02", scope: "reset-password::acct_a9932" }),
                 cap({ tokenDigest: "dg_3", capabilityId: "cap_03", allocatorRef: "recovery_svc_r02" }),
                 cap({ tokenDigest: "dg_4", capabilityId: "cap_04", status: { tag: "redeemed" }, remainingRedemptions: 0 })];
  const x: any = revokeCapabilitiesForScope(rt, reads(T0, mine, ...other), "recovery_svc_r01", "reset-password::acct_a9931", "recovery_svc_r01", "replaced");
  assert.deepEqual(x.value.answer, { tag: "ok" });
  assert.deepEqual(x.value.writes.map((w: any) => w.value.capabilityId), ["cap_01"]);
});
