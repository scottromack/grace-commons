// ai-built: the to-do app's first slice, tested from the page (app.sdd; library/apps/shared-todo/index.md): each row against a
// store seeded through the atoms' own actions, the refusal order, a caller's session from Session's Issue in the
// test's own setup (no person or password is made up inside the app).
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { act, ATOMS, AGENTS_ACTIONS, TABLES, deploymentAction, openAgentSession } from "./app.js";
import { runApp, type Deps } from "../store/runner.js";
import { type Store } from "../store/store.js";
import { end, fresh, kind } from "../store/fixtures.js";
import { rt } from "../runtime/runtime.js";

after(end);
let ids = 0;
let clock = Date.parse("2026-11-30T12:00:00Z");
const deps = (): Deps => ({ clock: () => new Date(clock).toISOString(), id: () => `id${++ids}` });
// the deployment opens the app place before the app's first action (App permission 38, 39)
// every store the tests make, kept for the follow-ups' check at the end of the file
const made: (Store & { prefix?: string })[] = [];
const store = async (): Promise<Store> => { const s = fresh(); made.push(s); for (const t of TABLES) await s.declare(t); return s; };
/** A session for a person, from Session's Issue as the sign-in row's follow-up gives it (its credential opaque). */
const signIn = async (s: Store, who: string): Promise<string> => {
  // the caller's actor first, Actor Identity's Mint Actor Id with the id `who`: the page checks it by Read Actor (Bonds Key 22)
  await runApp(s, { ...deps(), id: () => who }, async (call) => call(ATOMS["Actor Identity"], "mintActorId", []), []);
  const out: any = await runApp(s, deps(), async (call) =>
    call(ATOMS.Session, "issue", [who, `cred-${who}`, "shared todo", null]), []);
  assert.equal(out.tag, "right");
  return out.value.answer.value.sessionTokenDigest;
};
const ok = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };
const refused = (o: any) => { assert.equal(o.tag, "left", JSON.stringify(o)); return o.value.tag; };
/** read list's tasks: its answer carries them beside the persons on the list, its author and, to the author, the
 *  pending invitations (App check 13, 55 to 63). */
const tasksOf = (o: any) => ok(o).tasks;

test("make list, then read my lists answers it with its name and author, a new list at the bottom (App check 6, 11, 52)", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l2 = ok(await act(s, deps(), "make list", a, { name: "work" }));
  const l1 = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const mine = ok(await act(s, deps(), "read my lists", a, {}));
  // the caller's order of lists: make list places each new list at the bottom (Term list touch)
  assert.deepEqual(mine.map((l: any) => l.listId), [l2, l1]);
  assert.ok(mine.every((l: any) => l.author === "ana"));
});

test("add task places each new task at the bottom; read list answers them in order with places", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const t1 = ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  const t2 = ok(await act(s, deps(), "add task", a, { "list id": l, description: "eggs" }));
  const read = tasksOf(await act(s, deps(), "read list", a, { "list id": l }));
  assert.deepEqual(read.map((t: any) => [t.taskId, t.place]), [[t1, 1], [t2, 2]]);
});

test("read list keeps each task's number in the whole sequence: a removed task between two others leaves its number out of the places, and the others are not renumbered (the read list row)", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const t1 = ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  const t2 = ok(await act(s, deps(), "add task", a, { "list id": l, description: "eggs" }));
  const t3 = ok(await act(s, deps(), "add task", a, { "list id": l, description: "tea" }));
  ok(await act(s, deps(), "delete task", a, { "list id": l, "task id": t2 }));
  const read = tasksOf(await act(s, deps(), "read list", a, { "list id": l }));
  assert.deepEqual(read.map((t: any) => [t.taskId, t.place]), [[t1, 1], [t3, 3]]);
});

test("complete, then move task of a done task answers not-known (App check 5); reopen task undoes complete", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const t = ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  ok(await act(s, deps(), "complete", a, { "list id": l, "task id": t }));
  assert.equal(refused(await act(s, deps(), "move task", a, { "list id": l, "task id": t, place: 1 })), "notKnown");
  ok(await act(s, deps(), "reopen task", a, { "list id": l, "task id": t }));
  ok(await act(s, deps(), "move task", a, { "list id": l, "task id": t, place: 1 }));
});

test("the refusal order: invalid, then denied, then the malformed input's, then not-known", async () => {
  const s = await store(); const a = await signIn(s, "ana"); const b = await signIn(s, "bo");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  assert.equal(refused(await act(s, deps(), "rename list", "no such session", { "list id": l, name: "x" })), "invalid");
  assert.equal(refused(await act(s, deps(), "rename list", b, { "list id": l, name: "x" })), "denied");
  assert.equal(refused(await act(s, deps(), "rename list", a, { "list id": l, name: 7 })), "invalidRequest");
  assert.equal(refused(await act(s, deps(), "edit task", a, { "list id": l, "task id": "no such task", "new description": "x" })),
               "notKnown");
});

test("delete list ends its tasks and its sequence in one transaction; read my lists no longer answers it", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  ok(await act(s, deps(), "delete list", a, { "list id": l }));
  assert.deepEqual(ok(await act(s, deps(), "read my lists", a, {})), []);
  const snap = await s.snapshot();
  assert.deepEqual((await s.readSet(snap, ATOMS["task Ordering"].table, [])).length, 0);
});

test("sign out: the session's next action answers invalid (App answer 1)", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  ok(await act(s, deps(), "sign out", a, {}));
  assert.equal(refused(await act(s, deps(), "make list", a, { name: "home" })), "invalid");
});

// The Jobs' checks (library/apps/shared-todo/index.md, ## Jobs), one acceptance test each. Job 2 is cut for 1.1; Job 6 (sign
// up, sign in, reset) waits for Credential and Notification, which are not built.
const DAY = 86_400_000;

test("Job 1, keep work in priority order: the author reads the list in the author's order", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const t1 = ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  const t2 = ok(await act(s, deps(), "add task", a, { "list id": l, description: "eggs" }));
  const t3 = ok(await act(s, deps(), "add task", a, { "list id": l, description: "bread" }));
  ok(await act(s, deps(), "move task", a, { "list id": l, "task id": t3, place: 1 }));
  ok(await act(s, deps(), "move task", a, { "list id": l, "task id": t1, place: 3 }));
  const read = tasksOf(await act(s, deps(), "read list", a, { "list id": l }));
  assert.deepEqual(read.map((t: any) => [t.taskId, t.place]), [[t3, 1], [t2, 2], [t1, 3]]);
  // a task the author removes and restores comes back in its place (Jobs 1's check)
  ok(await act(s, deps(), "delete task", a, { "list id": l, "task id": t2 }));
  assert.ok(!tasksOf(await act(s, deps(), "read list", a, { "list id": l })).some((t: any) => t.taskId === t2));
  ok(await act(s, deps(), "restore task", a, { "list id": l, "task id": t2 }));
  assert.deepEqual(tasksOf(await act(s, deps(), "read list", a, { "list id": l })).map((t: any) => [t.taskId, t.place]),
                   [[t3, 1], [t2, 2], [t1, 3]]);
  // unless it is a done task past its week (App check 13): restored, and not shown
  ok(await act(s, deps(), "complete", a, { "list id": l, "task id": t2 }));
  ok(await act(s, deps(), "delete task", a, { "list id": l, "task id": t2 }));
  clock += 7 * DAY + 1000;
  const a2 = await signIn(s, "ana");
  ok(await act(s, deps(), "restore task", a2, { "list id": l, "task id": t2 }));
  assert.ok(!tasksOf(await act(s, deps(), "read list", a2, { "list id": l })).some((t: any) => t.taskId === t2));
});

test("Job 3, know what is done and by whom: completer shown, crossed out a week, reopen, a second check-off refused", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  ok(await runApp(s, deps(), async (call) => call(ATOMS.Profile, "create", ["ana", "ana@example.org", "Ana"]), []));
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const t = ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  ok(await act(s, deps(), "add task", a, { "list id": l, description: "eggs" }));
  ok(await act(s, deps(), "complete", a, { "list id": l, "task id": t }));
  const done = tasksOf(await act(s, deps(), "read list", a, { "list id": l })).find((x: any) => x.taskId === t);
  assert.equal(done.state.tag, "done");
  assert.deepEqual([done.completedBy.value, done.completedByShownName], ["ana", "Ana"]);
  // a second check-off inside the week: Task refuses it for complete; move answers not-known (App check 5)
  assert.equal(refused(await act(s, deps(), "complete", a, { "list id": l, "task id": t })), "notPending");
  assert.equal(refused(await act(s, deps(), "move task", a, { "list id": l, "task id": t, place: 2 })), "notKnown");
  // reopen task unchecks it
  ok(await act(s, deps(), "reopen task", a, { "list id": l, "task id": t }));
  assert.notEqual(tasksOf(await act(s, deps(), "read list", a, { "list id": l })).find((x: any) => x.taskId === t).state.tag, "done");
  // crossed out a week, then gone: past the week a check-off and a move answer not-known (App check 7)
  ok(await act(s, deps(), "complete", a, { "list id": l, "task id": t }));
  // not while its words are taken: a pending task of the list with the same words refuses the reopen (Task
  // Operation 64)
  const t2 = ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  assert.equal(refused(await act(s, deps(), "reopen task", a, { "list id": l, "task id": t })), "duplicateActive");
  ok(await act(s, deps(), "delete task", a, { "list id": l, "task id": t2 }));
  clock += 7 * DAY;
  const a2 = await signIn(s, "ana");
  assert.ok(tasksOf(await act(s, deps(), "read list", a2, { "list id": l })).some((x: any) => x.taskId === t));
  clock += 1000;
  assert.ok(!tasksOf(await act(s, deps(), "read list", a2, { "list id": l })).some((x: any) => x.taskId === t));
  assert.equal(refused(await act(s, deps(), "complete", a2, { "list id": l, "task id": t })), "notKnown");
  assert.equal(refused(await act(s, deps(), "move task", a2, { "list id": l, "task id": t, place: 1 })), "notKnown");
  // and reopen task answers not-known past its week (Jobs 3's check)
  assert.equal(refused(await act(s, deps(), "reopen task", a2, { "list id": l, "task id": t })), "notKnown");
});

test("Job 4, keep it the author's list: a non-author's rename, delete list, add, edit, reorder or delete is refused", async () => {
  const s = await store(); const a = await signIn(s, "ana"); const b = await signIn(s, "bo");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const t = ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  const tries: [string, Record<string, unknown>][] = [
    ["rename list", { "list id": l, name: "mine" }], ["delete list", { "list id": l }],
    ["add task", { "list id": l, description: "x" }], ["edit task", { "list id": l, "task id": t, "new description": "x" }],
    ["move task", { "list id": l, "task id": t, place: 1 }], ["delete task", { "list id": l, "task id": t }],
  ];
  for (const [action, input] of tries) assert.equal(refused(await act(s, deps(), action, b, input)), "denied", action);
  const read = tasksOf(await act(s, deps(), "read list", a, { "list id": l }));
  assert.deepEqual(read.map((x: any) => [x.taskId, x.description]), [[t, "milk"]]);
});

test("Job 5, see my lists: a person sees every list they may read, by its name and its author, and no other list", async () => {
  const s = await store(); const a = await signIn(s, "ana"); const b = await signIn(s, "bo");
  ok(await runApp(s, deps(), async (call) => call(ATOMS.Profile, "create", ["ana", "ana@example.org", "Ana"]), []));
  const la = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const lb = ok(await act(s, deps(), "make list", b, { name: "work" }));
  const mine = ok(await act(s, deps(), "read my lists", a, {}));
  assert.deepEqual(mine.map((x: any) => [x.listId, x.name, x.author, x.authorShownName]), [[la, "home", "ana", "Ana"]]);
  const theirs = ok(await act(s, deps(), "read my lists", b, {}));
  // bo holds no profile: Read Profile answers none, so the author's shown name is `a former member` (Term shown name)
  assert.deepEqual(theirs.map((x: any) => [x.listId, x.name, x.author, x.authorShownName]), [[lb, "work", "bo", "a former member"]]);
});

test("Job 5, the open count: read my lists answers each list with its pending tasks counted, a done or a removed one not (App check 19)", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const empty = ok(await act(s, deps(), "make list", a, { name: "work" }));
  ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  ok(await act(s, deps(), "add task", a, { "list id": l, description: "eggs" }));
  const done = ok(await act(s, deps(), "add task", a, { "list id": l, description: "bread" }));
  const gone = ok(await act(s, deps(), "add task", a, { "list id": l, description: "jam" }));
  ok(await act(s, deps(), "complete", a, { "list id": l, "task id": done }));
  ok(await act(s, deps(), "delete task", a, { "list id": l, "task id": gone }));
  const mine = ok(await act(s, deps(), "read my lists", a, {}));
  const count = Object.fromEntries(mine.map((x: any) => [x.listId, x.pendingTaskCount]));
  assert.deepEqual(count, { [l]: 2, [empty]: 0 });
  ok(await act(s, deps(), "reopen task", a, { "list id": l, "task id": done }));
  const again = ok(await act(s, deps(), "read my lists", a, {}));
  assert.equal(again.find((x: any) => x.listId === l).pendingTaskCount, 3);
});

