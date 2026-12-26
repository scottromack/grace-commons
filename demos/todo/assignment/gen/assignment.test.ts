// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/assignment.idd by tools/grace/gen_tests.py: two tests for each guard,
// one where it fires and one where it does not, each named by the rule it tests, then one test for
// each world of each case-table row (tools/grace/gen_cases.py), named by the row's line, then a property test
// for each Check over seeded call sequences (tools/grace/gen_checks.py).
// no test of its own, line 141: any call, its read of the assignment records fails answers `state-unavailable`; its clauses are the guards' (Execution Contract Read 1, Execution Contract Read 3)
// not the service's: line 143: the journal refuses the append of Operation 40, Operation 53 or Operation 69 answers [Storage Failure], the runtime's arm (Execution Contract Database 1, Execution Contract Partial failure 1)
// not the service's: line 203: database refuses the write answers [Storage Failure], the runtime's arm (Operation 7)
// not the service's: line 242: database refuses the write answers [Storage Failure], the runtime's arm (Operation 13)
// not the service's: line 270: the task has an active assignment, the database refuses the write answers [Storage Failure], the runtime's arm (Execution Contract Read 4, Execution Contract Database 1)
// not the service's: line 299: the task's active assignment carries the call's assignee reference, the database refuses the write answers [Storage Failure], the runtime's arm (Execution Contract Read 4, Execution Contract Database 1)
// not the service's: line 345: either write refused answers [Storage Failure], the runtime's arm (Operation 22)
// not the service's: line 375: either write refused answers [Storage Failure], the runtime's arm (Operation 63)
import { test } from "node:test";
import assert from "node:assert/strict";
import { activeFor, assign, historyFor, readAssignment, reassign, reassignForTask, recall, recallForTask, release } from "./assignment_service.js";
import { rt } from "./assignment-test-runtime.js";

const outcome = (r: any) => r.tag === "left" ? `left:${r.value.tag}` : "right";
const changed = (a: any, b: any) => Object.keys(a).filter((f) => JSON.stringify(a[f]) !== JSON.stringify(b[f])).sort();

test("Operation 4 fires: [Assign] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await assign(rt, inj, "  ", "a assignee ref")), "left:invalidRequest");
});

test("Operation 4 does not fire: [Assign] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await assign(rt, inj, "a task ref", "a assignee ref")), "right");
});

test("Operation 5 fires: [Assign] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await assign(rt, inj, "a task ref", "  ")), "left:invalidRequest");
});

test("Operation 5 does not fire: [Assign] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await assign(rt, inj, "a task ref", "a assignee ref")), "right");
});

test("Execution Contract Input 3 fires (1 of 2): [Assign] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await assign(rt, inj, "x\udc00", "a assignee ref")), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (2 of 2): [Assign] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await assign(rt, inj, "a task ref", "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Assign] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await assign(rt, inj, "a task ref", "a assignee ref")), "right");
});

test("Operation 6 fires: [Assign] answers alreadyAssigned", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await assign(rt, inj, "a task reference a1", "a assignee ref")), "left:alreadyAssigned");
});

test("Operation 6 does not fire: [Assign] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await assign(rt, inj, "a task reference a9", "a assignee ref")), "right");
});

test("Operation 8 fires: [Recall] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await recall(rt, inj, "a9")), "left:notKnown");
});

test("Operation 8 does not fire: [Recall] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await recall(rt, inj, "a1")), "right");
});

test("Operation 9 fires: [Recall] answers notActive", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await recall(rt, inj, "a1")), "left:notActive");
});

test("Operation 9 does not fire: [Recall] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await recall(rt, inj, "a1")), "right");
});

test("Operation 10 fires: [Recall] answers notActive", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "transferred" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await recall(rt, inj, "a1")), "left:notActive");
});

test("Operation 10 does not fire: [Recall] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await recall(rt, inj, "a1")), "right");
});

test("Operation 64 fires: [Release] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await release(rt, inj, "  ", "a assignee ref")), "left:invalidRequest");
});

test("Operation 64 does not fire: [Release] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await release(rt, inj, "a task ref", "a assignee ref")), "right");
});

test("Operation 65 fires: [Release] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await release(rt, inj, "a task ref", "  ")), "left:invalidRequest");
});

test("Operation 65 does not fire: [Release] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await release(rt, inj, "a task ref", "a assignee ref")), "right");
});

