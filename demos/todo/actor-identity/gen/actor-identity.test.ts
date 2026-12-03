// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/actor-identity.idd by tools/grace/gen_tests.py: two tests for each guard,
// one where it fires and one where it does not, each named by the rule it tests, then one test for
// each world of each case-table row (tools/grace/gen_cases.py), named by the row's line, then a property test
// for each Check over seeded call sequences (tools/grace/gen_checks.py).
// not the service's: line 171: database refuses the write answers [Storage Failure], the runtime's arm (Execution Contract Read 4)
// not the service's: line 272: database refuses the write answers [Storage Failure], the runtime's arm (Execution Contract Read 4)
// no test of its own, line 337: [Verify] attestation found, a cached verification result stands for the attestation id, the registry view and the credential mechanism answers the cached answer; no call reaches it: the build keeps no verification result (Verification caching 1 lets it keep none), so no call finds a cached one
// not the service's: line 438: database refuses the write answers [Storage Failure], the runtime's arm (Execution Contract Read 4)
import { test } from "node:test";
import assert from "node:assert/strict";
import { attest, mintActorId, read, readActor, readAttestation, verify } from "./actor_identity_service.js";
import { rt } from "./actor-identity-test-runtime.js";

const outcome = (r: any) => r.tag === "left" ? `left:${r.value.tag}` : "right";
const changed = (a: any, b: any) => Object.keys(a).filter((f) => JSON.stringify(a[f]) !== JSON.stringify(b[f])).sort();

test("Operation 6 fires: [Attest] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "  ", "a actor ref", "a credential")), "left:invalidRequest");
});

test("Operation 6 does not fire: [Attest] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "a credential")), "right");
});

test("Operation 7 fires: [Attest] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "  ", "a credential")), "left:invalidRequest");
});

test("Operation 7 does not fire: [Attest] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "a credential")), "right");
});

test("Operation 8 fires: [Attest] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "  ")), "left:invalidRequest");
});

test("Operation 8 does not fire: [Attest] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "a credential")), "right");
});

test("Operation 37 fires (1 of 3): [Attest] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a actor ref", "a credential")), "left:invalidRequest");
});

test("Operation 37 fires (2 of 3): [Attest] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a credential")), "left:invalidRequest");
});

test("Operation 37 fires (3 of 3): [Attest] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "left:invalidRequest");
});

test("Operation 37 does not fire: [Attest] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "right");
});

test("Execution Contract Input 3 fires (1 of 3): [Attest] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "x\udc00", "a actor ref", "a credential")), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (2 of 3): [Attest] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "x\udc00", "a credential")), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (3 of 3): [Attest] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Attest] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "a credential")), "right");
});

test("Operation 33 fires: [Attest] answers registryUnavailable", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "unreachable" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "a credential")), "left:registryUnavailable");
});

test("Operation 33 does not fire: [Attest] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "a credential")), "right");
});

test("Operation 40 fires: [Attest] answers mechanismUnavailable", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "unavailable" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "a credential")), "left:mechanismUnavailable");
});

test("Operation 40 does not fire: [Attest] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "a credential")), "right");
});

test("Operation 9 fires: [Attest] answers invalidCredential", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "failed" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "a credential")), "left:invalidCredential");
});

test("Operation 9 does not fire: [Attest] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "a credential")), "right");
});

test("Operation 31 fires: [Attest] answers invalidCredential", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "unknownActor" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "a credential")), "left:invalidCredential");
});

test("Operation 31 does not fire: [Attest] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "a credential")), "right");
});

test("Operation 36 fires: [Attest] answers invalidCredential", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "given", value: "2026-11-30T12:00:00Z" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "a credential")), "left:invalidCredential");
});

test("Operation 36 does not fire: [Attest] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await attest(rt, inj, "a action ref", "a actor ref", "a credential")), "right");
});

test("Operation 46 fires: [Read Actor] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await readActor(rt, inj, "a9")), "left:notKnown");
});

test("Operation 46 does not fire: [Read Actor] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  assert.equal(outcome(await readActor(rt, inj, "a1")), "right");
});

test("case row 265: [Attest] action reference, actor reference and credential not blank, registry answers material, credential validates, no revocation status names the credential revoked or says it is revoked with no effective instant, database accepts answers attestation id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await attest(rt, inj, "a action ref", "a actor ref", "a credential");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, inj.allocatedAttestationId);
  assert.ok(!inj.attestations.some((t: any) => t.attestationId === r.value.answer));
  assert.equal(recs.length, 1);
  assert.equal(recs[0].attestationId, inj.allocatedAttestationId);
  assert.equal(recs[0].actionRef, "a action ref");
  assert.equal(recs[0].actorRef, "a actor ref");
  assert.equal(recs[0].proof, inj.proof);
  // no field of it changes afterward: an invariant over later calls (Invariant 1.1), the Checks' and the store's, no assertion on this call
});