test("a task carries a note: add task gives it, edit task replaces it, a blank new note leaves none (Task Operation 77, 80)", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const t = ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk", note: "  the oat kind " }));
  const plain = ok(await act(s, deps(), "add task", a, { "list id": l, description: "eggs" }));
  const note = async (id: string) =>
    tasksOf(await act(s, deps(), "read list", a, { "list id": l })).find((x: any) => x.taskId === id).note;
  assert.deepEqual(await note(t), { tag: "given", value: "the oat kind" });
  assert.deepEqual(await note(plain), { tag: "none" });
  // the same words, a new note: the note alone changes
  ok(await act(s, deps(), "edit task", a, { "list id": l, "task id": t, "new description": "milk", "new note": "two litres" }));
  assert.deepEqual(await note(t), { tag: "given", value: "two litres" });
  ok(await act(s, deps(), "edit task", a, { "list id": l, "task id": t, "new description": "milk", "new note": "  " }));
  assert.deepEqual(await note(t), { tag: "none" });
  const long = "x".repeat(4097);
  assert.equal(refused(await act(s, deps(), "add task", a, { "list id": l, description: "jam", note: long })), "invalidNote");
});

test("make list grants the author both scopes, as two calls (its row); read list carries no shown name for a pending task", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const l = ok(await act(s, deps(), "make list", a, { name: "home" }));
  const snap = await s.snapshot();
  const scopes = (await s.readSet(snap, ATOMS.Permissions.table, [])).map((g: any) => g.record.actionScope).sort();
  assert.deepEqual(scopes, [`${l}:author`, `${l}:member`]);
  ok(await act(s, deps(), "add task", a, { "list id": l, description: "milk" }));
  const [t] = tasksOf(await act(s, deps(), "read list", a, { "list id": l }));
  assert.equal("completedByShownName" in t, false);
});

test("delete list answers List's Delete List's answer, with tasks or with none (App answer 3)", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  const empty = ok(await act(s, deps(), "make list", a, { name: "empty" }));
  const full = ok(await act(s, deps(), "make list", a, { name: "full" }));
  ok(await act(s, deps(), "add task", a, { "list id": full, description: "milk" }));
  const e = await act(s, deps(), "delete list", a, { "list id": empty });
  const f = await act(s, deps(), "delete list", a, { "list id": full });
  assert.deepEqual(ok(e), ok(f));
  assert.deepEqual(ok(await act(s, deps(), "read my lists", a, {})), []);
});

// The second slice: the sign-in actions (sign in, request sign up). A person is seeded through the atoms' own actions
// in the test's setup (Actor Identity's Mint Actor Id, Profile's Create, Credential's Register of a password), as the
// finish sign up row makes one; no person or password is made up inside the app.
import { registerPasswordSeam } from "./host.js";
const seedPerson = async (s: Store, email: string, password: string): Promise<string> => {
  const out: any = await runApp(s, deps(), async (call) => {
    const actor = await call(ATOMS["Actor Identity"], "mintActorId", []);
    await call(ATOMS.Profile, "create", [actor, email, ""]);
    // a password registers with Credential's no expiry, as the sign-up rows register one (Credential Operation 85; a
    // blank expiry instant of a type the settings table gives no default validity answers invalid-request, Operation 87)
    await call(ATOMS.Credential, "register", [actor, password, "password", rt.noExpiry], { seam: registerPasswordSeam(password) });
    return actor;
  }, []);
  assert.equal(out.tag, "right", JSON.stringify(out));
  return out.value.answer;
};

test("sign in: the right password issues a session that Validate takes (Job 6)", async () => {
  const s = await store(); await seedPerson(s, "ana@example.com", "correct horse");
  const issued = ok(await act(s, deps(), "sign in", null, { email: "Ana@Example.com ", password: "correct horse" }));
  assert.equal(issued.tag, "issued");
  ok(await act(s, deps(), "read my lists", issued.value.sessionTokenDigest, {}));
});

test("sign in: a wrong password and an unknown email answer the same failed-verification, nothing written (App answer 2, 13, 14)", async () => {
  const s = await store(); await seedPerson(s, "ana@example.com", "correct horse");
  const wrong: any = await act(s, deps(), "sign in", null, { email: "ana@example.com", password: "battery" });
  const none: any = await act(s, deps(), "sign in", null, { email: "bob@example.com", password: "battery" });
  assert.deepEqual([wrong.tag, wrong.value.tag], ["left", "failedVerification"]);
  assert.deepEqual(none.value, wrong.value);
  const sessions: any = await runApp(s, deps(), async (call) => call(ATOMS.Session, "read", [{}]), []);
  assert.deepEqual(sessions.value?.answer ?? [], []);
});

test("request sign up: a new email answers ok, registers a sign-up link and mails it after commit (App answer 4, 6, 19)", async () => {
  const s = await store(); const sent: any[] = [];
  const out = ok(await act(s, deps(), "request sign up", null, { email: " New@Example.com" }, (m) => sent.push(m)));
  assert.deepEqual(out, { tag: "ok" });
  assert.equal(sent.length, 1);
  assert.equal(sent[0].email, "new@example.com");
  assert.match(sent[0].token, /^[A-Za-z0-9_-]{22}$/);
  assert.ok(!JSON.stringify(out).includes(sent[0].token));
  const pending: any = await runApp(s, deps(), async (call) => call(ATOMS.Notification, "pendingFor", [sent[0].actorId]), []);
  assert.equal(pending.tag, "right");
  assert.equal((pending.value.answer as any[]).length, 1);
});

test("request sign up: an email with an account answers the same ok, commits nothing and mails nothing (App answer 5, 17)", async () => {
  const s = await store(); const actor = await seedPerson(s, "ana@example.com", "correct horse"); const sent: any[] = [];
  const out = ok(await act(s, deps(), "request sign up", null, { email: "ana@example.com" }, (m) => sent.push(m)));
  assert.deepEqual(out, { tag: "ok" });
  assert.equal(sent.length, 0);
  const creds: any = await runApp(s, deps(), async (call) => call(ATOMS.Credential, "read", [{ principalRef: actor }]), []);
  assert.deepEqual((creds.value.answer as any[]).map((c: any) => c.credentialType), ["password"]);
});

test("request sign up: an email that is not one answers invalid-email ahead of every call (App answer 8)", async () => {
  const s = await store(); const sent: any[] = [];
  assert.equal(refused(await act(s, deps(), "request sign up", null, { email: "not an email" }, (m) => sent.push(m))), "invalidEmail");
  assert.equal(sent.length, 0);
});

test("Job 6, sign up, sign in and reset: a new person signs up from the mailed link, signs in, resets, and only the new password works", async () => {
  const s = await store(); const sent: any[] = [];
  ok(await act(s, deps(), "request sign up", null, { email: "cy@example.com" }, (m) => sent.push(m)));
  const link = sent.pop();
  const signedUp = ok(await act(s, deps(), "finish sign up", null,
    { "actor id": link.actorId, "link token": link.token, email: "cy@example.com", password: "first pass phrase", "user name": "Cy" }));
  assert.equal(signedUp.tag, "issued");                                   // App answer 15
  ok(await act(s, deps(), "read my lists", signedUp.value.sessionTokenDigest, {}));
  // the password carries no expiry instant (Credential's no expiry, Operation 85; Scott 2026-12-03, a password does not
  // expire), and the person comes out of sign up with one live session, the one App answer 15 answers: the session
  // the link's Verify is followed by (Bonds Follow-up 1) ends with the link's Revoke in the same transaction
  const passwords = async () => ((await runApp(s, deps(), async (call) =>
    call(ATOMS.Credential, "read", [{ principalRef: link.actorId, credentialType: "password" }]), [])) as any).value.answer as any[];
  assert.deepEqual((await passwords()).map((c: any) => c.expiresAt), [{ tag: "none" }]);
  const sessionsOf = async () => (((await runApp(s, deps(), async (call) => call(ATOMS.Session, "read", [{}]), [])) as any)
    .value?.answer ?? []).filter((x: any) => x.principalRef === link.actorId);
  assert.deepEqual((await sessionsOf()).filter((x: any) => x.effectiveStatus === "active").map((x: any) => x.sessionId),
                   [signedUp.value.sessionId]);
  clock += 31 * DAY;                                                      // past the test deployment's 30-day default
  const later = ok(await act(s, deps(), "sign in", null, { email: "cy@example.com", password: "first pass phrase" }));
  assert.equal(later.tag, "issued");
  // the link is used: a second finish answers failed-verification and makes no second profile (App answer 7, 20)
  const again: any = await act(s, deps(), "finish sign up", null,
    { "actor id": link.actorId, "link token": link.token, email: "cy@example.com", password: "another pass phrase", "user name": "" });
  assert.deepEqual([again.tag, again.value.tag], ["left", "failedVerification"]);
  const signedIn = ok(await act(s, deps(), "sign in", null, { email: "cy@example.com", password: "first pass phrase" }));
  // a session issued on the sign-up link's credential, in the test's own setup, still active: the reset must reach it
  // too (Term ending a person's sessions; Credential's Rotate ends no credential id and no session)
  const linkCred = ((await runApp(s, deps(), async (call) =>
    call(ATOMS.Credential, "read", [{ principalRef: link.actorId, credentialType: "sign-up link" }]), [])) as any).value.answer[0];
  const onLink: any = await runApp(s, deps(), async (call) =>
    call(ATOMS.Session, "issue", [link.actorId, linkCred.credentialId, "shared todo", null]), []);
  ok(await act(s, deps(), "read my lists", onLink.value.answer.value.sessionTokenDigest, {}));
  // reset: a mailed reset link, then the new password; the old sessions end with the old password (App answer 4)
  ok(await act(s, deps(), "request reset", null, { email: "CY@example.com" }, (m) => sent.push(m)));
  const reset = sent.pop();
  assert.equal(reset.kind, "reset link");
  assert.deepEqual(ok(await act(s, deps(), "finish reset", null,
    { "actor id": reset.actorId, "link token": reset.token, email: "cy@example.com", "new password": "second pass phrase" })), { tag: "ok" });
  assert.equal(refused(await act(s, deps(), "read my lists", signedIn.value.sessionTokenDigest, {})), "invalid");
  // a reset ends every session of the person, the one sign up answered and those issued from a link included (Jobs
  // 6's check; Term ending a person's sessions)
  assert.equal(refused(await act(s, deps(), "read my lists", signedUp.value.sessionTokenDigest, {})), "invalid");
  assert.equal(refused(await act(s, deps(), "read my lists", onLink.value.answer.value.sessionTokenDigest, {})), "invalid");
  const mine = await sessionsOf();
  assert.equal(mine.length, 6, "sign up's two (the link's, the password's), the two sign ins, the setup's on the link, the reset link's");
  assert.deepEqual(mine.filter((x: any) => x.effectiveStatus !== "revoked").map((x: any) => x.sessionId), []);
  // the new password carries no expiry instant either (Operation 86 on the Rotate); the old one is rotated
  assert.deepEqual((await passwords()).map((c: any) => [c.status.tag ?? c.status, c.expiresAt]).sort(),
                   [["active", { tag: "none" }], ["rotated", { tag: "none" }]]);
  assert.equal(refused(await act(s, deps(), "sign in", null, { email: "cy@example.com", password: "first pass phrase" })), "failedVerification");
  ok(await act(s, deps(), "sign in", null, { email: "cy@example.com", password: "second pass phrase" }));
});

test("request reset: an email with no account answers the same ok and commits nothing (App answer 5, 18); a second request replaces the first link", async () => {
  const s = await store(); const sent: any[] = [];
  assert.deepEqual(ok(await act(s, deps(), "request reset", null, { email: "nobody@example.com" }, (m) => sent.push(m))), { tag: "ok" });
  assert.equal(sent.length, 0);
  const actor = await seedPerson(s, "ana@example.com", "correct horse");
  ok(await act(s, deps(), "request reset", null, { email: "ana@example.com" }, (m) => sent.push(m)));
  ok(await act(s, deps(), "request reset", null, { email: "ana@example.com" }, (m) => sent.push(m)));
  const first = sent[0];
  const stale: any = await act(s, deps(), "finish reset", null,
    { "actor id": actor, "link token": first.token, email: "ana@example.com", "new password": "a new pass phrase" });
  assert.equal(stale.value.tag, "failedVerification");                    // replaced (App answer 7)
});

