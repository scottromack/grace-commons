// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/notification.idd by tools/grace/gen_tests.py: two tests for each guard,
// one where it fires and one where it does not, each named by the rule it tests, then one test for
// each world of each case-table row (tools/grace/gen_cases.py), named by the row's line, then a property test
// for each Check over seeded call sequences (tools/grace/gen_checks.py).
// no test of its own, line 198: any terminal transition, notification already terminal answers [Not Pending]; its clauses are the guards' (Operation 9, Invariant 1.2)
// no test of its own, line 199: any terminal transition, id names nothing, or is malformed answers [Not Known]; its clauses are the guards' (Operation 8, Operation 32)
// not the service's: line 200: database refuses answers [Storage Failure], the runtime's arm (Operation 7, Operation 15, Operation 16)
import { test } from "node:test";
import assert from "node:assert/strict";
import { create, deliver, expire, fail, pendingFor, statusOf } from "./notification_service.js";
import { rt } from "./notification-test-runtime.js";

const outcome = (r: any) => r.tag === "left" ? `left:${r.value.tag}` : "right";
const changed = (a: any, b: any) => Object.keys(a).filter((f) => JSON.stringify(a[f]) !== JSON.stringify(b[f])).sort();

test("Operation 4 fires: [Create] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await create(rt, inj, "  ", "a payload")), "left:invalidRequest");
});

test("Operation 4 does not fire: [Create] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await create(rt, inj, "a recipient ref", "a payload")), "right");
});

test("Operation 31 fires: [Create] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await create(rt, inj, "x\udc00", "a payload")), "left:invalidRequest");
});

test("Operation 31 does not fire: [Create] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await create(rt, inj, "a recipient ref", "a payload")), "right");
});

test("String 6 fires: [Create] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await create(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a payload")), "left:invalidRequest");
});

test("String 6 does not fire: [Create] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await create(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a payload")), "right");
});

test("Operation 8 fires: [Deliver] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await deliver(rt, inj, "n9")), "left:notKnown");
});

test("Operation 8 does not fire: [Deliver] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await deliver(rt, inj, "n1")), "right");
});

test("Operation 32 fires: [Deliver] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await deliver(rt, inj, "x\udc00")), "left:notKnown");
});

test("Operation 32 does not fire: [Deliver] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await deliver(rt, inj, "n1")), "right");
});

test("Operation 9 fires: [Deliver] answers notPending", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "delivered" }, deliveredAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await deliver(rt, inj, "n1")), "left:notPending");
});

test("Operation 9 does not fire: [Deliver] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await deliver(rt, inj, "n1")), "right");
});

test("Operation 8 fires: [Fail] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await fail(rt, inj, "n9")), "left:notKnown");
});

test("Operation 8 does not fire: [Fail] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await fail(rt, inj, "n1")), "right");
});

test("Operation 32 fires: [Fail] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await fail(rt, inj, "x\udc00")), "left:notKnown");
});

test("Operation 32 does not fire: [Fail] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await fail(rt, inj, "n1")), "right");
});

test("Operation 9 fires: [Fail] answers notPending", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "delivered" }, deliveredAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await fail(rt, inj, "n1")), "left:notPending");
});

test("Operation 9 does not fire: [Fail] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await fail(rt, inj, "n1")), "right");
});

test("Operation 8 fires: [Expire] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await expire(rt, inj, "n9")), "left:notKnown");
});

test("Operation 8 does not fire: [Expire] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await expire(rt, inj, "n1")), "right");
});

test("Operation 32 fires: [Expire] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await expire(rt, inj, "x\udc00")), "left:notKnown");
});

test("Operation 32 does not fire: [Expire] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await expire(rt, inj, "n1")), "right");
});

test("Operation 9 fires: [Expire] answers notPending", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "delivered" }, deliveredAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await expire(rt, inj, "n1")), "left:notPending");
});

test("Operation 9 does not fire: [Expire] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await expire(rt, inj, "n1")), "right");
});

test("Operation 18 fires: [Status Of] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await statusOf(rt, inj, "n9")), "left:notKnown");
});

test("Operation 18 does not fire: [Status Of] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await statusOf(rt, inj, "n1")), "right");
});

test("Operation 18b fires: [Status Of] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await statusOf(rt, inj, "x\udc00")), "left:notKnown");
});

