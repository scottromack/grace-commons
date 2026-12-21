// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/ordering.idd by tools/grace/gen_tests.py: two tests for each guard,
// one where it fires and one where it does not, each named by the rule it tests, then one test for
// each world of each case-table row (tools/grace/gen_cases.py), named by the row's line, then a property test
// for each Check over seeded call sequences (tools/grace/gen_checks.py).
// no test of its own, line 112: a writing action, an input the page declares no type for is no string answers invalid-request; its clauses are the guards' (Execution Contract Input 3)
// no test of its own, line 113: a writing action, sequence key or item id blank answers [Invalid Id]; its clauses are the guards' (Operation 1)
// not the service's: line 114: database refuses the write answers [Storage Failure], the runtime's arm (Execution Contract Read 4)
// not the service's: line 115: its read of the database fails answers `state-unavailable`, the runtime's arm (Execution Contract Read 1, Execution Contract Read 3)
// no test of its own, line 117: any call, more than one refusal applies answers the refusal listed first on the action's refuses line; its clauses are the guards' (Execution Contract Refusal 1)
import { test } from "node:test";
import assert from "node:assert/strict";
import { moveItem, placeItem, readOrder, removeItem, removeItemEverywhere, removeListSequence } from "./ordering_service.js";
import { rt } from "./ordering-test-runtime.js";

const outcome = (r: any) => r.tag === "left" ? `left:${r.value.tag}` : "right";
const changed = (a: any, b: any) => Object.keys(a).filter((f) => JSON.stringify(a[f]) !== JSON.stringify(b[f])).sort();
// the run (Ordering 1): the records after the call's writes, keyed by every key field; a group's run field
const keyOfRec = (keys: string[], r: any) => JSON.stringify(keys.map((k) => r[k]));
const applyWrites = (keys: string[], before: any[], ws: any[]) => {
  const m = new Map(before.map((r) => [keyOfRec(keys, r), r]));
  for (const w of ws) {
    if (w.tag === "record") m.set(keyOfRec(keys, w.value), w.value);
    if (w.tag === "takeOut") m.delete(keyOfRec(keys, w.value));
  }
  return [...m.values()];
};
const runOf = (recs: any[], g: string, gk: string, f: string) =>
  recs.filter((r) => r[gk] === g).sort((a, b) => a[f] - b[f]);
const runs = (recs: any[], g: string, gk: string, f: string, first: number) =>
  runOf(recs, g, gk, f).every((r, i) => r[f] === first + i);

test("Execution Contract Input 3 fires (1 of 2): [Place Item] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await placeItem(rt, inj, "x\udc00", "a")), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (2 of 2): [Place Item] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await placeItem(rt, inj, "l1", "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Place Item] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await placeItem(rt, inj, "l1", "a")), "right");
});

test("Operation 1 fires (1 of 2): [Place Item] answers invalidId", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await placeItem(rt, inj, "  ", "a")), "left:invalidId");
});

test("Operation 1 fires (2 of 2): [Place Item] answers invalidId", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await placeItem(rt, inj, "l1", "  ")), "left:invalidId");
});

test("Operation 1 does not fire: [Place Item] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await placeItem(rt, inj, "l1", "a")), "right");
});

test("Execution Contract Input 3 fires (1 of 3): [Move Item] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await moveItem(rt, inj, "x\udc00", "a", 1)), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (2 of 3): [Move Item] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await moveItem(rt, inj, "l1", "x\udc00", 1)), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (3 of 3): [Move Item] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await moveItem(rt, inj, "l1", "a", "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Move Item] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await moveItem(rt, inj, "l1", "a", 1)), "right");
});

test("Operation 1 fires (1 of 2): [Move Item] answers invalidId", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await moveItem(rt, inj, "  ", "a", 1)), "left:invalidId");
});

test("Operation 1 fires (2 of 2): [Move Item] answers invalidId", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await moveItem(rt, inj, "l1", "  ", 1)), "left:invalidId");
});

