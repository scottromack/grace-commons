// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/event-log.idd by tools/grace/gen_tests.py: two tests for each guard,
// one where it fires and one where it does not, each named by the rule it tests, then one test for
// each world of each case-table row (tools/grace/gen_cases.py), named by the row's line, then a property test
// for each Check over seeded call sequences (tools/grace/gen_checks.py).
// not the service's: line 190: database refuses the write answers [Storage Failure], the runtime's arm (Execution Contract Read 4, Execution Contract Database 1)
import { test } from "node:test";
import assert from "node:assert/strict";
import { append, read, readEvent } from "./event_log_service.js";
import { rt } from "./event-log-test-runtime.js";

const outcome = (r: any) => r.tag === "left" ? `left:${r.value.tag}` : "right";
const changed = (a: any, b: any) => Object.keys(a).filter((f) => JSON.stringify(a[f]) !== JSON.stringify(b[f])).sort();

test("Operation 25 fires: [Append] answers invalidStream", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [], eventLogStreams: [] };
  assert.equal(outcome(await append(rt, inj, Array(3).fill(97))), "left:invalidStream");
});

test("Operation 25 does not fire: [Append] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  assert.equal(outcome(await append(rt, inj, Array(3).fill(97))), "right");
});

test("Operation 5 fires: [Append] answers invalidPayload", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  assert.equal(outcome(await append(rt, inj, Array(65537).fill(97))), "left:invalidPayload");
});

test("Operation 5 does not fire: [Append] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  assert.equal(outcome(await append(rt, inj, Array(65536).fill(97))), "right");
});

test("Operation 22 fires (1 of 2): [Append] answers invalidPayload", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  assert.equal(outcome(await append(rt, inj, null)), "left:invalidPayload");
});

test("Operation 22 fires (2 of 2): [Append] answers invalidPayload", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  assert.equal(outcome(await append(rt, inj, 42)), "left:invalidPayload");
});

test("Operation 22 does not fire: [Append] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  assert.equal(outcome(await append(rt, inj, Array(3).fill(97))), "right");
});

test("Operation 27 fires: [Read] answers invalidStream", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [], eventLogStreams: [] };
  assert.equal(outcome(await read(rt, inj, {"sequenceRange": [1, 1]})), "left:invalidStream");
});

test("Operation 27 does not fire: [Read] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  assert.equal(outcome(await read(rt, inj, {"sequenceRange": [1, 1]})), "right");
});

test("Operation 15 fires: [Read] answers invalidQuery", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  assert.equal(outcome(await read(rt, inj, {"sequenceRange": [-1, 5]})), "left:invalidQuery");
});

test("Operation 15 does not fire: [Read] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  assert.equal(outcome(await read(rt, inj, {"sequenceRange": [1, 1]})), "right");
});

test("case row 186: [Append] supplied stream well-formed, data within the cap, database accepts answers [Appended], carrying the event id and the sequence number the event carries", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  const me: any = undefined;
  const r: any = await append(rt, inj, Array(3).fill(97));
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(recs.length, 1);
  assert.deepEqual(r.value.answer, { tag: "appended", value: { eventId: recs[0].eventId, sequenceNumber: recs[0].sequenceNumber } });
  assert.equal(recs.length, 1);
  assert.equal(recs[0].eventId, inj.allocatedEventId);
  assert.deepEqual(recs[0].stream, inj.suppliedStream);
  assert.equal(recs[0].sequenceNumber, (inj.eventLogStreams.find((x: any) => JSON.stringify(x.stream) === JSON.stringify(inj.suppliedStream))?.nextSequenceNumber ?? 1));
  assert.equal(ws.filter((x: any) => x.tag === "eventLogStream").map((x: any) => x.value).length, 1);
  assert.ok(ws.filter((x: any) => x.tag === "eventLogStream").map((x: any) => x.value)[0].nextSequenceNumber > (inj.eventLogStreams.find((x: any) => JSON.stringify(x.stream) === JSON.stringify(inj.suppliedStream))?.nextSequenceNumber ?? 1));
  assert.ok(ws.filter((x: any) => x.tag === "eventLogStream").map((x: any) => x.value).every((x: any) => JSON.stringify(x.stream) === JSON.stringify(inj.suppliedStream)));
  // afterward is a later call's: the Checks over call sequences hold it, one call cannot
});

