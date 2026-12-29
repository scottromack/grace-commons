// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/list.idd by tools/grace/gen_tests.py: two tests for each guard,
// one where it fires and one where it does not, then one test for each world of each case-table row
// (tools/grace/gen_cases.py), then a property test for each Check over seeded call sequences
// (tools/grace/gen_checks.py). Each is named in plain words, given, when, then; the rule it tests is
// the comment under its name.
// no test of its own, line 77: a writing action, an input is no string, or the list id is over the string cap answers [Invalid Request]; its clauses are the guards' (Execution Contract Input 3, Execution Contract Input 2)
// no test of its own, line 78: a writing action, the list id is blank, or the name or the author is blank or over the string cap answers [Invalid Id] for a blank list id, [Invalid Name] for a name blank or over the string cap, [Invalid Author] for an author blank or over the string cap; with two at once, the last row of this table decides; its clauses are the guards' (Operation 1, Operation 2, Operation 3)
// not the service's: line 79: database refuses the write answers [Storage Failure], the runtime's arm (Execution Contract Read 4)
// not the service's: line 80: its read of the database fails answers `state-unavailable`, the runtime's arm (Execution Contract Read 1, Execution Contract Read 3)
// no test of its own, line 81: any writing call, more than one refusal applies answers the refusal listed first on the action's refuses line; its clauses are the guards' (Execution Contract Refusal 1)
import { test } from "node:test";
import assert from "node:assert/strict";
import { deleteList, makeList, readList, renameList } from "./list_service.js";
import { rt } from "./list-test-runtime.js";

const outcome = (r: any) => r.tag === "left" ? `left:${r.value.tag}` : "right";
const changed = (a: any, b: any) => Object.keys(a).filter((f) => JSON.stringify(a[f]) !== JSON.stringify(b[f])).sort();

test("given the name is malformed, when Make List is called, then it answers invalid-request", async () => {
  // Execution Contract Input 3, fires (1 of 2)
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await makeList(rt, inj, "x\udc00", "a author")), "left:invalidRequest");
});

test("given the author is malformed, when Make List is called, then it answers invalid-request", async () => {
  // Execution Contract Input 3, fires (2 of 2)
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await makeList(rt, inj, "a name", "x\udc00")), "left:invalidRequest");
});

test("given the name is not malformed and the author is not malformed, when Make List is called, then it does not answer invalid-request", async () => {
  // Execution Contract Input 3, does not fire
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await makeList(rt, inj, "a name", "a author")), "right");
});

test("given the name equals blank, when Make List is called, then it answers invalid-name", async () => {
  // Operation 2, fires (1 of 2)
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await makeList(rt, inj, "  ", "a author")), "left:invalidName");
});

test("given the name exceeds the string cap, when Make List is called, then it answers invalid-name", async () => {
  // Operation 2, fires (2 of 2)
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await makeList(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a author")), "left:invalidName");
});

test("given the name does not equal blank and the name does not exceed the string cap, when Make List is called, then it does not answer invalid-name", async () => {
  // Operation 2, does not fire
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await makeList(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a author")), "right");
});

test("given the author equals blank, when Make List is called, then it answers invalid-author", async () => {
  // Operation 3, fires (1 of 2)
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await makeList(rt, inj, "a name", "  ")), "left:invalidAuthor");
});

test("given the author exceeds the string cap, when Make List is called, then it answers invalid-author", async () => {
  // Operation 3, fires (2 of 2)
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await makeList(rt, inj, "a name", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "left:invalidAuthor");
});

test("given the author does not equal blank and the author does not exceed the string cap, when Make List is called, then it does not answer invalid-author", async () => {
  // Operation 3, does not fire
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await makeList(rt, inj, "a name", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "right");
});

test("given the list id is malformed, when Rename List is called, then it answers invalid-request", async () => {
  // Execution Contract Input 3, fires (1 of 3)
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await renameList(rt, inj, "x\udc00", "a name")), "left:invalidRequest");
});

