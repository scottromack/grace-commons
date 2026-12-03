// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/profile.idd by tools/grace/gen_tests.py: two tests for each guard,
// one where it fires and one where it does not, each named by the rule it tests, then one test for
// each world of each case-table row (tools/grace/gen_cases.py), named by the row's line, then a property test
// for each Check over seeded call sequences (tools/grace/gen_checks.py).
// no test of its own, line 120: a writing action, an input is no string answers [Invalid Request]; its clauses are the guards' (Execution Contract Input 3)
// no test of its own, line 121: a writing action, the actor id is blank answers [Invalid Actor]; its clauses are the guards' (Operation 1)
// not the service's: line 124: database refuses the write answers [Storage Failure], the runtime's arm (Execution Contract Read 4)
// not the service's: line 125: its read of the database fails answers `state-unavailable`, the runtime's arm (Execution Contract Read 1, Execution Contract Read 3)
// no test of its own, line 126: any writing call, more than one refusal applies answers the refusal listed first on the action's refuses line; its clauses are the guards' (Execution Contract Refusal 1)
import { test } from "node:test";
import assert from "node:assert/strict";
import { create, destroy, findByEmail, readProfile, setUserName } from "./profile_service.js";
import { rt } from "./profile-test-runtime.js";

const outcome = (r: any) => r.tag === "left" ? `left:${r.value.tag}` : "right";
const changed = (a: any, b: any) => Object.keys(a).filter((f) => JSON.stringify(a[f]) !== JSON.stringify(b[f])).sort();

test("Execution Contract Input 3 fires (1 of 3): [Create] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "x\udc00", "p4@example.com", "a user name")), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (2 of 3): [Create] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "p4", "x\udc00", "a user name")), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (3 of 3): [Create] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "p4", "p4@example.com", "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Create] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "p4", "p4@example.com", "a user name")), "right");
});

test("Operation 1 fires: [Create] answers invalidActor", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "  ", "p4@example.com", "a user name")), "left:invalidActor");
});

test("Operation 1 does not fire: [Create] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "p4", "p4@example.com", "a user name")), "right");
});

test("Operation 2 fires (1 of 2): [Create] answers invalidEmail", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "p4", "not an email", "a user name")), "left:invalidEmail");
});

test("Operation 2 fires (2 of 2): [Create] answers invalidEmail", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "p4", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx@example.com", "a user name")), "left:invalidEmail");
});

test("Operation 2 does not fire: [Create] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "p4", "p4@example.com", "a user name")), "right");
});

test("Operation 3 fires: [Create] answers invalidUserName", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "p4", "p4@example.com", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "left:invalidUserName");
});

test("Operation 3 does not fire: [Create] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "p4", "p4@example.com", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "right");
});

test("Operation 4 fires: [Create] answers profileExists", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "p1", "p4@example.com", "a user name")), "left:profileExists");
});

test("Operation 4 does not fire: [Create] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "p9", "p4@example.com", "a user name")), "right");
});

test("Operation 5 fires: [Create] answers emailTaken", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "p4", "p1@example.com", "a user name")), "left:emailTaken");
});

test("Operation 5 does not fire: [Create] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await create(rt, inj, "p4", "p9@example.com", "a user name")), "right");
});

test("Execution Contract Input 3 fires (1 of 2): [Set User Name] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await setUserName(rt, inj, "x\udc00", "a user name")), "left:invalidRequest");
});

test("Execution Contract Input 3 fires (2 of 2): [Set User Name] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await setUserName(rt, inj, "p1", "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Set User Name] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await setUserName(rt, inj, "p1", "a user name")), "right");
});

test("Operation 1 fires: [Set User Name] answers invalidActor", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await setUserName(rt, inj, "  ", "a user name")), "left:invalidActor");
});

test("Operation 1 does not fire: [Set User Name] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await setUserName(rt, inj, "p1", "a user name")), "right");
});

test("Operation 3 fires: [Set User Name] answers invalidUserName", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await setUserName(rt, inj, "p1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "left:invalidUserName");
});

test("Operation 3 does not fire: [Set User Name] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await setUserName(rt, inj, "p1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")), "right");
});

test("Operation 10 fires: [Set User Name] answers unknownProfile", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await setUserName(rt, inj, "p9", "a user name")), "left:unknownProfile");
});

test("Operation 10 does not fire: [Set User Name] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await setUserName(rt, inj, "p1", "a user name")), "right");
});

test("Execution Contract Input 3 fires: [Destroy] answers invalidRequest", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await destroy(rt, inj, "x\udc00")), "left:invalidRequest");
});