test("Operation 1 does not fire: [Move Item] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await moveItem(rt, inj, "l1", "a", 1)), "right");
});

test("Operation 3 fires: [Move Item] answers unknownItem", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await moveItem(rt, inj, "l1", "e9", 1)), "left:unknownItem");
});

test("Operation 3 does not fire: [Move Item] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await moveItem(rt, inj, "l1", "a", 1)), "right");
});

test("Operation 4 fires: [Move Item] answers invalidPlace", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await moveItem(rt, inj, "l1", "a", 4)), "left:invalidPlace");
});

test("Operation 4 fires (below the first): [Move Item] answers invalidPlace", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await moveItem(rt, inj, "l1", "a", 0)), "left:invalidPlace");
});

test("Operation 4 does not fire: [Move Item] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await moveItem(rt, inj, "l1", "a", 1)), "right");
});

test("Execution Contract Input 3 fires (1 of 2): [Remove Item] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await removeItem(rt, inj, "x\udc00", "a")), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (2 of 2): [Remove Item] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await removeItem(rt, inj, "l1", "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Remove Item] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await removeItem(rt, inj, "l1", "a")), "right");
});

test("Operation 1 fires (1 of 2): [Remove Item] answers invalidId", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await removeItem(rt, inj, "  ", "a")), "left:invalidId");
});

test("Operation 1 fires (2 of 2): [Remove Item] answers invalidId", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await removeItem(rt, inj, "l1", "  ")), "left:invalidId");
});

test("Operation 1 does not fire: [Remove Item] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await removeItem(rt, inj, "l1", "a")), "right");
});

test("Execution Contract Input 3 fires: [Remove Item Everywhere] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await removeItemEverywhere(rt, inj, "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Remove Item Everywhere] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await removeItemEverywhere(rt, inj, "a")), "right");
});

test("Operation 1 fires: [Remove Item Everywhere] answers invalidId", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await removeItemEverywhere(rt, inj, "  ")), "left:invalidId");
});

test("Operation 1 does not fire: [Remove Item Everywhere] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await removeItemEverywhere(rt, inj, "a")), "right");
});

test("Execution Contract Input 3 fires: [Remove List Sequence] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await removeListSequence(rt, inj, "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Remove List Sequence] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await removeListSequence(rt, inj, "l1")), "right");
});

test("Operation 1 fires: [Remove List Sequence] answers invalidId", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await removeListSequence(rt, inj, "  ")), "left:invalidId");
});

test("Operation 1 does not fire: [Remove List Sequence] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  assert.equal(outcome(await removeListSequence(rt, inj, "l1")), "right");
});

test("case row 116: [Place Item] the item holds an entry carrying another sequence key answers the call answers as if that entry were absent", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const r: any = await placeItem(rt, inj, "l1", "d");
  assert.equal(outcome(r), "right");
  assert.ok(r.value.writes.every((x: any) => x.value.sequenceKey === "l1"));
  assert.equal(r.value.answer, 4);  // as if absent: at the call's group's bottom
});

test("case row 116: [Move Item] the item holds an entry carrying another sequence key answers the call answers as if that entry were absent", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const r: any = await moveItem(rt, inj, "l1", "d", 1);
  assert.equal(outcome(r), "left:unknownItem");
});

test("case row 116: [Remove Item] the item holds an entry carrying another sequence key answers the call answers as if that entry were absent", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const r: any = await removeItem(rt, inj, "l1", "d");
  assert.equal(outcome(r), "right");
  assert.ok(r.value.writes.every((x: any) => x.value.sequenceKey === "l1"));
  assert.deepEqual(r.value.writes, []);  // as if absent: nothing of the other group's entry is touched
});

