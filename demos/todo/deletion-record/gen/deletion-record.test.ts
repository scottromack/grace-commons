// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/deletion-record.idd by tools/grace/gen_tests.py: two tests for each guard,
// one where it fires and one where it does not, each named by the rule it tests, then one test for
// each world of each case-table row (tools/grace/gen_cases.py), named by the row's line, then a property test
// for each Check over seeded call sequences (tools/grace/gen_checks.py).
// not the service's: line 226: database refuses the write answers [Storage Failure], the runtime's arm (Operation 10, Execution Contract Constituent failure 1)
import { test } from "node:test";
import assert from "node:assert/strict";
import { listDestroyed, readDeletionRecord, recordDestruction } from "./deletion_record_service.js";
import { rt } from "./deletion-record-test-runtime.js";

const outcome = (r: any) => r.tag === "left" ? `left:${r.value.tag}` : "right";
const changed = (a: any, b: any) => Object.keys(a).filter((f) => JSON.stringify(a[f]) !== JSON.stringify(b[f])).sort();

test("Operation 4 fires: [Record Destruction] answers duplicate", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e1", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:duplicate");
});

test("Operation 4 does not fire: [Record Destruction] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p19", "e1", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "right");
});

test("Execution Contract Input 3 fires (1 of 5): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "x\udc00", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (2 of 5): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "x\udc00", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (3 of 5): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "x\udc00", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (4 of 5): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "x\udc00", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (5 of 5): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "x\udc00", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Record Destruction] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "right");
});

test("Operation 33 fires: [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", "attestation id=att_5501")), "left:invalidRequest");
});

test("Operation 33 does not fire: [Record Destruction] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "key word 1", "value": "att_5502"}])), "right");
});

test("Operation 5 fires (1 of 2): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "  ", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Operation 5 fires (2 of 2): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "  ", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Operation 5 does not fire: [Record Destruction] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "right");
});

test("Operation 6 fires (1 of 2): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "  ", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Operation 6 fires (2 of 2): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "  ", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Operation 6 does not fire: [Record Destruction] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "right");
});

test("Operation 7 fires: [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "cleanup", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Operation 7 does not fire: [Record Destruction] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "right");
});

test("Operation 8 fires: [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Operation 8 does not fire: [Record Destruction] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "right");
});

test("Operation 9 fires (1 of 3): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Operation 9 fires (2 of 3): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Operation 9 fires (3 of 3): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Operation 9 does not fire: [Record Destruction] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "retention-purge", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", [{"keyWord": "attestation id", "value": "att_5501"}])), "right");
});

test("Operation 28 fires: [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "x\udc00", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "left:invalidRequest");
});

test("Operation 28 does not fire: [Record Destruction] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}])), "right");
});

test("Operation 29 fires (1 of 2): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "  ", "value": "att_5502"}])), "left:invalidRequest");
});

test("Operation 29 fires (2 of 2): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "key word 1", "value": "  "}])), "left:invalidRequest");
});

test("Operation 29 does not fire: [Record Destruction] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "key word 1", "value": "att_5502"}])), "right");
});

test("Operation 30 fires (1 of 2): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "value": "att_5502"}])), "left:invalidRequest");
});

test("Operation 30 fires (2 of 2): [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "key word 1", "value": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}])), "left:invalidRequest");
});

test("Operation 30 does not fire: [Record Destruction] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "key word 1", "value": "att_5502"}])), "right");
});

test("Operation 31 fires: [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "attestation id", "value": "att_5502"}])), "left:invalidRequest");
});

test("Operation 31 does not fire: [Record Destruction] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "key word 1", "value": "att_5502"}])), "right");
});

test("Operation 32 fires: [Record Destruction] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "key word 1", "value": "att_5502"}, {"keyWord": "key word 2", "value": "att_5503"}, {"keyWord": "key word 3", "value": "att_5504"}, {"keyWord": "key word 4", "value": "att_5505"}, {"keyWord": "key word 5", "value": "att_5506"}, {"keyWord": "key word 6", "value": "att_5507"}, {"keyWord": "key word 7", "value": "att_5508"}, {"keyWord": "key word 8", "value": "att_5509"}, {"keyWord": "key word 9", "value": "att_5510"}, {"keyWord": "key word 10", "value": "att_5511"}, {"keyWord": "key word 11", "value": "att_5512"}, {"keyWord": "key word 12", "value": "att_5513"}, {"keyWord": "key word 13", "value": "att_5514"}, {"keyWord": "key word 14", "value": "att_5515"}, {"keyWord": "key word 15", "value": "att_5516"}, {"keyWord": "key word 16", "value": "att_5517"}])), "left:invalidRequest");
});