test("Execution Contract Input 3 does not fire: [Destroy] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await destroy(rt, inj, "p4")), "right");
});

test("Operation 1 fires: [Destroy] answers invalidActor", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await destroy(rt, inj, "  ")), "left:invalidActor");
});

test("Operation 1 does not fire: [Destroy] answers right", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  assert.equal(outcome(await destroy(rt, inj, "p4")), "right");
});

test("case row 122.1: [Create] the normalized email is blank, not a valid email, or over the email cap answers [Invalid Email]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await create(rt, inj, "p4", "  ", "a user name");
  assert.equal(outcome(r), "left:invalidEmail");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 122.2: [Create] the normalized email is blank, not a valid email, or over the email cap answers [Invalid Email]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await create(rt, inj, "p4", "not an email", "a user name");
  assert.equal(outcome(r), "left:invalidEmail");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 122.3: [Create] the normalized email is blank, not a valid email, or over the email cap answers [Invalid Email]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await create(rt, inj, "p4", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx@example.com", "a user name");
  assert.equal(outcome(r), "left:invalidEmail");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 123: [Create] the trimmed user name is over the user name cap answers [Invalid User Name]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await create(rt, inj, "p4", "p4@example.com", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx");
  assert.equal(outcome(r), "left:invalidUserName");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 123: [Set User Name] the trimmed user name is over the user name cap answers [Invalid User Name]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" };
  const r: any = await setUserName(rt, inj, "p1", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx");
  assert.equal(outcome(r), "left:invalidUserName");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 196: [Create] a new actor id and a new email, no user name answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await create(rt, inj, "p9", "p9@example.com", undefined);
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.equal(recs.length, 1);
  assert.deepEqual(recs[0].actorId, "p9");
  assert.deepEqual(recs[0].email, "p9@example.com");
  assert.deepEqual(recs[0].creationInstant, inj.now);
  assert.deepEqual(recs[0].userName, { tag: "none" });
});

test("case row 197: [Create] a new actor id and a new email, with a user name answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await create(rt, inj, "p9", "p9@example.com", "a user name");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.equal(recs.length, 1);
  assert.deepEqual(recs[0].actorId, "p9");
  assert.deepEqual(recs[0].email, "p9@example.com");
  assert.deepEqual(recs[0].creationInstant, inj.now);
  assert.equal(recs.length, 1);
  assert.deepEqual(recs[0].userName, { tag: "given", value: "a user name" });
});

test("case row 198: [Create] a profile already carries the actor id answers [Profile Exists]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" };
  const r: any = await create(rt, inj, "p1", "p4@example.com", "a user name");
  assert.equal(outcome(r), "left:profileExists");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 199: [Create] a profile already carries the normalized email answers [Email Taken]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await create(rt, inj, "p4", "p1@example.com", "a user name");
  assert.equal(outcome(r), "left:emailTaken");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 247: [Set User Name] the profile exists and the trimmed user name is new answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" };
  const r: any = await setUserName(rt, inj, "p1", "a new user name");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.ok(recs.find((x: any) => x.actorId === "p1"));
  assert.deepEqual(recs.find((x: any) => x.actorId === "p1").userName, { tag: "given", value: "a new user name" });
  assert.ok(recs.find((x: any) => x.actorId === "p1"));
  assert.deepEqual(recs.find((x: any) => x.actorId === "p1").actorId, me.actorId);
  assert.deepEqual(recs.find((x: any) => x.actorId === "p1").email, me.email);
  assert.deepEqual(recs.find((x: any) => x.actorId === "p1").creationInstant, me.creationInstant);
});

test("case row 248: [Set User Name] the profile carries a user name and the trimmed user name is blank answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "given", value: "a user name" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = { actorId: "p1", email: "p1@example.com", userName: { tag: "given", value: "a user name" }, creationInstant: "2026-11-20T09:00:00Z" };
  const r: any = await setUserName(rt, inj, "p1", "  ");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.equal(r.value.answer, "ok");
  assert.ok(recs.find((x: any) => x.actorId === "p1"));
  assert.deepEqual(recs.find((x: any) => x.actorId === "p1").userName, { tag: "none" });
});