test("Execution Contract Input 3 fires (1 of 2): [Release] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await release(rt, inj, "x\udc00", "a assignee ref")), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (2 of 2): [Release] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await release(rt, inj, "a task ref", "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Release] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await release(rt, inj, "a task ref", "a assignee ref")), "right");
});

test("Operation 66 fires: [Release] answers notHeld", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await release(rt, inj, "a task reference a1", "a assignee reference a9")), "left:notHeld");
});

test("Operation 66 does not fire: [Release] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await release(rt, inj, "a task reference a1", "a assignee reference")), "right");
});

test("Operation 14 fires: [Reassign] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassign(rt, inj, "a9", "a new assignee ref")), "left:notKnown");
});

test("Operation 14 does not fire: [Reassign] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassign(rt, inj, "a1", "a new assignee ref")), "right");
});

test("Operation 15 fires: [Reassign] answers notActive", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassign(rt, inj, "a1", "a new assignee ref")), "left:notActive");
});

test("Operation 15 does not fire: [Reassign] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassign(rt, inj, "a1", "a new assignee ref")), "right");
});

test("Operation 16 fires: [Reassign] answers notActive", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "transferred" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassign(rt, inj, "a1", "a new assignee ref")), "left:notActive");
});

test("Operation 16 does not fire: [Reassign] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassign(rt, inj, "a1", "a new assignee ref")), "right");
});

test("Operation 17 fires: [Reassign] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassign(rt, inj, "a1", "  ")), "left:invalidRequest");
});

test("Operation 17 does not fire: [Reassign] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassign(rt, inj, "a1", "a new assignee ref")), "right");
});

test("Execution Contract Input 3 fires (1 of 2) (on the assignment id: notKnown answers first): [Reassign] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassign(rt, inj, "x\udc00", "a new assignee ref")), "left:notKnown");
});

test("Execution Contract Input 3 fires (2 of 2): [Reassign] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassign(rt, inj, "a1", "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Reassign] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassign(rt, inj, "a1", "a new assignee ref")), "right");
});

test("Operation 57 fires: [Reassign For Task] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassignForTask(rt, inj, "a task reference a9", "a new assignee ref")), "left:notKnown");
});

test("Operation 57 does not fire: [Reassign For Task] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassignForTask(rt, inj, "a task reference a1", "a new assignee ref")), "right");
});

test("Operation 58 fires: [Reassign For Task] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassignForTask(rt, inj, "a task reference a1", "  ")), "left:invalidRequest");
});

test("Operation 58 does not fire: [Reassign For Task] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassignForTask(rt, inj, "a task reference a1", "a new assignee ref")), "right");
});

test("Execution Contract Input 3 fires (1 of 2) (on the task ref: notKnown answers first): [Reassign For Task] answers notKnown", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassignForTask(rt, inj, "x\udc00", "a new assignee ref")), "left:notKnown");
});

test("Execution Contract Input 3 fires (2 of 2): [Reassign For Task] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassignForTask(rt, inj, "a task reference a1", "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Reassign For Task] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  assert.equal(outcome(await reassignForTask(rt, inj, "a task reference a1", "a new assignee ref")), "right");
});

test("case row 140: [Recall] id names nothing answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await recall(rt, inj, "a9");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 140: [Reassign] id names nothing answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await reassign(rt, inj, "a9", "a new assignee ref");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 142: [Assign] the database accepts answers the call's answer", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await assign(rt, inj, "a task ref", "a assignee ref");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(appends.length, 1);
});

test("case row 142: [Recall] the database accepts answers the call's answer", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await recall(rt, inj, "a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(appends.length, 1);
});

test("case row 142: [Reassign] the database accepts answers the call's answer", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await reassign(rt, inj, "a1", "a new assignee ref");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(appends.length, 1);
});

test("case row 142: [Reassign For Task] the database accepts answers the call's answer", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await reassignForTask(rt, inj, "a task reference a1", "a new assignee ref");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(appends.length, 1);
});

test("case row 200: [Assign] refs present, task unassigned, database accepts answers assignment id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await assign(rt, inj, "a task reference a1", "a assignee ref");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, inj.allocatedAssignmentId);
  assert.ok(!inj.assignments.some((t: any) => t.assignmentId === r.value.answer));
  assert.equal(recs.length, 1);
  assert.deepEqual(recs[0].status, { tag: "active" });
  assert.equal(recs[0].assignmentId, inj.allocatedAssignmentId);
});