// The unit `app: the you menu shows your email, and a password is at least 15 characters` (Scott, 2026-12-04 3:27 PM
// Central): read my email (App check 20, 21) and the password minimum (App answer 22, 23; Term password minimum, 15).
test("Job 6: a signed-in person reads their own email, and no other field of the profile (App check 20)", async () => {
  const s = await store(); await seedPerson(s, "ana@example.com", "correct horse");
  const issued = ok(await act(s, deps(), "sign in", null, { email: " Ana@Example.com", password: "correct horse" }));
  assert.equal(ok(await act(s, deps(), "read my email", issued.value.sessionTokenDigest, {})), "ana@example.com");
  // a caller no profile carries reads none (App check 21); an ended session answers invalid (App answer 1)
  assert.deepEqual(ok(await act(s, deps(), "read my email", await signIn(s, "nobody"), {})), { tag: "none" });
  ok(await act(s, deps(), "sign out", issued.value.sessionTokenDigest, {}));
  assert.equal(refused(await act(s, deps(), "read my email", issued.value.sessionTokenDigest, {})), "invalid");
});

test("Job 6: a password under 15 code points is refused password-too-short where it is set, the link unused (App answer 22, 23)", async () => {
  const s = await store(); const sent: any[] = [];
  ok(await act(s, deps(), "request sign up", null, { email: "cy@example.com" }, (m) => sent.push(m)));
  const link = sent.pop();
  const base = { "actor id": link.actorId, "link token": link.token, email: "cy@example.com" };
  // 14 code points, and an emoji counted as one code point (the 15th character of the next would make it 15)
  assert.equal(refused(await act(s, deps(), "finish sign up", null, { ...base, password: "fourteen chars" })), "passwordTooShort");
  assert.equal(refused(await act(s, deps(), "finish sign up", null, { ...base, password: "\u{1F600}".repeat(14) })), "passwordTooShort");
  assert.equal(refused(await act(s, deps(), "finish sign up", null, { ...base, password: "" })), "passwordTooShort");
  // a password that is no string is a malformed input, refused first (App answer 10, the Actions section's order)
  assert.equal(refused(await act(s, deps(), "finish sign up", null, { ...base, password: 123456789012345678 })), "invalidRequest");
  // ahead of every call the row names: the link still works, and 15 code points are enough
  const made = ok(await act(s, deps(), "finish sign up", null, { ...base, password: "\u{1F600}".repeat(15) }));
  assert.equal(made.tag, "issued");
  assert.equal(ok(await act(s, deps(), "read my email", made.value.sessionTokenDigest, {})), "cy@example.com");
  // finish reset: the new password is held to the same minimum, ahead of the link's Verify, so the link is not used
  ok(await act(s, deps(), "request reset", null, { email: "cy@example.com" }, (m) => sent.push(m)));
  const reset = sent.pop();
  const rb = { "actor id": reset.actorId, "link token": reset.token, email: "cy@example.com" };
  assert.equal(refused(await act(s, deps(), "finish reset", null, { ...rb, "new password": "short" })), "passwordTooShort");
  assert.equal(refused(await act(s, deps(), "finish reset", null, { ...rb, "new password": "fourteen chars" })), "passwordTooShort");
  ok(await act(s, deps(), "read my email", made.value.sessionTokenDigest, {}));       // no session ended
  assert.deepEqual(ok(await act(s, deps(), "finish reset", null, { ...rb, "new password": "fifteen chars!!" })), { tag: "ok" });
  ok(await act(s, deps(), "sign in", null, { email: "cy@example.com", password: "fifteen chars!!" }));
  // a used or wrong link with a short password answers password-too-short, decided on the inputs before the Verify
  assert.equal(refused(await act(s, deps(), "finish reset", null, { ...rb, "new password": "short" })), "passwordTooShort");
  assert.equal(refused(await act(s, deps(), "finish reset", null, { ...rb, "new password": "fifteen chars!!" })), "failedVerification");
});

test("a password's verifier is salted scrypt, a link's SHA-256 (App permission 14; app.sdd)", async () => {
  const { checkPassword, derive, derivePassword } = await import("./host.js");
  const a = derivePassword("correct horse battery staple"), b = derivePassword("correct horse battery staple");
  assert.match(a, /^scrypt\$32768\$8\$3\$[A-Za-z0-9_-]{22}\$[A-Za-z0-9_-]{43}$/);
  assert.notEqual(a, b);   // a fresh salt each time
  assert.ok(checkPassword("correct horse battery staple", a) && checkPassword("correct horse battery staple", b));
  assert.ok(!checkPassword("correct horse battery stapler", a));
  assert.ok(!checkPassword("correct horse battery staple", derive("correct horse battery staple")));   // not of the form
  assert.match(derive("t\nann@example.com"), /^[0-9a-f]{64}$/);
});

// Shared Todo's sharing module (library/apps/shared-todo/index.md at b302aa49; units `build: sharing reaches staging`
// and `build: the live app takes sharing`): invite, cancel invitation, accept, accept and sign up, decline, claim,
// unclaim, reassign, the first check-off, who is on a list and who is invited, and the records written
// before this build. Each person signs up through the app's own rows (request sign up, finish sign up) with a mailed
// link the test's transport keeps, as a person does; no person or password is made up inside the app.
const signUp = async (s: Store, email: string, name: string): Promise<{ session: string; actor: string }> => {
  const sent: any[] = [];
  ok(await act(s, deps(), "request sign up", null, { email }, (m) => sent.push(m)));
  const link = sent.pop();
  const issued = ok(await act(s, deps(), "finish sign up", null,
    { "actor id": link.actorId, "link token": link.token, email, password: `${name} pass phrase long`, "user name": name }));
  return { session: issued.value.sessionTokenDigest, actor: link.actorId };
};
const invite = async (s: Store, from: string, list: string, email: string) => {
  const sent: any[] = [];
  const out = await act(s, deps(), "invite", from, { "list id": list, email }, (m) => sent.push(m));
  return { out, mail: sent[0] };
};

test("Job 7, share a list: A invites B by email; B accepts and signs up from the link; both see the list (App permission 2)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "milk" }));
  const { out, mail } = await invite(s, A.session, l, " Bea@Example.com");
  assert.deepEqual(ok(out), { tag: "ok" });                                    // App answer 4
  assert.equal(mail.kind, "list invitation");
  assert.equal(mail.email, "bea@example.com");
  assert.equal(mail.minted, true);                                             // no person holds the email: minted
  assert.match(mail.token, /^[A-Za-z0-9_-]{22}$/);                             // App permission 30
  assert.ok(!JSON.stringify(out).includes(mail.token));                        // App answer 6
  // before accepting, B holds no account and reads nothing; B accepts and signs up from the link
  const joined = ok(await act(s, deps(), "accept and sign up", null,
    { "actor id": mail.actorId, "invitation token": mail.token, email: "bea@example.com", password: "Bea pass phrase long", "user name": "Bea" }));
  assert.equal(joined.tag, "issued");                                          // App answer 15
  const B = joined.value.sessionTokenDigest;
  const theirs = ok(await act(s, deps(), "read my lists", B, {}));
  assert.deepEqual(theirs.map((x: any) => [x.listId, x.name, x.authorShownName]), [[l, "Groceries", "Ann"]]);
  assert.deepEqual(tasksOf(await act(s, deps(), "read list", B, { "list id": l })).map((x: any) => x.taskId), [t]);
  assert.deepEqual(tasksOf(await act(s, deps(), "read list", A.session, { "list id": l })).map((x: any) => x.taskId), [t]);
  // the link is one-use: a second accept and sign up on it answers failed-verification and writes nothing (App answer 7)
  assert.equal(refused(await act(s, deps(), "accept and sign up", null,
    { "actor id": mail.actorId, "invitation token": mail.token, email: "bea@example.com", password: "Bea pass phrase long" })),
    "failedVerification");
  // B is a member, not the author: an author's action is refused (App permission 1, Job 4)
  assert.equal(refused(await act(s, deps(), "rename list", B, { "list id": l, name: "Mine" })), "denied");
  assert.equal(refused(await act(s, deps(), "invite", B, { "list id": l, email: "cy@example.com" })), "denied");
});

test("accept where Invitation's Accept answers something other than accepted: no Grant is made, and the action ends (the runner's entries)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const toB = await invite(s, A.session, l, "bea@example.com");
  // Invitation's Accept answers `pending`, not `accepted`, and Permissions' Grant is counted: the runner asks the step over
  // the entries, where a follow-up's answer takes no place, so the next call is the one place 4 names, and none is a Grant
  const grants: unknown[][] = [];
  const real = { invitation: ATOMS.Invitation.service, permissions: ATOMS.Permissions.service };
  (ATOMS.Invitation as any).service = { ...real.invitation, accept: () => ({ tag: "right", value: { answer: { tag: "pending", value: {} }, writes: [] } }) };
  (ATOMS.Permissions as any).service = { ...real.permissions, grant: (...a: unknown[]) => { grants.push(a); return (real.permissions as any).grant(...a); } };
  try {
    assert.equal(refused(await act(s, deps(), "accept", B.session, { "invitation token": toB.mail.token })), "notKnown");
  } finally { (ATOMS.Invitation as any).service = real.invitation; (ATOMS.Permissions as any).service = real.permissions; }
  assert.equal(grants.length, 0);
  assert.deepEqual(ok(await act(s, deps(), "read my lists", B.session, {})), []);
});

test("Job 7, a person who holds an account accepts with a session; a decline leaves the invitee outside the list", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  const B = await signUp(s, "bea@example.com", "Bea"); const C = await signUp(s, "cy@example.com", "Cy");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const toB = await invite(s, A.session, l, "bea@example.com");
  const toC = await invite(s, A.session, l, "cy@example.com");
  assert.deepEqual([toB.mail.minted, toB.mail.actorId], [false, B.actor]);    // found, not minted: no link credential
  const accepted = ok(await act(s, deps(), "accept", B.session, { "invitation token": toB.mail.token }));
  assert.equal(accepted.tag, "accepted");                                      // accept answers Accept's answer
  assert.deepEqual(ok(await act(s, deps(), "read my lists", B.session, {})).map((x: any) => x.listId), [l]);
  ok(await act(s, deps(), "decline", C.session, { "invitation token": toC.mail.token }));
  assert.deepEqual(ok(await act(s, deps(), "read my lists", C.session, {})), []);
  assert.equal(refused(await act(s, deps(), "read list", C.session, { "list id": l })), "denied");
  // a declined invitation is resolved: accepting it after answers Invitation's already-resolved, nothing granted
  assert.equal(refused(await act(s, deps(), "accept", C.session, { "invitation token": toC.mail.token })), "alreadyResolved");
  assert.equal(refused(await act(s, deps(), "read list", C.session, { "list id": l })), "denied");
  // an invitation token no invitation carries answers not-known (Invitation's own), and invite refuses a bad email
  assert.equal(refused(await act(s, deps(), "accept", C.session, { "invitation token": "no-such-token-at-all-xx" })), "notKnown");
  assert.equal(refused(await act(s, deps(), "invite", A.session, { "list id": l, email: "not an email" })), "invalidEmail");
  assert.equal(refused(await act(s, deps(), "invite", A.session, { "list id": l, email: "x@agent.invalid" })), "invalidEmail");
  // invite of a list no list carries answers not-known after the gate (App check 3, 8): the gate first, so denied
  assert.equal(refused(await act(s, deps(), "invite", A.session, { "list id": "no-such-list", email: "dee@example.com" })), "denied");
});

