// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/session.idd by tools/grace/gen_tests.py: two tests for each guard,
// one where it fires and one where it does not, each named by the rule it tests, then one test for
// each world of each case-table row (tools/grace/gen_cases.py), named by the row's line, then a property test
// for each Check over seeded call sequences (tools/grace/gen_checks.py).
// not the service's: line 260: database refuses answers [Storage Failure], the runtime's arm (Execution Contract Read 4)
// no test of its own, line 261: any call, its read of the session records fails answers `state-unavailable`; its clauses are the guards' (Execution Contract Read 1, Execution Contract Read 3)
// no test of its own, line 262: *a window lapses*, now reaches expiry instant answers nothing is called; its clauses are the guards' (Expiry 2 through 5, Invariant 12.3)
// not the service's: line 505: a session carrying the credential id stands in [Active], the database refuses the write answers [Storage Failure], the runtime's arm (Execution Contract Read 4, Execution Contract Database 1)
import { test } from "node:test";
import assert from "node:assert/strict";
import { issue, read, readSession, revoke, revokeSessionsForCredential, validate } from "./session_service.js";
import { rt } from "./session-test-runtime.js";

const outcome = (r: any) => r.tag === "left" ? `left:${r.value.tag}` : "right";
const changed = (a: any, b: any) => Object.keys(a).filter((f) => JSON.stringify(a[f]) !== JSON.stringify(b[f])).sort();

test("Operation 4 fires: [Issue] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "  ", "a credential id", "a issued by ref", 1)), "left:invalidRequest");
});

test("Operation 4 does not fire: [Issue] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "a principal ref", "a credential id", "a issued by ref", 1)), "right");
});

test("Operation 5 fires: [Issue] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "a principal ref", "a credential id", "  ", 1)), "left:invalidRequest");
});

test("Operation 5 does not fire: [Issue] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "a principal ref", "a credential id", "a issued by ref", 1)), "right");
});

test("Operation 8 fires: [Issue] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "a principal ref", "a credential id", "a issued by ref", 0)), "left:invalidRequest");
});

test("Operation 8 does not fire: [Issue] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "a principal ref", "a credential id", "a issued by ref", 1)), "right");
});

test("Operation 55 fires: [Issue] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "a principal ref", "a credential id", "a issued by ref", "x\udc00")), "left:invalidRequest");
});

test("Operation 55 does not fire: [Issue] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "a principal ref", "a credential id", "a issued by ref", 1)), "right");
});

test("Operation 66 fires: [Issue] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "a principal ref", "  ", "a issued by ref", 1)), "left:invalidRequest");
});

test("Operation 66 does not fire: [Issue] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "a principal ref", "a credential id", "a issued by ref", 1)), "right");
});

test("String 7 fires (1 of 3): [Issue] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a credential id", "a issued by ref", 1)), "left:invalidRequest");
});

test("String 7 fires (2 of 3): [Issue] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "a principal ref", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a issued by ref", 1)), "left:invalidRequest");
});

test("String 7 fires (3 of 3): [Issue] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "a principal ref", "a credential id", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", 1)), "left:invalidRequest");
});

test("String 7 does not fire: [Issue] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", 1)), "right");
});

test("Execution Contract Input 3 fires (1 of 3): [Issue] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "x\udc00", "a credential id", "a issued by ref", 1)), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (2 of 3): [Issue] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "a principal ref", "x\udc00", "a issued by ref", 1)), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (3 of 3): [Issue] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "a principal ref", "a credential id", "x\udc00", 1)), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Issue] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await issue(rt, inj, "a principal ref", "a credential id", "a issued by ref", 1)), "right");
});

test("Operation 25 fires: [Revoke] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "  ", "a reason")), "left:invalidRequest");
});

test("Operation 25 does not fire: [Revoke] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "a revoked by ref", "a reason")), "right");
});

test("Operation 26 fires: [Revoke] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "a revoked by ref", "  ")), "left:invalidRequest");
});

test("Operation 26 does not fire: [Revoke] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "a revoked by ref", "a reason")), "right");
});

test("Operation 57 fires: [Revoke] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "a revoked by ref", "x\udc00")), "left:invalidRequest");
});

