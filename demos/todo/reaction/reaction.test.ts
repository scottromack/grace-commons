// ai-built (reaction.sdd): Reaction's React, Withdraw, Clear, Look Up and Count against the page's own rules, case
// tables and examples (library/atoms/reaction.idd at 8f19a676: Operation 1 to 36, Invariant 1.1 and 2.1 to 2.4,
// State 3, Term rival, Term surplus rival, Term person cap, Term item cap, the sections titled Every action, React,
// Withdraw, Clear, Look Up, Count and Example).
import { test } from "node:test";
import assert from "node:assert/strict";
import * as service from "./reaction.service.js";
import { clear, count, lookUp, react, withdraw } from "./reaction.service.js";
import { plans, table } from "./reaction.store.js";
import { rt as runtime } from "../runtime/runtime.js";
import { run, type Atom } from "../store/runner.js";
import { MemoryStore } from "../store/memory.js";

const forum = { ...runtime, reactionSet: ["like", "angry", "love"] };   // the person cap and item cap undeclared
const each = { ...forum, personCap: 1_000_000 };
const r = (p: string, i: string, n: string, status = "held", at = "2026-12-01T00:00:00Z") =>
  ({ personReference: p, itemReference: i, reactionName: n, firstReactedInstant: at, status: { tag: status } });
const reads = (...rs: any[]) => ({ now: "2026-12-16T12:00:00Z", reactions: rs });
const tag = (x: any) => (x.tag === "left" ? `left:${x.value.tag}` : "right");
const NOW = "2026-12-16T12:00:00Z";

test("React refuses in its refuses line's order (Operation 1 to 3, 23 to 25; Execution Contract Refusal 1; the page's examples)", () => {
  assert.equal(tag(react(forum, reads(), "", "post-41", "like")), "left:invalidPersonReference");
  assert.equal(tag(react(forum, reads(), "ana", "   ", "like")), "left:invalidItemReference");
  assert.equal(tag(react(forum, reads(), "ana", "post-41", "")), "left:invalidReactionName");
  assert.equal(tag(react(forum, reads(), "", "", "")), "left:invalidPersonReference");
  assert.equal(tag(react(forum, reads(), 42 as any, "post-41", "like")), "left:invalidPersonReference");
  assert.equal(tag(react(forum, reads(), "ana", 7 as any, "like")), "left:invalidItemReference");
  assert.equal(tag(react(forum, reads(), "ana", "post-41", null as any)), "left:invalidReactionName");
  assert.equal(tag(react(forum, reads(), "a".repeat(1025), "post-41", "like")), "left:invalidPersonReference");
  assert.equal(tag(react(forum, reads(), "ana", "x".repeat(1025), "like")), "left:invalidItemReference");
  assert.equal(tag(react(forum, reads(), "ana", "post-41", "l".repeat(1025))), "left:invalidReactionName");
});

test("React refuses a name outside the reaction set, code point for code point (Operation 4; Execution Contract Input 5)", () => {
  assert.equal(tag(react(forum, reads(), "ana", "post-41", "wow")), "left:invalidReactionName");
  assert.equal(tag(react(forum, reads(), "ana", "post-41", "Like")), "left:invalidReactionName");
  assert.equal(tag(react(runtime, reads(), "ana", "post-41", "like")), "right");   // the default set: like alone
  assert.equal(tag(react(runtime, reads(), "ana", "post-41", "love")), "left:invalidReactionName");
});