test("case row 266.1: [Attest] blank action reference, actor reference or credential, or a string input over the string cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await attest(rt, inj, "  ", "a actor ref", "a credential");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 266.2: [Attest] blank action reference, actor reference or credential, or a string input over the string cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await attest(rt, inj, "a action ref", "  ", "a credential");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 266.3: [Attest] blank action reference, actor reference or credential, or a string input over the string cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await attest(rt, inj, "a action ref", "a actor ref", "  ");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 266.4: [Attest] blank action reference, actor reference or credential, or a string input over the string cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await attest(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a actor ref", "a credential");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 266.5: [Attest] blank action reference, actor reference or credential, or a string input over the string cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await attest(rt, inj, "a action ref", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a credential");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 266.6: [Attest] blank action reference, actor reference or credential, or a string input over the string cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await attest(rt, inj, "a action ref", "a actor ref", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 267: [Attest] registry unreachable answers [Registry Unavailable]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "unreachable" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await attest(rt, inj, "a action ref", "a actor ref", "a credential");
  assert.equal(outcome(r), "left:registryUnavailable");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 268.1: [Attest] registry answers material, an era it carries holds now, the credential mechanism supplies no credential check or no proof, a live revocation service the mechanism rests on being down included, or the credential does not fail while a revocation status says it is revoked with no effective instant answers [Mechanism Unavailable]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "unavailable" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await attest(rt, inj, "a action ref", "a actor ref", "a credential");
  assert.equal(outcome(r), "left:mechanismUnavailable");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 268.2: [Attest] registry answers material, an era it carries holds now, the credential mechanism supplies no credential check or no proof, a live revocation service the mechanism rests on being down included, or the credential does not fail while a revocation status says it is revoked with no effective instant answers [Mechanism Unavailable]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "unavailable" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await attest(rt, inj, "a action ref", "a actor ref", "a credential");
  assert.equal(outcome(r), "left:mechanismUnavailable");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 269: [Attest] registry holds no material for the actor answers [Invalid Credential]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "unknownActor" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await attest(rt, inj, "a action ref", "a actor ref", "a credential");
  assert.equal(outcome(r), "left:invalidCredential");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 270.1: [Attest] credential fails against the actor's current material, or registry answers material and no era it carries holds now answers [Invalid Credential]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "failed" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await attest(rt, inj, "a action ref", "a actor ref", "a credential");
  assert.equal(outcome(r), "left:invalidCredential");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 270.2: [Attest] credential fails against the actor's current material, or registry answers material and no era it carries holds now answers [Invalid Credential]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "failed" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await attest(rt, inj, "a action ref", "a actor ref", "a credential");
  assert.equal(outcome(r), "left:invalidCredential");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 271: [Attest] a revocation status names the credential revoked answers [Invalid Credential]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "given", value: "2026-11-30T12:00:00Z" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await attest(rt, inj, "a action ref", "a actor ref", "a credential");
  assert.equal(outcome(r), "left:invalidCredential");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 331: [Verify] no attestation under that id answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await verify(rt, inj, "a9");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "notKnown" });
  assert.deepEqual(ws, []);
});

test("case row 332: [Verify] attestation found, registry holds no material for the actor answers [Actor Unknown In Registry]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "unknownActor" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" };
  const r: any = await verify(rt, inj, "a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "failedVerification", value: { tag: "actorUnknownInRegistry" } });
  assert.deepEqual(ws, []);
});

test("case row 333: [Verify] attestation found, registry unreachable answers [Registry Unavailable]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "unreachable" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" };
  const r: any = await verify(rt, inj, "a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "failedVerification", value: { tag: "registryUnavailable" } });
  assert.deepEqual(ws, []);
});

test("case row 334.1: [Verify] attestation found, material in hand, the credential mechanism supplies no proof check, a live revocation service the mechanism rests on being down included, or the proof does not fail while a revocation status says the credential is revoked with no effective instant answers [Mechanism Unavailable]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "unavailable" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" };
  const r: any = await verify(rt, inj, "a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "failedVerification", value: { tag: "mechanismUnavailable" } });
  assert.deepEqual(ws, []);
});

test("case row 334.2: [Verify] attestation found, material in hand, the credential mechanism supplies no proof check, a live revocation service the mechanism rests on being down included, or the proof does not fail while a revocation status says the credential is revoked with no effective instant answers [Mechanism Unavailable]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "unavailable" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" };
  const r: any = await verify(rt, inj, "a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "failedVerification", value: { tag: "mechanismUnavailable" } });
  assert.deepEqual(ws, []);
});

test("case row 335.1: [Verify] attestation found, material in hand, proof does not hold, or a revocation status names the credential revoked as of attestation instant answers [Proof Invalid]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "failed" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" };
  const r: any = await verify(rt, inj, "a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "failedVerification", value: { tag: "proofInvalid" } });
  assert.deepEqual(ws, []);
});

test("case row 335.2: [Verify] attestation found, material in hand, proof does not hold, or a revocation status names the credential revoked as of attestation instant answers [Proof Invalid]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "failed" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" };
  const r: any = await verify(rt, inj, "a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "failedVerification", value: { tag: "proofInvalid" } });
  assert.deepEqual(ws, []);
});

