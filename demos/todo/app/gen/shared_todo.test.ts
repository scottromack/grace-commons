// Note: this is an automatically generated file. Do not edit.
// Generated from library/apps/shared-todo/index.md by tools/grace/gen_tests.py: one test for each row of the tables of runs
// under its Example section, named in plain words, given what stands before, when the call is made, then its answer
// and what stands after. The rules a row rests on are in the comment under its name.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { act, TABLES } from "../app.js";
import { type Deps } from "../../store/runner.js";
import { type Store } from "../../store/store.js";
import { end, fresh } from "../../store/fixtures.js";

after(end);
const DAY = 86_400_000;
type Read = { place: number; words: string; note: string | null; doneBy: string | null };

/** The store a run starts from, made by the app's own actions: a person signs up from the mailed link, makes a list, adds
 *  tasks, invites another and is accepted. Each person, list and task is named by its words. */
class Stand {
  s!: Store;
  clock = Date.parse("2026-11-30T12:00:00Z");
  n = 0;
  people = new Map<string, { email: string; password: string; actor: string }>();
  lists = new Map<string, { id: string; author: string }>();
  tasks = new Map<string, { list: string; id: string }>();
  deps = (): Deps => ({ clock: () => new Date(this.clock).toISOString(), id: () => `id${++this.n}` });
  static async make(): Promise<Stand> {
    const w = new Stand(); w.s = fresh();
    for (const t of TABLES) await w.s.declare(t);
    return w;
  }
  ok(o: any): any { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; }
  refused(o: any): string { assert.equal(o.tag, "left", JSON.stringify(o)); return o.value.tag; }
  async person(name: string): Promise<void> {
    if (this.people.has(name)) return;
    const email = `${name}@example.org`, password = `${name} pass phrase long`;
    const sent: any[] = [];
    this.ok(await act(this.s, this.deps(), "request sign up", null, { email }, (m) => sent.push(m)));
    const link = sent.pop();
    this.ok(await act(this.s, this.deps(), "finish sign up", null,
      { "actor id": link.actorId, "link token": link.token, email, password, "user name": name }));
    this.people.set(name, { email, password, actor: link.actorId });
  }
  /** a session of the person, signed in as of now (a session of an hour ago may have ended) */
  async session(name: string): Promise<string> {
    const p = this.people.get(name)!;
    return this.ok(await act(this.s, this.deps(), "sign in", null, { email: p.email, password: p.password })).value.sessionTokenDigest;
  }
  async has(name: string, list: string): Promise<void> {
    await this.person(name);
    this.lists.set(list, { id: this.ok(await act(this.s, this.deps(), "make list", await this.session(name), { name: list })), author: name });
  }
  async holds(list: string, words: string[]): Promise<void> {
    for (const w of words) {
      const id = this.ok(await act(this.s, this.deps(), "add task", await this.session(this.lists.get(list)!.author),
        { "list id": this.lists.get(list)!.id, description: w }));
      this.tasks.set(w, { list, id });
    }
  }
  async joins(name: string, list: string): Promise<void> {
    await this.person(name);
    const sent: any[] = [];
    this.ok(await act(this.s, this.deps(), "invite", await this.session(this.lists.get(list)!.author),
      { "list id": this.lists.get(list)!.id, email: this.people.get(name)!.email }, (m) => sent.push(m)));
    this.ok(await act(this.s, this.deps(), "accept", await this.session(name), { "invitation token": sent.pop().token }));
  }
  async done(words: string, by?: string): Promise<void> {
    const t = this.tasks.get(words)!;
    this.ok(await act(this.s, this.deps(), "complete", await this.session(by ?? this.lists.get(t.list)!.author),
      { "list id": this.lists.get(t.list)!.id, "task id": t.id }));
  }
  async removes(list: string): Promise<void> {
    const l = this.lists.get(list)!;
    this.ok(await act(this.s, this.deps(), "delete list", await this.session(l.author), { "list id": l.id }));
  }
  /** the week a done task stays on the list, and a second */
  passes(): void { this.clock += 7 * DAY + 1000; }
  list(name: string): string { return this.lists.get(name)!.id; }
  task(words: string): string { return this.tasks.get(words)!.id; }
  async everything(): Promise<unknown> {
    const snap = await this.s.snapshot(); return Promise.all(TABLES.map((t) => this.s.readSet(snap, t, [])));
  }
  /** what the author reads from read list: each task with its place, its words, its note and who checked it off */
  async reads(list: string): Promise<Read[]> {
    const l = this.lists.get(list)!;
    const out = this.ok(await act(this.s, this.deps(), "read list", await this.session(l.author), { "list id": l.id }));
    const who = (actor: string) => [...this.people].find(([, p]) => p.actor === actor)![0];
    return out.tasks.map((t: any) => ({ place: t.place, words: t.description, note: t.note.tag === "given" ? t.note.value : null,
      doneBy: t.state.tag === "done" ? who(t.completedBy.value) : null }));
  }
}