test("given the name is malformed, when Rename List is called, then it answers invalid-request", async () => {
  // Execution Contract Input 3, fires (2 of 3)
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await renameList(rt, inj, "l1", "x\udc00")), "left:invalidRequest");
});

test("given the list id exceeds the string cap, when Rename List is called, then it answers invalid-request", async () => {
  // Execution Contract Input 3, fires (3 of 3)
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await renameList(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a name")), "left:invalidRequest");
});

test("given the list id is not malformed and the name is not malformed and the list id does not exceed the string cap, when Rename List is called, then it does not answer invalid-request but unknown-list", async () => {
  // Execution Contract Input 3, does not fire
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await renameList(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "a name")), "left:unknownList");
});

test("given the list id equals blank, when Rename List is called, then it answers invalid-id", async () => {
  // Operation 1, fires
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await renameList(rt, inj, "  ", "a name")), "left:invalidId");
});

test("given the list id does not equal blank, when Rename List is called, then it does not answer invalid-id", async () => {
  // Operation 1, does not fire
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await renameList(rt, inj, "l1", "a name")), "right");
});

test("given the name equals blank, when Rename List is called, then it answers invalid-name", async () => {
  // Operation 2, fires (1 of 2)
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await renameList(rt, inj, "l1", "  ")), "left:invalidName");
});

test("given the name exceeds the string cap, when Rename List is called, then it answers invalid-name", async () => {
  // Operation 2, fires (2 of 2)
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await renameList(rt, inj, "l1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "left:invalidName");
});

test("given the name does not equal blank and the name does not exceed the string cap, when Rename List is called, then it does not answer invalid-name", async () => {
  // Operation 2, does not fire
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await renameList(rt, inj, "l1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "right");
});

test("given no list exists for the list id, when Rename List is called, then it answers unknown-list", async () => {
  // Operation 5, fires
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await renameList(rt, inj, "l9", "a name")), "left:unknownList");
});

test("given a list exists for the list id, when Rename List is called, then it does not answer unknown-list", async () => {
  // Operation 5, does not fire
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await renameList(rt, inj, "l1", "a name")), "right");
});

test("given the list id is malformed, when Delete List is called, then it answers invalid-request", async () => {
  // Execution Contract Input 3, fires (1 of 2)
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await deleteList(rt, inj, "x\udc00")), "left:invalidRequest");
});

test("given the list id exceeds the string cap, when Delete List is called, then it answers invalid-request", async () => {
  // Execution Contract Input 3, fires (2 of 2)
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await deleteList(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "left:invalidRequest");
});

test("given the list id is not malformed and the list id does not exceed the string cap, when Delete List is called, then it does not answer invalid-request", async () => {
  // Execution Contract Input 3, does not fire
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await deleteList(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "right");
});

test("given the list id equals blank, when Delete List is called, then it answers invalid-id", async () => {
  // Operation 1, fires
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await deleteList(rt, inj, "  ")), "left:invalidId");
});

test("given the list id does not equal blank, when Delete List is called, then it does not answer invalid-id", async () => {
  // Operation 1, does not fire
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  assert.equal(outcome(await deleteList(rt, inj, "l1")), "right");
});

test("given a name and an author, when Make List is called, then it answers the new list id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  const me: any = undefined;
  const r: any = await makeList(rt, inj, "a name", "a author");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, inj.allocatedListId);
  assert.ok(!inj.lists.some((t: any) => t.listId === r.value.answer));
  assert.equal(recs.length, 1);
  assert.equal(recs[0].listId, inj.allocatedListId);
  assert.equal(recs[0].name, "a name");
  assert.equal(recs[0].author, "a author");
});

