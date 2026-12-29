// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/permissions.idd by tools/grace/gen_tests.py: two tests for each guard,
// one where it fires and one where it does not, each named by the rule it tests, then one test for
// each world of each case-table row (tools/grace/gen_cases.py), named by the row's line, then a property test
// for each Check over seeded call sequences (tools/grace/gen_checks.py).
// no test of its own, line 122: any call, its read of the grant records fails answers `state-unavailable`; its clauses are the guards' (Execution Contract Read 1, Execution Contract Read 3)
// not the service's: line 160: database refuses the write answers [Storage Failure], the runtime's arm (Execution Contract Read 4)
// not the service's: line 197: database refuses the write answers [Storage Failure], the runtime's arm (Execution Contract Read 4, Operation 15)
import { test } from "node:test";
import assert from "node:assert/strict";
import { grant, permitted, read, readGrant, revoke } from "./permissions_service.js";
import { rt } from "./permissions-test-runtime.js";

const outcome = (r: any) => r.tag === "left" ? `left:${r.value.tag}` : "right";
const changed = (a: any, b: any) => Object.keys(a).filter((f) => JSON.stringify(a[f]) !== JSON.stringify(b[f])).sort();

test("Execution Contract Input 3 fires (1 of 2): [Grant] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await grant(rt, inj, "x\udc00", "a action scope")), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (2 of 2): [Grant] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await grant(rt, inj, "a subject ref", "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Grant] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await grant(rt, inj, "a subject ref", "a action scope")), "right");
});

test("Operation 4 fires: [Grant] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await grant(rt, inj, "  ", "a action scope")), "left:invalidRequest");
});

test("Operation 4 does not fire: [Grant] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await grant(rt, inj, "a subject ref", "a action scope")), "right");
});

test("Operation 5 fires: [Grant] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await grant(rt, inj, "a subject ref", "  ")), "left:invalidRequest");
});

test("Operation 5 does not fire: [Grant] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await grant(rt, inj, "a subject ref", "a action scope")), "right");
});

test("String 6 fires (1 of 2): [Grant] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await grant(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a action scope")), "left:invalidRequest");
});

test("String 6 fires (2 of 2): [Grant] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await grant(rt, inj, "a subject ref", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "left:invalidRequest");
});

test("String 6 does not fire: [Grant] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await grant(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "right");
});

test("Operation 9 fires: [Revoke] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await revoke(rt, inj, "g9")), "left:notKnown");
});

test("Operation 9 does not fire: [Revoke] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await revoke(rt, inj, "g1")), "right");
});

test("String 8 fires (1 of 2): [Revoke] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await revoke(rt, inj, "x\udc00")), "left:notKnown");
});

test("String 8 fires (2 of 2): [Revoke] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await revoke(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "left:notKnown");
});

test("String 8 does not fire: [Revoke] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await revoke(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "left:notKnown");
});

test("Operation 10 fires: [Revoke] answers notActive", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "revoked" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await revoke(rt, inj, "g1")), "left:notActive");
});

test("Operation 10 does not fire: [Revoke] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  assert.equal(outcome(await revoke(rt, inj, "g1")), "right");
});

test("case row 155: [Grant] refs present and within the string cap, no active grant matches the pair, database accepts answers grant id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await grant(rt, inj, "a subject ref", "a action scope");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, inj.allocatedGrantId);
  assert.ok(!inj.grants.some((t: any) => t.grantId === r.value.answer));
  assert.equal(recs.length, 1);
  assert.deepEqual(recs[0].status, { tag: "active" });
  assert.equal(recs[0].grantId, inj.allocatedGrantId);
});