test("Operation 57 does not fire: [Revoke] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "a revoked by ref", "a reason")), "right");
});

test("String 9 fires: [Revoke] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a reason")), "left:invalidRequest");
});

test("String 9 does not fire: [Revoke] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a reason")), "right");
});

test("String 10 fires: [Revoke] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "a revoked by ref", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "left:invalidRequest");
});

test("String 10 does not fire: [Revoke] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "a revoked by ref", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "right");
});

test("Execution Contract Input 3 fires (1 of 2): [Revoke] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "x\udc00", "a revoked by ref", "a reason")), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (2 of 2): [Revoke] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "x\udc00", "a reason")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Revoke] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "a revoked by ref", "a reason")), "right");
});

test("Operation 23 fires: [Revoke] answers alreadyTerminal", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "revoked" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "a revoked by ref", "a reason")), "left:alreadyTerminal");
});

test("Operation 23 does not fire: [Revoke] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "a revoked by ref", "a reason")), "right");
});

test("Operation 22 fires: [Revoke] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s9", "a revoked by ref", "a reason")), "left:notKnown");
});

test("Operation 22 does not fire: [Revoke] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await revoke(rt, inj, "s1", "a revoked by ref", "a reason")), "right");
});

test("Operation 76 fires: [Read Session] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await readSession(rt, inj, "s9")), "left:notKnown");
});

test("Operation 76 does not fire: [Read Session] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  assert.equal(outcome(await readSession(rt, inj, "l1")), "right");
});

test("case row 354.1: [Issue] the principal reference, the credential id and the issued by reference present and within the maximum length, duration positive or defaulted, database accepts answers [Issued], the new session token digest and the session id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await issue(rt, inj, "a principal ref", "a credential id", "a issued by ref", 1);
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(recs.length, 1);
  assert.deepEqual(r.value.answer, { tag: "issued", value: { sessionTokenDigest: recs[0].sessionTokenDigest, sessionId: recs[0].sessionId } });
  assert.equal(recs[0].sessionTokenDigest, inj.allocatedSessionTokenDigest);
  assert.equal(recs[0].sessionId, inj.allocatedSessionId);
  assert.equal(recs.length, 1);
  assert.deepEqual(recs[0].status, { tag: "active" });
  assert.equal(recs[0].sessionTokenDigest, inj.allocatedSessionTokenDigest);
  assert.equal(recs[0].sessionId, inj.allocatedSessionId);
  assert.equal(recs[0].credentialId, "a credential id");
  assert.equal(recs[0].principalRef, "a principal ref");
  assert.equal(recs[0].issuedByRef, "a issued by ref");
  assert.equal(recs[0].issuedAt, inj.now);
  assert.equal(recs[0].expiresAt, "2026-11-30T12:00:01.000Z");
});

test("case row 354.2: [Issue] the principal reference, the credential id and the issued by reference present and within the maximum length, duration positive or defaulted, database accepts answers [Issued], the new session token digest and the session id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await issue(rt, inj, "a principal ref", "a credential id", "a issued by ref", undefined);
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(recs.length, 1);
  assert.deepEqual(r.value.answer, { tag: "issued", value: { sessionTokenDigest: recs[0].sessionTokenDigest, sessionId: recs[0].sessionId } });
  assert.equal(recs[0].sessionTokenDigest, inj.allocatedSessionTokenDigest);
  assert.equal(recs[0].sessionId, inj.allocatedSessionId);
  assert.equal(recs.length, 1);
  assert.deepEqual(recs[0].status, { tag: "active" });
  assert.equal(recs[0].sessionTokenDigest, inj.allocatedSessionTokenDigest);
  assert.equal(recs[0].sessionId, inj.allocatedSessionId);
  assert.equal(recs[0].credentialId, "a credential id");
  assert.equal(recs[0].principalRef, "a principal ref");
  assert.equal(recs[0].issuedByRef, "a issued by ref");
  assert.equal(recs[0].issuedAt, inj.now);
  assert.equal(recs[0].expiresAt, "2026-12-01T00:00:00.000Z");
});