test("case row 187: [Append] supplied stream malformed answers [Invalid Stream]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [], eventLogStreams: [] };
  const me: any = undefined;
  const r: any = await append(rt, inj, Array(3).fill(97));
  assert.equal(outcome(r), "left:invalidStream");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 188: [Append] data over the cap answers [Invalid Payload]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  const me: any = undefined;
  const r: any = await append(rt, inj, Array(65537).fill(97));
  assert.equal(outcome(r), "left:invalidPayload");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 189.1: [Append] data omitted, or not a sequence of bytes answers [Invalid Payload]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  const me: any = undefined;
  const r: any = await append(rt, inj, undefined);
  assert.equal(outcome(r), "left:invalidPayload");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 189.2: [Append] data omitted, or not a sequence of bytes answers [Invalid Payload]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  const me: any = undefined;
  const r: any = await append(rt, inj, 42);
  assert.equal(outcome(r), "left:invalidPayload");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 263: [Read] supplied stream malformed answers [Invalid Stream]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [], eventLogStreams: [] };
  const me: any = undefined;
  const r: any = await read(rt, inj, {"sequenceRange": [1, 1]});
  assert.equal(outcome(r), "left:invalidStream");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 264: [Read] query well-formed, events of the supplied stream match answers the events of that stream the query matches, ascending", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [108, 101, 100, 103, 101, 114], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [108, 101, 100, 103, 101, 114], sequenceNumber: 2, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  const me: any = undefined;
  const r: any = await read(rt, inj, {"sequenceRange": [1, 1]});
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, [{ stream: [108, 101, 100, 103, 101, 114], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" }]);
  assert.deepEqual(ws, []);
});

test("case row 265: [Read] query well-formed, no event of the supplied stream matches answers empty sequence", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [108, 101, 100, 103, 101, 114], sequenceNumber: 2, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [108, 101, 100, 103, 101, 114], sequenceNumber: 2, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  const me: any = undefined;
  const r: any = await read(rt, inj, {"sequenceRange": [1, 1]});
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, []);
  assert.deepEqual(ws, []);
});

test("case row 266: [Read] query malformed answers [Invalid Query]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  const me: any = undefined;
  const r: any = await read(rt, inj, {"sequenceRange": [-1, 5]});
  assert.equal(outcome(r), "left:invalidQuery");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 311: [Read Event] an event of the supplied stream carries the id the call carries answers that event", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [108, 101, 100, 103, 101, 114], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  const me: any = { stream: [108, 101, 100, 103, 101, 114], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" };
  const r: any = await readEvent(rt, inj, "e1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "event", value: { stream: [108, 101, 100, 103, 101, 114], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" } });
  assert.deepEqual(ws, []);
});