test("Job 2, know who is on what: B takes; D's drop of it answers not-held and C's is refused; B drops; A unassigns; A reassigns (App check 2, 22, 23; the drop and unassign rows; Assignment Operation 66)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  const B = await signUp(s, "bea@example.com", "Bea"); const C = await signUp(s, "cy@example.com", "Cy");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "milk" }));
  ok(await act(s, deps(), "accept", B.session, { "invitation token": (await invite(s, A.session, l, "bea@example.com")).mail.token }));
  const D = await signUp(s, "dee@example.com", "Dee");
  ok(await act(s, deps(), "accept", D.session, { "invitation token": (await invite(s, A.session, l, "dee@example.com")).mail.token }));
  const first = ok(await act(s, deps(), "take", B.session, { "list id": l, "task id": t }));   // the assignment id
  let row = tasksOf(await act(s, deps(), "read list", A.session, { "list id": l }))[0];
  assert.deepEqual([row.assignment.assignmentId, row.assignment.assigneeRef, row.assignment.assigneeShownName], [first, B.actor, "Bea"]);
  // a second claim is Assignment's already-assigned; a member's drop of another person's claim is Assignment's Release's
  // not-held (the drop row; Assignment Operation 66; App check 54 deleted), and a non-member's is the gate's (App
  // permission 2)
  assert.equal(refused(await act(s, deps(), "take", A.session, { "list id": l, "task id": t })), "alreadyAssigned");
  assert.equal(refused(await act(s, deps(), "drop", D.session, { "list id": l, "task id": t })), "notHeld");
  assert.equal(refused(await act(s, deps(), "drop", C.session, { "list id": l, "task id": t })), "denied");
  // the person on a task drops their own claim (the drop row): take's undo
  ok(await act(s, deps(), "drop", B.session, { "list id": l, "task id": t }));
  assert.equal(tasksOf(await act(s, deps(), "read list", A.session, { "list id": l }))[0].assignment, null);
  ok(await act(s, deps(), "take", B.session, { "list id": l, "task id": t }));
  // the author takes back any claim by unassign (the unassign row, gated on `author`); reassign of a task no one holds
  // answers Reassign For Task's not-known (the reassign row; Assignment Operation 57; App check 23 deleted)
  ok(await act(s, deps(), "unassign", A.session, { "list id": l, "task id": t }));
  assert.equal(refused(await act(s, deps(), "reassign", A.session, { "list id": l, "task id": t, "new assignee": B.actor })), "notKnown");
  ok(await act(s, deps(), "drop", D.session, { "list id": l, "task id": t }));              // none held: writes nothing (Assignment Operation 70)
  ok(await act(s, deps(), "take", B.session, { "list id": l, "task id": t }));
  // a reassign to someone the list is not shared with is refused denied (App check 22, Job 2)
  assert.equal(refused(await act(s, deps(), "reassign", A.session, { "list id": l, "task id": t, "new assignee": C.actor })), "denied");
  const second = ok(await act(s, deps(), "reassign", A.session, { "list id": l, "task id": t, "new assignee": A.actor }));
  row = tasksOf(await act(s, deps(), "read list", B.session, { "list id": l }))[0];
  assert.deepEqual([row.assignment.assignmentId, row.assignment.assigneeShownName], [second, "Ann"]);
  // the history keeps every claim, the active one among them, earliest first (App check 24)
  assert.deepEqual(row.history.map((h: any) => h.assigneeShownName), ["Bea", "Bea", "Bea", "Ann"]);
  assert.deepEqual(row.history.map((h: any) => h.status.tag), ["recalled", "recalled", "transferred", "active"]);
});

test("Job 2 and 7: read list answers the persons on the list, and read invitations, to the author alone, the pending invitations (App check 55 to 59, 62; Term pending invitation; the read invitations row)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  // a list no one but its author is on, with no pending invitation: the author alone, and no invitation
  const pending = async (who: string) => ok(await act(s, deps(), "read invitations", who, { "list id": l }));
  let read = ok(await act(s, deps(), "read list", A.session, { "list id": l }));
  // read list carries no invitation (App check 61 deleted); read invitations answers them
  assert.deepEqual([read.persons, read.author, read.authorShownName, read.invitations],
                   [[{ actorId: A.actor, shownName: "Ann" }], A.actor, "Ann", undefined]);
  assert.deepEqual(await pending(A.session), []);
  const toB = await invite(s, A.session, l, "bea@example.com");
  clock += 1000;
  const toC = await invite(s, A.session, l, " Cy@Example.com");
  // before the accept, the author reads each invitation as pending, by its invited email, in Invitation's Read's order
  const before = await pending(A.session);
  assert.deepEqual(before.map((x: any) => x.invitedEmail), ["bea@example.com", "cy@example.com"]);
  assert.ok(before.every((x: any) => typeof x.invitationId === "string" && x.invitationId.length > 0));
  ok(await act(s, deps(), "accept", B.session, { "invitation token": toB.mail.token }));
  // after it, both read B on the list by name, in the order of their grants, and no longer the invitation (App check 59, 62)
  for (const who of [A.session, B.session]) {
    const r = ok(await act(s, deps(), "read list", who, { "list id": l }));
    assert.deepEqual(r.persons.map((p: any) => [p.actorId, p.shownName]), [[A.actor, "Ann"], [B.actor, "Bea"]]);
    assert.equal(r.author, A.actor);
  }
  assert.deepEqual((await pending(A.session)).map((x: any) => x.invitedEmail), ["cy@example.com"]);
  // a member's read invitations is refused at its gate, `author` of the list (Term need permission, App answer 33)
  assert.equal(refused(await act(s, deps(), "read invitations", B.session, { "list id": l })), "denied");
  // an invitation of an email a person on the list holds is read by no one (App check 62, Term pending invitation)
  await invite(s, A.session, l, "bea@example.com");
  assert.deepEqual((await pending(A.session)).map((x: any) => x.invitedEmail), ["cy@example.com"]);
  assert.ok(toC.mail.minted);
});

test("Job 7: the author cancels a pending invitation; no one reads it after, and its link answers as an answered one (App check 64, 65)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const other = ok(await act(s, deps(), "make list", A.session, { name: "Other" }));
  const toD = await invite(s, A.session, l, "dee@example.com");
  const toB = await invite(s, A.session, l, "bea@example.com");
  const [inv] = ok(await act(s, deps(), "read invitations", A.session, { "list id": l }));
  // a non-author's cancel is the gate's (App permission 1); the invitation id under another list is not-known (App check 65)
  ok(await act(s, deps(), "accept", B.session, { "invitation token": toB.mail.token }));
  assert.equal(refused(await act(s, deps(), "cancel invitation", B.session, { "list id": l, "invitation id": inv.invitationId })), "denied");
  assert.equal(refused(await act(s, deps(), "cancel invitation", A.session, { "list id": other, "invitation id": inv.invitationId })), "notKnown");
  assert.equal(refused(await act(s, deps(), "cancel invitation", A.session, { "list id": l, "invitation id": "no-such-invitation" })), "notKnown");
  assert.deepEqual(ok(await act(s, deps(), "cancel invitation", A.session, { "list id": l, "invitation id": inv.invitationId })), { tag: "ok" });
  assert.deepEqual(ok(await act(s, deps(), "read invitations", A.session, { "list id": l })), []);
  // a second cancel is Invitation's already-resolved, passed through (Invitation Operation 16)
  assert.equal(refused(await act(s, deps(), "cancel invitation", A.session, { "list id": l, "invitation id": inv.invitationId })), "alreadyResolved");
  // the mailed link answers as an answered invitation's does
  assert.equal(refused(await act(s, deps(), "accept and sign up", null,
    { "actor id": toD.mail.actorId, "invitation token": toD.mail.token, email: "dee@example.com", password: "Dee pass phrase long" })),
    "alreadyResolved");
  // an accepted invitation cannot be cancelled: Invitation's already-resolved
  const snap = await s.snapshot();
  const accepted = (await s.readSet(snap, ATOMS.Invitation.table, [])).map((r: any) => r.record).find((r: any) => r.status.tag === "accepted");
  assert.equal(refused(await act(s, deps(), "cancel invitation", A.session, { "list id": l, "invitation id": accepted.invitationId })), "alreadyResolved");
});

test("Job 3, the first check-off wins and its completer shows; the second is refused", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "milk" }));
  ok(await act(s, deps(), "accept", B.session, { "invitation token": (await invite(s, A.session, l, "bea@example.com")).mail.token }));
  ok(await act(s, deps(), "complete", B.session, { "list id": l, "task id": t }));
  assert.equal(refused(await act(s, deps(), "complete", A.session, { "list id": l, "task id": t })), "notPending");
  for (const who of [A.session, B.session]) {
    const row = tasksOf(await act(s, deps(), "read list", who, { "list id": l }))[0];
    assert.deepEqual([row.state.tag, row.completedBy.value, row.completedByShownName], ["done", B.actor, "Bea"]);
  }
  // a pending task carries no completer's shown name (App check 26)
  const u = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "eggs" }));
  assert.equal(tasksOf(await act(s, deps(), "read list", A.session, { "list id": l })).find((x: any) => x.taskId === u).completedByShownName, undefined);
  // claim of a done task answers not-known (App check 5)
  assert.equal(refused(await act(s, deps(), "take", B.session, { "list id": l, "task id": t })), "notKnown");
});

test("delete list takes out its tasks, its claims, its sequence, its place in every person's order and its pending invitations", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "milk" }));
  ok(await act(s, deps(), "accept", B.session, { "invitation token": (await invite(s, A.session, l, "bea@example.com")).mail.token }));
  ok(await act(s, deps(), "take", B.session, { "list id": l, "task id": t }));
  const pending = await invite(s, A.session, l, "dee@example.com");
  ok(await act(s, deps(), "delete list", A.session, { "list id": l }));
  const snap = await s.snapshot();
  const rows = async (n: string) => (await s.readSet(snap, ATOMS[n].table, [])).map((r: any) => r.record);
  assert.equal((await rows("task Ordering")).length, 0);
  assert.equal((await rows("list Ordering")).filter((r: any) => r.itemId === l).length, 0);
  assert.deepEqual((await rows("Assignment")).map((r: any) => r.status.tag), ["recalled"]);
  assert.deepEqual((await rows("Invitation")).map((r: any) => r.status.tag).sort(), ["accepted", "revoked"]);
  assert.deepEqual(ok(await act(s, deps(), "read my lists", B.session, {})), []);
  // the minted invitee's link reaches nothing: Accept answers the revoked invitation already resolved
  assert.equal(refused(await act(s, deps(), "accept and sign up", null,
    { "actor id": pending.mail.actorId, "invitation token": pending.mail.token, email: "dee@example.com", password: "Dee pass phrase long" })),
    "alreadyResolved");
});

test("the person and lists written before this build still read: no list Ordering entry, tasks in task Ordering (Term caller's order of lists)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  // the records Todo's build wrote for make list and add task (its rows: Make List, Grant author, Grant member, Place
  // Item of the task in the one Ordering, whose table task Ordering keeps), written through the atoms as they did
  const old: any = await runApp(s, deps(), async (call) => {
    const v = await call(ATOMS.Session, "validate", [A.session]);
    const me = v.value.principalRef;
    const l = await call(ATOMS.List, "makeList", ["Before", me]);
    await call(ATOMS.Permissions, "grant", [me, `${l}:author`]);
    await call(ATOMS.Permissions, "grant", [me, `${l}:member`]);
    const t = await call(ATOMS.Task, "add", [l, "old task", ""]);
    await call(ATOMS["task Ordering"], "placeItem", [l, t]);
    return [l, t];
  }, []);
  const [before, oldTask] = ok(old);
  const now = ok(await act(s, deps(), "make list", A.session, { name: "After" }));
  // the list made before stands after the lists in the caller's order, until an action touches it
  assert.deepEqual(ok(await act(s, deps(), "read my lists", A.session, {})).map((x: any) => x.name), ["After", "Before"]);
  assert.deepEqual(tasksOf(await act(s, deps(), "read list", A.session, { "list id": before })).map((x: any) => [x.taskId, x.place]), [[oldTask, 1]]);
  ok(await act(s, deps(), "rename list", A.session, { "list id": before, name: "Before" }));   // a list touch places it
  assert.deepEqual(ok(await act(s, deps(), "read my lists", A.session, {})).map((x: any) => x.listId), [now, before]);
});

test("App answer 34 and App check 43: no session answers invalid not-known; an agent's call of another action is denied", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  const out: any = await act(s, deps(), "make list", null, { name: "x" });
  assert.deepEqual(out.value, { tag: "invalid", value: { tag: "notKnown" } });
  // an agent, marked by its grant on the scope `is-agent` of itself (Term agent), written through Permissions as make
  // agent writes it; its session is one Session's Issue answers, as the connector opens one
  const agent = ok(await runApp(s, deps(), async (call) => {
    const id = await call(ATOMS["Actor Identity"], "mintActorId", []);
    await call(ATOMS.Profile, "create", [id, `${id}@agent.invalid`, "Claude"]);
    await call(ATOMS.Permissions, "grant", [id, `${id}:is-agent`]);
    return id;
  }, []));
  const bot = await signIn(s, agent);
  assert.equal(ok(await act(s, deps(), "make list", bot, { name: "x" })).length > 0, true);   // an agent makes a list as a person does
  ok(await act(s, deps(), "read my lists", bot, {}));
  // an agent on a list takes a task and sets its emoji as anyone on the list does; set my place is no agent's action, so
  // an agent reads in the app place (Term agent's actions, Term caller's place)
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Chores" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "feed the dog" }));
  ok(await runApp(s, deps(), async (call) => { await call(ATOMS.Permissions, "grant", [agent, `${l}:member`]); return "ok"; }, []));
  ok(await act(s, deps(), "take", bot, { "list id": l, "task id": t }));
  ok(await act(s, deps(), "set reaction", bot, { "list id": l, "task id": t, "reaction name": "eyes" }));
  const row = tasksOf(await act(s, deps(), "read list", A.session, { "list id": l }))[0];
  assert.deepEqual([row.reaction.reactionName, row.reaction.setter], ["eyes", agent]);
  assert.equal(refused(await act(s, deps(), "set my place", bot, { "time zone": "Asia/Tokyo", "week start": "sunday" })), "denied");
  assert.equal(refused(await act(s, deps(), "set due date", bot, { "list id": l, "task id": t, "due day": "2026-12-12" })), "denied");
});

