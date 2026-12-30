// ai-built (reaction.sdd): what the service decides where its read holds more than the runner's read plans hand it, an
// assertion about the code and not the page, so no row of the page's table of runs says it (the table is run through the
// runner, whose plans read only the item's held reactions, the pair's, or the triple's: reaction.test.ts, generated).
import { test } from "node:test";
import assert from "node:assert/strict";
import { clear, count, lookUp, react } from "./reaction.service.js";
import { rt as runtime } from "../runtime/runtime.js";

const forum = { ...runtime, reactionSet: ["like", "angry", "love"] };
const r = (p: string, i: string, n: string, status = "held") =>
  ({ personReference: p, itemReference: i, reactionName: n, firstReactedInstant: "2026-12-01T00:00:00Z", status: { tag: status } });
const reads = (...rs: any[]) => ({ now: "2026-12-16T12:00:00Z", reactions: rs });

test("React counts the held reactions of its own item alone against the item cap (Operation 36)", () => {
  const x: any = react({ ...forum, itemCap: 1 }, reads(r("bo", "post-9", "like"), r("bo", "post-41", "like", "withdrawn")), "ana", "post-41", "like");
  assert.equal(x.tag, "right");
});

test("Clear stands withdrawn the held reactions of its own item alone, and writes nothing for the rest (Operation 31, 32)", () => {
  const x: any = clear(forum, reads(r("ana", "post-41", "like"), r("ana", "post-9", "like"), r("bo", "post-41", "love", "withdrawn")), "post-41");
  assert.deepEqual(x.value.writes, [{ tag: "record", value: r("ana", "post-41", "like", "withdrawn") }]);
});

test("Look Up answers the held names of its own pair alone, and Count the held reactions of its own item alone (Operation 17, 20)", () => {
  const rs = reads(r("ana", "post-41", "like"), r("bo", "post-41", "love"), r("ana", "post-9", "angry"), r("ana", "post-41", "angry", "withdrawn"));
  assert.deepEqual((lookUp(forum, rs, "ana", "post-41") as any).value.answer, ["like"]);
  assert.deepEqual((count(forum, rs, "post-41") as any).value.answer, [{ reactionName: "like", tally: 1 }, { reactionName: "love", tally: 1 }]);
});

test("A withdrawn reaction is no rival of a React, so a surplus rival is a held one (Term rival)", () => {
  const two = { ...forum, reactionSet: ["a", "b", "c"], personCap: 2 };
  const x: any = react(two, reads(r("ana", "p", "b"), { ...r("ana", "p", "c", "withdrawn"), firstReactedInstant: "2026-12-02T00:00:00Z" }), "ana", "p", "a");
  assert.deepEqual(x.value.writes.map((w: any) => w.value.reactionName), ["a"]);
});
