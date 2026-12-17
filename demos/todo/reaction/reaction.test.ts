// ai-built (reaction.sdd): Reaction's React, Withdraw, Look Up and Count against the page's own rules, case tables and
// examples (library/atoms/reaction.idd: Operation 1 to 30, Invariant 1.1 and 2.1 to 2.4, the sections titled React,
// Withdraw, Look Up and Count).
import { test } from "node:test";
import assert from "node:assert/strict";
import { count, lookUp, react, withdraw } from "./reaction.service.js";
import { rt as runtime } from "../runtime/runtime.js";

const forum = { ...runtime, reactionSet: ["like", "angry", "love"], holdingRule: "one-per-item" };
const each = { ...forum, holdingRule: "one-of-each" };
const r = (p: string, i: string, n: string, status = "held", at = "2026-12-01T00:00:00Z") =>
  ({ personReference: p, itemReference: i, reactionName: n, firstReactedInstant: at, status: { tag: status } });
const reads = (...rs: any[]) => ({ now: "2026-12-16T12:00:00Z", reactions: rs });
const tag = (x: any) => (x.tag === "left" ? `left:${x.value.tag}` : "right");

test("React refuses in its refuses line's order (Operation 1 to 3, 23 to 25; the page's examples)", () => {
  assert.equal(tag(react(forum, reads(), "", "post-41", "like")), "left:invalidPersonReference");
  assert.equal(tag(react(forum, reads(), "ana", "   ", "like")), "left:invalidItemReference");
  assert.equal(tag(react(forum, reads(), "ana", "post-41", "")), "left:invalidReactionName");
  assert.equal(tag(react(forum, reads(), "", "", "")), "left:invalidPersonReference");
  assert.equal(tag(react(forum, reads(), 42 as any, "post-41", "like")), "left:invalidPersonReference");
  assert.equal(tag(react(forum, reads(), "ana", 7 as any, "like")), "left:invalidItemReference");
  assert.equal(tag(react(forum, reads(), "ana", "post-41", null as any)), "left:invalidReactionName");
  assert.equal(tag(react(forum, reads(), "a".repeat(1025), "post-41", "like")), "left:invalidPersonReference");
  assert.equal(tag(react(forum, reads(), "ana", "x".repeat(1025), "like")), "left:invalidItemReference");
});

test("React refuses a name outside the reaction set, code point for code point (Operation 4; Identity 7)", () => {
  assert.equal(tag(react(forum, reads(), "ana", "post-41", "wow")), "left:invalidReactionName");
  assert.equal(tag(react(forum, reads(), "ana", "post-41", "Like")), "left:invalidReactionName");
  assert.equal(tag(react(runtime, reads(), "ana", "post-41", "like")), "right");   // the default set: like alone
  assert.equal(tag(react(runtime, reads(), "ana", "post-41", "love")), "left:invalidReactionName");
});

test("React records exactly one reaction for a new triple, held, stamped now (Operation 5, 6, 7, 12)", () => {
  const x: any = react(forum, reads(), "ana", "post-41", "like");
  assert.equal(x.value.answer, "ok");
  assert.deepEqual(x.value.writes, [{ tag: "record", value: r("ana", "post-41", "like", "held", "2026-12-16T12:00:00Z") }]);
});

test("React stands a withdrawn reaction held, its other fields standing (Operation 8; Invariant 2.1 to 2.4)", () => {
  const x: any = react(forum, reads(r("ana", "post-41", "like", "withdrawn")), "ana", "post-41", "like");
  assert.deepEqual(x.value.writes, [{ tag: "record", value: r("ana", "post-41", "like", "held") }]);
});

test("React leaves a held reaction as it is (Operation 9)", () => {
  const x: any = react(forum, reads(r("ana", "post-41", "like")), "ana", "post-41", "like");
  assert.equal(x.value.answer, "ok");
  assert.deepEqual(x.value.writes, []);
});