test("the connector's tools are the agent's actions, as the page's Connector table names them (Term agent's actions)", async () => {
  const page = readFileSync(new URL("../.grace/shared-todo.idd", import.meta.url), "utf8");
  const table = page.split("\n## Connector")[1].split("\n## ")[0];
  const tools = [...table.matchAll(/^\| ([a-z][a-zA-Z ]+?) \| /gm)].map((m) => m[1]).filter((x) => x !== "Tool");
  assert.deepEqual([...AGENTS_ACTIONS].sort(), tools.sort());
  assert.ok(tools.includes("take") && tools.includes("drop") && !tools.includes("claim"));
});

test("the deployment's declarations hold every rule that bounds them, and a declaration that breaks one is named (app/host.ts)", async () => {
  const { deploymentFails } = await import("./host.js");
  const { rt } = await import("../runtime/runtime.js");
  assert.deepEqual(deploymentFails(rt), []);
  assert.deepEqual(deploymentFails({ ...rt, lengthBound: 12, maximumLength: 9 }),
                   ["App permission 7", "App permission 11", "App permission 19", "App permission 20", "App permission 21"]);
});

// The social sign-in and account module: sign in with a provider, set user name, change password (App answer 3, 11, 15,
// 24, 25, 26; App permission 15, 34, 35).
const actorOf = async (s: Store, email: string): Promise<string> =>
  ((await runApp(s, deps(), async (call) => call(ATOMS.Profile, "findByEmail", [email]), [])) as any).value.answer.value.actorId;
const providerCall = (over: Record<string, unknown> = {}) =>
  ({ provider: "google", email: "Dee@Example.com ", "provider id": "g-123", "provider name": "Dee Dee", ...over });

test("sign in with a provider: an email no person holds signs that person up and issues a session; the user name is the provider's name", async () => {
  const s = await store();
  const issued = ok(await act(s, deps(), "sign in with a provider", null, providerCall()));
  assert.equal(issued.tag, "issued");
  const sess = issued.value.sessionTokenDigest;
  assert.equal(ok(await act(s, deps(), "read my email", sess, {})), "dee@example.com");
  const prof: any = await runApp(s, deps(), async (call) => call(ATOMS.Profile, "findByEmail", ["dee@example.com"]), []);
  assert.equal(prof.value.answer.tag, "found");
  const creds: any = await runApp(s, deps(), async (call) =>
    call(ATOMS.Credential, "read", [{ principalRef: prof.value.answer.value.actorId, credentialType: "google" }]), []);
  assert.equal(creds.value.answer.length, 1);
});

test("sign in with a provider: a second sign-in by the same provider signs the same person in, with one credential (App answer 15)", async () => {
  const s = await store();
  const first = ok(await act(s, deps(), "sign in with a provider", null, providerCall()));
  const again = ok(await act(s, deps(), "sign in with a provider", null, providerCall()));
  assert.equal(first.tag, "issued"); assert.equal(again.tag, "issued");
  const dee = await actorOf(s, "dee@example.com");
  const creds: any = await runApp(s, deps(), async (call) =>
    call(ATOMS.Credential, "read", [{ principalRef: dee, credentialType: "google" }]), []);
  assert.equal(creds.value.answer.length, 1);
});

test("sign in with a provider: a person who holds the email by password is signed in and the provider's credential registered to them", async () => {
  const s = await store(); const who = await seedPerson(s, "dee@example.com", "correct horse battery");
  const issued = ok(await act(s, deps(), "sign in with a provider", null, providerCall({ provider: "github", "provider id": "gh-9" })));
  assert.equal(issued.tag, "issued");
  assert.equal(await actorOf(s, "dee@example.com"), who);
  const creds: any = await runApp(s, deps(), async (call) =>
    call(ATOMS.Credential, "read", [{ principalRef: who, credentialType: "github" }]), []);
  assert.equal(creds.value.answer.length, 1);
  // the password still signs in
  assert.equal(ok(await act(s, deps(), "sign in", null, { email: "dee@example.com", password: "correct horse battery" })).tag, "issued");
});

test("sign in with a provider: another person's provider id for a held email answers failed-verification, nothing committed (App answer 11, 25)", async () => {
  const s = await store();
  ok(await act(s, deps(), "sign in with a provider", null, providerCall()));
  const other: any = await act(s, deps(), "sign in with a provider", null, providerCall({ "provider id": "g-OTHER" }));
  assert.deepEqual([other.tag, other.value.tag], ["left", "failedVerification"]);
});

test("sign in with a provider: a provider the deployment does not declare answers invalid-request (App permission 35)", async () => {
  const s = await store();
  assert.equal(refused(await act(s, deps(), "sign in with a provider", null, providerCall({ provider: "facebook" }))), "invalidRequest");
});

test("set user name: the caller's profile shows the new name (App answer 3)", async () => {
  const s = await store(); const a = await signIn(s, "ana");
  await runApp(s, deps(), async (call) => call(ATOMS.Profile, "create", ["ana", "ana@example.com", "Ana"]), []);
  ok(await act(s, deps(), "set user name", a, { "user name": "Annabel" }));
  const p: any = await runApp(s, deps(), async (call) => call(ATOMS.Profile, "readProfile", ["ana"]), []);
  assert.equal(p.value.answer.value.displayName, "Annabel");
  assert.equal(refused(await act(s, deps(), "set user name", a, { "user name": 7 })), "invalidRequest");
  assert.equal(refused(await act(s, deps(), "set user name", "no such session", { "user name": "x" })), "invalid");
});

test("change password: the new password signs in, the old does not, every earlier session ends and the caller holds a new one (App answer 15, 24)", async () => {
  const s = await store(); await seedPerson(s, "ana@example.com", "correct horse battery");
  const first = ok(await act(s, deps(), "sign in", null, { email: "ana@example.com", password: "correct horse battery" }));
  const old = first.value.sessionTokenDigest;
  const changed = ok(await act(s, deps(), "change password", old,
    { "current password": "correct horse battery", "new password": "a brand new pass phrase" }));
  assert.equal(changed.tag, "issued");
  assert.equal(refused(await act(s, deps(), "read my lists", old, {})), "invalid");              // the old session ended
  ok(await act(s, deps(), "read my lists", changed.value.sessionTokenDigest, {}));               // the new one holds
  const wrong: any = await act(s, deps(), "sign in", null, { email: "ana@example.com", password: "correct horse battery" });
  assert.deepEqual([wrong.tag, wrong.value.tag], ["left", "failedVerification"]);
  assert.equal(ok(await act(s, deps(), "sign in", null, { email: "ana@example.com", password: "a brand new pass phrase" })).tag, "issued");
});

test("change password: a wrong current password answers failed-verification and changes nothing; a short new password answers password-too-short first (App answer 11, 25, 26)", async () => {
  const s = await store(); await seedPerson(s, "ana@example.com", "correct horse battery");
  const sess = ok(await act(s, deps(), "sign in", null, { email: "ana@example.com", password: "correct horse battery" })).value.sessionTokenDigest;
  const bad: any = await act(s, deps(), "change password", sess, { "current password": "nope nope nope nope", "new password": "a brand new pass phrase" });
  assert.deepEqual([bad.tag, bad.value.tag], ["left", "failedVerification"]);
  assert.equal(refused(await act(s, deps(), "change password", sess, { "current password": "x", "new password": "short" })), "passwordTooShort");
  assert.equal(ok(await act(s, deps(), "sign in", null, { email: "ana@example.com", password: "correct horse battery" })).tag, "issued");
});

test("delete account: the caller's lists, grants, credentials, sessions, order and profile go in one transaction; a completed task shows a former member; the email signs up again as a new person (App answer 4; Term shown name)", async () => {
  const s = await store(); const sent: any[] = [];
  const ana = await seedPerson(s, "ana@example.com", "correct horse battery");
  const bo = await seedPerson(s, "bo@example.com", "another long pass phrase");
  const A = ok(await act(s, deps(), "sign in", null, { email: "ana@example.com", password: "correct horse battery" })).value.sessionTokenDigest;
  const B = ok(await act(s, deps(), "sign in", null, { email: "bo@example.com", password: "another long pass phrase" })).value.sessionTokenDigest;
  const mine = ok(await act(s, deps(), "make list", A, { name: "ana's" }));
  const shared = ok(await act(s, deps(), "make list", B, { name: "bo's" }));
  ok(await act(s, deps(), "invite", B, { "list id": shared, email: "ana@example.com" }, (m) => sent.push(m)));
  ok(await act(s, deps(), "accept", A, { "invitation token": sent.pop().token }));
  const t1 = ok(await act(s, deps(), "add task", B, { "list id": shared, description: "pending" }));
  const t2 = ok(await act(s, deps(), "add task", B, { "list id": shared, description: "done" }));
  ok(await act(s, deps(), "take", A, { "list id": shared, "task id": t1 }));
  ok(await act(s, deps(), "take", A, { "list id": shared, "task id": t2 }));
  ok(await act(s, deps(), "complete", A, { "list id": shared, "task id": t2 }));
  ok(await act(s, deps(), "delete account", A, {}));
  // the session ended, the password no longer signs in, the profile is gone, the authored list is gone
  assert.equal(refused(await act(s, deps(), "read my lists", A, {})), "invalid");
  const gone: any = await act(s, deps(), "sign in", null, { email: "ana@example.com", password: "correct horse battery" });
  assert.deepEqual([gone.tag, gone.value.tag], ["left", "failedVerification"]);
  const prof: any = await runApp(s, deps(), async (call) => call(ATOMS.Profile, "findByEmail", ["ana@example.com"]), []);
  assert.equal(prof.value.answer.tag, "none");
  assert.deepEqual(ok(await act(s, deps(), "read my lists", B, {})).map((l: any) => l.listId), [shared]);
  // the open claim is recalled, the done one stays and its claimant shows as a former member
  const read = ok(await act(s, deps(), "read list", B, { "list id": shared }));
  const byId = Object.fromEntries(read.tasks.map((t: any) => [t.taskId, t]));
  assert.equal(byId[t1].assignment, null);                                             // the open claim is recalled
  assert.equal(byId[t2].assignment.status.tag, "active");                              // a done task keeps its claim
  assert.equal(byId[t2].assignment.assigneeShownName, "a former member");
  assert.equal(byId[t2].completedByShownName, "a former member");
  // a Deletion Record names the profile
  const rec: any = await runApp(s, deps(), async (call) => call(ATOMS["Deletion Record"], "readDeletionRecord", ["profile", ana]), []);
  assert.ok(rec.tag === "right", JSON.stringify(rec));
  // the same email signs up again as a new person
  ok(await act(s, deps(), "request sign up", null, { email: "ana@example.com" }, (m) => sent.push(m)));
  const link = sent.pop();
  const again = ok(await act(s, deps(), "finish sign up", null,
    { "actor id": link.actorId, "link token": link.token, email: "ana@example.com", password: "a fresh start phrase", "user name": "Ana" }));
  assert.equal(again.tag, "issued");
  assert.notEqual(link.actorId, ana);
  void mine; void bo;
});

// Shared Todo's due-dates module (library/apps/shared-todo/index.md at b302aa49; unit `build: the live app takes due
// dates and the completed view`), and the task row (library/apps/shared-todo/index.md at 1b6778f3; unit `build: the live
// app takes the task row`): set due date, clear due date, the marks overdue and due today in the caller's place, set
// my place, set reaction and clear reaction (one emoji a task, shared, the first set winning, the author overriding)
// and move to list; read today and read completed left with the unit `build: the live app drops Today and Completed`.
// The app place is America/Chicago (app/host.ts), opened by the store's setup as the deployment opens it (App
// permission 38, 39).
/** The clock at a Chicago wall time: CST is UTC-6 in winter, so 2026-12-09 09:00 in Chicago is 15:00Z. */
const chicago = (iso: string) => Date.parse(iso) + 6 * 3600_000;
/** An optional field's value as a read answers it (`{ tag: "given", value }`), or none. */
const given = (v: any) => (v && typeof v === "object" ? (v.tag === "given" ? v.value : undefined) : v);
/** A list of A's shared with B: B signs up, then accepts A's invitation with a session. */
const sharedWith = async (s: Store, A: { session: string }, B: { session: string; actor: string }, l: string, email: string) =>
  ok(await act(s, deps(), "accept", B.session, { "invitation token": (await invite(s, A.session, l, email)).mail.token }));