test("case row 150: [Place Item] the item holds no entry in the sequence answers its new place, at the bottom", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = undefined;
  const r: any = await placeItem(rt, inj, "l1", "z9");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, 4);
  assert.equal(recs.length, 1);
  assert.equal(recs[0].sequenceKey, "l1");
  assert.equal(recs[0].itemId, "z9");
  assert.equal(recs[0].place, 4);
  assert.ok(runs(applyWrites(["sequenceKey", "itemId"], inj.entries, ws), "l1", "sequenceKey", "place", 1));
});

test("case row 151: [Place Item] the item holds an entry in the sequence answers its place, as it stands", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = { itemId: "a", place: 1, sequenceKey: "l1" };
  const r: any = await placeItem(rt, inj, "l1", "a");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, 1);
  assert.deepEqual(ws, []);
  assert.equal(recs.length + outs.length, 0);
});

test("case row 176: [Move Item] the item holds an entry in the sequence, the destination lies in the sequence and is not the entry's own place answers the new place", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = { itemId: "a", place: 1, sequenceKey: "l1" };
  const r: any = await moveItem(rt, inj, "l1", "a", 2);
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, 2);
  assert.equal(applyWrites(["sequenceKey", "itemId"], inj.entries, ws).find((x: any) => x.sequenceKey === "l1" && x.itemId === "a")?.place, 2);
  assert.deepEqual(runOf(applyWrites(["sequenceKey", "itemId"], inj.entries, ws), "l1", "sequenceKey", "place").map((x: any) => x.itemId).filter((x: any) => x !== "a"), ["b", "c"]);
  assert.ok(runs(applyWrites(["sequenceKey", "itemId"], inj.entries, ws), "l1", "sequenceKey", "place", 1));
});

test("case row 177: [Move Item] the destination is the entry's own place answers the entry's place", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = { itemId: "a", place: 1, sequenceKey: "l1" };
  const r: any = await moveItem(rt, inj, "l1", "a", 1);
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, 1);
  assert.deepEqual(ws, []);
  assert.equal(recs.length + outs.length, 0);
});

test("case row 178: [Move Item] no entry exists for the item in the sequence answers [Unknown Item]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = undefined;
  const r: any = await moveItem(rt, inj, "l1", "z9", 1);
  assert.equal(outcome(r), "left:unknownItem");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 179.1: [Move Item] the destination is blank or a whole number outside the first place to the last answers [Invalid Place]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = { itemId: "a", place: 1, sequenceKey: "l1" };
  const r: any = await moveItem(rt, inj, "l1", "a", undefined);
  assert.equal(outcome(r), "left:invalidPlace");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 179.2: [Move Item] the destination is blank or a whole number outside the first place to the last answers [Invalid Place]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = { itemId: "a", place: 1, sequenceKey: "l1" };
  const r: any = await moveItem(rt, inj, "l1", "a", 4);
  assert.equal(outcome(r), "left:invalidPlace");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 180.1: [Move Item] the destination is no whole number, as 2.5 or \"abc\" answers invalid-request", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = { itemId: "a", place: 1, sequenceKey: "l1" };
  const r: any = await moveItem(rt, inj, "l1", "a", 2.5);
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 180.2: [Move Item] the destination is no whole number, as 2.5 or \"abc\" answers invalid-request", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = { itemId: "a", place: 1, sequenceKey: "l1" };
  const r: any = await moveItem(rt, inj, "l1", "a", "abc");
  assert.equal(outcome(r), "left:invalidRequest");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 222: [Remove Item] the item holds an entry in the sequence answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = { itemId: "a", place: 1, sequenceKey: "l1" };
  const r: any = await removeItem(rt, inj, "l1", "a");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.ok(!applyWrites(["sequenceKey", "itemId"], inj.entries, ws).some((x: any) => x.sequenceKey === "l1" && x.itemId === "a"));
  assert.deepEqual(runOf(applyWrites(["sequenceKey", "itemId"], inj.entries, ws), "l1", "sequenceKey", "place").map((x: any) => x.itemId), ["b", "c"]);
  assert.ok(runs(applyWrites(["sequenceKey", "itemId"], inj.entries, ws), "l1", "sequenceKey", "place", 1));
});