test("Operation 18b does not fire: [Status Of] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  assert.equal(outcome(await statusOf(rt, inj, "n1")), "right");
});

test("case row 249: [Create] recipient present, database accepts answers notification id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = undefined;
  const r: any = await create(rt, inj, "a recipient ref", "a payload");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, inj.allocatedNotificationId);
  assert.ok(!inj.notifications.some((t: any) => t.notificationId === r.value.answer));
  assert.equal(recs.length, 1);
  assert.deepEqual(recs[0].status, { tag: "pending" });
  assert.equal(recs[0].notificationId, inj.allocatedNotificationId);
});

test("case row 250.1: [Create] blank or malformed recipient, or over the cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = undefined;
  const r: any = await create(rt, inj, "  ", "a payload");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 250.2: [Create] blank or malformed recipient, or over the cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = undefined;
  const r: any = await create(rt, inj, "x\udc00", "a payload");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 250.3: [Create] blank or malformed recipient, or over the cap answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = undefined;
  const r: any = await create(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a payload");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 251.1: [Create] blank payload \u2014 absent, empty or only white space answers notification id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = undefined;
  const r: any = await create(rt, inj, "a recipient ref", "");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, inj.allocatedNotificationId);
  assert.ok(!inj.notifications.some((t: any) => t.notificationId === r.value.answer));
  assert.equal(recs.length, 1);
  assert.equal(recs[0].notificationId, inj.allocatedNotificationId);
  assert.equal(recs[0].recipientRef, "a recipient ref");
  assert.equal(recs[0].payload, "");
});

test("case row 251.2: [Create] blank payload \u2014 absent, empty or only white space answers notification id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = undefined;
  const r: any = await create(rt, inj, "a recipient ref", "  ");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, inj.allocatedNotificationId);
  assert.ok(!inj.notifications.some((t: any) => t.notificationId === r.value.answer));
  assert.equal(recs.length, 1);
  assert.equal(recs[0].notificationId, inj.allocatedNotificationId);
  assert.equal(recs[0].recipientRef, "a recipient ref");
  assert.equal(recs[0].payload, "  ");
});

test("case row 280: [Deliver] notification is pending answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } };
  const r: any = await deliver(rt, inj, "n1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(me.status, { tag: "pending" });
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").status, { tag: "delivered" });
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").deliveredAt, { tag: "given", value: inj.now });
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").notificationId, me.notificationId);
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").recipientRef, me.recipientRef);
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").payload, me.payload);
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").createdAt, me.createdAt);
});

test("case row 302: [Fail] notification is pending answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } };
  const r: any = await fail(rt, inj, "n1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(me.status, { tag: "pending" });
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").status, { tag: "failed" });
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").failedAt, { tag: "given", value: inj.now });
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").notificationId, me.notificationId);
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").recipientRef, me.recipientRef);
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").payload, me.payload);
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").createdAt, me.createdAt);
});

test("case row 325: [Expire] notification is pending, whether or not a delivery attempt was made answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } };
  const r: any = await expire(rt, inj, "n1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(me.status, { tag: "pending" });
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").status, { tag: "expired" });
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").expiredAt, { tag: "given", value: inj.now });
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").notificationId, me.notificationId);
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").recipientRef, me.recipientRef);
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").payload, me.payload);
  assert.deepEqual(recs.find((x: any) => x.notificationId === "n1").createdAt, me.createdAt);
});

test("case row 349: [Status Of] id names a notification answers its stored fields", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } };
  const r: any = await statusOf(rt, inj, "n1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } });
  assert.deepEqual(ws, []);
});

test("case row 350.1: [Status Of] id names nothing, or is malformed answers not-known", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = undefined;
  const r: any = await statusOf(rt, inj, "n9");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 350.2: [Status Of] id names nothing, or is malformed answers not-known", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = undefined;
  const r: any = await statusOf(rt, inj, "x\udc00");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 374: [Pending For] recipient has pending notifications answers their ids, in Execution Contract Read 5's order", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-25T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = undefined;
  const r: any = await pendingFor(rt, inj, "a recipient reference");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, ["n2", "n3", "n1"]);
  assert.deepEqual(ws, []);
});

test("case row 375.1: [Pending For] recipient has none, or only terminal ones answers empty list", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = undefined;
  const r: any = await pendingFor(rt, inj, "a recipient reference nobody");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});