test("Job 8: the author sets and clears a due day; read list shows it; a non-author is refused denied (App permission 1; Due Date Operation 5, 6, 9)", async () => {
  const before = clock; clock = chicago("2026-12-09T09:00:00Z");
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "milk" }));
  await sharedWith(s, A, B, l, "bea@example.com");
  assert.equal(ok(await act(s, deps(), "set due date", A.session, { "list id": l, "task id": t, "due day": "2026-12-12" })), "ok");
  let row = tasksOf(await act(s, deps(), "read list", B.session, { "list id": l }))[0];
  assert.deepEqual([row.dueDay, row.overdue, row.dueToday], ["2026-12-12", false, false]);
  // the author moves the day; the earlier day is gone (Due Date Operation 6)
  ok(await act(s, deps(), "set due date", A.session, { "list id": l, "task id": t, "due day": "2026-12-10" }));
  assert.equal(tasksOf(await act(s, deps(), "read list", A.session, { "list id": l }))[0].dueDay, "2026-12-10");
  // a member sees it and may not change it (App permission 1, Job 4)
  assert.equal(refused(await act(s, deps(), "set due date", B.session, { "list id": l, "task id": t, "due day": "2026-12-11" })), "denied");
  assert.equal(refused(await act(s, deps(), "clear due date", B.session, { "list id": l, "task id": t })), "denied");
  // clear due date takes it out; a second clear answers ok and writes nothing (Due Date Operation 10, 12)
  assert.equal(ok(await act(s, deps(), "clear due date", A.session, { "list id": l, "task id": t })), "ok");
  ok(await act(s, deps(), "clear due date", A.session, { "list id": l, "task id": t }));
  row = tasksOf(await act(s, deps(), "read list", A.session, { "list id": l }))[0];
  assert.deepEqual([row.dueDay, row.overdue, row.dueToday], [null, undefined, undefined]);
  clock = before;
});

test("Job 8: a due day that is no calendar date is refused invalid-date; a done task's due day answers not-known (Due Date Operation 3, 4; App check 5, 7)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "milk" }));
  for (const day of ["2026-02-29", "2026-13-01", "December 9", "", "  ", "0000-12-31", "10000-01-01"])
    assert.equal(refused(await act(s, deps(), "set due date", A.session, { "list id": l, "task id": t, "due day": day })), "invalidDate", day);
  // a due day that is no string is malformed, and Due Date's Set's own refusal answers it (App answer 9, Operation 4)
  assert.equal(refused(await act(s, deps(), "set due date", A.session, { "list id": l, "task id": t, "due day": 20261209 })), "invalidDate");
  ok(await act(s, deps(), "set due date", A.session, { "list id": l, "task id": t, "due day": "2028-02-29" }));   // a leap day
  // a done task inside its week: not-known (App check 5), for set and for clear; a task id no task carries: not-known
  ok(await act(s, deps(), "complete", A.session, { "list id": l, "task id": t }));
  assert.equal(refused(await act(s, deps(), "set due date", A.session, { "list id": l, "task id": t, "due day": "2026-12-12" })), "notKnown");
  assert.equal(refused(await act(s, deps(), "clear due date", A.session, { "list id": l, "task id": t })), "notKnown");
  assert.equal(refused(await act(s, deps(), "set due date", A.session, { "list id": l, "task id": "no such task", "due day": "2026-12-12" })), "notKnown");
  // the refusal order: not-known of the task comes before the atom's invalid-date (Term refusal order)
  assert.equal(refused(await act(s, deps(), "set due date", A.session, { "list id": l, "task id": "no such task", "due day": "2026-02-29" })), "notKnown");
  // a done task is never overdue: read list carries its due day and no mark
  const row = tasksOf(await act(s, deps(), "read list", A.session, { "list id": l }))[0];
  assert.deepEqual([row.dueDay, row.overdue, row.dueToday], ["2028-02-29", undefined, undefined]);
});

test("Job 8: read list marks a pending task overdue once its day has ended in the caller's place, Calendar Time's default place, UTC, for a caller who set none, and due today while it lasts (App check 31, 32, 49, 50; Term caller's place; Calendar Time Operation 39, 40)", async () => {
  const before = clock; clock = Date.parse("2026-12-09T23:30:00Z");   // 23:30 in UTC
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const days: Record<string, string> = { past: "2026-12-08", today: "2026-12-09", later: "2026-12-10" };
  const ids: Record<string, string> = {};
  for (const [k, d] of Object.entries(days)) {
    ids[k] = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: k }));
    ok(await act(s, deps(), "set due date", A.session, { "list id": l, "task id": ids[k], "due day": d }));
  }
  const marks = async () => Object.fromEntries(tasksOf(await act(s, deps(), "read list", A.session, { "list id": l }))
    .map((t: any) => [t.description, [t.overdue, t.dueToday]]));
  // the caller holds no place: today is the default place's, UTC (no app place: App permission 61, 62 deleted)
  assert.deepEqual(await marks(), { past: [true, false], today: [false, true], later: [false, false] });
  clock = Date.parse("2026-12-10T00:00:00Z");                         // midnight in UTC: the day has ended
  assert.deepEqual(await marks(), { past: [true, false], today: [true, false], later: [false, true] });
  clock = before;
});

test("Job 9: anyone on a list sets one emoji on a task, the same for everyone, with its setter's shown name, on read list; the setter clears it (App check 30, 67, 72; App permission 2)", async () => {
  const before = clock; clock = chicago("2026-12-09T09:00:00Z");
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const C = await signUp(s, "cy@example.com", "Cy");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "milk" }));
  ok(await act(s, deps(), "set due date", A.session, { "list id": l, "task id": t, "due day": "2026-12-09" }));
  await sharedWith(s, A, B, l, "bea@example.com");
  const emoji = async (who: string) => tasksOf(await act(s, deps(), "read list", who, { "list id": l }))[0].reaction;
  assert.equal(await emoji(A.session), null);                                               // none set: nothing carried
  assert.equal(ok(await act(s, deps(), "set reaction", B.session, { "list id": l, "task id": t, "reaction name": "fire" })), "ok");
  const set = { reactionName: "fire", setter: B.actor, setterShownName: "Bea" };
  assert.deepEqual([await emoji(B.session), await emoji(A.session)], [set, set]);          // the same for everyone, no count
  // its setter sets it again: ok, nothing changes (Reaction Operation 9; App check 67)
  ok(await act(s, deps(), "set reaction", B.session, { "list id": l, "task id": t, "reaction name": "fire" }));
  assert.deepEqual(await emoji(A.session), set);
  // someone the list is not shared with is refused (App permission 2); a task id no task carries is not-known (App check 7)
  assert.equal(refused(await act(s, deps(), "set reaction", C.session, { "list id": l, "task id": t, "reaction name": "ice" })), "denied");
  assert.equal(refused(await act(s, deps(), "clear reaction", C.session, { "list id": l, "task id": t })), "denied");
  assert.equal(refused(await act(s, deps(), "set reaction", B.session, { "list id": l, "task id": "no such task", "reaction name": "ice" })), "notKnown");
  // the setter clears it, after which anyone may set one (App check 72)
  assert.deepEqual(ok(await act(s, deps(), "clear reaction", B.session, { "list id": l, "task id": t })), { tag: "ok" });
  assert.equal(await emoji(A.session), null);
  // a clear on a task with no emoji answers ok and calls no Reaction action beyond its Count (the Actions section)
  assert.deepEqual(ok(await act(s, deps(), "clear reaction", B.session, { "list id": l, "task id": t })), { tag: "ok" });
  // a done task inside its week may take an emoji (App check 5 names neither)
  ok(await act(s, deps(), "complete", A.session, { "list id": l, "task id": t }));
  ok(await act(s, deps(), "set reaction", B.session, { "list id": l, "task id": t, "reaction name": "eyes" }));
  assert.equal((await emoji(A.session)).reactionName, "eyes");
  clock = before;
});

test("Job 9: the first set wins: another's set reaction is refused already-reacted, and their clear reaction changes nothing; the author replaces or clears it by replace reaction and clear any reaction (the four reaction rows; Reaction Operation 36; App permission 107)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const C = await signUp(s, "cy@example.com", "Cy");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "milk" }));
  await sharedWith(s, A, B, l, "bea@example.com");
  await sharedWith(s, A, C, l, "cy@example.com");
  const emoji = async () => tasksOf(await act(s, deps(), "read list", A.session, { "list id": l }))[0].reaction;
  ok(await act(s, deps(), "set reaction", B.session, { "list id": l, "task id": t, "reaction name": "heart" }));
  // another member: already-reacted for any name, the same one included, the task holding the item cap of one (Reaction
  // Operation 36; App permission 107); their clear reaction withdraws their own emoji alone, so it answers ok and
  // changes nothing (the clear reaction row)
  for (const name of ["ice", "heart"])
    assert.equal(refused(await act(s, deps(), "set reaction", C.session, { "list id": l, "task id": t, "reaction name": name })), "alreadyReacted");
  assert.deepEqual(ok(await act(s, deps(), "clear reaction", C.session, { "list id": l, "task id": t })), { tag: "ok" });
  assert.equal((await emoji()).reactionName, "heart");
  // the setter naming another name is refused too: the setter clears and sets again (Reaction Operation 36; the Connector)
  assert.equal(refused(await act(s, deps(), "set reaction", B.session, { "list id": l, "task id": t, "reaction name": "ice" })), "alreadyReacted");
  assert.equal((await emoji()).reactionName, "heart");
  // the author's set reaction is refused as anyone's; replace reaction clears B's and sets A's, as A's (the replace
  // reaction row); a member's replace and clear any are the gate's, `author` (Term need permission)
  assert.equal(refused(await act(s, deps(), "set reaction", A.session, { "list id": l, "task id": t, "reaction name": "thumbs-down" })), "alreadyReacted");
  assert.equal(refused(await act(s, deps(), "replace reaction", B.session, { "list id": l, "task id": t, "reaction name": "ice" })), "denied");
  assert.equal(refused(await act(s, deps(), "clear any reaction", B.session, { "list id": l, "task id": t })), "denied");
  ok(await act(s, deps(), "replace reaction", A.session, { "list id": l, "task id": t, "reaction name": "thumbs-down" }));
  assert.deepEqual(await emoji(), { reactionName: "thumbs-down", setter: A.actor, setterShownName: "Ann" });
  // and now B is the other: B's set is refused, and the author clears its own by clear reaction
  assert.equal(refused(await act(s, deps(), "set reaction", B.session, { "list id": l, "task id": t, "reaction name": "heart" })), "alreadyReacted");
  // a task id no task carries: not-known ahead of Reaction's already-reacted (the refusal order)
  assert.equal(refused(await act(s, deps(), "set reaction", B.session, { "list id": l, "task id": "no such task", "reaction name": "heart" })), "notKnown");
  ok(await act(s, deps(), "clear reaction", A.session, { "list id": l, "task id": t }));
  assert.equal(await emoji(), null);
  // the author's clear of another person's emoji: clear any reaction (the clear any reaction row)
  ok(await act(s, deps(), "set reaction", C.session, { "list id": l, "task id": t, "reaction name": "eyes" }));
  ok(await act(s, deps(), "clear any reaction", A.session, { "list id": l, "task id": t }));
  assert.equal(await emoji(), null);
  // a name outside the reaction set: Reaction's invalid-reaction-name on a task with none (Reaction Operation 4); one
  // that is no string answers it ahead of the checks (App answer 9)
  assert.equal(refused(await act(s, deps(), "set reaction", B.session, { "list id": l, "task id": t, "reaction name": "wow" })), "invalidReactionName");
  assert.equal(refused(await act(s, deps(), "set reaction", B.session, { "list id": l, "task id": t, "reaction name": "Heart" })), "invalidReactionName");
  assert.equal(refused(await act(s, deps(), "set reaction", B.session, { "list id": l, "task id": "nope", "reaction name": 7 })), "invalidReactionName");
  // the reaction set the settings table declares, all six admitted, each in place of the one before (replace reaction)
  for (const name of ["heart", "fire", "ice", "thumbs-up", "thumbs-down", "eyes"]) {
    ok(await act(s, deps(), "replace reaction", A.session, { "list id": l, "task id": t, "reaction name": name }));
    assert.equal((await emoji()).reactionName, name);
  }
});

test("Job 9: an emoji whose setter has left stays with `a former member` as its setter, and the author clears it by clear any reaction (Term task's reaction; the Bonds section)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "milk" }));
  await sharedWith(s, A, B, l, "bea@example.com");
  ok(await act(s, deps(), "set reaction", B.session, { "list id": l, "task id": t, "reaction name": "ice" }));
  ok(await act(s, deps(), "delete account", B.session, {}));
  const row = tasksOf(await act(s, deps(), "read list", A.session, { "list id": l }))[0];
  assert.deepEqual([row.reaction.reactionName, row.reaction.setterShownName], ["ice", "a former member"]);
  ok(await act(s, deps(), "clear any reaction", A.session, { "list id": l, "task id": t }));
  assert.equal(tasksOf(await act(s, deps(), "read list", A.session, { "list id": l }))[0].reaction, null);
});