test("Operation 32 does not fire: [Record Destruction] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "key word 1", "value": "att_5502"}])), "right");
});

test("Execution Contract Input 3 fires (1 of 2): [Read Deletion Record] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await readDeletionRecord(rt, inj, "x\udc00", "e1")), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (2 of 2): [Read Deletion Record] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await readDeletionRecord(rt, inj, "p1", "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Read Deletion Record] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await readDeletionRecord(rt, inj, "p1", "e1")), "right");
});

test("Operation 14 fires (1 of 5): [Read Deletion Record] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await readDeletionRecord(rt, inj, "  ", "e1")), "left:invalidRequest");
});

test("Operation 14 fires (2 of 5): [Read Deletion Record] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await readDeletionRecord(rt, inj, "p1", "  ")), "left:invalidRequest");
});

test("Operation 14 fires (3 of 5): [Read Deletion Record] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await readDeletionRecord(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "e1")), "left:invalidRequest");
});

test("Operation 14 fires (4 of 5): [Read Deletion Record] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await readDeletionRecord(rt, inj, "p1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "left:invalidRequest");
});

test("Operation 14 fires (5 of 5): [Read Deletion Record] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await readDeletionRecord(rt, inj, "x\udc00", "e1")), "left:invalidRequest");
});

test("Operation 14 does not fire: [Read Deletion Record] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await readDeletionRecord(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "right");
});

test("Operation 18 fires: [List Destroyed] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "p1", "2026-11-25T09:00:00Z", "2026-11-20T09:00:00Z", null)), "left:invalidRequest");
});

test("Operation 18 does not fire: [List Destroyed] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "p1", "2026-11-25T09:00:00Z", "2026-11-25T09:00:00Z", null)), "right");
});

test("Operation 19 fires (1 of 3): [List Destroyed] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "  ", "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", null)), "left:invalidRequest");
});

test("Operation 19 fires (2 of 3): [List Destroyed] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", null)), "left:invalidRequest");
});

test("Operation 19 fires (3 of 3): [List Destroyed] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "x\udc00", "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", null)), "left:invalidRequest");
});

test("Operation 19 does not fire: [List Destroyed] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", null)), "right");
});

test("Operation 25 fires (1 of 2): [List Destroyed] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "p1", "  ", "2026-12-31T09:00:00Z", null)), "left:invalidRequest");
});

test("Operation 25 fires (2 of 2): [List Destroyed] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "p1", "2026-11-20T09:00:00Z", "  ", null)), "left:invalidRequest");
});

test("Operation 25 does not fire: [List Destroyed] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "p1", "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", null)), "right");
});

test("Operation 26 fires: [List Destroyed] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "p1", "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", {"destructionInstant": "not an instant", "destroyedId": "e1"})), "left:invalidRequest");
});

test("Operation 26 does not fire: [List Destroyed] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "p1", "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", {"destructionInstant": "2026-11-20T09:00:00Z", "destroyedId": "e1"})), "right");
});

test("Operation 27 fires (1 of 2): [List Destroyed] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "p1", "x\udc00", "2026-12-31T09:00:00Z", null)), "left:invalidRequest");
});

test("Operation 27 fires (2 of 2): [List Destroyed] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "p1", "2026-11-20T09:00:00Z", "x\udc00", null)), "left:invalidRequest");
});

test("Operation 27 does not fire: [List Destroyed] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "p1", "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", null)), "right");
});

test("Execution Contract Input 3 fires: [List Destroyed] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "x\udc00", "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", null)), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [List Destroyed] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  assert.equal(outcome(await listDestroyed(rt, inj, "p1", "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", null)), "right");
});