test("React under one-per-item stands every rival withdrawn in the same commit (Operation 10; Term rival)", () => {
  const x: any = react(forum, reads(r("ana", "post-41", "angry"), r("ana", "post-41", "love", "withdrawn"),
                                    r("bo", "post-41", "angry")), "ana", "post-41", "like");
  assert.deepEqual(x.value.writes, [{ tag: "record", value: r("ana", "post-41", "like", "held", "2026-12-16T12:00:00Z") },
                                    { tag: "record", value: r("ana", "post-41", "angry", "withdrawn") }]);
});

test("React under one-of-each leaves the rivals (Operation 11)", () => {
  const x: any = react(each, reads(r("ana", "post-41", "angry")), "ana", "post-41", "like");
  assert.deepEqual(x.value.writes, [{ tag: "record", value: r("ana", "post-41", "like", "held", "2026-12-16T12:00:00Z") }]);
});

test("Withdraw stands a held reaction withdrawn and removes nothing (Operation 13, 16; State 3)", () => {
  const x: any = withdraw(forum, reads(r("ana", "post-41", "like")), "ana", "post-41", "like");
  assert.equal(x.value.answer, "ok");
  assert.deepEqual(x.value.writes, [{ tag: "record", value: r("ana", "post-41", "like", "withdrawn") }]);
});

test("Withdraw writes nothing on a withdrawn reaction or a triple with none (Operation 14, 15; the page's example)", () => {
  assert.deepEqual((withdraw(forum, reads(r("ana", "post-41", "like", "withdrawn")), "ana", "post-41", "like") as any).value.writes, []);
  const x: any = withdraw(forum, reads(), "ana", "post-41", "angry");
  assert.equal(x.value.answer, "ok");
  assert.deepEqual(x.value.writes, []);
});

test("Withdraw refuses as React does, and takes a name outside the set (Operation 1 to 3; Operation 4 is React's)", () => {
  assert.equal(tag(withdraw(forum, reads(), "", "", "")), "left:invalidPersonReference");
  assert.equal(tag(withdraw(forum, reads(), "ana", "", "like")), "left:invalidItemReference");
  assert.equal(tag(withdraw(forum, reads(), "ana", "post-41", " ")), "left:invalidReactionName");
  assert.equal(tag(withdraw(forum, reads(), "ana", "post-41", "wow")), "right");
});

test("Look Up answers the held names of the pair in code point order, and writes nothing (Operation 17, 19, 29)", () => {
  const x: any = lookUp(each, reads(r("ana", "post-41", "love"), r("ana", "post-41", "angry"), r("ana", "post-41", "like", "withdrawn"),
                                    r("bo", "post-41", "like"), r("ana", "post-9", "like")), "ana", "post-41");
  assert.deepEqual(x.value.answer, ["angry", "love"]);
  assert.deepEqual(x.value.writes, []);
});

test("Look Up answers an empty list for a pair none holds and for a bad reference (Operation 18, 26, 27)", () => {
  const rs = reads(r("ana", "post-41", "like"));
  assert.deepEqual((lookUp(forum, rs, "bo", "post-41") as any).value.answer, []);
  assert.deepEqual((lookUp(forum, rs, "", "post-41") as any).value.answer, []);
  assert.deepEqual((lookUp(forum, rs, "ana", 5 as any) as any).value.answer, []);
  assert.deepEqual((lookUp(forum, rs, "ana", "x".repeat(1025)) as any).value.answer, []);
});

test("Count answers each held name on the item with its tally, in code point order (Operation 20, 22, 30)", () => {
  const x: any = count(each, reads(r("ana", "post-41", "like"), r("bo", "post-41", "like"), r("cy", "post-41", "angry"),
                                   r("di", "post-41", "love", "withdrawn"), r("ana", "post-9", "love")), "post-41");
  assert.deepEqual(x.value.answer, [{ reactionName: "angry", tally: 1 }, { reactionName: "like", tally: 2 }]);
  assert.deepEqual(x.value.writes, []);
});

test("Count answers an empty list for an item none is held on and for a bad reference (Operation 21, 28)", () => {
  const rs = reads(r("ana", "post-41", "like", "withdrawn"));
  assert.deepEqual((count(forum, rs, "post-41") as any).value.answer, []);
  assert.deepEqual((count(forum, rs, "") as any).value.answer, []);
  assert.deepEqual((count(forum, rs, {} as any) as any).value.answer, []);
});