test("case row 156.1: [Grant] empty or whitespace-only ref, or over the cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await grant(rt, inj, "", "a action scope");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 156.2: [Grant] empty or whitespace-only ref, or over the cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await grant(rt, inj, "  ", "a action scope");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 156.3: [Grant] empty or whitespace-only ref, or over the cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await grant(rt, inj, "a subject ref", "");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 156.4: [Grant] empty or whitespace-only ref, or over the cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await grant(rt, inj, "a subject ref", "  ");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 156.5: [Grant] empty or whitespace-only ref, or over the cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await grant(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a action scope");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 156.6: [Grant] empty or whitespace-only ref, or over the cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await grant(rt, inj, "a subject ref", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 157.1: [Grant] a subject reference or an action scope that is not a string answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await grant(rt, inj, (7 as any), "a action scope");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 157.2: [Grant] a subject reference or an action scope that is not a string answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await grant(rt, inj, "a subject ref", (7 as any));
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 158: [Grant] refs present and within the string cap, an active grant already matches the pair answers the grant id of that grant", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await grant(rt, inj, "a subject reference g1", "a action scope g1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "g1");
  assert.deepEqual(ws, []);
});

test("case row 159: [Grant] refs present and within the string cap, the call's read found no active grant matching the pair, a concurrent call's grant is in force when its write is decided answers the grant id of that grant", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await grant(rt, inj, "a subject reference g1", "a action scope g1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "g1");
  assert.deepEqual(ws, []);
});

test("case row 194: [Revoke] id names an active grant answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" };
  const r: any = await revoke(rt, inj, "g1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(me.status, { tag: "active" });
  assert.deepEqual(recs.find((x: any) => x.grantId === "g1").status, { tag: "revoked" });
  assert.deepEqual(recs.find((x: any) => x.grantId === "g1").revokedAt, { tag: "given", value: inj.now });
  assert.deepEqual(recs.find((x: any) => x.grantId === "g1").grantId, me.grantId);
  assert.deepEqual(recs.find((x: any) => x.grantId === "g1").subjectRef, me.subjectRef);
  assert.deepEqual(recs.find((x: any) => x.grantId === "g1").actionScope, me.actionScope);
  assert.deepEqual(recs.find((x: any) => x.grantId === "g1").grantedAt, me.grantedAt);
});

test("case row 195: [Revoke] id names a revoked grant answers [Not Active]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "revoked" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "revoked" }, grantId: "g1" };
  const r: any = await revoke(rt, inj, "g1");
  assert.equal(outcome(r), "left:notActive");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 196.1: [Revoke] id names nothing, an id over the string cap or not a string included answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await revoke(rt, inj, "g9");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 196.2: [Revoke] id names nothing, an id over the string cap or not a string included answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await revoke(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 196.3: [Revoke] id names nothing, an id over the string cap or not a string included answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await revoke(rt, inj, (7 as any));
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 240: [Permitted] an active grant matches the pair answers [Permitted Answer]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await permitted(rt, inj, "a subject reference g1", "a action scope g1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "permitted");
  assert.deepEqual(ws, []);
});

test("case row 241.1: [Permitted] nothing matches the pair as the seam leaves it, an argument over the string cap as the seam leaves it, that case included answers [Denied]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await permitted(rt, inj, "a subject ref", "a action scope");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "denied");
  assert.deepEqual(ws, []);
});

test("case row 241.2: [Permitted] nothing matches the pair as the seam leaves it, an argument over the string cap as the seam leaves it, that case included answers [Denied]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await permitted(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a action scope");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "denied");
  assert.deepEqual(ws, []);
});

test("case row 241.3: [Permitted] nothing matches the pair as the seam leaves it, an argument over the string cap as the seam leaves it, that case included answers [Denied]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await permitted(rt, inj, "a subject ref", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "denied");
  assert.deepEqual(ws, []);
});

test("case row 242.1: [Permitted] an empty or malformed argument, a string carrying only white space included answers [Denied]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await permitted(rt, inj, "", "a action scope");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "denied");
  assert.deepEqual(ws, []);
});

test("case row 242.2: [Permitted] an empty or malformed argument, a string carrying only white space included answers [Denied]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await permitted(rt, inj, "  ", "a action scope");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "denied");
  assert.deepEqual(ws, []);
});