test("case row 375.2: [Pending For] recipient has none, or only terminal ones answers empty list", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "delivered" }, deliveredAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "failed" }, deliveredAt: { tag: "none" }, failedAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "expired" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = undefined;
  const r: any = await pendingFor(rt, inj, "a recipient reference");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});

test("case row 376.1: [Pending For] malformed, over-length or blank recipient answers empty list", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = undefined;
  const r: any = await pendingFor(rt, inj, "x\udc00");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});

test("case row 376.2: [Pending For] malformed, over-length or blank recipient answers empty list", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = undefined;
  const r: any = await pendingFor(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});

test("case row 376.3: [Pending For] malformed, over-length or blank recipient answers empty list", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedNotificationId: "n4", notifications: [
      { notificationId: "n1", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n2", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } },
      { notificationId: "n3", recipientRef: "a recipient reference", payload: "a payload", createdAt: "2026-11-20T09:00:00Z", status: { tag: "pending" }, deliveredAt: { tag: "none" }, failedAt: { tag: "none" }, expiredAt: { tag: "none" } }] };
  const me: any = undefined;
  const r: any = await pendingFor(rt, inj, "  ");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});


// -- the property harness: seeded call sequences over an applied store (gen_checks.py) --
const present = (v: any) => v !== undefined && v !== null && !(typeof v === "object" && v.tag === "none");
const val = (v: any) => (v && typeof v === "object" && "tag" in v ? v.value : v);
const firstBad = (xs: any[], bad: (x: any) => boolean) => { const x = xs.find(bad); return x === undefined ? null : JSON.stringify(x).slice(0, 300); };
const mulberry32 = (a: number) => () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const ACTIONS: any = {"Create": {"fn": "create", "inputs": ["recipient ref", "payload"], "pools": {"recipient ref": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "recipient ref one", "recipient ref two", "  recipient ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "payload": {"vals": ["payload one", "payload two", "  payload one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Deliver": {"fn": "deliver", "inputs": ["notification id"], "pools": {"notification id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}, "Fail": {"fn": "fail", "inputs": ["notification id"], "pools": {"notification id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}, "Expire": {"fn": "expire", "inputs": ["notification id"], "pools": {"notification id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}, "Status Of": {"fn": "statusOf", "inputs": ["notification id"], "pools": {"notification id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}, "Pending For": {"fn": "pendingFor", "inputs": ["recipient ref"], "pools": {"recipient ref": {"vals": ["recipient ref one", "recipient ref two", "  recipient ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}};
const FNS: any = { "create": create, "deliver": deliver, "fail": fail, "expire": expire, "statusOf": statusOf, "pendingFor": pendingFor };
class History {
  store = new Map<string, any>(); versions = new Map<string, any[]>(); deleted = new Set<string>();
  edits: any[] = []; journal: any[] = []; creates = new Map<string, number>(); snaps: any[] = [];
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
      const fromStore = p.kinds.includes("text-of-store") ? h.records().map((t: any) => t.notificationId) : [];
      const pool = [...p.vals, ...(p.kinds.includes("key") ? [...keys, ...keys, ...h.deleted] : []), ...fromStore, ...fromStore];
      return pick(pool);
    });
    const inj = { now: new Date(t0 + s * 60000).toISOString().replace(".000Z", "Z"), allocatedNotificationId: `n${next}`,
      notifications: h.records() };
    const r: any = await FNS[a.fn](rt, inj, ...args);
    if (r.tag !== "right") continue;
    if (name === "Create") for (const w of r.value.writes) if (w.tag === "record") {
      const k = w.value.notificationId; h.creates.set(k, (h.creates.get(k) ?? 0) + 1 + (h.versions.has(k) || h.deleted.has(k) ? 1 : 0)); }
    if (r.value.writes.some((w: any) => w.tag === "record" && w.value.notificationId === inj.allocatedNotificationId)) next++;
    if (name === null) {
      const before = h.store.get(args[0]);
      const w = r.value.writes.find((w: any) => w.tag === "record");
      h.edits.push({ before, after: w ? w.value : undefined, answer: r.value.answer, input: args[1] });
    }
    for (const w of r.value.writes) {
      if (w.tag === "record") { h.store.set(w.value.notificationId, w.value);
        h.versions.set(w.value.notificationId, [...(h.versions.get(w.value.notificationId) ?? []), w.value]); }
      else if (w.tag === "takeOut") { h.store.delete(w.value); h.deleted.add(w.value); }
      else h.journal.push(w.value);
    }
    h.snaps.push({ now: inj.now, records: h.records() });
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

CHECKS.push((h) => firstBad(h.records(), (t) => !(present(t.notificationId) && present(t.recipientRef) && present(t.payload) && present(t.createdAt) && present(t.status))));
test("Check 1.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.1: An auditor MUST read EVERY notification's notification id, recipient reference, payload, creation instant and status from the database (State 2).
  assert.equal(await property(0), null);
});

CHECKS.push((h) => firstBad(h.snaps, (s) => { const at = rt.instantKey(s.now); const want = h.records().filter((t: any) => rt.instantKey(val(t.createdAt)) <= at && ["deliveredAt", "failedAt", "expiredAt"].every((f: string) => !present(t[f]) || at < rt.instantKey(val(t[f])))).map((t: any) => t.notificationId).sort(); const got = s.records.filter((t: any) => t.status.tag === "pending").map((t: any) => t.notificationId).sort(); return JSON.stringify(want) !== JSON.stringify(got); }));
test("Check 2.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.1: An auditor MUST reconstruct whether a notification is pending at an instant from creation instant and the terminal stamp (State 6, Invariant 2.4, Invariant 3.1).
  assert.equal(await property(1), null);
});