test("Job 8: set my place keeps the caller's own time zone; read list marks overdue and due today in it, the default place, UTC, for a caller with none (Term caller's place; the set my place row; Calendar Time Operation 39, 40)", async () => {
  const before = clock; clock = Date.parse("2026-12-10T03:00:00Z");   // 19:00 on 12-09 in Los Angeles; 12-10 in UTC and Tokyo
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  await sharedWith(s, A, B, l, "bea@example.com");
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "milk" }));
  ok(await act(s, deps(), "set due date", A.session, { "list id": l, "task id": t, "due day": "2026-12-09" }));
  const marks = async (who: string) => { const r = tasksOf(await act(s, deps(), "read list", who, { "list id": l }))[0]; return [r.overdue, r.dueToday]; };
  // neither holds a place: both read in the default place, UTC, where 12-09 has ended
  assert.deepEqual([await marks(A.session), await marks(B.session)], [[true, false], [true, false]]);
  // B is in Los Angeles: there 12-09 still lasts; set my place's Change answers not-known, so it Opens (the set my place row)
  assert.deepEqual(ok(await act(s, deps(), "set my place", B.session, { "time zone": "America/Los_Angeles", "week start": "sunday" })), { tag: "ok" });
  assert.deepEqual([await marks(A.session), await marks(B.session)], [[true, false], [false, true]]);
  // a second call changes the place under the same place id; the same zone and week start write nothing (Calendar Time
  // Operation 6, 7); the person's place id is their actor id (Term caller's place)
  ok(await act(s, deps(), "set my place", B.session, { "time zone": "Asia/Tokyo", "week start": "monday" }));
  ok(await act(s, deps(), "set my place", B.session, { "time zone": "Asia/Tokyo", "week start": "monday" }));
  assert.deepEqual(await marks(B.session), [true, false]);
  const snap = await s.snapshot();
  assert.deepEqual((await s.readSet(snap, ATOMS["Calendar Time"].table, [])).map((p: any) => [p.record.placeId, p.record.timeZone, p.record.weekStart]),
                   [[B.actor, "Asia/Tokyo", "monday"]]);
  // Calendar Time's own refusals pass through; one that is no string is answered by them ahead of every call (App answer 9)
  assert.equal(refused(await act(s, deps(), "set my place", B.session, { "time zone": "Mars/Olympus", "week start": "sunday" })), "unknownTimeZone");
  assert.equal(refused(await act(s, deps(), "set my place", B.session, { "time zone": "Asia/Tokyo", "week start": "funday" })), "invalidWeekStart");
  assert.equal(refused(await act(s, deps(), "set my place", B.session, { "time zone": 9, "week start": "sunday" })), "unknownTimeZone");
  assert.equal(refused(await act(s, deps(), "set my place", null, { "time zone": "Asia/Tokyo", "week start": "sunday" })), "invalid");
  clock = before;
});

test("Job 10: the author of both lists moves a pending task; it leaves the first, stands at the bottom of the second with its words, note, due day and emoji (App permission 1, 37; Task Operation 91, 92)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const home = ok(await act(s, deps(), "make list", A.session, { name: "Home" }));
  const work = ok(await act(s, deps(), "make list", A.session, { name: "Work" }));
  await sharedWith(s, A, B, home, "bea@example.com");
  await sharedWith(s, A, B, work, "bea@example.com");
  const there = ok(await act(s, deps(), "add task", A.session, { "list id": work, description: "invoice" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": home, description: "call the bank", note: "before noon" }));
  ok(await act(s, deps(), "set due date", A.session, { "list id": home, "task id": t, "due day": "2026-12-12" }));
  ok(await act(s, deps(), "set reaction", B.session, { "list id": home, "task id": t, "reaction name": "heart" }));
  ok(await act(s, deps(), "take", B.session, { "list id": home, "task id": t }));
  assert.equal(ok(await act(s, deps(), "move to list", A.session, { "list id": home, "task id": t, "new list id": work })), "ok");
  assert.deepEqual(tasksOf(await act(s, deps(), "read list", A.session, { "list id": home })), []);
  const moved = tasksOf(await act(s, deps(), "read list", B.session, { "list id": work }));
  assert.deepEqual(moved.map((x: any) => [x.taskId, x.place]), [[there, 1], [t, 2]]);   // at the bottom (Ordering 2)
  const row = moved[1];
  assert.deepEqual([row.description, given(row.note), row.dueDay, row.reaction?.reactionName, row.assignment?.assigneeRef],
                   ["call the bank", "before noon", "2026-12-12", "heart", B.actor]);   // B is on both lists: the claim and the emoji stay
  // its old list id answers not-known now (App check 7); a member of both lists, not their author, is refused
  assert.equal(refused(await act(s, deps(), "move to list", A.session, { "list id": home, "task id": t, "new list id": work })), "notKnown");
  assert.equal(refused(await act(s, deps(), "move to list", B.session, { "list id": work, "task id": t, "new list id": home })), "denied");
  // undo: a move back stands it at the bottom of the first list (the Actions section's undo)
  ok(await act(s, deps(), "move to list", A.session, { "list id": work, "task id": t, "new list id": home }));
  assert.deepEqual(tasksOf(await act(s, deps(), "read list", A.session, { "list id": home })).map((x: any) => x.taskId), [t]);
});

test("Job 10: a claim and an emoji whose person the new list is not shared with are taken back, the claim's history kept; the author of one list alone is refused denied by either gate (App check 42, 73; App permission 37)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const home = ok(await act(s, deps(), "make list", A.session, { name: "Home" }));
  const work = ok(await act(s, deps(), "make list", A.session, { name: "Work" }));
  const bea = ok(await act(s, deps(), "make list", B.session, { name: "Bea's" }));
  await sharedWith(s, A, B, home, "bea@example.com");
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": home, description: "milk" }));
  ok(await act(s, deps(), "take", B.session, { "list id": home, "task id": t }));
  ok(await act(s, deps(), "set reaction", B.session, { "list id": home, "task id": t, "reaction name": "fire" }));
  ok(await act(s, deps(), "move to list", A.session, { "list id": home, "task id": t, "new list id": work }));
  const row = tasksOf(await act(s, deps(), "read list", A.session, { "list id": work }))[0];
  assert.equal(row.assignment, null);                                                      // taken back
  assert.equal(row.reaction, null);                                                        // B's emoji taken back too (App check 73)
  assert.deepEqual(row.history.map((h: any) => [h.assigneeRef, h.status.tag]), [[B.actor, "recalled"]]);
  // A is author of work, not of Bea's list: the new list's gate refuses (App permission 37); B is author of neither
  assert.equal(refused(await act(s, deps(), "move to list", A.session, { "list id": work, "task id": t, "new list id": bea })), "denied");
  assert.equal(refused(await act(s, deps(), "move to list", B.session, { "list id": work, "task id": t, "new list id": bea })), "denied");
});

test("Job 10: a move is refused duplicate-active where the new list shows the words, invalid-request to its own list, not-known to a deleted list or for a done task (Task Operation 90; App answer 27; App check 5, 28)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  const home = ok(await act(s, deps(), "make list", A.session, { name: "Home" }));
  const work = ok(await act(s, deps(), "make list", A.session, { name: "Work" }));
  const gone = ok(await act(s, deps(), "make list", A.session, { name: "Old" }));
  ok(await act(s, deps(), "delete list", A.session, { "list id": gone }));
  ok(await act(s, deps(), "add task", A.session, { "list id": work, description: "milk" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": home, description: " milk " }));
  // the words match once normalized (Task Term matches: trimmed, normal form C): refused, and the task stays where it was
  const dup = refused(await act(s, deps(), "move to list", A.session, { "list id": home, "task id": t, "new list id": work }));
  assert.ok(dup === "duplicateActive", dup);
  assert.deepEqual(tasksOf(await act(s, deps(), "read list", A.session, { "list id": home })).map((x: any) => x.taskId), [t]);
  assert.equal(refused(await act(s, deps(), "move to list", A.session, { "list id": home, "task id": t, "new list id": home })), "invalidRequest");
  // a deleted list's grants stand, so its gate admits the author, and List's Read List answers none: not-known
  assert.equal(refused(await act(s, deps(), "move to list", A.session, { "list id": home, "task id": t, "new list id": gone })), "notKnown");
  assert.equal(refused(await act(s, deps(), "move to list", A.session, { "list id": home, "task id": t, "new list id": "no-such-list" })), "denied");
  ok(await act(s, deps(), "complete", A.session, { "list id": home, "task id": t }));
  assert.equal(refused(await act(s, deps(), "move to list", A.session, { "list id": home, "task id": t, "new list id": work })), "notKnown");
});

test("delete list clears the due days of its tasks by Due Date's on end call (Bond instance 9; Bonds Key 3)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "milk" }));
  ok(await act(s, deps(), "set due date", A.session, { "list id": l, "task id": t, "due day": "2026-12-12" }));
  ok(await act(s, deps(), "set reaction", A.session, { "list id": l, "task id": t, "reaction name": "heart" }));
  ok(await act(s, deps(), "delete list", A.session, { "list id": l }));
  const snap = await s.snapshot();
  assert.deepEqual(await s.readSet(snap, ATOMS["Due Date"].table, []), []);
  // Reaction's need names no on end: the emoji stays, and no read answers it (the Bonds section)
  assert.equal((await s.readSet(snap, ATOMS.Reaction.table, [])).length, 1);
});

test("the lists and tasks written before this build still read: no due day, no emoji, nothing due today; no place of the app's own opens (App permission 61, 62 deleted; Term caller's place)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "milk" }));
  const row = tasksOf(await act(s, deps(), "read list", A.session, { "list id": l }))[0];
  assert.deepEqual([row.taskId, row.dueDay, row.reaction, row.overdue, row.dueToday], [t, null, null, undefined, undefined]);
  // a caller with no place reads in Calendar Time's default place, and nothing opens a place of the app's own
  const snap = await s.snapshot();
  assert.deepEqual(await s.readSet(snap, ATOMS["Calendar Time"].table, []), []);
});

test("AI members (App check 74, 75; App permission 41, 42, 49, 50): an author makes an agent, issues its key, adds it to a list; the agent opens a session by its bearer key, reads, takes and checks off, makes a list its keeper authors; the key revoked, it opens none", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bob@example.com", "Bob");
  assert.equal(refused(await act(s, deps(), "make agent", A.session, { "user name": "  " })), "invalidUserName");
  const agent = ok(await act(s, deps(), "make agent", A.session, { "user name": "Claude" }));
  const mine = ok(await act(s, deps(), "read my lists", A.session, {}));
  assert.deepEqual((mine as any).agents, [{ actorId: agent, displayName: "Claude", keyActive: false, listIds: [] }]);
  // the key is shown once, as the bearer key; only the keeper issues it
  assert.equal(refused(await act(s, deps(), "issue agent key", B.session, { agent })), "denied");
  const bearer = ok(await act(s, deps(), "issue agent key", A.session, { agent })) as string;
  assert.equal(bearer.slice(0, agent.length + 1), `${agent}.`);
  assert.equal(bearer.length, agent.length + 1 + 22);
  assert.equal((ok(await act(s, deps(), "read my lists", A.session, {})) as any).agents[0].keyActive, true);
  // add agent: the list's author, the agent's keeper
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Chores" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "feed the dog" }));
  assert.equal(refused(await act(s, deps(), "add agent", B.session, { "list id": l, agent })), "denied");
  ok(await act(s, deps(), "add agent", A.session, { "list id": l, agent }));
  // App check 46: with each agent, the list id of each of the caller's lists the agent is a member of
  assert.deepEqual((ok(await act(s, deps(), "read my lists", A.session, {})) as any).agents[0].listIds, [l]);
  assert.deepEqual((ok(await act(s, deps(), "read my lists", B.session, {})) as any).agents, []);
  // the connector: a bearer key opens a session; a wrong one does not (App permission 49, 50)
  assert.equal(await openAgentSession(s, deps(), `${agent}.not-the-key-at-all-xx`), undefined);
  assert.equal(await openAgentSession(s, deps(), "nodots"), undefined);
  const bot = (await openAgentSession(s, deps(), bearer))!;
  assert.ok(bot);
  ok(await act(s, deps(), "take", bot, { "list id": l, "task id": t }));
  ok(await act(s, deps(), "complete", bot, { "list id": l, "task id": t }));
  assert.equal(refused(await act(s, deps(), "rename list", bot, { "list id": l, name: "x" })), "denied");
  // an agent follows a person's rules: it makes a list and is its author; its keeper is author and member too
  const mk = ok(await act(s, deps(), "make list", bot, { name: "Claude's list" }));
  assert.ok(ok(await act(s, deps(), "read my lists", A.session, {})).some((x: any) => x.listId === mk));
  ok(await act(s, deps(), "rename list", A.session, { "list id": mk, name: "Mine now" }));
  assert.equal(refused(await act(s, deps(), "rename list", bot, { "list id": mk, name: "Its own" })), "denied");   // rename list is no agent's action (Term agent's actions)
  // remove agent takes it off the list; revoke agent key ends its sessions and the connector opens none
  ok(await act(s, deps(), "remove agent", A.session, { "list id": l, agent }));
  assert.equal(refused(await act(s, deps(), "read list", bot, { "list id": l })), "denied");
  assert.deepEqual((ok(await act(s, deps(), "read my lists", A.session, {})) as any).agents[0].listIds, [mk]);   // App check 46
  ok(await act(s, deps(), "revoke agent key", A.session, { agent }));
  assert.equal(refused(await act(s, deps(), "read my lists", bot, {})), "invalid");
  assert.equal(await openAgentSession(s, deps(), bearer), undefined);
  assert.equal((ok(await act(s, deps(), "read my lists", A.session, {})) as any).agents[0].keyActive, false);
});