test("React records exactly one reaction for a new triple, held, stamped now (Operation 5, 6, 7, 12)", () => {
  const x: any = react(forum, reads(), "ana", "post-41", "like");
  assert.equal(x.value.answer, "ok");
  assert.deepEqual(x.value.writes, [{ tag: "record", value: r("ana", "post-41", "like", "held", NOW) }]);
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

test("React under the default person cap of 1 stands every rival withdrawn in the same commit (Operation 10; Term surplus rival)", () => {
  const x: any = react(forum, reads(r("ana", "post-41", "angry"), r("ana", "post-41", "love", "withdrawn"),
                                    r("bo", "post-41", "angry")), "ana", "post-41", "like");
  assert.deepEqual(x.value.writes, [{ tag: "record", value: r("ana", "post-41", "like", "held", NOW) },
                                    { tag: "record", value: r("ana", "post-41", "angry", "withdrawn") }]);
});

test("React on a held reaction still withdraws a surplus rival held (Operation 9, Operation 10; the case table)", () => {
  const x: any = react(forum, reads(r("ana", "post-41", "like"), r("ana", "post-41", "angry")), "ana", "post-41", "like");
  assert.deepEqual(x.value.writes, [{ tag: "record", value: r("ana", "post-41", "angry", "withdrawn") }]);
});

test("React with rivals fewer than the person cap leaves them (Operation 11)", () => {
  const x: any = react(each, reads(r("ana", "post-41", "angry"), r("ana", "post-41", "love")), "ana", "post-41", "like");
  assert.deepEqual(x.value.writes, [{ tag: "record", value: r("ana", "post-41", "like", "held", NOW) }]);
  const two = { ...forum, personCap: 2 };   // one rival and the call's own: the cap of 2 holds both
  assert.deepEqual((react(two, reads(r("ana", "post-41", "angry")), "ana", "post-41", "like") as any).value.writes,
                   [{ tag: "record", value: r("ana", "post-41", "like", "held", NOW) }]);
});

test("A surplus rival is one the person cap less 1 others follow: the earliest first reacted, the greater name after on a tie (Term surplus rival)", () => {
  const two = { ...forum, reactionSet: ["a", "b", "c", "d"], personCap: 2 };
  // b is first reacted before c, so c follows b: b has 1 follower (no fewer than 2 less 1), c none
  let x: any = react(two, reads(r("ana", "p", "c", "held", "2026-12-02T00:00:00Z"), r("ana", "p", "b", "held", "2026-12-01T00:00:00Z")), "ana", "p", "a");
  assert.deepEqual(x.value.writes.slice(1), [{ tag: "record", value: r("ana", "p", "b", "withdrawn", "2026-12-01T00:00:00Z") }]);
  // one instant: the greater reaction name follows, so c follows b and b is the surplus one
  x = react(two, reads(r("ana", "p", "c"), r("ana", "p", "b")), "ana", "p", "a");
  assert.deepEqual(x.value.writes.slice(1), [{ tag: "record", value: r("ana", "p", "b", "withdrawn") }]);
  // three rivals, a cap of 2: the two followed by one or more stand withdrawn, earliest first; the latest is left
  x = react(two, reads(r("ana", "p", "d", "held", "2026-12-03T00:00:00Z"), r("ana", "p", "b", "held", "2026-12-01T00:00:00Z"),
                       r("ana", "p", "c", "held", "2026-12-02T00:00:00Z")), "ana", "p", "a");
  assert.deepEqual(x.value.writes.slice(1).map((w: any) => w.value.reactionName), ["b", "c"]);
  // a rival withdrawn is no rival, and another person's held reaction is none
  x = react(two, reads(r("ana", "p", "b", "withdrawn"), r("bo", "p", "b"), r("bo", "p", "c")), "ana", "p", "a");
  assert.deepEqual(x.value.writes.slice(1), []);
});

test("React refuses already-reacted where the item holds the item cap of held reactions, none the call's triple (Operation 36)", () => {
  const one = { ...forum, itemCap: 1 };
  assert.equal(tag(react(one, reads(r("bo", "post-41", "like")), "ana", "post-41", "like")), "left:alreadyReacted");
  assert.equal(tag(react(one, reads(r("bo", "post-41", "like")), "ana", "post-41", "angry")), "left:alreadyReacted");
  // the triple's own reaction withdrawn is not held: refused
  assert.equal(tag(react(one, reads(r("bo", "post-41", "like"), r("ana", "post-41", "like", "withdrawn")), "ana", "post-41", "like")),
               "left:alreadyReacted");
  // a withdrawn reaction is not counted, another item's is not counted
  assert.equal(tag(react(one, reads(r("bo", "post-41", "like", "withdrawn"), r("bo", "post-9", "like")), "ana", "post-41", "like")), "right");
  // the person's own rival held counts too, though React would withdraw it (Operation 36 as written)
  assert.equal(tag(react(one, reads(r("ana", "post-41", "angry")), "ana", "post-41", "like")), "left:alreadyReacted");
  const three = { ...forum, itemCap: 3 };
  assert.equal(tag(react(three, reads(r("bo", "post-41", "like"), r("cy", "post-41", "like")), "ana", "post-41", "like")), "right");
  assert.equal(tag(react(three, reads(r("bo", "post-41", "like"), r("cy", "post-41", "like"), r("di", "post-41", "love")), "ana", "post-41", "like")),
               "left:alreadyReacted");
  // the default item cap is 1,000,000
  assert.equal(tag(react(forum, reads(r("bo", "post-41", "like")), "ana", "post-41", "like")), "right");
});

test("React at the item cap with the call's triple held among them answers ok and leaves it (Operation 9; Operation 36 does not reach it)", () => {
  const x: any = react({ ...forum, itemCap: 1 }, reads(r("ana", "post-41", "like")), "ana", "post-41", "like");
  assert.equal(x.value.answer, "ok");
  assert.deepEqual(x.value.writes, []);
});

test("React's already-reacted comes before invalid-reaction-name on its refuses line (Execution Contract Refusal 1)", () => {
  const one = { ...forum, itemCap: 1 }, full = reads(r("bo", "post-41", "like"));
  assert.equal(tag(react(one, full, "ana", "post-41", "wow")), "left:alreadyReacted");   // Operation 4 listed later
  assert.equal(tag(react(one, full, "ana", "post-41", "")), "left:alreadyReacted");   // Operation 3 listed later
  assert.equal(tag(react(one, full, "ana", "", "like")), "left:invalidItemReference");   // Operation 2 listed before
  assert.equal(tag(react(one, full, "", "post-41", "like")), "left:invalidPersonReference");   // Operation 1 listed before
});

test("Withdraw stands a held reaction withdrawn and removes nothing (Operation 13, 16; State 3; Invariant 2.1 to 2.4)", () => {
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

test("Withdraw refuses as a writing action does, takes a name outside the set, and knows no item cap (Operation 1 to 3, 23 to 25)", () => {
  assert.equal(tag(withdraw(forum, reads(), "", "", "")), "left:invalidPersonReference");
  assert.equal(tag(withdraw(forum, reads(), "ana", "", "like")), "left:invalidItemReference");
  assert.equal(tag(withdraw(forum, reads(), "ana", "post-41", " ")), "left:invalidReactionName");
  assert.equal(tag(withdraw(forum, reads(), "ana", "post-41", 3 as any)), "left:invalidReactionName");
  assert.equal(tag(withdraw(forum, reads(), "ana", "post-41", "wow")), "right");
  assert.equal(tag(withdraw({ ...forum, itemCap: 1 }, reads(r("bo", "post-41", "like")), "ana", "post-41", "like")), "right");
});

test("Clear stands every held reaction on the item withdrawn, whoever holds it, and removes nothing (Operation 31, 35; State 3)", () => {
  const x: any = clear(each, reads(r("ana", "post-41", "like"), r("bo", "post-41", "angry"), r("cy", "post-41", "love", "withdrawn"),
                                   r("ana", "post-9", "like")), "post-41");
  assert.equal(x.value.answer, "ok");
  assert.deepEqual(x.value.writes, [{ tag: "record", value: r("ana", "post-41", "like", "withdrawn") },
                                    { tag: "record", value: r("bo", "post-41", "angry", "withdrawn") }]);
});

test("Clear writes nothing on an item no held reaction carries (Operation 32, 35)", () => {
  const x: any = clear(forum, reads(r("ana", "post-41", "like", "withdrawn")), "post-41");
  assert.equal(x.value.answer, "ok");
  assert.deepEqual(x.value.writes, []);
  assert.deepEqual((clear(forum, reads(), "post-41") as any).value.writes, []);
});

test("Clear refuses a blank, over-cap or malformed item reference (Operation 33, 34)", () => {
  assert.equal(tag(clear(forum, reads(r("ana", "", "like")), "")), "left:invalidItemReference");
  assert.equal(tag(clear(forum, reads(), "  ")), "left:invalidItemReference");
  assert.equal(tag(clear(forum, reads(), "x".repeat(1025))), "left:invalidItemReference");
  assert.equal(tag(clear(forum, reads(), 9 as any)), "left:invalidItemReference");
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

test("Count answers an empty list for an item none is held on and for a bad reference (Operation 21, 28; the page's example)", () => {
  const rs = reads(r("ana", "post-41", "like", "withdrawn"));
  assert.deepEqual((count(forum, rs, "post-41") as any).value.answer, []);
  assert.deepEqual((count(forum, rs, "") as any).value.answer, []);
  assert.deepEqual((count(forum, rs, {} as any) as any).value.answer, []);
});

// The page's Example, through the runner and a memory store, so each action's read plan is the one it decides on.
const runner = async (rtOf: any) => {
  const s = new MemoryStore(); await s.declare(table);
  const atom: Atom = { service: service as any, table, plans, rt: rtOf, journal: "reactions_journal" };
  let t = 0;
  const deps = { clock: () => new Date(Date.UTC(2026, 11, 16, 12, 0, ++t)).toISOString(), id: () => `id${t}` };
  const call = async (action: string, ...args: unknown[]) => {
    const out: any = await run(s, atom, deps, action, args);
    return out.tag === "right" ? out.value.answer : `left:${out.value?.tag ?? out.tag}`;
  };
  return call;
};

test("The Example: a forum of like, love and angry keeping the person cap of 1 (the section titled Example)", async () => {
  const call = await runner(forum);
  assert.equal(await call("react", "ana", "post-41", "like"), "ok");
  assert.deepEqual(await call("count", "post-41"), [{ reactionName: "like", tally: 1 }]);
  assert.equal(await call("react", "ana", "post-41", "love"), "ok");   // her like stands withdrawn in the same commit
  assert.deepEqual(await call("count", "post-41"), [{ reactionName: "love", tally: 1 }]);
  assert.equal(await call("withdraw", "ana", "post-41", "love"), "ok");
  assert.deepEqual(await call("count", "post-41"), []);
  assert.equal(await call("react", "bo", "post-41", "angry"), "ok");
  assert.deepEqual(await call("count", "post-41"), [{ reactionName: "angry", tally: 1 }]);
});

test("The Example: a team chat of thanks, done and eyes declaring a person cap of 1,000,000; a repeat changes nothing", async () => {
  const call = await runner({ ...runtime, reactionSet: ["thanks", "done", "eyes"], personCap: 1_000_000 });
  assert.equal(await call("react", "r7", "msg-9", "thanks"), "ok");
  assert.equal(await call("react", "r7", "msg-9", "eyes"), "ok");
  assert.deepEqual(await call("lookUp", "r7", "msg-9"), ["eyes", "thanks"]);
  assert.equal(await call("react", "r7", "msg-9", "thanks"), "ok");
  assert.deepEqual(await call("count", "msg-9"), [{ reactionName: "eyes", tally: 1 }, { reactionName: "thanks", tally: 1 }]);
});

test("Through the runner: the item cap reads every person's held reactions on the item, and Clear frees it (Operation 31, 36)", async () => {
  const call = await runner({ ...forum, itemCap: 1 });
  assert.equal(await call("react", "bo", "post-41", "like"), "ok");
  assert.equal(await call("react", "ana", "post-41", "love"), "left:alreadyReacted");
  assert.equal(await call("react", "bo", "post-41", "like"), "ok");   // the triple held among them (Operation 9)
  assert.equal(await call("clear", "post-41"), "ok");
  assert.deepEqual(await call("count", "post-41"), []);
  assert.deepEqual(await call("lookUp", "bo", "post-41"), []);
  assert.equal(await call("react", "ana", "post-41", "love"), "ok");
  // a React of a person in a reaction name stands that person's reaction held again, undoing the Clear for them alone
  // (the section titled What undoes a write), and the item cap refuses it where another now holds the item's one
  assert.equal(await call("react", "bo", "post-41", "like"), "left:alreadyReacted");
  assert.equal(await call("withdraw", "ana", "post-41", "love"), "ok");
  assert.equal(await call("react", "bo", "post-41", "like"), "ok");
  assert.deepEqual(await call("count", "post-41"), [{ reactionName: "like", tally: 1 }]);
});