test("case row 201.1: [Assign] blank task reference or assignee reference answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await assign(rt, inj, "  ", "a assignee ref");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 201.2: [Assign] blank task reference or assignee reference answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await assign(rt, inj, "a task ref", "  ");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 202: [Assign] task already has an active assignment answers [Already Assigned]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await assign(rt, inj, "a task reference a1", "a assignee ref");
  assert.equal(outcome(r), "left:alreadyAssigned");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 240: [Recall] assignment is active answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await recall(rt, inj, "a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(me.status, { tag: "active" });
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").status, { tag: "recalled" });
  { const after = [...inj.assignments.filter((x: any) => !recs.some((y: any) => y.assignmentId === x.assignmentId)), ...recs];
    assert.ok(!after.some((x: any) => x.taskRef === me.taskRef && x.status.tag === "active")); }
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").assignmentId, me.assignmentId);
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").taskRef, me.taskRef);
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").assigneeRef, me.assigneeRef);
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").assignedAt, me.assignedAt);
});

test("case row 241.1: [Recall] assignment is recalled or transferred answers [Not Active]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a1" };
  const r: any = await recall(rt, inj, "a1");
  assert.equal(outcome(r), "left:notActive");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 241.2: [Recall] assignment is recalled or transferred answers [Not Active]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "transferred" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "transferred" }, assignmentId: "a1" };
  const r: any = await recall(rt, inj, "a1");
  assert.equal(outcome(r), "left:notActive");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 268: [Recall For Task] the task has an active assignment answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await recallForTask(rt, inj, "a task reference a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(me.status, { tag: "active" });
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").status, { tag: "recalled" });
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").recalledAt, { tag: "given", value: inj.now });
  { const after = [...inj.assignments.filter((x: any) => !recs.some((y: any) => y.assignmentId === x.assignmentId)), ...recs];
    assert.ok(!after.some((x: any) => x.taskRef === "a task reference a1" && x.status.tag === "active")); }
  assert.equal(appends.length, 1);
});

test("case row 269: [Recall For Task] the task has no active assignment answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await recallForTask(rt, inj, "a task reference a1");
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

test("case row 295: [Release] the task's active assignment carries the call's assignee reference answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await release(rt, inj, "a task reference a1", "a assignee reference");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(me.status, { tag: "active" });
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").status, { tag: "recalled" });
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").recalledAt, { tag: "given", value: inj.now });
  { const after = [...inj.assignments.filter((x: any) => !recs.some((y: any) => y.assignmentId === x.assignmentId)), ...recs];
    assert.ok(!after.some((x: any) => x.taskRef === "a task reference a1" && x.status.tag === "active")); }
  assert.equal(appends.length, 1);
});

test("case row 296.1: [Release] blank task reference or assignee reference answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await release(rt, inj, "  ", "a assignee ref");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 296.2: [Release] blank task reference or assignee reference answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await release(rt, inj, "a task ref", "  ");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 297: [Release] the task's active assignment carries another assignee reference answers [Not Held]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await release(rt, inj, "a task reference a1", "a assignee reference a9");
  assert.equal(outcome(r), "left:notHeld");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 298: [Release] the task has no active assignment answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await release(rt, inj, "a task reference a1", "a assignee ref");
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

test("case row 342: [Reassign] assignment active, new assignee reference present, database accepts answers the new assignment id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await reassign(rt, inj, "a1", "a new assignee ref");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, inj.allocatedAssignmentId);
  assert.ok(!inj.assignments.some((t: any) => t.assignmentId === r.value.answer));
  assert.ok(recs.find((x: any) => x.assignmentId === "a1"));
  assert.deepEqual(me.status, { tag: "active" });
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").status, { tag: "transferred" });
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").assignmentId, me.assignmentId);
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").taskRef, me.taskRef);
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").assigneeRef, me.assigneeRef);
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").assignedAt, me.assignedAt);
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").transferredAt, { tag: "given", value: inj.now });
  { const nw = recs.find((x: any) => x.assignmentId === inj.allocatedAssignmentId);
    assert.ok(nw);
    assert.deepEqual(nw.status, { tag: "active" });
    assert.equal(nw.taskRef, me.taskRef);
    assert.equal(nw.assigneeRef, "a new assignee ref");
    assert.equal(nw.assignedAt, inj.now); }
});