test("case row 355.1: [Issue] a blank or over-long reference or credential id, or a duration that is no window length or is not positive answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await issue(rt, inj, "  ", "a credential id", "a issued by ref", 1);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 355.2: [Issue] a blank or over-long reference or credential id, or a duration that is no window length or is not positive answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await issue(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a credential id", "a issued by ref", 1);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 355.3: [Issue] a blank or over-long reference or credential id, or a duration that is no window length or is not positive answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await issue(rt, inj, "a principal ref", "  ", "a issued by ref", 1);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 355.4: [Issue] a blank or over-long reference or credential id, or a duration that is no window length or is not positive answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await issue(rt, inj, "a principal ref", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a issued by ref", 1);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 355.5: [Issue] a blank or over-long reference or credential id, or a duration that is no window length or is not positive answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await issue(rt, inj, "a principal ref", "a credential id", "  ", 1);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 355.6: [Issue] a blank or over-long reference or credential id, or a duration that is no window length or is not positive answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await issue(rt, inj, "a principal ref", "a credential id", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", 1);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 355.7: [Issue] a blank or over-long reference or credential id, or a duration that is no window length or is not positive answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await issue(rt, inj, "a principal ref", "a credential id", "a issued by ref", "x\udc00");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 355.8: [Issue] a blank or over-long reference or credential id, or a duration that is no window length or is not positive answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await issue(rt, inj, "a principal ref", "a credential id", "a issued by ref", 0);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 386: [Validate] digest names nothing answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await validate(rt, inj, "s9");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "invalid", value: { tag: "notKnown" } });
  assert.deepEqual(ws, []);
});

test("case row 387: [Validate] stored status is [Revoked] answers [Invalid Revoked]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "revoked" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "revoked" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } };
  const r: any = await validate(rt, inj, "s1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "invalid", value: { tag: "revoked" } });
  assert.deepEqual(ws, []);
});

test("case row 388: [Validate] stored [Active], now has reached expiry instant answers [Invalid Expired]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-30T12:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-30T12:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } };
  const r: any = await validate(rt, inj, "s1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "invalid", value: { tag: "expired" } });
  assert.deepEqual(ws, []);
  assert.deepEqual(ws, []);
});

test("case row 389: [Validate] stored [Active], now short of expiry instant answers [Valid], carrying [Principal Reference] and [Expiry Instant]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-12-30T00:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-12-30T00:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } };
  const r: any = await validate(rt, inj, "s1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "valid", value: { principalRef: me.principalRef, expiresAt: me.expiresAt } });
  assert.deepEqual(ws, []);
});

test("case row 462: [Revoke] digest names a session in [Active], attribution present answers revoked", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-12-30T00:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-12-30T00:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } };
  const r: any = await revoke(rt, inj, "s1", "a revoked by ref", "a reason");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "revoked");
  assert.deepEqual(me.status, { tag: "active" });
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").status, { tag: "revoked" });
  assert.ok(recs.find((x: any) => x.sessionTokenDigest === "s1"));
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").revokedAt, { tag: "given", value: inj.now });
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").revokedByRef, { tag: "given", value: "a revoked by ref" });
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").revocationReason, { tag: "given", value: "a reason" });
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").sessionTokenDigest, me.sessionTokenDigest);
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").principalRef, me.principalRef);
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").issuedByRef, me.issuedByRef);
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").issuedAt, me.issuedAt);
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").expiresAt, me.expiresAt);
});

test("case row 463: [Revoke] digest names a session in [Active] past its deadline answers revoked", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-30T12:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-30T12:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } };
  const r: any = await revoke(rt, inj, "s1", "a revoked by ref", "a reason");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "revoked");
  assert.deepEqual(me.status, { tag: "active" });
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").status, { tag: "revoked" });
  assert.ok(recs.find((x: any) => x.sessionTokenDigest === "s1"));
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").revokedAt, { tag: "given", value: inj.now });
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").revokedByRef, { tag: "given", value: "a revoked by ref" });
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").revocationReason, { tag: "given", value: "a reason" });
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").sessionTokenDigest, me.sessionTokenDigest);
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").principalRef, me.principalRef);
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").issuedByRef, me.issuedByRef);
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").issuedAt, me.issuedAt);
  assert.deepEqual(recs.find((x: any) => x.sessionTokenDigest === "s1").expiresAt, me.expiresAt);
});