test("given the call is admitted, the list exists and the name differs, when Rename List is called, then it answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  const me: any = { name: "a name", author: "a author", listId: "l1" };
  const r: any = await renameList(rt, inj, "l1", "another name");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.ok(recs.find((x: any) => x.listId === "l1"));
  assert.equal(recs.find((x: any) => x.listId === "l1").name, "another name");
  assert.deepEqual(recs.find((x: any) => x.listId === "l1").listId, me.listId);
  assert.deepEqual(recs.find((x: any) => x.listId === "l1").author, me.author);
});

test("given the call is admitted, the list exists and the name is its own, when Rename List is called, then it answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  const me: any = { name: "a name", author: "a author", listId: "l1" };
  const r: any = await renameList(rt, inj, "l1", "a name");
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

test("given the call is admitted and no list exists for the list id, when Rename List is called, then it answers unknown-list", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  const me: any = undefined;
  const r: any = await renameList(rt, inj, "l9", "a name");
  assert.equal(outcome(r), "left:unknownList");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("given the list exists, when Delete List is called, then it answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  const me: any = { name: "a name", author: "a author", listId: "l1" };
  const r: any = await deleteList(rt, inj, "l1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(outs, ["l1"]);
});

test("given the call is admitted and no list carries the list id, when Delete List is called, then it answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  const me: any = undefined;
  const r: any = await deleteList(rt, inj, "l9");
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

test("given the list exists, when Read List is called, then it answers found, its name and author", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  const me: any = { name: "a name", author: "a author", listId: "l1" };
  const r: any = await readList(rt, inj, "l1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "found", value: { name: me.name, author: me.author } });
  assert.deepEqual(ws, []);
});

test("given no list exists for the list id, a blank, over-cap or non-string one included, or the list was deleted (that is, a list id no list carries), when Read List is called, then it answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  const me: any = undefined;
  const r: any = await readList(rt, inj, "l9");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("given no list exists for the list id, a blank, over-cap or non-string one included, or the list was deleted with a blank list id, when Read List is called, then it answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  const me: any = undefined;
  const r: any = await readList(rt, inj, "  ");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("given no list exists for the list id, a blank, over-cap or non-string one included, or the list was deleted with an over-cap list id, when Read List is called, then it answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  const me: any = undefined;
  const r: any = await readList(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("given no list exists for the list id, a blank, over-cap or non-string one included, or the list was deleted with a non-string list id, when Read List is called, then it answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  const me: any = undefined;
  const r: any = await readList(rt, inj, (7 as any));
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("given no list exists for the list id, a blank, over-cap or non-string one included, or the list was deleted (that is, the list was deleted), when Read List is called, then it answers none", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", allocatedListId: "l4", lists: [
      { name: "a name", author: "a author", listId: "l1" },
      { name: "a name", author: "a author", listId: "l2" },
      { name: "a name", author: "a author", listId: "l3" }] };
  const me: any = undefined;
  const r: any = await readList(rt, inj, "l9");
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
const ACTIONS: any = {"Make List": {"fn": "makeList", "inputs": ["name", "author"], "pools": {"name": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "name one", "name two", "  name one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "author": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "author one", "author two", "  author one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Rename List": {"fn": "renameList", "inputs": ["list id", "name"], "pools": {"list id": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "t99", "  ", "x\udc00"], "kinds": ["key"]}, "name": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "name one", "name two", "  name one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Delete List": {"fn": "deleteList", "inputs": ["list id"], "pools": {"list id": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "t99", "  ", "x\udc00"], "kinds": ["key"]}}}, "Read List": {"fn": "readList", "inputs": ["list id"], "pools": {"list id": {"vals": ["t99", "x\udc00"], "kinds": ["key"]}}}};
const FNS: any = { "makeList": makeList, "renameList": renameList, "deleteList": deleteList, "readList": readList };
class History {
  store = new Map<string, any>(); versions = new Map<string, any[]>(); deleted = new Set<string>();
  edits: any[] = []; journal: any[] = []; creates = new Map<string, number>();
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
      const fromStore = p.kinds.includes("text-of-store") ? h.records().map((t: any) => t.listId) : [];
      const pool = [...p.vals, ...(p.kinds.includes("key") ? [...keys, ...keys, ...h.deleted] : []), ...fromStore, ...fromStore];
      return pick(pool);
    });
    const inj = { now: new Date(t0 + s * 60000).toISOString().replace(".000Z", "Z"), allocatedListId: `n${next}`,
      lists: h.records() };
    const r: any = await FNS[a.fn](rt, inj, ...args);
    if (r.tag !== "right") continue;
    if (name === "Make List") for (const w of r.value.writes) if (w.tag === "record") {
      const k = w.value.listId; h.creates.set(k, (h.creates.get(k) ?? 0) + 1 + (h.versions.has(k) || h.deleted.has(k) ? 1 : 0)); }
    if (r.value.writes.some((w: any) => w.tag === "record" && w.value.listId === inj.allocatedListId)) next++;
    if (name === null) {
      const before = h.store.get(args[0]);
      const w = r.value.writes.find((w: any) => w.tag === "record");
      h.edits.push({ before, after: w ? w.value : undefined, answer: r.value.answer, input: args[1] });
    }
    for (const w of r.value.writes) {
      if (w.tag === "record") { h.store.set(w.value.listId, w.value);
        h.versions.set(w.value.listId, [...(h.versions.get(w.value.listId) ?? []), w.value]); }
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

CHECKS.push((h) => firstBad(h.records(), (t) => !(present(t.listId) && present(t.name) && present(t.author))));
test("given 40 calls at a time in 200 seeded sequences, then an auditor finds every list carrying list id, name and author", async () => {
  // Check 1.1: An auditor MUST find EVERY list carrying list id, name AND author (State 1).
  assert.equal(await property(0), null);
});

CHECKS.push((h) => firstBad([...h.creates.entries()], ([, n]) => n > 1));
test("given 40 calls at a time in 200 seeded sequences, then an auditor finds no two list records sharing a list id across the committed versions", async () => {
  // Check 1.2: An auditor MUST find no two list records sharing a list id across the committed versions (Identity 4, Invariant 1.1, Invariant 1.2).
  assert.equal(await property(1), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v) => JSON.stringify(v.author))).size > 1));
test("given 40 calls at a time in 200 seeded sequences, then an auditor finds every list's author the same in every version of the list", async () => {
  // Check 1.3: An auditor MUST find every list's author the same in every version of the list (Invariant 2.1).
  assert.equal(await property(2), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => vs.some((v, i) => i > 0 && JSON.stringify(vs[i - 1].name) !== JSON.stringify(v.name) && ["listId", "author"].some((f) => JSON.stringify(vs[i - 1][f]) !== JSON.stringify(v[f])))));
test("given 40 calls at a time in 200 seeded sequences, then an auditor finds across two successive versions of a list whose names differ, the list id and the author unchanged", async () => {
  // Check 1.4: An auditor MUST find, across two successive versions of a list whose names differ, the list id and the author unchanged (Invariant 2.1, List 5).
  assert.equal(await property(3), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => h.deleted.has(t.listId)));
test("given 40 calls at a time in 200 seeded sequences, then an auditor finds no list record in a version that follows a version that deleted the list", async () => {
  // Check 1.5: An auditor MUST find no list record in a version that follows a version that deleted the list (List 6).
  assert.equal(await property(4), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => vs.some((v, i) => i > 0 && JSON.stringify(vs[i - 1].name) === JSON.stringify(v.name))));
test("given 40 calls at a time in 200 seeded sequences, then an auditor finds no two successive versions of a list that carry one name, neither of which deleted the list", async () => {
  // Check 1.6: An auditor MUST find no two successive versions of a list that carry one name, neither of which deleted the list (Operation 7).
  assert.equal(await property(5), null);
});