test("case row 343: [Reassign] blank new assignee reference answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await reassign(rt, inj, "a1", "  ");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 344.1: [Reassign] assignment is recalled or transferred answers [Not Active]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a1" };
  const r: any = await reassign(rt, inj, "a1", "a new assignee ref");
  assert.equal(outcome(r), "left:notActive");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 344.2: [Reassign] assignment is recalled or transferred answers [Not Active]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "transferred" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "transferred" }, assignmentId: "a1" };
  const r: any = await reassign(rt, inj, "a1", "a new assignee ref");
  assert.equal(outcome(r), "left:notActive");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 372: [Reassign For Task] the task has an active assignment, new assignee reference present, database accepts answers the new assignment id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await reassignForTask(rt, inj, "a task reference a1", "a new assignee ref");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, inj.allocatedAssignmentId);
  assert.ok(!inj.assignments.some((t: any) => t.assignmentId === r.value.answer));
  assert.ok(recs.find((x: any) => x.assignmentId === "a1"));
  assert.deepEqual(me.status, { tag: "active" });
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").status, { tag: "transferred" });
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").assignmentId, me.assignmentId);
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").taskRef, me.taskRef);
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").assigneeRef, me.assigneeRef);
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").assignedAt, me.assignedAt);
  assert.deepEqual(recs.find((x: any) => x.assignmentId === "a1").transferredAt, { tag: "given", value: inj.now });
  { const nw = recs.find((x: any) => x.assignmentId === inj.allocatedAssignmentId);
    assert.ok(nw);
    assert.deepEqual(nw.status, { tag: "active" });
    assert.equal(nw.taskRef, me.taskRef);
    assert.equal(nw.assigneeRef, "a new assignee ref");
    assert.equal(nw.assignedAt, inj.now); }
});

test("case row 373.1: [Reassign For Task] the task has no active assignment, a blank task reference included answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await reassignForTask(rt, inj, "a task reference a1", "a new assignee ref");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 373.2: [Reassign For Task] the task has no active assignment, a blank task reference included answers [Not Known]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await reassignForTask(rt, inj, "  ", "a new assignee ref");
  assert.equal(outcome(r), "left:notKnown");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 374: [Reassign For Task] blank new assignee reference answers [Invalid Request]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await reassignForTask(rt, inj, "a task reference a1", "  ");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 396: [Active For] task has an active assignment answers that assignment", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await activeFor(rt, inj, "a task reference a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "assignment", value: { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" } });
  assert.deepEqual(ws, []);
});

test("case row 397: [Active For] task is unassigned answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await activeFor(rt, inj, "a task reference a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 423: [History For] any task reference answers every assignment for the task, by assignment instant, earliest first, two sharing one by recording commit", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-25T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "transferred" }, assignmentId: "a2" },
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-25T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-25T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await historyFor(rt, inj, "a task reference a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, [inj.assignments[1], inj.assignments[0], inj.assignments[2]]);
  assert.deepEqual(ws, []);
});

test("case row 444.1: [Read Assignment] an assignment carries the id, in any status answers that assignment", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" };
  const r: any = await readAssignment(rt, inj, "a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "assignment", value: { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" } });
  assert.deepEqual(ws, []);
});

test("case row 444.2: [Read Assignment] an assignment carries the id, in any status answers that assignment", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a1" };
  const r: any = await readAssignment(rt, inj, "a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "assignment", value: { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, transferredAt: { tag: "none" }, status: { tag: "recalled" }, assignmentId: "a1" } });
  assert.deepEqual(ws, []);
});

test("case row 444.3: [Read Assignment] an assignment carries the id, in any status answers that assignment", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "transferred" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "transferred" }, assignmentId: "a1" };
  const r: any = await readAssignment(rt, inj, "a1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "assignment", value: { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "given", value: "2026-11-25T09:00:00Z" }, status: { tag: "transferred" }, assignmentId: "a1" } });
  assert.deepEqual(ws, []);
});