test("case row 464: [Revoke] digest names nothing answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await revoke(rt, inj, "s9", "a revoked by ref", "a reason");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 465: [Revoke] stored status is already [Revoked] answers [Already Terminal]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "revoked" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "revoked" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } };
  const r: any = await revoke(rt, inj, "s1", "a revoked by ref", "a reason");
  assert.equal(outcome(r), "left:alreadyTerminal");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 466.1: [Revoke] session in [Active], blank or over-long attribution, or a malformed reason answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } };
  const r: any = await revoke(rt, inj, "s1", "  ", "a reason");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 466.2: [Revoke] session in [Active], blank or over-long attribution, or a malformed reason answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } };
  const r: any = await revoke(rt, inj, "s1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a reason");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 466.3: [Revoke] session in [Active], blank or over-long attribution, or a malformed reason answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } };
  const r: any = await revoke(rt, inj, "s1", "a revoked by ref", "  ");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 466.4: [Revoke] session in [Active], blank or over-long attribution, or a malformed reason answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } };
  const r: any = await revoke(rt, inj, "s1", "a revoked by ref", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 466.5: [Revoke] session in [Active], blank or over-long attribution, or a malformed reason answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } };
  const r: any = await revoke(rt, inj, "s1", "a revoked by ref", "x\udc00");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 503: [Revoke Sessions For Credential] a session carrying the credential id stands in [Active], the database accepts the write answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await revokeSessionsForCredential(rt, inj, "a credential id");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(recs.map((x: any) => x.sessionTokenDigest).sort(), ["s1", "s2", "s3"]);
  assert.ok(recs.every((x: any) => x.status.tag === "revoked"));
  assert.ok(recs.every((x: any) => JSON.stringify(x.revokedAt) === JSON.stringify({ tag: "given", value: inj.now })));
  assert.ok(recs.every((x: any) => x.revokedByRef.tag === "none" && x.revocationReason.tag === "none"));
});

test("case row 504: [Revoke Sessions For Credential] no session carrying the credential id stands in [Active] answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "revoked" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "revoked" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "revoked" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await revokeSessionsForCredential(rt, inj, "a credential id");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(ws, []);
  assert.equal(recs.length + outs.length, 0);
});

test("case row 545: [Read] a filter outside the next row's cases answers the matching sessions, each carrying its principal reference, credential id, issued by reference, issuance instant, expiry instant, status, revocation instant once revoked, revoked by reference and revocation reason where [Revoke] stood it in revoked, effective status and session id, and no session token digest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await read(rt, inj, {"principalRef": "a principal reference"});
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, [{ principalRef: inj.sessions[0].principalRef, credentialId: inj.sessions[0].credentialId, issuedByRef: inj.sessions[0].issuedByRef, issuedAt: inj.sessions[0].issuedAt, expiresAt: inj.sessions[0].expiresAt, status: inj.sessions[0].status, revokedAt: inj.sessions[0].revokedAt, revokedByRef: inj.sessions[0].revokedByRef, revocationReason: inj.sessions[0].revocationReason, effectiveStatus: "expired", sessionId: inj.sessions[0].sessionId }, { principalRef: inj.sessions[1].principalRef, credentialId: inj.sessions[1].credentialId, issuedByRef: inj.sessions[1].issuedByRef, issuedAt: inj.sessions[1].issuedAt, expiresAt: inj.sessions[1].expiresAt, status: inj.sessions[1].status, revokedAt: inj.sessions[1].revokedAt, revokedByRef: inj.sessions[1].revokedByRef, revocationReason: inj.sessions[1].revocationReason, effectiveStatus: "expired", sessionId: inj.sessions[1].sessionId }, { principalRef: inj.sessions[2].principalRef, credentialId: inj.sessions[2].credentialId, issuedByRef: inj.sessions[2].issuedByRef, issuedAt: inj.sessions[2].issuedAt, expiresAt: inj.sessions[2].expiresAt, status: inj.sessions[2].status, revokedAt: inj.sessions[2].revokedAt, revokedByRef: inj.sessions[2].revokedByRef, revocationReason: inj.sessions[2].revocationReason, effectiveStatus: "expired", sessionId: inj.sessions[2].sessionId }]);
  assert.deepEqual(ws, []);
});