test("case row 312.1: [Read Event] no event of the supplied stream carries the id the call carries, a blank or malformed id or a malformed supplied stream included answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  const me: any = { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" };
  const r: any = await readEvent(rt, inj, "e1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 312.2: [Read Event] no event of the supplied stream carries the id the call carries, a blank or malformed id or a malformed supplied stream included answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  const me: any = undefined;
  const r: any = await readEvent(rt, inj, "e9");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 312.3: [Read Event] no event of the supplied stream carries the id the call carries, a blank or malformed id or a malformed supplied stream included answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  const me: any = undefined;
  const r: any = await readEvent(rt, inj, "  ");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 312.4: [Read Event] no event of the supplied stream carries the id the call carries, a blank or malformed id or a malformed supplied stream included answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [108, 101, 100, 103, 101, 114], eventLogStreams: [] };
  const me: any = undefined;
  const r: any = await readEvent(rt, inj, "x\udc00");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 312.5: [Read Event] no event of the supplied stream carries the id the call carries, a blank or malformed id or a malformed supplied stream included answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedEventId: "e4", events: [
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e2" },
      { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e3" }], suppliedStream: [], eventLogStreams: [] };
  const me: any = { stream: [97], sequenceNumber: 1, recordedAt: "2026-11-20T09:00:00Z", data: [97], eventId: "e1" };
  const r: any = await readEvent(rt, inj, "e1");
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
const SEAM: any = {"suppliedStream": [[108, 101, 100, 103, 101, 114], [102, 101, 101, 115], []]};
const ROWS: any = {"eventLogStream": "stream"};
const bytesOf = (v: any) => (v && typeof v === "object" && "$bytes" in v ? Array(v.$bytes).fill(97) : v);
const ACTIONS: any = {"Append": {"fn": "append", "inputs": ["data"], "pools": {"data": {"vals": [[97, 98, 99], [], [120], null, 42, {"$bytes": 65537}], "kinds": []}}}, "Read": {"fn": "read", "inputs": ["query"], "pools": {"query": {"vals": [{"sequenceRange": [1, 1]}, {"sequenceRange": [-1, 5]}, {"sequenceRange": [1]}, {"sequenceRange": [2, 3]}], "kinds": []}}}, "Read Event": {"fn": "readEvent", "inputs": ["event id"], "pools": {"event id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}};
const FNS: any = { "append": append, "read": read, "readEvent": readEvent };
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
    const suppliedStream = pick(SEAM.suppliedStream);
    const args = a.inputs.map((i: string) => {
      const p = a.pools[i]; const keys = [...h.store.keys()];
      const fromStore = p.kinds.includes("text-of-store") ? h.records().map((t: any) => t.eventId) : [];
      const pool = [...p.vals, ...(p.kinds.includes("key") ? [...keys, ...keys, ...h.deleted] : []), ...fromStore, ...fromStore];
      return bytesOf(pick(pool));
    });
    const inj = { now: new Date(t0 + s * 60000).toISOString().replace(".000Z", "Z"), allocatedEventId: `n${next}`,
      events: h.records(), suppliedStream, eventLogStreams: [...(h.rows.get("eventLogStream")?.values() ?? [])] };
    const r: any = await FNS[a.fn](rt, inj, ...args);
    h.calls.push({ name, args, seam: { suppliedStream }, before: h.records(), writes: h.writes, out: r });
    if (r.tag !== "right") continue;
    if (r.value.writes.some((w: any) => w.tag === "record" && w.value.eventId === inj.allocatedEventId)) next++;
    if (name === null) {
      const before = h.store.get(args[0]);
      const w = r.value.writes.find((w: any) => w.tag === "record");
      h.edits.push({ before, after: w ? w.value : undefined, answer: r.value.answer, input: args[1] });
    }
    for (const w of r.value.writes) {
      if (w.tag === "record") { h.store.set(w.value.eventId, w.value);
        h.versions.set(w.value.eventId, [...(h.versions.get(w.value.eventId) ?? []), w.value]); h.order.push(w.value); h.writes++; }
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

CHECKS.push((h) => firstBad(h.calls.filter((c: any) => c.name === "Read").filter((c: any) => c.out.tag === 'right'), (c: any) => c.before.some((e: any) => ((a: any, b: any) => JSON.stringify(a) === JSON.stringify(b))(e.stream, c.seam.suppliedStream) && rt.queryMatches(c.args[0], e) && !c.out.value.answer.some((x: any) => x.eventId === e.eventId))));
test("Check 1.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.1: An auditor MUST find EVERY event with a committed version answered by EVERY read of the event's stream whose query the event matches (Invariant 1.1, Invariant 5.1; Execution Contract Generation acceptance 1).
  assert.equal(await property(0), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v: any) => JSON.stringify(v))).size > 1));
test("Check 1.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.2: An auditor MUST find EVERY event field of EVERY event unchanged across EVERY committed version of the event (Invariant 2.1; Execution Contract Generation acceptance 1).
  assert.equal(await property(1), null);
});

CHECKS.push((h) => firstBad(h.order, (e: any) => h.order.filter((o: any) => ((a: any, b: any) => JSON.stringify(a) === JSON.stringify(b))(o.stream, e.stream) && o.sequenceNumber === e.sequenceNumber && o.eventId !== e.eventId).length > 0));
test("Check 2.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.1: An auditor MUST find no two landed events of one stream sharing a sequence number (Invariant 3.1).
  assert.equal(await property(2), null);
});

CHECKS.push((h) => firstBad(h.order, (e: any) => h.order.filter((o: any) => o.eventId === e.eventId).length > 1));
test("Check 2.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.2: An auditor MUST find no two events sharing an event id (Invariant 6.1).
  assert.equal(await property(3), null);
});

CHECKS.push((h) => firstBad(h.order.map((e: any, i: number) => [e, h.order.slice(0, i)]), ([e, before]: any) => before.some((o: any) => ((a: any, b: any) => JSON.stringify(a) === JSON.stringify(b))(o.stream, e.stream) && o.sequenceNumber >= e.sequenceNumber)));
test("Check 2.3 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 2.3: An auditor MUST find a landed event's sequence number above EVERY sequence number an earlier landed event of the event's stream carries (Invariant 4.1).
  assert.equal(await property(4), null);
});

CHECKS.push((h) => firstBad(h.calls.filter((c: any) => c.name === "Read").filter((c: any) => c.out.tag === 'right'), (c: any) => c.out.value.answer.some((e: any, i: number, xs: any[]) => i > 0 && xs[i - 1].sequenceNumber >= e.sequenceNumber)));
test("Check 3.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.1: An auditor MUST find a read answering the events by sequence number, rising (Invariant 5.2).
  assert.equal(await property(5), null);
});