test("case row 223.1: [Record Destruction] every field present, within its cap, a recognized kind, key values none or more and well-formed, no deletion record for the pair, database accepts answers [Recorded]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", []);
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "recorded");
  assert.equal(recs.length, 1);
  assert.deepEqual(recs[0].destroyedPattern, "p1");
  assert.deepEqual(recs[0].destroyedId, "e19");
  assert.deepEqual(recs[0].authorityKind, "retention-purge");
  assert.deepEqual(recs[0].keyValues, []);
  assert.deepEqual(recs[0].keyValues, []);
  assert.deepEqual(recs[0].keyValues, []);
  assert.equal(recs[0].destructionInstant, inj.now);
  // no field of it changes afterward: Check 1.1, over seeded sequences
});

test("case row 223.2: [Record Destruction] every field present, within its cap, a recognized kind, key values none or more and well-formed, no deletion record for the pair, database accepts answers [Recorded]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "key word 1", "value": "att_5502"}]);
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "recorded");
  assert.equal(recs.length, 1);
  assert.deepEqual(recs[0].destroyedPattern, "p1");
  assert.deepEqual(recs[0].destroyedId, "e19");
  assert.deepEqual(recs[0].authorityKind, "retention-purge");
  assert.deepEqual(recs[0].keyValues, [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "key word 1", "value": "att_5502"}]);
  assert.deepEqual(recs[0].keyValues, [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "key word 1", "value": "att_5502"}]);
  // the call supplied some: the clause before holds them
  assert.equal(recs[0].destructionInstant, inj.now);
  // no field of it changes afterward: Check 1.1, over seeded sequences
});

test("case row 224: [Record Destruction] a deletion record already names the pair answers [Duplicate]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" };
  const r: any = await recordDestruction(rt, inj, "p1", "e1", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:duplicate");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.1: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "  ", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.2: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "  ", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.3: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "  ", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.4: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "  ", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.5: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "  ", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.6: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.7: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.8: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.9: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.10: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "x\udc00", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.11: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "x\udc00", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.12: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "x\udc00", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.13: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "x\udc00", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.14: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "x\udc00", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.15: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "not-a-kind", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.16: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "  ", "value": "att_5502"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.17: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "value": "att_5502"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.18: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "key word 1", "value": "  "}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.19: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "key word 1", "value": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.20: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "attestation id", "value": "att_5502"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.21: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", [{"keyWord": "attestation id", "value": "att_5501"}, {"keyWord": "key word 1", "value": "att_5502"}, {"keyWord": "key word 2", "value": "att_5503"}, {"keyWord": "key word 3", "value": "att_5504"}, {"keyWord": "key word 4", "value": "att_5505"}, {"keyWord": "key word 5", "value": "att_5506"}, {"keyWord": "key word 6", "value": "att_5507"}, {"keyWord": "key word 7", "value": "att_5508"}, {"keyWord": "key word 8", "value": "att_5509"}, {"keyWord": "key word 9", "value": "att_5510"}, {"keyWord": "key word 10", "value": "att_5511"}, {"keyWord": "key word 11", "value": "att_5512"}, {"keyWord": "key word 12", "value": "att_5513"}, {"keyWord": "key word 13", "value": "att_5514"}, {"keyWord": "key word 14", "value": "att_5515"}, {"keyWord": "key word 15", "value": "att_5516"}, {"keyWord": "key word 16", "value": "att_5517"}]);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.22: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", "attestation id=att_5501");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 225.23: [Record Destruction] a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values with a blank or over-long word or value, two values under one key word, more values than the key value cap or a shape that is not a list of word and value pairs, or an input beside the six the signature names, for a pair no deletion record names (where one does, [Duplicate] answers first, Execution Contract Refusal 1) answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await recordDestruction(rt, inj, "p1", "e19", "retention-purge", "a authority ref", "a actor ref", {"keyWord": "attestation id", "value": "att_5501"});
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 270: [Read Deletion Record] a deletion record names the pair answers the deletion record", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" };
  const r: any = await readDeletionRecord(rt, inj, "p1", "e1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "deletionRecord", value: { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" } });
  assert.deepEqual(ws, []);
});