test("case row 546.1: [Read] a filter naming a blank value, or a value that EXCEEDS the maximum length of its field, or more than one value on a named field, or a field other than principal reference and issued by reference answers no session", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await read(rt, inj, {"principalRef": "  "});
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});

test("case row 546.2: [Read] a filter naming a blank value, or a value that EXCEEDS the maximum length of its field, or more than one value on a named field, or a field other than principal reference and issued by reference answers no session", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await read(rt, inj, {"principalRef": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"});
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});

test("case row 546.3: [Read] a filter naming a blank value, or a value that EXCEEDS the maximum length of its field, or more than one value on a named field, or a field other than principal reference and issued by reference answers no session", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await read(rt, inj, {"principalRef": ["a principal reference", "a principal reference"]});
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});

test("case row 546.4: [Read] a filter naming a blank value, or a value that EXCEEDS the maximum length of its field, or more than one value on a named field, or a field other than principal reference and issued by reference answers no session", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await read(rt, inj, {"credentialId": "a principal reference"});
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});

test("case row 572: [Read Session] no session exists for the session id answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = undefined;
  const r: any = await readSession(rt, inj, "l9");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 573: [Read Session] a session carries the session id answers the session, carrying its session id, principal reference, credential id, issued by reference, issuance instant, expiry instant, effective status and every revocation instant, revoked by reference and revocation reason it carries, and no session token digest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedSessionTokenDigest: "s4", sessions: [
      { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s2", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } },
      { sessionTokenDigest: "s3", sessionId: "l2", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } }], allocatedSessionId: "s5" };
  const me: any = { sessionTokenDigest: "s1", sessionId: "l1", principalRef: "a principal reference", credentialId: "a credential id", issuedByRef: "a issued by reference", issuedAt: "2026-11-20T09:00:00Z", expiresAt: "2026-11-20T09:00:00Z", status: { tag: "active" }, revokedAt: { tag: "none" }, revokedByRef: { tag: "none" }, revocationReason: { tag: "none" }, effectiveStatus: { tag: "none" } };
  const r: any = await readSession(rt, inj, "l1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { sessionId: inj.sessions[0].sessionId, principalRef: inj.sessions[0].principalRef, credentialId: inj.sessions[0].credentialId, issuedByRef: inj.sessions[0].issuedByRef, issuedAt: inj.sessions[0].issuedAt, expiresAt: inj.sessions[0].expiresAt, effectiveStatus: "expired", revokedAt: inj.sessions[0].revokedAt, revokedByRef: inj.sessions[0].revokedByRef, revocationReason: inj.sessions[0].revocationReason });
  assert.deepEqual(ws, []);
});