CHECKS.push((h) => firstBad(h.calls.filter((c: any) => c.name === "Read").filter((c: any) => c.out.tag === 'right').map((c: any, i: number, xs: any[]) => [c, xs.slice(0, i)]), ([c, before]: any) => before.some((b: any) => ((a: any, b: any) => JSON.stringify(a) === JSON.stringify(b))(b.seam.suppliedStream, c.seam.suppliedStream) && ((a: any, b: any) => JSON.stringify(a) === JSON.stringify(b))(b.args[0], c.args[0]) && !c.before.some((e: any) => ((a: any, b: any) => JSON.stringify(a) === JSON.stringify(b))(e.stream, c.seam.suppliedStream) && !b.before.some((o: any) => o.eventId === e.eventId)) && !((a: any, b: any) => JSON.stringify(a) === JSON.stringify(b))(b.out.value.answer, c.out.value.answer))));
test("Check 3.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.2: IF no event landing in the stream EXISTS between the two commits at which two reads of one stream and one query answer THEN an auditor MUST find the two reads, each as of the commit the read answers at, answering alike (Invariant 5.1, Invariant 5.2, Execution Contract Read 6, Execution Contract Generation acceptance 1).
  assert.equal(await property(6), null);
});

CHECKS.push((h) => firstBad(h.calls.filter((c: any) => c.name === "Read"), (c: any) => !rt.isMalformedSuppliedStream(c.seam.suppliedStream) && !rt.isMalformedQuery(c.args[0]) && !c.before.some((e: any) => ((a: any, b: any) => JSON.stringify(a) === JSON.stringify(b))(e.stream, c.seam.suppliedStream) && rt.queryMatches(c.args[0], e)) && !(c.out.tag === 'right' && c.out.value.answer.length === 0)));
test("Check 3.3 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.3: An auditor MUST find a read answering an empty sequence for a well-formed query matching nothing (Operation 16).
  assert.equal(await property(7), null);
});

CHECKS.push((h) => firstBad(h.calls.filter((c: any) => c.name === "Read"), (c: any) => !rt.isMalformedSuppliedStream(c.seam.suppliedStream) && rt.isMalformedQuery(c.args[0]) && !(c.out.tag === 'left' && c.out.value.tag === "invalidQuery")));
test("Check 3.4 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.4: An auditor MUST find a read answering invalid-query for a malformed query (Operation 15).
  assert.equal(await property(8), null);
});

CHECKS.push((h) => firstBad(h.calls.filter((c: any) => c.name === "Read").filter((c: any) => c.out.tag === 'right'), (c: any) => c.out.value.answer.some((e: any) => !((a: any, b: any) => JSON.stringify(a) === JSON.stringify(b))(e.stream, c.seam.suppliedStream))));
test("Check 3.6 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.6: An auditor MUST find no read answering an event of a stream other than the supplied stream (Invariant 5.4).
  assert.equal(await property(9), null);
});

CHECKS.push((h) => firstBad(h.calls.filter((c: any) => c.name === "Read"), (c: any) => rt.isMalformedSuppliedStream(c.seam.suppliedStream) && !(c.out.tag === 'left' && c.out.value.tag === "invalidStream")));
test("Check 3.7 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.7: An auditor MUST find [Read] answering invalid-stream for a malformed supplied stream (Operation 27).
  assert.equal(await property(10), null);
});

CHECKS.push((h) => firstBad(h.calls.filter((c: any) => c.name === "Read Event"), (c: any) => { const e = c.before.find((o: any) => o.eventId === c.args[0] && ((a: any, b: any) => JSON.stringify(a) === JSON.stringify(b))(o.stream, c.seam.suppliedStream)); return c.out.tag !== 'right' || c.out.value.writes.length > 0 || !((a: any, b: any) => JSON.stringify(a) === JSON.stringify(b))(c.out.value.answer, e ? { tag: "event", value: e } : { tag: "none" }); }));
test("Check 3.8 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 3.8: An auditor MUST find [Read Event] answering the landed event of the supplied stream that carries the event id the call carries, none where no landed event of the supplied stream carries the event id the call carries, and no change to the log (Operation 28, Operation 29, Operation 30).
  assert.equal(await property(11), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => !(present(t.eventId) && present(t.stream) && present(t.sequenceNumber) && present(t.recordedAt) && present(t.data))));
test("Check 4.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 4.1: An auditor MUST find EVERY event carrying event id, stream, sequence number, recording instant AND data (State 2).
  assert.equal(await property(12), null);
});

CHECKS.push((h) => firstBad(h.order.filter((e: any, i: number) => !h.order.slice(0, i).some((o: any) => ((a: any, b: any) => JSON.stringify(a) === JSON.stringify(b))(o.stream, e.stream))), (e: any) => e.sequenceNumber !== 1));
test("Check 4.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 4.2: An auditor MUST find the first landed event of EVERY stream carrying sequence number one (State 5).
  assert.equal(await property(13), null);
});

// no test of its own: Check 5.2, a rule on how an auditor reads (An auditor MUST NOT read a falling recording instant as an order finding (Invariant 7.2).)