// unit `tooling: a row's calls print the key checks the bonds owe`, step 6: each foreign key value a row's call takes is
// checked through the offering atom's declared read in the action's one transaction, ahead of the write, and none found
// answers not-known and commits nothing (Bonds Key 22, Key 24; the Actions section: the list id of a list touch by List's
// Read List). List's Delete List leaves the author's grant, so the gate passes and the list id's own check answers.
const everything = async (s: Store) => { const snap = await s.snapshot(); return Promise.all(TABLES.map((t) => s.readSet(snap, t, []))); };
test("add task on a deleted list answers not-known and writes nothing (Bonds Key 22, Key 24)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  ok(await act(s, deps(), "delete list", A.session, { "list id": l }));
  const before = await everything(s);
  assert.equal(refused(await act(s, deps(), "add task", A.session, { "list id": l, description: "milk" })), "notKnown");
  assert.deepEqual(await everything(s), before);
});

test("add agent on a deleted list answers not-known and writes nothing (Bonds Key 22, Key 24)", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  const agent = ok(await act(s, deps(), "make agent", A.session, { "user name": "Claude" }));
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Chores" }));
  ok(await act(s, deps(), "delete list", A.session, { "list id": l }));
  const before = await everything(s);
  assert.equal(refused(await act(s, deps(), "add agent", A.session, { "list id": l, agent })), "notKnown");
  assert.deepEqual(await everything(s), before);
});

test("the connector (App permission 49 to 54): initialize, list the tools, call one with a bearer key; a wrong key is 401 and calls nothing", async () => {
  const { connector, tools } = await import("./connector.js");
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  const agent = ok(await act(s, deps(), "make agent", A.session, { "user name": "Claude" }));
  const bearer = ok(await act(s, deps(), "issue agent key", A.session, { agent })) as string;
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Chores" }));
  const t = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "feed the dog" }));
  ok(await act(s, deps(), "add agent", A.session, { "list id": l, agent }));
  const post = (body: unknown, key = bearer) => connector(s, deps, new Request("http://x/mcp", { method: "POST",
    headers: { authorization: `Bearer ${key}`, "content-type": "application/json" }, body: JSON.stringify(body) }));
  assert.equal((await post({ jsonrpc: "2.0", id: 1, method: "initialize", params: { protocolVersion: "2025-03-26" } }, "bad.key")).status, 401);
  assert.equal((await connector(s, deps, new Request("http://x/mcp", { method: "POST", body: "{}" }))).status, 401);
  assert.equal((await post({ jsonrpc: "2.0", method: "notifications/initialized" })).status, 202);
  const init: any = await (await post({ jsonrpc: "2.0", id: 1, method: "initialize", params: {} })).json();
  assert.equal(init.result.serverInfo.name, "todo");
  const list: any = await (await post({ jsonrpc: "2.0", id: 2, method: "tools/list" })).json();
  assert.deepEqual(list.result.tools.map((x: any) => x.name).sort(), [...AGENTS_ACTIONS].map((x) => x.replace(/ /g, "_")).sort());
  assert.deepEqual(tools().find((x) => x.name === "take")!.inputSchema.required, ["list_id", "task_id"]);
  // every tool and property name matches what the Anthropic API takes (claude.ai refused 7 of 9 tools on 2026-12-19)
  for (const t of tools()) for (const n of [t.name, ...Object.keys(t.inputSchema.properties)]) assert.match(n, /^[a-zA-Z0-9_.-]{1,64}$/, `${t.name}: ${n}`);
  const took: any = await (await post({ jsonrpc: "2.0", id: 3, method: "tools/call", params: { name: "take", arguments: { list_id: l, task_id: t } } })).json();
  assert.equal(took.result.isError, false);
  const done: any = await (await post({ jsonrpc: "2.0", id: 4, method: "tools/call", params: { name: "complete", arguments: { "list id": l, task_id: t } } })).json();
  assert.equal(done.result.isError, false);
  const row = tasksOf(await act(s, deps(), "read list", A.session, { "list id": l }))[0];
  assert.equal(row.state.tag, "done");
  const bad: any = await (await post({ jsonrpc: "2.0", id: 5, method: "tools/call", params: { name: "rename_list", arguments: {} } })).json();
  assert.equal(bad.error.code, -32602);
});

// The page at 6b9fc534: who I act for, leave list, and the on end call of Delegation after every Credential's Revoke.
/** An agent of A's with an active key and a session the connector opens by its bearer key. */
const agentOf = async (s: Store, A: { session: string }, name = "Claude") => {
  const agent = ok(await act(s, deps(), "make agent", A.session, { "user name": name })) as string;
  const bearer = ok(await act(s, deps(), "issue agent key", A.session, { agent })) as string;
  return { agent, bearer, session: (await openAgentSession(s, deps(), bearer)) as string };
};

test("who I act for (App check 77, 78, 79): an agent reads its keeper's shown name and email, and nothing else; a person is refused denied", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  const bot = await agentOf(s, A);
  assert.deepEqual(ok(await act(s, deps(), "who I act for", bot.session, {})), { shownName: "Ann", email: "ann@example.com" });
  assert.equal(refused(await act(s, deps(), "who I act for", A.session, {})), "denied");                    // App check 77
  assert.ok(AGENTS_ACTIONS.has("who I act for"));                                                           // Term agent's actions
  // make list by an agent: the list touch of its keeper too, the keeper a second sequence key (Term list touch, App check 52)
  const mk = ok(await act(s, deps(), "make list", bot.session, { name: "Claude's list" }));
  const order = ok(await runApp(s, deps(), async (call) => call(ATOMS["list Ordering"], "readOrder", [A.actor]), []));
  assert.deepEqual(order.slice(-1), [mk]);
});

test("Job 6, leave list (App permission 2; App check 8, 80, 81, 82): a person leaves a list shared with them, their open claims on it end, removed tasks' included; the author is refused denied, a non-member by the gate", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann"); const B = await signUp(s, "bea@example.com", "Bea");
  const C = await signUp(s, "cy@example.com", "Cy");
  const l = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const other = ok(await act(s, deps(), "make list", A.session, { name: "Chores" }));
  await sharedWith(s, A, B, l, "bea@example.com"); await sharedWith(s, A, B, other, "bea@example.com");
  const t1 = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "milk" }));
  const t2 = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "eggs" }));
  const t3 = ok(await act(s, deps(), "add task", A.session, { "list id": l, description: "bread" }));
  const t4 = ok(await act(s, deps(), "add task", A.session, { "list id": other, description: "sweep" }));
  for (const [list, t] of [[l, t1], [l, t2], [l, t3], [other, t4]]) ok(await act(s, deps(), "take", B.session, { "list id": list, "task id": t }));
  ok(await act(s, deps(), "complete", B.session, { "list id": l, "task id": t2 }));
  ok(await act(s, deps(), "delete task", A.session, { "list id": l, "task id": t3 }));              // removed, its claim kept
  assert.equal(refused(await act(s, deps(), "leave list", A.session, { "list id": l })), "denied");   // App check 81
  assert.equal(refused(await act(s, deps(), "leave list", C.session, { "list id": l })), "denied");   // the gate, App permission 2
  assert.equal(refused(await act(s, deps(), "leave list", B.session, { "list id": "no-such-list" })), "denied");
  assert.deepEqual(ok(await act(s, deps(), "leave list", B.session, { "list id": l })), { tag: "ok" });   // App answer 4
  // the list leaves B's read my lists and B leaves read list's persons; B's other list and account stay
  assert.deepEqual(ok(await act(s, deps(), "read my lists", B.session, {})).map((x: any) => x.listId), [other]);
  assert.deepEqual(ok(await act(s, deps(), "read list", A.session, { "list id": l })).persons.map((p: any) => p.shownName), ["Ann"]);
  assert.equal(refused(await act(s, deps(), "read list", B.session, { "list id": l })), "denied");
  const held = ok(await runApp(s, deps(), async (call) => {
    const out: Record<string, unknown> = {};
    for (const t of [t1, t2, t3, t4]) { const a: any = await call(ATOMS.Assignment, "activeFor", [t]); out[t] = a?.tag === "assignment" ? a.value.assigneeRef : null; }
    return out;
  }, []));
  assert.deepEqual(held, { [t1]: null, [t2]: B.actor, [t3]: null, [t4]: B.actor });               // App check 82: a done task keeps its claim
  ok(await act(s, deps(), "read list", B.session, { "list id": other }));
});

/** A delegation of the person over the agent's active key and a token recorded under it, as App permission 87 and 89
 *  have the host make them: the deployment's own calls in one transaction. Answers the token's capability id. */
const delegate = async (s: Store, person: string, agent: string): Promise<string> => ok(await deploymentAction(s, deps(), async (call) => {
  const keys: any[] = await call("Credential", "Read", [{ principalRef: agent, credentialType: "agent key" }]);
  const live = keys.find((k) => k.effectiveStatus === "active");
  const g: any = await call("Delegation", "Grant", [person, live.credentialId, "all"]);
  const code = `code${++ids}`;
  const a: any = await call("Capability", "Allocate", [person, "c".repeat(43), null, 600],
    { seam: { allocatedCapabilityToken: code, allocatedTokenDigest: `digest-${code}`, allocatedCapabilityId: `cap-${code}` } });
  await call("Delegation", "Add Token", [g.value.delegationId, a.value.capabilityId]);
  return a.value.capabilityId;
}));
const validate = async (s: Store, capabilityId: string) =>
  ok(await deploymentAction(s, deps(), (call) => call("Delegation", "Validate Token", [capabilityId])));

test("an agent key's revoke ends its delegations (Bonds Key 3; Delegation Operation 34): revoke agent key, issue agent key's replace and delete account", async () => {
  const s = await store(); const A = await signUp(s, "ann@example.com", "Ann");
  const one = await agentOf(s, A, "Claude"), two = await agentOf(s, A, "Gemini"), three = await agentOf(s, A, "Grok");
  const [c1, c2, c3] = [await delegate(s, A.actor, one.agent), await delegate(s, A.actor, two.agent), await delegate(s, A.actor, three.agent)];
  assert.equal((await validate(s, c1)).tag, "valid");
  ok(await act(s, deps(), "revoke agent key", A.session, { agent: one.agent }));
  assert.deepEqual(await validate(s, c1), { tag: "invalid", value: { tag: "revoked" } });
  assert.equal((await validate(s, c2)).tag, "valid");
  ok(await act(s, deps(), "issue agent key", A.session, { agent: two.agent }));                       // the replace
  assert.deepEqual(await validate(s, c2), { tag: "invalid", value: { tag: "revoked" } });
  assert.equal((await validate(s, c3)).tag, "valid");
  ok(await act(s, deps(), "delete account", A.session, {}));
  assert.deepEqual(await validate(s, c3), { tag: "invalid", value: { tag: "revoked" } });
});

// unit `proof: Shared Todo's follow-ups checked as front/back queries on the store` (Ryan Wisnesky, Scott 2026-12-21
// 18:10Z): each follow-up bond's two queries, derived from its two bond lines by tools/grace/cql_colimit.py --sql and
// run on every store the tests above made. Front: every A row; back: every A row with a B row of the same values, no
// earlier in the one commit order. Equal, the rule holds; unequal, the A rows with no B are named.
test("the follow-ups hold on the store: front equals back (Bonds Follow-up 1, 2)", { skip: kind !== "xtdb" && "the queries run on XTDB" }, async (t) => {
  const root = new URL("../../../", import.meta.url).pathname;
  const pairs = JSON.parse(execFileSync("python3", [`${root}tools/grace/cql_colimit.py`, `${root}library/apps/shared-todo/index.md`, "--sql"], { encoding: "utf8" }));
  for (const p of pairs) await t.test(p.bond, { todo: p.lacks }, async (t) => {
    if (p.lacks) return;
    const missing: unknown[] = [];
    let fronts = 0;
    for (const s of made as any[]) {
      const rows = async (q: string) => (await s.sql.unsafe(q.replaceAll("{prefix}", s.prefix))).map((r: any) => JSON.stringify({ ...r }));
      const front = await rows(p.front), back = new Set(await rows(p.back));
      fronts += front.length;
      missing.push(...front.filter((r: string) => !back.has(r)).map((r: string) => ({ store: s.prefix, ...JSON.parse(r) })));
    }
    t.diagnostic(`${fronts} A rows on ${made.length} stores`);
    assert.ok(fronts > 0, "the tests made no A row");
    assert.deepEqual(missing, [], `A rows with no B: ${JSON.stringify(missing)}`);
  });
});