test("case row 271: [Read Deletion Record] no deletion record names the pair answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await readDeletionRecord(rt, inj, "p2", "e2");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 272.1: [Read Deletion Record] a blank pattern or id, a pattern or id over its cap, or a pattern or id that is not a string answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await readDeletionRecord(rt, inj, "  ", "e1");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 272.2: [Read Deletion Record] a blank pattern or id, a pattern or id over its cap, or a pattern or id that is not a string answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await readDeletionRecord(rt, inj, "p1", "  ");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 272.3: [Read Deletion Record] a blank pattern or id, a pattern or id over its cap, or a pattern or id that is not a string answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await readDeletionRecord(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "e1");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 272.4: [Read Deletion Record] a blank pattern or id, a pattern or id over its cap, or a pattern or id that is not a string answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await readDeletionRecord(rt, inj, "p1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 272.5: [Read Deletion Record] a blank pattern or id, a pattern or id over its cap, or a pattern or id that is not a string answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await readDeletionRecord(rt, inj, "x\udc00", "e1");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 272.6: [Read Deletion Record] a blank pattern or id, a pattern or id over its cap, or a pattern or id that is not a string answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await readDeletionRecord(rt, inj, "p1", "x\udc00");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 309.1: [List Destroyed] a pattern, a window, an optional continuation key answers the matching deletion records with the earliest listing keys, up to the page size, in listing-key order; an empty answer where none match", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-25T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await listDestroyed(rt, inj, "p1", "2026-11-01T00:00:00Z", "2026-12-31T09:00:00Z", undefined);
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, [{ destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }, { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-25T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }]);
  assert.equal(r.value.answer.length, 2);
  assert.deepEqual(ws, []);
});

test("case row 309.2: [List Destroyed] a pattern, a window, an optional continuation key answers the matching deletion records with the earliest listing keys, up to the page size, in listing-key order; an empty answer where none match", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-25T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await listDestroyed(rt, inj, "p1", "2026-11-25T09:00:00Z", "2026-12-31T09:00:00Z", undefined);
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, [{ destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-25T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }]);
  assert.equal(r.value.answer.length, 1);
  assert.deepEqual(ws, []);
});

test("case row 309.3: [List Destroyed] a pattern, a window, an optional continuation key answers the matching deletion records with the earliest listing keys, up to the page size, in listing-key order; an empty answer where none match", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-25T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await listDestroyed(rt, inj, "p1", "2026-11-01T00:00:00Z", "2026-11-25T09:00:00Z", undefined);
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, [{ destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }]);
  assert.equal(r.value.answer.length, 1);
  assert.deepEqual(ws, []);
});

test("case row 309.4: [List Destroyed] a pattern, a window, an optional continuation key answers the matching deletion records with the earliest listing keys, up to the page size, in listing-key order; an empty answer where none match", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-25T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await listDestroyed(rt, inj, "p1", "2026-11-01T00:00:00Z", "2026-12-31T09:00:00Z", {"destructionInstant": "2026-11-20T09:00:00Z", "destroyedId": "e2"});
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, [{ destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-25T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }]);
  assert.equal(r.value.answer.length, 1);
  assert.deepEqual(ws, []);
});

test("case row 309.5: [List Destroyed] a pattern, a window, an optional continuation key answers the matching deletion records with the earliest listing keys, up to the page size, in listing-key order; an empty answer where none match", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-25T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await listDestroyed(rt, inj, "p9", "2026-11-01T00:00:00Z", "2026-12-31T09:00:00Z", undefined);
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.equal(r.value.answer.length, 0);
  assert.deepEqual(ws, []);
});