test("given ana has the list home, when ana calls add task on home with \"milk\", then it answers the new task's id and home reads 1 milk", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "add task", session, { "list id": w.list("home"), description: "milk" });
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.tasks.values()].some((t) => t.id === id));
  w.tasks.set("milk", { list: "home", id });
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null }]);
});

test("given ana has the list home and home holds milk, when ana calls add task on home with \"eggs\", then it answers the new task's id and home reads 1 milk, 2 eggs", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "add task", session, { "list id": w.list("home"), description: "eggs" });
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.tasks.values()].some((t) => t.id === id));
  w.tasks.set("eggs", { list: "home", id });
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null }, { place: 2, words: "eggs", note: null, doneBy: null }]);
});

test("given ana has the list home, when ana calls add task on home with \"milk\" and \"  the oat kind \", then it answers the new task's id and home reads 1 milk (note: the oat kind)", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "add task", session, { "list id": w.list("home"), description: "milk", note: "  the oat kind " });
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.tasks.values()].some((t) => t.id === id));
  w.tasks.set("milk", { list: "home", id });
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: "the oat kind", doneBy: null }]);
});

test("given ana has the list home and home holds milk, when ana calls add task on home with \"milk\", then it answers the id of milk and home reads 1 milk", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "add task", session, { "list id": w.list("home"), description: "milk" });
  assert.equal(w.ok(out), w.task("milk"));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null }]);
});

test("given ana has the list home, when ana calls add task on home with \" \", then it answers invalid-description and nothing changes", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "add task", session, { "list id": w.list("home"), description: " " });
  assert.equal(w.refused(out), "invalidDescription");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls add task on home with a description one over the cap, then it answers invalid-description and nothing changes", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "add task", session, { "list id": w.list("home"), description: "x".repeat(1025) });
  assert.equal(w.refused(out), "invalidDescription");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls add task on home with \"milk\" and a note one over the cap, then it answers invalid-note and nothing changes", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "add task", session, { "list id": w.list("home"), description: "milk", note: "x".repeat(4097) });
  assert.equal(w.refused(out), "invalidNote");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when bo calls add task on home with \"eggs\", then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "add task", session, { "list id": w.list("home"), description: "eggs" });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is signed in, when bo calls add task on home with \"eggs\", then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "add task", session, { "list id": w.list("home"), description: "eggs" });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when no one calls add task on home with \"milk\", then it answers invalid and nothing changes", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "add task", session, { "list id": w.list("home"), description: "milk" });
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home is deleted, when ana calls add task on home with \"milk\", then it answers not-known and nothing changes", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "add task", session, { "list id": w.list("home"), description: "milk" });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk and eggs, when ana calls complete on home with milk, then it answers ok and home reads 1 milk (done by ana), 2 eggs", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "complete", session, { "list id": w.list("home"), "task id": w.task("milk") });
  w.ok(out);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: "ana" }, { place: 2, words: "eggs", note: null, doneBy: null }]);
});

test("given ana has the list home, home holds milk and eggs and bo is on home, when bo calls complete on home with milk, then it answers ok and home reads 1 milk (done by bo), 2 eggs", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "complete", session, { "list id": w.list("home"), "task id": w.task("milk") });
  w.ok(out);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: "bo" }, { place: 2, words: "eggs", note: null, doneBy: null }]);
});

test("given ana has the list home, home holds milk and eggs, bo is on home and milk is done by bo, when ana calls complete on home with milk, then it answers not-pending and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.joins("bo", "home");
  await w.done("milk", "bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "complete", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "notPending");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and eggs, milk is done and a week and a second have passed, when ana calls complete on home with milk, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.done("milk");
  w.passes();
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "complete", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk and eggs, when ana calls complete on home with a task no one added, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "complete", session, { "list id": w.list("home"), "task id": "no such task" });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and eggs and bo is signed in, when bo calls complete on home with milk, then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "complete", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk and eggs, when no one calls complete on home with milk, then it answers invalid and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = null;
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "complete", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and eggs and home is deleted, when ana calls complete on home with milk, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "complete", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});