test("case row 249.1: [Set User Name] the trimmed user name is the profile's own, or blank where the profile carries none answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "given", value: "a user name" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = { actorId: "p1", email: "p1@example.com", userName: { tag: "given", value: "a user name" }, creationInstant: "2026-11-20T09:00:00Z" };
  const r: any = await setUserName(rt, inj, "p1", "  a user name ");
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

test("case row 249.2: [Set User Name] the trimmed user name is the profile's own, or blank where the profile carries none answers ok", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" };
  const r: any = await setUserName(rt, inj, "p1", "  ");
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

test("case row 250: [Set User Name] no profile carries the actor id answers [Unknown Profile]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await setUserName(rt, inj, "p9", "a user name");
  assert.equal(outcome(r), "left:unknownProfile");
  // a refusal is Either's left, which carries no writes: the Effect's none holds by form
});

test("case row 284: [Read Profile] the profile exists answers [Found], its email, user name, display name and creation instant", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" };
  const r: any = await readProfile(rt, inj, "p1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "found", value: { email: me.email, userName: me.userName, displayName: me.userName.tag === "given" ? me.userName.value : me.email, creationInstant: me.creationInstant } });
  assert.deepEqual(ws, []);
});

test("case row 285.1: [Read Profile] no profile carries the actor id, a blank or non-string one included, or the profile was destroyed answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await readProfile(rt, inj, "p9");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 285.2: [Read Profile] no profile carries the actor id, a blank or non-string one included, or the profile was destroyed answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await readProfile(rt, inj, "  ");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 285.3: [Read Profile] no profile carries the actor id, a blank or non-string one included, or the profile was destroyed answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await readProfile(rt, inj, (7 as any));
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 285.4: [Read Profile] no profile carries the actor id, a blank or non-string one included, or the profile was destroyed answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await readProfile(rt, inj, "p9");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 306: [Find By Email] a profile carries the normalized email answers [Found], its owner, user name, display name and creation instant", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" };
  const r: any = await findByEmail(rt, inj, "p1@example.com");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "found", value: { actorId: me.actorId, userName: me.userName, displayName: me.userName.tag === "given" ? me.userName.value : me.email, creationInstant: me.creationInstant } });
  assert.deepEqual(ws, []);
});

test("case row 307.1: [Find By Email] no profile carries it, a blank, non-string or invalid one, or one whose normalized email is over the email cap, included, or the profile was destroyed answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await findByEmail(rt, inj, "p9@example.com");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 307.2: [Find By Email] no profile carries it, a blank, non-string or invalid one, or one whose normalized email is over the email cap, included, or the profile was destroyed answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await findByEmail(rt, inj, "  ");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 307.3: [Find By Email] no profile carries it, a blank, non-string or invalid one, or one whose normalized email is over the email cap, included, or the profile was destroyed answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await findByEmail(rt, inj, (7 as any));
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 307.4: [Find By Email] no profile carries it, a blank, non-string or invalid one, or one whose normalized email is over the email cap, included, or the profile was destroyed answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await findByEmail(rt, inj, "not an email");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 307.5: [Find By Email] no profile carries it, a blank, non-string or invalid one, or one whose normalized email is over the email cap, included, or the profile was destroyed answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await findByEmail(rt, inj, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx@example.com");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 307.6: [Find By Email] no profile carries it, a blank, non-string or invalid one, or one whose normalized email is over the email cap, included, or the profile was destroyed answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await findByEmail(rt, inj, "p4@example.com");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
});

test("case row 349: [Destroy] the profile exists answers [Destroyed], the actor id", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" };
  const r: any = await destroy(rt, inj, "p1");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "destroyed", value: { actorId: "p1" } });
  const erased = ws.filter((x: any) => x.tag === "erase");
  assert.equal(erased.length, 1);
  assert.equal(erased[0].value.actorId, "p1");
  assert.equal(recs.length, 0);
});

test("case row 350: [Destroy] no profile carries the actor id answers [None]", async () => {
  const inj = { now: "2026-11-30T12:00:00Z", profiles: [
      { actorId: "p1", email: "p1@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p2", email: "p2@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" },
      { actorId: "p3", email: "p3@example.com", userName: { tag: "none" }, creationInstant: "2026-11-20T09:00:00Z" }] };
  const me: any = undefined;
  const r: any = await destroy(rt, inj, "p9");
  assert.equal(outcome(r), "right");
  const ws: any[] = r.value.writes;
  const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);
  const appends = ws.filter((x: any) => x.tag === "append");
  const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);
  void me; void recs; void appends; void outs;
  assert.deepEqual(r.value.answer, { tag: "none" });
  assert.deepEqual(ws, []);
  assert.equal(recs.length + outs.length, 0);
});