test("case row 310.1: [List Destroyed] a window that ends before the window starts, a blank or malformed window start or window end, a malformed continuation key, or a blank, over-long or non-string pattern answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await listDestroyed(rt, inj, "p1", "2026-11-25T09:00:00Z", "2026-11-20T09:00:00Z", undefined);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 310.2: [List Destroyed] a window that ends before the window starts, a blank or malformed window start or window end, a malformed continuation key, or a blank, over-long or non-string pattern answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await listDestroyed(rt, inj, "p1", "  ", "2026-12-31T09:00:00Z", undefined);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 310.3: [List Destroyed] a window that ends before the window starts, a blank or malformed window start or window end, a malformed continuation key, or a blank, over-long or non-string pattern answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await listDestroyed(rt, inj, "p1", "not an instant", "2026-12-31T09:00:00Z", undefined);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 310.4: [List Destroyed] a window that ends before the window starts, a blank or malformed window start or window end, a malformed continuation key, or a blank, over-long or non-string pattern answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await listDestroyed(rt, inj, "p1", "2026-11-20T09:00:00Z", "  ", undefined);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 310.5: [List Destroyed] a window that ends before the window starts, a blank or malformed window start or window end, a malformed continuation key, or a blank, over-long or non-string pattern answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await listDestroyed(rt, inj, "p1", "2026-11-20T09:00:00Z", "not an instant", undefined);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 310.6: [List Destroyed] a window that ends before the window starts, a blank or malformed window start or window end, a malformed continuation key, or a blank, over-long or non-string pattern answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await listDestroyed(rt, inj, "p1", "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", {"destructionInstant": "not an instant", "destroyedId": "e1"});
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 310.7: [List Destroyed] a window that ends before the window starts, a blank or malformed window start or window end, a malformed continuation key, or a blank, over-long or non-string pattern answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await listDestroyed(rt, inj, "  ", "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", undefined);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 310.8: [List Destroyed] a window that ends before the window starts, a blank or malformed window start or window end, a malformed continuation key, or a blank, over-long or non-string pattern answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await listDestroyed(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", undefined);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 310.9: [List Destroyed] a window that ends before the window starts, a blank or malformed window start or window end, a malformed continuation key, or a blank, over-long or non-string pattern answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: [
      { destroyedId: "e1", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e2", destroyedPattern: "p1", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" },
      { destroyedId: "e1", destroyedPattern: "p2", destructionInstant: "2026-11-20T09:00:00Z", authorityKind: "a authority kind", authorityRef: "a authority reference", actorRef: "a actor reference", keyValues: "a key values" }] };
  const me: any = undefined;
  const r: any = await listDestroyed(rt, inj, "x\udc00", "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", undefined);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});