// no test of its own: Check 2.2, a rule on how an auditor reads (An auditor MUST read the reconstruction as deterministic on stored fields (Invariant 1.1, Invariant 1.2).)

// no test of its own: Check 2.3, a rule on how an auditor reads (An auditor MUST read the reconstruction's wall-clock truth as best-effort (Invariant 8.1 through 8.3, Execution Contract Logic confinement 7).)

CHECKS.push((h) => firstBad(h.records(), (t: any) => t.status.tag !== "pending" && ["deliveredAt", "failedAt", "expiredAt"].filter((f: string) => present(t[f])).length !== 1));
test("Check 3.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.1: An auditor MUST find EVERY notification whose status DOES NOT EQUAL pending carrying EXACTLY ONE terminal stamp (Invariant 3.1).
  assert.equal(await property(2), null);
});

CHECKS.push((h) => firstBad(h.records(), (t: any) => t.status.tag === "pending" && ["deliveredAt", "failedAt", "expiredAt"].filter((f: string) => present(t[f])).length > 0));
test("Check 3.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.2: An auditor MUST find no pending notification carrying a terminal stamp (State 6).
  assert.equal(await property(3), null);
});

CHECKS.push((h) => firstBad(h.records(), (t: any) => ["deliveredAt", "failedAt", "expiredAt"].filter((f: string) => present(t[f])).some((f: string) => ({"deliveredAt": "delivered", "failedAt": "failed", "expiredAt": "expired"} as any)[f] !== t.status.tag)));
test("Check 4.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 4.1: An auditor MUST find EVERY terminal stamp matching the notification's status (Invariant 4.2, Invariant 4.4, Invariant 4.6).
  assert.equal(await property(4), null);
});

CHECKS.push((h) => firstBad(h.snaps.slice(1).map((b, i) => [h.snaps[i], b]), ([a, b]) => a.records.some((t: any) => !b.records.some((u: any) => u.notificationId === t.notificationId))));
test("Check 5.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 5.1: An auditor MUST find the notification set never shrinking across the notifications' committed versions (Invariant 9.1, Invariant 9.2; Execution Contract Generation acceptance 1).
  assert.equal(await property(5), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => vs.some((v: any) => !(present(v.notificationId) && present(v.recipientRef) && present(v.payload) && present(v.createdAt) && present(v.status)))));
test("Check 5.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 5.2: An auditor MUST find EVERY notification carrying notification id, recipient reference, payload, creation instant and status in each of the notification's committed versions (Invariant 9.3).
  assert.equal(await property(6), null);
});

CHECKS.push((h) => firstBad([...h.creates.entries()], ([, n]) => n > 1));
test("Check 6.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 6.2: An auditor MUST find no two notifications sharing a notification id (Invariant 6.1).
  assert.equal(await property(7), null);
});

// no test of its own: Check 6.3, held by the key, the store keeping each notification's versions under its notification id (Identity 1), so no call sequence can give one record two (An auditor MUST find EVERY notification carrying one notification id across the notification's committed versions (Invariant 1.1, Invariant 5.1).)