test("case row 445.1: [Read Assignment] no assignment carries the id, a blank or malformed one included answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await readAssignment(rt, inj, "a9");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 445.2: [Read Assignment] no assignment carries the id, a blank or malformed one included answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await readAssignment(rt, inj, "  ");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 445.3: [Read Assignment] no assignment carries the id, a blank or malformed one included answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedAssignmentId: "a4", assignments: [
      { taskRef: "a task reference a1", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a1" },
      { taskRef: "a task reference a2", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a2" },
      { taskRef: "a task reference a3", assigneeRef: "a assignee reference", assignedAt: "2026-11-20T09:00:00Z", recalledAt: { tag: "none" }, transferredAt: { tag: "none" }, status: { tag: "active" }, assignmentId: "a3" }] };
  const me: any = undefined;
  const r: any = await readAssignment(rt, inj, "x\udc00");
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
const ACTIONS: any = {"Assign": {"fn": "assign", "inputs": ["task ref", "assignee ref"], "pools": {"task ref": {"vals": ["task ref one", "task ref two", "  task ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "assignee ref": {"vals": ["assignee ref one", "assignee ref two", "  assignee ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Recall": {"fn": "recall", "inputs": ["assignment id"], "pools": {"assignment id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}, "Recall For Task": {"fn": "recallForTask", "inputs": ["task ref"], "pools": {"task ref": {"vals": ["task ref one", "task ref two", "  task ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Release": {"fn": "release", "inputs": ["task ref", "assignee ref"], "pools": {"task ref": {"vals": ["task ref one", "task ref two", "  task ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "assignee ref": {"vals": ["assignee ref one", "assignee ref two", "  assignee ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Reassign": {"fn": "reassign", "inputs": ["assignment id", "new assignee ref"], "pools": {"assignment id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}, "new assignee ref": {"vals": ["new assignee ref one", "new assignee ref two", "  new assignee ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Reassign For Task": {"fn": "reassignForTask", "inputs": ["task ref", "new assignee ref"], "pools": {"task ref": {"vals": ["task ref one", "task ref two", "  task ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "new assignee ref": {"vals": ["new assignee ref one", "new assignee ref two", "  new assignee ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Active For": {"fn": "activeFor", "inputs": ["task ref"], "pools": {"task ref": {"vals": ["task ref one", "task ref two", "  task ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "History For": {"fn": "historyFor", "inputs": ["task ref"], "pools": {"task ref": {"vals": ["task ref one", "task ref two", "  task ref one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Read Assignment": {"fn": "readAssignment", "inputs": ["assignment id"], "pools": {"assignment id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}};
const FNS: any = { "assign": assign, "recall": recall, "recallForTask": recallForTask, "release": release, "reassign": reassign, "reassignForTask": reassignForTask, "activeFor": activeFor, "historyFor": historyFor, "readAssignment": readAssignment };
class History {
  store = new Map<string, any>(); versions = new Map<string, any[]>(); deleted = new Set<string>();
  edits: any[] = []; journal: any[] = []; calls: any[] = []; order: any[] = []; writes = 0; rows = new Map<string, Map<string, any>>();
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
      const fromStore = p.kinds.includes("text-of-store") ? h.records().map((t: any) => t.assignmentId) : [];
      const pool = [...p.vals, ...(p.kinds.includes("key") ? [...keys, ...keys, ...h.deleted] : []), ...fromStore, ...fromStore];
      return bytesOf(pick(pool));
    });
    const inj = { now: new Date(t0 + s * 60000).toISOString().replace(".000Z", "Z"), allocatedAssignmentId: `n${next}`,
      assignments: h.records() };
    const r: any = await FNS[a.fn](rt, inj, ...args);
    h.calls.push({ name, args, seam: {  }, before: h.records(), writes: h.writes, out: r });
    if (r.tag !== "right") continue;
    if (r.value.writes.some((w: any) => w.tag === "record" && w.value.assignmentId === inj.allocatedAssignmentId)) next++;
    if (name === null) {
      const before = h.store.get(args[0]);
      const w = r.value.writes.find((w: any) => w.tag === "record");
      h.edits.push({ before, after: w ? w.value : undefined, answer: r.value.answer, input: args[1] });
    }
    for (const w of r.value.writes) {
      if (w.tag === "record") { h.store.set(w.value.assignmentId, w.value);
        h.versions.set(w.value.assignmentId, [...(h.versions.get(w.value.assignmentId) ?? []), w.value]); h.order.push(w.value); h.writes++; }
      else if (w.tag === "takeOut") { h.store.delete(w.value); h.deleted.add(w.value); }
      else if (ROWS[w.tag]) { const m = h.rows.get(w.tag) ?? new Map<string, any>(); m.set(JSON.stringify(w.value[ROWS[w.tag]]), w.value); h.rows.set(w.tag, m); }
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

CHECKS.push((h) => firstBad([...new Set(h.records().map((t: any) => t.taskRef))], (v) => h.records().filter((t: any) => t.taskRef === v && t.status.tag === "active").length > 1));
test("Check 1.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.1: An auditor MUST find no task reference carrying two active assignments (Invariant 1.1).
  assert.equal(await property(0), null);
});

CHECKS.push((h) => firstBad([...new Set(h.records().map((t: any) => t.taskRef))], (v) => { const chain = h.records().filter((t: any) => t.taskRef === v).sort((a: any, b: any) => rt.instantKey(a.assignedAt) < rt.instantKey(b.assignedAt) ? -1 : rt.instantKey(a.assignedAt) > rt.instantKey(b.assignedAt) ? 1 : 0); const held = h.calls.filter((c: any) => c.out.tag === "right" && ((c.name === "Assign" && c.args[0] === v) || (c.name === "Reassign" && c.before.find((b: any) => b.assignmentId === c.args[0])?.taskRef === v) || (c.name === "Reassign For Task" && c.args[0] === v))).map((c: any) => c.args[({ "Assign": 1, "Reassign": 1, "Reassign For Task": 1 } as any)[c.name]]); return JSON.stringify(held) !== JSON.stringify(chain.map((t: any) => t.assigneeRef)) || chain.slice(0, -1).some((t: any) => t.status.tag === "active") || chain.some((t: any) => !present(t.assignedAt) || (({"recalled": "recalledAt", "transferred": "transferredAt"} as any)[t.status.tag] && !present(t[({"recalled": "recalledAt", "transferred": "transferredAt"} as any)[t.status.tag]]))); }));
test("Check 2.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.1: An auditor MUST reconstruct a task's chain of responsibility from the assignments carrying the task reference, ordered by assignment instant, earliest first, and then by recording commit (Invariant 9.1, Invariant 9.2, State 3, State 4).
  assert.equal(await property(1), null);
});

CHECKS.push((h) => firstBad(h.calls.slice(-1).filter((c: any) => c.out.tag === "right" && (c.name === "Recall" || c.name === "Recall For Task" || c.name === "Release")), (c: any) => { const v = c.name === "Recall" ? c.before.find((b: any) => b.assignmentId === c.args[0])?.taskRef : c.name === "Recall For Task" ? c.args[0] : c.args[0]; return h.records().some((t: any) => t.taskRef === v && t.status.tag === "active"); }));
test("Check 2.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.2: An auditor MUST read a recalled assignment as the recalling call leaving the task reference with no active assignment (Operation 12).
  assert.equal(await property(2), null);
});

CHECKS.push((h) => firstBad(h.calls.filter((c: any) => c.name === "Reassign" && c.out.tag === "right"), (c: any) => { const ws = c.out.value.writes.filter((w: any) => w.tag === "record").map((w: any) => w.value); const old = ws.find((x: any) => x.assignmentId === c.args[0]); const nw = ws.filter((x: any) => x.assignmentId !== c.args[0]); return !old || old.status.tag !== "transferred" || nw.length !== 1 || nw[0].taskRef !== old.taskRef || nw[0].status.tag !== "active" || JSON.stringify(val(old.transferredAt)) !== JSON.stringify(nw[0].assignedAt) || c.out.value.answer !== nw[0].assignmentId; }));
test("Check 2.3 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.3: An auditor MUST read a transferred assignment as handed on to the assignment the transferring call recorded for the same task reference (Operation 18, Operation 19, Invariant 7.2).
  assert.equal(await property(3), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => vs.some((v: any, i: number) => i > 0 && ["recalled", "transferred"].includes(vs[i - 1].status.tag) && v.status.tag !== vs[i - 1].status.tag)));
test("Check 3.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.1: An auditor MUST find no assignment whose status moved out of a terminal status (Invariant 3.2, Invariant 4.1, Invariant 4.2).
  assert.equal(await property(4), null);
});

CHECKS.push((h) => firstBad(h.records(), (t: any) => ["recalledAt", "transferredAt"].some((f: string) => present(t[f]) && rt.instantKey(val(t[f])) < rt.instantKey(val(t.assignedAt)))));
test("Check 4.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 4.1: An auditor MUST find no assignment carrying an instant that PRECEDES the assignment's assignment instant (Invariant 8.1, Invariant 8.2).
  assert.equal(await property(5), null);
});

CHECKS.push((h) => firstBad(h.calls.filter((c: any) => c.out.tag === "right" && ["Assign", "Reassign"].includes(c.name)), (c: any) => { const a = c.name === "Reassign" ? c.args[0] : undefined; return c.out.value.writes.some((w: any) => w.tag === "record" && w.value.assignmentId !== a && c.before.some((b: any) => b.assignmentId === w.value.assignmentId)); }));
test("Check 6.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 6.1: An auditor MUST find no assignment id carried by two assignments (Invariant 6.1).
  assert.equal(await property(6), null);
});