// -- the property harness: seeded call sequences over an applied store (gen_checks.py) --
const present = (v: any) => v !== undefined && v !== null && !(typeof v === "object" && v.tag === "none");
const val = (v: any) => (v && typeof v === "object" && "tag" in v ? v.value : v);
const firstBad = (xs: any[], bad: (x: any) => boolean) => { const x = xs.find(bad); return x === undefined ? null : JSON.stringify(x).slice(0, 300); };
const mulberry32 = (a: number) => () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const KEY = (v: any) => JSON.stringify([v.destroyedPattern, v.destroyedId]);
const ACTIONS: any = {"Record Destruction": {"fn": "recordDestruction", "inputs": ["destroyed pattern", "destroyed id", "authority kind", "authority ref", "actor ref", "key values"], "pools": {"destroyed pattern": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "destroyed pattern one", "destroyed pattern two", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "destroyed id": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "destroyed id one", "destroyed id two", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "authority kind": {"vals": ["retention-purge", "erasure-request", "retention-purge", "erasure-request", "cleanup", "  ", "x\udc00"], "kinds": []}, "authority ref": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "authority ref one", "authority ref two", "  authority ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "actor ref": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "actor ref one", "actor ref two", "  actor ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "key values": {"vals": ["key values one", "key values two", "  key values one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Read Deletion Record": {"fn": "readDeletionRecord", "inputs": ["destroyed pattern", "destroyed id"], "pools": {"destroyed pattern": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "destroyed pattern one", "destroyed pattern two", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "destroyed id": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "destroyed id one", "destroyed id two", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "List Destroyed": {"fn": "listDestroyed", "inputs": ["destroyed pattern", "window start", "window end", "continuation key"], "pools": {"destroyed pattern": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "destroyed pattern one", "destroyed pattern two", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "window start": {"vals": ["2026-11-20T09:00:00Z", "2026-11-20T09:00:00Z", "2026-11-20T12:00:00Z", "2026-12-31T09:00:00Z", "2026-12-31T09:00:00Z", "  ", "not an instant"], "kinds": []}, "window end": {"vals": ["2026-11-20T09:00:00Z", "2026-11-20T09:00:00Z", "2026-11-20T12:00:00Z", "2026-12-31T09:00:00Z", "2026-12-31T09:00:00Z", "  ", "not an instant"], "kinds": []}, "continuation key": {"vals": [null, null, {"destructionInstant": "2026-11-20T09:00:00Z", "destroyedId": "e1"}, {"destructionInstant": "not an instant", "destroyedId": "e1"}], "kinds": []}}}};
const FNS: any = { "recordDestruction": recordDestruction, "readDeletionRecord": readDeletionRecord, "listDestroyed": listDestroyed };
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
      const fromStore = p.kinds.includes("text-of-store") ? h.records().map((t: any) => t[{"destroyed pattern": "destroyedPattern", "destroyed id": "destroyedId"}[i] ?? "destroyedPattern"]) : [];
      const pool = [...p.vals, ...(p.kinds.includes("key") ? [...keys, ...keys, ...h.deleted] : []), ...fromStore, ...fromStore];
      return pick(pool);
    });
    const inj = { now: new Date(t0 + s * 60000).toISOString().replace(".000Z", "Z"), allocatedDeletionRecordId: `n${next}`,
      deletionRecords: h.records() };
    const r: any = await FNS[a.fn](rt, inj, ...args);
    if (r.tag !== "right") continue;
    if (r.value.writes.some((w: any) => w.tag === "record" && KEY(w.value) === inj.allocatedDeletionRecordId)) next++;
    if (name === null) {
      const before = h.store.get(args[0]);
      const w = r.value.writes.find((w: any) => w.tag === "record");
      h.edits.push({ before, after: w ? w.value : undefined, answer: r.value.answer, input: args[1] });
    }
    for (const w of r.value.writes) {
      if (w.tag === "record") { h.store.set(KEY(w.value), w.value);
        h.versions.set(KEY(w.value), [...(h.versions.get(KEY(w.value)) ?? []), w.value]); }
      else if (w.tag === "takeOut") { h.store.delete(w.value); h.deleted.add(w.value); }
      else h.journal.push(w.value);
    }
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

CHECKS.push((h) => firstBad(h.records(), (t) => !["destroyedPattern", "destroyedId", "destructionInstant", "authorityKind", "authorityRef", "actorRef", "keyValues"].every((f: string) => present(t[f]))));
test("Check 1.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.1: An auditor MUST find destroyed pattern, destroyed id, destruction instant, authority kind, authority reference, actor reference and key values on EVERY deletion record (State 1).
  assert.equal(await property(0), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v) => JSON.stringify(v))).size > 1));
test("Check 1.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.2: An auditor MUST find one set of field values per deletion record across the deletion record's whole life (Invariant 1.1; Execution Contract Generation acceptance 1).
  assert.equal(await property(1), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => vs.length > 1));
test("Check 2.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.1: An auditor MUST find no two deletion records sharing a destroyed pattern and a destroyed id (Invariant 2.1).
  assert.equal(await property(2), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => Object.keys(t).some((k) => !["destroyedPattern", "destroyedId", "destructionInstant", "authorityKind", "authorityRef", "actorRef", "keyValues"].includes(k))));
test("Check 3.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.1: An auditor MUST find no field on any deletion record beside the seven State 1 names (Invariant 3.1, State 4).
  assert.equal(await property(3), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => !rt.inRecognizedKinds(t.authorityKind)));
test("Check 4.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 4.1: An auditor MUST find no deletion record whose authority kind IS NOT IN the recognized kinds (Invariant 4.1).
  assert.equal(await property(4), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => ["destroyedPattern", "destroyedId", "authorityRef", "actorRef"].some((f: string) => rt.isBlank(val(t[f])))));
test("Check 6.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 6.1: An auditor MUST find no deletion record whose destroyed pattern, destroyed id, authority reference or actor reference EQUALS blank (Operation 5, Invariant 1.1, Invariant 4.2, Invariant 4.3).
  assert.equal(await property(5), null);
});

CHECKS.push((h) => (async () => { for (const v of new Set(h.records().map((t: any) => t.destroyedPattern))) { const inj = { now: "2026-11-30T12:00:00Z", deletionRecords: h.records() }; const a: any = await FNS["listDestroyed"](rt, inj, v, "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", null); const b: any = await FNS["listDestroyed"](rt, inj, v, "2026-11-20T09:00:00Z", "2026-12-31T09:00:00Z", null); if (JSON.stringify(a) !== JSON.stringify(b)) return `${v}`; if (a.tag !== "right") return `${v}: refused`; } return null; })());
test("Check 7.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 7.1: An auditor MUST find two [List Destroyed] calls with one destroyed pattern, one window, one continuation key and one page size answering one sequence over one database state (Invariant 5.1).
  assert.equal(await property(6), null);
});