test("case row 242.3: [Permitted] an empty or malformed argument, a string carrying only white space included answers [Denied]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await permitted(rt, inj, "a subject ref", "");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "denied");
  assert.deepEqual(ws, []);
});

test("case row 242.4: [Permitted] an empty or malformed argument, a string carrying only white space included answers [Denied]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await permitted(rt, inj, "a subject ref", "  ");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "denied");
  assert.deepEqual(ws, []);
});

test("case row 242.5: [Permitted] an empty or malformed argument, a string carrying only white space included answers [Denied]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await permitted(rt, inj, "x\udc00", "a action scope");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "denied");
  assert.deepEqual(ws, []);
});

test("case row 242.6: [Permitted] an empty or malformed argument, a string carrying only white space included answers [Denied]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await permitted(rt, inj, "a subject ref", "x\udc00");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "denied");
  assert.deepEqual(ws, []);
});

test("case row 243.1: [Permitted] an argument over the string cap as the call carries it and within it as the seam leaves it answers [Permitted Answer] where an active grant matches the pair as the seam leaves it, otherwise [Denied]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr", actionScope: "ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await permitted(rt, inj, "rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr", "ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "permitted");
  assert.deepEqual(ws, []);
});

test("case row 243.2: [Permitted] an argument over the string cap as the call carries it and within it as the seam leaves it answers [Permitted Answer] where an active grant matches the pair as the seam leaves it, otherwise [Denied]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await permitted(rt, inj, "rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr", "ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "denied");
  assert.deepEqual(ws, []);
});

test("case row 283: [Read] a filter some grant matches answers the matching grants, each with its stored fields, in grant instant order", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await read(rt, inj, {"subjectRef": "a subject reference g1"});
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, [{ subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" }]);
  assert.deepEqual(ws, []);
});

test("case row 284.1: [Read] a filter no grant matches, a malformed one included answers an empty answer, never a refusal", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await read(rt, inj, {"subjectRef": "no such subject reference"});
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});

test("case row 284.2: [Read] a filter no grant matches, a malformed one included answers an empty answer, never a refusal", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await read(rt, inj, {"subjectRef": "  "});
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});

test("case row 313.1: [Read Grant] a grant carries the id, active or revoked answers that grant, with its stored fields", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" };
  const r: any = await readGrant(rt, inj, "g1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "grant", value: { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" } });
  assert.deepEqual(ws, []);
});

test("case row 313.2: [Read Grant] a grant carries the id, active or revoked answers that grant, with its stored fields", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "revoked" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "revoked" }, grantId: "g1" };
  const r: any = await readGrant(rt, inj, "g1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "grant", value: { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "revoked" }, grantId: "g1" } });
  assert.deepEqual(ws, []);
});

test("case row 314.1: [Read Grant] no grant carries the id, a blank or malformed one included answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await readGrant(rt, inj, "g9");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 314.2: [Read Grant] no grant carries the id, a blank or malformed one included answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await readGrant(rt, inj, "  ");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 314.3: [Read Grant] no grant carries the id, a blank or malformed one included answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedGrantId: "g4", grants: [
      { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" },
      { subjectRef: "a subject reference g2", actionScope: "a action scope g2", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g2" },
      { subjectRef: "a subject reference g3", actionScope: "a action scope g3", grantedAt: "2026-11-20T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g3" }] };
  const me: any = undefined;
  const r: any = await readGrant(rt, inj, "x\udc00");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});