// -- the property harness: seeded call sequences over an applied store (gen_checks.py) --
const present = (v: any) => v !== undefined && v !== null && !(typeof v === "object" && v.tag === "none");
const val = (v: any) => (v && typeof v === "object" && "tag" in v ? v.value : v);
const firstBad = (xs: any[], bad: (x: any) => boolean) => { const x = xs.find(bad); return x === undefined ? null : JSON.stringify(x).slice(0, 300); };
const mulberry32 = (a: number) => () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const ACTIONS: any = {"Create": {"fn": "create", "inputs": ["actor id", "email", "user name"], "pools": {"actor id": {"vals": ["l1", "l2", "  ", "x\udc00"], "kinds": []}, "email": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "ana@example.com", "bo@example.com", "  Ana@Example.Com ", "not an email", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx@example.com", "  ", "x\udc00"], "kinds": ["text-of-store"]}, "user name": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "user name one", "user name two", "  user name one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Set User Name": {"fn": "setUserName", "inputs": ["actor id", "user name"], "pools": {"actor id": {"vals": ["l1", "l2", "  ", "x\udc00"], "kinds": []}, "user name": {"vals": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy", "user name one", "user name two", "  user name one ", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Read Profile": {"fn": "readProfile", "inputs": ["actor id"], "pools": {"actor id": {"vals": ["l1", "l2", "x\udc00"], "kinds": []}}}, "Find By Email": {"fn": "findByEmail", "inputs": ["email"], "pools": {"email": {"vals": ["ana@example.com", "bo@example.com", "  Ana@Example.Com ", "not an email", "  ", "x\udc00"], "kinds": ["text-of-store"]}}}, "Destroy": {"fn": "destroy", "inputs": ["actor id"], "pools": {"actor id": {"vals": ["l1", "l2", "  ", "x\udc00"], "kinds": []}}}};
const FNS: any = { "create": create, "setUserName": setUserName, "readProfile": readProfile, "findByEmail": findByEmail, "destroy": destroy };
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
      const fromStore = p.kinds.includes("text-of-store") ? h.records().map((t: any) => t.actorId) : [];
      const pool = [...p.vals, ...(p.kinds.includes("key") ? [...keys, ...keys, ...h.deleted] : []), ...fromStore, ...fromStore];
      return pick(pool);
    });
    const inj = { now: new Date(t0 + s * 60000).toISOString().replace(".000Z", "Z"), allocatedProfileId: `n${next}`,
      profiles: h.records() };
    const r: any = await FNS[a.fn](rt, inj, ...args);
    if (r.tag !== "right") continue;
    if (r.value.writes.some((w: any) => w.tag === "record" && w.value.actorId === inj.allocatedProfileId)) next++;
    if (name === null) {
      const before = h.store.get(args[0]);
      const w = r.value.writes.find((w: any) => w.tag === "record");
      h.edits.push({ before, after: w ? w.value : undefined, answer: r.value.answer, input: args[1] });
    }
    for (const w of r.value.writes) {
      if (w.tag === "record") { h.store.set(w.value.actorId, w.value);
        h.versions.set(w.value.actorId, [...(h.versions.get(w.value.actorId) ?? []), w.value]); }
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

CHECKS.push((h) => firstBad(h.records(), (t) => !(present(t.actorId) && present(t.email) && present(t.creationInstant))));
test("Check 1.1 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.1: An auditor MUST find EVERY profile carrying owner, email AND creation instant (State 1).
  assert.equal(await property(0), null);
});

CHECKS.push((h) => firstBad([h.records()], (rs) => ["actorId", "email"].some((f) => new Set(rs.map((t: any) => JSON.stringify(t[f]))).size !== rs.length)));
test("Check 1.2 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.2: An auditor MUST find no two profiles sharing an owner, AND no two sharing an email, at any commit (Invariant 1.1, Invariant 1.2).
  assert.equal(await property(1), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => t.email !== rt.trim(t.email) || /[A-Z]/.test(t.email)));
test("Check 1.3 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.3: An auditor MUST find EVERY profile's email trimmed AND written with no uppercase letter A to Z (Invariant 2.1, Profile 1).
  assert.equal(await property(2), null);
});

CHECKS.push((h) => firstBad(h.versionsByKey(), (vs) => vs.some((v, i) => i > 0 && ["actorId", "email", "creationInstant"].some((f) => JSON.stringify(vs[i - 1][f]) !== JSON.stringify(v[f])))));
test("Check 1.4 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.4: An auditor MUST find, across two successive versions of a profile, the owner, the email AND the creation instant unchanged (Profile 3, Profile 4, Profile 5).
  assert.equal(await property(3), null);
});

CHECKS.push((h) => firstBad(h.records(), (t) => !rt.inValidEmails(t.email)));
test("Check 1.5 holds over 200 seeded sequences of 40 calls", async () => {
  // Check 1.5: An auditor MUST find EVERY profile's email in the valid emails (Invariant 3.1).
  assert.equal(await property(4), null);
});