// -- the property harness: seeded call sequences over an applied store (gen_checks.py) --
const present = (v: any) => v !== undefined && v !== null && !(typeof v === "object" && v.tag === "none");
const val = (v: any) => (v && typeof v === "object" && "tag" in v ? v.value : v);
const firstBad = (xs: any[], bad: (x: any) => boolean) => { const x = xs.find(bad); return x === undefined ? null : JSON.stringify(x).slice(0, 300); };
const mulberry32 = (a: number) => () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const ACTIONS: any = {"Issue": {"fn": "issue", "inputs": ["principal ref", "credential id", "issued by ref", "session duration"], "pools": {"principal ref": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "principal ref one", "principal ref two", "  principal ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "credential id": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "l1", "l2", "  ", "x\udc00"], "kinds": []}, "issued by ref": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "issued by ref one", "issued by ref two", "  issued by ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "session duration": {"vals": ["session duration one", "session duration two", "  session duration one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Validate": {"fn": "validate", "inputs": ["session token digest"], "pools": {"session token digest": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}, "Revoke": {"fn": "revoke", "inputs": ["session token digest", "revoked by ref", "reason"], "pools": {"session token digest": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}, "revoked by ref": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "revoked by ref one", "revoked by ref two", "  revoked by ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "reason": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "reason one", "reason two", "  reason one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Revoke Sessions For Credential": {"fn": "revokeSessionsForCredential", "inputs": ["credential id"], "pools": {"credential id": {"vals": ["l1", "l2", "x\udc00"], "kinds": []}}}, "Read": {"fn": "read", "inputs": ["filter"], "pools": {"filter": {"vals": ["filter one", "filter two", "  filter one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Read Session": {"fn": "readSession", "inputs": ["session id"], "pools": {"session id": {"vals": ["l1", "l2", "x\udc00"], "kinds": []}}}};
const FNS: any = { "issue": issue, "validate": validate, "revoke": revoke, "revokeSessionsForCredential": revokeSessionsForCredential, "read": read, "readSession": readSession };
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
      const fromStore = p.kinds.includes("text-of-store") ? h.records().map((t: any) => t.sessionTokenDigest) : [];
      const pool = [...p.vals, ...(p.kinds.includes("key") ? [...keys, ...keys, ...h.deleted] : []), ...fromStore, ...fromStore];
      return pick(pool);
    });
    const inj = { now: new Date(t0 + s * 60000).toISOString().replace(".000Z", "Z"), allocatedSessionId: `n${next}`,
      sessions: h.records() };
    const r: any = await FNS[a.fn](rt, inj, ...args);
    if (r.tag !== "right") continue;
    if (r.value.writes.some((w: any) => w.tag === "record" && w.value.sessionTokenDigest === inj.allocatedSessionId)) next++;
    if (name === null) {
      const before = h.store.get(args[0]);
      const w = r.value.writes.find((w: any) => w.tag === "record");
      h.edits.push({ before, after: w ? w.value : undefined, answer: r.value.answer, input: args[1] });
    }
    for (const w of r.value.writes) {
      if (w.tag === "record") { h.store.set(w.value.sessionTokenDigest, w.value);
        h.versions.set(w.value.sessionTokenDigest, [...(h.versions.get(w.value.sessionTokenDigest) ?? []), w.value]); }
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

CHECKS.push((h) => firstBad(h.records(), (t) => !present(t.expiresAt)));
test("Check 1.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.1: An auditor MUST find an expiry instant on EVERY session (Invariant 10.1).
  assert.equal(await property(0), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => ["sessionTokenDigest", "sessionId", "principalRef", "credentialId", "issuedByRef", "issuedAt", "expiresAt"].some((f) => new Set(vs.map((v) => JSON.stringify(v[f]))).size > 1)));
test("Check 1.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.2: An auditor MUST find one session token digest, session id, principal reference, credential id, issued by reference, issuance instant and expiry instant per session across the session's whole life (Invariant 1.1, Invariant 1.2, Invariant 2.1; Execution Contract Generation acceptance 1).
  assert.equal(await property(1), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => present(t.issuedAt) && present(t.expiresAt) && !(rt.instantKey(val(t.issuedAt)) < rt.instantKey(val(t.expiresAt)))));
test("Check 1.3 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.3: An auditor MUST find no session whose issuance instant DOES NOT PRECEDE the session's expiry instant (Operation 8, Operation 10, Operation 56).
  assert.equal(await property(2), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => t.status.tag === "expired"));
test("Check 2.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.1: An auditor MUST find no stored expired status on any session (Invariant 12.1).
  assert.equal(await property(3), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => vs.filter((v) => v.status.tag === "active").length > 1));
test("Check 2.3 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.3: An auditor MUST find no session with two committed versions whose status EQUALS active (Invariant 12.3; Execution Contract Generation acceptance 1).
  assert.equal(await property(4), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => t.status.tag === "revoked" && !present(t.revokedAt)));
test("Check 4.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 4.1: An auditor MUST find a revocation instant on EVERY revoked session (Invariant 8.1).
  assert.equal(await property(5), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => { const i = vs.findIndex((v) => v.status.tag === "revoked"); return i >= 0 && vs.slice(i + 1).some((v) => v.status.tag !== "revoked"); }));
test("Check 6.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 6.1: An auditor MUST find no session leaving revoked across two committed versions of the session (Invariant 5.1; Execution Contract Generation acceptance 1).
  assert.equal(await property(6), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => h.records().filter((o) => JSON.stringify(o.sessionId) === JSON.stringify(t.sessionId)).length > 1));
test("Check 7.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 7.1: An auditor MUST find no two sessions sharing a session id (Invariant 7.3, State 15).
  assert.equal(await property(7), null);
});