// -- the property harness: seeded call sequences over an applied store (gen_checks.py) --
const present = (v: any) => v !== undefined && v !== null && !(typeof v === "object" && v.tag === "none");
const val = (v: any) => (v && typeof v === "object" && "tag" in v ? v.value : v);
const firstBad = (xs: any[], bad: (x: any) => boolean) => { const x = xs.find(bad); return x === undefined ? null : JSON.stringify(x).slice(0, 300); };
const mulberry32 = (a: number) => () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const SEAM: any = {};
const ROWS: any = {};
const bytesOf = (v: any) => (v && typeof v === "object" && "$bytes" in v ? Array(v.$bytes).fill(97) : v);
const ACTIONS: any = {"Grant": {"fn": "grant", "inputs": ["subject ref", "action scope"], "pools": {"subject ref": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "subject ref one", "subject ref two", "  subject ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "action scope": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "action scope one", "action scope two", "  action scope one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Revoke": {"fn": "revoke", "inputs": ["grant id"], "pools": {"grant id": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "t99", "x\udc00"], "kinds": ["key"]}}}, "Permitted": {"fn": "permitted", "inputs": ["subject ref", "action scope"], "pools": {"subject ref": {"vals": ["subject ref one", "subject ref two", "  subject ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "action scope": {"vals": ["action scope one", "action scope two", "  action scope one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Read": {"fn": "read", "inputs": ["filter"], "pools": {"filter": {"vals": ["filter one", "filter two", "  filter one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Read Grant": {"fn": "readGrant", "inputs": ["grant id"], "pools": {"grant id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}};
const FNS: any = { "grant": grant, "revoke": revoke, "permitted": permitted, "read": read, "readGrant": readGrant };
class History {
  store = new Map<string, any>(); versions = new Map<string, any[]>(); deleted = new Set<string>();
  edits: any[] = []; journal: any[] = []; creates = new Map<string, number>(); snaps: any[] = []; calls: any[] = []; order: any[] = []; writes = 0; rows = new Map<string, Map<string, any>>();
  records() { return [...this.store.values()]; }
  versionsByKey() { return [...this.versions.values()]; }
}
async function run(seed: number, steps: number, checks: ((h: History) => string | null)[]) {
  const bads: (string | null)[] = checks.map(() => null);
  const rnd = mulberry32(seed); const h = new History(); let next = 1;
  const pick = (xs: any[]) => xs[Math.floor(rnd() * xs.length)];
  const t0 = Date.parse("2026-11-20T09:00:00Z");
  for (let s = 0; s < steps; s++) {
    const name = pick(Object.keys(ACTIONS)); const a = ACTIONS[name];
    const args = a.inputs.map((i: string) => {
      const p = a.pools[i]; const keys = [...h.store.keys()];
      const fromStore = p.kinds.includes("text-of-store") ? h.records().map((t: any) => t.grantId) : [];
      const pool = [...p.vals, ...(p.kinds.includes("key") ? [...keys, ...keys, ...h.deleted] : []), ...fromStore, ...fromStore];
      return bytesOf(pick(pool));
    });
    const inj = { now: new Date(t0 + s * 60000).toISOString().replace(".000Z", "Z"), allocatedGrantId: `n${next}`,
      grants: h.records() };
    const r: any = await FNS[a.fn](rt, inj, ...args);
    h.calls.push({ name, args, seam: {  }, before: h.records(), writes: h.writes, out: r });
    if (r.tag !== "right") continue;
    if (name === "Grant") for (const w of r.value.writes) if (w.tag === "record") {
      const k = w.value.grantId; h.creates.set(k, (h.creates.get(k) ?? 0) + 1 + (h.versions.has(k) || h.deleted.has(k) ? 1 : 0)); }
    if (r.value.writes.some((w: any) => w.tag === "record" && w.value.grantId === inj.allocatedGrantId)) next++;
    if (name === null) {
      const before = h.store.get(args[0]);
      const w = r.value.writes.find((w: any) => w.tag === "record");
      h.edits.push({ before, after: w ? w.value : undefined, answer: r.value.answer, input: args[1] });
    }
    for (const w of r.value.writes) {
      if (w.tag === "record") { h.store.set(w.value.grantId, w.value);
        h.versions.set(w.value.grantId, [...(h.versions.get(w.value.grantId) ?? []), w.value]); h.order.push(w.value); h.writes++; }
      else if (w.tag === "takeOut") { h.store.delete(w.value); h.deleted.add(w.value); }
      else if (ROWS[w.tag]) { const m = h.rows.get(w.tag) ?? new Map<string, any>(); m.set(JSON.stringify(w.value[ROWS[w.tag]]), w.value); h.rows.set(w.tag, m); }
      else h.journal.push(w.value);
    }
    h.snaps.push({ now: inj.now, records: h.records() });
    for (const [i, check] of checks.entries()) {
      if (bads[i] !== null) continue;
      const bad = await check(h);
      if (bad) bads[i] = `seed ${seed} step ${s} ([${name}] ${JSON.stringify(args).slice(0, 120)}): ${bad}`;
    }
    if (bads.every((b) => b !== null)) break;
  }
  return bads;
}
// No check moves a call, so each sequence runs once and every check is read at every step of it; a check's answer
// is its first failure in seed order, as a run of its own would find. Sequences run eight at a time.
const CHECKS: ((h: History) => string | null)[] = [];
let answers: Promise<(string | null)[]> | null = null;
const property = async (i: number) => {
  answers ??= (async () => {
    const out: (string | null)[] = CHECKS.map(() => null);
    for (let seed = 1; seed <= 200; seed += 8) {
      const runs = await Promise.all(Array.from({ length: Math.min(8, 200 - seed + 1) }, (_, k) => run(seed + k, 40, CHECKS)));
      for (const bads of runs) bads.forEach((b, j) => { out[j] ??= b; });
    }
    return out;
  })();
  return (await answers)[i];
};

CHECKS.push((h) => firstBad(h.records(), (t) => !(present(t.grantId) && present(t.subjectRef) && present(t.actionScope) && present(t.grantedAt) && present(t.status))));
test("Check 1.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.1: An auditor MUST read EVERY grant's grant id, subject reference, action scope, grant instant and status from the database (State 2; Execution Contract Database 8).
  assert.equal(await property(0), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => t.status.tag === "revoked" && !(present(t.revokedAt))));
test("Check 1.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.2: An auditor MUST read revocation instant on EVERY revoked grant (State 3; Execution Contract Database 8).
  assert.equal(await property(1), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => ["grantId", "subjectRef", "actionScope", "grantedAt"].some((f) => new Set(vs.map((v) => JSON.stringify(v[f]))).size > 1)));
test("Check 1.3 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.3: An auditor MUST find EVERY grant's grant id, subject reference, action scope and grant instant unchanged across EVERY committed version of the grant (Invariant 1.1, Invariant 4.2; Execution Contract Generation acceptance 1).
  assert.equal(await property(2), null);
});

CHECKS.push((h) => firstBad([...h.creates.entries()], ([, n]) => n > 1));
test("Check 1.4 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.4: An auditor MUST find no two grants sharing a grant id (Invariant 5.1; Execution Contract Database 8).
  assert.equal(await property(3), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => present(t.revokedAt) && present(t.grantedAt) && rt.instantKey(val(t.revokedAt)) < rt.instantKey(val(t.grantedAt))));
test("Check 1.5 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.5: An auditor MUST find no grant whose revocation instant PRECEDES the grant's grant instant (Invariant 9.1; Execution Contract Database 8).
  assert.equal(await property(4), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => t.status.tag === "active" && present(t.revokedAt)));
test("Check 1.6 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.6: An auditor MUST find no active grant carrying revocation instant (State 11; Execution Contract Database 8).
  assert.equal(await property(5), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => vs[vs.length - 1].status.tag === "revoked" && new Set(vs.filter((v) => present(v.revokedAt)).map((v) => JSON.stringify(v.revokedAt))).size > 1));
test("Check 1.7 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.7: An auditor MUST find EVERY revoked grant's revocation instant unchanged across EVERY committed version of the grant that carries revocation instant (Invariant 1.3; Execution Contract Generation acceptance 1).
  assert.equal(await property(6), null);
});

CHECKS.push((h) => firstBad(h.snaps.map((s, i) => [s, i] as const), ([s, i]) => { const at = rt.instantKey(s.now); const live = ((at: string, t: any) => rt.instantKey(val(t.grantedAt)) <= at && !(present(t.revokedAt) && rt.instantKey(val(t.revokedAt)) < at)); if (s.records.some((t: any) => t.status.tag === "active" && !live(at, t))) return true; if (s.records.some((t: any) => t.status.tag !== "active" && live(at, t) && rt.instantKey(val(t.revokedAt)) !== at)) return true; const was = s.records.filter((t: any) => live(at, t)).map((t: any) => t.grantId).sort(); return h.snaps.slice(i + 1).some((s2: any) => JSON.stringify(s2.records.filter((t: any) => s.records.some((u: any) => u.grantId === t.grantId) && live(at, t)).map((t: any) => t.grantId).sort()) !== JSON.stringify(was)); }));
test("Check 2.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.1: An auditor MUST reconstruct the grants live at an instant from grant instant and revocation instant, each read in the committed version the read answered from (Invariant 1.1, Invariant 1.3, Term live at an instant, Execution Contract Database 5).
  assert.equal(await property(7), null);
});

CHECKS.push((h) => firstBad(h.calls.filter((c: any) => c.name === "Permitted" && c.out.tag === "right"), (c: any) => !c.before.some((t: any) => t.status.tag === "active" && t.subjectRef === c.args[0] && t.actionScope === c.args[1]) && c.out.value.answer !== "denied"));
test("Check 3.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.1: An auditor MUST find denied for a pair no active grant matches, with no [Grant] on the pair and no [Revoke] of a grant that matches the pair between the auditor's reading and the auditor's [Permitted] call (Operation 18).
  assert.equal(await property(8), null);
});

CHECKS.push((h) => firstBad(h.calls.filter((c: any) => c.name === "Permitted" && c.out.tag === "right"), (c: any) => c.out.value.answer === "permitted" && !c.before.some((t: any) => t.status.tag === "active" && t.subjectRef === c.args[0] && t.actionScope === c.args[1])));
test("Check 3.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.2: An auditor MUST find a matching active grant for EVERY permitted answer the auditor's [Permitted] call returns with no [Grant] on the call's pair and no [Revoke] of a grant that matches the call's pair between the call and the auditor's reading (Operation 17).
  assert.equal(await property(9), null);
});

CHECKS.push((h) => firstBad(h.calls.filter((c: any) => c.name === "Permitted" && c.out.tag === "right"), (c: any) => c.before.some((t: any) => t.status.tag === "active" && t.subjectRef === c.args[0] && t.actionScope === c.args[1]) && c.out.value.answer !== "permitted"));
test("Check 3.3 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.3: An auditor MUST find permitted for a pair an active grant matches, with no [Grant] on the pair and no [Revoke] of the pair's grant between the auditor's reading and the auditor's [Permitted] call (Invariant 7.1).
  assert.equal(await property(10), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => { const i = vs.findIndex((v) => v.status.tag === "revoked"); return i >= 0 && vs.slice(i + 1).some((v) => v.status.tag !== "revoked"); }));
test("Check 4.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 4.1: An auditor MUST find no grant leaving revoked across two committed versions of the grant (Invariant 2.2, Operation 10; Execution Contract Generation acceptance 1).
  assert.equal(await property(11), null);
});

CHECKS.push((h) => (async () => { const r: any = await FNS["read"](rt, { now: "2026-11-30T12:00:00Z", grants: h.records() }, {}); if (r.tag !== "right") return "the read refused"; return firstBad(h.versionsByKey(), (vs) => !r.value.answer.some((x: any) => x.grantId === vs[0].grantId)); })());
test("Check 5.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 5.1: An auditor MUST find a read answering EVERY grant with a committed version (Invariant 10.1; Execution Contract Generation acceptance 1).
  assert.equal(await property(12), null);
});

CHECKS.push((h) => firstBad([h.records().filter((t) => t.status.tag === "active")], (act) => new Set(act.map((t) => t.subjectRef + '\u0000' + t.actionScope)).size !== act.length));
test("Check 7.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 7.1: An auditor MUST find no two active grants sharing a pair (Invariant 11.1; Execution Contract Database 8).
  assert.equal(await property(13), null);
});
