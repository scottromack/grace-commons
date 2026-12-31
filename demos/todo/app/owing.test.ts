// ai-built: the adapter of owed calls (`owing`, in app.ts's driveByRunner) hands the runner the calls the bonds owe after a
// call: the referential integrity checks of a follow-up's keys (Bonds Key 22), the follow-up call, and the on end calls (Key 3).
// Unit `lane: a test that fails where the adapter of owed calls (app.ts's owing) drops the check calls`
// (rounds/side/store-trust/report.md, 3.1): with the checks filtered out, every other test and the storm stayed green, because
// a refusal elsewhere comes first or the check is behind a password the storm leaves out. This one looks at the calls made.
// It spies on each atom's service and reads the order of calls of an `accept` and of a `sign in`, where the page owes checks.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { act, ATOMS, TABLES } from "./app.js";
import { follows } from "./gen/shared_todo_owed.js";
import { type Deps } from "../store/runner.js";
import { type Store } from "../store/store.js";
import { end, shared } from "../store/fixtures.js";

after(end);
let ids = 0;
const clock = Date.parse("2026-11-30T12:00:00Z");
const deps = (): Deps => ({ clock: () => new Date(clock).toISOString(), id: () => `owe${++ids}` });
const ok = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };

/** Each atom's service, spied on: the names of the calls made, "<Atom name> <method>", in order. */
const calls: string[] = [];
for (const [name, a] of Object.entries(ATOMS)) {
  ATOMS[name] = { ...a, service: new Proxy(a.service, {
    get: (t, k: string) => (typeof t[k] === "function" ? (...x: any[]) => { calls.push(`${name} ${k}`); return t[k](...x); } : t[k]) }) };
}
const made = async (f: () => Promise<unknown>): Promise<string[]> => { calls.length = 0; await f(); return [...calls]; };
const inOrder = (got: string[], want: string[]) => {
  let at = -1;
  for (const w of want) {
    const i = got.indexOf(w, at + 1);
    assert.ok(i > at, `${w} is not made after ${at < 0 ? "the start" : got[at]}: ${got.join(", ")}`);
    at = i;
  }
};
const signUp = async (s: Store, email: string, name: string) => {
  const sent: any[] = [];
  ok(await act(s, deps(), "request sign up", null, { email }, (m) => sent.push(m)));
  const link = sent.pop();
  const issued = ok(await act(s, deps(), "finish sign up", null,
    { "actor id": link.actorId, "link token": link.token, email, password: `${name} pass phrase long`, "user name": name }));
  return { session: issued.value.sessionTokenDigest, actor: link.actorId, email, password: `${name} pass phrase long` };
};
// one set of tables for the file, declared once and emptied by each test (unit `tests: the hand tests of the to-do app on XTDB share the one set of tables too`)
const store = async (): Promise<Store> => shared(TABLES);

test("the page owes checks of two follow-ups, and the adapter hands the runner each one", () => {
  // the owed table is printed from the bond lines: the test reads what it expects from it, so a page that owes more is tested
  const checks = Object.entries(follows).flatMap(([call, fs]) => fs.flatMap((f) => f.checks.map((c) => `${call}: ${c.atom} ${c.action}`)));
  assert.deepEqual(checks.sort(), ["Credential Verify: Actor Identity Read Actor", "Credential Verify: Credential Read",
    "Invitation Accept: Actor Identity Read Actor"]);
});

test("sign in: the checks of the session's keys are made after the credential is verified and before the session is issued", async () => {
  const s = await store();
  const ann = await signUp(s, "ann@example.org", "Ann");
  const got = await made(async () => ok(await act(s, deps(), "sign in", null, { email: ann.email, password: ann.password })));
  inOrder(got, ["Credential verify", "Actor Identity readActor", "Credential read", "Session issue"]);
});

test("accept: the check of the accepting identity is made after the invitation is accepted and before the grant", async () => {
  const s = await store();
  const ann = await signUp(s, "ann@example.org", "Ann"), bea = await signUp(s, "bea@example.org", "Bea");
  const list = ok(await act(s, deps(), "make list", ann.session, { name: "Home" }));
  const sent: any[] = [];
  ok(await act(s, deps(), "invite", ann.session, { "list id": list, email: bea.email }, (m) => sent.push(m)));
  const got = await made(async () => ok(await act(s, deps(), "accept", bea.session, { "invitation token": sent[0].token })));
  inOrder(got, ["Invitation accept", "Actor Identity readActor", "Permissions grant"]);
});
