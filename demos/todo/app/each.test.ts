// ai-built: a call made for each of nothing goes on (unit `build: the to-do actions that call for each record run on the runner`,
// step 5). An action whose step asks for one call for each record of an earlier answer asks for none where the answer holds
// none: the runner has no call to make for that plan and goes on to the next (runner_form.v's `empty_goes_on`), and the
// action answers as it does where the answer holds records. One test for each action that moved, on a list with nothing for
// its calls to run on.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { act, ATOMS, TABLES } from "./app.js";
import { runApp, type Deps } from "../store/runner.js";
import { type Store } from "../store/store.js";
import { end, shared } from "../store/fixtures.js";

after(end);
let ids = 0;
const clock = Date.parse("2026-11-30T12:00:00Z");
const deps = (): Deps => ({ clock: () => new Date(clock).toISOString(), id: () => `each${++ids}` });
// one set of tables for the file, declared once and emptied by each test (unit `tests: the hand tests of the to-do app on XTDB share the one set of tables too`)
const store = async (): Promise<Store> => shared(TABLES);
const ok = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };
const refused = (o: any) => { assert.equal(o.tag, "left", JSON.stringify(o)); return o.value.tag; };
const signUp = async (s: Store, email: string, name: string): Promise<{ session: string; actor: string }> => {
  const sent: any[] = [];
  ok(await act(s, deps(), "request sign up", null, { email }, (m) => sent.push(m)));
  const link = sent.pop();
  const issued = ok(await act(s, deps(), "finish sign up", null,
    { "actor id": link.actorId, "link token": link.token, email, password: `${name} pass phrase long`, "user name": name }));
  return { session: issued.value.sessionTokenDigest, actor: link.actorId };
};
const sharedWith = async (s: Store, A: { session: string }, B: { session: string }, l: string, email: string) => {
  const sent: any[] = [];
  ok(await act(s, deps(), "invite", A.session, { "list id": l, email }, (m) => sent.push(m)));
  return ok(await act(s, deps(), "accept", B.session, { "invitation token": sent[0].token }));
};

test("leave list on a list with no task: the call for each task of the list's order is made for none, and the person leaves (App permission 2; App check 82)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  await sharedWith(s, A, B, l, "bea@example.com");
  assert.deepEqual(ok(await act(s, deps(), "leave list", B.session, { "list id": l })), { tag: "ok" });
  assert.equal(refused(await act(s, deps(), "read list", B.session, { "list id": l })), "denied");
  assert.deepEqual(ok(await act(s, deps(), "read my lists", B.session, {})), []);
});