test("case row 223: [Remove Item] the item holds no entry in the sequence answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = undefined;
  const r: any = await removeItem(rt, inj, "l1", "z9");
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

test("case row 243: [Remove Item Everywhere] one or more sequences hold an entry for the item answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" },
      { itemId: "a", place: 2, sequenceKey: "l2" }] };
  const me: any = undefined;
  const r: any = await removeItemEverywhere(rt, inj, "a");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.ok(!applyWrites(["sequenceKey", "itemId"], inj.entries, ws).some((x: any) => x.itemId === "a"));
  for (const g of new Set(inj.entries.map((x: any) => x.sequenceKey))) assert.ok(runs(applyWrites(["sequenceKey", "itemId"], inj.entries, ws), g as string, "sequenceKey", "place", 1));
});

test("case row 244: [Remove Item Everywhere] no sequence holds an entry for the item answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = undefined;
  const r: any = await removeItemEverywhere(rt, inj, "z9");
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

test("case row 264: [Remove List Sequence] the sequence holds entries answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = undefined;
  const r: any = await removeListSequence(rt, inj, "l1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.ok(!applyWrites(["sequenceKey", "itemId"], inj.entries, ws).some((x: any) => x.sequenceKey === "l1"));
  assert.deepEqual(applyWrites(["sequenceKey", "itemId"], inj.entries, ws).filter((x: any) => x.sequenceKey !== "l1"), inj.entries.filter((x: any) => x.sequenceKey !== "l1"));
});

test("case row 265: [Remove List Sequence] the sequence holds no entry answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = undefined;
  const r: any = await removeListSequence(rt, inj, "l9");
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

test("case row 288: [Read Order] the sequence holds entries answers its [Items], first place to last", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = undefined;
  const r: any = await readOrder(rt, inj, "l1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, ["a", "b", "c"]);
  assert.deepEqual(ws, []);
});

test("case row 289.1: [Read Order] no entry, a blank sequence key among the cases answers an empty list", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = undefined;
  const r: any = await readOrder(rt, inj, "l9");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});

test("case row 289.2: [Read Order] no entry, a blank sequence key among the cases answers an empty list", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", entries: [
      { itemId: "a", place: 1, sequenceKey: "l1" },
      { itemId: "b", place: 2, sequenceKey: "l1" },
      { itemId: "c", place: 3, sequenceKey: "l1" },
      { itemId: "d", place: 1, sequenceKey: "l2" }] };
  const me: any = undefined;
  const r: any = await readOrder(rt, inj, "  ");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});