test("case row 336: [Verify] attestation found, material in hand, proof holds, no revocation status names the credential revoked as of attestation instant or says it is revoked with no effective instant, and no live revocation service the mechanism rests on is down answers [Verified]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" };
  const r: any = await verify(rt, inj, "a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "verified" });
  assert.deepEqual(ws, []);
});

test("case row 412: [Read] any call answers every attestation, with its stored fields", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-25T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await read(rt, inj, );
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, [{ actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" }, { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }, { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-25T09:00:00Z", attestationId: "a1" }]);
  assert.deepEqual(ws, []);
});

test("case row 413: [Read Actor] an actor carries the actor id answers the actor's actor id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await readActor(rt, inj, "a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer.actorId, "a1");
  assert.deepEqual(ws, []);
});

test("case row 414: [Read Actor] no actor exists for the actor id answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await readActor(rt, inj, "a9");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 437: [Mint Actor Id] database accepts answers the new actor id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await mintActorId(rt, inj, );
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, inj.allocatedActorId);
  assert.ok(!inj.actors.some((x: any) => x.actorId === r.value.answer));
  const others = ws.filter((x: any) => x.tag === "actor");
  assert.equal(others.length, 1);
  assert.equal(others[0].value.actorId, inj.allocatedActorId);
});

test("case row 481: [Read Attestation] an attestation carries the id answers that attestation, with its stored fields", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" };
  const r: any = await readAttestation(rt, inj, "a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "attestation", value: { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" } });
  assert.deepEqual(ws, []);
});

test("case row 482.1: [Read Attestation] no attestation exists for the id, a blank or malformed one included answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await readAttestation(rt, inj, "a9");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 482.2: [Read Attestation] no attestation exists for the id, a blank or malformed one included answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await readAttestation(rt, inj, "  ");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 482.3: [Read Attestation] no attestation exists for the id, a blank or malformed one included answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAttestationId: "a4", attestations: [
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a1" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a2" },
      { actionRef: "a action reference", actorRef: "a actor reference", proof: "a proof", attestedAt: "2026-11-20T09:00:00Z", attestationId: "a3" }], credentialCheck: { tag: "held" }, proofCheck: { tag: "held" }, registryAnswer: { tag: "material" }, revocationStatusInstantFrom: { tag: "none" }, revocationStatusRevokedFrom: { tag: "none" }, proof: "a proof", actors: [{ actorId: "a1" }], allocatedActorId: "a5" };
  const me: any = undefined;
  const r: any = await readAttestation(rt, inj, "x\udc00");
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
const ACTIONS: any = {"Attest": {"fn": "attest", "inputs": ["action ref", "actor ref", "credential"], "pools": {"action ref": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "action ref one", "action ref two", "  action ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "actor ref": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "actor ref one", "actor ref two", "  actor ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "credential": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "credential one", "credential two", "  credential one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Verify": {"fn": "verify", "inputs": ["attestation id"], "pools": {"attestation id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}, "Read": {"fn": "read", "inputs": [], "pools": {}}, "Mint Actor Id": {"fn": "mintActorId", "inputs": [], "pools": {}}, "Read Actor": {"fn": "readActor", "inputs": ["actor id"], "pools": {"actor id": {"vals": ["l1", "l2", "x\udc00"], "kinds": []}}}, "Read Attestation": {"fn": "readAttestation", "inputs": ["attestation id"], "pools": {"attestation id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}};
const FNS: any = { "attest": attest, "verify": verify, "read": read, "mintActorId": mintActorId, "readActor": readActor, "readAttestation": readAttestation };
class History {
  store = new Map<string, any>(); versions = new Map<string, any[]>(); deleted = new Set<string>();
  edits: any[] = []; journal: any[] = [];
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
      const fromStore = p.kinds.includes("text-of-store") ? h.records().map((t: any) => t.attestationId) : [];
      const pool = [...p.vals, ...(p.kinds.includes("key") ? [...keys, ...keys, ...h.deleted] : []), ...fromStore, ...fromStore];
      return pick(pool);
    });
    const inj = { now: new Date(t0 + s * 60000).toISOString().replace(".000Z", "Z"), allocatedAttestationId: `n${next}`,
      attestations: h.records() };
    const r: any = await FNS[a.fn](rt, inj, ...args);
    if (r.tag !== "right") continue;
    if (r.value.writes.some((w: any) => w.tag === "record" && w.value.attestationId === inj.allocatedAttestationId)) next++;
    if (name === null) {
      const before = h.store.get(args[0]);
      const w = r.value.writes.find((w: any) => w.tag === "record");
      h.edits.push({ before, after: w ? w.value : undefined, answer: r.value.answer, input: args[1] });
    }
    for (const w of r.value.writes) {
      if (w.tag === "record") { h.store.set(w.value.attestationId, w.value);
        h.versions.set(w.value.attestationId, [...(h.versions.get(w.value.attestationId) ?? []), w.value]); }
      else if (w.tag === "takeOut") { h.store.delete(w.value); h.deleted.add(w.value); }
      else h.journal.push(w.value);
    }
    for (const [i, check] of checks.entries()) {
      if (bads[i] !== null) continue;
      const bad = check(h);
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