// -- the property harness: seeded call sequences over an applied store (gen_checks.py, a key of several fields) --
const present = (v: any) => v !== undefined && v !== null && !(typeof v === "object" && v.tag === "none");
const firstBad = (xs: any[], bad: (x: any) => boolean) => { const x = xs.find(bad); return x === undefined ? null : JSON.stringify(x).slice(0, 300); };
const mulberry32 = (a: number) => () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const ACTIONS: any = {"Place Item": {"fn": "placeItem", "inputs": ["sequence key", "item id"], "pools": {"sequence key": {"vals": ["sequence key one", "sequence key two", "  sequence key one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "item id": {"vals": ["a", "b", "c", "z", "  ", "x\udc00"], "kinds": []}}}, "Move Item": {"fn": "moveItem", "inputs": ["sequence key", "item id", "destination"], "pools": {"sequence key": {"vals": ["sequence key one", "sequence key two", "  sequence key one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "item id": {"vals": ["a", "b", "c", "z", "  ", "x\udc00"], "kinds": []}, "destination": {"vals": ["destination one", "destination two", "  destination one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Remove Item": {"fn": "removeItem", "inputs": ["sequence key", "item id"], "pools": {"sequence key": {"vals": ["sequence key one", "sequence key two", "  sequence key one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "item id": {"vals": ["a", "b", "c", "z", "  ", "x\udc00"], "kinds": []}}}, "Remove Item Everywhere": {"fn": "removeItemEverywhere", "inputs": ["item id"], "pools": {"item id": {"vals": ["a", "b", "c", "z", "  ", "x\udc00"], "kinds": []}}}, "Remove List Sequence": {"fn": "removeListSequence", "inputs": ["sequence key"], "pools": {"sequence key": {"vals": ["sequence key one", "sequence key two", "  sequence key one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Read Order": {"fn": "readOrder", "inputs": ["sequence key"], "pools": {"sequence key": {"vals": ["sequence key one", "sequence key two", "  sequence key one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}};
const FNS: any = { "placeItem": placeItem, "moveItem": moveItem, "removeItem": removeItem, "removeItemEverywhere": removeItemEverywhere, "removeListSequence": removeListSequence, "readOrder": readOrder };
const K = (r: any) => JSON.stringify([r.sequenceKey, r.itemId]);
class History {
  store = new Map<string, any>(); firsts: any[] = []; seqs = new Map<string, string[][]>();
  records() { return [...this.store.values()]; }
  seqOf(g: string) { return this.records().filter((t) => t.sequenceKey === g).sort((a, b) => a.place - b.place).map((t) => t.itemId); }
  seqPairs() { return [...this.seqs.values()].flatMap((vs) => vs.slice(1).map((v, i) => [vs[i], v])); }
}
async function run(seed: number, steps: number, checks: ((h: History) => string | null)[]) {
  const bads: (string | null)[] = checks.map(() => null);
  const rnd = mulberry32(seed); const h = new History();
  const pick = (xs: any[]) => xs[Math.floor(rnd() * xs.length)];
  const t0 = Date.parse("2026-11-20T09:00:00Z");
  for (let s = 0; s < steps; s++) {
    const name = pick(Object.keys(ACTIONS)); const a = ACTIONS[name];
    const args = a.inputs.map((i: string) => pick(a.pools[i].vals));
    const inj = { now: new Date(t0 + s * 60000).toISOString().replace(".000Z", "Z"), entries: h.records() };
    const r: any = await FNS[a.fn](rt, inj, ...args);
    if (r.tag !== "right") continue;
    const touched = new Set<string>();
    for (const w of r.value.writes) {
      const k = K(w.value);
      if (w.tag === "record") {
        if (!h.store.has(k)) h.firsts.push({ rec: w.value, others: h.records().filter((t) => t.sequenceKey === w.value.sequenceKey).length });
        h.store.set(k, w.value); touched.add(w.value.sequenceKey);
      } else if (w.tag === "takeOut") { h.store.delete(k); touched.add(w.value.sequenceKey); }
    }
    for (const g of touched) {
      const vs = h.seqs.get(g) ?? []; const now = h.seqOf(g);
      if (!vs.length || JSON.stringify(vs[vs.length - 1]) !== JSON.stringify(now)) h.seqs.set(g, [...vs, now]);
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

CHECKS.push((h) => firstBad(h.records(), (t) => !(present(t.sequenceKey) && present(t.itemId) && present(t.place))));
test("Check 1.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.1: An auditor MUST find EVERY entry carrying sequence key, item id AND place (State 1).
  assert.equal(await property(0), null);
});

// no test of its own: Check 1.2, held by the key: the store keeps one record for each sequence key and item id (Identity of the entry), so a call sequence cannot break it (An auditor MUST find no two entries sharing a sequence key and an item id (Invariant 1.1).)

CHECKS.push((h) => firstBad([...new Set(h.records().map((t) => t.sequenceKey))], (g) => h.records().filter((t) => t.sequenceKey === g).sort((a, b) => a.place - b.place).some((t, i) => t.place !== 1 + i)));
test("Check 1.3 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.3: An auditor MUST find the places of each sequence's entries running from the first place to the last with none missing (Ordering 1).
  assert.equal(await property(1), null);
});
